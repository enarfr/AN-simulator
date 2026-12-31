"""
Joint optimization of the card counts and the mulligan (tests/2.1_deck_optimization).

The deck is described by its number of Others, Lands, Ramp, Bombs and Draw spells. The
gameplan is the one of lib.simulation (land every turn, ramp on turn 2, commander on
turn 3, Bomb on turn 4), and two calculators share it:

  - Exact. The probability of completing the plan on turn 4 with u useful cards left in
    hand, by enumerating every draw. It has no simulation noise, and it gives the best
    decision for every opening hand by backward induction (`best_policy`).
  - Monte Carlo. The same game continued to turn 8, for what happens after turn 4
    (`simulate`). It also runs the deck of individual cards, with the colours of its mana and
    the lands that enter tapped (lib.mana). In a deck given by its counts, any mana pays for
    anything, and every land can be used at once.

"Useful" cards are the ones that are neither lands nor ramp: Others, Bombs and Draw.

A mulligan policy is a pair of tables indexed by number of mulligans taken and 7-card
hand: whether to keep it, and which cards to bottom. `rule_policy` builds the tables of a
rule that can be followed at the table ("2+ lands, 1+ ramp, 1+ Bomb").
"""
import re
from copy import deepcopy
from itertools import combinations_with_replacement, cycle
from math import comb
from typing import NamedTuple

import numpy as np
from numba import njit, prange

from lib import draw, mana
from lib.compiled import WATCHED, digest, in_game, on_disk, recall, remember
from lib.draw import (BEST_FIRST, DRAW_RULES, LAST, LATER_CARD, LIBRARY, PLAN, cast_free, cast_spell, new_notes, shuffle,
                      shuffle_library)
from lib.mana import (BASICS, EIGHT_LANDS, FILTERS, GOLDEN, LANDS, MAKES, NEEDS_BASIC, OFFERS, OWED, RIVALS, SHORT_MANA, STARS,
                      Board, _below, _mix, bits, cast_ramp, choose_ramp, count, dearest, lands_of_hand, mana_table,
                      mana_with_land, new_memory, pay_card, pay_commander, price, put_best_land, sources, start_turn, total,
                      turn_mana, unit, worst_land)
from lib.simulation import FREE_DRAW, RAMP_LAND, count_type, leave, resolve_draw

O, L, R, B, D = range(5)          # same codes as lib.simulation
DECK_SIZE = 99
MAX_MULLIGANS = 6                 # the sixth leaves 2 cards
HORIZON = 8                       # last simulated turn
COST_RAMP, COST_BOMB = 2, 5
PRIORITY = (O, R, D, B, L)        # bottoming order of today's mulligan (tests/2.2_bottom_order)
IF_CHEAP = 2                      # in a `keep` table, a hand that is only kept with a ramp piece of one mana


def _vectors(total):
    """Every way of splitting `total` cards into the five types."""
    out = [np.bincount(c, minlength=5) for c in combinations_with_replacement(range(5), total)]
    return np.array(out, dtype=np.int64).reshape(-1, 5)


HANDS = _vectors(7)                                       # the 330 possible 7-card hands
HAND_INDEX = np.full((8, 8, 8, 8), -1, dtype=np.int64)    # [O, L, R, B] -> row of HANDS
HAND_INDEX[tuple(HANDS[:, :4].T)] = np.arange(len(HANDS))
BOTTOMS = [_vectors(n) for n in range(MAX_MULLIGANS)]     # what can be bottomed
_N_BOTTOMS = np.array([len(b) for b in BOTTOMS])
_BOTTOMS = np.zeros((MAX_MULLIGANS, _N_BOTTOMS.max(), 5), dtype=np.int64)
for _n, _b in enumerate(BOTTOMS):
    _BOTTOMS[_n, :len(_b)] = _b
_COMB = np.array([[comb(n, k) for k in range(8)] for n in range(DECK_SIZE + 1)], dtype=np.float64)


def cards_to_bottom(attempt):
    """The first mulligan is free: the second one bottoms 1 card, the third 2..."""
    return max(attempt - 1, 0)


def counts(lands, ramp, bombs, draw, size=DECK_SIZE):
    """Card counts in code order (O, L, R, B, D), with Others filling the deck."""
    others = size - lands - ramp - bombs - draw
    if min(others, lands, ramp, bombs, draw) < 0:
        raise ValueError("The configuration does not fit in the deck")
    return np.array([others, lands, ramp, bombs, draw], dtype=np.int64)


def compositions(others, lands, ramp, draw, min_bombs=5):
    """Every deck with that number of Others and the given ranges; Bombs fill the rest."""
    return np.array([counts(l, r, DECK_SIZE - others - l - r - d, d)
                     for d in draw for l in lands for r in ramp
                     if DECK_SIZE - others - l - r - d >= min_bombs])


def hand_weights(deck):
    """Probability of each of the 330 hands."""
    ways = _COMB[np.asarray(deck)[None, :], HANDS].prod(axis=1)
    return ways / _COMB[int(np.sum(deck)), 7]


# --------------------------------------------------------------------------------------
# Mulligan rules
# --------------------------------------------------------------------------------------

def meets(kept, rule):
    """Which hands (rows of counts) meet a requirement: a dict with the minimum of each type
    (L, R, B, D), the maximum of lands or ramp (Lmax, Rmax) and the minimum of useful cards
    (U). A list of dicts is met if any of them is. The counts do not say whether a ramp piece is
    `cheap`: see `rule_policy`."""
    if not isinstance(rule, dict):
        return np.any([meets(kept, r) for r in rule], axis=0)
    need = np.array([0, rule.get("L", 0), rule.get("R", 0), rule.get("B", 0), rule.get("D", 0)])
    return ((kept >= need).all(axis=1) & (kept[:, L] <= rule.get("Lmax", 7)) & (kept[:, R] <= rule.get("Rmax", 7))
            & (kept[:, O] + kept[:, B] + kept[:, D] >= rule.get("U", 0)))


def bottom_table(n_bottom, hold, priority=PRIORITY):
    """Cards bottomed from each hand: the first ones of each type up to `hold` (a dict of
    counts) are set aside, and the rest go in the order of `priority`. If that is not
    enough, the cards set aside go in the same order. `hold` can also have the number of mana
    cards, lands and ramp together (M): with fewer lands, more ramp pieces are set aside."""
    held = np.minimum(HANDS, [hold.get(t, 0) for t in "OLRBD"])
    held[:, R] = np.minimum(HANDS[:, R], np.maximum(hold.get("R", 0), hold.get("M", 0) - held[:, L]))
    left = np.full(len(HANDS), n_bottom)
    bottom = np.zeros_like(HANDS)
    for pool in (HANDS - held, held):
        for code in priority:
            take = np.minimum(pool[:, code], left)
            bottom[:, code] += take
            left = left - take
    return bottom


def rule_policy(rules, n_mulligans=5, priority=PRIORITY, hold=None):
    """Tables of a mulligan rule. `rules` is one requirement (see `meets`), or a tuple with
    one per number of mulligans taken (the last one is repeated). `hold` are the cards that
    are not bottomed while there are others: by default the required ones, as in
    lib.simulation. It can also be a tuple like that of `rules`.

    The requirement applies to the hand that is left after bottoming. The last hand is kept
    whatever it has, and there is no mulligan to a hand with fewer cards than required.

    With "cheap": True, a requirement also asks for a ramp piece of one mana. The table has
    IF_CHEAP for the hands that only meet a requirement like that, and `_open` looks for the piece
    among the seven cards."""
    def at(a, each):
        return each[min(a, len(each) - 1)] if isinstance(each, tuple) else each

    def asked(a):
        rule = at(a, rules)
        return [rule] if isinstance(rule, dict) else rule

    def required(a):
        return asked(a)[0]

    for a in range(1, n_mulligans + 1):
        if 7 - cards_to_bottom(a) < sum(required(a).get(t, 0) for t in "LRBD"):
            n_mulligans = a - 1
            break
    cheap = any(r.get("cheap") for a in range(n_mulligans) for r in asked(a))
    keep = np.ones((n_mulligans + 1, len(HANDS)), dtype=np.int8 if cheap else np.bool_)
    bottom = np.zeros((n_mulligans + 1, len(HANDS), 5), dtype=np.int64)
    for a in range(n_mulligans + 1):
        bottom[a] = bottom_table(cards_to_bottom(a), at(a, hold) or required(a), priority)
        if a < n_mulligans:
            stay = HANDS - bottom[a]
            keep[a] = meets(stay, asked(a))
            if cheap:
                keep[a, (keep[a] > 0) & ~meets(stay, [r for r in asked(a) if not r.get("cheap")])] = IF_CHEAP
    return keep, bottom


def _choice(n_bottom, bottom):
    """Position in BOTTOMS of each row of a bottoming table."""
    return (BOTTOMS[n_bottom][None] == bottom[:, None]).all(axis=2).argmax(axis=1)


def kept_values(values, bottom):
    """Value of keeping each hand when it bottoms the cards of `bottom` (rows of counts, the
    same number of cards in all of them)."""
    n_bottom = int(bottom[0].sum())
    return np.maximum(values[n_bottom, np.arange(len(HANDS)), _choice(n_bottom, bottom)], 0)


def attempt_values(values, weights, policy):
    """What each attempt of a policy is worth before seeing the hand, given the value of
    keeping each hand ([bottomed, hand, choice] or with one more axis for several metrics)."""
    worth = []
    for keep, bottom in zip(policy[0][::-1], policy[1][::-1]):
        kept = kept_values(values, bottom)
        shape = (-1,) + (1,) * (kept.ndim - 1)
        mulligan = worth[-1] if worth else 0.0
        worth.append(np.sum(weights.reshape(shape) * np.where(keep.reshape(shape), kept, mulligan), axis=0))
    return worth[::-1]


def policy_value(values, weights, policy):
    return attempt_values(values, weights, policy)[0]


def best_policy(values, weights, n_mulligans):
    """Optimal mulligan by backward induction: a hand is kept if it is worth at least as
    much as another mulligan. `values` is [bottomed, hand, choice], -1 where impossible.
    Returns the value of the policy, the policy, and what each attempt is worth."""
    keep = np.ones((n_mulligans + 1, len(HANDS)), dtype=np.bool_)
    bottom = np.zeros((n_mulligans + 1, len(HANDS), 5), dtype=np.int64)
    worth = np.zeros(n_mulligans + 2)
    for a in range(n_mulligans, -1, -1):
        b = cards_to_bottom(a)
        choice = values[b, :, :_N_BOTTOMS[b]].argmax(axis=1)
        value = np.maximum(values[b, np.arange(len(HANDS)), choice], 0)
        bottom[a] = BOTTOMS[b][choice]
        if a < n_mulligans:
            keep[a] = value >= worth[a + 1]
        worth[a] = np.sum(weights * np.where(keep[a], value, worth[a + 1]))
    return worth[0], (keep, bottom), worth[:-1]


# --------------------------------------------------------------------------------------
# Exact calculation of turns 1 to 4
# --------------------------------------------------------------------------------------

@njit
def _turn4(h, l, n, p, out):
    for c in range(5):
        if l[c] > 0:
            lands, bombs = h[L] + (c == L), h[B] + (c == B)
            if lands > 0 and bombs > 0:
                useful = h[O] + h[B] + h[D] - 1 + (c == O or c == B or c == D)
                out[useful, h[R] + (c == R)] += p * l[c] / n


@njit
def _turn3(h, l, n, p, out):
    for c in range(5):
        if l[c] > 0 and (h[L] > 0 or c == L):
            q = p * l[c] / n
            h[c] += 1
            l[c] -= 1
            h[L] -= 1
            _turn4(h, l, n - 1, q, out)
            h[L] += 1
            h[c] -= 1
            l[c] += 1


@njit
def _turn2(h, l, n, p, out):
    for c in range(5):
        if l[c] > 0 and (h[L] > 0 or c == L) and (h[R] > 0 or c == R):
            q = p * l[c] / n
            h[c] += 1
            l[c] -= 1
            h[L] -= 1
            h[R] -= 1
            _turn3(h, l, n - 1, q, out)
            h[L] += 1
            h[R] += 1
            h[c] -= 1
            l[c] += 1


@njit
def plan_outcomes(hand, library):
    """out[u, r] = probability of completing the plan on turn 4 with u useful cards and r
    spare ramp pieces left in hand, for a kept hand and the library behind it (bottomed
    cards are never drawn)."""
    h, l = hand.copy(), library.copy()
    out = np.zeros((12, 12))
    n = l.sum()
    for c in range(5):
        if l[c] == 0:
            continue
        p = l[c] / n
        h[c] += 1
        l[c] -= 1
        if h[L] > 0:
            h[L] -= 1
            if h[D] > 0:                      # turn-1 draw spell: replaced by another card
                h[D] -= 1
                for c2 in range(5):
                    if l[c2] > 0:
                        q = p * l[c2] / (n - 1)
                        h[c2] += 1
                        l[c2] -= 1
                        _turn2(h, l, n - 2, q, out)
                        h[c2] -= 1
                        l[c2] += 1
                h[D] += 1
            else:
                _turn2(h, l, n - 1, p, out)
            h[L] += 1
        h[c] -= 1
        l[c] += 1
    return out


@njit
def _value(hand, library, utility):
    return np.sum(plan_outcomes(hand, library) * utility)


def useful_at_least(g, ramp_value=0):
    """Utility of the metric "plan on turn 4 with g or more useful cards left" (0 = plan on
    turn 4 alone). `ramp_value` is what a spare ramp piece counts for, 1 being the same as
    any other useful card."""
    useful, ramp = np.indices((12, 12))
    return (useful + ramp * ramp_value >= g).astype(np.float64)


def _utility(metric):
    return useful_at_least(metric) if np.isscalar(metric) else np.asarray(metric, dtype=np.float64)


@njit
def _keep_hand(deck, utility, hand, bottoms, values):
    """Value of keeping one 7-card hand for every choice of bottomed cards, written in
    `values` (the impossible choices are left as they were)."""
    library = deck - hand
    if library.min() >= 0:
        for j in range(len(bottoms)):
            kept = hand - bottoms[j]
            if kept.min() >= 0:
                values[j] = _value(kept, library, utility)


@on_disk
def _keep_values(deck, utility, hands, bottoms):
    values = np.full((len(hands), len(bottoms)), -1.0)
    for i in prange(len(hands)):
        _keep_hand(deck, utility, hands[i], bottoms, values[i])
    return values


class Exact:
    """Exact turn-4 values of a deck: evaluates mulligan policies and finds the best one.
    `metric` is a minimum of useful cards or a utility table (see `useful_at_least`)."""

    def __init__(self, deck, metric=3, n_mulligans=4):
        self.deck, self.n_mulligans = np.asarray(deck, dtype=np.int64), n_mulligans
        self.weights = hand_weights(self.deck)
        last = cards_to_bottom(n_mulligans)
        self.values = np.full((last + 1, len(HANDS), _N_BOTTOMS[last]), -1.0)
        for b in range(last + 1):
            self.values[b, :, :_N_BOTTOMS[b]] = _keep_values(self.deck, _utility(metric), HANDS, BOTTOMS[b])

    def best_policy(self):
        return best_policy(self.values, self.weights, self.n_mulligans)

    def policy_value(self, policy):
        return float(policy_value(self.values, self.weights, policy))


@on_disk
def _grid_policy(decks, weights, utility, keep, bottom, hands):
    out = np.zeros(len(decks))
    for d in prange(len(decks)):
        value = 0.0
        for a in range(len(keep) - 1, -1, -1):
            v = 0.0
            for i in range(len(hands)):
                if weights[d, i] > 0:
                    v += weights[d, i] * (_value(hands[i] - bottom[a, i], decks[d] - hands[i], utility)
                                          if keep[a, i] else value)
            value = v
        out[d] = value
    return out


@on_disk
def _grid_best(decks, weights, utility, n_mulligans, hands, bottoms, n_bottoms):
    out = np.zeros(len(decks))
    for d in prange(len(decks)):
        value, last = 0.0, -1
        best, values = np.zeros(len(hands)), np.zeros(bottoms.shape[1])
        for a in range(n_mulligans, -1, -1):
            b = max(a - 1, 0)
            if b != last:
                for i in range(len(hands)):
                    values[:] = 0
                    _keep_hand(decks[d], utility, hands[i], bottoms[b, :n_bottoms[b]], values)
                    best[i] = values.max()
                last = b
            v = 0.0
            for i in range(len(hands)):
                v += weights[d, i] * (best[i] if a == n_mulligans else max(best[i], value))
            value = v
        out[d] = value
    return out


def grid_values(decks, metric=3, policy=None, n_mulligans=3):
    """Exact metric of each deck (rows of counts) with a policy, or with the optimal
    policy of each deck if none is given."""
    decks = np.asarray(decks, dtype=np.int64)
    weights = np.array([hand_weights(d) for d in decks])
    if policy is None:
        return _grid_best(decks, weights, _utility(metric), n_mulligans, HANDS, _BOTTOMS, _N_BOTTOMS)
    return _grid_policy(decks, weights, _utility(metric), policy[0], policy[1], HANDS)


# --------------------------------------------------------------------------------------
# Cards of the Monte Carlo
# --------------------------------------------------------------------------------------

class Cards(NamedTuple):
    """What the Monte Carlo knows about each card id."""
    types: np.ndarray     # type code of lib.simulation
    cost: np.ndarray      # mana to cast it
    short: np.ndarray     # whether it is an X spell that can also be cast for 4 mana, if there is no more (lib.mana.price)
    gives: np.ndarray     # mana a ramp piece adds
    digs: np.ndarray      # ramp that draws a card and puts a land from hand (Explore)
    scry: np.ndarray      # cards that a draw spell looks at before drawing
    draw: np.ndarray      # what a draw spell does with them (DRAW_RULES of lib.draw)
    takes: np.ndarray     # types of card that a draw spell can take, as bits, and the types that each card is
    is_a: np.ndarray
    first: np.ndarray     # place of a draw card in the order in which they are cast, from the lowest one
    answer: np.ndarray    # cheap protection or removal
    mana: np.ndarray      # table of lib.mana: colours, how a land enters, what ramp brings
    commander: np.ndarray # green and blue mana of the commander
    stay: np.ndarray      # of several ramp pieces or Bombs in a hand, the one with the lowest number goes to the bottom first


# What lib.cards would say of a card that is only a type: a Forest, a Bomb with one green mana, a
# ramp piece that makes any colour and a blue draw spell
GENERIC = {"O": {"cost": "G"}, "L": {"makes": "G", "types": "G"}, "R": {"cost": "G", "rule": "source", "makes": "GU"},
           "B": {"cost": "G"}, "D": {"cost": "U"}}


def _generic(kind, cost=None, colours=None):
    """A card that is only a type. Its mana value is the usual one of its type, or `cost`, and `colours` its
    coloured mana ("GU"), or the colour of a basic land."""
    data = dict(GENERIC[kind])
    if colours is not None:
        data |= {"makes": colours, "types": colours} if kind == "L" else {"cost": colours}
    return {"name": f"new {kind}", "code": "OLRBD".index(kind), "paid": cost, "mana": data,
            "type_line": "Basic Land" if kind == "L" else ""}


def _cards(types, scry=None, answer=None):
    """Cards of the type model: ramp costs 2 and gives 1, every Bomb costs 5, any mana pays
    for anything and every land can be used at once."""
    types = np.asarray(types, dtype=np.uint8)
    n = len(types)
    cost = np.select([(types == R) | (types == RAMP_LAND), types == B, types == D],
                     [COST_RAMP, COST_BOMB, 1], 0).astype(np.int64)
    cost[types == O] = other_costs(int(np.sum(types == O)))
    scry = np.zeros(n, dtype=np.uint8) if scry is None else np.asarray(scry, dtype=np.uint8)
    plain = [_generic({RAMP_LAND: "R", FREE_DRAW: "D"}.get(t, "OLRBDRD"[t])) for t in types]
    return Cards(types, cost, np.zeros(n, dtype=np.int64), np.ones(n, dtype=np.int64), np.zeros(n, dtype=np.int64),
                 scry, np.zeros(n, dtype=np.uint8), np.zeros(n, dtype=np.int64), np.zeros(n, dtype=np.int64),
                 _order(types, scry),
                 np.zeros(n, dtype=np.int64) if answer is None else np.asarray(answer, dtype=np.int64),
                 mana_table(plain, types, colours=False, tapped=False), np.zeros(2, dtype=np.int64), np.zeros(n, dtype=np.int64))


def cheapest_stay(cards):
    """The same cards, for a mulligan that puts back the most expensive ramp pieces and Bombs of a hand. If not, the first ones
    of the hand go. Sol Ring is the cheapest piece, because it gives more mana than it costs. And an X spell that can be cast
    for 4 mana is cheaper than a Bomb of 5."""
    plan = np.isin(cards.types, (R, RAMP_LAND, B))
    return cards._replace(stay=np.where(plan, 2 * (cards.gives - cards.cost) + cards.short, 0))


def _order(types, sees):
    """Order of the draw cards without their text: first the ones that see most cards, and at the end the free ones."""
    return np.where(types == FREE_DRAW, LAST, LAST - 1 - np.asarray(sees, dtype=np.int64))


def _is_answer(card):
    return (card["category"] != "Bomb" and card["cmc"] <= 3
            and bool({"Protection", "Removal"} & set(card["tags"])))


def _spell_cost(card):
    """Mana value, except for Three Steps Ahead, which always needs one of its modes."""
    return 3 if card["name"] == "Three Steps Ahead" else int(card["cmc"])


def other_costs(n):
    """Mana values of n Others, spread like those of the real decklist."""
    from lib.cards import load_deck
    cards, _deck, types, _scry = load_deck()
    real = np.sort([_spell_cost(c) for c, t in zip(cards, types) if t == O])
    return real[((np.arange(n) + 0.5) * len(real) / n).astype(int)] if n else real[:0]


def type_deck(deck, scry=0, answers=0):
    """Deck given by its counts, for `simulate`. `scry` applies to every draw spell, and
    `answers` is how many Others are cheap protection or removal. Others go last, so that
    replacing one of them by another type changes as few positions as possible."""
    deck = np.asarray(deck, dtype=np.int64)
    types = np.repeat(np.array([L, R, B, D, O], dtype=np.uint8), deck[[L, R, B, D, O]])
    answer = np.arange(len(types)) >= len(types) - answers
    return np.arange(len(types), dtype=np.uint8), _cards(types, np.where(types == D, scry, 0), answer)


# Mana for which a Bomb is worth casting, where it is not its mana value: Sicarian Infiltrator paying
# squad once (for less it makes no tokens), and Nissa paying life. For the X spells, see `bomb_cost`
BOMB_MANA = {"Sicarian Infiltrator": 5, "Nissa, Ascended Animist": 5}
DIGS = ("Explore", "Growth Spiral")


def bomb_cost(card):
    """The mana for which a Bomb is worth casting, and whether it can also be cast for 4. An X spell is cast with the X that
    makes it cost 5 in all, or as near as it can be. But if there are 4 mana and no more, it is cast with the X that makes it
    cost 4 (lib.mana.price). With {X}{X}{G} that cannot be."""
    from lib.cards import x_totals
    totals = x_totals(card)
    if not totals:
        return BOMB_MANA.get(card["name"], int(card["cmc"])), False
    cost = max((t for t in totals if t <= COST_BOMB), default=totals[0])
    return cost, cost > SHORT_MANA and SHORT_MANA in totals


def is_card(card, word):
    """Whether a card, or a generic one, is of that type: "creature", "land", "colorless", "permanent"..."""
    line = card["type_line"].split(" // ")[0]
    if word == "colorless":
        return not card["mana"].get("cost") and not card.get("colors")
    if word == "permanent":
        return "code" not in card and not re.search("Instant|Sorcery", line) or card.get("code") == L
    return word.title() in line


def real_deck(cut=(), add="", real_costs=False, colours=None, tapped=None, texts=None):
    """The real decklist, for `simulate`. `cut` are names of cards to remove, and `add` what takes
    their place: types for generic cards ("LLB"), or a list where there may also be names of cards,
    of the deck or of data/candidates.txt, and generic cards with their mana, ("B", 4, "GU").
    The generic lands are a Forest, an Island, a Forest...

    With real_costs, Bombs need the mana of `bomb_cost`, Sol Ring costs 1
    and gives 2, and Explore and Growth Spiral need a land. Otherwise every ramp piece costs
    2 and gives 1, and every Bomb costs 5, as in the type deck.

    With real_costs, the mana base is also the real one (see lib.mana), and so is the text of the draw
    spells (see lib.draw), unless they are left out: without `colours`, any mana pays for anything;
    without `tapped`, every land can be used at once and ramp gives its mana from the next turn on;
    without `texts`, Ponder and Brainstorm only draw a card, and the scry of the others keeps what the
    gameplan lacks. Without the three, it is the model of the first version of Test 2.1, except that a
    scry no longer sends away the Bombs from turn 4 on, and that Gitaxian Probe may wait on turn 1."""
    from lib.cards import CATEGORY_CODE, load_candidates, load_commander, load_deck
    cards, deck, types, scry = load_deck()
    deck, names = list(deck), [c["name"] for c in cards]
    if len(cut) != len(add):
        raise ValueError("Cut and added cards must be the same number")
    for k, name in enumerate(cut):                  # same position: comparable shuffles
        deck[deck.index(names.index(name))] = len(cards) + k
    known, basics = load_candidates() | dict(zip(names, cards)), cycle("GU")
    for a in add:
        if a in known:
            cards.append(known[a])
        elif a == "L":
            cards.append(_generic("L", None, next(basics)))
        elif a[0] in GENERIC and (len(a) == 1 or not isinstance(a, str)):
            cards.append(_generic(*a))
        else:
            raise ValueError(f"{a} is not in the deck or in data/candidates.txt (see lib/cards.py)")
    types = np.array([c["code"] if "code" in c else CATEGORY_CODE[c["simulation_category"]] for c in cards],
                     dtype=np.uint8)
    info = _cards(types, [c.get("scry", 0) + c.get("surveil", 0) for c in cards],
                  ["code" not in c and _is_answer(c) for c in cards])
    info.cost[types == O] = np.median([_spell_cost(c) for c, t in zip(cards, types) if t == O and "code" not in c])
    for i, c in enumerate(cards):
        if "code" in c:
            info.cost[i] = info.cost[i] if c["paid"] is None else c["paid"]
        elif types[i] == O:
            info.cost[i] = _spell_cost(c)
        elif real_costs and types[i] == B:
            info.cost[i], info.short[i] = bomb_cost(c)
        elif real_costs and types[i] == R:
            info.cost[i] = int(c["cmc"])
            info.gives[i] = 2 if c["name"] == "Sol Ring" else 1
            info.digs[i] = c["name"] in DIGS
    if real_costs if texts is None else texts:
        for i, c in enumerate(cards):
            if "draw" in c:
                info.scry[i], info.draw[i] = c["draw"]["cards"], DRAW_RULES.index(c["draw"]["rule"])
        words = sorted({w for c in cards for w in c.get("draw", {}).get("takes", ())})
        for i, c in enumerate(cards):
            info.takes[i] = sum(1 << k for k, w in enumerate(words) if w in c.get("draw", {}).get("takes", ()))
            info.is_a[i] = sum(1 << k for k, w in enumerate(words) if is_card(c, w))
        info.first[:] = _order(types, info.scry)
        for i, c in enumerate(cards):
            if c["name"] in BEST_FIRST:
                info.first[i] = 1 + BEST_FIRST.index(c["name"])
            elif types[i] == FREE_DRAW and info.draw[i] == LATER_CARD:       # to wait would delay its card
                info.first[i] = 0
    else:
        info.draw[:] = PLAN
    if real_costs:
        colours, tapped = colours is None or colours, tapped is None or tapped
        needs = load_commander()["mana"]["cost"] if colours else ""
        info = info._replace(mana=mana_table(cards, types, (info.cost, info.gives), colours, tapped),
                             commander=np.array([needs.count("G"), needs.count("U")], dtype=np.int64))
    elif colours or tapped:
        raise ValueError("Colours and tapped lands need the real costs")
    return np.array(deck, dtype=np.uint8), info


# --------------------------------------------------------------------------------------
# Monte Carlo up to turn 8
# --------------------------------------------------------------------------------------

_PLAN = tuple(np.array(t, dtype=np.uint8) for t in ([1, 4], [1, 2], [1], [1, 3]))

# Columns of the per-game results
COLUMNS = 16
(DONE, HAND, LANDS4, RAMP4, USEFUL4, BOMBS6, MANA58, IDLE58, USEFUL8, COMMANDER,
 MULLIGANS, ANSWERS4, BOMBS4, KEPT, DRAW_SEEN, DRAW_TURN) = range(COLUMNS)
NEVER = 99


@in_game
def _counts_as(code, as_type):
    """The type of a card for the mulligan: Tangled Florahedron can be a land or ramp, and the free draw cards are draw."""
    return as_type if code == RAMP_LAND else D if code == FREE_DRAW else np.int64(code)


@in_game
def _open(deck, base_deck, cards, keep, bottom, hand_index, need, stream, hand):
    """Mulligan with a policy. Leaves the kept cards in `hand` and the library in
    deck[7:]. Returns the hand size, the number of mulligans, the row of HANDS with the
    seven cards seen and the random state. `need` are the colours that the lands of a hand
    of 7 must bring, as bits."""
    types = cards.types
    for a in range(len(keep)):
        state = _mix(stream + np.uint64(a))    # own stream: comparable between decks
        for k in range(len(deck)):
            deck[k] = base_deck[k]
        state = shuffle(deck, 0, 7, state)
        # Tangled Florahedron counts as a land if there is another ramp piece and as ramp if
        # there is none; if that hand is not a keep, the other way round
        other_ramp = cheap = False
        for k in range(7):
            other_ramp |= types[deck[k]] == R
            cheap |= types[deck[k]] == R and cards.cost[deck[k]] <= 1
        for as_type in ((L, R) if other_ramp else (R, L)):
            n = flexible = 0                   # `n` has how many there are of each type, three bits each
            for k in range(7):
                n += 1 << 3 * _counts_as(types[deck[k]], as_type)
                flexible += types[deck[k]] == RAMP_LAND
            i = hand_index[n & 7, n >> 3 * L & 7, n >> 3 * R & 7, n >> 3 * B & 7]
            kept = cheap if keep[a, i] == IF_CHEAP else keep[a, i] > 0
            if kept or flexible == 0:
                break
        offers = 0
        for k in range(7):
            if _counts_as(types[deck[k]], as_type) == L:
                offers |= cards.mana[deck[k], OFFERS]
        if kept and (a > 1 or offers & need == need):
            break
    left = away = np.int64(0)                  # what is still to be bottomed, like `n`, and the cards that already are, as bits
    for t in range(5):
        left += bottom[a, i, t] << 3 * t
    while left >> 3 * L & 7:                   # lands: the ones that are missed least
        k = worst_land(deck, away, cards)
        if k < 0:
            break
        away |= 1 << k
        left -= 1 << 3 * L
    for t in range(5):                         # the rest, in the order of `stay`: then plain cards go before the special ones
        while left >> 3 * t & 7:
            first = lowest = -1
            for k in range(7):
                c = types[deck[k]]
                if _counts_as(c, as_type) == t and not away >> k & 1:
                    place = 2 * cards.stay[deck[k]] + (c == RAMP_LAND or c == FREE_DRAW)
                    if first < 0 or place < lowest:
                        first, lowest = k, place
            away |= 1 << first
            left -= 1 << 3 * t
    size = 0
    for k in range(7):
        if not away >> k & 1:
            hand[size] = deck[k]
            size += 1
    return size, a, i, state


@in_game
def _draw_spell(hand, size, cards, board, pool):
    """Position in hand of the 1-mana draw spell to cast, or -1: the first one in the order of `Cards.first`."""
    best = -1
    for j in range(size):
        c = hand[j]
        if cards.types[c] == D and (best < 0 or cards.first[c] < cards.first[hand[best]]):
            if pay_card(pool, cards, c).free >= 0 and (count(board.rest, BASICS) > 0 or not cards.mana[c, NEEDS_BASIC]):
                best = j
    return best


@in_game
def _next_play(hand, size, cards, deck, pos, board, turn, pool, commander, memory):
    """Position in hand of the next ramp piece or Other to cast, or -1. Ramp goes first while
    there would not be mana for a Bomb next turn. Others are only cast from turn 5, with the
    commander in play. With mana to look for a Bomb and cast it, draw spells go first."""
    if commander < turn and total(pool) > COST_BOMB and _draw_spell(hand, size, cards, board, pool) >= 0:
        return -1
    other = dearest(hand, size, cards, O, pool) if turn > 4 and commander <= turn else -1
    if other >= 0 and sources(board) >= COST_BOMB:
        return other
    j = choose_ramp(hand, size, cards, deck, pos, board, pool, commander < NEVER, memory)
    return other if j < 0 else j


@in_game
def _ramp_land(hand, size, types):
    """Position in hand of Tangled Florahedron if it is the land of turn 1, with the same use of it as play_games, or -1."""
    n_land = count_type(hand, size, types, L)
    if n_land == 0 or (count_type(hand, size, types, R) > 0 and (n_land < 4 or count_type(hand, size, types, D) == 0)):
        for j in range(size):
            if types[hand[j]] == RAMP_LAND:
                return j
    return -1


@in_game
def _turn_1_draw(hand, size, deck, pos, cards, board, memory):
    """Place in the order of the draw spell that the land of turn 1 pays for, before playing it, or more than LAST if there
    is none. Tangled Florahedron enters tapped, and Sol Ring goes before."""
    if count_type(hand, size, cards.types, D) == 0 or _ramp_land(hand, size, cards.types) >= 0:
        return LAST + 1
    n = lands_of_hand(hand, size, deck, pos, board, memory)
    if n == 0:
        return LAST + 1
    after, pool = mana_with_land(n, hand, size, deck, pos, cards, board, memory)
    j = _draw_spell(hand, size, cards, after, pool) if dearest(hand, size, cards, R, pool) < 0 else -1
    return cards.first[hand[j]] if j >= 0 else LAST + 1


@in_game
def _play(turns, deck, hand, size, cards, plan, priority, board, state, memory, notes, out):
    """Play turns 1 to `turns`. Up to turn 4 it is the gameplan of lib.simulation; a plan that is
    late goes on instead of failing. The order of each turn is land, commander, Bombs, ramp
    and Others (see `_next_play`), and 1-mana draw spells with what is left. `board` has what
    is known before the game: the colours of Exotic Orchard and the lands of the opponents.
    `known` is up to where the player knows the library, from a draw spell."""
    types = cards.types
    pos, known, stars = np.int64(7), np.int64(0), np.int64(0)
    out[DONE] = out[COMMANDER] = out[DRAW_TURN] = NEVER
    for turn in range(1, turns + 1):
        step = min(turn - 1, 3)
        now, later, rest = start_turn(board)
        before, stars, owed = stars, count(rest, STARS), count(rest, OWED)
        rest += unit(FILTERS) * (stars - before) - unit(STARS) * stars - unit(OWED) * owed    # the filters of `before` are over
        board = Board(now, later, rest)
        for _ in range(1 + owed):
            hand[size] = deck[pos]
            size += 1
            pos += 1
        free, place = count_type(hand, size, types, FREE_DRAW), LAST + 1
        if turn == 1:
            out[DRAW_SEEN] = free + count_type(hand, size, types, D)
            if free > 0:                       # the free ones that go after the draw spell of turn 1 wait for turn 2
                place = _turn_1_draw(hand, size, deck, pos, cards, board, memory)
        if free > 0:
            out[DRAW_TURN] = min(out[DRAW_TURN], turn)
            size, pos, known, board = cast_free(hand, size, deck, pos, known, cards, board, place)

        # --- Land drop ---
        played = False
        if turn == 1:
            j = _ramp_land(hand, size, types)
            if j >= 0:
                board = Board(board.now, board.later + unit(cards.mana[hand[j], MAKES]), board.rest + unit(LANDS))
                size = leave(hand, size, j)
                played = True
        # --- Spells ---
        pool, untouched, spent = turn_mana(board), True, 0
        lands = 0 if played else lands_of_hand(hand, size, deck, pos, board, memory)
        played |= lands > 0
        while True:
            if lands > 0:                      # to choose from: the ones in hand, or the ones that a ramp piece finds
                start = pos
                size, pos, board, pool, state = put_best_land(lands, hand, size, deck, pos, cards, board, pool, untouched,
                                                              out[COMMANDER] < NEVER, state, memory)
                lands = 0
                if pos > start and known > start:              # it comes from the library, which is shuffled
                    state, known = shuffle_library(deck, pos, state), 0
            if total(pool) == 0:
                break
            untouched = False
            if out[COMMANDER] == NEVER:
                paid = pay_commander(pool, cards)
                if paid.free >= 0:
                    out[COMMANDER] = turn
                    pool = paid
            j = dearest(hand, size, cards, B, pool) if out[COMMANDER] <= turn else -1
            if j < 0:
                j = _next_play(hand, size, cards, deck, pos, board, turn, pool, out[COMMANDER], memory)
            if j >= 0:
                c = hand[j]
                cost, pool = price(pool, cards, c), pay_card(pool, cards, c)
                size = leave(hand, size, j)
                if types[c] == B:
                    spent += cost
                    out[DONE] = min(out[DONE], turn)
                    out[BOMBS6] += turn <= 6
                elif types[c] == O:
                    spent += cost
                else:
                    size, pos, board, pool, lands = cast_ramp(c, hand, size, deck, pos, board, pool, memory)
                continue
            j = _draw_spell(hand, size, cards, board, pool)
            if j < 0:
                break
            pool = pay_card(pool, cards, hand[j])
            out[DRAW_TURN] = min(out[DRAW_TURN], turn)
            if cards.draw[hand[j]] == PLAN:
                size, pos = resolve_draw(j, hand, size, deck, pos, types, cards.scry, plan, step, int(turn < 4), priority)
            else:
                size, pos, known, board, state = cast_spell(j, hand, size, deck, pos, known, cards, board, pool, played, turn,
                                                            out[COMMANDER] < NEVER, state, notes)
            size, pos, known, board = cast_free(hand, size, deck, pos, known, cards, board, place)
            if not played:                     # it may have found the land drop
                lands = lands_of_hand(hand, size, deck, pos, board, memory)
                played = lands > 0

        # --- Records ---
        if turn > 4:
            out[MANA58] += spent
            out[IDLE58] += spent == 0
        if turn == 4 or turn == turns:
            useful = answers = 0
            for j in range(size):
                c = types[hand[j]]
                useful += c == O or c == B or c == D or c == FREE_DRAW
                answers += cards.answer[hand[j]]
            if turn == 4:
                out[USEFUL4], out[ANSWERS4] = useful, answers
                out[LANDS4] = count_type(hand, size, types, L)
                out[BOMBS4] = count_type(hand, size, types, B)
                out[RAMP4] = count_type(hand, size, types, R) + count_type(hand, size, types, RAMP_LAND)
            else:
                out[USEFUL8] = useful


@in_game
def _new_board(stream):
    """What is known before the game. Exotic Orchard makes each colour in 7 of 8 games, and the
    opponents have eight lands on turn 3 in half of them (see lib.mana)."""
    x = _mix(stream + np.uint64(8))
    rivals = (x & np.uint64(7) != np.uint64(0)) + 2 * (x >> np.uint64(8) & np.uint64(7) != np.uint64(0))
    return Board(0, 0, unit(RIVALS) * (rivals + EIGHT_LANDS * np.int64(x >> np.uint64(16) & np.uint64(1))))


@on_disk
def _simulate(n_sim, turns, base_deck, cards, keep, bottom, hand_index, need, plan, priority, seed):
    out = np.zeros((n_sim, COLUMNS), dtype=np.int16)
    chunk = 4096
    root = _mix(np.uint64(seed) * GOLDEN)
    for c in prange((n_sim + chunk - 1) // chunk):
        deck = np.empty_like(base_deck)
        hand = np.empty(48, dtype=base_deck.dtype)
        memory, notes = new_memory(cards), new_notes(cards)
        for i in range(c * chunk, min((c + 1) * chunk, n_sim)):
            stream = _mix(root + np.uint64(i)) & ~np.uint64(15)
            size, mulligans, seen, state = _open(deck, base_deck, cards, keep, bottom, hand_index, need, stream, hand)
            out[i, HAND] = size
            out[i, MULLIGANS] = mulligans
            out[i, KEPT] = seen
            state = shuffle(deck, 7, 7 + LIBRARY, state)
            _play(turns, deck, hand, size, cards, plan, priority, _new_board(stream), state, memory, notes, out[i])
    return out


class Games:
    """The table of results of `simulate`: a row per game, with the columns DONE, HAND, ... It is used like an array, but the
    games are only played when their results are needed. `summary` does not need them if it finds the rates on the disk."""

    def __init__(self, n_sim, base_deck, cards, policy, need, seed):
        # a copy, because the deck may be changed before the games are played
        base_deck, cards, policy = deepcopy((base_deck, cards, policy))
        self._arguments = n_sim, HORIZON, base_deck, cards, *policy, HAND_INDEX, need, _PLAN, PRIORITY, seed
        self.name = digest(n_sim, HORIZON, base_deck, *cards, *policy, need, *_PLAN, PRIORITY, seed)
        self._table = _simulate(*self._arguments) if WATCHED else None

    def __array__(self, dtype=None, copy=None):
        if self._table is None:
            self._table = _simulate(*self._arguments)
        return np.array(self._table, dtype=dtype, copy=copy)

    def __len__(self):
        return self._arguments[0]

    def __getitem__(self, index):
        return np.asarray(self)[index]

    def __getattr__(self, name):               # the rest of what an array has: shape, mean...
        if name.startswith("_"):
            raise AttributeError(name)
        return getattr(np.asarray(self), name)


def _rules():
    """The numbers with a name of lib/mana.py and lib/draw.py. The compiled code has them inside."""
    return [(k, v) for module in (mana, draw) for k, v in vars(module).items() if k.isupper() and isinstance(v, (int, float))]


_RULES = _rules()


def simulate(deck, policy, n_sim=1_000_000, seed=2026, need=""):
    """The games of a deck (see `Games`). `deck` is a row of counts or the output
    of `type_deck` or `real_deck`. `need` are the colours that the lands of a hand of 7 must
    bring to keep it, besides what the policy says: "G", "U" or "GU".

    Game i of a seed sees the same random numbers whatever the deck and the policy, so
    differences between two calls are much more precise than each result."""
    if _rules() != _RULES and not WATCHED:
        raise RuntimeError("the compiled code would not see a rule that is changed from a program: change it in the file of lib/")
    base_deck, cards = deck if isinstance(deck, tuple) else type_deck(deck)
    return Games(n_sim, base_deck, cards, policy, bits(need), seed)


HAND_METRICS = ("T4g3", "T5", "B2", "T4")     # last axis of hand_values


@on_disk
def _hand_values(n_sim, turns, cards, hands, bottoms, wanted, plan, priority, seed):
    values = np.full((*wanted.shape, 4), -1.0)
    n_cards = len(cards.types)
    n_type = np.zeros(5, dtype=np.int64)
    first = np.zeros(5, dtype=np.int64)
    for k in range(n_cards - 1, -1, -1):
        n_type[cards.types[k]] += 1
        first[cards.types[k]] = k
    root = _mix(np.uint64(seed) * GOLDEN)
    for i in prange(len(hands)):
        if (n_type < hands[i]).any():
            continue
        deck = np.empty(n_cards, dtype=np.uint8)
        pool = np.empty(n_cards, dtype=np.uint8)
        hand = np.empty(48, dtype=np.uint8)
        result = np.empty(COLUMNS, dtype=np.int16)
        memory, notes = new_memory(cards), new_notes(cards)
        for b in range(wanted.shape[0]):
            for j in range(wanted.shape[2]):
                kept = hands[i] - bottoms[b, j]
                if kept.min() < 0 or not wanted[b, i, j]:
                    continue
                total = np.zeros(4)
                for g in range(n_sim):
                    state = _mix(root + np.uint64(i * n_sim + g))     # same games for every choice
                    for k in range(n_cards):
                        pool[k] = k
                    size, pos = 0, 7
                    for t in range(5):                                # random cards of each type
                        for m in range(n_type[t]):
                            a = first[t] + m
                            if m < hands[i, t]:
                                state += GOLDEN
                                r = a + _below(state, n_type[t] - m)
                                pool[a], pool[r] = pool[r], pool[a]
                                if m < kept[t]:
                                    hand[size] = pool[a]
                                    size += 1
                            else:
                                deck[pos] = pool[a]
                                pos += 1
                    state = shuffle(deck, 7, 7 + LIBRARY, state)
                    result[:] = 0
                    _play(turns, deck, hand, size, cards, plan, priority, Board(0, 0, 0), state, memory, notes, result)
                    total[0] += result[DONE] <= 4 and result[USEFUL4] >= 3
                    total[1] += result[DONE] <= 5
                    total[2] += result[BOMBS6] >= 2
                    total[3] += result[DONE] <= 4
                values[b, i, j] = total / n_sim
    return values


def hand_values(deck, max_bottom=3, n_sim=10_000, seed=7, tables=None):
    """Monte Carlo value of keeping each hand, [bottomed, hand, choice, metric], for the
    metrics of HAND_METRICS (-1 where it is not calculated). `deck` is a row of counts.
    `tables` are the bottoming tables of interest; by default, every choice."""
    wanted = np.arange(_N_BOTTOMS[max_bottom]) < _N_BOTTOMS[:max_bottom + 1, None, None]
    wanted = np.repeat(wanted, len(HANDS), axis=1)
    if tables is not None:
        wanted[:] = False
        for t in tables:
            n_bottom = int(t[0].sum())
            wanted[n_bottom, np.arange(len(HANDS)), _choice(n_bottom, t)] = True
    _base, cards = type_deck(deck)
    return _hand_values(n_sim, HORIZON, cards, HANDS, _BOTTOMS, wanted, _PLAN, PRIORITY, seed)


# --------------------------------------------------------------------------------------
# Metrics
# --------------------------------------------------------------------------------------

METRICS = {
    "T4g3": ("Plan on turn 4 with 3+ useful cards (%)", lambda g: (g[:, DONE] <= 4) & (g[:, USEFUL4] >= 3)),
    "T4g2": ("Plan on turn 4 with 2+ useful cards (%)", lambda g: (g[:, DONE] <= 4) & (g[:, USEFUL4] >= 2)),
    "T4g4": ("Plan on turn 4 with 4+ useful cards (%)", lambda g: (g[:, DONE] <= 4) & (g[:, USEFUL4] >= 4)),
    "T4": ("Plan on turn 4 (%)", lambda g: g[:, DONE] <= 4),
    "T5": ("Plan by turn 5 (%)", lambda g: g[:, DONE] <= 5),
    "B2": ("2+ Bombs cast by turn 6 (%)", lambda g: g[:, BOMBS6] >= 2),
    "C3": ("Commander by turn 3 (%)", lambda g: g[:, COMMANDER] <= 3),
    "answer": ("Plan on turn 4 with a cheap answer in hand (%)", lambda g: (g[:, DONE] <= 4) & (g[:, ANSWERS4] >= 1)),
    "flood": ("3+ spare lands on turn 4 (%)", lambda g: g[:, LANDS4] >= 3),
    "spare": ("1+ spare ramp pieces in hand on turn 4 (%)", lambda g: g[:, RAMP4] >= 1),
    "hand": ("Mean opening hand (cards)", lambda g: g[:, HAND]),
    "mana58": ("Mana spent on Bombs and Others, turns 5-8", lambda g: g[:, MANA58]),
    "idle": ("Turns 5-8 without casting a Bomb or Other", lambda g: g[:, IDLE58]),
    "empty8": ("No useful card left on turn 8 (%)", lambda g: g[:, USEFUL8] == 0),
    "mulls": ("Mean mulligans", lambda g: g[:, MULLIGANS]),
}
_ORIGINAL = dict(METRICS)                      # the ones that `summary` keeps on disk. A program may change the others


def per_game(games, key):
    """Value of a metric in each game, in points if it is a percentage."""
    label, f = METRICS[key]
    return f(games) * (100.0 if "%" in label else 1.0)


def summary(games, keys=tuple(METRICS)):
    """Mean of each metric. If the games are the ones of `simulate`, it is kept on disk for the next time."""
    lasting = [k for k in keys if isinstance(games, Games) and METRICS[k] is _ORIGINAL.get(k)]
    known = recall(games.name) if lasting else {}
    rates = {k: known[k] if k in lasting and k in known else float(np.mean(per_game(games, k))) for k in keys}
    if any(k not in known for k in lasting):
        remember(games.name, known | {k: rates[k] for k in lasting})
    return rates

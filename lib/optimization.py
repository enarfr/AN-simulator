"""
Joint optimization of the card counts and the mulligan (test7-deck-optimization.ipynb).

The deck is described by its number of Others, Lands, Ramp, Bombs and Draw spells. The
gameplan is the one of lib.simulation (land every turn, ramp on turn 2, commander on
turn 3, Bomb on turn 4), and two calculators share it:

  - Exact. The probability of completing the plan on turn 4 with u useful cards left in
    hand, by enumerating every draw. It has no simulation noise, and it gives the best
    decision for every opening hand by backward induction (`best_policy`).
  - Monte Carlo. The same game continued to turn 8 with a simple mana model, for what
    happens after turn 4 (`simulate`). It also runs the deck of individual cards.

"Useful" cards are the ones that are neither lands nor ramp: Others, Bombs and Draw.

A mulligan policy is a pair of tables indexed by number of mulligans taken and 7-card
hand: whether to keep it, and which cards to bottom. `rule_policy` builds the tables of a
rule that can be followed at the table ("2+ lands, 1+ ramp, 1+ Bomb").
"""
from itertools import combinations_with_replacement
from math import comb
from typing import NamedTuple

import numpy as np
from numba import njit, prange

from lib.simulation import FREE_DRAW, RAMP_LAND, cast_draw, count_type, play_card

O, L, R, B, D = range(5)          # same codes as lib.simulation
DECK_SIZE = 99
MAX_MULLIGANS = 6                 # the sixth leaves 2 cards
HORIZON = 8                       # last simulated turn
COST_RAMP, COST_COMMANDER, COST_BOMB = 2, 4, 5
PRIORITY = (O, R, D, B, L)        # bottoming order of Tests 1 and 3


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
    (U). A list of dicts is met if any of them is."""
    if not isinstance(rule, dict):
        return np.any([meets(kept, r) for r in rule], axis=0)
    need = np.array([0, rule.get("L", 0), rule.get("R", 0), rule.get("B", 0), rule.get("D", 0)])
    return ((kept >= need).all(axis=1) & (kept[:, L] <= rule.get("Lmax", 7)) & (kept[:, R] <= rule.get("Rmax", 7))
            & (kept[:, O] + kept[:, B] + kept[:, D] >= rule.get("U", 0)))


def bottom_table(n_bottom, hold, priority=PRIORITY):
    """Cards bottomed from each hand: the first ones of each type up to `hold` (a dict of
    counts) are set aside, and the rest go in the order of `priority`. If that is not
    enough, the cards set aside go in the same order."""
    held = np.minimum(HANDS, [hold.get(t, 0) for t in "OLRBD"])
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
    lib.simulation.

    The requirement applies to the hand that is left after bottoming. The last hand is kept
    whatever it has, and there is no mulligan to a hand with fewer cards than required."""
    def rule_at(a):
        return rules[min(a, len(rules) - 1)] if isinstance(rules, tuple) else rules

    def required(a):
        rule = rule_at(a)
        return rule if isinstance(rule, dict) else rule[0]

    for a in range(1, n_mulligans + 1):
        if 7 - cards_to_bottom(a) < sum(required(a).get(t, 0) for t in "LRBD"):
            n_mulligans = a - 1
            break
    keep = np.ones((n_mulligans + 1, len(HANDS)), dtype=np.bool_)
    bottom = np.zeros((n_mulligans + 1, len(HANDS), 5), dtype=np.int64)
    for a in range(n_mulligans + 1):
        bottom[a] = bottom_table(cards_to_bottom(a), hold or required(a), priority)
        if a < n_mulligans:
            keep[a] = meets(HANDS - bottom[a], rule_at(a))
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


@njit(parallel=True)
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


@njit(parallel=True)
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


@njit(parallel=True)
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
    gives: np.ndarray     # mana a ramp piece adds
    digs: np.ndarray      # ramp that draws a card and puts a land from hand (Explore)
    scry: np.ndarray      # scry or surveil before drawing
    answer: np.ndarray    # cheap protection or removal


def _cards(types, scry=None, answer=None):
    """Cards of the type model: ramp costs 2 and gives 1, every Bomb costs 5."""
    types = np.asarray(types, dtype=np.uint8)
    n = len(types)
    cost = np.select([(types == R) | (types == RAMP_LAND), types == B, types == D],
                     [COST_RAMP, COST_BOMB, 1], 0).astype(np.int64)
    cost[types == O] = other_costs(int(np.sum(types == O)))
    return Cards(types, cost, np.ones(n, dtype=np.int64), np.zeros(n, dtype=np.int64),
                 np.zeros(n, dtype=np.uint8) if scry is None else np.asarray(scry, dtype=np.uint8),
                 np.zeros(n, dtype=np.int64) if answer is None else np.asarray(answer, dtype=np.int64))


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


# Mana for which a Bomb is worth casting, where it is not its mana value: X spells with
# X = 3 (X = 2 for Awaken the Woods and Pest Infestation), Sicarian Infiltrator paying squad
# once (for less it makes no tokens), and Nissa paying life
BOMB_MANA = {"Multiple Choice": 4, "Sylvan Offering": 4, "Awaken the Woods": 4,
             "Pest Infestation": 5, "Sicarian Infiltrator": 5, "Nissa, Ascended Animist": 5}
DIGS = ("Explore", "Growth Spiral")


def real_deck(cut=(), add="", real_costs=False):
    """The real decklist, for `simulate`. `cut` are names of cards to remove, and `add` is a
    string with the types that take their place ("LLB"). The new cards are generic.

    With real_costs, Bombs need the mana of BOMB_MANA or their mana value, Sol Ring costs 1
    and gives 2, and Explore and Growth Spiral need a land. Otherwise every ramp piece costs
    2 and gives 1, and every Bomb costs 5, as in the type deck."""
    from lib.cards import load_deck
    cards, deck, types, scry = load_deck()
    deck, names = list(deck), [c["name"] for c in cards]
    if len(cut) != len(add):
        raise ValueError("Cut and added cards must be the same number")
    for k, name in enumerate(cut):                  # same position: comparable shuffles
        deck[deck.index(names.index(name))] = len(cards) + k
    types = np.concatenate([types, ["OLRBD".index(t) for t in add]]).astype(np.uint8)
    info = _cards(types, np.concatenate([scry, np.zeros(len(add), dtype=np.uint8)]),
                  [_is_answer(c) for c in cards] + [False] * len(add))
    info.cost[types == O] = np.median([_spell_cost(c) for c, t in zip(cards, types) if t == O])
    for i, c in enumerate(cards):
        if types[i] == O:
            info.cost[i] = _spell_cost(c)
        elif real_costs and types[i] == B:
            info.cost[i] = BOMB_MANA.get(c["name"], int(c["cmc"]))
        elif real_costs and types[i] == R:
            info.cost[i] = int(c["cmc"])
            info.gives[i] = 2 if c["name"] == "Sol Ring" else 1
            info.digs[i] = c["name"] in DIGS
    return np.array(deck, dtype=np.uint8), info


# --------------------------------------------------------------------------------------
# Monte Carlo up to turn 8
# --------------------------------------------------------------------------------------

GOLDEN = np.uint64(0x9E3779B97F4A7C15)
_PLAN = tuple(np.array(t, dtype=np.uint8) for t in ([1, 4], [1, 2], [1], [1, 3]))

# Columns of the per-game results
COLUMNS = 14
(DONE, HAND, LANDS4, RAMP4, USEFUL4, BOMBS6, MANA58, IDLE58, USEFUL8, COMMANDER,
 MULLIGANS, ANSWERS4, BOMBS4, KEPT) = range(COLUMNS)
NEVER = 99


@njit(inline='always')
def _mix(x):
    x = (x ^ (x >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9)
    x = (x ^ (x >> np.uint64(27))) * np.uint64(0x94D049BB133111EB)
    return x ^ (x >> np.uint64(31))


@njit(inline='always')
def _below(state, n):
    """Random integer in 0..n-1."""
    return np.int64(((_mix(state) >> np.uint64(32)) * np.uint64(n)) >> np.uint64(32))


@njit(inline='always')
def _shuffle(deck, start, stop, state):
    """Fisher-Yates from the top, only for positions start..stop-1."""
    for j in range(start, stop):
        state += GOLDEN
        r = j + _below(state, len(deck) - j)
        deck[j], deck[r] = deck[r], deck[j]
    return state


@njit
def _open(deck, base_deck, types, keep, bottom, hand_index, stream, hand):
    """Mulligan with a policy. Leaves the kept cards in `hand` and the library in
    deck[7:]. Returns the hand size, the number of mulligans, the row of HANDS with the
    seven cards seen and the random state."""
    for a in range(len(keep)):
        state = _mix(stream + np.uint64(a))    # own stream: comparable between decks
        deck[:] = base_deck
        state = _shuffle(deck, 0, 7, state)
        # Tangled Florahedron counts as a land if there is another ramp piece and as ramp if
        # there is none; if that hand is not a keep, the other way round
        other_ramp = False
        for k in range(7):
            other_ramp |= types[deck[k]] == R
        for as_type in ((L, R) if other_ramp else (R, L)):
            n = np.zeros(5, dtype=np.int64)
            flexible = 0
            for k in range(7):
                c = types[deck[k]]
                if c == RAMP_LAND:
                    c = as_type
                    flexible += 1
                elif c == FREE_DRAW:
                    c = D
                n[c] += 1
            i = hand_index[n[O], n[L], n[R], n[B]]
            if keep[a, i] or flexible == 0:
                break
        if keep[a, i]:
            break
    left = bottom[a, i].copy()
    away = np.zeros(7, dtype=np.bool_)
    for special in (False, True):              # plain cards go before the special ones
        for k in range(7):
            c = types[deck[k]]
            if (c == RAMP_LAND or c == FREE_DRAW) == special:
                if c == RAMP_LAND:
                    c = as_type
                elif c == FREE_DRAW:
                    c = D
                if left[c] > 0:
                    left[c] -= 1
                    away[k] = True
    size = 0
    for k in range(7):
        if not away[k]:
            hand[size] = deck[k]
            size += 1
    return size, a, i, state


@njit
def _dearest(hand, size, cards, code, mana):
    """Index in hand of the most expensive card of that type that can be paid, or -1."""
    best = -1
    for j in range(size):
        if cards.types[hand[j]] == code and cards.cost[hand[j]] <= mana:
            if best < 0 or cards.cost[hand[j]] > cards.cost[hand[best]]:
                best = j
    return best


@njit
def _best_ramp(hand, size, cards, mana):
    """Index in hand of the ramp piece to cast, or -1: the one that gives most mana first,
    then the ones that always work, and Tangled Florahedron last."""
    best, best_score = -1, -1
    for j in range(size):
        c = hand[j]
        if (cards.types[c] == R or cards.types[c] == RAMP_LAND) and cards.cost[c] <= mana:
            score = 0 if cards.types[c] == RAMP_LAND else 2 * cards.gives[c] - cards.digs[c]
            if score > best_score:
                best, best_score = j, score
    return best


@njit
def _next_play(hand, size, cards, turn, mana, commander, sources):
    """Index in hand of the next ramp piece or Other to cast, or -1. Ramp goes first while
    there would not be mana for a Bomb next turn. Others are only cast from turn 5, with the
    commander in play. With mana to look for a Bomb and cast it, draw spells go first."""
    if commander < turn and mana > COST_BOMB and count_type(hand, size, cards.types, D) > 0:
        return -1
    j = _best_ramp(hand, size, cards, mana) if sources < COST_BOMB else -1
    if j < 0 and turn > 4 and commander <= turn:
        j = _dearest(hand, size, cards, O, mana)
    if j < 0:
        j = _best_ramp(hand, size, cards, mana)
    return j


@njit
def _play(deck, hand, size, cards, plan, priority, out):
    """Play turns 1 to 8. Up to turn 4 it is the gameplan of lib.simulation; a plan that is
    late goes on instead of failing. The order of each turn is land, commander, Bombs, ramp
    and Others (see `_next_play`), and 1-mana draw spells with what is left."""
    types, scry = cards.types, cards.scry
    pos = 7
    lands = ramp = 0
    out[DONE] = out[COMMANDER] = NEVER
    for turn in range(1, HORIZON + 1):
        step = min(turn - 1, 3)
        hand[size] = deck[pos]
        size += 1
        pos += 1
        size, pos = cast_draw(hand, size, deck, pos, types, FREE_DRAW, scry, plan, step, -1, priority)

        # --- Land drop ---
        played = tapped = False
        if turn == 1:                          # same use of Tangled Florahedron as play_games
            n_land = count_type(hand, size, types, L)
            if n_land == 0 or (count_type(hand, size, types, R) > 0 and
                               (n_land < 4 or count_type(hand, size, types, D) == 0)):
                size, tapped = play_card(hand, size, types, RAMP_LAND)
                played = tapped
        if not played:
            size, played = play_card(hand, size, types, L)
        lands += played
        mana = lands + ramp - tapped

        # --- Spells ---
        new_ramp = spent = 0
        while True:
            if out[COMMANDER] == NEVER and mana >= COST_COMMANDER:
                out[COMMANDER] = turn
                mana -= COST_COMMANDER
            j = _dearest(hand, size, cards, B, mana) if out[COMMANDER] <= turn else -1
            if j < 0:
                j = _next_play(hand, size, cards, turn, mana, out[COMMANDER], lands + ramp + new_ramp)
            if j >= 0:
                c = hand[j]
                mana -= cards.cost[c]
                hand[j:size - 1] = hand[j + 1:size]
                size -= 1
                if types[c] == B:
                    spent += cards.cost[c]
                    out[DONE] = min(out[DONE], turn)
                    out[BOMBS6] += turn <= 6
                elif types[c] == O:
                    spent += cards.cost[c]
                elif cards.digs[c]:                     # Explore: a card and an extra land drop
                    hand[size] = deck[pos]
                    size += 1
                    pos += 1
                    size, found = play_card(hand, size, types, L)
                    lands += found
                    mana += found
                elif cards.gives[c] > 1 and turn > 1:   # Sol Ring: its mana is there at once
                    ramp += cards.gives[c]
                    mana += cards.gives[c]
                else:
                    new_ramp += cards.gives[c]
                continue
            if mana >= 1 and count_type(hand, size, types, D) > 0:
                size, pos = cast_draw(hand, size, deck, pos, types, D, scry, plan, step, 1, priority)
                size, pos = cast_draw(hand, size, deck, pos, types, FREE_DRAW, scry, plan, step, 1, priority)
                mana -= 1
                if not played:                          # it may have found the land drop
                    size, played = play_card(hand, size, types, L)
                    lands += played
                    mana += played
                continue
            break
        ramp += new_ramp

        # --- Records ---
        if turn > 4:
            out[MANA58] += spent
            out[IDLE58] += spent == 0
        if turn == 4 or turn == HORIZON:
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


@njit(parallel=True)
def _simulate(n_sim, base_deck, cards, keep, bottom, hand_index, plan, priority, seed):
    out = np.zeros((n_sim, COLUMNS), dtype=np.int16)
    chunk = 4096
    root = _mix(np.uint64(seed) * GOLDEN)
    for c in prange((n_sim + chunk - 1) // chunk):
        deck = np.empty_like(base_deck)
        hand = np.empty(48, dtype=base_deck.dtype)
        for i in range(c * chunk, min((c + 1) * chunk, n_sim)):
            stream = _mix(root + np.uint64(i)) & ~np.uint64(15)
            size, mulligans, seen, state = _open(deck, base_deck, cards.types, keep, bottom, hand_index, stream, hand)
            out[i, HAND] = size
            out[i, MULLIGANS] = mulligans
            out[i, KEPT] = seen
            _shuffle(deck, 7, 7 + 32, state)
            _play(deck, hand, size, cards, plan, priority, out[i])
    return out


def simulate(deck, policy, n_sim=1_000_000, seed=2026):
    """Per-game results (columns DONE, HAND, ...). `deck` is a row of counts or the output
    of `type_deck` or `real_deck`.

    Game i of a seed sees the same random numbers whatever the deck and the policy, so
    differences between two calls are much more precise than each result."""
    base_deck, cards = deck if isinstance(deck, tuple) else type_deck(deck)
    return _simulate(n_sim, base_deck, cards, policy[0], policy[1], HAND_INDEX, _PLAN, PRIORITY, seed)


HAND_METRICS = ("T4g3", "T5", "B2", "T4")     # last axis of hand_values


@njit(parallel=True)
def _hand_values(n_sim, cards, hands, bottoms, wanted, plan, priority, seed):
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
                    _shuffle(deck, 7, 7 + 32, state)
                    result[:] = 0
                    _play(deck, hand, size, cards, plan, priority, result)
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
    return _hand_values(n_sim, cards, HANDS, _BOTTOMS, wanted, _PLAN, PRIORITY, seed)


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


def per_game(games, key):
    """Value of a metric in each game, in points if it is a percentage."""
    label, f = METRICS[key]
    return f(games) * (100.0 if "%" in label else 1.0)


def summary(games, keys=tuple(METRICS)):
    return {k: float(np.mean(per_game(games, k))) for k in keys}

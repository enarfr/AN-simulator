"""Turns 1 to 8 with the real deck, following the landfall cards and the expensive ones.

The first four turns are those of lib.optimization and give the same rates. From turn 5 on, the mana
goes to the most expensive threat that can be paid, whether it is tagged as a Bomb or not, and then
to ramp. Counterspells, removal and protection stay in hand, because there are no opponents. With
`landfall_first`, the landfall cards go before any other threat, from the turn after the commander.
"""
import sys
from pathlib import Path
from typing import NamedTuple

import numpy as np
from numba import njit, prange

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.cards import load_deck
from lib.optimization import (B, D, FREE_DRAW, GOLDEN, HAND_INDEX, L, O, PRIORITY, R, RAMP_LAND, _PLAN, _best_ramp,
                              _mix, _open, _shuffle, cast_draw, count_type, play_card, real_deck, rule_policy)

TURNS, NEVER = 8, 99
# The mulligan recommended in the report
SEVEN = [{"L": 2, "R": 1, "B": 1}, {"L": 3, "Lmax": 4, "R": 1, "Rmax": 1}]
RULE = rule_policy((SEVEN, SEVEN, [{"L": 2, "R": 1}, {"L": 3, "B": 1}], [{"L": 2}, {"L": 1, "R": 1}], {}),
                   n_mulligans=4, priority=(R, L, O, D, B), hold={"L": 3, "R": 1, "B": 1})

LAND_RAMP = {"Farseek", "Nature's Lore", "Rampant Growth", "Three Visits", "Sakura-Tribe Elder", "Planar Genesis"}
FROM_HAND = {"Explore", "Growth Spiral"}                # a card, and an extra land if there is one in hand
OTHER_RAMP = {"Sol Ring", "Lotus Cobra", "Twitching Doll", "Fanatic of Rhonas", "Ilysian Caryatid", "Fertile Ground"}
PAYOFFS = {"Scute Swarm", "Rampaging Baloths", "Avenger of Zendikar"}       # landfall that fills the board
EXPENSIVE = ("Gruff Triplets", "Rampaging Baloths", "Season of Weaving", "Avenger of Zendikar", "Hornet Queen",
             "Koma, Cosmos Serpent", "Somberwald Beastmaster", "Craterhoof Behemoth", "Ezuri's Predation")
REACTIVE = {"An Offer You Can't Refuse", "Counterspell", "Heroic Intervention", "Mana Leak", "Negate", "Three Steps Ahead",
            "Cyclonic Rift", "Beast Within", "Rapid Hybridization", "Kenrith's Transformation"}

# Columns of the results of each game. The mana of turn t is in MANA + t
(DONE, COMMANDER, USEFUL4, LAND_RAMP4, FROM_HAND4, OTHER_RAMP4, PAYOFF, FALLS7, LATE_RAMP, LATE_FALLS, MANA) = range(11)
COLUMNS = MANA + TURNS + 1


class Extra(NamedTuple):
    """What this model adds to the cards of lib.optimization."""
    brings: np.ndarray    # ramp that puts a land from the library into play
    payoff: np.ndarray    # landfall card that fills the board
    threat: np.ndarray    # Other that is cast as soon as it can be paid
    track: np.ndarray     # row in EXPENSIVE, or -1


def late_deck(cut=(), add=()):
    """The real deck without the cards of `cut`, and with those of `add` in their place: a type for a
    generic card ("L", "R", "B", "O"), or (type, mana, landfall) for a given one. A new "R" brings a land."""
    add = [(a, None, False) if isinstance(a, str) else a for a in add]
    deck, info = real_deck(list(cut), "".join(a[0] for a in add), real_costs=True)
    names = [c["name"] for c in load_deck()[0]] + [None] * len(add)
    extra = Extra(np.array([n in LAND_RAMP for n in names]), np.array([n in PAYOFFS for n in names]),
                  np.array([n is not None and n not in REACTIVE for n in names]),
                  np.array([EXPENSIVE.index(n) if n in EXPENSIVE else -1 for n in names]))
    for k, (kind, mana, landfall) in enumerate(add, len(names) - len(add)):
        extra.brings[k] = kind == "R"
        extra.payoff[k] = landfall
        if mana is not None:
            info.cost[k] = mana
    return deck, info, extra


@njit
def _dearest(hand, size, cards, extra, mana, late, landfall_first):
    """Position of the most expensive Bomb that can be paid, or -1. If `late`, also the other threats.
    Between two that cost the same, the landfall card goes first, and then the Bomb."""
    best, best_score = -1, -1
    for j in range(size):
        c = hand[j]
        if (cards.types[c] == B or (late and cards.types[c] == O and extra.threat[c])) and cards.cost[c] <= mana:
            score = 4 * cards.cost[c] + (cards.types[c] == B)
            if extra.payoff[c]:
                score += 100 if landfall_first else 2 * late
            if score > best_score:
                best, best_score = j, score
    return best


@njit
def _play(deck, hand, size, cards, extra, landfall_first, out, seen, could):
    types, scry = cards.types, cards.scry
    pos, lands, ramp, payoffs = 7, 0, 0, 0
    out[DONE] = out[COMMANDER] = out[PAYOFF] = NEVER
    seen[:], could[:] = NEVER, NEVER
    for turn in range(1, TURNS + 1):
        step, late = min(turn - 1, 3), turn > 4
        hand[size] = deck[pos]
        size, pos = size + 1, pos + 1
        size, pos = cast_draw(hand, size, deck, pos, types, FREE_DRAW, scry, _PLAN, step, -1, PRIORITY)
        falls = 0                              # lands that enter this turn with a landfall card in play

        played = tapped = False
        if turn == 1:                          # Tangled Florahedron as a land, as in lib.optimization
            n_land = count_type(hand, size, types, L)
            if n_land == 0 or (count_type(hand, size, types, R) > 0 and
                               (n_land < 4 or count_type(hand, size, types, D) == 0)):
                size, tapped = play_card(hand, size, types, RAMP_LAND)
                played = tapped
        if not played:
            size, played = play_card(hand, size, types, L)
        lands += played
        mana = lands + ramp - tapped
        falls += played and payoffs > 0
        waiting = played and payoffs == 0      # this land can still wait for a landfall card
        before = mana - played                 # what could be paid without it
        out[MANA + turn] = mana
        for j in range(size):
            k = extra.track[hand[j]]
            if k >= 0:
                seen[k] = min(seen[k], turn)
                if cards.cost[hand[j]] <= mana:
                    could[k] = min(could[k], turn)

        new_ramp = paid = 0
        while True:
            if out[COMMANDER] == NEVER and mana >= 4:
                out[COMMANDER] = turn
                mana, paid = mana - 4, paid + 4
            j = -1
            if out[COMMANDER] <= turn and not (late and lands + ramp + new_ramp < 5):
                j = _dearest(hand, size, cards, extra, mana, late, landfall_first)
            # with mana to look for a Bomb and cast it, draw spells go before ramp
            if j < 0 and not (out[COMMANDER] < turn and mana > 5 and count_type(hand, size, types, D) > 0):
                j = _best_ramp(hand, size, cards, mana)
                if j < 0 and out[COMMANDER] <= turn:
                    j = _dearest(hand, size, cards, extra, mana, late, landfall_first)
            if j >= 0:
                c = hand[j]
                mana, paid = mana - cards.cost[c], paid + cards.cost[c]
                hand[j:size - 1] = hand[j + 1:size]
                size -= 1
                if types[c] == B:
                    out[DONE] = min(out[DONE], turn)
                if types[c] == B or types[c] == O:
                    if extra.payoff[c]:
                        falls += waiting and paid <= before
                        waiting = False
                        payoffs += 1
                        out[PAYOFF] = min(out[PAYOFF], turn)
                elif cards.digs[c]:            # Explore: a card and an extra land drop
                    hand[size] = deck[pos]
                    size, pos = size + 1, pos + 1
                    size, found = play_card(hand, size, types, L)
                    lands, mana = lands + found, mana + found
                    falls += found and payoffs > 0
                    if 4 < turn < 8:
                        out[LATE_RAMP] += 1
                        out[LATE_FALLS] += found and payoffs > 0
                elif cards.gives[c] > 1 and turn > 1:      # Sol Ring: its mana is there at once
                    ramp, mana = ramp + cards.gives[c], mana + cards.gives[c]
                else:
                    new_ramp += cards.gives[c]
                    falls += extra.brings[c] and payoffs > 0
                    if extra.brings[c] and 4 < turn < 8:
                        out[LATE_RAMP] += 1
                        out[LATE_FALLS] += payoffs > 0
                continue
            if mana >= 1 and count_type(hand, size, types, D) > 0:
                size, pos = cast_draw(hand, size, deck, pos, types, D, scry, _PLAN, step, 1, PRIORITY)
                size, pos = cast_draw(hand, size, deck, pos, types, FREE_DRAW, scry, _PLAN, step, 1, PRIORITY)
                mana, paid = mana - 1, paid + 1
                if not played:                 # it may have found the land drop
                    size, played = play_card(hand, size, types, L)
                    lands, mana = lands + played, mana + played
                    falls += played and payoffs > 0
                continue
            break
        ramp += new_ramp
        out[FALLS7] += falls if turn <= 7 else 0
        if turn == 4:
            for j in range(size):
                c = hand[j]
                if types[c] == R or types[c] == RAMP_LAND:
                    out[LAND_RAMP4 if extra.brings[c] else FROM_HAND4 if cards.digs[c] else OTHER_RAMP4] += 1
                else:
                    out[USEFUL4] += types[c] != L


@njit(parallel=True)
def _games(n, base, cards, extra, keep, bottom, landfall_first, seed):
    out = np.zeros((n, COLUMNS), dtype=np.int16)
    seen, could = np.zeros((n, len(EXPENSIVE)), dtype=np.int8), np.zeros((n, len(EXPENSIVE)), dtype=np.int8)
    chunk = 4096
    root = _mix(np.uint64(seed) * GOLDEN)
    for c in prange((n + chunk - 1) // chunk):
        deck, hand = np.empty_like(base), np.empty(48, dtype=base.dtype)
        for i in range(c * chunk, min((c + 1) * chunk, n)):
            stream = _mix(root + np.uint64(i)) & ~np.uint64(15)
            size, _, _, state = _open(deck, base, cards.types, keep, bottom, HAND_INDEX, stream, hand)
            _shuffle(deck, 7, 7 + 32, state)
            _play(deck, hand, size, cards, extra, landfall_first, out[i], seen[i], could[i])
    return out, seen, could


def play_games(deck, n=1_000_000, seed=2026, policy=RULE, landfall_first=False):
    """Results of each game, and for each card of EXPENSIVE the turn when it is first in hand and the
    turn when it could first be paid."""
    base, cards, extra = deck
    return _games(n, base, cards, extra, policy[0], policy[1], landfall_first, seed)

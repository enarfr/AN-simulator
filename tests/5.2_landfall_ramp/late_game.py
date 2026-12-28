"""Turns 1 to 8 with the real deck, following the landfall cards and the expensive ones.

The first four turns are those of lib.optimization and give the same rates, with the same mana (the colours
of each land and spell, and the lands that enter tapped) and the same draw spells. From turn 5 on, the mana goes to the most expensive
threat that can be paid, whether it is tagged as a Bomb or not, and then to ramp. Counterspells, removal and
protection stay in hand, because there are no opponents. With `landfall_first`, the landfall cards go before
any other threat, from the turn after the commander.
"""
import sys
from pathlib import Path
from typing import NamedTuple

import numpy as np
from numba import prange

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.cards import load_deck
from lib import mana as m
from lib.compiled import in_game, on_disk
from lib.draw import LAST, LIBRARY, cast_free, cast_spell, new_notes, shuffle, shuffle_library
from lib.mana import (GOLDEN, Board, _mix, cast_ramp, choose_ramp, count, lands_of_hand, new_memory, pay, pay_card, pay_commander,
                      price, put_best_land, sources, start_turn, total, turn_mana, unit)
from lib.optimization import (B, COST_BOMB, D, FREE_DRAW, HAND_INDEX, L, O, R, RAMP_LAND, _draw_spell, _new_board, _open,
                              _ramp_land, _turn_1_draw, count_type, leave, real_deck, rule_policy)

TURNS, NEVER = 8, 99
# The mulligan recommended in the report
SEVEN = [{"L": 2, "R": 1, "B": 1}, {"L": 3, "Lmax": 4, "R": 1, "Rmax": 1}]
RULE = rule_policy((SEVEN, SEVEN, [{"L": 2, "R": 1}, {"L": 3, "B": 1}], [{"L": 2}, {"L": 1, "R": 1}], {}),
                   n_mulligans=4, priority=(R, L, O, D, B), hold={"L": 3, "R": 1, "B": 1})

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
    payoff: np.ndarray    # landfall card that fills the board
    threat: np.ndarray    # Other that is cast as soon as it can be paid
    track: np.ndarray     # row in EXPENSIVE, or -1


def late_deck(cut=(), add=(), landfall=0):
    """The real deck without the cards of `cut`, and with those of `add` in their place, as in `real_deck`.
    The first `landfall` cards of `add` are landfall cards."""
    deck, info = real_deck(list(cut), list(add), real_costs=True)
    names = [c["name"] for c in load_deck()[0]]
    names += [a if isinstance(a, str) and len(a) > 1 else None for a in add]                # None: a generic card
    extra = Extra(np.array([n in PAYOFFS for n in names]), np.array([n is not None and n not in REACTIVE for n in names]),
                  np.array([EXPENSIVE.index(n) if n in EXPENSIVE else -1 for n in names]))
    extra.payoff[len(names) - len(add):][:landfall] = True
    return deck, info, extra


@in_game
def _threat(hand, size, cards, extra, pool, turn, landfall_first):
    """Position of the most expensive Bomb that can be paid, or -1. From turn 5 on, also the other threats.
    Between two that cost the same, the landfall card goes first, and then the Bomb, but an X spell goes after another Bomb."""
    best, best_score, late = -1, -1, turn > 4
    for j in range(size):
        c = hand[j]
        if cards.types[c] == B or (late and cards.types[c] == O and extra.threat[c]):
            score = 8 * price(pool, cards, c) + 2 * (cards.types[c] == B) - cards.short[c]
            if extra.payoff[c]:
                score += 200 if landfall_first else 4 * late
            if score > best_score and pay_card(pool, cards, c).free >= 0:
                best, best_score = j, score
    return best


@in_game
def _spare_ramp(cards, c):
    """Column of a ramp piece that is left in hand: it brings a land from the library, from the hand, or none."""
    rule = cards.mana[c, m.RULE]
    return LAND_RAMP4 if rule == m.SEARCH or rule == m.TOP_FOUR else FROM_HAND4 if rule == m.FROM_HAND else OTHER_RAMP4


@in_game
def _play(deck, hand, size, cards, extra, landfall_first, board, state, memory, notes, out, seen, could):
    types = cards.types
    pos, known, stars, payoffs = np.int64(7), np.int64(0), np.int64(0), 0      # `known` and `stars`, as in lib.optimization
    out[DONE] = out[COMMANDER] = out[PAYOFF] = NEVER
    for k in range(len(EXPENSIVE)):
        seen[k] = could[k] = NEVER
    for turn in range(1, TURNS + 1):
        late, place = turn > 4, LAST + 1
        board = start_turn(board)
        # what a draw spell left for this turn, as in lib.optimization: its card, and mana of any colour, only for a turn
        old, stars, owed = stars, count(board.rest, m.STARS), count(board.rest, m.OWED)
        board = Board(board.now, board.later,
                      board.rest + unit(m.FILTERS) * (stars - old) - unit(m.STARS) * stars - unit(m.OWED) * owed)
        for _ in range(1 + owed):
            hand[size] = deck[pos]
            size, pos = size + 1, pos + 1
        if turn == 1 and count_type(hand, size, types, FREE_DRAW) > 0:           # Gitaxian Probe may wait for turn 2
            place = _turn_1_draw(hand, size, deck, pos, cards, board, memory)
        size, pos, known, board = cast_free(hand, size, deck, pos, known, cards, board, place)

        played = False
        if turn == 1:                          # Tangled Florahedron as a land, as in lib.optimization
            j = _ramp_land(hand, size, types)
            if j >= 0:
                board = Board(board.now, board.later + unit(cards.mana[hand[j], m.MAKES]), board.rest + unit(m.LANDS))
                size, played = leave(hand, size, j), True
        pool = without = turn_mana(board)      # `without` is the mana without the land of this turn
        untouched, falls, waiting = True, 0, 0
        lands = 0 if played else lands_of_hand(hand, size, deck, pos, board, memory)
        played |= lands > 0
        while True:
            if lands > 0:
                entered, before = count(board.rest, m.FALLS), pos
                size, pos, board, pool, state = put_best_land(lands, hand, size, deck, pos, cards, board, pool, untouched,
                                                              out[COMMANDER] < NEVER, state, memory)
                lands, entered = 0, count(board.rest, m.FALLS) - entered
                if pos > before and known > before:
                    state, known = shuffle_library(deck, pos, state), 0
                if payoffs > 0:                # lands that enter this turn with a landfall card in play
                    falls += entered
                elif untouched:                # this one can still wait for a landfall card
                    waiting = entered
            if untouched:
                out[MANA + turn] = total(pool)
                for j in range(size):
                    k = extra.track[hand[j]]
                    if k >= 0:
                        seen[k] = min(seen[k], turn)
                        if pay_card(pool, cards, hand[j]).free >= 0:
                            could[k] = min(could[k], turn)
            if total(pool) == 0:
                break
            untouched = False
            if out[COMMANDER] == NEVER:
                rest = pay_commander(pool, cards)
                if rest.free >= 0:
                    out[COMMANDER] = turn
                    pool = rest
                    if without.free >= 0:
                        without = pay_commander(without, cards)
            j, ready = -1, out[COMMANDER] <= turn
            if ready and not (late and sources(board) < COST_BOMB):
                j = _threat(hand, size, cards, extra, pool, turn, landfall_first)
            # with mana to look for a Bomb and cast it, draw spells go before ramp
            look = out[COMMANDER] < turn and total(pool) > COST_BOMB and _draw_spell(hand, size, cards, board, pool) >= 0
            if j < 0 and not look:
                j = choose_ramp(hand, size, cards, deck, pos, board, pool, ready, memory)
                if j < 0 and ready:
                    j = _threat(hand, size, cards, extra, pool, turn, landfall_first)
            draws = j < 0
            if draws:
                j = _draw_spell(hand, size, cards, board, pool)
                if j < 0:
                    break
            c = hand[j]
            cost, green, blue = price(pool, cards, c), cards.mana[c, m.NEEDS_GREEN], cards.mana[c, m.NEEDS_BLUE]
            pool = pay(pool, cost, green, blue)
            if without.free >= 0:              # the same cost, although there is less mana
                without = pay(without, cost, green, blue)
            if draws:
                size, pos, known, board, state = cast_spell(j, hand, size, deck, pos, known, cards, board, pool, played, turn,
                                                            out[COMMANDER] < NEVER, state, notes)
                size, pos, known, board = cast_free(hand, size, deck, pos, known, cards, board, place)
                if not played:                 # it may have found the land drop
                    lands = lands_of_hand(hand, size, deck, pos, board, memory)
                    played = lands > 0
                continue
            size = leave(hand, size, j)
            if types[c] == B or types[c] == O:
                if types[c] == B:
                    out[DONE] = min(out[DONE], turn)
                if extra.payoff[c]:
                    if without.free >= 0:
                        falls += waiting
                    waiting = 0
                    payoffs += 1
                    out[PAYOFF] = min(out[PAYOFF], turn)
            else:
                size, pos, board, pool, lands = cast_ramp(c, hand, size, deck, pos, board, pool, memory)
                if _spare_ramp(cards, c) != OTHER_RAMP4 and 4 < turn < 8:
                    out[LATE_RAMP] += 1
                    out[LATE_FALLS] += lands > 0 and payoffs > 0
        out[FALLS7] += falls if turn <= 7 else 0
        if turn == 4:
            for j in range(size):
                c = hand[j]
                if types[c] == R or types[c] == RAMP_LAND:
                    out[_spare_ramp(cards, c)] += 1
                else:
                    out[USEFUL4] += types[c] != L


@on_disk
def _games(n, base, cards, extra, keep, bottom, landfall_first, seed):
    out = np.zeros((n, COLUMNS), dtype=np.int16)
    seen, could = np.zeros((n, len(EXPENSIVE)), dtype=np.int8), np.zeros((n, len(EXPENSIVE)), dtype=np.int8)
    chunk = 4096
    root = _mix(np.uint64(seed) * GOLDEN)
    for c in prange((n + chunk - 1) // chunk):
        deck, hand = np.empty_like(base), np.empty(48, dtype=base.dtype)
        memory, notes = new_memory(cards), new_notes(cards)
        for i in range(c * chunk, min((c + 1) * chunk, n)):
            stream = _mix(root + np.uint64(i)) & ~np.uint64(15)
            size, _, _, state = _open(deck, base, cards, keep, bottom, HAND_INDEX, 0, stream, hand)
            state = shuffle(deck, 7, 7 + LIBRARY, state)
            _play(deck, hand, size, cards, extra, landfall_first, _new_board(stream), state, memory, notes, out[i],
                  seen[i], could[i])
    return out, seen, could


def play_games(deck, n=1_000_000, seed=2026, policy=RULE, landfall_first=False):
    """Results of each game, and for each card of EXPENSIVE the turn when it is first in hand and the
    turn when it could first be paid."""
    base, cards, extra = deck
    return _games(n, base, cards, extra, policy[0], policy[1], landfall_first, seed)

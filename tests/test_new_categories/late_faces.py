"""What do the expensive faces of the spell-lands do late in the game?

    python tests/test_new_categories/late_faces.py

Turntimber Symbiosis: what there is in the top seven cards. Sea Gate Restoration: how many cards it draws.
The games are those of lib.optimization (no colours), which also casts the Others from turn 5. One Other is
marked as the card, never cast, and only the games that hold it are counted. A minute.
"""
import sys
from math import comb
from pathlib import Path

import numpy as np
from numba import njit, prange

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.cards import load_deck
from lib.optimization import (B, COST_COMMANDER, D, FREE_DRAW, GOLDEN, HAND_INDEX, L, NEVER, O, PRIORITY, R, RAMP_LAND,
                              _PLAN, _dearest, _mix, _next_play, _open, _shuffle, cast_draw, count_type, play_card,
                              real_deck, rule_policy)

N = 1_000_000
SEVEN = [{"L": 2, "R": 1, "B": 1}, {"L": 3, "Lmax": 4, "R": 1, "Rmax": 1}]
RULE = rule_policy((SEVEN, SEVEN, [{"L": 2, "R": 1}, {"L": 3, "B": 1}], [{"L": 2}, {"L": 1, "R": 1}], {}),
                   n_mulligans=4, priority=(R, L, O, D, B), hold={"L": 3, "R": 1, "B": 1})
MARK = "Rhystic Study"                       # its place is that of the spell-land
BOMBS = {"Deep Forest Hermit", "Hornet Queen", "Octomancer", "Scute Swarm", "Sicarian Infiltrator", "Tendershoot Dryad"}
THREATS = {"Avenger of Zendikar", "Craterhoof Behemoth", "Gruff Triplets", "Koma, Cosmos Serpent", "Rampaging Baloths",
           "Somberwald Beastmaster"}
OTHERS = {"Toski, Bearer of Secrets", "Ohran Frostfang"}


@njit
def _late(deck, hand, size, cards, mark, group, out):
    """Turns 1 to 8 of lib.optimization. For turns 6, 7 and 8, before casting anything: mana, cards in hand,
    whether the marked card is there, and how many of the next seven cards are of each group."""
    types, pos, lands, ramp, commander = cards.types, 7, 0, 0, NEVER
    for turn in range(1, 9):
        step = min(turn - 1, 3)
        hand[size] = deck[pos]
        size, pos = size + 1, pos + 1
        size, pos = cast_draw(hand, size, deck, pos, types, FREE_DRAW, cards.scry, _PLAN, step, -1, PRIORITY)
        played = tapped = False
        if turn == 1:
            n = count_type(hand, size, types, L)
            if n == 0 or (count_type(hand, size, types, R) > 0 and (n < 4 or count_type(hand, size, types, D) == 0)):
                size, tapped = play_card(hand, size, types, RAMP_LAND)
                played = tapped
        if not played:
            size, played = play_card(hand, size, types, L)
        lands += played
        mana = lands + ramp - tapped
        if turn >= 6:
            row = out[turn - 6]
            row[0], row[1] = mana, size
            for j in range(size):
                row[2] |= hand[j] == mark
            for k in range(pos, pos + 7):
                for g in range(3):
                    row[3 + g] += group[deck[k]] == g + 1
        new = 0
        while True:
            if commander == NEVER and mana >= COST_COMMANDER:
                commander = turn
                mana -= COST_COMMANDER
            j = _dearest(hand, size, cards, B, mana) if commander <= turn else -1
            if j < 0:
                j = _next_play(hand, size, cards, turn, mana, commander, lands + ramp + new)
            if j >= 0:
                c = hand[j]
                mana -= cards.cost[c]
                hand[j:size - 1] = hand[j + 1:size]
                size -= 1
                if types[c] == R or types[c] == RAMP_LAND:
                    if cards.digs[c]:
                        hand[size] = deck[pos]
                        size, pos = size + 1, pos + 1
                        size, found = play_card(hand, size, types, L)
                        lands += found
                        mana += found
                    elif cards.gives[c] > 1 and turn > 1:
                        ramp += cards.gives[c]
                        mana += cards.gives[c]
                    else:
                        new += cards.gives[c]
                continue
            if mana >= 1 and count_type(hand, size, types, D) > 0:
                size, pos = cast_draw(hand, size, deck, pos, types, D, cards.scry, _PLAN, step, 1, PRIORITY)
                size, pos = cast_draw(hand, size, deck, pos, types, FREE_DRAW, cards.scry, _PLAN, step, 1, PRIORITY)
                mana -= 1
                if not played:
                    size, played = play_card(hand, size, types, L)
                    lands += played
                    mana += played
                continue
            break
        ramp += new


@njit(parallel=True)
def _run(n, base, cards, keep, bottom, mark, group, seed):
    out = np.zeros((n, 3, 6), dtype=np.int16)
    root = _mix(np.uint64(seed) * GOLDEN)
    chunk = 4096
    for c in prange((n + chunk - 1) // chunk):
        deck, hand = np.empty_like(base), np.empty(48, dtype=base.dtype)
        for i in range(c * chunk, min((c + 1) * chunk, n)):
            stream = _mix(root + np.uint64(i)) & ~np.uint64(15)
            size, _, _, state = _open(deck, base, cards.types, keep, bottom, HAND_INDEX, stream, hand)
            _shuffle(deck, 7, 7 + 48, state)
            _late(deck, hand, size, cards, mark, group, out[i])
    return out


def study(label, cut=(), add="", new_creatures=0):
    """`new_creatures`: how many of the new Bombs, the first of `add`, are creatures."""
    names = [c["name"] for c in load_deck()[0]]
    base, cards = real_deck(list(cut), add, real_costs=True)
    mark = names.index(MARK)
    cards.cost[mark] = 99
    group = np.zeros(len(cards.types), dtype=np.int64)
    for i, name in enumerate(names):
        group[i] = 1 if name in BOMBS else 2 if name in THREATS else 3 if name in OTHERS else 0
    for k, kind in enumerate(add):
        if kind == "B":
            cards.cost[len(names) + k] = 4
            group[len(names) + k] = k < new_creatures
    out = _run(N, base, cards, RULE[0], RULE[1], mark, group, 2026)
    in_deck = np.bincount(group[base], minlength=4)
    print(f"\n{label}: creature Bombs {in_deck[1]}, late threats {in_deck[2]}, Toski and Frostfang {in_deck[3]}")
    exact = lambda k: 100 * (1 - comb(99 - k, 7) / comb(99, 7))
    print("  exact, any 7 cards of 99:", *(round(exact(k), 1) for k in np.cumsum(in_deck[1:])))
    for t in range(3):
        held = out[:, t, 2] == 1
        ready = held & (out[:, t, 0] >= 7)
        top, draws = out[ready, t, 3:], out[ready, t, 1]      # the hand without the card, plus one
        print(f"  turn {t + 6}: 7 mana {100 * ready.sum() / held.sum():.1f}% | in the top seven: a Bomb "
              f"{100 * np.mean(top[:, 0] > 0):.1f}, a Bomb or late threat {100 * np.mean(top[:, :2].sum(1) > 0):.1f}, "
              f"or Toski or Frostfang {100 * np.mean(top.sum(1) > 0):.1f} | Sea Gate draws {draws.mean():.1f} on average, "
              f"3 or more in {100 * np.mean(draws >= 3):.0f}%, 5 or more in {100 * np.mean(draws >= 5):.0f}%")


study("Today's deck")
study("The ten changes", ["Koma, Cosmos Serpent", "Gruff Triplets", "Fertile Ground", "Kenrith's Transformation",
                          "Rapid Hybridization", "Ilysian Caryatid"], "BBBBBL", new_creatures=1)     # Biowaste Blob

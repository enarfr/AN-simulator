#!/usr/bin/env python3
"""Card-draw probabilities for a 99-card deck, to check the numbers of a video.

    odds.py 8 12                     chance of having seen 1+ of 8 or of 12 copies, by turn
    odds.py 12 --least 2             the same for 2 or more
    odds.py --need 70 --turn 4       copies needed for a 70% chance by turn 4
    odds.py --each 12 12 12          one or more of every group, by turn
    odds.py --lands 36 38 40         land drops, flood and "hot garbage" with those lands
    odds.py --keep 36 12             keepable hands of the ramp video, with 36 lands and 12 ramp

Turn 0 is the opening hand of 7. You draw on turn 1 too, as in any game of Commander, so by
turn T you have seen 7 + T cards. Mulligans and draw spells are left out, except in --keep.
"""
import argparse
from itertools import combinations
from math import comb

DECK = 99


def at_least(k, copies, seen, deck=DECK):
    """Chance of k or more of `copies` among `seen` cards."""
    return 1 - sum(comb(copies, i) * comb(deck - copies, seen - i) for i in range(k)) / comb(deck, seen)


def each(groups, seen, deck=DECK):
    """Chance of one or more of every group (groups without cards in common)."""
    total = 0
    for n in range(len(groups) + 1):
        for missing in combinations(groups, n):
            total += (-1) ** n * comb(deck - sum(missing), seen)
    return total / comb(deck, seen)


def hot_garbage(lands, cost):
    """Chance that ramp of that cost ends up no better than a land: one of the land drops of
    the two turns after casting it is missing."""
    turn = cost + 2
    return 1 - at_least(turn, lands, 7 + turn)


def keepable(lands, ramp, hands=4):
    """2 lands with 1 or 2 ramp, or 3 lands with 0 or 1, in up to `hands` hands of 7."""
    good = sum(comb(lands, l) * comb(ramp, r) * comb(DECK - lands - ramp, 7 - l - r)
               for l, r in ((2, 1), (2, 2), (3, 0), (3, 1))) / comb(DECK, 7)
    return 1 - (1 - good) ** hands


def table(head, rows):
    width = max(len(str(r[0])) for r in rows + [head])
    for row in [head] + rows:
        print(str(row[0]).ljust(width), *(f"{x:.1f}".rjust(6) if isinstance(x, float) else str(x).rjust(6)
                                          for x in row[1:]))


def main():
    ask = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ask.add_argument("copies", type=int, nargs="*")
    ask.add_argument("--least", type=int, default=1, metavar="K")
    ask.add_argument("--turn", type=int, default=4, help="for --need")
    ask.add_argument("--need", type=float, metavar="PERCENT")
    ask.add_argument("--each", type=int, nargs="+", metavar="COPIES")
    ask.add_argument("--lands", type=int, nargs="+")
    ask.add_argument("--keep", type=int, nargs=2, metavar=("LANDS", "RAMP"))
    a = ask.parse_args()
    turns = range(0, 11)
    head = ["", *(f"T{t}" for t in turns)]
    if a.copies:
        table([f"{a.least}+ of", *head[1:]],
              [[n, *(100 * at_least(a.least, n, 7 + t) for t in turns)] for n in a.copies])
    if a.need:
        n = next(n for n in range(1, DECK) if 100 * at_least(a.least, n, 7 + a.turn) >= a.need)
        print(f"{n} copies: {100 * at_least(a.least, n, 7 + a.turn):.1f}% by turn {a.turn} "
              f"({n - 1}: {100 * at_least(a.least, n - 1, 7 + a.turn):.1f}%)")
    if a.each:
        table(head, [["one of each", *(100 * each(a.each, 7 + t) for t in turns)]])
    if a.lands:
        table(["lands", "3 T3", "4 T4", "5 T5", "8+ T7", "HG 1", "HG 2", "HG 3"],
              [[n, *(100 * at_least(t, n, 7 + t) for t in (3, 4, 5)), 100 * at_least(8, n, 14),
                *(100 * hot_garbage(n, c) for c in (1, 2, 3))] for n in a.lands])
        print("T4 = by turn 4 (11 cards). 8+ T7 = 8 or more lands in 14 cards. "
              "HG 2 = ramp of 2 mana ends up no better than a land.")
    if a.keep:
        print(f"{100 * keepable(*a.keep):.2f}% with up to three mulligans, {100 * keepable(*a.keep, 1):.2f}% with none")


if __name__ == "__main__":
    main()

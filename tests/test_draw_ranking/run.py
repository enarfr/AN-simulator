"""Which draw card of 0 or 1 mana adds most to the plan when it is cast on turn 1?

    python tests/test_draw_ranking/run.py [parts]

It writes results.csv here. With some parts (run.py 3 5), only those are played, and the rows of the others stay as they
were. The games are those of lib/optimization.py, with the real mana and the real text of the cards. Every card takes the
same place of the deck, and is compared in the same games with one that does nothing for the plan. Only the games in which
that place is among the first cards of the deck are played: in the others both versions are the same.
"""
import csv
import sys
import time
from pathlib import Path

import numpy as np
from numba import prange

HERE, ROOT = Path(__file__).parent, Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib import optimization as sim

sim.HORIZON = 5                              # nothing after turn 5 is measured here
from lib.cards import load_deck
from lib.compiled import on_disk
from lib.draw import LAST
from lib.optimization import B, D, L, O, R, real_deck, rule_policy
from lib.simulation import FREE_DRAW

DECK = ["Ponder", "Preordain", "Opt", "Brainstorm", "Gitaxian Probe"]
OTHERS = ["Consider", "Serum Visions", "Elven Farsight", "Mishra's Bauble", "Urza's Bauble", "Conjurer's Bauble",
          "Chromatic Star", "Arcum's Astrolabe", "Reach Through Mists", "Sleight of Hand", "Portent", "Careful Study", "Abundant Growth",
          "Abundant Harvest", "Adventurous Impulse", "Commune with Beavers", "Commune with Dinosaurs", "Commune with Spirits",
          "Commune with Nature", "Oath of Nissa", "Ancient Stirrings", "Seed of Hope", "Insist"]
TODAY = rule_policy({"L": 2, "R": 1}, 5)
SEVEN = [{"L": 2, "R": 1, "B": 1}, {"L": 3, "Lmax": 4, "R": 1, "Rmax": 1}]
NEW = rule_policy((SEVEN, SEVEN, [{"L": 2, "R": 1}, {"L": 3, "B": 1}], [{"L": 2}, {"L": 1, "R": 1}], {}),
                  n_mulligans=4, priority=(R, L, O, D, B), hold={"L": 3, "R": 1, "B": 1})
CUT, ADD = ["Planar Genesis", "Growth Spiral", "Lotus Cobra", "Explore"], list("BBBL")      # recommended deck
SLOT = len(load_deck()[0])                   # number of the card that takes the place of the first one that is cut
FIRST = 22                                   # cards of the deck that a game can see by turn 5: 7, one each turn, up to 6 more
                                             # from ramp, and the lands that ramp looks for
REACH = 7 + sim.LIBRARY                      # the same, if the library may be shuffled after a choice
OPENING = 8                                  # the ones that are seen by turn 1
MILLION = 1_000_000
MINE, REST, FREE = sim.COLUMNS, sim.COLUMNS + 1, sim.COLUMNS + 2      # more columns: whether the card is in hand on turn 1,
                                             # how many other draw cards are, and how many of all of them are free


@on_disk
def play_slot(n, turns, first, two, base_deck, cards, slot, keep, bottom, hand_index, plan, priority, seed):
    """`_simulate` of lib/optimization.py, only for the games in which the card `slot` is among the `first` ones and, with
    `two`, there are two or more draw cards in hand on turn 1. In the other games, all the columns are -1."""
    out = np.full((n, sim.COLUMNS + 3), -1, dtype=np.int16)
    root, chunk = sim._mix(np.uint64(seed) * sim.GOLDEN), 4096
    for k in prange((n + chunk - 1) // chunk):
        deck, hand = np.empty_like(base_deck), np.empty(48, dtype=base_deck.dtype)
        memory, notes = sim.new_memory(cards), sim.new_notes(cards)
        for i in range(k * chunk, min((k + 1) * chunk, n)):
            stream = sim._mix(root + np.uint64(i)) & ~np.uint64(15)
            size, mulligans, seen, state = sim._open(deck, base_deck, cards, keep, bottom, hand_index, 0, stream, hand)
            state = sim.shuffle(deck, 7, 7 + sim.LIBRARY, state)
            hand[size] = deck[7]                       # the draw of turn 1
            mine = rest = free = 0
            for j in range(size + 1):
                kind = cards.types[hand[j]]
                mine += hand[j] == slot
                rest += hand[j] != slot and (kind == D or kind == FREE_DRAW)
                free += kind == FREE_DRAW
            place = 0
            while place < first and deck[place] != slot:
                place += 1
            if place == first or (two and mine + rest < 2):
                continue
            out[i] = 0
            out[i, sim.HAND], out[i, sim.MULLIGANS], out[i, sim.KEPT] = size, mulligans, seen
            out[i, MINE], out[i, REST], out[i, FREE] = mine, rest, free
            sim._play(turns, deck, hand, size, cards, plan, priority, sim._new_board(stream), state, memory, notes, out[i])
    return out


def games(card, cut=DECK, fill="OOOO", rule=TODAY, more=((), ()), n=MILLION, first=FIRST, two=False, order=None, seed=2026,
          **mana):
    """Per-game results with `card` in the place of the first card of `cut`, and `fill` in the places of the others. Only
    the games that are played, in millions of `n`. `order` changes the one in which draw cards are cast."""
    base, cards = real_deck([*cut, *more[0]], [card, *fill, *more[1]], real_costs=True, **mana)
    if order is not None:
        cards = cards._replace(first=order(cards))
    parts = []
    for k in range(max(n // MILLION, 1)):
        g = play_slot(min(n, MILLION), sim.HORIZON, first, two, base, cards, SLOT, rule[0], rule[1], sim.HAND_INDEX, sim._PLAN,
                      sim.PRIORITY, seed + k)
        parts.append(g[g[:, sim.DONE] >= 0])
    return np.concatenate(parts)


def success(g):
    return 100.0 * (g[:, sim.DONE] <= 4)


def with_cards(g):
    return success(g) * (g[:, sim.USEFUL4] >= 3)


def by_turn_5(g):
    return 100.0 * (g[:, sim.DONE] <= 5)


RATES = {"plan success": success, "with cards left": with_cards, "plan by turn 5": by_turn_5}


def mean(x, n=None):
    """Mean and standard error of `x`, or of `n` games, if in the ones that are not in `x` it is 0."""
    n = n or len(x)
    m = x.sum() / n
    return m, (max((x ** 2).sum() / n - m ** 2, 0) / n) ** 0.5


rows = []


def note(row, where, new, old, chosen=slice(None), n=None):
    """What `new` has more than `old`, for the three rates, in the columns "plan success, if in hand"..."""
    for name, rate in RATES.items():
        row[f"{name}, {where}"], row[f"error of {name}, {where}"] = mean((rate(new) - rate(old))[chosen], n)


def save(row):
    rows.append({k: round(float(v), 3) if isinstance(v, (float, np.floating)) else v for k, v in row.items()})


def show(row, *columns):
    print(f"  {row['card']:24}", " | ".join(f"{c}: {row['plan success, ' + c]:+6.2f} ±{row['error of plan success, ' + c]:.2f},"
                                            f" {row['with cards left, ' + c]:+6.2f}" for c in columns), flush=True)


def against_the_next(part, won):
    """In the same games, with both cards in hand on turn 1: how much better is each one than the next one of the ranking?"""
    mine = {r["card"]: r for r in rows if r["part"] == part}
    ranking = sorted(won, key=lambda c: -mine[c]["plan success, if in hand"])
    for card, following in zip(ranking, ranking[1:]):
        both = won[card][0] & won[following][0]
        better, error = mean((won[card][1] - won[following][1])[both])
        mine[card] |= {"better than the next": round(better, 3), "error of better than the next": round(error, 3)}
        print(f"  {card:24} better than {following}: {better:.2f} ±{error:.2f}")


def alone(part, n, **deck):
    """What each card adds as the only draw card of the deck: if it is in hand on turn 1, and if it is also cast."""
    nothing, won = games("O", n=n, **deck), {}
    for card in DECK + OTHERS:
        g = games(card, n=n, **deck)
        start = g[:, MINE] > 0
        cast = start & (g[:, sim.DRAW_TURN] == 1)
        row = {"part": part, "card": card, "games": n, "in hand on turn 1": 100 * start.sum() / n,
               "cast on turn 1, if in hand": 100 * cast.sum() / start.sum(), "plan success without it, if in hand": success(nothing)[start].mean()}
        note(row, "if in hand", g, nothing, start)
        note(row, "if cast", g, nothing, cast)
        note(row, "in the deck", g, nothing, n=n)
        save(row)
        show(row, "if in hand", "if cast")
        won[card] = start, success(g)
    against_the_next(part, won)


def part_1():
    """Alone in today's deck, without its five draw cards. Real mana"""
    alone("1", 2 * MILLION)


def part_2():
    """The same, if any land paid for anything and at once"""
    alone("2", MILLION // 2, colours=False, tapped=False)


def part_3():
    """In today's deck, with its other draw cards. The ones that are not in it take the place of Brainstorm"""
    few, nothing, won = 4 * MILLION, {}, {}
    for card in DECK + OTHERS:
        swap = card if card in DECK and card != "Brainstorm" else None             # this card and Brainstorm change places
        deck = {"cut": ["Brainstorm"] + [swap] * bool(swap), "fill": ["Brainstorm"] * bool(swap)}
        if swap not in nothing:
            nothing[swap] = games("O", first=OPENING, n=few, **deck), games("O", first=REACH, **deck)
        g, old = games(card, first=OPENING, n=few, **deck), nothing[swap][0]
        start, other = g[:, MINE] > 0, g[:, REST] > 0
        row = {"part": "3", "card": card, "games": few, "in hand on turn 1": 100 * start.sum() / few,
               "another draw card in hand": 100 * (start & other).sum() / start.sum()}
        note(row, "if in hand", g, old, start)
        note(row, "if it is the only one in hand", g, old, start & ~other)
        note(row, "if there is another one in hand", g, old, start & other)
        won[card] = start, success(g)
        note(row, "in the deck", games(card, first=REACH, **deck), nothing[swap][1], n=MILLION)
        save(row)
        show(row, "if in hand", "if it is the only one in hand", "if there is another one in hand", "in the deck")
    against_the_next("3", won)


def part_4():
    """Alone in the recommended deck, with its mulligan"""
    alone("4", MILLION, more=(CUT, ADD), rule=NEW)


def part_5():
    """The best cards together, in the place of the weakest ones: plan success, with cards left, and by turn 5"""
    sets = [{}, {"Brainstorm": "Portent"}, {"Brainstorm": "Portent", "Opt": "Serum Visions"},
            {"Brainstorm": "Portent", "Opt": "Mishra's Bauble"},
            {"Brainstorm": "Portent", "Opt": "Serum Visions", "Gitaxian Probe": "Abundant Harvest"}]
    for deck, version in (("today's deck", {}), ("recommended deck", {"more": (CUT, ADD), "rule": NEW})):
        five = None
        for swaps in sets:
            card, *others = [swaps.get(c, c) for c in ("Brainstorm", "Opt", "Gitaxian Probe")]
            g = games(card, cut=["Brainstorm", "Opt", "Gitaxian Probe"], fill=others, first=99, **version)
            five = g if five is None else five
            row = {"part": "5", "card": ", ".join(f"{new} instead of {old}" for old, new in swaps.items()) or "the five of today", "deck": deck,
                   "games": len(g)}
            row |= {name: rate(g).mean() for name, rate in RATES.items()}
            note(row, "in the deck", g, five)
            save(row)
            print(f"  {deck}: {row['plan success']:.2f}, {row['with cards left']:.2f}, {row['plan by turn 5']:.2f}", end="")
            show(row, "in the deck")


def part_6():
    """In which order? Hands of today's deck with two or more draw cards on turn 1"""
    probe = lambda cards, place: np.where(cards.types == FREE_DRAW, place, cards.first)
    orders = {"the best one first, and Gitaxian Probe on turn 2": None,
              "Gitaxian Probe first, and both on turn 1": lambda cards: probe(cards, 0),
              "the one that sees most cards first, and Gitaxian Probe on turn 2":
                  lambda cards: np.where(cards.types == FREE_DRAW, LAST, LAST - 1 - cards.scry.astype(np.int64))}
    n, rule = 12 * MILLION, None
    for name, order in orders.items():
        g = games("Brainstorm", cut=["Brainstorm"], fill="", first=99, two=True, order=order, n=n)
        rule = g if rule is None else rule
        free, ones = g[:, FREE] > 0, g[:, MINE] + g[:, REST] - g[:, FREE]
        for hands, chosen in (("Gitaxian Probe and one of 1 mana", free & (ones == 1)), ("two or more of 1 mana", ~free), ("all of them", ones > 0)):
            row = {"part": "6", "card": name, "deck": hands, "games": n, "in hand on turn 1": 100 * chosen.sum() / n}
            row |= {k: rate(g)[chosen].mean() for k, rate in RATES.items()}
            note(row, "if in hand", g, rule, chosen)
            note(row, "in the deck", g[chosen], rule[chosen], n=n)
            save(row)
            print(f"  {hands} ({row['in hand on turn 1']:.2f}% of the games): {row['plan success']:.2f}, {row['with cards left']:.2f}", end="")
            show(row, "if in hand", "in the deck")


if __name__ == "__main__":
    kept = []
    if (HERE / "results.csv").exists():
        with open(HERE / "results.csv", newline="") as f:
            kept = list(csv.DictReader(f))
    print("Points of plan success, with the standard error, and of success with cards left")
    for part in sys.argv[1:] or list("123456"):
        start, play = time.time(), globals()[f"part_{part}"]
        print(f"{part}. {play.__doc__}")
        play()
        kept = sorted([*(r for r in kept if r["part"] != part), *(r for r in rows if r["part"] == part)], key=lambda r: r["part"])
        with open(HERE / "results.csv", "w", newline="") as f:
            writer = csv.DictWriter(f, list(dict.fromkeys(k for row in kept for k in row)))
            writer.writeheader()
            writer.writerows(kept)
        print(f"  {time.time() - start:.0f} s", flush=True)

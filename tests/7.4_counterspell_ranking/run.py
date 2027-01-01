"""Which are the best counterspells for this deck?

    python tests/7.4_counterspell_ranking/run.py                 # the ranking, with 200,000 games and 4,000 variants (about 2 minutes on 4 cores)
    python tests/7.4_counterspell_ranking/run.py 50000 200       # fewer games and variants

It writes results.csv, with every candidate, payments.csv, with how often each cost can be paid, and taxes.csv, with how often a rival can pay a tax.
cards.py has the candidates and how each one is read, games.py plays revision 2 and looks at the mana, rivals.py has what the rivals cast, and
score.py puts them together. check.py repeats the numbers in other ways.
"""
import csv
import sys
import time
from pathlib import Path

import numpy as np

import games as g
from cards import CARDS
from rivals import KINDS, TAX, TURNS
from score import CENTRE, MIDDLE, NAMES, WEIGHT, Games, measure_all, only, order, scores, value, variants

HERE = Path(__file__).resolve().parent
N, VARIANTS, SEED = 200_000, 4_000, 2027                 # the seed is the one of tests/8.1_deck_changes
WHOLE = ("U", "1U", "UU", "2U", "1UU", "UUU", "2UU", "1UUU", "3UU", "4UU")         # the costs of payments.csv


def data():
    """cards.csv: the cost, the price and the place in EDHREC of each card."""
    with open(HERE / "cards.csv", encoding="utf-8", newline="") as f:
        return {r["name"]: r for r in csv.DictReader(f)}


def write(name, head, rows):
    with open(HERE / name, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


def payments(looks):
    """How often each cost can be paid on each turn: besides the main play, and with all the mana."""
    games, rows = Games(looks, True), []
    for t in range(g.FIRST, g.LAST + 1):
        for cost in WHOLE:
            besides, instead, _ = games.paid(cost, t)
            rows.append((t, "".join(f"{{{c}}}" for c in cost), f"{100 * besides.mean():.1f}", f"{100 * (besides | instead).mean():.1f}"))
    write("payments.csv", ("turn", "cost", "besides the main play", "with all the mana"), rows)


def taxes():
    """How often a rival who casts a play of each class can also pay a tax."""
    rows = []
    for c, kind in enumerate(KINDS):
        for t, turn in enumerate(TURNS):
            weight = WEIGHT[MIDDLE][c, :, t]
            rows.append((kind, turn, *(f"{100 * weight @ TAX[:, t, x] / weight.sum():.1f}" for x in range(1, 6))))
    write("taxes.csv", ("class", "turn", *(f"{{{x}}}" for x in range(1, 6))), rows)


def main(n=N, samples=VARIANTS):
    start = time.time()
    taxes()
    _, looks = g.play(n, SEED)
    payments(looks)
    print(f"games played: {time.time() - start:.0f} s")
    cases, cards = measure_all(looks), data()
    score = scores(cases)
    rank, ranks = order(score), variants(cases, samples)
    wipes, same = (order(scores(cases, {**CENTRE, **weights})) for weights in ({k: float(k == "wipe") for k in KINDS}, dict.fromkeys(KINDS, 1.0)))
    deck = {c["name"] for c in g.pieces.library.load_deck()[0]} | {new for _, new in g.DECEMBER_31}
    assert set(cards) == set(NAMES), set(cards) ^ set(NAMES)
    rows = []
    for i in np.argsort(rank):
        stops = lambda p: f"{100 * value(CARDS[i], cases[i], p, MIDDLE, stops_only=True):.1f}"
        low, high = np.percentile(ranks[:, i], (5, 95))
        rows.append({
            "rank": rank[i], "card": NAMES[i], "mana cost": cards[NAMES[i]]["mana_cost"], "score": f"{score[i]:.1f}",
            "rank in 90% of the variants": f"{low:.0f}-{high:.0f}", "variants where it is in the best 20": f"{100 * np.mean(ranks[:, i] <= 20):.0f}",
            "rank, only board wipes": wipes[i], "rank, the four classes the same": same[i], "stops, all": stops(CENTRE), "stops, board wipes": stops(only("wipe")),
            "stops, what wins": stops(only("win")), "stops, commanders": stops(only("commander")), "stops, what stops our play": stops(only("stop")),
            "in the deck": "yes" if NAMES[i] in deck else "", "game changer": cards[NAMES[i]]["game_changer"], "eur": cards[NAMES[i]]["eur"]})
    write("results.csv", rows[0], [r.values() for r in rows])
    for r in rows[:40]:
        print(f"{r['rank']:3} {r['card']:27} {r['mana cost']:13} {r['score']:>6}  {r['rank in 90% of the variants']:>7}  wipes {r['stops, board wipes']:>5}  {r['in the deck']}")
    print(f"done in {time.time() - start:.0f} s")


if __name__ == "__main__":
    main(*(int(x) for x in sys.argv[1:]))

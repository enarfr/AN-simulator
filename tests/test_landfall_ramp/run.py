"""How often does a late ramp piece find a landfall card, and how many ramp pieces does that justify?

    python tests/test_landfall_ramp/run.py

Half a minute. It writes results.csv here. The games are played by late_game.py, with the real mana.
"""
import csv
from pathlib import Path

import numpy as np

from late_game import DONE, FALLS7, FROM_HAND4, LAND_RAMP4, LATE_FALLS, LATE_RAMP, PAYOFF, RULE, USEFUL4, late_deck, play_games
from lib import optimization as report

HERE = Path(__file__).parent
N = 500_000
rows = []


def rates(deck, landfall_first):
    out = play_games(deck, N, landfall_first=landfall_first)[0]
    plan, turn = out[:, DONE] <= 4, out[:, PAYOFF]
    pct = lambda x: round(100 * float(np.mean(x)), 1)
    useful = out[:, USEFUL4] + out[:, FROM_HAND4]                 # a spare Explore draws a card
    return out, {
        "plan success": pct(plan), "with cards left": pct(plan & (out[:, USEFUL4] >= 3)),
        "the same, counting spare ramp that does something": pct(plan & (useful + out[:, LAND_RAMP4] * (turn <= 6) >= 3)),
        **{f"landfall card in play before turn {t}": pct(turn < t) for t in (5, 6, 7, 8)},
        "late ramp per game": round(float(out[:, LATE_RAMP].mean()), 2),
        "late ramp that triggers landfall": round(100 * float(out[:, LATE_FALLS].sum() / out[:, LATE_RAMP].sum()), 1),
        "games with some landfall by turn 7": pct(out[:, FALLS7] > 0)}


def check(deck, out):
    """The first four turns have to be those of the report, game by game."""
    games = report.simulate(deck[:2], RULE, n_sim=N)
    assert ((games[:, report.DONE] <= 4) == (out[:, DONE] <= 4)).all()
    assert (games[:, report.USEFUL4] == out[:, USEFUL4]).all()


def test(part, label, cut=(), add=(), landfall_first=False, landfall=0):
    deck = late_deck(cut, add, landfall)
    out, r = rates(deck, landfall_first)
    if not landfall_first:
        check(deck, out)
    rows.append({"part": part, "deck": label, "landfall cards first": "yes" if landfall_first else "no", **r})
    print("  ", *list(rows[-1].values())[1:], sep=" | ", flush=True)


later = late_deck(["Brainstorm", "Opt"], ["Portent", "Chromatic Star"])     # draw spells that leave a card for the next turn
check(later, play_games(later, N)[0])
print("deck | landfall cards first |", " | ".join(list(rates(late_deck(), False)[1])))
print("1. The landfall cards of the deck, and more of them in place of other Bombs of 5 mana")
bombs = ["Quantum Misalignment", "Spell Swindle", "Access Denied"]
for first in (False, True):
    test("landfall cards", "2: without Rampaging Baloths", ["Rampaging Baloths"], ["O"], first)
    test("landfall cards", "3: today", landfall_first=first)
    for mana in (5, 3):
        for k in (1, 2, 3):
            test("landfall cards", f"{3 + k}: {k} more of {mana} mana", bombs[:k], [("B", mana)] * k, first, k)

print("2. Fewer ramp pieces, with Bombs of 5 mana in their place. First the ones that do not bring a land")
out_first = ["Fertile Ground", "Ilysian Caryatid", "Fanatic of Rhonas", "Twitching Doll", "Rampant Growth"]
for more, name in ((0, "3 landfall cards"), (3, "6 landfall cards")):
    for k in range(6):
        test("ramp pieces", f"{15 - k} ramp pieces, {name}", bombs[:more] + out_first[:k], ["B"] * (more + k), landfall=more)

with open(HERE / "results.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, rows[0])
    writer.writeheader()
    writer.writerows(rows)

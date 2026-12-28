"""What stops the plan in today's deck, and how much do mulligans help?

    python tests/1.1_mulligan_count/run.py

It writes results.csv here. The games are those of lib/optimization.py, with today's deck and today's mulligan: a hand is kept with 2
lands and 1 ramp piece. The first mulligan is free. If the plan is not done on turn 4, the first thing that was missing counts: the
commander on turn 3, a Bomb in hand, or the mana to cast it.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE, ROOT = Path(__file__).parent, Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.optimization import BOMBS4, COMMANDER, DONE, HAND, USEFUL4, real_deck, rule_policy, simulate

N, SEED = 2_000_000, 2027
rows = []


def test(part, label, limit=5, **mana):
    g = np.asarray(simulate(real_deck(real_costs=True, **mana), rule_policy({"L": 2, "R": 1}, limit), N, SEED))
    plan, on_time, bomb = g[:, DONE] <= 4, g[:, COMMANDER] <= 3, g[:, BOMBS4] > 0
    values = {"plan success": plan, "with cards left": plan & (g[:, USEFUL4] >= 3), "commander on turn 3": on_time,
              "fails: no commander on turn 3": ~plan & ~on_time, "fails: no Bomb": ~plan & on_time & ~bomb,
              "fails: no mana for the Bomb": ~plan & on_time & bomb}
    rows.append({"part": part, "version": label, **{k: round(100 * float(v.mean()), 2) for k, v in values.items()},
                 "cards in the opening hand": round(float(g[:, HAND].mean()), 2)})
    print(*rows[-1].values(), sep=" | ", flush=True)


for limit in range(6):
    test("mulligans", f"{limit} at most", limit)
test("mana", "the real mana")
test("mana", "any land pays for anything", colours=False)
test("mana", "no land enters tapped", tapped=False)
test("mana", "any land pays for anything, and none enters tapped", colours=False, tapped=False)

with open(HERE / "results.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, rows[0])
    writer.writeheader()
    writer.writerows(rows)

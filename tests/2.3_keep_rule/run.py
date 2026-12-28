"""What should an opening hand have to be kept, if the same is asked of every hand?

    python tests/2.3_keep_rule/run.py

It writes results.csv here: 85 rules, that ask for 0 to 4 lands, 0 to 2 ramp pieces, 0 to 2 Bombs and 0 or 1 draw cards in every hand,
with today's order to put cards back and up to five mulligans. At the end, the rule of tests/2.1_deck_optimization, that asks for
something different in each number of cards. The games are those of lib/optimization.py with today's deck.
"""
import csv
import sys
from itertools import product
from pathlib import Path

HERE, ROOT = Path(__file__).parent, Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.optimization import B, D, L, O, R, real_deck, rule_policy, simulate, summary

N, SEED = 1_000_000, 2027
DECK = real_deck(real_costs=True)
SEVEN = [{"L": 2, "R": 1, "B": 1}, {"L": 3, "Lmax": 4, "R": 1, "Rmax": 1}]
NEW = rule_policy((SEVEN, SEVEN, [{"L": 2, "R": 1}, {"L": 3, "B": 1}], [{"L": 2}, {"L": 1, "R": 1}], {}), 4,
                  priority=(R, L, O, D, B), hold={"L": 3, "R": 1, "B": 1})
NAMES = {"T4": "plan success", "T4g3": "with cards left", "C3": "commander on turn 3", "T5": "plan by turn 5", "B2": "second Bomb by turn 6",
         "hand": "cards in the opening hand"}
rows = []


def test(need, rule):
    s = summary(simulate(DECK, rule, N, SEED), tuple(NAMES))
    rows.append({"lands": need[0], "ramp": need[1], "Bombs": need[2], "draw": need[3], **{name: round(s[key], 2) for key, name in NAMES.items()}})


for need in product(range(5), range(3), range(3), range(2)):
    if sum(need) <= 7:
        test(need, rule_policy(dict(zip("LRBD", need)), 5))
for name in ("plan success", "with cards left"):
    print("The best by", name)
    for r in sorted(rows, key=lambda r: -r[name])[:8]:
        print("   ", *(f"{k}: {v}" for k, v in r.items()), sep=" | ", flush=True)
test(["new rule"] * 4, NEW)
print(rows[-1])
with open(HERE / "results.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, rows[0])
    writer.writeheader()
    writer.writerows(rows)

"""How much does a Bomb of 4 mana help the plan, in place of one of 5?

    python tests/test_bomb_ranking/four_mana.py

Less than a minute. Today's deck and mulligan, with the real mana base: one Bomb leaves, and a Bomb of each cost comes in.
For the simulator a Bomb is only its cost, so all the cards with the same cost give the same. It writes four_mana.csv here.
"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1]))
from lib.optimization import real_deck, rule_policy, simulate, summary

N, SEED = 2_000_000, 2027                    # the same games as the other tests
RULE = rule_policy({"L": 2, "R": 1}, 5)      # 2 lands and 1 ramp piece in every hand
OUT = "Sicarian Infiltrator"                 # the Bomb of the deck with the lowest pressure
COSTS = {"{3}{G}": "G", "{3}{U}": "U", "{4}": "", "{2}{G}{U}": "GU", "{2}{G}{G}": "GG", "{2}{U}{U}": "UU"}
rows = []


def test(label, cut=(), add=()):
    r = summary(simulate(real_deck(cut, add, real_costs=True), RULE, N, SEED))
    rows.append({"deck": label, **{name: round(r[key], 2) for name, key in (
        ("plan success", "T4"), ("with cards left", "T4g3"), ("plan by turn 5", "T5"), ("second Bomb by turn 6", "B2"))}})
    print(*rows[-1].values(), sep=" | ", flush=True)


test("today")
for cost, colours in COSTS.items():
    test(f"{OUT} becomes a Bomb of {cost}", [OUT], [("B", 4, colours)])
with open(HERE / "four_mana.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, rows[0])
    writer.writeheader()
    writer.writerows(rows)

"""After a mulligan, which cards should go to the bottom first?

    python tests/2.2_bottom_order/run.py

It writes results.csv here: the 120 orders of the five types of card, with at most two mulligans and with at most five. The first
mulligan is free, so two is the lowest number that puts a card back. The hands that are kept are today's, with 2 lands and 1 ramp piece,
and those three cards only go back if there is nothing else. The games are those of lib/optimization.py with today's deck.
"""
import csv
import sys
from itertools import permutations
from pathlib import Path

HERE, ROOT = Path(__file__).parent, Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.optimization import real_deck, rule_policy, simulate, summary

N, SEED = 500_000, 2027
FINAL = 2_000_000                            # games of the orders that the study quotes
DECK, KEEP = real_deck(real_costs=True), {"L": 2, "R": 1}
rows = []


def test(part, order, limit, n, **hold):
    s = summary(simulate(DECK, rule_policy(KEEP, limit, tuple("OLRBD".index(t) for t in order), **hold), n, SEED), ("T4", "T4g3"))
    rows.append({"part": part, "order": " > ".join(order), "mulligans at most": limit, "plan success": round(s["T4"], 2),
                 "with cards left": round(s["T4g3"], 2)})
    return rows[-1]


for limit in (2, 5):
    found = [test("all", order, limit, N) for order in permutations("ORDBL")]
    for name in ("plan success", "with cards left"):
        found.sort(key=lambda r: -r[name])
        print(f"At most {limit} mulligans, by {name}:", *(f"{r['order']} {r['plan success']} / {r['with cards left']}" for r in found[:4] + found[-2:]),
              sep="\n    ", flush=True)
# The best ones again with more games, and the order of the new rule, that also sets aside a third land and a Bomb
best = {name: max((r for r in rows if r["mulligans at most"] == 5), key=lambda r: r[name])["order"] for name in ("plan success", "with cards left")}
for label, order, hold in (("today", "ORDBL", {}), ("best for the plan", best["plan success"].split(" > "), {}),
                           ("best with cards left", best["with cards left"].split(" > "), {}), ("Others last", "RLDBO", {}),
                           ("the new rule", "RLODB", {"hold": {"L": 3, "R": 1, "B": 1}})):
    print(*test(label, order, 5, FINAL, **hold).values(), sep=" | ", flush=True)
with open(HERE / "results.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, rows[0])
    writer.writeheader()
    writer.writerows(rows)

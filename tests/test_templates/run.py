"""The templates of the author, one by one, with the plan of the report. And how many answers?

    /home/enarf/miniforge3/envs/AN-simulator/bin/python tests/test_templates/run.py

Less than a minute. It writes results.csv here.
"""
import csv
import sys
from itertools import combinations
from math import comb
from pathlib import Path

HERE, ROOT = Path(__file__).parent, Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.optimization import B, D, L, O, R, real_deck, rule_policy, simulate, summary

SEVEN = [{"L": 2, "R": 1, "B": 1}, {"L": 3, "Lmax": 4, "R": 1, "Rmax": 1}]
RULE = rule_policy((SEVEN, SEVEN, [{"L": 2, "R": 1}, {"L": 3, "B": 1}], [{"L": 2}, {"L": 1, "R": 1}], {}),
                   n_mulligans=4, priority=(R, L, O, D, B), hold={"L": 3, "R": 1, "B": 1})
RAMP = ["Explore", "Growth Spiral", "Rampant Growth", "Farseek", "Fanatic of Rhonas"]        # first cuts
OTHERS = ["Ezuri's Predation", "Craterhoof Behemoth", "Somberwald Beastmaster", "Avenger of Zendikar", "Koma, Cosmos Serpent",
          "Rampaging Baloths", "Gruff Triplets", "Season of Weaving", "Ohran Frostfang", "Garruk, Primal Hunter", "Parallel Lives",
          "Toski, Bearer of Secrets", "Beast Within"]


def one_of_each(groups, seen, deck=99):
    """Chance of one or more cards of every group."""
    return 100 * sum((-1) ** n * comb(deck - sum(out), seen) for n in range(len(groups) + 1)
                     for out in combinations(groups, n)) / comb(deck, seen)


def plan(lands, ramp, bombs):
    """The real decklist taken to those counts. Lands and ramp both include Tangled Florahedron.
    New Bombs cost 5, and what is missing or left over are Others."""
    add = "L" * (lands - 36) + "B" * (bombs - 17)
    cut = RAMP[:15 - ramp]
    add += "O" * max(0, len(cut) - len(add))
    cut = cut + OTHERS[:len(add) - len(cut)]
    return summary(simulate(real_deck(cut, add, real_costs=True), RULE, n_sim=1_000_000), ("T4", "T4g3", "T5", "B2"))


rows = []


def test(part, label, lands, ramp, draw, removal, theme, bombs=None):
    s = plan(lands, ramp, bombs or theme)
    rows.append({"part": part, "template": label, "lands": lands, "ramp": ramp, "draw": draw, "answers": removal, "theme": theme,
                 "plan success": round(s["T4"], 1), "with cards left": round(s["T4g3"], 1), "second Bomb": round(s["B2"], 1),
                 "an answer by turn 5": round(one_of_each([removal], 12), 1),
                 "two by turn 7": round(100 - 100 * sum(comb(removal, i) * comb(99 - removal, 14 - i) for i in (0, 1)) / comb(99, 14), 1),
                 "ramp, draw and an answer by turn 5": round(one_of_each([ramp, draw, removal], 12), 1)})
    print(*list(rows[-1].values())[1:], sep=" | ", flush=True)


print("template | lands | ramp | draw | answers | theme | plan | with cards left | second Bomb | an answer T5 | two T7 | one of each T5")
test("by date", "May 2025", 38, 10, 12, 18, 21)
test("by date", "July 2025", 36, 12, 12, 18, 21)
test("by date", "March 2026", 38, 12, 12, 12, 25)
test("by date", "October 2026, 8 answers", 38, 12, 12, 8, 29)
test("this deck", "today's deck", 36, 15, 15, 15, 17)
test("this deck", "recommended in the report", 37, 11, 14, 15, 20)
print("Only the answers change: 38 lands, 12 ramp, 12 draw, and the rest is theme")
for removal in (18, 15, 10):
    test("only the answers", f"{removal} answers", 38, 12, 12, removal, 37 - removal)

print("\nOne card for each of the three jobs of removal (survival, unlocking, suppression), by turn 7")
for groups in ((3, 3, 2), (4, 4, 4), (5, 5, 5), (6, 6, 6)):
    each = one_of_each(groups, 14)
    rows.append({"part": "three jobs", "template": "/".join(map(str, groups)), "one of each job by turn 7": round(each, 1)})
    print(f"   {sum(groups)} cards {groups}: {each:.1f}%")

with open(HERE / "results.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, list(dict.fromkeys(k for r in rows for k in r)))
    writer.writeheader()
    writer.writerows(rows)

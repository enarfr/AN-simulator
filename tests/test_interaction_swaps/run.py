"""What changes in the plan when interaction cards leave, or when they are exchanged for counterspells?

    /home/enarf/miniforge3/envs/AN-simulator/bin/python tests/test_interaction_swaps/run.py

Less than a minute. It writes results.csv here.
"""
import csv
import sys
from pathlib import Path

HERE, ROOT = Path(__file__).parent, Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.cards import load_deck
from lib.optimization import ANSWERS4, B, D, DONE, L, O, R, real_deck, rule_policy, simulate, summary

SEVEN = [{"L": 2, "R": 1, "B": 1}, {"L": 3, "Lmax": 4, "R": 1, "Rmax": 1}]
RULE = rule_policy((SEVEN, SEVEN, [{"L": 2, "R": 1}, {"L": 3, "B": 1}], [{"L": 2}, {"L": 1, "R": 1}], {}),
                   n_mulligans=4, priority=(R, L, O, D, B), hold={"L": 3, "R": 1, "B": 1})
CUT, ADD = ["Explore", "Growth Spiral", "Rampant Growth", "Farseek"], "BBBL"          # the recommended deck
COUNTERS = {"An Offer You Can't Refuse", "Counterspell", "Mana Leak", "Negate", "Three Steps Ahead"}
NAMES = [c["name"] for c in load_deck()[0]]
rows = []


def test(part, label, cut=(), add="", counters=0):
    """The recommended deck with some more changes. `counters`: how many of the last cards added are
    counterspells of 2 mana."""
    deck, info = real_deck(CUT + list(cut), ADD + add, real_costs=True)
    info.answer[:] = 0                       # here an answer is a counterspell of 3 mana or less
    for i, name in enumerate(NAMES):
        info.answer[i] = name in COUNTERS
    if counters:
        info.cost[-counters:], info.answer[-counters:] = 2, 1
    games = simulate((deck, info), RULE, n_sim=2_000_000)
    s = summary(games)
    rows.append({"part": part, "deck": label, "plan success": round(s["T4"], 1), "with cards left": round(s["T4g3"], 1),
                 "a cheap counterspell in hand after turn 4": round(100 * float((games[:, ANSWERS4] >= 1).mean()), 1),
                 "the same, in the games that complete the plan":
                     round(100 * float((games[games[:, DONE] <= 4, ANSWERS4] >= 1).mean()), 1)})
    print(*list(rows[-1].values())[1:], sep=" | ", flush=True)


print("deck | plan success | with cards left | a cheap counterspell in hand after turn 4 | the same, with the plan completed")
test("reference", "recommended")

two = ["Ezuri's Predation", "Negate"]
four = two + ["Mana Leak", "Kenrith's Transformation"]
test("fewer answers", "2 answers become a land and a ramp piece", two, "LR")
test("fewer answers", "2 answers become Bombs", two, "BB")
test("fewer answers", "4 answers become a land, a ramp piece and 2 Bombs", four, "LRBB")
test("fewer answers", "4 answers become Bombs", four, "BBBB")

expensive = ["Ezuri's Predation", "Avenger of Zendikar", "Gruff Triplets"]
cheap = ["Rapid Hybridization", "Kenrith's Transformation", "Concordant Crossroads"]
test("more counterspells", "3 expensive Others become counterspells", expensive, "OOO", 3)
test("more counterspells", "3 cheap Others become counterspells", cheap, "OOO", 3)
ADD = "OOOL"
test("more counterspells", "without the 3 new Bombs: 3 more Others instead")
ADD = "BBBL"

bombs = ["Access Denied", "Spell Swindle"]
test("counterspells as Bombs", "Access Denied and Spell Swindle are Others", bombs, "OO")

with open(HERE / "results.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, rows[0])
    writer.writeheader()
    writer.writerows(rows)

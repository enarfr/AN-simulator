"""What does one more card of each type add to today's deck?

    python tests/1.2_one_more_card/run.py

It writes results.csv here. The new cards take the places of Others, from one to eight, with today's mulligan. The games are those of
lib/optimization.py, always the same 2 million.
"""
import csv
import sys
from pathlib import Path

HERE, ROOT = Path(__file__).parent, Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.optimization import real_deck, rule_policy, simulate, summary

N, SEED = 2_000_000, 2027
# The simulator does not know what an Other does, so any of them give the same
PLACES = ["Combine Chrysalis", "Idol of Oblivion", "Up the Beanstalk", "Rhystic Study", "Toski, Bearer of Secrets", "Ohran Frostfang",
          "Parallel Lives", "Concordant Crossroads"]
CARDS = {"land (Forest, Island, Forest...)": ["Forest", "Island"] * 4, "ramp piece (like Rampant Growth)": ["Rampant Growth"] * 8,
         "Bomb of 4 mana": [("B", 4, "G"), ("B", 4, "U")] * 4, "Bomb of 5 mana": [("B", 5, "G"), ("B", 5, "U")] * 4,
         "draw card (like Preordain)": ["Preordain"] * 8}
NAMES = {"T4": "plan success", "T4g3": "with cards left", "C3": "commander on turn 3", "T5": "plan by turn 5", "B2": "second Bomb by turn 6"}
RULE = rule_policy({"L": 2, "R": 1}, 5)
rows, today = [], None


def test(card, k):
    global today
    s = summary(simulate(real_deck(PLACES[:k], CARDS[card][:k] if k else [], real_costs=True), RULE, N, SEED), tuple(NAMES))
    today = today or s
    rows.append({"card": card, "more": k, **{name: round(s[key], 2) for key, name in NAMES.items()},
                 "gain in plan success": round(s["T4"] - today["T4"], 2), "gain with cards left": round(s["T4g3"] - today["T4g3"], 2)})
    print(*rows[-1].values(), sep=" | ", flush=True)


for card in CARDS:
    for k in range(9):
        test(card, k)
with open(HERE / "results.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, rows[0])
    writer.writeheader()
    writer.writerows(rows)

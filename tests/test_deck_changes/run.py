"""What does each change that follows from the owner's answers give?

    python tests/test_deck_changes/run.py

About a minute. It writes results.csv here. The games are those of lib/optimization.py, with the colours of the
mana and the lands that enter tapped. To run only some of the parts, give their numbers: run.py 1 2
"""
import csv
import sys
from math import comb
from pathlib import Path

HERE, ROOT = Path(__file__).parent, Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(HERE.parent / "test_landfall_ramp")]
from lib.optimization import B, D, L, O, R, real_deck, rule_policy, simulate, summary

N, SEED = 2_000_000, 2027                    # the same games as the report
SEVEN = [{"L": 2, "R": 1, "B": 1}, {"L": 3, "Lmax": 4, "R": 1, "Rmax": 1}]
FIVE = [{"L": 2}, {"L": 1, "R": 1}]
OLD_RULE = rule_policy({"L": 2, "R": 1}, 5)  # 2 lands and 1 ramp piece in every hand, and Others go back first
make_rule = lambda six: rule_policy((SEVEN, SEVEN, six, FIVE, {}), n_mulligans=4, priority=(R, L, O, D, B),
                                    hold={"L": 3, "R": 1, "B": 1})
RULE = make_rule([{"L": 2, "R": 1}, {"L": 3, "B": 1}])        # the one recommended in the report
RAMP_IN_SIX = make_rule([{"L": 2, "R": 1}])

TAPPED, UNTAPPED = ["Littjara Mirrorlake", "Mosswort Bridge", "Myriad Landscape", "Island"], [
    "Willowrush Verge", "Waterlogged Grove", "Barkchannel Pathway", "Misty Rainforest"]
BOMBS = ["Applied Geometry", "Biowaste Blob", "Garruk Wildspeaker", "Rite of Replication", "Irenicus's Vile Duplication"]
COLOURS = ["GU", "GG", "GG", "UU", "U"]      # their coloured mana
OTHER_BOMB = ("B", 4)                        # any other Bomb of 4 mana, one of them green
THREATS = ["Koma, Cosmos Serpent", "Gruff Triplets"]
RAMP, MORE_RAMP = ["Fertile Ground", "Ilysian Caryatid"], ["Fanatic of Rhonas", "Rampant Growth"]
ANSWERS = ["Kenrith's Transformation", "Rapid Hybridization"]
OUT, IN = THREATS + RAMP + ANSWERS, BOMBS + ["Forest"]
rows = []


def test(part, label, cut=(), add=(), lands=True, rule=RULE, need=""):
    cut, add = list(cut) + TAPPED * lands, list(add) + UNTAPPED * lands
    r = summary(simulate(real_deck(cut, add, real_costs=True), rule, N, SEED, need))
    rows.append({"part": part, "deck": label, **{name: round(r[key], 1) for name, key in (
        ("plan success", "T4"), ("with cards left", "T4g3"), ("commander on turn 3", "C3"), ("plan by turn 5", "T5"),
        ("second Bomb by turn 6", "B2"))}, "3 or more spare lands on turn 4": round(r["flood"], 2),
        "cards in the opening hand": round(r["hand"], 2)})
    if len(rows) == 1:
        print(*list(rows[0])[1:], sep=" | ")
    print("  ", *list(rows[-1].values())[1:], sep=" | ", flush=True)


PARTS = sys.argv[1:] or ["1", "2", "3", "4"]
if "1" in PARTS:                             # one change after another
    test("steps", "today's deck and mulligan", lands=False, rule=OLD_RULE)
    test("steps", "1. the mulligan of the report", lands=False)
    test("steps", "2. four untapped lands")
    test("steps", "3. Koma and Gruff Triplets become 2 Bombs of 4", THREATS, BOMBS[:2])
    test("steps", "4. Fertile Ground and Ilysian Caryatid become a Bomb of 4 and a Forest", THREATS + RAMP,
         BOMBS[:3] + ["Forest"])
    test("steps", "5. Kenrith's Transformation and Rapid Hybridization become 2 Bombs of 4", OUT, IN)
if "2" in PARTS:                             # the deck of step 5, with something different
    test("other ways", "the five new Bombs cost 5", OUT, [("B", 5, colours) for colours in COLOURS] + ["Forest"])
    test("other ways", "Explore and Growth Spiral leave, and not Fertile Ground and Ilysian Caryatid",
         THREATS + ["Explore", "Growth Spiral"] + ANSWERS, IN)
    test("other ways", "Planar Genesis and Lotus Cobra leave, and not Fertile Ground and Ilysian Caryatid",
         THREATS + ["Planar Genesis", "Lotus Cobra"] + ANSWERS, IN)
    test("other ways", "15 ramp pieces: a Bomb and the Forest do not come in", THREATS + ANSWERS, BOMBS[:4])
    test("other ways", "12 ramp pieces: Fanatic of Rhonas leaves too, for a Bomb of 4", OUT + MORE_RAMP[:1], IN + [OTHER_BOMB])
    test("other ways", "11 ramp pieces: Rampant Growth leaves too, for another", OUT + MORE_RAMP, IN + [OTHER_BOMB] * 2)
    test("other ways", "11 ramp pieces, and those two Bombs cost 5", OUT + MORE_RAMP, IN + ["B"] * 2)
    test("other ways", "36 lands: a sixth Bomb of 4 and not the Forest", OUT, BOMBS + [OTHER_BOMB])
    test("other ways", "38 lands: a second Forest and not the fifth Bomb", OUT, BOMBS[:4] + ["Forest"] * 2)
    test("other ways", "Rampaging Baloths leaves too, for a Bomb of 4", OUT + ["Rampaging Baloths"], IN + [OTHER_BOMB])
if "3" in PARTS:                             # the deck of step 5, with another mulligan
    test("mulligan", "the old one", OUT, IN, rule=OLD_RULE)
    test("mulligan", "6 cards: always a ramp piece", OUT, IN, rule=RAMP_IN_SIX)
    test("mulligan", "7 cards: also a land that makes green", OUT, IN, need="G")
if "4" in PARTS:                             # a spare Explore or Growth Spiral draws a card and puts a land into play
    import numpy as np
    from late_game import DONE, FROM_HAND4, USEFUL4, late_deck, play_games
    print("\nWith cards left, if a spare Explore or Growth Spiral is a useful card")
    for label, cut in (("as proposed", OUT), ("without them, and with Fertile Ground and Ilysian Caryatid",
                                              THREATS + ["Explore", "Growth Spiral"] + ANSWERS)):
        games = play_games(late_deck(cut + TAPPED, IN + UNTAPPED), N, SEED, RULE)[0]
        left = np.mean((games[:, DONE] <= 4) & (games[:, USEFUL4] + games[:, FROM_HAND4] >= 3))
        rows.append({"part": "counting a spare Explore", "deck": label, "with cards left": round(100 * float(left), 1)})
        print("  ", label, "|", rows[-1]["with cards left"], flush=True)

print("\nAn answer in hand by turn 5 (12 cards), by the number of answers:",
      {k: round(100 * (1 - comb(99 - k, 12) / comb(99, 12)), 1) for k in (15, 14, 13, 12)})
if len(PARTS) == 4:
    with open(HERE / "results.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, rows[0])
        writer.writeheader()
        writer.writerows(rows)

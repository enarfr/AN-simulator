"""What does each change that follows from the owner's answers give?

    /home/enarf/miniforge3/envs/AN-simulator/bin/python tests/test_deck_changes/run.py

A minute and a half. It writes results.csv here. The games are those of test_color_sources/colors.py, with colours
and tapped lands, up to turn 6. The two limits of the report (spare lands and cards in the opening hand) come
from lib/optimization.py. To run only some of the parts, give their numbers: run.py 1 2
"""
import csv
import sys
from math import comb
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "test_color_sources"))
from colors import G, build, play_games
from lib.cards import load_deck
from lib.optimization import B, D, L, O, R, real_deck, rule_policy, simulate, summary

N = 400_000
NEW = len(load_deck()[0])                    # row of the first card added
SEVEN = [{"L": 2, "R": 1, "B": 1}, {"L": 3, "Lmax": 4, "R": 1, "Rmax": 1}]
FIVE = [{"L": 2}, {"L": 1, "R": 1}]
OLD_RULE = rule_policy({"L": 2, "R": 1}, 5)  # 2 lands and 1 ramp piece in every hand, and Others go back first
make_rule = lambda six: rule_policy((SEVEN, SEVEN, six, FIVE, {}), n_mulligans=4, priority=(R, L, O, D, B),
                                    hold={"L": 3, "R": 1, "B": 1})
RULE = make_rule([{"L": 2, "R": 1}, {"L": 3, "B": 1}])        # the one recommended in the report
RAMP_IN_SIX = make_rule([{"L": 2, "R": 1}])

LANDS = [("Littjara Mirrorlake", "Willowrush Verge", 1), ("Mosswort Bridge", "Waterlogged Grove", 1),
         ("Myriad Landscape", "Barkchannel Pathway", 1), ("Island", "Misty Rainforest", 1)]
# New cards as (type, mana, coloured mana). The Bombs have the costs of Applied Geometry, Biowaste Blob, Garruk
# Wildspeaker, Rite of Replication and Irenicus's Vile Duplication
BOMBS = [("B", 4, (1, 1)), ("B", 4, (2, 0)), ("B", 4, (2, 0)), ("B", 4, (0, 2)), ("B", 4, (0, 1))]
FOREST, OTHER_BOMB = ("L", 0, (0, 0)), ("B", 4, (1, 0))
dearer = lambda bombs: [(kind, 5, pips) for kind, _, pips in bombs]
THREATS = ["Koma, Cosmos Serpent", "Gruff Triplets"]
RAMP = ["Fertile Ground", "Ilysian Caryatid"]
ANSWERS = ["Kenrith's Transformation", "Rapid Hybridization"]
OUT, IN = THREATS + RAMP + ANSWERS, BOMBS + [FOREST]
rows = []


def test(part, label, cut=(), add=(), lands=LANDS, rule=RULE, need=0):
    kinds = "".join(a[0] for a in add)
    deck, real = build(swaps=lands, cut=list(cut), add=kinds), real_deck(list(cut), kinds, real_costs=True)
    for k, (kind, mana, pips) in enumerate(add):
        if kind == "B":
            deck[2][NEW + k], deck[6][NEW + k, :2], real[1].cost[NEW + k] = mana, pips, mana
    r = play_games(deck, rule, n=N, turns=6, need=need)
    limits = {} if need else summary(simulate(real, rule, n_sim=N), ("flood", "hand"))
    rows.append({"part": part, "deck": label, **{name: round(float(r[key]), 1) for name, key in (
        ("plan success", "plan"), ("with cards left", "plan, cards left"), ("the same, counting a spare Explore", "spare Explore"),
        ("commander on turn 3", "commander T3"), ("plan by turn 5", "plan T5"), ("second Bomb by turn 6", "second Bomb"))},
        **{name: round(float(limits[key]), 2) if limits else "" for name, key in (
            ("3 or more spare lands on turn 4", "flood"), ("cards in the opening hand", "hand"))}})
    if len(rows) == 1:
        print(*list(rows[0])[1:], sep=" | ")
    print("  ", *list(rows[-1].values())[1:], sep=" | ", flush=True)


PARTS = sys.argv[1:] or ["1", "2", "3"]
if "1" in PARTS:                             # one change after another
    test("steps", "today's deck and mulligan", lands=(), rule=OLD_RULE)
    test("steps", "1. the mulligan of the report", lands=())
    test("steps", "2. four untapped lands")
    test("steps", "3. Koma and Gruff Triplets become 2 Bombs of 4", THREATS, BOMBS[:2])
    test("steps", "4. Fertile Ground and Ilysian Caryatid become a Bomb of 4 and a Forest", THREATS + RAMP, BOMBS[:3] + [FOREST])
    test("steps", "5. Kenrith's Transformation and Rapid Hybridization become 2 Bombs of 4", OUT, IN)
if "2" in PARTS:                             # the deck of step 5, with something different
    test("other ways", "the five new Bombs cost 5", OUT, dearer(BOMBS) + [FOREST])
    test("other ways", "Explore and Growth Spiral leave, and not Fertile Ground and Ilysian Caryatid",
         THREATS + ["Explore", "Growth Spiral"] + ANSWERS, IN)
    test("other ways", "15 ramp pieces: a Bomb and the Forest do not come in", THREATS + ANSWERS, BOMBS[:4])
    test("other ways", "12 ramp pieces: Fanatic of Rhonas leaves too, for a Bomb of 4", OUT + ["Fanatic of Rhonas"], IN + [OTHER_BOMB])
    test("other ways", "11 ramp pieces: Rampant Growth leaves too, for another", OUT + ["Fanatic of Rhonas", "Rampant Growth"], IN + [OTHER_BOMB] * 2)
    test("other ways", "11 ramp pieces, and those two Bombs cost 5", OUT + ["Fanatic of Rhonas", "Rampant Growth"], IN + dearer([OTHER_BOMB] * 2))
    test("other ways", "36 lands: a sixth Bomb of 4 and not the Forest", OUT, BOMBS + [OTHER_BOMB])
    test("other ways", "38 lands: a second Forest and not the fifth Bomb", OUT, BOMBS[:4] + [FOREST] * 2)
    test("other ways", "Rampaging Baloths leaves too, for a Bomb of 4", OUT + ["Rampaging Baloths"], IN + [OTHER_BOMB])
if "3" in PARTS:                             # the deck of step 5, with another mulligan
    test("mulligan", "the old one", OUT, IN, rule=OLD_RULE)
    test("mulligan", "6 cards: always a ramp piece", OUT, IN, rule=RAMP_IN_SIX)
    test("mulligan", "7 cards: also a land that makes green", OUT, IN, need=G)

print("\nAn answer in hand by turn 5 (12 cards), by the number of answers:",
      {k: round(100 * (1 - comb(99 - k, 12) / comb(99, 12)), 1) for k in (15, 14, 13, 12)})
if len(PARTS) == 3:
    with open(HERE / "results.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, rows[0])
        writer.writeheader()
        writer.writerows(rows)

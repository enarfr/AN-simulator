"""Which new categories of cards help the plan? (commander and a Bomb by turn 4)

    python tests/test_new_categories/run.py [parts]

Parts: 1 today's deck, 2 the deck of test_deck_changes, 3 how many, 4 with opponents that remove the commander,
5 the spell-lands that the owner likes, with Barkchannel Pathway.
Each one takes about two minutes and writes its rows in results_<part>.csv.
"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from model import build, exchange, play_games
from lib.optimization import B, D, L, O, R, rule_policy

N = 400_000
SEVEN = [{"L": 2, "R": 1, "B": 1}, {"L": 3, "Lmax": 4, "R": 1, "Rmax": 1}]
RULE = rule_policy((SEVEN, SEVEN, [{"L": 2, "R": 1}, {"L": 3, "B": 1}], [{"L": 2}, {"L": 1, "R": 1}], {}),
                   n_mulligans=4, priority=(R, L, O, D, B), hold={"L": 3, "R": 1, "B": 1})
# Places for the new cards. The model does not know what an Other does, so any four give the same.
OTHERS = ["Combine Chrysalis", "Idol of Oblivion", "Up the Beanstalk", "Rhystic Study"]
BASICS = ["Forest", "Island", "Forest", "Island"]
TODAY = build()
CHANGED = exchange(build(), ["Littjara Mirrorlake", "Mosswort Bridge", "Myriad Landscape", "Island", "Fertile Ground",
                             "Koma, Cosmos Serpent", "Gruff Triplets", "Ilysian Caryatid", "Kenrith's Transformation",
                             "Rapid Hybridization"],
                   ["Willowrush Verge", "Waterlogged Grove", "Barkchannel Pathway", "Misty Rainforest", "Forest"] + ["Bomb 4"] * 5)
GROUPS = {
    "4 basics": ["Forest", "Island"] * 2,
    "4 ramp pieces of 2 mana": ["ramp 2"] * 4,
    "4 Bombs of 4 mana": ["Bomb 4"] * 4,
    "4 Bombs of 5 mana": ["Bomb 5"] * 4,
    "4 cantrips": ["cantrip"] * 4,
    "4 spell-lands, untapped": ["untapped spell-land G", "untapped spell-land U"] * 2,
    "4 spell-lands, tapped": ["tapped spell-land G", "tapped spell-land U"] * 2,
    "4 landcyclers of 1 mana": ["Forest cycler 1", "Island cycler 1"] * 2,
    "4 landcyclers of 2 mana": ["Forest cycler 2", "Island cycler 2"] * 2,
    "4 tutors of 1 mana, to the top": ["Worldly Tutor", "Mystical Tutor", "Sylvan Tutor", "Personal Tutor"],
    "4 tutors of 3 mana, to the hand": ["tutor of 3 to the hand"] * 4,
}
COLUMNS = ("plan", "plan, cards left", "plan T5", "second Bomb", "commander T3", "new card used", "commander lost",
           "commander saved")
rows = []


def test(label, deck, out=(), new=(), risk=0.0):
    r = play_games(exchange(deck, out, new) if new else deck, RULE, n=N, risk=risk)
    rows.append({"deck": label, "risk": risk, **{c: round(float(r[c]), 1) for c in COLUMNS}})
    print(*rows[-1].values(), sep=" | ", flush=True)


for part in sys.argv[1:] or "12345":
    rows.clear()
    print("deck", "risk", *COLUMNS, sep=" | ")
    if part in "12":
        deck = TODAY if part == "1" else CHANGED
        test("the deck", deck)
        for label, new in GROUPS.items():
            test(label + " for Others", deck, OTHERS, new)
        for label in ("4 spell-lands, untapped", "4 spell-lands, tapped", "4 landcyclers of 1 mana"):
            test(label + " for basics", deck, BASICS, GROUPS[label])
    if part == "3":
        lands = GROUPS["4 spell-lands, untapped"]
        for k in (1, 2, 3):
            test(f"{k} spell-lands for Others", CHANGED, OTHERS[:k], lands[:k])
        more = OTHERS + ["Toski, Bearer of Secrets", "Ohran Frostfang"]
        test("6 spell-lands for Others", CHANGED, more, (lands * 2)[:6])
        test("4 spell-lands for Others and 2 for basics", CHANGED, OTHERS + BASICS[:2], lands + lands[:2])
        test("2 spell-lands and 2 landcyclers for Others", CHANGED, OTHERS, lands[:2] + GROUPS["4 landcyclers of 1 mana"][:2])
        test("the same, and 2 tutors", CHANGED, more, lands[:2] + GROUPS["4 landcyclers of 1 mana"][:2] + ["Worldly Tutor", "Mystical Tutor"])
        test("2 tutors", CHANGED, OTHERS[:2], ["Worldly Tutor", "Mystical Tutor"])
    if part == "4":
        for risk in (0.15, 0.3):
            test("the deck", CHANGED, risk=risk)
            for mana in (0, 1, 2):
                test(f"4 shields of {mana} mana for Others", CHANGED, OTHERS, [f"shield {mana}"] * 4, risk=risk)
            test("4 spell-lands for Others", CHANGED, OTHERS, GROUPS["4 spell-lands, untapped"], risk=risk)
            test("4 Bombs of 4 mana for Others", CHANGED, OTHERS, GROUPS["4 Bombs of 4 mana"], risk=risk)
    if part == "5":
        picks = {"Sink into Stupor": "untapped spell-land U", "Bridgeworks Battle": "untapped spell-land G",
                 "Disciple of Freyalise": "untapped spell-land G", "Sea Gate Restoration": "untapped spell-land U",
                 "Turntimber Symbiosis": "untapped spell-land G"}
        more = OTHERS + ["Toski, Bearer of Secrets"]
        pathway = ["Myriad Landscape"], ["Barkchannel Pathway"]
        base = [("today's deck", TODAY), ("today's deck, Pathway", exchange(TODAY, *pathway)), ("ten changes", CHANGED)]
        first = list(picks)[:3]
        for name, deck in base:
            test(name, deck)
            for cards in (first[:2], first, first + ["Sea Gate Restoration"], first + ["Turntimber Symbiosis"], list(picks)):
                test(name + ": " + ", ".join(cards), deck, more[:len(cards)], [picks[c] for c in cards])
        test("today's deck, Pathway instead of an Island", TODAY, ["Island"], ["Barkchannel Pathway"])
    with open(HERE / f"results_{part}.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, rows[0])
        writer.writeheader()
        writer.writerows(rows)

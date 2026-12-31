"""What do spells with a land on the other face add to the deck, and what else could take the same places?

    python tests/8.2_new_categories/run.py

It writes results.csv here. The cards take the places of Others in today's deck and in the one that step 6 of tests/8.1_deck_changes
leaves, always with the new mulligan and in the same 2 million games. Step 7 is the second one with the first two spell-lands, and
revision 2 has them too: the last part adds another one to it.
A spell-land is a land when there is no other in hand, or when with the others the commander, a Bomb or a ramp piece would have to wait.
If not, it stays in hand as a useful card. For the mulligan it is a land.
"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "8.1_deck_changes"), str(HERE.parent / "5.1_ramp_ranking")]
from run import COLUMNS, FINAL, play, rates, until
from pieces import BOMBS4, BOMBS6, COMMANDER, DONE, HAND, LANDS4, USEFUL4, spell_land

# The ones that the owner has not ruled out: the colour of the land and the cost of the spell
OWNER = {"Sink into Stupor": ("U", 3), "Bridgeworks Battle": ("G", 3), "Disciple of Freyalise": ("G", 6), "Sea Gate Restoration": ("U", 7),
         "Turntimber Symbiosis": ("G", 7)}
FACES = {name: spell_land(*face) for name, face in OWNER.items()}
# Their places. The simulator does not know what an Other does, so any of them give the same. The first two are the ones that leave in step 7
PLACES = ["Rapid Hybridization", "Kenrith's Transformation", "Combine Chrysalis", "Idol of Oblivion", "Rhystic Study", "Toski, Bearer of Secrets"]
FOUR = {"spell-lands": [spell_land("G", 3), spell_land("U", 3)] * 2, "basics": ["Forest", "Island"] * 2, "Bombs of 4 mana": [("B", 4, "G"), ("B", 4, "U")] * 2,
        "ramp pieces of 2 mana": ["Into the North", "Edge of Autumn", "Shimmerwilds Growth", "Glimpse the Core"],
        "draw cards": ["Abundant Harvest", "Sleight of Hand", "Elven Farsight", "Consider"]}
START = {"today": {}, "step 6": until(6), "revision 2": FINAL}
rows = []


def test(part, deck, label, changes):
    g = play(START[deck] | changes)
    values = rates(*(g[:, c] for c in (DONE, COMMANDER, USEFUL4, BOMBS6, LANDS4, BOMBS4, HAND)))
    rows.append({"part": part, "deck": deck, "change": label, **dict(zip(COLUMNS[3:], (round(v, 4) for v in values)))})
    print(f"{part:11}{deck:11}{label:84}", *(f"{v:6.2f}" for v in values), flush=True)


others = lambda new: dict(zip(PLACES, new))

if __name__ == "__main__":
    for deck in ("today", "step 6"):
        test("four", deck, "nothing", {})
        for name, new in FOUR.items():
            test("four", deck, f"4 {name}", others(new))
    for k in range(1, 7):
        test("how many", "step 6", f"{k} spell-lands", others((FOUR["spell-lands"] * 2)[:k]))
    first = list(OWNER)[:3]
    for deck in ("today", "step 6"):
        for names in (first[:1], first[:2], first, first + ["Sea Gate Restoration"], first + ["Turntimber Symbiosis"], list(OWNER)):
            test("owner", deck, ", ".join(names), others([FACES[n] for n in names]))
    disciple, sea_gate = FACES["Disciple of Freyalise"], FACES["Sea Gate Restoration"]
    for label, changes in (("nothing", {}), ("Disciple of Freyalise instead of an Other", {PLACES[2]: disciple}),
                           ("Disciple of Freyalise instead of an Island", {"Island": disciple}),
                           ("Disciple of Freyalise instead of a Forest", {"Forest": disciple}),
                           ("Sea Gate Restoration instead of an Island", {"Island": sea_gate}),
                           ("Disciple of Freyalise and Sea Gate Restoration instead of a Forest and an Island", {"Forest": disciple, "Island": sea_gate})):
        test("one more", "revision 2", label, changes)
    with open(HERE / "results.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, rows[0])
        writer.writeheader()
        writer.writerows(rows)

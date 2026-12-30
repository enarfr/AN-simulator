"""How many lands should the final deck have, and which cards should leave for them?

    python tests/8.1_deck_changes/lands.py

It writes lands.csv here, in about two minutes. The final deck of run.py, with the new mulligan and in the same 2 million games, has
36 lands with Tangled Florahedron. Here one to five more come in, in the places of Others or of the new Bombs. In the last part,
two of them are the spells with a land on the other face that the owner likes (tests/8.2_new_categories).
"""
import csv
from pathlib import Path

from run import COLUMNS, FINAL, play, rates
from pieces import BOMBS4, BOMBS6, COMMANDER, DONE, HAND, LANDS4, USEFUL4, spell_land

HERE = Path(__file__).resolve().parent
# The simulator does not know what an Other does, so any of them give the same
OTHERS = ["Combine Chrysalis", "Idol of Oblivion", "Up the Beanstalk", "Rhystic Study", "Toski, Bearer of Secrets"]
BOMBS = ["Twitching Doll", "Ilysian Caryatid", "Rapid Hybridization"]                 # the places of three of the new Bombs
ANSWERS = ["Kenrith's Transformation", "Rapid Hybridization"]                         # the two answers that become Bombs
IN_TURNS = ["Forest", "Island", "Forest", "Island", "Forest"]
SPELL_LANDS = [spell_land("U", 3), spell_land("G", 3)]                                # Sink into Stupor and Bridgeworks Battle
rows = []


def test(part, label, changes):
    g = play(FINAL | changes)
    values = rates(*(g[:, c] for c in (DONE, COMMANDER, USEFUL4, BOMBS6, LANDS4, BOMBS4, HAND)))
    rows.append({"part": part, "the final deck, with": label, **dict(zip(COLUMNS[3:], (round(v, 2) for v in values)))})
    print(f"{part:38}{label:64}", *(f"{v:6.2f}" for v in values), flush=True)


test("nothing", "36 lands", {})
for k in range(1, 5):
    test("Forests instead of Others", f"{36 + k} lands", dict.fromkeys(OTHERS[:k], "Forest"))
for k in range(2, 6):
    test("Forests and Islands instead of Others", f"{36 + k} lands", dict(zip(OTHERS[:k], IN_TURNS)))
for k in range(1, 4):
    test("Forests and Islands instead of Bombs", f"{36 + k} lands", dict(zip(BOMBS[:k], IN_TURNS)))
test("spell-lands", "Sink into Stupor and Bridgeworks Battle instead of two Others", dict(zip(OTHERS, SPELL_LANDS)))
test("spell-lands", "the same two instead of the two answers, that do not become Bombs", dict(zip(ANSWERS, SPELL_LANDS)))
test("spell-lands", "two Forests instead of the two answers, that do not become Bombs", dict.fromkeys(ANSWERS, "Forest"))
with open(HERE / "lands.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)

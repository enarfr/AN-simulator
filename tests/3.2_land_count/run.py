"""How many lands? The scale of the video, Karsten's formula and the plan of the report.

    python tests/3.2_land_count/run.py

15 seconds. It writes results.csv here.
"""
import csv
import sys
from math import comb
from pathlib import Path

HERE, ROOT = Path(__file__).parent, Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.cards import load_deck
from lib.optimization import B, D, L, O, R, real_deck, rule_policy, simulate, summary

SEVEN = [{"L": 2, "R": 1, "B": 1}, {"L": 3, "Lmax": 4, "R": 1, "Rmax": 1}]
RULE = rule_policy((SEVEN, SEVEN, [{"L": 2, "R": 1}, {"L": 3, "B": 1}], [{"L": 2}, {"L": 1, "R": 1}], {}),
                   n_mulligans=4, priority=(R, L, O, D, B), hold={"L": 3, "R": 1, "B": 1})
rows = []


# --- 1. Four lands by turn 4 ---------------------------------------------------------------
def at_least(k, copies, seen, deck=99):
    return sum(comb(copies, i) * comb(deck - copies, seen - i) for i in range(k, seen + 1)) / comb(deck, seen)


def with_mulligans(lands, k=4, draws=4):
    """The same with a free mulligan: 3 to 5 lands in the first hand, 2 to 5 in the second. The third
    one puts back a card, a land if it has 4 or more."""
    chance, reached = 0, 1
    for least in (3, 2, 0):
        hands = {h: comb(lands, h) * comb(99 - lands, 7 - h) / comb(99, 7) for h in range(8)}
        kept = {h: p for h, p in hands.items() if least <= h <= 5 or least == 0}
        for h, p in kept.items():
            left = h - (least == 0 and h >= 4)
            chance += reached * p * at_least(k - left, lands - h, draws, 92) if left < k else reached * p
        reached *= 1 - sum(kept.values())
    return chance


print("1. Four lands by turn 4 (%): the video (12 cards), 11 cards, 11 cards with a free mulligan")
for n in range(36, 44):
    video, right, mulligan = at_least(4, n, 12), at_least(4, n, 11), with_mulligans(n)
    print(f"   {n} lands: {100 * video:.1f}  {100 * right:.1f}  {100 * mulligan:.1f}")
    rows.append({"part": "four lands by turn 4", "deck": f"{n} lands", "12 cards, as in the video": round(100 * video, 1),
                 "11 cards": round(100 * right, 1), "11 cards, free mulligan": round(100 * mulligan, 1)})

# --- 2. Karsten's formula: 31.42 + 3.13 x mean mana value - 0.28 x cheap draw and ramp -------
cards = load_deck()[0]
spells = [c for c in cards if c["simulation_category"] != "Land"]
cheap = [c["name"] for c in spells if c["cmc"] <= 2 and {"Ramp", "Draw"} & set(c["tags"])
         and c["name"] not in ("Tangled Florahedron", "Three Steps Ahead", "Idol of Oblivion")]
n, mana = sum(c["quantity"] for c in spells), sum(c["cmc"] * c["quantity"] for c in spells)
more = sum(5 - c["cmc"] for c in spells if "{X}" in (c.get("mana_cost") or ""))     # X is 0 as printed, but they are cast for 5
print(f"\n2. Karsten's formula. Cheap draw and ramp ({len(cheap)}): {', '.join(cheap)}")
for note, extra in (("", 0), (", X spells at 5 mana", more)):
    for label, size, total, few, has in (("today's deck", n, mana, len(cheap), 35),
                                         ("recommended deck", n - 1, mana - 4 * 2 + 3 * 5, len(cheap) - 4, 36)):
        mean = (total + extra) / size
        needs = 31.42 + 3.13 * mean - 0.28 * few
        print(f"   {label}{note}: mean mana value {mean:.2f}, {few} cheap ones: {needs:.1f} lands. "
              f"It has {has}, plus Tangled Florahedron (0.38)")
        rows.append({"part": "Karsten's formula", "deck": label + note, "lands that it asks for": round(needs, 1),
                     "lands that it has": has + 0.38})

# --- 3. The plan with more lands -----------------------------------------------------------
CUT, ADD = ["Planar Genesis", "Growth Spiral", "Lotus Cobra", "Explore"], "BBB"
OTHERS = ["Ezuri's Predation", "Craterhoof Behemoth", "Somberwald Beastmaster", "Avenger of Zendikar", "Koma, Cosmos Serpent",
          "Rampaging Baloths"]
CANTRIPS = ["Brainstorm", "Opt", "Ponder", "Preordain"]


def test(part, label, cut, add):
    s = summary(simulate(real_deck(CUT + cut, [*ADD, *add], real_costs=True), RULE, n_sim=1_000_000),
                ("T4", "T4g3", "T5", "B2", "C3", "flood"))
    rows.append({"part": part, "deck": label, "plan success": round(s["T4"], 1), "with cards left": round(s["T4g3"], 1),
                 "plan by turn 5": round(s["T5"], 1), "second Bomb": round(s["B2"], 1), "commander T3": round(s["C3"], 1),
                 "3+ spare lands": round(s["flood"], 1)})
    print("  ", *list(rows[-1].values())[1:], sep=" | ", flush=True)


print("\n3. Recommended deck (37 lands). Lands in place of Others, and nothing else changes")
print("   lands | plan | with cards left | by turn 5 | second Bomb | commander T3 | 3+ spare lands")
test("lands for Others", "36 lands", [], "O")
for k in range(0, 7):
    if k != 5:
        test("lands for Others", f"{37 + k} lands", OTHERS[:k], "L" * (k + 1))
print("   Lands out for cheap draw (1 mana, draws a card), with 37 lands at the start")
test("cheap draw for lands", "36 lands, 1 more cantrips", [], "D")
test("cheap draw for lands", "36 lands, 1 more copy of Preordain", [], ["Preordain"])     # it also chooses the card: scry 2
test("cheap draw for lands", "34 lands, 3 more cantrips", ["Island", "Forest"], "DDD")
print("   Karsten's exchange: one land out for 3 or 4 cheap cards, and the other places come from Others")
for k in (3, 4):
    test("Karsten's exchange", f"36 lands, {k} more cantrips", OTHERS[:k - 1], "D" * k)
    test("Karsten's exchange", f"36 lands, {k} more copies of Preordain", OTHERS[:k - 1], ["Preordain"] * k)
    test("Karsten's exchange", f"36 lands, {k} more ramp pieces", OTHERS[:k - 1], "R" * k)

# --- 4. Lands or ramp, with the same number of the two together (data of the report) ----------
print("\n4. 48 lands and ramp pieces together, 20 Bombs (tests/2.1_deck_optimization/grid.csv)")
grid = {r["deck"]: r for r in csv.DictReader(open(ROOT / "tests/2.1_deck_optimization/grid.csv")) if r["described as"] == "real decklist"}
for lands in range(33, 42):
    r = grid.get(f"{lands}/{48 - lands}/20/5")
    if r:
        rows.append({"part": "lands or ramp", "deck": f"{lands} lands, {48 - lands} ramp",
                     "plan success": round(float(r["T4"]), 1), "with cards left": round(float(r["T4g3"]), 1),
                     "plan by turn 5": round(float(r["T5"]), 1), "second Bomb": round(float(r["B2"]), 1)})
        print("  ", *list(rows[-1].values())[1:], sep=" | ")

with open(HERE / "results.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, list(dict.fromkeys(k for r in rows for k in r)))
    writer.writeheader()
    writer.writerows(rows)

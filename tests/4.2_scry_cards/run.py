"""Do the cards of 1 mana that only scry or surveil help the plan?

    python tests/4.2_scry_cards/run.py

It writes results.csv here. Each card takes the place of one of the Others in today's deck, and then the place of Brainstorm, always in
the same 2 million games of lib/optimization.py. The cards that only scry are described by how many cards they see and by their colour,
because several cards do the same. Eye of Jace surveils 1 in every upkeep: that is three cards by turn 4, and it plays as a card that
sees the three at once.
"""
import csv
import sys
from pathlib import Path

HERE, ROOT = Path(__file__).parent, Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib import cards as library
from lib.optimization import real_deck, rule_policy, simulate, summary

N, SEED = 2_000_000, 2027
RULE = rule_policy({"L": 2, "R": 1}, 5)
SCRY = {"Eye of Jace": (3, ""), "Mystic Speculation": (3, "U"), "Candy Trail": (2, ""), "Wild Hypothesis": (2, "G"),
        "Faerie Seer": (2, "U"), "Sentinel Totem": (1, ""), "Wall of Runes": (1, "U")}
NAMES = {"T4": "plan success", "T4g3": "with cards left"}


def scry_card(name):
    """The card as lib.cards would leave it. Its scry goes in `draw`, and with "only scry" it draws nothing."""
    n, colour = SCRY[name]
    return {"name": name, "cmc": 1, "type_line": "Artifact", "simulation_category": "Draw", "category": "Draw", "tags": [],
            "mana": {"cost": colour}, "draw": {"rule": "only scry", "cards": n}}


known = library.load_candidates()
library.load_candidates = lambda: known | {name: scry_card(name) for name in SCRY}
rates = lambda cut=(), add=(): summary(simulate(real_deck(list(cut), list(add), real_costs=True), RULE, N, SEED), tuple(NAMES))
today, rows = rates(), []
for name in [*SCRY, "Portent", "Serum Visions", "Elven Farsight", "Consider", "Forest"]:
    row = {"card": name, "sees": SCRY[name][0] if name in SCRY else "", "draws a card": "no" if name in SCRY or name == "Forest" else "yes"}
    for place in ("Rhystic Study", "Brainstorm"):
        s = rates([place], [name])
        row |= {f"{label}, instead of {'an Other' if place == 'Rhystic Study' else place}": round(s[k] - today[k], 2) for k, label in NAMES.items()}
    rows.append(row)
    print(*row.values(), sep=" | ", flush=True)
with open(HERE / "results.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, rows[0])
    writer.writeheader()
    writer.writerows(rows)

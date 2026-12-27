"""What do the five draw cards of mana value 1 add to the plan? With and without them, and card by card.

    python tests/test_one_mana_draw/run.py

15 seconds. It writes results.csv here. The games are those of lib/optimization.py, and the text of each card is in
lib/draw.py. check.py tests that text, and the choices of the player.
"""
import csv
import sys
from pathlib import Path

HERE, ROOT = Path(__file__).parent, Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib import optimization as sim

sim.HORIZON = 5                              # nothing after turn 5 is measured here
from lib.optimization import B, D, L, O, R, per_game, real_deck, rule_policy, simulate, summary

FIVE = ["Gitaxian Probe", "Preordain", "Opt", "Ponder", "Brainstorm"]
TODAY = rule_policy({"L": 2, "R": 1}, 5)
SEVEN = [{"L": 2, "R": 1, "B": 1}, {"L": 3, "Lmax": 4, "R": 1, "Rmax": 1}]
NEW = rule_policy((SEVEN, SEVEN, [{"L": 2, "R": 1}, {"L": 3, "B": 1}], [{"L": 2}, {"L": 1, "R": 1}], {}),
                  n_mulligans=4, priority=(R, L, O, D, B), hold={"L": 3, "R": 1, "B": 1})
CUT, ADD = ["Planar Genesis", "Growth Spiral", "Lotus Cobra", "Explore"], list("BBBL")      # recommended deck
RATES = {"T4": "plan success", "T4g3": "success with cards left", "T5": "plan by turn 5"}
MANY, FEW = 2_000_000, 500_000
rows, played = [], {}


def play(part, name, out=(), into=(), rule=TODAY, n=FEW, against=None, texts=True):
    """Today's deck with some cards changed, always with the same shuffles. It adds a row to the results, with the
    difference from the version `against` in the same games. "O" is a card that does nothing for the plan, and "D" one
    that costs 1 and only draws a card. Without `texts`, the draw spells follow the old rules of the simulator."""
    games = simulate(real_deck(list(out), list(into), real_costs=True, texts=texts), rule, n, seed=2027)          # the games of the report
    played[part, name] = games
    done, commander, bomb = games[:, sim.DONE] <= 4, games[:, sim.COMMANDER] <= 3, games[:, sim.BOMBS4] > 0
    row = {"part": part, "version": name, "games": n}
    row |= {label: summary(games, (key,))[key] for key, label in RATES.items()}
    row |= {"no commander on turn 3": 100 * (~done & ~commander).mean(), "no Bomb in hand": 100 * (~done & commander & ~bomb).mean(),
            "no mana for the Bomb": 100 * (~done & commander & bomb).mean()}
    if against:
        other = played[against]
        n = min(n, len(other))
        row["compared with"] = " ".join(against)
        for key, label in RATES.items():
            change = per_game(games[:n], key) - per_game(other[:n], key)
            row["change in " + label] = change.mean()
            if key == "T4":
                error = change.std() / n ** 0.5
        row["standard error of the first change"] = error
    rows.append({k: round(v, 3) if isinstance(v, float) else v for k, v in row.items()})
    print("  ", name, "|", *(f"{row[label]:.2f}" for label in RATES.values()),
          "|", *(f"{row['change in ' + label]:+.2f}" for label in RATES.values() if against), flush=True)


print("   version | plan success, with cards left, by turn 5 | change in each one")
print("1. Today's deck and mulligan, with and without the five")
play("1.", "without the five", FIVE, "OOOOO", n=MANY)
play("1.", "today", n=MANY, against=("1.", "without the five"))
play("1.", "only Gitaxian Probe", FIVE[1:], "OOOO", against=("1.", "without the five"))

print("2. Without each one, and with one that only draws a card in its place")
for card in FIVE:
    play("2.", f"without {card}", [card], "O", against=("1.", "today"))
for card in FIVE[1:]:
    play("2.", f"{card} only draws a card", [card], "D", against=("1.", "today"))

print("3. With the old rules: Ponder and Brainstorm only draw a card, and Opt and Preordain keep what the plan lacks")
play("3.", "today", n=MANY, against=("1.", "without the five"), texts=False)

print("4. Other cards in the same five places")
for name, five in (("5 ramp pieces of 2 mana", "RRRRR"), ("5 Bombs of 5 mana", "BBBBB"), ("5 basic lands", "LLLLL"),
                   ("5 Bombs of 4 mana", [("B", 4, "G")] * 5)):
    play("4.", name, FIVE, five, against=("1.", "without the five"))

print("5. Recommended deck and mulligan")
play("5.", "without the five", CUT + FIVE, ADD + list("OOOOO"), NEW, MANY)
play("5.", "with the five", CUT, ADD, NEW, MANY, against=("5.", "without the five"))

with open(HERE / "results.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, list(dict.fromkeys(k for r in rows for k in r)))
    writer.writeheader()
    writer.writerows(rows)

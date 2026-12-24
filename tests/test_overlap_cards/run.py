"""How much is a card with two jobs worth? Exact calculation, without a simulator.

    python3 tests/test_overlap_cards/run.py

A few seconds. It writes results.csv here.
"""
import csv
from math import comb
from pathlib import Path

HERE = Path(__file__).parent
rows = []


def covered(ramp, draw, answers, both, seen, need=(1, 1, 1), deck=99):
    """Chance of having, among the cards seen, different cards for every job: `need` is how many ramp
    pieces, draw spells and answers. `both` cards can be used as draw or as an answer, but only once."""
    good, rest = 0, deck - ramp - draw - answers - both
    for r in range(need[0], min(ramp, seen) + 1):
        for d in range(min(draw, seen - r) + 1):
            for a in range(min(answers, seen - r - d) + 1):
                for x in range(min(both, seen - r - d - a) + 1):
                    if max(0, need[1] - d) + max(0, need[2] - a) <= x and seen - r - d - a - x <= rest:
                        good += (comb(ramp, r) * comb(draw, d) * comb(answers, a) * comb(both, x)
                                 * comb(rest, seen - r - d - a - x))
    return 100 * good / comb(deck, seen)


print("12 ramp pieces, and 12 draw spells and 12 answers on paper. Chance of having what is needed (%)")
print("cards with two jobs | places used | one of each by turn 5 | one ramp, two draw, two answers by turn 7")
for both in (0, 2, 4, 6, 8):
    values = [covered(12, 12 - both, 12 - both, both, 12), covered(12, 12 - both, 12 - both, both, 14, (1, 2, 2))]
    rows.append({"part": "12/12/12 on paper", "cards with two jobs": both, "places": 36 - both,
                 "one of each by turn 5": round(values[0], 1), "1 ramp, 2 draw, 2 answers by turn 7": round(values[1], 1)})
    print(f"   {both} | {36 - both} | {values[0]:.1f} | {values[1]:.1f}")


def worth(both, seen, need):
    """How many cards with one job give the same as `both` cards with two, one by one."""
    target = covered(12, 12 - both, 12 - both, both, seen, need)
    steps = [covered(12, 12 - both + (k + 1) // 2, 12 - both + k // 2, 0, seen, need) for k in range(0, 2 * both + 1)]
    k = next(i for i, v in enumerate(steps) if v >= target)
    return (k - (steps[k] - target) / (steps[k] - steps[k - 1])) / both


print("\nWhat each of those cards is worth, in cards with one job")
for need, seen, label in (((1, 1, 1), 12, "one of each by turn 5"), ((1, 2, 2), 14, "one ramp, two draw, two answers by turn 7"),
                          ((1, 3, 3), 17, "one ramp, three draw, three answers by turn 10")):
    values = {both: worth(both, seen, need) for both in (2, 4, 8)}
    rows += [{"part": "worth in cards with one job", "need": label, "cards with two jobs": b, "worth": round(v, 2)} for b, v in values.items()]
    print(f"   {label}: " + ", ".join(f"{v:.2f} with {b} of them" for b, v in values.items()))

print("\nThe same places for everybody (36): is it better to add cards with one job or with two?")
for label, deck in (("12/12/12, one job each", (12, 12, 12, 0)), ("12/10/10 and 4 with two jobs", (12, 10, 10, 4)),
                    ("12/8/8 and 8 with two jobs", (12, 8, 8, 8))):
    v = covered(*deck, 12), covered(*deck, 14, (1, 2, 2))
    rows.append({"part": "36 places", "deck": label, "one of each by turn 5": round(v[0], 1), "1 ramp, 2 draw, 2 answers by turn 7": round(v[1], 1)})
    print(f"   {label}: {v[0]:.1f} | {v[1]:.1f}")

with open(HERE / "results.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, list(dict.fromkeys(k for r in rows for k in r)))
    writer.writeheader()
    writer.writerows(rows)

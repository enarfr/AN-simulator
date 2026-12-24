"""Is the curve of the deck wrong? The two tables of the videos, Karsten's and the deck's, compared.

    /home/enarf/miniforge3/envs/AN-simulator/bin/python tests/test_mana_curve/run.py

Less than a minute. It uses the model of goldfish.py and writes results.csv here.
"""
import csv
from pathlib import Path

from goldfish import mana_in_play

HERE = Path(__file__).parent
rows = []


def pad(curve):
    return list(curve) + [0] * (8 - len(curve))


# --- 1. Is Karsten's best deck also the best one here? ----------------------------------------
best = dict(lands=39, ramp=8, curve=(6, 12, 13, 0, 13, 8))
top = mana_in_play(**best, n=1_000_000)[0]
better, worst = [], 0
for out in range(8):                          # 0 to 5 are the costs, 6 the ramp and 7 the lands
    for new in range(8):
        deck = [*best["curve"], best["ramp"], best["lands"]]
        if out == new or deck[out] == 0:
            continue
        deck[out] -= 1
        deck[new] += 1
        value = mana_in_play(lands=deck[7], ramp=deck[6], curve=deck[:6], n=1_000_000)[0]
        better += [100 * (value / top - 1)] if value > top else []
        worst = min(worst, 100 * (value / top - 1))
print(f"1. Karsten's best deck for a 4-mana commander gives {top:.2f}. Of the decks with one card changed, "
      f"{len(better)} are better, by {max(better, default=0):.2f}% at most. The worst one loses {-worst:.2f}%")

# --- 2. The curves, with 38 lands and 12 ramp pieces ------------------------------------------
curves = {                                   # 49 cards that are neither lands nor ramp, by cost 1, 2, 3...
    "Karsten (52 cards, scaled)": (6, 11, 12, 0, 12, 8),
    "video on the ratio (61 cards, without 12 ramp of 2 mana)": (6, 8, 19, 10, 4, 2),
    "video on the curve (39 cards, scaled)": (5, 13, 14, 9, 7, 1),
    "this deck": (8, 9, 4, 6, 13, 3, 4, 2),
    "this deck, its 9 cards of 6 or more moved to 3 mana": (8, 9, 13, 6, 13),
    "this deck, 4 of those 9 moved to 3 mana": (8, 9, 8, 6, 13, 3, 2, 0),
    "this deck, its 6 cards of 7 and 8 moved to 6 mana": (8, 9, 4, 6, 13, 9),
}


def improve(curve, turns):
    """Best curve that can be reached by moving one card at a time."""
    curve = pad(curve)
    value = mana_in_play(38, 12, curve)[turns]
    while True:
        moves = []
        for out in range(8):
            for new in range(8):
                if out != new and curve[out]:
                    other = curve.copy()
                    other[out] -= 1
                    other[new] += 1
                    moves.append((mana_in_play(38, 12, other)[turns], other))
        found = max(moves)
        if found[0] <= value * 1.0002:       # less than that is noise
            return curve
        value, curve = found


for turns, label in ((0, "best for 7 turns"), (1, "best for 10 turns")):
    curves[label] = tuple(improve(curves["Karsten (52 cards, scaled)"], turns))
results = {label: mana_in_play(38, 12, curve, n=1_000_000) for label, curve in curves.items()}
top7, top10 = max(r[0] for r in results.values()), max(r[1] for r in results.values())
print("\n2. Mana in play with 38 lands and 12 ramp pieces, compared with the best curve (100)")
for label, (seven, ten, _) in results.items():
    curve = "/".join(map(str, curves[label]))
    rows.append({"part": "curves", "deck": label, "curve (1/2/3... mana)": curve, "7 turns": round(100 * seven / top7, 1),
                 "10 turns": round(100 * ten / top10, 1)})
    print(f"   {label}: {curve}: {100 * seven / top7:.1f} in 7 turns, {100 * ten / top10:.1f} in 10")

# --- 3. How many cards at the cost of the commander? --------------------------------------------
print("\n3. Cards that cost the same as the commander (the others go half one mana below and half above)")
around = {3: (6, 10, 10, 10, 8, 5), 4: (6, 10, 10, 10, 8, 5), 5: (6, 9, 10, 10, 9, 5)}
for commander, curve in around.items():
    values = {}
    for k in (0, 4, 8, 12, 16):
        c = list(curve)
        moved = c[commander - 1] - k
        c[commander - 1] = k
        c[commander - 2] += moved - moved // 2
        c[commander] += moved // 2
        values[k] = mana_in_play(38, 12, c, commander=commander, n=1_000_000)
    top = max(v[0] for v in values.values())
    print(f"   {commander}-mana commander:", ", ".join(f"{k} cards {100 * v[0] / top:.1f}" for k, v in values.items()))
    rows += [{"part": "cards at the commander's cost", "deck": f"{commander}-mana commander, {k} cards of its cost",
              "7 turns": round(100 * v[0] / top, 1)}
             for k, v in values.items()]

with open(HERE / "results.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, list(dict.fromkeys(k for r in rows for k in r)))
    writer.writeheader()
    writer.writerows(rows)

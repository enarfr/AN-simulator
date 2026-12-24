"""How should 24 places be shared between ramp and draw? By cost of the commander and length of the game.

    /home/enarf/miniforge3/envs/AN-simulator/bin/python tests/test_ramp_draw_split/run.py

Less than a minute. It uses the model of tests/test_mana_curve/goldfish.py and writes results.csv here.
"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "test_mana_curve"))
from goldfish import ENGINE, ONCE, mana_in_play

# The other 37 cards: the table of the video on the curve, by cost of the commander, less two cards
CURVES = {2: (5, 8, 11, 8, 4, 1), 3: (4, 10, 8, 9, 5, 1), 4: (4, 9, 10, 7, 6, 1), 5: (4, 9, 9, 9, 5, 1),
          6: (4, 9, 9, 9, 6, 0), 7: (4, 9, 9, 9, 6, 0), 8: (4, 9, 9, 9, 6, 0)}
VIDEO = {2: 8, 3: 10, 4: 12, 5: 14, 6: 14, 7: 16, 8: 16}             # ramp pieces in the video's scale
SPLITS = range(2, 25, 2)                                             # ramp pieces out of 24
rows = []


def best_policy(commander, ramp, kind, price):
    """The draw spells are cast in the best of three ways: first, with what is left over, or when there
    is little else to cast. Returns the mana in play in 7 and in 10 turns."""
    tries = [mana_in_play(38, ramp, CURVES[commander], commander, 24 - ramp, kind, price, policy) for policy in range(3)]
    return [max(t[turns] for t in tries) for turns in (0, 1)]


for name, kind, price in (("draws 2 cards, 3 mana", ONCE, 3), ("draws a card every turn, 3 mana", ENGINE, 3)):
    print(f"\nDraw spell that {name}. Best number of ramp pieces out of 24, and what the video's number keeps (%)")
    for commander in CURVES:
        values = {r: best_policy(commander, r, kind, price) for r in SPLITS}
        line = f"   {commander}-mana commander (video {VIDEO[commander]}):"
        for turns, label in ((0, "7 turns"), (1, "10 turns")):
            top = max(v[turns] for v in values.values())
            best = max(values, key=lambda r: values[r][turns])
            close = [r for r in SPLITS if values[r][turns] >= 0.99 * top]
            keeps = 100 * values[VIDEO[commander]][turns] / top
            line += f" {label}: {best} ({min(close)} to {max(close)} within 1%), video keeps {keeps:.1f};"
            rows.append({"draw spell": name, "commander": commander, "turns": label, "best ramp of 24": best,
                         "within 1% of the best": f"{min(close)} to {max(close)}", "video's ramp": VIDEO[commander],
                         "video's result, best = 100": round(keeps, 1),
                         **{f"{r} ramp": round(100 * values[r][turns] / top, 1) for r in SPLITS}})
        print(line, flush=True)

# --- Is it better to draw once or every turn? -------------------------------------------------
print("\n4-mana commander, 12 ramp pieces and 12 draw spells of 3 mana. Mana in play:")
blank = best_policy(4, 12, 0, 99)            # the 12 draw spells can never be cast
for name, kind in (("no draw (12 blank cards)", 0), ("draws 2 cards once", ONCE), ("draws a card every turn", ENGINE)):
    seven, ten = best_policy(4, 12, kind, 3 if kind else 99)
    rows.append({"draw spell": f"compared: {name}", "commander": 4, "turns": "7 and 10",
                 "video's result, best = 100": f"{seven:.1f} and {ten:.1f}"})
    print(f"   {name}: {seven:.1f} in 7 turns ({100 * seven / blank[0] - 100:+.0f}%), {ten:.1f} in 10 ({100 * ten / blank[1] - 100:+.0f}%)")

with open(HERE / "results.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, rows[0])
    writer.writeheader()
    writer.writerows(rows)

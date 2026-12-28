"""Which ramp pieces of 2 mana or less add most to the deck?

    python tests/5.1_ramp_ranking/run.py

It writes results.csv here. Every piece takes the same place of the deck, the one of Explore, and is compared in the same
games with a card that does nothing. They count as ramp in the mulligan, unless a slow piece is better without that. The turns
are those of tests/5.2_landfall_ramp/late_game.py: the plan until turn 4, and then the most expensive threat first.

    pressure = mana of each threat that is cast (commander, Bombs, and other threats from turn 5) x attacks it still has

with the weights of the Bomb ranking: 1.8 on turn 2 (Sol Ring), 1.4 on turn 3, 1 on turn 4, 0.6 on turn 5 and 0.2 on turn 6. A nothing is 0, and
Rampant Growth is 100.
"""
import csv
import sys

import numpy as np
from pieces import HERE, MILLION, MINE, NAMES, PIECES, REFERENCE, RULE, TODAY, _games, make_deck, rates, special


def measure(pieces, millions, policy=TODAY, **deck):
    """What each piece adds to a card that does nothing: in the whole deck, and in the games that start with it in hand."""
    # A slow piece may be a bad reason to keep a hand: it is measured in both ways, and the best one counts
    # The pieces that do the same are played only once
    same = {p: next(q for q in pieces if repr(PIECES[q]) == repr(PIECES[p]) and special(q) == special(p)) for p in pieces}
    ways = [(p, c) for p in dict.fromkeys(same.values()) for c in ((True, False) if len(PIECES[p]) > 2 else (True,))]
    out = {p: {"squares": 0.0} | {f"{name}{where}": 0.0 for name in NAMES for where in ("", ", if in hand")} for p in ways}
    for k in range(millions):
        nothing = rates(_games(MILLION, *make_deck(None, **deck), *policy, 2026 + k))
        for p in ways:
            g = _games(MILLION, *make_deck(p[0], counts=p[1], **deck), *policy, 2026 + k)
            more, start = rates(g) - nothing, g[:, MINE] > 0
            for column, name in enumerate(NAMES):
                out[p][name] += more[:, column].mean() / millions
                out[p][f"{name}, if in hand"] += more[start, column].mean() / millions
            out[p]["squares"] += more[:, 0].var() / millions
    for row in out.values():
        row["error of pressure"] = (row.pop("squares") / millions / MILLION) ** 0.5
    best = {}
    for (p, counts), row in out.items():
        if p not in best or row["pressure"] > best[p]["pressure"]:
            best[p] = {"a reason to keep a hand": counts} | row
    return {p: dict(best[same[p]]) for p in pieces}


VERSIONS = {
    "today's deck": {}, "recommended mulligan": {"policy": RULE},
    "without Sol Ring": {"without": ["Sol Ring"]},
    "without the ramp that puts lands from the hand": {"without": ["Growth Spiral"]},
}

if __name__ == "__main__":
    rows = []
    for version, options in VERSIONS.items():
        if len(sys.argv) > 1 and version not in sys.argv[1:]:
            continue
        found = measure(list(PIECES)[:28], 2 if version == "today's deck" else 1, **options)
        unit_ = found["Rampant Growth"]["pressure"]
        print(version)
        for p, row in sorted(found.items(), key=lambda x: -x[1]["pressure"]):
            row = {"version": version, "piece": p, "group": "to compare" if p in REFERENCE else "ranking",
                   "impact": 100 * row["pressure"] / unit_, "error of impact": 100 * row.pop("error of pressure") / unit_, **row}
            rows.append({k: round(float(v), 3) if isinstance(v, (float, np.floating)) else v for k, v in row.items()})
            print(f"  {p:26}{row['impact']:7.1f} ±{row['error of impact']:.1f}", row["a reason to keep a hand"], *(f"{row[n + w]:+7.2f}" for w in ("", ", if in hand") for n in NAMES), flush=True)
    with open(HERE / "results.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

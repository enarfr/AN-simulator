"""All the ramp pieces of 1 and 2 mana in one ranking, with and without a board wipe, and how many of each to play.

    python tests/5.1_ramp_ranking/one_and_two.py [ranking] [proportion]

It writes one_and_two.csv and proportion.csv here. The games are those of pieces.py. In the ones with a board wipe, the
opponents destroy all the creatures after turn 5 (or 4): the threats, the commander, that costs 2 more, and the ramp
creatures. The game then lasts two turns more. The impact is the mean of a game without a board wipe and one with it after
turn 5, and Rampant Growth is 100.
"""
import csv
import sys

import numpy as np
from pieces import (CREATURES, HERE, MANA6, MILLION, NAMES, PIECES, QUIET, REFERENCE, TODAY, WIPE_4, WIPE_5, _games, make_deck, rates,
                    special)

SCENES = {"no wipe": QUIET, "wipe after turn 5": WIPE_5, "wipe after turn 4": WIPE_4}
OUT = {"Khalni Heart Expedition", "Embodiment of Spring", "Neverwinter Dryad", "Dawntreader Elk"}      # the last ones of run.py
ALL = [p for p in list(PIECES)[:37] if p not in OUT]                             # the rest of the pieces are for test 5.4
RAMP = ["Explore", "Growth Spiral", "Planar Genesis", "Fertile Ground", "Ilysian Caryatid", "Fanatic of Rhonas", "Twitching Doll",
        "Lotus Cobra", "Tangled Florahedron", "Sakura-Tribe Elder", "Rampant Growth", "Farseek", "Three Visits", "Nature's Lore"]


def table(deck, scene, seed):
    """Pressure, plan success, with cards left, commander by turn 3, and mana of turn 6, in each game."""
    g = _games(MILLION, *deck, *TODAY, seed, scene)
    return np.column_stack([rates(g), g[:, MANA6]])


def ranking():
    found = {}
    for name, scene in SCENES.items():
        for without in ((), ("Sol Ring",)):               # Sol Ring is compared in a deck that has no other
            nothing, done = table(make_deck(None, without=without), scene, 2026), {}
            for p in (["Rampant Growth", "Sol Ring"] if without else [p for p in ALL if p != "Sol Ring"]):
                same = repr((PIECES[p], special(p)))
                if same not in done:
                    ways = [table(make_deck(p, without=without, counts=c), scene, 2026) - nothing
                            for c in ((True, False) if len(PIECES[p]) > 2 else (True,))]
                    best = max(ways, key=lambda x: x[:, 0].mean())
                    done[same] = best.mean(axis=0), best[:, 0].std() / MILLION ** 0.5
                found[name, bool(without), p] = done[same]
        print(name, flush=True)
    rows = []
    for p in ALL:
        ring = p == "Sol Ring"
        get = lambda name, q: found[name, ring, q][0]
        row = {"piece": p, "mana": PIECES[p][0], "dies in a wipe": p in CREATURES}
        mixed = lambda q, second, share=0.5: (1 - share) * get("no wipe", q)[0] + share * get(second, q)[0]
        row["impact"] = 100 * mixed(p, "wipe after turn 5") / mixed("Rampant Growth", "wipe after turn 5")
        row["error of impact"] = 100 * found["no wipe", ring, p][1] / mixed("Rampant Growth", "wipe after turn 5")
        for name in SCENES:
            row[f"impact, {name}"] = 100 * get(name, p)[0] / get(name, "Rampant Growth")[0]
        row["impact, wipe in 1 of 4 games"] = 100 * mixed(p, "wipe after turn 5", 0.25) / mixed("Rampant Growth", "wipe after turn 5", 0.25)
        row["impact, wipe in all games"] = row["impact, wipe after turn 5"]
        for i, n in enumerate(NAMES[1:], 1):
            row[n] = get("no wipe", p)[i]
        row["mana of turn 6"], row["mana of turn 6, after a wipe"] = get("no wipe", p)[4], get("wipe after turn 5", p)[4]
        rows.append(row)
    write("one_and_two.csv", sorted(rows, key=lambda r: -r["impact"]))


# In the order in which they enter. The ones of 1 mana: first those that survive a wipe, and then the creatures that also fix the mana
ONES = ["Wild Growth", "Utopia Sprawl", "Search for Tomorrow", "Birds of Paradise", "Delighted Halfling", "Llanowar Elves",
        "Llanowar Elves", "Llanowar Elves", "Llanowar Elves"]                       # the last ones, for Fyndhorn Elves, Elvish Mystic and Arbor Elf
TWOS = ["Nature's Lore", "Three Visits", "Farseek", "Rampant Growth", "Sakura-Tribe Elder", "Shared Roots", "Into the North",
        "Edge of Autumn", "Fertile Ground", "Shimmerwilds Growth", "Glimpse the Core", "Wolfwillow Haven", "Planar Genesis", "Explore"]


def proportion():
    """Sol Ring, `ones` pieces of 1 mana and the rest of 2, in the places of today's ramp. With fewer pieces, the other places do nothing."""
    rows = []
    def add(name, pieces, ones, deck):
        row = {"deck": name, "ramp pieces": pieces, "of 1 mana, besides Sol Ring": ones}
        for scene in ("no wipe", "wipe after turn 5"):
            t = table(deck, SCENES[scene], 2026).mean(axis=0)
            row |= {f"pressure, {scene}": t[0], f"mana of turn 6, {scene}": t[4]}
            if scene == "no wipe":
                row |= dict(zip(NAMES[1:], t[1:4]))
        row["mean pressure"] = (row["pressure, no wipe"] + row["pressure, wipe after turn 5"]) / 2
        rows.append(row)
    add("today", 15, 0, make_deck("Explore"))
    for pieces in (15, 13):
        for ones in range(len(ONES) + 1):
            new = ONES[:ones] + TWOS[:pieces - 1 - ones]
            add("new", pieces, ones, make_deck(new[0], cut=RAMP[0], more=tuple(zip(RAMP[1:], new[1:])), without=RAMP[len(new):]))
    write("proportion.csv", rows)


def write(file, rows):
    rows = [{k: round(float(v), 3) if isinstance(v, (float, np.floating)) else v for k, v in r.items()} for r in rows]
    for r in rows:
        print(" | ".join(str(v) for v in r.values()))
    with open(HERE / file, "w", newline="") as f:
        writer = csv.DictWriter(f, list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    for part in sys.argv[1:] or ["ranking", "proportion"]:
        globals()[part]()

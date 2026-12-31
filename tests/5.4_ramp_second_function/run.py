"""Which ramp pieces of 2 mana or less add most, if the creatures and tokens that they leave count too?

    python tests/5.4_ramp_second_function/run.py [ranking] [decks]

It writes ranking.csv and decks.csv here. The games are those of tests/5.1_ramp_ranking/pieces.py, now with revision 2 of the deck
(tests/8.1_deck_changes). Every piece takes the place of Fanatic of Rhonas, and is compared with a card that does nothing in the
same games. The impact has two parts, in the same unit:

    speed      the pressure of tests/5.1_ramp_ranking: mana of each threat that is cast x the attacks that it still has
    creatures  each creature that the piece leaves in play counts as half a mana of threat, x the same attacks: a Bomb gives
               about one creature for each mana, but a bigger one. With the commander in play, a piece makes twice as many tokens

Rampant Growth, that only has speed, is 100. The impact is the mean of a game without a board wipe and one with it after turn 5.
"""
import csv
import importlib.util
import sys
from pathlib import Path

import numpy as np

HERE, TESTS = Path(__file__).parent, Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TESTS / "5.1_ramp_ranking"))
import pieces
from pieces import BODIES, BODY, NO_MANA, PIECES, QUIET, ROLES, TOKEN, WIPE_5, _games, make_deck, rates, special

spec = importlib.util.spec_from_file_location("deck_changes", TESTS / "8.1_deck_changes" / "run.py")
changes = importlib.util.module_from_spec(spec)
spec.loader.exec_module(changes)
FINAL, GENERIC, RULE = changes.FINAL, changes.GENERIC, changes.NEW_RULE              # revision 2, with the mulligan rule that the owner uses

N, SEED, WORTH, SLOT = 600_000, 2026, 0.5, "Fanatic of Rhonas"       # the place where each piece is measured
OUT = {"Sol Ring", "Khalni Heart Expedition", "Embodiment of Spring", "Neverwinter Dryad", "Dawntreader Elk", "Arcane Signet",
       "Joraga Treespeaker", "Font of Fertility", "Diligent Farmhand", "Bloom Tender", "Delighted Halfling", "Sidequest: Raise a Chocobo"}
ALL = [p for p in PIECES if p not in OUT]


def deck(new, counts=True):
    """Revision 2 with other changes: the card of today's deck that leaves, and the one that takes its place."""
    now = FINAL | new
    ramp = {old: p for old, p in now.items() if p in PIECES or p is None}
    rest = {old: GENERIC.get(p, p) for old, p in now.items() if old not in ramp}
    first = next(iter(new), SLOT)
    return make_deck(ramp.pop(first), cut=first, more=list(ramp.items()), swaps=(list(rest), list(rest.values())), counts=counts)


def games(new, scene, counts=True, n=N):
    """Pressure, plan success, with cards left, commander on turn 3, and creatures, in each game."""
    g = _games(n, *deck(new, counts), *RULE, SEED, scene)
    return np.column_stack([rates(g), g[:, BODIES]])


def ranking():
    scenes, found = {"no wipe": QUIET, "wipe": WIPE_5}, {}
    for name, scene in scenes.items():
        nothing, done = games({SLOT: None}, scene), {}
        for p in ALL:
            same = repr((PIECES[p], special(p), ROLES.get(p), BODY.get(p), TOKEN.get(p)))
            if same not in done:
                ways = [games({SLOT: p}, scene, c) - nothing for c in ((True, False) if len(PIECES[p]) > 2 or ROLES.get(p) in NO_MANA else (True,))]
                best = max(ways, key=lambda x: x[:, 0].mean() + WORTH * x[:, 4].mean())
                done[same] = best.mean(axis=0), (best[:, 0] + WORTH * best[:, 4]).std() / N ** 0.5
            found[name, p] = done[same]
        print(name, flush=True)
    get = lambda name, p, i: found[name, p][0][i]
    unit = {s: get(s, "Rampant Growth", 0) for s in scenes}
    mean = sum(unit.values()) / 2
    rows = []
    for p in ALL:
        speed, bodies = ((get("no wipe", p, i) + get("wipe", p, i)) / 2 / mean * 100 for i in (0, 4))
        rows.append({"piece": p, "mana": PIECES[p][0], "impact": speed + WORTH * bodies, "speed": speed, "creatures": WORTH * bodies,
                     "impact if a creature is one mana": speed + bodies,
                     **{f"impact, {s}": (get(s, p, 0) + WORTH * get(s, p, 4)) / unit[s] * 100 for s in scenes},
                     "error": found["no wipe", p][1] / mean * 100, "plan success": get("no wipe", p, 1),
                     "with cards left": get("no wipe", p, 2), "commander on turn 3": get("no wipe", p, 3)})
    write("ranking.csv", sorted(rows, key=lambda r: -r["impact"]))


# Whole decks, with another piece in the place of Twitching Doll or of Fanatic of Rhonas. The two are here as pieces, to count their creatures
DOLL = "Twitching Doll"
STAY = {DOLL: DOLL, SLOT: SLOT}
DECKS = {"revision 2": STAY} | {
    f"{new} instead of {old}": STAY | {old: new} for old, pieces_ in (
        (DOLL, ("Shared Roots", "Tender Wildguide", "Llanowar Elves", "Badgermole Cub", "Studious First-Year")),
        (SLOT, ("Shared Roots", "Tender Wildguide", "Llanowar Elves", "Badgermole Cub", "Utopia Sprawl"))) for new in pieces_}


def decks():
    rows, one = [], QUIET._replace(weights=np.ones(9))                  # with these weights, the creatures are only counted
    for name, new in DECKS.items():
        quiet, wipe, plain = (games(new, scene).mean(axis=0) for scene in (QUIET, WIPE_5, one))
        rows.append({"deck": name, "plan success": quiet[1], "with cards left": quiet[2], "commander on turn 3": quiet[3],
                     "creatures from the new ramp": plain[4], "speed, no wipe": quiet[0], "speed, wipe": wipe[0],
                     "impact": (quiet[0] + wipe[0]) / 2 + WORTH * (quiet[4] + wipe[4]) / 2})
        print(name, flush=True)
    write("decks.csv", rows)


def write(file, rows):
    rows = [{k: round(float(v), 2) if isinstance(v, (float, np.floating)) else v for k, v in r.items()} for r in rows]
    for r in rows:
        print(" | ".join(str(v) for v in r.values()))
    with open(HERE / file, "w", newline="") as f:
        writer = csv.DictWriter(f, list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    for part in sys.argv[1:] or ["ranking", "decks"]:
        globals()[part]()

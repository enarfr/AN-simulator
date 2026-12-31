"""Do the nine cards of 6 or more mana arrive in time, if the games end on turn 6 or 7? And the finishers?

    python tests/6.2_expensive_cards/run.py

About two minutes on 4 cores. It writes results.csv here. The games are those of 5.2_landfall_ramp/late_game.py, with the real mana.
They are played with today's deck and with revision 2 (8.1_deck_changes), which keeps five of the nine. The two spells of revision 2
that have a land on the other face are only lands here.
"""
import csv
import importlib.util
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "5.2_landfall_ramp"))
from late_game import EXPENSIVE, MANA, late_deck, play_games
from lib.mana import NEEDS_BLUE, NEEDS_GREEN

N = 2_000_000
COST = {"Gruff Triplets": 6, "Rampaging Baloths": 6, "Season of Weaving": 6, "Avenger of Zendikar": 7, "Hornet Queen": 7,
        "Koma, Cosmos Serpent": 7, "Somberwald Beastmaster": 7, "Craterhoof Behemoth": 8, "Ezuri's Predation": 8}
spec = importlib.util.spec_from_file_location("deck_changes", HERE.parent / "8.1_deck_changes" / "run.py")
deck_changes = importlib.util.module_from_spec(spec)
spec.loader.exec_module(deck_changes)
FACES = {"Sink into Stupor": "Island", "Bridgeworks Battle": "Forest"}
REVISION_2 = dict(cut=list(deck_changes.FINAL), add=[FACES.get(new, new) for new in deck_changes.FINAL.values()])
# The expensive finishers that the owner named, and a cheaper one in the place of Gruff Triplets
KOMA, EXTRA = EXPENSIVE.index("Koma, Cosmos Serpent"), EXPENSIVE.index("Gruff Triplets")
FINISHERS = [EXPENSIVE.index(c) for c in ("Craterhoof Behemoth", "Season of Weaving", "Somberwald Beastmaster")]
pct = lambda x: round(100 * float(x.mean()), 1)
rows = []
for name, changes in (("today", {}), ("revision 2", REVISION_2)):
    out, seen, could = play_games(late_deck(**changes), N)
    print(f"\n{name}\n   mana available (% of games):")
    for mana in (4, 5, 6, 7, 8):
        r = {"deck": name, "what": f"{mana} mana or more", "in hand by turn 7": "",
             **{f"turn {t}": pct(out[:, MANA + t] >= mana) for t in (4, 5, 6, 7, 8)}}
        rows.append(r)
        print("  ", *list(r.values())[1:], sep=" | ")
    print("   each card, when it is in hand by turn 7: how often there has been mana for it by turn...")
    for k, card in enumerate(EXPENSIVE):
        have = seen[:, k] <= 7
        if not have.any():                   # not in this deck
            continue
        r = {"deck": name, "what": f"{card} ({COST[card]})", "in hand by turn 7": pct(have),
             **{f"turn {t}": pct(could[have, k] <= t) for t in (4, 5, 6, 7)}, "turn 8": ""}
        rows.append(r)
        print("  ", *list(r.values())[1:], sep=" | ")
    stuck = sum(((seen[:, k] <= 6) & (could[:, k] > 6)).astype(int) for k in range(len(EXPENSIVE)))
    r = {"deck": name, "what": "one or more of them stuck in hand", "in hand by turn 7": "", "turn 4": "", "turn 5": "",
         "turn 6": pct(stuck >= 1), "turn 7": pct(sum(((seen[:, k] <= 7) & (could[:, k] > 7)).astype(int) for k in range(len(EXPENSIVE))) >= 1),
         "turn 8": ""}
    rows.append(r)
    print("  ", *list(r.values())[1:], sep=" | ")

print("\nOne finisher or more, with mana for it (% of games)")
# Mana and green mana of the cheaper one, the turns that it takes to finish after it is cast, and the same for Koma: None, without it.
# In revision 2, the cheaper one is Garruk, Curse Breaker, who finishes in the turn when he is cast
THREE, GARRUK = "Craterhoof Behemoth, Season of Weaving and Somberwald Beastmaster", "Garruk, Curse Breaker"
for deck, name, mana, green, wait, koma in (("finishers", THREE, 0, 0, 0, None),
                                            ("finishers", "and Koma, Cosmos Serpent", 0, 0, 0, 0),
                                            ("finishers", "the four, but Koma only counts two turns later", 0, 0, 0, 2),
                                            ("finishers", "the four, and another one of 5 mana", 5, 1, 0, 0),
                                            ("finishers", "the four, and Garruk Wildspeaker: 4 mana, and he finishes a turn later", 4, 2, 1, 0),
                                            ("finishers of revision 2", THREE, 0, 0, 0, None),
                                            ("finishers of revision 2", "and Koma, Cosmos Serpent", 0, 0, 0, 0),
                                            ("finishers of revision 2", "the four, but Koma only counts two turns later", 0, 0, 0, 2),
                                            ("finishers of revision 2", f"the four, and {GARRUK}", 5, 2, 0, 0),
                                            ("finishers of revision 2", f"the four and {GARRUK}, but Koma only counts two turns later", 5, 2, 0, 2)):
    new = deck == "finishers of revision 2"
    base, info, extra = late_deck(**REVISION_2) if new else late_deck()
    if new:                                  # he follows the place of Gruff Triplets, which is not in this deck
        extra.track[len(extra.track) - len(REVISION_2["add"]) + REVISION_2["add"].index(GARRUK)] = EXTRA
    elif mana:
        cheap = extra.track == EXTRA
        info.cost[cheap], info.mana[cheap, NEEDS_GREEN], info.mana[cheap, NEEDS_BLUE] = mana, green, 0
    turns = play_games((base, info, extra), N)[2].astype(int)
    could = turns[:, FINISHERS].min(axis=1)
    if koma is not None:
        could = np.minimum(could, turns[:, KOMA] + koma)
    if mana:
        could = np.minimum(could, turns[:, EXTRA] + wait)
    rows.append({"deck": deck, "what": name, "in hand by turn 7": "", **{f"turn {t}": pct(could <= t) for t in (4, 5, 6, 7, 8)}})
    print("  ", *list(rows[-1].values()), sep=" | ")

with open(HERE / "results.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, rows[0])
    writer.writeheader()
    writer.writerows(rows)

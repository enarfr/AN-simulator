"""How long does the simulator take, and does it still play the same games?

    python tests/test_run_time/run.py [save]

A minute. Run it before and after a change of lib/ that must only make it faster. It says how many seconds a program takes
to start, and how many a million games. Then it compares 1,080,000 games of 18 decks, one by one, with the ones of
games.csv. With `save` it writes games.csv again: only after a change of the rules or of the cards, because then the games
are others. The times are only worth comparing with nothing else running.
"""
import csv
import hashlib
import os
import subprocess
import sys
import time
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1]))
import numpy as np
from lib.optimization import B, D, L, O, R, counts, hand_values, real_deck, rule_policy, simulate, type_deck

SEVEN = [{"L": 2, "R": 1, "B": 1}, {"L": 3, "Lmax": 4, "R": 1, "Rmax": 1}]
TODAY = rule_policy({"L": 2, "R": 1}, 5)
NEW = rule_policy((SEVEN, SEVEN, [{"L": 2, "R": 1}, {"L": 3, "B": 1}], [{"L": 2}, {"L": 1, "R": 1}], {}),
                  n_mulligans=4, priority=(R, L, O, D, B), hold={"L": 3, "R": 1, "B": 1})
CUT, ADD = ["Planar Genesis", "Growth Spiral", "Lotus Cobra", "Explore"], list("BBBL")      # recommended deck
TAPPED = ["Littjara Mirrorlake", "Mosswort Bridge", "Myriad Landscape", "Island"]
UNTAPPED = ["Willowrush Verge", "Waterlogged Grove", "Barkchannel Pathway", "Misty Rainforest"]
DRAWS = ["Ponder", "Preordain", "Opt", "Brainstorm", "Gitaxian Probe"]
OTHER_DRAWS = [["Consider", "Serum Visions", "Elven Farsight", "Mishra's Bauble", "Urza's Bauble"],
               ["Conjurer's Bauble", "Chromatic Star", "Arcum's Astrolabe", "Reach Through Mists", "Sleight of Hand"],
               ["Portent", "Careful Study", "Abundant Growth", "Abundant Harvest", "Adventurous Impulse"],
               ["Commune with Beavers", "Commune with Dinosaurs", "Commune with Spirits", "Commune with Nature", "Oath of Nissa"],
               ["Ancient Stirrings", "Seed of Hope", "Insist", "Ponder", "Portent"]]
TEN_OTHERS = ["An Offer You Can't Refuse", "Counterspell", "Heroic Intervention", "Mana Leak", "Negate", "Three Steps Ahead",
              "Cyclonic Rift", "Beast Within", "Rapid Hybridization", "Kenrith's Transformation"]
DECKS = {                                      # deck, mulligan rule and colours that the hand needs: each one uses other parts
    "today": (real_deck(real_costs=True), TODAY, ""),
    "recommended": (real_deck(CUT, ADD, True), NEW, ""),
    "today, with the new rule and green": (real_deck(real_costs=True), NEW, "G"),
    "new lands and Bombs of 4 mana": (real_deck(CUT + TAPPED, [("B", 4), ("B", 4, "GU"), ("B", 4, "UU"), "L"] + UNTAPPED, True), NEW, "GU"),
    "draw spells that only draw": (real_deck(CUT, ADD, True, texts=False), NEW, ""),
    "any mana pays for all": (real_deck(real_costs=True, colours=False, tapped=False), TODAY, ""),
    "colours, but no tapped lands": (real_deck(CUT, ADD, True, True, False), NEW, ""),
    "tapped lands, but no colours": (real_deck(CUT, ADD, True, False, True), NEW, ""),
    "costs by type": (real_deck(), TODAY, ""),
    "only types": (type_deck(counts(37, 11, 20, 5)), NEW, ""),
    "only types, with scry": (type_deck(counts(33, 14, 14, 12), scry=2, answers=9), TODAY, ""),
    "ramp of 1 mana": (real_deck(CUT, [("R", 1), ("R", 1), ("R", 1), "L"], True), NEW, ""),
    **{f"draw cards, group {k + 1}": (real_deck(DRAWS, more, True), TODAY if k % 2 else NEW, "") for k, more in enumerate(OTHER_DRAWS)},
    "fifteen draw cards": (real_deck(TEN_OTHERS, sum(OTHER_DRAWS, [])[:10], True), NEW, ""),
}
TIMED = {"recommended": "recommended deck", "draw spells that only draw": "the same, if draw spells only draw", "only types": "simplified deck"}


def digest(table):
    return hashlib.sha256(np.ascontiguousarray(table).tobytes()).hexdigest()[:16]


def first_games():
    return np.asarray(simulate(*DECKS["today"][:2], 64, 1))


def start(folder):
    """Seconds that a new program takes until its first games, if it keeps its code in `folder`."""
    now = time.perf_counter()
    subprocess.run([sys.executable, __file__, "start"], env={**os.environ, "AN_SIMULATOR_CACHE": folder}, check=True)
    return time.perf_counter() - now


if __name__ == "__main__":
    first_games()
    if sys.argv[1:] == ["start"]:
        sys.exit()
    with TemporaryDirectory() as folder:
        print(f"Start of a program: {start(folder):.1f} s after a change of lib/, and {start(folder):.1f} s the next times")
    for name, label in TIMED.items():
        seconds = []
        for _ in range(3):
            t = time.perf_counter()
            np.asarray(simulate(*DECKS[name][:2], 1_000_000, 2027))
            seconds.append(time.perf_counter() - t)
        print(f"{label:35} {min(seconds):.2f} s per million games")
    mine = {name: digest(np.asarray(simulate(deck, rule, 60_000, seed, need))) for seed, (name, (deck, rule, need)) in enumerate(DECKS.items(), 1)}
    mine["value of each hand"] = digest(hand_values(counts(37, 11, 20, 5), max_bottom=1, n_sim=50))
    if sys.argv[1:] == ["save"]:
        with open(HERE / "games.csv", "w", newline="") as f:
            csv.writer(f, lineterminator="\n").writerows([("deck", "games"), *mine.items()])
        print("games.csv is saved")
        sys.exit()
    with open(HERE / "games.csv", newline="") as f:
        saved = {r["deck"]: r["games"] for r in csv.DictReader(f)}
    wrong = [name for name in saved | mine if saved.get(name) != mine.get(name)]
    print(f"Same games as in games.csv: {len(mine) - len(wrong)} of {len(mine)}", *(f"  other games: {name}" for name in wrong), sep="\n")
    sys.exit(bool(wrong))

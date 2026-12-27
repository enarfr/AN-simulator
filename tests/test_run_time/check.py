"""Is anything that is kept on disk used when it is out of date?

    python tests/test_run_time/check.py

A minute. It makes copies of lib/ and data/ in a temporary folder. Each one changes a rule in one of the files, or
the cost of a card, and all of them keep their code and their rates in the same place, like the versions of the project. The
rates of each copy have to be the ones that it gives when nothing has been kept, and not the ones of the version without
changes.
"""
import json
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[2]
COMMANDER = "lib/mana.py", "COMMANDER_MANA = 4", "COMMANDER_MANA = 3"
CHANGES = {                                      # file, what it says, and what the copy says
    "a scry keeps a card less": ("lib/simulation.py", "if missing > 0 and", "if missing > 1 and"),
    "the commander costs 3": COMMANDER,
    "a Bomb on turn 5 is worth nothing for a draw spell": ("lib/draw.py", "LATER = 0.3", "LATER = 0.0"),
    "Others are cast from turn 6 on": ("lib/optimization.py", "if turn > 4 and commander", "if turn > 5 and commander"),
    "Hornet Queen costs 8": ("data/deck_cards.json", '"{4}{G}{G}{G}",\n  "cmc": 7.0', '"{4}{G}{G}{G}",\n  "cmc": 8.0'),
}
# The rates of today's deck, with the draw spells of lib/draw.py and with the ones of lib/simulation.py. First up to turn 8,
# then up to turn 5 and then up to turn 8 again
PROGRAM = f"""
import importlib, json, sys
from pathlib import Path
from lib import mana, optimization as sim
file, old, new = {COMMANDER}
if "without playing" in sys.argv:
    sim._simulate = None
if "with another rule" in sys.argv:
    mana.COMMANDER_MANA = 3
if "with a change of the files" in sys.argv:
    Path(file).write_text(Path(file).read_text().replace(old, new))
    importlib.reload(sim)
rates, rule = [], sim.rule_policy({{"L": 2, "R": 1}}, 5)
for sim.HORIZON in (8, 5, 8):
    for texts in (True, False):
        rates.append(sim.summary(sim.simulate(sim.real_deck(real_costs=True, texts=texts), rule, 20_000)))
print(json.dumps(rates))
"""


def run(copy, kept_in, *how):
    """What the program prints in a copy of the project, or its error."""
    done = subprocess.run([sys.executable, "-c", PROGRAM, *how], cwd=copy, capture_output=True, text=True,
                          env={**os.environ, "AN_SIMULATOR_CACHE": str(kept_in)})
    return done.stdout or done.stderr


def new_copy(folder, change=None):
    """A copy of the project, perhaps with a change."""
    for part in ("lib", "data"):
        shutil.copytree(ROOT / part, folder / part, ignore=shutil.ignore_patterns("__pycache__"))
    if change:
        file, old, new = folder / change[0], *change[1:]
        text = file.read_text()
        assert text.count(old) == 1, f"{change[0]} does not say {old} once"
        file.write_text(text.replace(old, new))
    return folder


if __name__ == "__main__":
    wrong = 0

    def check(what, right):
        global wrong
        wrong += not right
        print("right" if right else "WRONG", what, sep="   ", flush=True)

    with TemporaryDirectory() as folder, ThreadPoolExecutor(8) as pool:
        folder = Path(folder)
        together, project, edited = folder / "together", new_copy(folder / "project"), new_copy(folder / "edited")
        copies = {name: new_copy(folder / name, change) for name, change in CHANGES.items()}
        alone = {name: pool.submit(run, copy, folder / f"only {name}") for name, copy in copies.items()}
        twice = [pool.submit(run, project, folder / "two at once") for _ in range(2)]
        before = pool.submit(run, edited, folder / "only edited", "with a change of the files")
        first = run(project, together)
        rates = json.loads(first)
        check("up to turn 5 the rates are others, and then again the same", rates[:2] == rates[4:] != rates[2:4])
        check("two programs that compile at once: the same rates", {t.result() for t in twice} == {first})
        check("a change of the files in the middle of a program: the same rates", before.result() == first)
        after = pool.submit(run, edited, folder / "only edited")
        shared = {name: pool.submit(run, copy, together) for name, copy in copies.items()}
        check("   and the next program: the ones of the new rule", after.result() == alone["the commander costs 3"].result())
        for name, mine in shared.items():
            check(f"{name}: other rates, and the same as if nothing is kept", first != mine.result() == alone[name].result())
        check("without changes, the rates are found again without playing", run(project, together, "without playing") == first)
        for file in together.glob("*/rates/*.json"):
            file.write_text(file.read_text()[:40])
        check("the games are played again if the files of the rates are broken", run(project, together) == first)
        check("an error if a program changes a rule", "change it in the file" in run(project, together, "with another rule"))
        check("nothing is kept next to the code", not [*folder.glob("*/lib/**/*.nb*")])
    print("Wrong:", wrong)
    sys.exit(wrong > 0)

"""
Draws the figures of simulation-manual.md, test-results.md and revision-2-changes.md, and leaves them in this folder.

With the environment active, from the main folder of the repository:

    python manuals/figures/make_figures.py              # all of them, in about a minute
    python manuals/figures/make_figures.py flow turn    # only the ones with these words in their name

The manual's figures are in manual_figures.py, the ones for the results in results_figures.py, the ones for the changes of the deck in
changes_figures.py, and their style in drawing.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import manual_figures                                   # each of the three gives the names of its figures to FIGURES
import results_figures
import changes_figures
from drawing import FIGURES

if __name__ == "__main__":
    for name, draw in FIGURES.items():
        if len(sys.argv) == 1 or any(word in name for word in sys.argv[1:]):
            draw(name)

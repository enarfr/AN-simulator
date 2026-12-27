"""
What is kept on disk from one program to the next: the compiled code of the simulator, and the rates of the decks that have
been played.

Numba only looks at the file where a function is written: if a rule changes in another one, it would go on using the old
code. So everything goes in a folder of its own for each version of the files of lib/, of the libraries and of the
processor. The folders are in ~/.cache/an-simulator, or where the variable AN_SIMULATOR_CACHE says. That is out of the
project, because the code depends on the processor, and they can be deleted at any time.
"""
import hashlib
import json
import os
import re
import shutil
import sys
import time
from pathlib import Path

import llvmlite
import llvmlite.binding
import numba
import numpy as np
from numba.core.options import DefaultOptions

PLACE = Path(os.environ.get("AN_SIMULATOR_CACHE") or Path.home() / ".cache" / "an-simulator")
DAYS = 30                                        # the folders that no program has used for so long are deleted
# The checks of tests/ run without compiling, and replace functions to watch them: nothing is kept then
WATCHED = bool(numba.config.DISABLE_JIT)

# For all that runs inside a game. Numba refuses to compile it if it reserves memory, which would take longer than the game
# itself. `_nrt` is an internal option of Numba: if a new version does not have it, everything works the same, only slower
in_game = numba.njit(_nrt=False) if hasattr(DefaultOptions, "_nrt") else numba.njit


def digest(*parts):
    """A name for a list of arrays, texts and numbers."""
    h = hashlib.sha256()
    for part in map(np.asarray, parts):
        h.update(f"{part.dtype.str}{part.shape}".encode())
        h.update(part.tobytes())
    return h.hexdigest()[:24]


def find_folder():
    """The folder of this version of the simulator, that is made if there is none."""
    files = [file.read_bytes().replace(b"\r\n", b"\n") for file in sorted(Path(__file__).parent.glob("*.py"))]
    processor = llvmlite.binding.get_host_cpu_name(), llvmlite.binding.get_host_cpu_features().flatten()
    mine = PLACE / digest(*files, sys.version, numba.__version__, llvmlite.__version__, np.__version__, *processor)
    try:
        (mine / "rates").mkdir(parents=True, exist_ok=True)
        os.utime(mine)
        for rates in PLACE.glob("*/rates"):
            old = rates.parent
            if re.fullmatch("[0-9a-f]{24}", old.name) and time.time() - old.stat().st_mtime > DAYS * 24 * 3600:
                shutil.rmtree(old, ignore_errors=True)
    except OSError:                              # a disk that is full or cannot be written: everything is calculated again
        return None
    return mine


folder = None if WATCHED else find_folder()      # None if nothing can be kept


def on_disk(function):
    """Compile with parallel loops, and keep the code. For the functions that are called from Python.

    A recursive function that they use must always be called with the same types. Numba makes another version for each
    plain constant, and the program breaks when it loads from the disk one that calls another."""
    global folder
    if folder and folder != find_folder():       # a file has changed since the program started, and only a part of the code
        folder = None                            # may have been loaded again: it belongs to no version
    before, numba.config.CACHE_DIR = numba.config.CACHE_DIR, str(folder or "")
    compiled = numba.njit(parallel=True, cache=folder is not None)(function)
    numba.config.CACHE_DIR = before
    return compiled


def recall(name):
    """The rates that were kept with that name, or none."""
    try:
        return json.loads((folder / "rates" / f"{name}.json").read_text()) if folder else {}
    except (OSError, ValueError):
        return {}


def remember(name, rates):
    """Keep the rates with that name."""
    if folder:
        file = folder / "rates" / f"{name}.json"
        new = file.with_suffix(f".{os.getpid()}")
        try:
            new.write_text(json.dumps(rates))
            new.replace(file)                    # at once: another program may be writing or reading the same
        except OSError:
            pass

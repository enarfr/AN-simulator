# How fast is the simulator?

**Question.** On 26 December 2026 the draw spells began to do what their text says, and a million games went from 1.7 seconds to 3.1. Can they be faster without changing a single game?

**Result.** Yes. Since 27 December, a million games take 0.8 seconds and a program starts in less than one. The games are the same, one by one, and they still have eight turns.

| | Before | Now |
| --- | ---: | ---: |
| A million games of the recommended deck | 3.11 s | **0.79 s** |
| The same, if draw spells only draw | 1.72 s | 0.66 s |
| A million games of the simplified deck | 0.54 s | 0.27 s |
| Start of a program | 24 s | **0.9 s** |
| Start after a change of `lib/` | 24 s | 19 s |
| The whole notebook of Test 7 | 44 min | **14 min** |
| The same notebook, if it is run again | 44 min | 4.4 min |
| The ten tests that use the simulator | 19 min | 5.5 min |

Measured with nothing else running, with the 16 threads of a Ryzen 7 3800X.

**Where the time went.** A game took about 33 microseconds of one thread:

- **Draw spells, 14.** Each one values about 800 spots of the game, and most of them are repeated.
- **Choice of land, 13.** The simulator tries every land for this turn and the next two. Each try reserved memory for a copy of the board, and that took longer than the calculation.
- **The rest, 6:** mulligan, shuffle, ramp, Bombs and records.

Besides, each program compiled the simulator again, and no result was kept.

**What changed**

- **The board is three whole numbers** (`Board` in `lib/mana.py`). Each count takes a few bits, so to try a land is a couple of sums. What the simulator needs to know of a card is another number.
- **The draw spells remember** (`Notes` in `lib/draw.py`). The chances of each spot are written down, and they are not calculated again, not even in another game.
- **No memory is reserved during a game** (`in_game` in `lib/compiled.py`). Numba refuses to compile a part of the game that does it.
- **The compiled code and the rates are kept on disk** (`lib/compiled.py`), in `~/.cache/an-simulator`. That is out of the project, because the code depends on the processor. There is a folder for each version of `lib/`, of the libraries and of the processor, so any change starts from zero. The folder can be deleted at any time.

**Checks**

- **The same games.** 6.5 million games are the same before and after, with all their columns: 38 combinations of a deck and a mulligan rule, games of 4, 5 and 6 turns, the first simulator and the programs of `tests/` that use parts of this one.
- **The same results.** The notebook of Test 7 prints the same, and its files of data are identical. So are the ones of the ten tests that use the simulator.
- **The same choices.** The four independent checks of the project find no illegal play and no wrong choice: `test_color_sources/check.py`, `test_one_mana_draw/check.py` and `independent.py`, and `test_draw_ranking/check.py`.
- **Nothing out of date.** `check.py` changes a rule in each file of the simulator, and the cost of a card. The rates are always the ones of the new rule.
- **New games since then.** All this was with the same rules. The same day, three decisions of the owner changed them: when an X spell is cast for 4 mana, when Vineglimmer Snarl shows a card, and which mana is left for a counterspell. In the decks with real cards, something is different by turn 4 in 1 to 3% of the games, and by turn 8 in 7 to 12%, without counting the mana that each X spell takes. `games.csv` has the new games. Without the three rules, 1.5 million games of the 38 combinations were still the old ones. A million games of the recommended deck take 0.81 s, 3% more.

**Limits**

- The times are from one computer.
- The first program after a change of `lib/` still compiles.
- A program cannot change a rule of `lib/mana.py` or `lib/draw.py` by itself, such as `mana.COMMANDER_MANA = 3`, because the compiled code would not see it. It gives an error, and the change has to be made in the file.
- Numba calls `_nrt`, the option that forbids to reserve memory, internal. If a future version does not have it, the games will be the same.

Run the tests with `python tests/test_run_time/run.py` (a minute). It measures the times, and says whether the games are still the ones of `games.csv`. `check.py` takes another minute.

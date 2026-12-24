# What if some interaction cards leave, or become counterspells?

**Question.** RL-CUT-5 says to cut 2 to 4 interaction cards before anything else, and RL-COUNTER-3 asks for up to 8 counterspells, when this deck has 5 cheap ones. What does each change give to the plan?

**Test.** The recommended deck of the [report](../../manuals/optimization-report.md) with a few cards exchanged, in 2 million games with its mulligan. The two rates are the report's. The last column is how often one of the cheap counterspells (3 mana or less) is in hand at the end of turn 4.

**Result**

| Change | Plan success | With cards left | Cheap counterspell in hand |
| --- | ---: | ---: | ---: |
| None | 71.9 | 56.4 | 37.7 |
| 2 answers become a land and a ramp piece | 74.9 | 57.0 | 32.0 |
| 2 answers become Bombs | 73.3 | 57.3 | 31.4 |
| 4 answers become a land, a ramp piece and 2 Bombs | 76.3 | 57.9 | 25.0 |
| 4 answers become Bombs | 74.4 | 58.0 | 24.5 |
| 3 Others become counterspells of 2 mana | 71.9 | 56.4 | 53.6 |
| The 3 new Bombs become Others | 68.9 | 54.3 | 37.7 |
| Access Denied and Spell Swindle do not count as Bombs | 70.0 | 55.1 | 37.7 |

The answers taken out are Ezuri's Predation and Negate, and then Mana Leak and Kenrith's Transformation. With three cheap Others instead of three expensive ones, the row of the counterspells is the same.

**Conclusion**

- **Exchanging Others for counterspells costs nothing in the plan,** and having one ready goes from 38% to 54% of games. Exchanging the new Bombs for them does cost: 3 points.
- **Each answer that leaves gives between 0.6 and 1.5 points of plan success:** about 0.6 if a Bomb takes its place, and about 1.5 if it is a land or a ramp piece.
- **Counting Access Denied and Spell Swindle as Bombs is worth up to 1.9 points.** In a real game they need an opponent's spell, so the truth is somewhere between the two rows.

**Limits.** The simulator has no opponents. It does not see what an answer is worth, and any other card taken out would give the same rates.

Run it with `/home/enarf/miniforge3/envs/AN-simulator/bin/python tests/test_interaction_swaps/run.py` (15 seconds).

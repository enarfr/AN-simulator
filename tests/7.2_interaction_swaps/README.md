# Test 7.2. What if some interaction cards leave, or become counterspells?

*Step 7, the answers of turns 5 to 7. It supports the step. The whole study is in [Tests and results](../../manuals/test-results.md#72-what-should-take-their-places), and all the tests are in [their index](../README.md).*

**Question.** RL-CUT-5 says to cut 2 to 4 interaction cards before anything else, and RL-COUNTER-3 asks for up to 8 counterspells, when this deck has 5 cheap ones. What does each change give to the plan?

**Test.** The recommended deck of the [report](../../manuals/optimization-report.md) with a few cards exchanged, with its mulligan and its 2 million games. The two rates are the report's. The last column is how often one of the cheap counterspells (3 mana or less) is in hand at the end of turn 4.

**Result**

| Change | Plan success | With cards left | Cheap counterspell in hand |
| --- | ---: | ---: | ---: |
| None | 66.4 | 52.8 | 37.9 |
| 2 answers become a land and a ramp piece | 69.5 | 53.6 | 32.2 |
| 2 answers become Bombs | 67.8 | 53.7 | 31.6 |
| 4 answers become a land, a ramp piece and 2 Bombs | 70.9 | 54.5 | 25.1 |
| 4 answers become Bombs | 68.9 | 54.4 | 24.6 |
| 3 Others become counterspells of 2 mana | 66.4 | 52.8 | 54.0 |
| The 3 new Bombs become Others | 63.6 | 50.8 | 37.9 |
| Access Denied and Spell Swindle do not count as Bombs | 64.8 | 51.7 | 37.9 |

The answers taken out are Ezuri's Predation and Negate, and then Mana Leak and Kenrith's Transformation. With three cheap Others instead of three expensive ones, the row of the counterspells hardly changes.

**Conclusion**

- **Exchanging Others for counterspells costs nothing in the plan,** and having one ready goes from 38% to 54% of games. Exchanging the new Bombs for them does cost: 3 points.
- **Each answer that leaves gives between 0.6 and 1.5 points of plan success:** 0.6 or 0.7 if a Bomb takes its place, and about 1.5 if it is a land or a ramp piece.
- **Counting Access Denied and Spell Swindle as Bombs is worth up to 1.7 points.** In a real game they need an opponent's spell, so the truth is somewhere between the two rows.

**Limits.** The simulator has no opponents. It does not see what an answer is worth, and any other card taken out would give the same rates.

Run it with `python tests/7.2_interaction_swaps/run.py` (20 seconds).

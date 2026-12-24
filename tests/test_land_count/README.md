# How many lands?

**Question.** Since January 2025 the same author has started from 40, 36 and 38 lands (RL-LAND-2, RL-RAMP-4, RL-CUT-3), always saying not to cut any for ramp or draw. Frank Karsten, whom the videos cite, does subtract lands for cheap ramp and draw. Which number fits this deck?

**Test.** Four parts: the exact chance of four lands by turn 4, Karsten's formula applied to this deck, the plan of the report with 36 to 43 lands, and lands exchanged for ramp or cheap draw. *Plan success* and *success with cards left* are the two rates of the [report](../../manuals/optimization-report.md).

**Result**

1. The video counts 12 cards by turn 4, but they are 11. With a free mulligan, which the video leaves out, the real chances are better than its own:

   | Four lands by turn 4 | 36 | 37 | 38 | 40 | 43 |
   | --- | ---: | ---: | ---: | ---: | ---: |
   | The video (12 cards) | 70.3% | 72.9% | 75.4% | 79.9% | 85.7% |
   | 11 cards | 62.1% | 64.9% | 67.6% | 72.6% | 79.3% |
   | 11 cards and a free mulligan | 80.7% | 82.7% | 84.5% | 87.7% | 91.5% |

2. Karsten's formula (31.42 + 3.13 × mean mana value − 0.28 × cheap ramp and draw) asks for 35.8 lands in today's deck, which has 35.4, and for 37.4 in the recommended one, which has 36.4. Tangled Florahedron counts as 0.38 of a land.

3. The recommended deck, with more lands in place of Others:

   | Lands | Plan success | With cards left | Second Bomb | 3 or more spare lands |
   | ---: | ---: | ---: | ---: | ---: |
   | 36 | 70.3 | 56.0 | 72.1 | 3.4 |
   | 37 (recommended) | 71.8 | 56.4 | 73.3 | 4.0 |
   | 38 | 73.2 | 56.6 | 74.5 | 4.6 |
   | 39 | 74.6 | 56.7 | 75.5 | 5.3 |
   | 40 | 75.9 | 56.6 | 76.4 | 6.1 |
   | 43 | 79.2 | 55.2 | 78.9 | 8.9 |

4. Exchanges, with everything else equal:
   - One land for one cheap draw spell loses 1.0 points of plan success. Three for three lose 3.5.
   - Karsten's exchange is one land for three or four cheap spells, with the other places taken from Others. With draw spells it gives 71.6 and 55.8 for three, and 72.0 and 55.7 for four. With ramp pieces it gives 74.5 and 56.7, and 75.5 and 56.5. Without the exchange they are 71.8 and 56.4.
   - With 48 lands and ramp pieces in total, the best split is 36 and 12 (71.9 and 56.5). It hardly changes between 35/13 and 38/10, and it is worse at both ends: 69.2 with 33/15 and 68.7 with 40/8.

**Conclusion**

- **38 or 39 lands are a good number for this deck** if they replace Others. Success with cards left does not fall until 41, and the report's limit of 5.3% of games with 3 or more spare lands is reached at 39. The 40 of RL-LAND-2 already breaks it.
- **"Do not cut lands for draw" is right one for one.** Karsten's slower exchange breaks even: the plan stays the same, and success with cards left loses 0.6 points.
- **"Do not cut lands for ramp" is right one for one too.** Between 35 and 38 lands it changes almost nothing in either direction, and beyond them it is worse. Karsten's exchange does gain here, 3 or 4 points of plan success, because it brings two or three more ramp pieces in place of Others.

**Limits.** Each land added here takes the place of an Other, and the simulator does not know what an Other is worth. It ignores colours and tapped lands (see [test_color_sources](../test_color_sources/README.md)).

Run it with `/home/enarf/miniforge3/envs/AN-simulator/bin/python tests/test_land_count/run.py` (15 seconds).

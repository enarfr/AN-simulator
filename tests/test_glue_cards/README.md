# Do glue cards repair the hands of this deck?

**Question.** RL-GLUE-4 suggests exchanging eight expensive cards for cheap ones that are good with any hand, such as those that draw a card. RL-GLUE-3 says how to find out which ones: ask every bad hand what would have saved it. What do the bad hands of this deck answer?

**Test.** Two parts. First, the exact share of opening hands of 7 cards that the recommended mulligan does not keep, and the one card that would have changed that. Then, the recommended deck with its eight most expensive Others exchanged for other things, in 1 million games. The rates are those of the [report](../../manuals/optimization-report.md).

**Result**

| What would have saved the hand | Today's deck | Recommended deck |
| --- | ---: | ---: |
| A ramp piece | 44% | 57% |
| A land | 20% | 15% |
| A Bomb | 16% | 8% |
| A Bomb or a land | 3% | 3% |
| Nothing, it needs two changes | 17% | 16% |
| *First hands that are not kept* | *58%* | *63%* |

| The eight most expensive Others become | Plan success | With cards left | Second Bomb | First hand kept |
| --- | ---: | ---: | ---: | ---: |
| *They stay* | 71.8 | 56.4 | 73.3 | 37 |
| 8 cheap draw spells (1 mana, one card) | 74.7 | 55.3 | 80.1 | 37 |
| 8 ramp pieces | 80.1 | 52.8 | 79.8 | 51 |
| 8 Bombs of 5 mana | 75.9 | 58.8 | 86.6 | 40 |
| 4 cheap draw spells and 4 Bombs | 75.9 | 57.5 | 84.6 | 39 |
| 2 lands, 2 ramp pieces and 4 Bombs | 80.2 | 58.2 | 85.3 | 45 |

**Conclusion**

- **The glue of this deck is ramp, not draw.** More than half of the hands that the recommended mulligan rejects only lacked a ramp piece.
- **Eight cheap draw spells help the plan (+2.9) and spend the hand (−1.1 with cards left).** The same places give more when shared between lands, ramp and Bombs.
- **The method of RL-GLUE-3 is the most useful part of the video.** Cards that are ramp and something else, such as Tangled Florahedron or Growth Spiral, are the ones that answer its question here.

**Limits.** The mulligan rule is demanding: it asks for ramp in almost every hand, so it is natural that ramp is what is missing. The simulator does not know what the eight Others were worth late in the game.

Run it with `/home/enarf/miniforge3/envs/AN-simulator/bin/python tests/test_glue_cards/run.py` (15 seconds).

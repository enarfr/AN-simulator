# The author's templates with this deck, and how many answers

**Question.** The author's template has changed several times since 2025. The biggest change is in the answers (removal, counterspells and protection): 18, then 12, then 8 to 12 (RL-REMOVAL-2, RL-COUNTER-2, RL-CUT-5). What does each version give this deck, and where is it worth stopping?

**Test.** The real decklist is taken to the numbers of each template, with generic lands and Bombs, and it plays 1 million games with the mulligan and the rates of the [report](../../manuals/optimization-report.md). All the places for the theme are Bombs of 5 mana. The chances of drawing an answer are exact.

**Result**

| Template | Lands / ramp / draw / answers / theme | Plan success | With cards left | An answer by turn 5 | Ramp, draw and an answer by turn 5 |
| --- | --- | ---: | ---: | ---: | ---: |
| May 2025 | 38 / 10 / 12 / 18 / 21 | 72.1 | 56.4 | 92.3 | 53.7 |
| July 2025 | 36 / 12 / 12 / 18 / 21 | 72.7 | 57.0 | 92.3 | 58.6 |
| March 2026 | 38 / 12 / 12 / 12 / 25 | 77.9 | 58.7 | 80.8 | 50.6 |
| October 2026, with 8 answers | 38 / 12 / 12 / 8 / 29 | 79.2 | 59.2 | 65.9 | 40.8 |
| *Today's deck* | 36 / 15 / 15 / 15 / 17 | 71.8 | 54.2 | 87.8 | 66.2 |
| *Recommended in the report* | 37 / 11 / 14 / 15 / 20 | 71.9 | 56.4 | 87.8 | 56.7 |

Only the answers change here, and the theme takes their places (38 lands, 12 ramp and 12 draw):

| Answers | Plan success | With cards left | One by turn 5 | Two by turn 7 |
| ---: | ---: | ---: | ---: | ---: |
| 18 | 74.1 | 56.5 | 92.3 | 77.4 |
| 15 | 76.4 | 57.9 | 87.8 | 66.9 |
| 12 | 77.9 | 58.7 | 80.8 | 53.5 |
| 10 | 78.6 | 59.0 | 74.3 | 42.9 |
| 8 | 79.2 | 59.2 | 65.9 | 31.5 |

One card for each of the three jobs of RL-REMOVAL-1 by turn 7: 8.7% with 12 cards shared equally, and 20.8% with 18.

**Conclusion**

- **The author's changes go in the right direction for this deck.** Each version improves both rates over the one before.
- **12 answers are a good place to stop.** Going from 18 to 12 gives 3.8 points of plan success and takes 11.5 from the chance of having one. Going from 12 to 8 gives 1.3 and takes 14.9.
- **The three jobs of removal describe the deck, not the hand.** Even with 18 cards you will rarely see one of each, so the ones that can do two jobs are worth more.

**Limits.** The simulator has no opponents, so it can only say what the answers cost, not what they give. Some cards count twice in the two rows in italics (see [test_overlap_cards](../test_overlap_cards/README.md)), so those numbers do not add up to 99.

Run it with `/home/enarf/miniforge3/envs/AN-simulator/bin/python tests/test_templates/run.py` (15 seconds).

# Test 7.1. The author's templates with this deck, and how many answers

*Step 7, the answers of turns 5 to 7. It decides the change. The whole study is in [Tests and results](../../manuals/test-results.md#71-how-many-answers), and all the tests are in [their index](../README.md).*

**Question.** The author's template has changed several times since 2025. The biggest change is in the answers (removal, counterspells and protection): 18, then 12, then 8 to 12 (RL-REMOVAL-2, RL-COUNTER-2, RL-CUT-5). What does each version give this deck, and where is it worth stopping?

**Test.** The real decklist is taken to the numbers of each template, with basic lands and generic Bombs, and it plays 1 million games with the mulligan and the rates of the [report](../../manuals/optimization-report.md), so colours, tapped lands and the text of the draw spells count. All the places for the theme are Bombs of 5 mana. The chances of drawing an answer are exact.

**Result**

| Template | Lands / ramp / draw / answers / theme | Plan success | With cards left | An answer by turn 5 | Ramp, draw and an answer by turn 5 |
| --- | --- | ---: | ---: | ---: | ---: |
| May 2025 | 38 / 10 / 12 / 18 / 21 | 67.0 | 53.1 | 92.3 | 53.7 |
| July 2025 | 36 / 12 / 12 / 18 / 21 | 66.1 | 52.6 | 92.3 | 58.6 |
| March 2026 | 38 / 12 / 12 / 12 / 25 | 71.7 | 54.9 | 80.8 | 50.6 |
| October 2026, with 8 answers | 38 / 12 / 12 / 8 / 29 | 72.9 | 55.4 | 65.9 | 40.8 |
| *Today's deck* | 36 / 15 / 15 / 15 / 17 | 64.3 | 49.2 | 87.8 | 66.2 |
| *Recommended in the report* | 37 / 11 / 14 / 15 / 20 | 66.5 | 52.8 | 87.8 | 56.7 |

Only the answers change here, and the theme takes their places (38 lands, 12 ramp and 12 draw):

| Answers | Plan success | With cards left | One by turn 5 | Two by turn 7 |
| ---: | ---: | ---: | ---: | ---: |
| 18 | 68.0 | 52.8 | 92.3 | 77.4 |
| 15 | 70.2 | 54.1 | 87.8 | 66.9 |
| 12 | 71.7 | 54.9 | 80.8 | 53.5 |
| 10 | 72.4 | 55.2 | 74.3 | 42.9 |
| 8 | 72.9 | 55.4 | 65.9 | 31.5 |

One card for each of the three jobs of RL-REMOVAL-1 by turn 7: 8.7% with 12 cards shared equally, and 20.8% with 18.

**Conclusion**

- **The author's changes go in the right direction for this deck,** except the first one. In July 2025 two lands become ramp pieces, and it does a little worse. The real mana base is the reason: if any land paid for anything, and at once, the two versions would be practically equal. From there on, each version is better than the one before.
- **12 answers are a good place to stop.** Going from 18 to 12 gives 3.7 points of plan success and takes 11.5 from the chance of having one. Going from 12 to 8 gives 1.2 and takes 14.9.
- **The three jobs of removal describe the deck, not the hand.** Even with 18 cards you will rarely see one of each, so the ones that can do two jobs are worth more.

**Limits.** The simulator has no opponents, so it can only say what the answers cost, not what they give. Some cards count twice in the two rows in italics (see [7.3_overlap_cards](../7.3_overlap_cards/README.md)), so those numbers do not add up to 99.

Run it with `python tests/7.1_templates/run.py` (10 seconds).

# Test 2.4. Do glue cards repair the hands of this deck?

*Step 2, the opening hand. It supports the step. The whole study is in [Tests and results](../../manuals/test-results.md#24-what-do-the-bad-hands-lack), and all the tests are in [their index](../README.md).*

**Question.** RL-GLUE-4 suggests exchanging eight expensive cards for cheap ones that are good with any hand, such as those that draw a card. RL-GLUE-3 says how to find out which ones: ask every bad hand what would have saved it. What do the bad hands of this deck answer?

**Test.** Two parts. First, the exact share of opening hands of 7 cards that the recommended mulligan does not keep, and the one card that would have changed that. Then, the recommended deck with its eight most expensive Others exchanged for other things, in 1 million games. The rates are those of the [report](../../manuals/optimization-report.md), with the colours of the mana, the lands that enter tapped and the text of the draw spells.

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
| *They stay* | 66.5 | 52.8 | 71.6 | 37 |
| 8 cheap draw spells (1 blue mana, one card) | 68.8 | 51.8 | 78.2 | 37 |
| 8 copies of Preordain (the same, and scry 2) | 71.5 | 55.3 | 82.3 | 37 |
| 8 ramp pieces | 74.4 | 50.1 | 78.9 | 51 |
| 8 Bombs of 5 mana | 70.3 | 55.1 | 84.6 | 40 |
| 4 cheap draw spells and 4 Bombs | 70.1 | 53.8 | 82.6 | 39 |
| 2 lands, 2 ramp pieces and 4 Bombs | 75.1 | 55.4 | 83.9 | 45 |

**Conclusion**

- **For the plan, the glue of this deck is ramp.** More than half of the hands that the recommended mulligan rejects only lacked a ramp piece, and eight pieces more give 74.4, against 71.5 with eight copies of Preordain. **With cards left it is the other way round,** 50.1 against 55.3, because ramp empties the hand.
- **Cheap draw is good here if it also chooses the card.** Eight spells that only draw a card help the plan (+2.4) and spend the hand (−1.0 with cards left). Eight copies of Preordain give +5.0 and +2.5, although a real deck can only have one. Neither saves more first hands. The same places still give more plan success, and as many cards left, when shared between lands, ramp and Bombs.
- **The method of RL-GLUE-3 is the most useful part of the video.** Its question has a clear answer here.

**Limits.** The mulligan rule is demanding: it asks for ramp in almost every hand, so it is natural that ramp is what is missing. The simulator does not know what the eight Others were worth late in the game. It only counts the mana of a ramp piece, so the test does not say if ramp that does something else is better.

Run it with `python tests/2.4_glue_cards/run.py` (10 seconds).

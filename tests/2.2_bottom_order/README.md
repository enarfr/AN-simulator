# Test 2.2. After a mulligan, which cards should go to the bottom first?

*Step 2, the opening hand. It supports the step. The whole study is in [Tests and results](../../manuals/test-results.md#22-what-should-go-to-the-bottom-first), and all the tests are in [their index](../README.md).*

**Question.** The first mulligan is free. After the second one card goes to the bottom, after the third two, and so on. Which ones should go first, and does it depend on how many mulligans are taken?

**Test.** Five types of card can be put in 120 orders. Today's deck and hands play with all of them, 500,000 games each, first with two mulligans at most and then with five. The two lands and the ramp piece that every hand needs only go back if there is nothing else. Then the best orders play 2 million games, together with today's and the one of the [new rule](../2.1_deck_optimization/README.md), which also keeps a third land and a Bomb if it can.

*Plan success* is the commander and a Bomb in play by turn 4. *With cards left* also asks for three or more useful cards in hand. The margin is ± 0.13 points with 500,000 games, and ± 0.07 with 2 million.

**Result.** With five mulligans at most and 2 million games:

| The first ones to go back | Plan success | With cards left |
| --- | ---: | ---: |
| Others, ramp, draw, lands and Bombs: the best one for the plan | 63.3 | 45.8 |
| Others, ramp, draw, Bombs and lands: today's | 63.1 | 45.6 |
| Ramp, lands, Others, draw and Bombs, but a third land and a Bomb stay: the new rule | 62.6 | 46.8 |
| Ramp, lands, Others, draw and Bombs: the best one with cards left | 61.7 | 46.9 |
| Ramp, lands, draw, Bombs and Others | 60.1 | 46.4 |

The mean of the 24 orders that start with each type:

| The first type to go back | Plan success | With cards left |
| --- | ---: | ---: |
| Others | 62.9 | 45.6 |
| Ramp | 61.3 | 46.2 |
| Draw | 60.9 | 45.5 |
| Lands | 60.4 | 46.0 |
| Bombs | 59.5 | 44.6 |

With two mulligans at most, the three best orders for the plan and the worst one:

| The first ones to go back | Plan success | With cards left |
| --- | ---: | ---: |
| Others, ramp, lands, Bombs and draw | 60.7 | 46.5 |
| Others, ramp, draw, lands and Bombs | 60.7 | 46.4 |
| Others, ramp, lands, draw and Bombs | 60.7 | 46.5 |
| Bombs, draw, lands, ramp and Others | 57.9 | 45.2 |

And the three best ones with cards left, and the worst one:

| The first ones to go back | Plan success | With cards left |
| --- | ---: | ---: |
| Ramp, lands, Others, Bombs and draw | 59.4 | 47.2 |
| Ramp, lands, Others, draw and Bombs | 59.4 | 47.2 |
| Ramp, Others, lands, draw and Bombs | 60.5 | 47.0 |
| Bombs, draw, Others, lands and ramp | 58.1 | 45.0 |

**Conclusion**

- **For the plan alone, the Others go first,** as today. The best order only changes the last two types of today's, and it adds 0.2 points.
- **To have cards left, the second ramp piece and the spare lands go first.** It gives 1.3 points more with cards left than today's order, and takes 1.4 of plan success.
- **The Bombs go last, or almost last.** The orders that start with them are the worst ones.
- **Keeping a third land and a Bomb helps.** With the same order, plan success goes from 61.7% to 62.6%, and success with cards left hardly changes. It is what the new rule does.
- **The number of mulligans does not change the answer.** With two or with five, the best orders start in the same way.

**Limits.** The hands that are kept are today's, two lands and a ramp piece. [Test 2.1](../2.1_deck_optimization/README.md) compares the 120 orders again with the new hands.

These are the old Tests 1 and 3, repeated with today's simulator. The old one only measured the plan, and it gave the same answer: Others first. Their notebooks are in [earlier_versions](../earlier_versions/README.md).

Run it with `python tests/2.2_bottom_order/run.py` (ten minutes).

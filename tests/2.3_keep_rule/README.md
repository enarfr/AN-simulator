# Test 2.3. Should every hand need the same?

*Step 2, the opening hand. It supports the step. The whole study is in [Tests and results](../../manuals/test-results.md#23-should-every-hand-need-the-same), and all the tests are in [their index](../README.md).*

**Question.** Today's rule asks for two lands and a ramp piece in every hand. Is it the best rule of that kind, and does it help to ask for something different when there are fewer cards?

**Test.** Today's deck plays with 85 rules, a million games each. They ask for 0 to 4 lands, 0 to 2 ramp pieces, 0 to 2 Bombs and 0 or 1 draw cards, and always the same in every hand. There are five mulligans at most, the first one is free, and the Others are the first cards to go to the bottom. The rule of [Test 2.1](../2.1_deck_optimization/README.md) plays the same games: it asks for something different in each number of cards, and it puts cards back in another order.

**Result**

| Every hand needs at least... | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 | Cards in the opening hand |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 lands, 1 ramp piece and 1 Bomb | 66.4 | 44.3 | 77.5 | 86.4 | 66.5 | 6.15 |
| **2 lands and 1 ramp piece (today)** | 63.1 | 45.6 | 84.1 | 82.3 | 58.8 | 6.60 |
| 3 lands, 1 ramp piece and 1 Bomb | 62.9 | 34.5 | 74.5 | 83.3 | 62.4 | 5.78 |
| 3 lands and 1 ramp piece | 62.7 | 35.0 | 86.0 | 79.8 | 53.6 | 5.94 |
| 1 land, 1 ramp piece and 1 Bomb | 59.7 | 44.0 | 69.2 | 80.3 | 62.8 | 6.45 |
| 1 land and 1 ramp piece | 56.8 | 44.1 | 75.0 | 77.4 | 56.1 | 6.83 |
| 2 lands and 1 Bomb | 54.3 | 42.6 | 61.5 | 86.5 | 68.5 | 6.68 |
| 3 lands | 52.8 | 36.7 | 68.4 | 83.8 | 59.5 | 6.53 |
| 2 lands | 51.9 | 41.7 | 67.2 | 81.8 | 59.9 | 6.95 |
| 2 lands, 1 ramp piece and 1 draw card | 46.0 | 21.0 | 69.7 | 71.5 | 45.2 | 5.06 |
| 2 lands and 2 ramp pieces | 45.9 | 18.8 | 72.1 | 72.3 | 45.4 | 5.40 |
| *Nothing: the first hand is kept* | 45.5 | 37.5 | 59.2 | 74.1 | 54.4 | 7.00 |
| *The new rule of Test 2.1* | 64.4 | 49.2 | 79.6 | 85.3 | 64.1 | 6.55 |

*Plan success* is the commander and a Bomb in play by turn 4. *With cards left* also asks for three or more useful cards in hand. The margin is ± 0.1 points. `results.csv` has all the rules.

**Conclusion**

- **Today's rule is the best one that asks the same of every hand, if the cards that are left count.** It has 45.6%, and the next one 44.3%.
- **Asking for a Bomb too is the best for the plan alone.** It gives 3.2 points more, but the hands are smaller.
- **The ramp piece matters most.** Without asking for it, plan success falls from 63.1% to 51.9%.
- **A draw card is not worth asking for.** The best rule that does it has 50.2% of plan success.
- **The new rule is better because it changes with the number of cards.** It asks for the Bomb only with seven, and for less with five or four.

**Limits.** These rules cannot say "a Bomb, or three lands and a ramp piece", and the new one can. There is no mulligan to a hand with fewer cards than the rule asks for. So the rules that ask for more than three cards take fewer mulligans, and the ones that ask for seven only have the free one.

This is the old Test 5, repeated with today's simulator. The old one gave a weight to each number of cards instead of counting the ones that are left. Its notebook is in [earlier_versions](../earlier_versions/README.md).

Run it with `python tests/2.3_keep_rule/run.py` (seven minutes).

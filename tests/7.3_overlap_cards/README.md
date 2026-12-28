# Test 7.3. How much is a card with two jobs worth?

*Step 7, the answers of turns 5 to 7. It supports the step. The whole study is in [Tests and results](../../manuals/test-results.md#73-how-should-a-card-with-two-jobs-be-counted), and all the tests are in [their index](../README.md).*

**Question.** RL-OVERLAP-1 warns that a card with two jobs must be counted only once, because using it for one leaves the other without a card. RL-CUT-9 and RL-COUNTER-10 prefer that kind of card. How should they be counted?

**Test.** Exact calculation. The deck has 12 ramp pieces and, on paper, 12 draw spells and 12 answers. Some cards are both a draw spell and an answer, and each one can be used only once. The question is how often you have a different card for every need.

**Result**

| Cards with two jobs | Places used | One of each by turn 5 | One ramp, two draw and two answers by turn 7 |
| ---: | ---: | ---: | ---: |
| 0 | 36 | 50.6% | 21.2% |
| 2 | 34 | 50.4% | 20.5% |
| 4 | 32 | 49.6% | 18.8% |
| 6 | 30 | 48.1% | 16.1% |
| 8 | 28 | 45.4% | 12.5% |

What each of those cards is worth, in cards with one job:

| Need | With 2 of them | With 4 | With 8 |
| --- | ---: | ---: | ---: |
| One of each by turn 5 | 1.9 | 1.9 | 1.7 |
| One ramp, two draw and two answers by turn 7 | 1.8 | 1.7 | 1.5 |
| One ramp, three draw and three answers by turn 10 | 1.8 | 1.6 | 1.3 |

**Conclusion**

- **The trap is real, but it is small with a few cards.** Up to four, counting them twice loses one point of the chance of having one of each. With eight it loses five, and nine in a longer game.
- **A better way of counting:** one and a half times each. It is right for eight cards in a normal game, and prudent for fewer.
- **A card with two jobs is better than one with a single job in the same place:** four of them raise the chance of having one of each from 50.6% to 57.0% without using more places.

**Limits.** It takes for granted that the card does both jobs as well as one that only does one. The video says the opposite: flexibility is paid for with mana or with speed (RL-OVERLAP-3).

Run it with `python3 tests/7.3_overlap_cards/run.py` (a few seconds).

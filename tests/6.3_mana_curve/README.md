# Test 6.3. Is the curve of the deck wrong?

*Step 6, the Bombs of turn 4. It supports the step. The whole study is in [Tests and results](../../manuals/test-results.md#63-is-the-curve-wrong), and all the tests are in [their index](../README.md).*

**Question.** The videos give two tables for a 4-mana commander, and in both of them almost nothing costs 5 or more (RL-CURVE-3, RL-RATIO-5). This deck has 25 cards at 5 or more and few at 3, counting 5 mana for its four X spells. Is that a problem?

**Test.** `goldfish.py` repeats the model that the videos cite, [Frank Karsten's](https://www.tcgplayer.com/content/article/What-s-an-Optimal-Mana-Curve-and-Land-Ramp-Count-for-Commander/e22caad1-b04b-4f8a-951b-a41e9f08da14/). Every card is a permanent without text, and what counts is the *mana in play*: the cost of everything in play at the end of each turn, added up. All the decks have 38 lands and 12 ramp pieces, so only the other 49 cards change. The model was checked with Karsten's best deck: changing any one of its cards gains 0.13% at most.

**Result.** The best curve found is 100.

| Curve: cards of 1/2/3/4/5/6/7/8 mana | 7 turns | 10 turns |
| --- | ---: | ---: |
| Karsten's, scaled: 6/11/12/0/12/8 | 99.5 | 89.6 |
| **This deck: 8/9/4/3/16/3/4/2** | **97.8** | **91.3** |
| Table of RL-CURVE-3, scaled: 5/13/14/9/7/1 | 96.2 | 83.8 |
| Table of RL-RATIO-5, without ramp: 6/8/19/10/4/2 | 95.4 | 83.6 |
| This deck, with its 9 most expensive cards moved to 3 mana | 97.4 | 85.5 |
| This deck, with 4 of those 9 moved to 3 mana | 98.7 | 89.3 |
| Best for 7 turns: 4/10/11/0/12/9/3/0 | 100.0 | 93.3 |
| Best for 10 turns: 0/0/10/0/14/11/9/5 | 95.2 | 100.0 |

Cards that cost the same as a 4-mana commander: with none the result is 100.0, with 4 it is 99.8, with 8 it is 99.4, with 12 it is 98.6 and with 16 it is 97.5.

**Conclusion**

- **The curve of the deck is not wrong.** In the model that the videos cite, it does better than both tables. Its expensive cards are not too many, and the gap at 3 mana does not hurt.
- **The tables come from somewhere else:** from the averages of real decks and from the author's preference for cards of 2 to 4 mana. They can be right for reasons that this model does not see (see Limits), but the calculation does not support them.
- **Playing fewer cards at the commander's cost is right** (RL-CURVE-1), and it is worth little: 0.8% when going from 12 to 8. This deck has 3.
- **For shorter games,** exchanging about four of the most expensive cards for cheaper ones helps a little (+0.9%). For longer games it does the opposite.

**Limits.** The model has no opponents, so it does not punish the hands that do nothing while the others attack, and it does not reward keeping mana for an answer. It says nothing about what the cards do. Karsten's has no cards above 6 mana: here those of 7 and 8 count a little more than their cost, as his 6-mana ones do.

Run it with `python tests/6.3_mana_curve/run.py` (40 seconds).

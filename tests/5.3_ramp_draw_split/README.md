# Test 5.3. Ramp or draw: how to share 24 places

*Step 5, the ramp of turn 2. It supports the step. The whole study is in [Tests and results](../../manuals/test-results.md#53-ramp-or-more-draw), and all the tests are in [their index](../README.md).*

**Question.** RL-RATIO-2 gives 24 places to ramp and draw, and shares them by the cost of the commander: 8 ramp pieces with a cheap one, 12 if it costs 4, and 16 with the most expensive ones. The video argues it with examples and does not calculate it. Does it hold?

**Test.** The model of [6.3_mana_curve](../6.3_mana_curve/README.md), with draw spells of two kinds: one that draws two cards and one that draws a card every turn. Both cost 3 mana. Every deck has 38 lands, 24 places for ramp and draw, and 37 other cards with the curve of RL-CURVE-3. The measure is the mana in play after 7 and after 10 turns.

**Result.** Best number of ramp pieces out of 24. In brackets, all the numbers that lose less than 1%.

| Commander | The video | Games of 7 turns | Games of 10 turns, drawing 2 cards | Games of 10 turns, drawing every turn |
| ---: | ---: | ---: | ---: | ---: |
| 2 mana | 8 | 18 (10 to 24) | 4 (2 to 8) | 6 (2 to 12) |
| 3 mana | 10 | 22 (16 to 24) | 8 (4 to 12) | 10 (4 to 14) |
| **4 mana** | **12** | **24 (18 to 24)** | **10 (6 to 14)** | **10 (6 to 16)** |
| 5 mana | 14 | 24 (20 to 24) | 10 (6 to 16) | 16 (8 to 18) |
| 6 mana | 14 | 24 (22 to 24) | 12 (8 to 18) | 16 (10 to 18) |
| 7 mana | 16 | 24 (22 to 24) | 16 (10 to 22) | 16 (14 to 18) |
| 8 mana | 16 | 24 (22 to 24) | 18 (12 to 22) | 16 (14 to 18) |

The column of 7 turns is the one of the spells that draw two cards. With the others, the best number is 20 or more for every commander.

In a game of 10 turns the video's numbers reach 99.5% of the best result or more, whatever the commander. In one of 7 turns they reach between 94% and 99%.

With a 4-mana commander, 12 draw spells add this much, compared with 12 blank cards:

| | 7 turns | 10 turns |
| --- | ---: | ---: |
| Drawing two cards once | +4% | +11% |
| Drawing a card every turn | +3% | +13% |

**Conclusion**

- **The scale of the video holds in long games,** and so does its idea: the more the commander costs, the more ramp. It is notable, because the two methods have nothing in common.
- **The length of the game matters more than the commander.** If the game is decided by turn 7, draw has little time to pay for itself, and more ramp is always better.
- **Drawing every turn is better only in long games,** and by little (RL-DRAW-3). In a real game, a card like Rhystic Study draws more than one per turn.
- **For this deck,** 11 or 12 ramp pieces fit a long game, and today's 15 a shorter one. The difference is small in both cases: with 16 pieces instead of 12, the mana in play goes down by 0.4% to 1.3% in 10 turns and up by 1.5% to 1.7% in 7. The owner says that its games are decided on turn 6 or 7, so here a little more ramp than 12 is reasonable. A mistake of two or three pieces costs little.

**Limits.** Here ramp is exchanged for draw. In the report it is exchanged for Bombs and a land, which is another question. The model has no opponents and no text on the cards. All the ramp costs 2 mana, also with a commander of 2 or 3, which it does not help. A draw spell is worth only the cards that it lets you cast, so the model does not see that it also finds the card you need.

Run it with `python tests/5.3_ramp_draw_split/run.py` (20 seconds).

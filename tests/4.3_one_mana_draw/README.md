# Test 4.3. What do the draw cards of mana value 1 add to the plan?

*Step 4, the draw cards of turn 1. It supports the step. The whole study is in [Tests and results](../../manuals/test-results.md#43-what-do-the-five-draw-cards-add), and all the tests are in [their index](../README.md).*

**Question.** Today's deck plays five: Gitaxian Probe, Preordain, Opt, Ponder and Brainstorm. How many more games complete the plan because of them?

**Test.** Today's deck and mulligan in the 2 million games of the [report](../../manuals/optimization-report.md), with the five cards and with five that do nothing for the plan in their place. Then, in 500,000 of those games, without each card and with other cards in the five places. Each spell does what its text says (`lib/draw.py`):

| Card | What it does |
| --- | --- |
| Gitaxian Probe | Free. It draws a card |
| Preordain | Scry 2, then it draws a card |
| Opt | Scry 1, then it draws a card |
| Ponder | It puts the next three cards back in any order, or shuffles. Then it draws a card |
| Brainstorm | It draws three cards and puts two from the hand on top |

The player takes the option with the best chance of casting a Bomb by turn 4. If two are equal, the one that is more likely to leave 3 useful cards in hand.

**Result**

| Today's deck and mulligan (% of games) | Plan success | Success with cards left | Plan by turn 5 |
| --- | ---: | ---: | ---: |
| Without the five | 58.7 | 43.7 | 77.1 |
| With them | 63.1 | 45.6 | 82.3 |
| **They add** | **+4.4** | **+1.9** | **+5.2** |

What each one adds, in points. The last column is the part that comes from choosing the card, instead of only drawing the next one:

| Card | Plan success | Success with cards left | Plan success, because it chooses |
| --- | ---: | ---: | ---: |
| Ponder | +1.0 | +0.5 | +0.6 |
| Gitaxian Probe | +1.0 | +0.1 | – |
| Preordain | +0.9 | +0.5 | +0.5 |
| Opt | +0.7 | +0.2 | +0.3 |
| Brainstorm | +0.6 | +0.3 | +0.1 |

What the same five places add with other cards, also against five that do nothing:

| Five... | Plan success | Success with cards left |
| --- | ---: | ---: |
| Ramp pieces of 2 mana | +2.8 | −2.2 |
| **Today's draw cards** | **+4.4** | **+1.9** |
| Bombs of 5 mana | +5.9 | +3.3 |
| Basic lands | +7.8 | +1.5 |
| Bombs of 4 mana | +10.1 | +7.1 |

**Conclusion**

- **The five cards add 4.4 points of plan success.** Of those, 2.2 come from finding a Bomb, 2.1 from having the commander on turn 3 more often, and 0.1 from having the mana for the Bomb.
- **They also leave more cards.** Success with cards left goes up 1.9 points, a little more than with five lands.
- **Lands and Bombs would add more plan success in those places.** Only ramp adds less.
- **Ponder and Preordain are the ones that gain most from choosing.** Brainstorm chooses little: the two cards that it puts back are the ones of the next two turns, unless a card that looks for a land shuffles them away.
- **It hardly depends on the version.** In the recommended deck, with its mulligan, they add 4.1 points, and 1.8 with cards left.

Until 26 December 2026, Ponder and Brainstorm only drew a card in the simulator. With those rules, the five added 3.6 points of plan success and 0.5 with cards left.

**Checks.** Two programs, written apart from the simulator:

- `check.py` looks at every draw spell of more than 80,000 games: the hand and the library change only as its text allows, and the option taken is always one of the best.
- `independent.py` plays the plan in plain Python, when any land pays for anything. Its rates are the same as those of the simulator: 71.2% of plan success with the five cards, and 66.0% without them.

**Limits.** Only the plan is measured. What these cards find later, such as protection, is not. To choose, the player uses a simplified game that ignores most colours and the lands that enter tapped, so a good player may get a little more. A card sent to the bottom does not come back when the library is shuffled.

Run it with `python tests/4.3_one_mana_draw/run.py` (15 seconds). `check.py` takes one minute, and `independent.py` a minute and a half.

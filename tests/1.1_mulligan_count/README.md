# Test 1.1. What stops the plan today, and do more mulligans help?

*Step 1, the starting point. It decides what to look for. The whole study is in [Tests and results](../../manuals/test-results.md#11-what-stops-the-plan-today), and all the tests are in [their index](../README.md).*

**Question.** How often does today's deck have the commander and a Bomb in play by turn 4? What is missing in the other games, and would more mulligans solve it?

**Test.** Today's deck and today's rule: a hand is kept with two lands and a ramp piece, and the Others are the first cards to go to the bottom. The limit goes from 0 to 5 mulligans, and the first one is free. Then the same deck plays without the problem of the colours, without the lands that enter tapped, and without both. There are 2 million games for each row, always the same ones, and the margin is ± 0.07 points. *Plan success* is the commander and a Bomb in play by turn 4. *With cards left* also asks for three or more useful cards in hand.

When the plan does not work, the first thing that was missing counts: the commander on turn 3, a Bomb in hand, or the mana to cast it.

**Result**

| Mulligans at most | Plan success | With cards left | No commander on turn 3 | No Bomb | No mana for it | Cards in the opening hand |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 45.5 | 37.5 | 40.9 | 6.3 | 7.4 | 7.00 |
| 1 | 55.9 | 45.2 | 27.1 | 8.1 | 8.9 | 7.00 |
| 2 | 60.7 | 46.3 | 20.7 | 9.1 | 9.6 | 6.78 |
| 3 | 62.6 | 45.9 | 17.8 | 9.7 | 10.0 | 6.67 |
| 4 | 63.1 | 45.6 | 16.4 | 10.3 | 10.2 | 6.62 |
| 5 | 63.1 | 45.6 | 15.9 | 10.7 | 10.3 | 6.60 |

With up to five mulligans:

| Today's deck, and... | Plan success | With cards left | Commander on turn 3 |
| --- | ---: | ---: | ---: |
| The real mana | 63.1 | 45.6 | 84.1 |
| Any land pays for anything | 66.9 | 48.5 | 87.7 |
| No land enters tapped | 67.4 | 49.1 | 87.4 |
| Any land pays for anything, and none enters tapped | 71.2 | 51.7 | 91.0 |

**Conclusion**

- **The free mulligan is the one that matters most:** 10.4 points of plan success. The second one adds 4.8, the third 1.9, the fourth 0.5 and the fifth nothing.
- **Success with cards left is highest with two mulligans.** From there on, each one costs a card and gives less than it takes.
- **The plan fails in 36.9 of every 100 games.** The commander is late in 15.9, there is no Bomb in 10.7, and there is no mana for it in 10.3.
- **The colours and the lands that enter tapped cost 8.1 points of plan success.** [Test 3.1](../3.1_color_sources/README.md) looks at them.

**Limits.** A plan that is one turn late counts as a failure. By turn 5, it is done in 82.3% of the games. The rule is the same for all the hands here, and [Test 2.1](../2.1_deck_optimization/README.md) looks for a better one.

This is the old Test 2, repeated with today's simulator. The old one did not know about colours, lands that enter tapped or the text of the draw spells, and it did not measure the cards that are left. Its notebook is in [earlier_versions](../earlier_versions/README.md).

Run it with `python tests/1.1_mulligan_count/run.py` (a minute and a half).

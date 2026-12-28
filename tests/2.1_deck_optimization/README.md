# Test 2.1. How many cards of each type, and which hands to keep?

*Step 2, the opening hand. It decides the new mulligan rule, and its numbers of cards are also in step 1. The whole study is in [Tests and results](../../manuals/test-results.md#21-which-hands-leave-cards-to-play), and all the tests are in [their index](../README.md).*

**Question.** How many lands, ramp pieces and Bombs should the deck play, and which hands should it keep, to do the plan by turn 4 and still have cards to play?

**Test.** The best mulligan rule depends on the numbers of cards, and the other way round. So the test searches for both in turns, until neither of them changes. A simplified deck, which can be calculated exactly, compares 23,520 rules and 237 decks. Then 120 decks and the best 128 rules play with the real cards. The Others and the draw cards stay as they are, and the new cards are generic: a Bomb that costs 5 mana, a Forest or an Island.

The criteria were fixed before the search. The highest success with cards left wins. If two decks are less than 0.5 points apart, the one that does better on turns 5 and 6 wins. At most 5.3% of the games can have three or more spare lands on turn 4, and the opening hand must have at least 6.4 cards on average.

**Result.** The best deck has **37 lands, 11 ramp pieces and 20 Bombs**, instead of 36, 15 and 17. These are its hands:

| Cards | It is kept with... |
| --- | --- |
| 7, with a Bomb | 2 or more lands, and ramp |
| 7, without a Bomb | 3 or 4 lands, and exactly 1 ramp piece |
| 6 | 2 or more lands and ramp, or 3 or more lands and a Bomb |
| 5 | 2 or more lands, or 1 land and ramp |
| 4 | Any hand |

After a mulligan, set aside up to three lands, one ramp piece and one Bomb. The rest goes to the bottom in this order: ramp, lands, Others, draw cards and Bombs.

|  | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 | 3 or more spare lands | Cards in the opening hand |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Today's deck and hands | 63.1 | 45.6 | 84.1 | 82.3 | 58.7 | 4.2 | 6.60 |
| Today's deck, with the new hands | 64.3 | 49.2 | 79.6 | 85.2 | 64.1 | 3.0 | 6.54 |
| The new deck, with today's hands | 68.0 | 49.7 | 85.7 | 85.1 | 66.1 | 4.7 | 6.36 |
| **The new deck and hands** | 66.4 | 52.8 | 78.6 | 87.8 | 71.6 | 3.5 | 6.46 |

And with something different in the new deck:

| The new deck and hands, but... | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 | 3 or more spare lands | Cards in the opening hand |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| The new Bombs cost 4 mana | 69.1 | 55.4 | 78.6 | 89.1 | 73.0 | 3.5 | 6.46 |
| Three ramp pieces cost 1 mana | 69.6 | 55.7 | 80.7 | 88.2 | 72.1 | 3.5 | 6.46 |
| Four lands that enter untapped | 70.6 | 56.4 | 81.8 | 89.4 | 73.4 | 3.4 | 6.46 |
| Four lands that enter untapped, and the new Bombs cost 4 | 73.0 | 58.8 | 81.8 | 90.6 | 74.7 | 3.4 | 6.46 |
| 13 ramp pieces: 36 lands, 19 Bombs | 65.5 | 51.5 | 79.4 | 86.2 | 68.2 | 3.0 | 6.51 |
| 12 ramp pieces: 36 lands, 20 Bombs | 65.4 | 52.1 | 78.0 | 86.9 | 70.8 | 2.9 | 6.48 |
| The best deck for plan success alone, with its own hands: 41 lands, 11 ramp pieces, 16 Bombs | 71.8 | 46.1 | 87.5 | 85.9 | 62.6 | 6.0 | 6.07 |

*Plan success* is the commander and a Bomb in play by turn 4. *With cards left* also asks for three or more useful cards in hand. There are 2 million games for each row, always the same ones, and the margin is ± 0.07 points.

**Conclusion**

- **The new hands need no new cards.** In today's deck they give 1.2 points of plan success and 3.6 with cards left. They are step 2 of the study.
- **The numbers of cards are a guide.** They say that the deck has too much ramp and too few Bombs. With cheaper ramp and cheaper Bombs they change, so the next steps choose real cards, one type at a time.

**Limits.** The simulator does not know what the Others are worth, so their number does not change. There are no opponents.

The [optimization report](../../manuals/optimization-report.md) is the full study, with the search, the figures, what each card of the deck adds and the checks.

## Files

`deck-optimization.ipynb` writes the figures of the report and these tables:

| Table | What it has |
| --- | --- |
| `report.csv` | All the versions quoted in the report, and how their games end |
| `alternation.csv`, `both_ways.csv`, `others.csv` | The search, from three different decks and with other numbers of Others |
| `grid.csv`, `sweeps.csv`, `metrics.csv` | The 120 decks with the new hands, and what each measure would choose |
| `rules.csv`, `rule_search.csv`, `bottoming.csv` | The mulligan rules, and the orders for the bottom |
| `hands.csv`, `attempts.csv` | What each opening hand is worth |
| `cards.csv`, `marginal.csv`, `real_deck.csv` | What each card of the deck adds, and the change card by card |
| `lands.csv`, `colours.csv`, `mana.csv` | What each land adds, and what the colours and the lands that enter tapped cost |
| `ramp.csv`, `draw.csv`, `no_draw.csv`, `answers.csv` | Other numbers of ramp pieces and draw cards, and how often there is an answer in hand |
| `plan_only.csv`, `validation.csv` | The search for plan success alone, and the comparison with the simulator of the first tests |

Open it with `jupyter lab`, from the main folder. It takes a quarter of an hour with 8 cores, and less when it is repeated, because the averages are kept in the cache.

# Test 7.5. How much does the deck draw, and which cards do it?

*Step 7, the cards that matter on turns 5 to 7. It supports the step, and the deck has not changed. All the tests are in [their index](../README.md).*

**Question.** On 1 January 2027 the owner asked how to measure what the deck draws in general. [Test 4.1](../4.1_draw_ranking/README.md) compares the draw cards of turn 1, and the plan ends on turn 4, so until now Rhystic Study, Toski, Bearer of Secrets and the other cards that draw later did nothing in the simulator. The games are decided on turn 6 or 7. How many cards does the deck draw until then, which cards draw them, and how often is it not enough?

**Three measures,** from the same games:

| Measure | What it counts |
| --- | --- |
| **Extra cards,** the main one | The cards that are drawn besides the one of each turn. The card that is spent only to draw is subtracted, and so are the ones that are discarded with more than seven in hand. Ponder counts 0, and Toski with four hits 3. A Bomb that also draws is not a card spent |
| **Games out of gas** | The games where turn 5, 6 or 7 ends with four or more mana left, and no card to cast in hand. Lands, ramp pieces and answers are not cards to cast, and the mana of the answers in hand is not counted as left |
| **Cards seen** | With scry and Ponder. From them comes how often a counterspell or a finisher has arrived |

**Test.** Revision 2 plays 1 million games until turn 7, with the mulligan rule of [Test 8.4](../8.4_mulligan_rule/README.md). They are the games of the other tests, and now the cards that draw do what their text says. Most of them draw because of creatures, so the Bombs also leave their tokens, and give the mana that they say.

- **The player** follows the plan until turn 4, and casts a draw card only with the mana that is left. From turn 5 on, each turn spends as much mana as it can. A card that draws on every turn goes before a Bomb if both spend the same. The answers wait in hand.
- **The rivals are assumptions,** because the simulator has none. Rhystic Study gives one card in each round, half of the attackers get through, and nothing is destroyed. The last table changes them.
- **All the versions** play with the same shuffles.

**Result.** The last two columns are the same deck if only the five draw cards of 0 and 1 mana drew:

| By the end of the turn | Turn 6 | Turn 7 | Turn 6, only the five | Turn 7, only the five |
| --- | ---: | ---: | ---: | ---: |
| **Extra cards, mean** | **1.6** | **3.0** | 0.0 | 0.0 |
| Games without extra cards (%) | 50 | 35 | 100 | 100 |
| Games with three or more (%) | 30 | 48 | 0 | 0 |
| **Out of gas on that turn (%)** | **10** | **20** | 18 | 38 |
| Cards seen, median | 16 | 19 | 13 | 14 |
| A counterspell has come (%) | 54 | 65 | 45 | 49 |
| A finisher has come (%) | 74 | 81 | 68 | 72 |

The deck runs out of gas on turn 5, 6 or 7 in 22.5% of the games, and in 40.6% if only the five cards drew. The plan does not change: 87.0%. The error is 0.01 extra cards and 0.05 points.

**Which cards draw.** What a card adds is what the deck loses if the card does all the rest but does not draw (`cards.csv`):

| Card | Cast by turn 7 (%) | Cards that it draws if it is cast, median | Extra cards that it adds | Games out of gas that it saves (points) |
| --- | ---: | ---: | ---: | ---: |
| Garruk, Curse Breaker | 14 | 8 | 0.61 | 2.6 |
| Toski, Bearer of Secrets | 17 | 9 | 0.41 | 2.1 |
| Sicarian Infiltrator | 15 | 3 | 0.37 | 0.9 |
| Ohran Frostfang | 16 | 9 | 0.36 | 1.8 |
| Season of Weaving | 7 | 5 | 0.27 | 1.3 |
| Garruk, Primal Hunter | 7 | 5 | 0.22 | 1.4 |
| Fountainport | land | | 0.10 | 1.7 |
| Multiple Choice | 17 | 1 | 0.10 | 0.4 |
| Idol of Oblivion | 18 | 2 | 0.07 | 0.9 |
| Vivien, Monsters' Advocate | 15 | 0 | 0.03 | 0.3 |
| Waterlogged Grove | land | | 0.02 | 1.4 |
| Rhystic Study | 18 | 1 | −0.01 | 0.7 |

**How many of them are cast.** The ten that are not lands, by turn 7 (`groups.csv`):

| Draw cards cast | Share of the games (%) | Extra cards, mean | Without extra cards (%) | Out of gas (%) |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 26 | 0.1 | 91 | 43 |
| 1 | 31 | 2.3 | 28 | 24 |
| 2 | 23 | 4.5 | 7 | 12 |
| 3 | 13 | 6.0 | 2 | 6 |
| 4 or more | 7 | 7.4 | 0 | 4 |

The size of the opening hand matters less. 21% of the games with seven cards run out of gas, and 31% of the ones with five.

**With another card.** The new draw card takes the place of Ezuri's Predation, and the second one that of Combine Chrysalis. They are examples of cards that do not draw, and not a proposal. In the last rows, a second Counterspell takes the place of a draw card:

| Change | Extra cards | Out of gas (%) | A counterspell by turn 6 / 7 (%) |
| --- | ---: | ---: | ---: |
| **None** | **3.01** | **22.5** | **54 / 65** |
| One more card like Toski, or like Ohran Frostfang | 3.32, 3.28 | 21.0 | 55 / 67 |
| One more like Garruk, Primal Hunter, or like Season of Weaving | 3.23 | 21.7, 21.5 | 55 / 66 |
| One more like Idol of Oblivion | 3.11 | 22.8 | 55 / 66 |
| One more like Rhystic Study | 3.01 | 22.9 | 54 / 65 |
| Two more, like Toski and like Ohran Frostfang | 3.47 | 18.6 | 56 / 69 |
| A counterspell for Rhystic Study | 3.02 | 23.2 | 61 / 71 |
| A counterspell for Idol of Oblivion | 2.92 | 23.3 | 60 / 70 |
| A counterspell for Season of Weaving, or for Garruk, Primal Hunter | 2.80, 2.79 | 24.6, 24.5 | 60 / 70 |
| A counterspell for Ohran Frostfang, or for Toski | 2.68, 2.63 | 25.3 | 60 / 68, 59 / 68 |

**With other assumptions:**

| Assumption | Extra cards | Out of gas (%) |
| --- | ---: | ---: |
| **Rhystic Study gives one card in each round, half of the attackers get through, and nothing is destroyed** | **3.01** | **22.5** |
| Rhystic Study gives a card every two rounds / two in each round / three | 2.94 / 3.14 / 3.24 | 22.8 / 22.0 / 21.6 |
| A quarter of the attackers get through / three quarters | 2.76 / 3.09 | 23.0 / 22.3 |
| The rivals block six attackers in each turn | 2.70 | 23.2 |
| Each creature and each draw card lasts another round 90% of the times / 80% | 2.69 / 2.37 | 22.7 / 22.6 |
| From turn 5 on, Bombs always go first / draw cards always go first | 2.92 / 2.95 | 23.4 / 22.0 |
| From turn 5 on, the mana of a counterspell in hand is not spent | 2.56 | 18.6 |
| The Bombs give no mana | 2.35 | 8.1 |

**Conclusion**

- **The deck draws three extra cards by turn 7, but not in every game.** One game in three has none. In 22.5% of the games the draw is not enough, because the deck runs out of gas. Without these cards it would be 40.6%, and a counterspell would come by turn 7 in 49% of the games instead of 65%.
- **The draw comes from the creatures.** Garruk, Curse Breaker, Toski, Sicarian Infiltrator and Ohran Frostfang add the most, and they draw when creatures enter or attack.
- **Rhystic Study adds nothing by turn 7.** Until turn 4 the mana goes to the plan, so it is cast on turn 6 on average, and it draws the card that it costs. With two cards in each round it would add 0.1, and with three, 0.2. It also makes the rivals pay, and that is not measured.
- **What decides is how many draw cards are cast.** In 26% of the games there is none, and 43% of those run out of gas. Each one that is cast adds about two cards and cuts that by half.
- **One more card like Toski** adds 0.3 cards, and saves 1.5 points of the games out of gas. Two more save 3.9, and then the deck would have eight cards that draw more than once, as [RL-DRAW-6](../../Knowledge_library/videos/rebell-lily-card-draw.md) asks. Today it has six: Rhystic Study, Idol of Oblivion, Toski, Ohran Frostfang and the two Garruks.
- **If a counterspell needs a place,** Rhystic Study and Idol of Oblivion are the draw cards that cost least. The deck loses 0.1 extra cards or less, and the plan stays the same.

**Limits.** Nobody blocks on purpose, removes a creature or wipes the board, so the boards are large, with 14 creatures on turn 6 in the median game. That helps Toski and Ohran Frostfang, and the table of assumptions says how much. No source was found that counts the cards that Rhystic Study draws. In [playgroup.gg](https://playgroup.gg/cards/rhystic-study), 71% of the ones that are cast are still in play at the end of the game. After turn 7, it and Idol of Oblivion would go on drawing, and that is not counted. The games out of gas depend most on the mana that the Bombs give, so they are better to compare two lists than as a number on their own. What uses mana without a card, such as Combine Chrysalis or the flashback of Multiversal Recruitment, is not something to cast here. Season of Weaving always draws five, and Three Steps Ahead always waits as a counterspell.

Run it with `python tests/7.5_card_draw/run.py` (about 8 minutes). `results.csv` has all the versions, also with 6, 7 and 8 counterspells. Its column `with cards left` says 68.4% for the deck, and Test 8.4 says 67.1%, because the cards that are drawn until turn 4 count here too. `check.py` has two checks. The 100,000 games are those of Test 5.1, one by one, if the new cards do nothing. And a second program, which has each creature apart and was written from the text of the cards, draws the same cards in 2,000 games.

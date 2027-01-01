# Test 7.5. How much does the deck draw, and which cards do it?

*Step 7, the cards that matter on turns 5 to 7. It supports the step, and after it a counterspell took the place of Idol of Oblivion. All the tests are in [their index](../README.md).*

**Question.** On 1 January 2027 the owner asked how to measure what the deck draws in general. [Test 4.1](../4.1_draw_ranking/README.md) compares the draw cards of turn 1, and the plan ends on turn 4, so until now Rhystic Study, Toski, Bearer of Secrets and the other cards that draw later did nothing in the simulator. The games are decided on turn 6 or 7. How many cards does the deck draw until then, which cards draw them, and how often is it not enough?

**Three measures,** from the same games:

| Measure | What it counts |
| --- | --- |
| **Extra cards,** the main one | The cards that are drawn besides the one of each turn. The card that is spent only to draw is subtracted, and so are the ones that are discarded with more than seven in hand. Ponder counts 0, and Toski with four hits 3. A Bomb that also draws is not a card spent |
| **Games out of gas** | The games where turn 5, 6 or 7 ends with four or more mana left, and no card to cast in hand. Lands, ramp pieces and answers are not cards to cast, and the mana of the answers in hand is not counted as left |
| **Cards seen** | With scry and Ponder. From them comes how often a counterspell or a finisher has arrived |

**Test.** Revision 2, with Idol of Oblivion and Fertile Ground still in it, plays 1 million games until turn 7, with the mulligan rule of [Test 8.4](../8.4_mulligan_rule/README.md). They are the games of the other tests, and now the cards that draw do what their text says. Most of them draw because of creatures, so the Bombs also leave their tokens, and give the mana that they say.

- **The player** follows the plan until turn 4, and casts a draw card only with the mana that is left. From turn 5 on, each turn spends as much mana as it can. A card that draws on every turn goes before a Bomb if both spend the same. The answers wait in hand.
- **The rivals are assumptions,** because the simulator has none. Rhystic Study gives one card in each round, half of the attackers get through, and nothing is destroyed. The last table changes them.
- **All the versions** play with the same shuffles.

**Result**

| By the end of the turn | Turn 6 | Turn 7 |
| --- | ---: | ---: |
| **Extra cards, mean** | **1.6** | **3.1** |
| Games without extra cards (%) | 50 | 35 |
| Games with three or more (%) | 30 | 48 |
| **Out of gas on that turn (%)** | **10** | **20** |
| Cards seen, median | 16 | 19 |
| A counterspell has come (%) | 54 | 65 |
| A finisher has come (%) | 74 | 81 |

The deck runs out of gas on turn 5, 6 or 7 in 23.1% of the games. The plan does not change: 87.0%. The error is 0.01 extra cards and 0.05 points.

**Which group of cards does it.** The deck has five draw cards of 0 and 1 mana: Gitaxian Probe, Ponder, Portent, Preordain and Serum Visions. In each row only some cards draw:

| The cards that draw | Extra cards by turn 7 | Out of gas (%) | A counterspell by turn 6 / 7 (%) | Plan (%) |
| --- | ---: | ---: | ---: | ---: |
| **All of them: the deck** | **3.1** | **23.1** | **54 / 65** | **87.0** |
| All but the five of 0 and 1 mana | 2.8 | 26.2 | 52 / 62 | 83.8 |
| Only the five of 0 and 1 mana | 0.0 | 41.1 | 45 / 49 | 87.0 |
| None | 0.0 | 43.2 | 43 / 46 | 83.7 |

The five are there for the plan, and add 3.2 points to it. A counterspell comes more often because of the other cards, which add 9 points by turn 6 and 16 by turn 7. The five add about 3 in both. In the rows without them, five cards that do nothing take their places.

**Which cards draw.** What a card adds is what the deck loses if the card does all the rest but does not draw (`cards.csv`):

| Card | Cast by turn 7 (%) | Cards that it draws if it is cast, median | Extra cards that it adds | Games out of gas that it saves (points) |
| --- | ---: | ---: | ---: | ---: |
| Garruk, Curse Breaker | 15 | 8 | 0.62 | 2.6 |
| Toski, Bearer of Secrets | 17 | 9 | 0.41 | 2.1 |
| Sicarian Infiltrator | 15 | 3 | 0.38 | 0.9 |
| Ohran Frostfang | 17 | 9 | 0.36 | 1.9 |
| Season of Weaving | 7 | 5 | 0.27 | 1.2 |
| Garruk, Primal Hunter | 7 | 5 | 0.23 | 1.4 |
| Fountainport | land |  | 0.11 | 1.7 |
| Multiple Choice | 17 | 1 | 0.10 | 0.4 |
| Idol of Oblivion | 18 | 2 | 0.07 | 0.9 |
| Vivien, Monsters' Advocate | 15 | 0 | 0.03 | 0.3 |
| Waterlogged Grove | land |  | 0.02 | 1.3 |
| Rhystic Study | 18 | 1 | −0.01 | 0.7 |

**How many of them are cast.** The ten that are not lands, by turn 7 (`groups.csv`):

| Draw cards cast | Share of the games (%) | Extra cards, mean | Without extra cards (%) | Out of gas (%) |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 26 | 0.1 | 91 | 44 |
| 1 | 31 | 2.3 | 28 | 25 |
| 2 | 23 | 4.5 | 7 | 12 |
| 3 | 12 | 6.0 | 2 | 6 |
| 4 or more | 7 | 7.9 | 0 | 5 |

The size of the opening hand matters less. 21% of the games with seven cards run out of gas, and 31% of the ones with five.

**With another card.** The new draw card takes the place of Ezuri's Predation, and the second one that of Combine Chrysalis. They are examples of cards that do not draw, and not a proposal. In the last rows, a second Counterspell takes the place of a draw card:

| Change | Extra cards | Out of gas (%) | A counterspell by turn 6 / 7 (%) |
| --- | ---: | ---: | ---: |
| **None** | **3.05** | **23.1** | **54 / 65** |
| One more card like Toski, or like Ohran Frostfang | 3.36, 3.32 | 21.6, 21.5 | 55 / 67 |
| One more like Garruk, Primal Hunter, or like Season of Weaving | 3.27 | 22.3, 22.1 | 55 / 66 |
| One more like Idol of Oblivion | 3.15 | 23.4 | 55 / 66 |
| One more like Rhystic Study | 3.05 | 23.5 | 54 / 65 |
| Two more, like Toski and like Ohran Frostfang | 3.51 | 19.1 | 56 / 69 |
| A counterspell for Rhystic Study | 3.06 | 23.9 | 61 / 71 |
| A counterspell for Idol of Oblivion | 2.96 | 23.9 | 60 / 70 |
| A counterspell for Season of Weaving, or for Garruk, Primal Hunter | 2.83 | 25.2, 25.1 | 60 / 70 |
| A counterspell for Ohran Frostfang, or for Toski | 2.72, 2.67 | 26.0 | 60 / 69, 60 / 68 |

**In the place of Idol of Oblivion.** The owner asked if another draw card of 0 or 1 mana would do more than Idol of Oblivion. The 23 cards of Test 4.1 that are not in the deck take its place, one by one. These are the nine best ones for the plan, and Brainstorm, which the owner values to find answers:

| In the place of Idol of Oblivion | Plan (%) | Extra cards | Out of gas (%) | A counterspell by turn 6 / 7 (%) |
| --- | ---: | ---: | ---: | ---: |
| **Idol of Oblivion** | **87.00** | **3.05** | **23.1** | **54 / 65** |
| Abundant Harvest | 87.55 | 3.02 | 23.7 | 54 / 65 |
| Elven Farsight | 87.50 | 2.91 | 24.0 | 54 / 64 |
| Mishra's Bauble or Urza's Bauble | 87.37 to 87.38 | 3.01 | 24.1 to 24.2 | 54 / 65 |
| Commune with Beavers or Oath of Nissa | 87.37 | 2.93 to 2.94 | 24.1 to 24.2 | 54 / 64 |
| Sleight of Hand, Opt or Consider | 87.34 to 87.35 | 3.01 | 23.8 | 54 / 65 |
| Brainstorm | 87.28 | 3.01 | 23.6 | 54 / 65 |
| A second Counterspell | 87.00 | 2.96 | 23.9 | 60 / 70 |

Abundant Harvest draws as much as Idol of Oblivion by turn 7, and adds 0.56 points to the plan. In one million of the games of Test 8.4, the plan goes from 86.97 to 87.53, and with cards left from 67.19 to 67.30. But a counterspell does not come more often. It does not either if, from turn 5 on, the cheap draw cards only look for a counterspell when there is none in hand: 55 / 66 with either of them.

**What the owner changed.** On the same day the owner put Fierce Guardianship in the place of Idol of Oblivion, and Arcane Denial in that of Fertile Ground. The rest of this page has the list before the two changes:

| The deck | Plan (%) | Extra cards | Out of gas (%) | A counterspell by turn 6 / 7 (%) |
| --- | ---: | ---: | ---: | ---: |
| Before the changes | 87.00 | 3.05 | 23.1 | 54 / 65 |
| Fierce Guardianship for Idol of Oblivion | 87.00 | 2.96 | 24.5 | 60 / 70 |
| **And Arcane Denial for Fertile Ground** | **86.00** | **2.92** | **24.3** | **65 / 75** |

With the two, a counterspell comes by turn 6 in 11 more games of every 100. The plan loses one point, because there is one ramp piece less. Fierce Guardianship is free with the commander in play, so its mana counts as left.

**With other assumptions:**

| Assumption | Extra cards | Out of gas (%) |
| --- | ---: | ---: |
| **Rhystic Study gives one card in each round, half of the attackers get through, and nothing is destroyed** | **3.05** | **23.1** |
| Rhystic Study gives a card every two rounds / two in each round / three | 2.98 / 3.18 / 3.28 | 23.4 / 22.6 / 22.2 |
| A quarter of the attackers get through / three quarters | 2.80 / 3.13 | 23.6 / 22.9 |
| The rivals block six attackers in each turn | 2.73 | 23.8 |
| Each creature and each draw card lasts another round 90% of the times / 80% | 2.72 / 2.40 | 23.2 / 23.1 |
| From turn 5 on, Bombs always go first / draw cards always go first | 2.98 / 2.97 | 24.1 / 22.5 |
| From turn 5 on, the mana of a counterspell in hand is not spent | 2.59 | 19.0 |
| The Bombs give no mana | 2.35 | 8.1 |

**Conclusion**

- **The deck draws three extra cards by turn 7, but not in every game.** One game in three has none. In 23.1% of the games the draw is not enough, because the deck runs out of gas. If only the five cheap cards drew, it would be 41.1%, and a counterspell would come by turn 7 in 49% of the games instead of 65%.
- **The draw comes from the creatures.** Garruk, Curse Breaker, Toski, Sicarian Infiltrator and Ohran Frostfang add the most, and they draw when creatures enter or attack.
- **Rhystic Study adds no cards by turn 7, and it stays.** Until turn 4 the mana goes to the plan, so it is cast on turn 6 on average, and it draws the card that it costs. With two cards in each round it would add 0.1, and with three, 0.2. The owner keeps it: its value is in the mana that the rivals spend so that it does not draw, and in the plays that they do not make. The simulator has neither.
- **What decides is how many draw cards are cast.** In 26% of the games there is none, and 44% of those run out of gas. Each one that is cast adds about two cards and cuts that by half.
- **One more card like Toski** adds 0.3 cards, and saves 1.5 points of the games out of gas. Two more save 4.0, and then the deck would have eight cards that draw more than once, as [RL-DRAW-6](../../Knowledge_library/videos/rebell-lily-card-draw.md) asks. The list of this test has six: Rhystic Study, Idol of Oblivion, Toski, Ohran Frostfang and the two Garruks. Without Idol of Oblivion it has five.
- **After Rhystic Study, Idol of Oblivion is the draw card that costs least to take out.** A counterspell in its place comes in 6 more games of every 100 by turn 6, the plan stays the same, and the deck loses 0.1 extra cards. Abundant Harvest in its place adds 0.56 points to the plan, and the counterspells come as often as with it. The owner chose a counterspell, Fierce Guardianship.

**Limits.** Nobody blocks on purpose, removes a creature or wipes the board, so the boards are large, with 14 creatures on turn 6 in the median game. That helps Toski and Ohran Frostfang, and the table of assumptions says how much. No source was found that counts the cards that Rhystic Study draws. In [playgroup.gg](https://playgroup.gg/cards/rhystic-study), 71% of the ones that are cast are still in play at the end of the game. After turn 7, it and Idol of Oblivion would go on drawing, and that is not counted. The games out of gas depend most on the mana that the Bombs give, so they are better to compare two lists than as a number on their own. What uses mana without a card, such as Combine Chrysalis or the flashback of Multiversal Recruitment, is not something to cast here. Season of Weaving always draws five, and Three Steps Ahead always waits as a counterspell.

Run it with `python tests/7.5_card_draw/run.py` (about 11 minutes). `results.csv` has all the versions, also with 6, 7 and 8 counterspells. Its column `with cards left` says 68.4% for the deck, and Test 8.4 says 67.1%, because the cards that are drawn until turn 4 count here too. `check.py` has two checks. The 100,000 games are those of Test 5.1, one by one, if the new cards do nothing. And a second program, which has each creature apart and was written from the text of the cards, draws the same cards in 2,000 games. In 500 of them, the cheap draw cards look for a counterspell.

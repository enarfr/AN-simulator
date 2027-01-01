# Test 8.4. Which hands should the final list keep?

*Step 8, revision 2 of the deck. It decides the mulligan rule, which the owner chose on 31 December 2026. The manuals still describe the rule before it, and all the tests are in [their index](../README.md).*

**Question.** The mulligan rule was found for the deck before the revisions, in [Test 2.1](../2.1_deck_optimization/README.md). Only its hands of six cards have changed since then. That deck had 36 lands, 15 ramp pieces and 17 Bombs. Revision 2 had 38, 13 and 23 on 31 December, and this is the list of the test. Which hands should it keep, and which cards should go to the bottom?

**The new rule.** It counts *mana cards*, which are lands and ramp pieces. *Three mana cards* means three or more, with at least one of each. If there is only one land, one of the ramp pieces has to cost one mana: Sol Ring, Birds of Paradise or Wild Growth.

| Cards | The hand stays with... | The rule before |
| --- | --- | --- |
| 7, both times | Three mana cards, a land that makes green, and a Bomb or a draw card | 2 or more lands, a ramp piece and a Bomb. Or 3 or 4 lands and exactly 1 ramp piece |
| 6 | Three mana cards | 2 or more lands and a ramp piece |
| 5 | Three mana cards. Or two, with at least a land, if there are a Bomb and a draw card | 2 or more lands, or 1 land and a ramp piece |
| 4 | Any hand | Any hand |

After a mulligan, some cards are set aside, and the ones that go to the bottom come from the rest:

| | The new rule | The rule before |
| --- | --- | --- |
| Set aside, with 6 and 5 cards | Up to 3 lands, 1 ramp piece and 1 Bomb. With a single land, 2 ramp pieces, and with none, 3 | Up to 3 lands, 1 ramp piece and 1 Bomb |
| Set aside, with 4 cards | 2 lands, 1 ramp piece and 1 Bomb. With a single land or none, the same as above | The same as with 6 and 5 |
| Order to the bottom | Ramp pieces, lands, Others, Bombs, draw cards | Ramp pieces, lands, Others, draw cards, Bombs |
| Which ramp piece and which Bomb stay | The cheapest ones | Any of them |

- **Draw cards** are the five of 0 or 1 mana: Gitaxian Probe, Ponder, Portent, Preordain and Serum Visions. The other cards that draw, such as Rhystic Study, are Others here.
- **Lands that make green** are all but the Islands, Sink into Stupor and Fountainport. Tangled Florahedron can be the land or the ramp piece, whichever the hand needs.
- **The cheapest ramp piece** is Sol Ring, and then the other ones of one mana. An X spell that can be cast for 4 mana is cheaper than a Bomb of 5.

**Test.** Only the mulligan changes. All the versions play the same 2 million games, those of [Test 8.1](../8.1_deck_changes/README.md), and the two rules play them again with three other shuffles. The rule comes from a search outside this repository, which played each kind of hand many times to know what it is worth if it stays, after each way of putting cards back. This test measures the rule, and what each of its changes adds.

**Result.** *Plan success* is the commander and a Bomb in play by turn 4. *With cards left* also asks for three or more useful cards in hand:

| | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 | Cards in the opening hand | Hands of 4 cards |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| The rule before | 84.5 | 67.0 | 88.9 | 94.6 | 84.7 | 6.52 | 1.0 |
| **The new rule** | **87.0** | **67.1** | **90.8** | **95.5** | **85.6** | **6.49** | **5.2** |

With the four shuffles, 8 million games in all, the plan gains 2.43 points, and success with cards left 0.19. The error is 0.01.

**What each change adds.** The new rule was also played without each of its changes. The difference is what the change adds:

| Change | Plan success | With cards left |
| --- | ---: | ---: |
| With 5 cards, hands without ramp go back, unless there are a Bomb and a draw card | +0.97 | −0.29 |
| With 7 cards, a land has to make green | +0.66 | −0.03 |
| With 4 cards, the ramp piece stays, and not a third land | +0.43 | +0.17 |
| With 7 cards, hands without a Bomb or a draw card go back | +0.42 | −0.33 |
| The cheapest ramp piece and the cheapest Bomb stay | +0.25 | +0.06 |
| Draw cards are the last ones to go to the bottom | +0.18 | +0.11 |
| With a single land, two ramp pieces are set aside | +0.11 | +0.19 |
| One land and two ramp pieces are enough, if one of them costs one mana | +0.07 | +0.88 |
| With 5 cards, a Bomb and a draw card make up for the third mana card | −0.01 | +0.30 |

The error is 0.01 points or less. The rows do not add up to the whole gain, because each change was measured with all the others in place.

**What a hand is worth.** Here the hand stays, or goes back, whatever the rule says. What comes later follows the new rule. *How often* is out of all the first hands of seven cards, or out of the hands of five after the bottom. The two numbers of each result are plan success and with cards left:

| Cards | Hand | How often | If it stays | With another mulligan | Before | Now |
| ---: | --- | ---: | ---: | ---: | --- | --- |
| 7 | 3 lands, 1 ramp piece and a Bomb | 11.4 | 98.0 / 90.7 | 83.6 / 59.2 | stays | stays |
| 7 | 2 lands, 1 ramp piece of 2 mana and a Bomb, without a draw card | 5.7 | 76.5 / 76.4 | 83.6 / 59.2 | stays | stays |
| 7 | 3 or 4 lands, 1 ramp piece and a draw card, without a Bomb | 1.6 | 85.8 / 71.8 | 83.6 / 59.2 | stays | stays |
| 7 | 1 land, 2 ramp pieces, one of them of 1 mana, and a Bomb | 1.1 | 79.8 / 77.5 | 83.6 / 59.2 | goes back | stays |
| 7 | 3 or 4 lands and 1 ramp piece, without a Bomb or a draw card | 2.3 | 69.8 / 63.9 | 83.6 / 59.2 | stays | goes back |
| 7 | 2 lands that do not make green, a ramp piece and a Bomb | 1.1 | 61.6 / 57.1 | 83.6 / 59.2 | stays | goes back |
| 7 | 3 lands and a Bomb, without ramp | 10.3 | 35.8 / 35.1 | 83.6 / 59.2 | goes back | goes back |
| 5 | 3 lands, 1 ramp piece and a Bomb | 22.3 | 96.9 / 31.4 | 50.0 / 9.0 | stays | stays |
| 5 | 3 lands, a Bomb and a draw card, without ramp | 5.6 | 50.6 / 20.9 | 50.0 / 9.0 | stays | stays |
| 5 | 3 lands and a Bomb, without ramp or a draw card | 14.2 | 27.8 / 14.8 | 50.0 / 9.0 | stays | goes back |

In all of them, the new rule does what gives the higher mean of the two numbers.

**The two versions that the owner did not choose.** One is easier on the hands of five cards, and the other is harder on the first hand of seven:

| | Plan success | With cards left | Hands of 4 cards |
| --- | ---: | ---: | ---: |
| **The new rule** | 86.97 | 67.14 | 5.2 |
| With 5 cards, as before: two lands, or a land and a ramp piece | 86.00 | 67.43 | 1.0 |
| With 2 lands, the first hand of 7 also needs a draw card or a ramp piece of one mana | 87.53 | 65.98 | 5.9 |

**The basics.** [Test 8.3](../8.3_basic_lands/README.md) chose 12 Forests and 8 Islands with the rule before. These are the splits around it, with the new one:

| Forests | Islands | Plan success | With cards left | {U}{U} on turn 5 |
| ---: | ---: | ---: | ---: | ---: |
| 9 | 11 | 86.82 | 66.56 | 95.6 |
| 10 | 10 | 86.94 | 66.82 | 94.7 |
| 11 | 9 | 86.98 | 67.01 | 93.6 |
| **12** | **8** | **86.97** | **67.14** | **92.4** |
| 13 | 7 | 86.89 | 67.23 | 91.1 |

On 1 January 2027 two counterspells came in, Arcane Denial for Fertile Ground and Fierce Guardianship for Idol of Oblivion. These are the splits with that list:

| Forests | Islands | Plan success | With cards left | {U}{U} on turn 5 |
| ---: | ---: | ---: | ---: | ---: |
| 8 | 12 | 85.62 | 66.03 | 95.9 |
| 9 | 11 | 85.80 | 66.35 | 95.1 |
| 10 | 10 | 85.93 | 66.61 | 94.1 |
| 11 | 9 | 85.97 | 66.80 | 93.0 |
| **12** | **8** | **85.95** | **66.93** | **91.7** |
| 13 | 7 | 85.87 | 67.00 | 90.2 |

**Other lists.** The rule was searched for the list of 31 December. A later one and two earlier ones play the same games, with plan success and with cards left:

| | The rule before | The new rule |
| --- | ---: | ---: |
| Revision 2 on 1 January 2027, with 12 ramp pieces and two more counterspells | 83.3 / 66.7 | 86.0 / 66.9 |
| Revision 2 on 31 December, the list of this test | 84.5 / 67.0 | 87.0 / 67.1 |
| Revision 2 on 30 December, with 39 lands | 84.8 / 66.1 | 87.6 / 66.3 |
| The deck before the revisions | 64.9 / 48.9 | 67.2 / 48.7 |

**Conclusion**

- **The plan works in 87.0% of the games instead of 84.5%, and no card changes.** That is one more game in 41. Success with cards left is almost the same.
- **The commander arrives more often.** It is in play on turn 3 in 90.8% of the games, instead of 88.9%.
- **A small hand needs ramp.** This change adds the most. Five cards with three lands and a Bomb, without ramp or a draw card, do the plan in 27.8% of the games, and a hand of four in 50.0%. So 5.2% of the games start with four cards, instead of 1.0%. This only helps on turn 4: by turn 5 the plan is done in 95.5% of the games with the change, and in 95.6% without it.
- **A hand of seven needs green.** It adds 0.7 points, and it was the first of the [open questions](../../manuals/revision-2-changes.md#the-next-decisions) of revision 2.
- **One land can be enough.** With two ramp pieces, one of them of one mana, the plan is the same, and there are cards left in 0.9 more games of every 100.
- **The opening hand has almost the same cards,** 6.49 on average instead of 6.52. There are more hands of four, but also hands of seven with one land that went back before.
- **The basics matter even less than before.** Between 10 and 13 Forests, the plan moves less than 0.1 points. Each Forest less gives about a point of {U}{U} on turn 5, and takes away between 0.1 and 0.3 with cards left. The owner's rule of Test 8.3, where less than 0.2 points is a tie and blue mana breaks it, would now choose 9 and 11. The list was already decided, so it keeps 12 and 8. With the list of 1 January it would choose the same, and there are seven counterspells to pay for, so the basics are one of the [open questions](../../manuals/revision-2-changes.md#the-next-decisions) again.
- **It is not a rule only for this list.** It gives 2.7 points of plan success to the list of 1 January, 2.8 to the one of 30 December, and 2.3 to the deck before the revisions. Their success with cards left moves 0.2 points.
- **There is not much left to gain.** In the search, the best rule that looks at the same things gave 87.3% and 67.5%, and a mulligan that weighs every single card, 88.4% and 68.1%.

**Limits.** There are no opponents, and the games of the plan end on turn 6. All the Others are the same for the simulator, so it puts a counterspell on the bottom before a Bomb. The rule does not look at blue mana. The other tests, and the manuals, use the rule before, so their figures are not the ones of this rule.

Run it with `python tests/8.4_mulligan_rule/run.py` (about 9 minutes on 4 cores). Add `check`, `rules`, `changes`, `variants`, `basics`, `lists` or `hands` to run only that part. `check` decides 50,000 hands again with the rule written from its words, card by card, and `hands` writes `hands.csv`. The rule is in [mulligan.py](mulligan.py), to use it in other tests.

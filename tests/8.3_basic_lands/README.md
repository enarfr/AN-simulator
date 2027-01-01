# Test 8.3. How many Forests, and how many Islands?

*Step 8, revision 2 of the deck. It decides the basics. What it changes is in [From revision 1 to revision 2](../../manuals/revision-2-changes.md), and all the tests are in [their index](../README.md).*

**Question.** On 31 December 2026 the owner put Overlord of the Hauntwoods in the place of an Island, so revision 2 has 38 lands. 20 of them are basics, 11 Forests and 9 Islands. The number of lands is decided, and so are the other 18. What are the best numbers of Forests and Islands, if every spell is paid with its real cost, colours included?

**Test.** The 21 ways of splitting the 20 basics. Each version has one Forest more and one Island fewer than the one before, and nothing else changes. All of them play the same 2 million games, those of [Test 8.1](../8.1_deck_changes/README.md). Then the best ones play them again with three other shuffles.

- **Costs.** The commander, the Bombs, the ramp and the draw cards of one mana need the coloured mana that is printed on them. The X of a cost can be paid with any mana. Overlord of the Hauntwoods is a Bomb of {3}{G}{G}, and it is never cast with impending.
- **Lands.** The other 18 follow their own rules ([Test 3.1](../3.1_color_sources/README.md)). The ramp that searches brings the colour that is missing.
- **Mulligan.** It is the rule that revision 2 had then, which does not look at colours. The owner has chosen another one since, and [Test 8.4](../8.4_mulligan_rule/README.md) plays some of these splits with it, also with the two counterspells that came in on 1 January 2027.
- **Counterspells.** The plan does not need them, so it does not see that they need blue. The program measures that apart: how often each of the five counterspells that the deck had then could be paid on turn 5, if all the blue mana of the turn were kept for it. An Offer You Can't Refuse, Mana Leak and Negate need one blue mana, and Counterspell and Three Steps Ahead need two. The last column of the tables is the mean of the five.

**The owner's rule.** Plan success decides. If several splits are less than 0.2 points apart, the best one is the one that can pay for a counterspell most often.

**Result.** *Plan success* is the commander and a Bomb in play by turn 4. *With cards left* also asks for three or more useful cards in hand:

| Forests | Islands | Plan success | With cards left | No commander on turn 3 | {U}{U} on turn 5 | Counterspells that can be paid |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 20 | 72.14 | 56.42 | 23.4 | 99.5 | 99.8 |
| 1 | 19 | 76.25 | 59.78 | 19.4 | 99.4 | 99.7 |
| 2 | 18 | 77.95 | 61.19 | 17.7 | 99.2 | 99.7 |
| 3 | 17 | 79.25 | 62.30 | 16.4 | 99.0 | 99.6 |
| 4 | 16 | 80.38 | 63.26 | 15.3 | 98.7 | 99.4 |
| 5 | 15 | 81.33 | 64.08 | 14.3 | 98.4 | 99.3 |
| 6 | 14 | 82.13 | 64.78 | 13.5 | 97.9 | 99.1 |
| 7 | 13 | 82.80 | 65.37 | 12.8 | 97.4 | 98.9 |
| 8 | 12 | 83.35 | 65.85 | 12.3 | 96.7 | 98.6 |
| 9 | 11 | 83.79 | 66.25 | 11.8 | 95.9 | 98.2 |
| 10 | 10 | 84.13 | 66.57 | 11.5 | 95.0 | 97.8 |
| 11 | 9 | 84.36 | 66.79 | 11.3 | 94.0 | 97.4 |
| **12** | **8** | **84.52** | **66.95** | **11.1** | **92.8** | **96.8** |
| 13 | 7 | 84.58 | 67.03 | 11.0 | 91.4 | 96.2 |
| 14 | 6 | 84.56 | 67.04 | 11.0 | 89.8 | 95.5 |
| 15 | 5 | 84.45 | 66.98 | 11.1 | 88.0 | 94.7 |
| 16 | 4 | 84.28 | 66.88 | 11.3 | 86.0 | 93.8 |
| 17 | 3 | 84.03 | 66.70 | 11.5 | 83.8 | 92.8 |
| 18 | 2 | 83.69 | 66.47 | 11.8 | 81.3 | 91.6 |
| 19 | 1 | 83.19 | 66.10 | 12.3 | 78.6 | 90.3 |
| 20 | 0 | 79.45 | 62.92 | 16.2 | 73.9 | 87.3 |

The best ones are very close, so these are the same versions with four shuffles, 8 million games in all:

| Forests | Islands | Below the best plan | Counterspells that can be paid |
| ---: | ---: | ---: | ---: |
| 11 | 9 | 0.20 | 97.4 |
| **12** | **8** | 0.06 | 96.8 |
| 13 | 7 | 0.00 | 96.2 |
| 14 | 6 | 0.02 | 95.5 |
| 15 | 5 | 0.12 | 94.7 |
| 16 | 4 | 0.30 | 93.8 |

*11 and 9 played 32 million games, because they are on the limit: 0.202 points below the best plan, with an error of 0.002.*

**If the mulligan looked at green.** With that rule, in 2.2% of the games the hand that is kept has seven cards and no land that makes green, for example two Islands, a ramp piece and a Bomb. With 11 Forests it is 2.8%. If those hands went back too, the deck could do with fewer Forests:

| Forests | Islands | Plan success | With cards left | Below the best plan | {U}{U} on turn 5 | Counterspells that can be paid |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | 12 | 84.47 | 66.11 | 0.42 | 96.6 | 98.5 |
| 9 | 11 | 84.68 | 66.41 | 0.21 | 95.8 | 98.2 |
| **10** | **10** | 84.81 | 66.64 | 0.08 | 94.9 | 97.8 |
| 11 | 9 | 84.88 | 66.81 | 0.01 | 93.9 | 97.3 |
| 12 | 8 | 84.89 | 66.93 | 0.00 | 92.6 | 96.8 |
| 13 | 7 | 84.84 | 66.98 | 0.05 | 91.3 | 96.2 |
| 14 | 6 | 84.74 | 66.98 | 0.15 | 89.7 | 95.5 |
| 15 | 5 | 84.58 | 66.93 | 0.31 | 87.9 | 94.7 |
| 16 | 4 | 84.36 | 66.83 | 0.53 | 85.9 | 93.8 |

**What colours still cost.** If any mana paid for any colour, the plan would work in 86.6% of the games, with the basics that there were. That is 2.1 points more than with 12 Forests and 8 Islands.

**Conclusion**

- **12 Forests and 8 Islands.** 13 and 7 give the highest plan, but 12 and 8 are only 0.06 points below, and they can pay for more counterspells.
- **The basics were already almost right.** The change adds 0.16 points of plan success, about one game in 600, and the same with cards left. 11 and 9 are on the very limit of the tie, so to leave them as they were is almost as good.
- **Between 10 and 16 Forests, the plan hardly moves.** It stays within half a point of the best one. The dual lands and the ramp find the colour that is missing. It only falls a lot at the two ends: 5 points without Islands, and 12 without Forests.
- **What the Forests add is the commander.** It is not in play on turn 3 in 11.1% of the games, instead of 11.3%. The Bombs do not change.
- **Each Island less costs blue mana.** From 11 Forests on, it takes away between 1.2 and 1.8 points of having {U}{U} on turn 5.
- **The mulligan gives more than the basics.** If the hands of seven also need a land that makes green, the plan gains 0.4 points with these same lands. And then the owner's rule would choose 10 Forests and 10 Islands, with 84.8% of plan success and 2.1 points more of {U}{U} on turn 5. So that decision goes before the basics.

**Limits.** There are no opponents, and the games of the plan end on turn 6. When the simulator chooses which land to play or to search, it looks at the commander, the Bombs, the ramp and the draw cards in hand, and not at the counterspells or the other Others. A player who has a counterspell in hand will find blue mana more often than here. The rest of the Others need colours too, and that is not measured. The best non-basic lands have not been searched either.

Run it with `python tests/8.3_basic_lands/run.py` (about 13 minutes on 4 cores). Add `check`, `splits`, `again`, `limit`, `green`, `hands`, `ceiling` or `choice` to run only that part. `hands` counts the hands of seven cards with no land that makes green (`hands.csv`), and `choice` applies the owner's rule to the table.

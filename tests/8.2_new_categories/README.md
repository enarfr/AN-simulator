# Test 8.2. Is there a card that is a land and something more?

*Step 8, the proposed deck. It chooses its two new lands, and looks at what could come next. The whole study is in [Tests and results](../../manuals/test-results.md#82-which-spells-can-also-be-lands), and all the tests are in [their index](../README.md).*

**Question.** After step 7, what fails most is still the commander on turn 3, and the deck needs two lands more ([Test 3.2](../3.2_land_count/README.md)). More lands or more ramp would help, but they empty the hand. Do the spells that have a land on the other face do both things?

**Test.** A *spell-land* is a modal double-faced card with a spell and a land. Only the ones that can enter untapped are here: they pay 3 life for it. In the simulator, a spell-land is played as a land if there is no other land in hand, or if with the others the commander, a Bomb or a ramp piece would have to wait. If not, it stays in hand as a useful card. In the mulligan it counts as a land.

Four of them take the places of four Others, in today's deck and in the one that step 7 of [Test 8.1](../8.1_deck_changes/README.md) leaves, which has 36 lands. They are compared with other cards in the same places. All the versions use the new mulligan rule and play the same 2 million games.

**Result.** *Plan success* is the commander and a Bomb in play by turn 4. *With cards left* also asks for three or more useful cards in hand. *Commander late* is how often it is not in play on turn 3:

| Four Others become... | Today's deck: plan success | With cards left | Commander late | After step 7: plan success | With cards left | Commander late |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| *Nothing changes* | 64.3 | 49.2 | 20.4 | 79.7 | 63.6 | 15.5 |
| **Spell-lands** | 70.3 | 55.5 | 16.5 | 83.1 | 67.8 | 12.9 |
| Basic lands | 70.9 | 50.2 | 15.9 | 83.7 | 61.9 | 12.5 |
| 4-mana Bombs | 71.1 | 54.5 | 20.3 | 82.3 | 65.5 | 15.3 |
| 2-mana ramp pieces | 67.9 | 47.5 | 17.4 | 84.1 | 62.5 | 11.6 |
| One-mana draw cards | 66.9 | 49.7 | 18.8 | 81.9 | 63.4 | 14.1 |

With more or fewer spell-lands in the deck of step 7, half of each colour:

| Spell-lands | Plan success | With cards left |
| ---: | ---: | ---: |
| 0 | 79.7 | 63.6 |
| 1 | 80.8 | 64.9 |
| 2 | 81.5 | 65.9 |
| 3 | 82.5 | 67.0 |
| 4 | 83.1 | 67.8 |
| 5 | 84.0 | 68.8 |
| 6 | 84.6 | 69.5 |

These are the five that the owner has not ruled out, added one after another in place of Others. With the first two, the deck of step 7 has 38 lands and is the one that the study proposes:

| Spell-lands | Today's deck: plan success | With cards left | After step 7: plan success | With cards left |
| --- | ---: | ---: | ---: | ---: |
| *None* | 64.3 | 49.2 | 79.7 | 63.6 |
| Sink into Stupor | 65.7 | 50.8 | 80.5 | 64.6 |
| **The same, and Bridgeworks Battle: the proposed deck** | 67.4 | 52.6 | 81.5 | 65.9 |
| The same, and Disciple of Freyalise | 69.0 | 54.2 | 82.5 | 67.0 |
| The same, and Sea Gate Restoration | 70.3 | 55.5 | 83.1 | 67.8 |
| Turntimber Symbiosis instead of Sea Gate Restoration | 70.5 | 55.7 | 83.4 | 68.0 |
| All five | 71.7 | 57.0 | 84.0 | 68.8 |

**Conclusion**

- **Spell-lands are the best lands to add.** They help the plan almost as much as four basics, and they are the ones that leave the most cards. So the two lands that the proposed deck needs can be Sink into Stupor and Bridgeworks Battle.
- **They repair what the deck lacks.** With four, the commander is late in 12.9% of the games instead of 15.5%.
- **Each one adds between 0.6 and 1.1 points of plan success,** and between 0.7 and 1.3 with cards left, up to the six that were tried.
- **Which ones they are hardly matters for the plan.** The simulator only sees the colour of the land and the cost of the spell.
- **More of them could come next.** They are also spells, so the deck can go beyond 38 lands and still have more cards left. Each one needs another Other to leave.

**The owner's view.** Only the spell-lands that can enter untapped are of interest, and each one belongs to the type of its spell: Sink into Stupor and Bridgeworks Battle are Others, and Disciple of Freyalise and Sea Gate Restoration are Draw. Sink into Stupor is good, and the other three can be useful. Turntimber Symbiosis would only be worth it with enough creatures in the deck. Hydroelectric Specimen is ruled out.

**Limits.** The simulator does not know what the Others that leave were worth, how good the spell of each card is, or what paying 3 life for each spell-land costs in a real game. The mulligan rule was not searched again for these cards.

A pilot with an earlier simulator also tried landcyclers, tutors and free protection. It is in [earlier_versions](../earlier_versions/new_categories/README.md).

Run it with `python tests/8.2_new_categories/run.py` (five minutes).

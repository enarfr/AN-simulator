# Test 8.2. Is there a card that is a land and something more?

*Step 8, revision 2 of the deck. It chooses two of its lands, which come in at step 7, and looks at what could come next. The whole study is in [Tests and results](../../manuals/test-results.md#82-which-spells-can-also-be-lands), and all the tests are in [their index](../README.md).*

**Question.** After step 6, what fails most is still the commander on turn 3, and the deck needs more lands ([Test 3.2](../3.2_land_count/README.md)). More lands or more ramp would help, but they empty the hand. Do the spells that have a land on the other face do both things?

**Test.** A *spell-land* is a modal double-faced card with a spell and a land. Only the ones that can enter untapped are here: they pay 3 life for it. In the simulator, a spell-land is played as a land if there is no other land in hand, or if with the others the commander, a Bomb or a ramp piece would have to wait. If not, it stays in hand as a useful card. In the mulligan it counts as a land.

Four of them take the places of four Others, in today's deck and in the one that step 6 of [Test 8.1](../8.1_deck_changes/README.md) leaves, which has 36 lands. They are compared with other cards in the same places. The last part adds one more to revision 2, which already has two. All the versions use the mulligan rule of the owner and play the same 2 million games.

**Result.** *Plan success* is the commander and a Bomb in play by turn 4. *With cards left* also asks for three or more useful cards in hand. *Commander late* is how often it is not in play on turn 3:

| Four Others become... | Today's deck: plan success | With cards left | Commander late | After step 6: plan success | With cards left | Commander late |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| *Nothing changes* | 64.9 | 48.9 | 19.2 | 81.3 | 63.6 | 13.4 |
| **Spell-lands** | 71.1 | 55.2 | 15.0 | 85.4 | 68.3 | 10.2 |
| Basic lands | 71.8 | 49.9 | 14.4 | 85.7 | 62.1 | 10.0 |
| 4-mana Bombs | 71.9 | 54.3 | 19.1 | 84.1 | 65.6 | 13.2 |
| 2-mana ramp pieces | 68.2 | 47.1 | 16.7 | 84.5 | 61.8 | 10.8 |
| One-mana draw cards | 67.5 | 49.3 | 17.7 | 83.5 | 63.5 | 12.0 |

With more or fewer spell-lands in the deck of step 6, half of each colour:

| Spell-lands | Plan success | With cards left |
| ---: | ---: | ---: |
| 0 | 81.3 | 63.6 |
| 1 | 82.5 | 65.0 |
| 2 | 83.5 | 66.1 |
| 3 | 84.6 | 67.4 |
| 4 | 85.4 | 68.3 |
| 5 | 86.4 | 69.4 |
| 6 | 87.1 | 70.2 |

These are the five that the owner has not ruled out, added one after another in place of Others. With the first two, the deck of step 6 has 38 lands and is the one of step 7:

| Spell-lands | Today's deck: plan success | With cards left | After step 6: plan success | With cards left |
| --- | ---: | ---: | ---: | ---: |
| *None* | 64.9 | 48.9 | 81.3 | 63.6 |
| Sink into Stupor | 66.4 | 50.5 | 82.3 | 64.8 |
| **The same, and Bridgeworks Battle: the deck of step 7** | 68.2 | 52.2 | 83.5 | 66.1 |
| The same, and Disciple of Freyalise | 69.8 | 53.9 | 84.6 | 67.4 |
| The same, and Sea Gate Restoration | 71.1 | 55.2 | 85.4 | 68.3 |
| Turntimber Symbiosis instead of Sea Gate Restoration | 71.4 | 55.4 | 85.6 | 68.5 |
| All five | 72.6 | 56.7 | 86.4 | 69.4 |

Revision 2 has 39 lands, with the first two and Misty Rainforest. A third spell-land can take the place of a basic, so no Other has to leave:

| Revision 2, with... | Lands | Plan success | With cards left | Commander late |
| --- | ---: | ---: | ---: | ---: |
| *Revision 2* | 39 | 84.8 | 66.1 | 10.6 |
| Disciple of Freyalise, instead of an Island | 39 | 84.9 | 67.7 | 10.5 |
| Disciple of Freyalise, instead of a Forest | 39 | 84.7 | 67.5 | 10.7 |
| Sea Gate Restoration, instead of an Island | 39 | 84.7 | 67.5 | 10.7 |
| The two, instead of a Forest and an Island | 39 | 84.6 | 68.8 | 10.7 |
| Disciple of Freyalise, instead of an Other | 40 | 85.8 | 67.3 | 9.8 |

**Conclusion**

- **Spell-lands are the best lands to add.** They help the plan almost as much as four basics, and they are the ones that leave the most cards. Revision 2 has two, Sink into Stupor and Bridgeworks Battle. The owner took them because they are removal and also lands.
- **They repair what the deck lacks.** With four, the commander is late in 10.2% of the games instead of 13.4%.
- **Each one adds between 0.7 and 1.3 points of plan success,** and between 0.8 and 1.4 with cards left, up to the six that were tried.
- **Which ones they are hardly matters for the plan.** The simulator only sees the colour of the land and the cost of the spell.
- **A third one in the place of a basic would leave more cards.** With Disciple of Freyalise instead of an Island, the plan of revision 2 works practically as often, and success with cards left gains 1.6 points. With Sea Gate Restoration too, it gains 2.6.

**The owner's view.** Only the spell-lands that can enter untapped are of interest, and each one belongs to the type of its spell: Sink into Stupor and Bridgeworks Battle are Others, and Disciple of Freyalise and Sea Gate Restoration are Draw. The last two can be useful. Turntimber Symbiosis would only be worth it with enough creatures in the deck. Hydroelectric Specimen is ruled out.

**Limits.** The simulator does not know what the Others that leave were worth, how good the spell of each card is, or what paying 3 life for each spell-land costs in a real game. The mulligan rule was not searched again for these cards.

A pilot with an earlier simulator also tried landcyclers, tutors and free protection. It is in [earlier_versions](../earlier_versions/new_categories/README.md).

Run it with `python tests/8.2_new_categories/run.py` (five minutes).

# Test 6.2. Do the expensive cards arrive in time?

*Step 6, the Bombs of turn 4. It decides which cards leave. The whole study is in [Tests and results](../../manuals/test-results.md#62-do-the-expensive-cards-arrive-in-time), and all the tests are in [their index](../README.md).*

**Question.** The deck has nine cards of 6 or more mana. The curve is no reason to cut them ([6.3_mana_curve](../6.3_mana_curve/README.md)), so what decides is how long the games last. The owner says that they are decided on turn 6 or 7. Which of the nine arrive in time?

**Test.** The games of [5.2_landfall_ramp](../5.2_landfall_ramp/README.md), from turn 1 to 8, with the real deck and the mulligan of the [report](../../manuals/optimization-report.md). There are 2 million for each deck, with the colours of the mana, the lands that enter tapped and the text of the draw spells. A card arrives when it is in hand and that turn has enough mana for it, even if the mana goes to something else.

**Result**

| Games with this mana, at least | By turn 5 | Turn 6 | Turn 7 | Turn 8 |
| --- | ---: | ---: | ---: | ---: |
| 5 mana | 83.6% | 92.3% | 95.7% | 97.6% |
| 6 mana | 51.2% | 70.1% | 80.7% | 88.1% |
| 7 mana | 11.4% | 40.8% | 57.1% | 70.3% |
| 8 mana | 3.6% | 13.3% | 33.9% | 49.1% |

When one of the nine is in hand by turn 7, this is how often there has been mana for it:

| Cards | Mana | By turn 6 | By turn 7 |
| --- | ---: | ---: | ---: |
| Gruff Triplets, Rampaging Baloths, Season of Weaving | 6 | 56 to 59% | 74 to 77% |
| Avenger of Zendikar, Hornet Queen, Koma, Cosmos Serpent, Somberwald Beastmaster | 7 | 32 to 33% | 52% |
| Craterhoof Behemoth, Ezuri's Predation | 8 | 10 to 11% | 29% |

On turn 6, 44% of the games have at least one of them in hand that could never be cast. On turn 7 it is 35%. Without Koma, Cosmos Serpent and Gruff Triplets, and with four better lands and five Bombs of 4 mana, they are 39% and 32%.

The owner finishes the games with three of them. This is how often one is ready:

| Finishers | By turn 6 | By turn 7 |
| --- | ---: | ---: |
| Craterhoof Behemoth, Season of Weaving and Somberwald Beastmaster | 12.3% | 18.7% |
| Those three and another one of 5 mana | 21.5% | 28.7% |
| Those three and Garruk Wildspeaker, who costs 4 and needs one more turn | 20.9% | 27.9% |

**Conclusion**

- **Nine are too many for games that end on turn 6 or 7.** In four games of every ten, one of them is stuck in hand on turn 6.
- **The ones that stay should win the game, or almost, when they arrive.** That is what the owner's untouchable cards do. The other three are Koma, Cosmos Serpent, Gruff Triplets and Rampaging Baloths. The first two are the ones to leave, because Rampaging Baloths is also one of the three landfall cards.
- **One cheap finisher adds more than half of what the three expensive ones give.** Garruk Wildspeaker would do it for 4 mana, but the owner has ruled him out as a Bomb ([6.1_bomb_ranking](../6.1_bomb_ranking/README.md)).

**Limits.** It has no opponents, so in a real game everything arrives a little later. It counts only the mana of lands and ramp, not Treasures. The deck has other ways to finish that the last table leaves out: Concordant Crossroads, Cyclonic Rift with its 7 mana, Nissa, Ascended Animist and Garruk, Primal Hunter.

Run it with `python tests/6.2_expensive_cards/run.py` (10 seconds).

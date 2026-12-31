# Test 6.2. Do the expensive cards arrive in time?

*Step 6, the Bombs of turn 4. It decides which cards leave. The whole study is in [Tests and results](../../manuals/test-results.md#62-do-the-expensive-cards-arrive-in-time), and all the tests are in [their index](../README.md).*

**Question.** The deck has nine cards of 6 or more mana. The curve is no reason to cut them ([6.3_mana_curve](../6.3_mana_curve/README.md)), so what decides is how long the games last. The owner says that they are decided on turn 6 or 7. Which of the nine arrive in time? And in revision 2 of the deck, which keeps five of them?

**Test.** The games of [5.2_landfall_ramp](../5.2_landfall_ramp/README.md), from turn 1 to 8, with the mulligan of the [report](../../manuals/optimization-report.md). There are 2 million for each of two decks, today's and revision 2 ([Test 8.1](../8.1_deck_changes/README.md)), with the colours of the mana, the lands that enter tapped and the text of the draw spells. A card arrives when it is in hand and that turn has enough mana for it, even if the mana goes to something else. In revision 2, the two spells with a land on the other face are only lands here.

**Result**

| Games with this mana, at least | Today: by turn 5 | Turn 6 | Turn 7 | Revision 2: by turn 5 | Turn 6 | Turn 7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 5 mana | 83.6% | 92.3% | 95.7% | 89.8% | 96.5% | 98.2% |
| 6 mana | 51.2% | 70.1% | 80.7% | 63.8% | 79.0% | 87.3% |
| 7 mana | 11.4% | 40.8% | 57.1% | 14.6% | 51.7% | 67.9% |
| 8 mana | 3.6% | 13.3% | 33.9% | 4.5% | 18.3% | 45.6% |

When one of the nine is in hand by turn 7, this is how often there has been mana for it:

| Cards | Mana | Today: by turn 6 | By turn 7 | Revision 2: by turn 6 | By turn 7 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Gruff Triplets; Rampaging Baloths | 6 | 56 to 59% | 74 to 77% | – | – |
| Season of Weaving | 6 | 58% | 76% | 66% | 83% |
| Avenger of Zendikar; Hornet Queen | 7 | 32 to 33% | 52% | – | – |
| Koma, Cosmos Serpent; Somberwald Beastmaster | 7 | 32 to 33% | 52% | 41 to 42% | 62 to 63% |
| Craterhoof Behemoth; Ezuri's Predation | 8 | 11% | 29% | 14% | 39% |

On turn 6, 44% of the games of today's deck have at least one of them in hand that could never be cast, and on turn 7, 35%. In revision 2, with four fewer and with more mana, they are 29% and 22%.

The owner finishes the games with four of them. This is how often one is ready:

| Finishers | Today: by turn 6 | By turn 7 | Revision 2: by turn 6 | By turn 7 |
| --- | ---: | ---: | ---: | ---: |
| Craterhoof Behemoth, Season of Weaving and Somberwald Beastmaster | 12.3% | 18.7% | 14.7% | 21.6% |
| **Those three and Koma, Cosmos Serpent** | 15.6% | 23.8% | 18.9% | 27.6% |
| The four, if Koma only counts two turns after it is cast | 12.4% | 19.5% | 14.8% | 22.6% |
| The four, and another one of 5 mana. In revision 2, Garruk, Curse Breaker | 24.6% | 33.2% | 29.4% | 38.2% |
| The same, if Koma only counts two turns after it is cast | – | – | 25.7% | 33.8% |
| The four, and Garruk Wildspeaker, who costs 4 and needs one more turn | 24.0% | 32.6% | – | – |

Koma, Cosmos Serpent is one of them since 30 December 2026. With the commander in play, it makes two 3/3 in every upkeep, so there are eight by the owner's next turn, and six of them can attack. It also protects itself. For the owner, the game is probably decided if it lasts two rounds. Garruk, Curse Breaker costs 5, and he can finish on the turn when he is cast, because he gives +2/+2 and trample to every attacker.

**Conclusion**

- **Nine are too many for games that end on turn 6 or 7.** In four games of every ten, one of them is stuck in hand on turn 6.
- **The ones that stay should win the game, or almost, when they arrive.** In revision 2 they are Craterhoof Behemoth, Season of Weaving, Somberwald Beastmaster, Koma, Cosmos Serpent and Ezuri's Predation. The owner takes out Gruff Triplets, which does not finish the game, Rampaging Baloths, which is slow, Hornet Queen, which costs 7 for a similar impact to a cheaper card, and Avenger of Zendikar, which is very strong but arrives late.
- **One cheap finisher adds more than half of what the four expensive ones give by turn 6.** In revision 2 it is Garruk, Curse Breaker. By turn 6, there is a finisher in 29.4% of the games, instead of 15.6% today. Garruk Wildspeaker would do it for 4 mana, but the owner has ruled him out as a Bomb ([6.1_bomb_ranking](../6.1_bomb_ranking/README.md)).

**Limits.** It has no opponents, so in a real game everything arrives a little later. It counts only the mana of lands and ramp, not Treasures or the tokens of Springleaf Parade. The deck has other ways to finish that the last table leaves out: Concordant Crossroads, Cyclonic Rift with its 7 mana, Nissa, Ascended Animist and Garruk, Primal Hunter.

Run it with `python tests/6.2_expensive_cards/run.py` (about two minutes on 4 cores).

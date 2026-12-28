# Test 5.2. What is a late ramp piece worth, if it triggers landfall?

*Step 5, the ramp of turn 2. It decides how many pieces to play. The whole study is in [Tests and results](../../manuals/test-results.md#52-how-many-ramp-pieces), and all the tests are in [their index](../README.md).*

**Question.** Section 6 of the [report](../../manuals/optimization-report.md) leaves open how many ramp pieces the deck wants, because nobody knew what a spare one is worth. The owner has now said what the ramp is for: to put lands into play, which also gives value late in the game through landfall. That is why the deck has no mana rocks. How often does it happen, and how many pieces does it justify?

**Test.** `late_game.py` plays turns 1 to 8 with the real deck and the mulligan of the report. The first four turns are those of `lib/optimization.py`, checked game by game. From turn 5 on, the most expensive threat that can be paid goes first, and then the ramp. Three cards fill the board with landfall: Scute Swarm, Rampaging Baloths and Avenger of Zendikar. *Late ramp* is the ramp that brings a land and is cast on turns 5 to 7. The colours of the mana, the lands that enter tapped and the text of the draw spells count. Each row is 500,000 games.

**Result**

1. A late ramp piece finds a landfall card in play one time in eight:

   | Landfall cards | One in play before turn 5 | turn 6 | turn 7 | turn 8 | Late ramp that triggers it |
   | --- | ---: | ---: | ---: | ---: | ---: |
   | 2, without Rampaging Baloths | 3.6% | 6.7% | 12.1% | 17.0% | 10% |
   | **3, today** | **3.6%** | **10.8%** | **18.4%** | **25.0%** | **13%** |
   | 3, and always cast before any other threat | 8.6% | 16.5% | 23.2% | 28.5% | 13% |
   | 4, with one more of 5 mana | 7.9% | 19.5% | 28.7% | 35.9% | 20% |
   | 6, with three more of 5 mana | 16.5% | 34.5% | 45.6% | 53.4% | 31% |
   | 6, with three more of 3 mana | 14.2% | 26.1% | 38.5% | 48.6% | 33% |

2. Fewer ramp pieces, each one replaced by a Bomb of 5 mana. They leave in this order: Fertile Ground, Ilysian Caryatid, Fanatic of Rhonas, Twitching Doll and Rampant Growth. The third column counts as useful the spare ramp that does something: Explore and Growth Spiral, which draw a card, and any other that brings a land when a landfall card is in play by turn 6.

   | Ramp pieces | Plan success | With cards left | The same, with the spare ramp that does something | And with 6 landfall cards |
   | ---: | ---: | ---: | ---: | ---: |
   | 15 (today) | 64.2 | 49.2 | 52.0 | 53.1 |
   | 14 | 64.0 | 49.7 | 52.4 | 53.4 |
   | **13** | **63.5** | **50.0** | **52.5** | **53.4** |
   | **12** | **62.8** | **50.1** | **52.5** | **53.3** |
   | 11 | 61.6 | 49.7 | 51.9 | 52.7 |
   | 10 | 60.0 | 48.9 | 50.8 | 51.4 |

**Conclusion**

- **Landfall is a good reason to choose which ramp to play, but not to play 15.** Counting it, 12 and 13 are the best numbers, and from 12 to 14 there are only 0.1 points of difference. With twice as many landfall cards it is practically the same.
- **The first pieces to leave are the ones that do not bring a land:** Fertile Ground, Ilysian Caryatid, Fanatic of Rhonas and Twitching Doll. The last two do something else late in the game, so the first two go first.
- **Rampaging Baloths does its part.** Without it, late ramp finds a landfall card in 10% of the cases and not in 13%.
- **RL-RAMP-8 does not apply as it is written.** It fills the 2-mana places with rocks such as Arcane Signet, and here ramp has to bring a land.

**Limits.** It counts how often landfall happens, not what it is worth: one land with Scute Swarm late in the game can be worth much more than a card. Nobody removes the landfall cards. The number of ramp pieces is still the owner's decision.

Run it with `python tests/5.2_landfall_ramp/run.py` (half a minute).

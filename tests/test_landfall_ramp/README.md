# What is a late ramp piece worth, if it triggers landfall?

**Question.** Section 6 of the [report](../../manuals/optimization-report.md) leaves open how many ramp pieces the deck wants, because nobody knew what a spare one is worth. The owner has now said what the ramp is for: to put lands into play, which also gives value late in the game through landfall. That is why the deck has no mana rocks. How often does it happen, and how many pieces does it justify?

**Test.** `late_game.py` plays turns 1 to 8 with the real deck and the mulligan of the report. The first four turns are those of `lib/optimization.py`, checked game by game. From turn 5 on, the most expensive threat that can be paid goes first, and then the ramp. Three cards fill the board with landfall: Scute Swarm, Rampaging Baloths and Avenger of Zendikar. *Late ramp* is the ramp that brings a land and is cast on turns 5 to 7. Each row is 1 million games, without colours or tapped lands.

**Result**

1. A late ramp piece finds a landfall card in play one time in seven:

   | Landfall cards | One in play before turn 5 | turn 6 | turn 7 | turn 8 | Late ramp that triggers it |
   | --- | ---: | ---: | ---: | ---: | ---: |
   | 2, without Rampaging Baloths | 3.3% | 6.4% | 12.4% | 17.6% | 10% |
   | **3, today** | **3.3%** | **11.1%** | **19.2%** | **25.9%** | **14%** |
   | 3, and always cast before any other threat | 9.3% | 17.5% | 24.2% | 29.4% | 14% |
   | 4, with one more of 5 mana | 8.3% | 20.4% | 29.7% | 37.0% | 21% |
   | 6, with three more of 5 mana | 18.2% | 36.2% | 47.2% | 54.7% | 33% |
   | 6, with three more of 3 mana | 13.5% | 25.9% | 39.2% | 49.7% | 33% |

2. Fewer ramp pieces, each one replaced by a Bomb of 5 mana. They leave in this order: Fertile Ground, Ilysian Caryatid, Fanatic of Rhonas, Twitching Doll and Rampant Growth. The third column counts as useful the spare ramp that does something: Explore and Growth Spiral, which draw a card, and any other that brings a land when a landfall card is in play by turn 6.

   | Ramp pieces | Plan success | With cards left | The same, with the spare ramp that does something | And with 6 landfall cards |
   | ---: | ---: | ---: | ---: | ---: |
   | 15 (today) | 71.8 | 54.2 | 57.5 | 58.7 |
   | 14 | 71.6 | 55.0 | 58.1 | 59.2 |
   | **13** | **71.2** | **55.5** | **58.4** | **59.4** |
   | 12 | 70.4 | 55.6 | 58.3 | 59.2 |
   | 11 | 69.3 | 55.4 | 57.9 | 58.7 |
   | 10 | 67.8 | 54.7 | 57.0 | 57.6 |

**Conclusion**

- **Landfall is a good reason to choose which ramp to play, but not to play 15.** Counting it, the best number is 13, and from 12 to 14 there is no more than 0.3 points of difference. It is still 13 with twice as many landfall cards.
- **The first pieces to leave are the ones that do not bring a land:** Fertile Ground, Ilysian Caryatid, Fanatic of Rhonas and Twitching Doll. The last two do something else late in the game, so the first two go first.
- **Rampaging Baloths does its part.** Without it, late ramp finds a landfall card in 10% of the cases and not in 14%.
- **RL-RAMP-8 does not apply as it is written.** It fills the 2-mana places with rocks such as Arcane Signet, and here ramp has to bring a land.

**Limits.** It counts how often landfall happens, not what it is worth: one land with Scute Swarm late in the game can be worth much more than a card. Nobody removes the landfall cards. The number of ramp pieces is still the owner's decision.

Run it with `/home/enarf/miniforge3/envs/AN-simulator/bin/python tests/test_landfall_ramp/run.py` (25 seconds).

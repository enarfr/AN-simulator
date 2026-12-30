# Test 5.4. Which ramp pieces add most, if their creatures and tokens count too?

*Step 5, the ramp of turn 2. It supports the choice of pieces. The whole study is in [Tests and results](../../manuals/test-results.md#54-what-if-the-creatures-of-a-ramp-piece-count-too), and all the tests are in [their index](../README.md).*

**Question.** Test 2.4 suggests that the glue of this deck is ramp that does something else. The deck wants many creatures, tokens that its commander doubles and, after that, landfall. Test 5.1 only counts the mana of a piece. Which ones are the best if the creatures that they leave count too?

**Test.** The candidates come from Scryfall: green, blue and colourless cards of 2 mana or less, legal in Commander, that give mana or lands and are or make a creature or a token. Each one takes the place of Shared Roots in the deck that [test 8.1](../8.1_deck_changes/README.md) proposed on 28 December 2026, with 36 lands, where Shared Roots was in the place of Twitching Doll. It is compared with a card that does nothing in the same 600,000 games. Search for Tomorrow and Utopia Sprawl are measured in their own place. The impact has two parts:

- **Speed** is the pressure of [test 5.1](../5.1_ramp_ranking/README.md).
- **Creatures**: each one counts as half a mana of threat, times the attacks that it still has. This value is an assumption. The size of the creature does not count.

Rampant Growth has a speed of 100. A piece without creatures has an impact 2 or 3 points lower than its speed: with one more piece to cast, the other ramp creatures of the deck come a little later. The impact is the mean of a game without a board wipe and one with it after turn 5.

**Result**

| Piece | Mana | Impact | Speed | Creatures | Without a wipe | With a wipe | Plan success |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Birds of Paradise | 1 | 166 | 89 | 76 | 233 | 91 | +2.1 |
| Badgermole Cub | 2 | 161 | 49 | 112 | 219 | 96 | +1.5 |
| Llanowar Elves | 1 | 155 | 79 | 76 | 218 | 85 | +2.0 |
| Wild Growth | 1 | 137 | 140 | 0 | 144 | 130 | +2.1 |
| Studious First-Year | 1 | 128 | 54 | 74 | 124 | 133 | +0.6 |
| Twitching Doll | 2 | 120 | 37 | 84 | 165 | 71 | +1.7 |
| Tender Wildguide | 2 | 117 | 54 | 63 | 174 | 52 | +1.7 |
| Nature's Lore | 2 | 112 | 114 | 0 | 114 | 109 | +1.8 |
| Three Visits | 2 | 112 | 114 | 0 | 114 | 109 | +1.8 |
| Sylvan Caryatid | 2 | 109 | 54 | 55 | 164 | 48 | +1.7 |
| Paradise Druid | 2 | 109 | 54 | 55 | 164 | 48 | +1.7 |
| Wall of Roots | 2 | 107 | 51 | 57 | 160 | 48 | +1.6 |
| Emergent Sequence | 2 | 106 | 51 | 55 | 161 | 44 | +1.6 |
| Utopia Sprawl | 1 | 103 | 105 | 0 | 105 | 101 | +1.3 |
| Gilded Goose | 1 | 101 | 28 | 74 | 104 | 99 | +0.4 |
| Fertile Ground | 2 | 100 | 103 | 0 | 100 | 101 | +1.7 |
| Fanatic of Rhonas | 2 | 100 | 45 | 55 | 151 | 44 | +1.5 |
| Leafkin Druid | 2 | 100 | 45 | 55 | 151 | 44 | +1.5 |
| Farseek | 2 | 100 | 103 | 0 | 99 | 101 | +1.6 |
| Rampant Growth | 2 | 97 | 100 | 0 | 97 | 98 | +1.6 |
| Shared Roots | 2 | 97 | 100 | 0 | 97 | 98 | +1.6 |
| Into the North | 2 | 97 | 100 | 0 | 97 | 98 | +1.6 |
| Sakura-Tribe Elder | 2 | 97 | 100 | 0 | 97 | 98 | +1.6 |
| Shimmerwilds Growth | 2 | 96 | 99 | 0 | 96 | 97 | +1.6 |

The best ones in whole decks:

| Deck | Plan success | With cards left | Creatures from the new ramp, per game |
| --- | ---: | ---: | ---: |
| the deck proposed on 28 December | 79.6 | 63.6 | 0.14 |
| Twitching Doll instead of Shared Roots | 79.7 | 63.6 | 0.50 |
| Studious First-Year instead of Shared Roots | 78.6 | 62.8 | 0.28 |
| Tender Wildguide instead of Shared Roots | 79.7 | 63.6 | 0.30 |
| Llanowar Elves instead of Shared Roots | 80.0 | 63.9 | 0.28 |
| Badgermole Cub instead of Shared Roots | 79.5 | 63.5 | 0.38 |
| two: Twitching Doll and Studious First-Year | 78.6 | 62.7 | 0.65 |
| two: Twitching Doll and Badgermole Cub | 79.5 | 63.4 | 0.75 |
| three: the two and Tender Wildguide | 78.6 | 62.7 | 0.81 |
| four: the three and Badgermole Cub | 78.5 | 62.6 | 1.06 |
| 14 pieces: Studious First-Year instead of a Bomb | 79.1 | 62.4 | 0.27 |
| 14 pieces: Twitching Doll instead of a Bomb | 80.1 | 63.1 | 0.48 |
| 15 pieces: the two instead of two Bombs | 79.3 | 61.5 | 0.60 |

**Conclusion**

- **Twitching Doll should stay, in the place of Shared Roots.** The plan works as often, and it leaves more creatures than any other cheap change: it becomes Spiders, twice as many with the commander in play. The owner decided on 30 December 2026 that it stays, and the proposed deck has it now.
- **Studious First-Year is high in the ranking, but loses a point of plan success.** Its land needs three mana in all.
- **Ramp that gives its mana only once, or needs other creatures first, is too slow**: Nest Invader, Prosperous Innkeeper, Gala Greeters, Biomechan Engineer, Coiling Oracle, Springleaf Drum, Jaspera Sentinel and Cryptolith Rite.
- **The order depends on what a creature is worth.** If it is worth nothing, the pieces that look for a land and the Auras go first. The file ranking.csv also has the impact if a creature is worth one mana.

**Limits.** Landfall is not in the number: a land from the library is one trigger, and a creature that makes mana is none. Twitching Doll is always sacrificed on turn 5, if the commander is in play. The Bombs are assumed to give three creatures to Cryptolith Rite. The late abilities of Wolfwillow Haven and Leafkin Druid are not played.

**Files.** `run.py` writes `ranking.csv` and `decks.csv`. The turns are in `tests/5.1_ramp_ranking/pieces.py`.

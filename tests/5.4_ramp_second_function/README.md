# Test 5.4. Which ramp pieces add most, if their creatures and tokens count too?

*Step 5, the ramp of turn 2. It supports the choice of pieces. The whole study is in [Tests and results](../../manuals/test-results.md#54-what-if-the-creatures-of-a-ramp-piece-count-too), and all the tests are in [their index](../README.md).*

**Question.** Test 2.4 suggests that the glue of this deck is ramp that does something else. The deck wants many creatures, tokens that its commander doubles and, after that, landfall. Test 5.1 only counts the mana of a piece. Which ones are the best if the creatures that they leave count too?

**Test.** The candidates come from Scryfall: green, blue and colourless cards of 2 mana or less, legal in Commander, that give mana or lands and are or make a creature or a token. Each one takes the place of Fanatic of Rhonas in [revision 2](../8.1_deck_changes/README.md) of the deck, and is compared with a card that does nothing in the same 600,000 games. A piece that is already in the deck is measured as a second copy. The impact has two parts:

- **Speed** is the pressure of [test 5.1](../5.1_ramp_ranking/README.md).
- **Creatures**: each one counts as half a mana of threat, times the attacks that it still has. This value is an assumption. The size of the creature does not count.

Rampant Growth has a speed of 100. A piece without creatures has an impact 3 or 4 points lower than its speed: with one more piece to cast, the other ramp creatures of the deck come a little later. The impact is the mean of a game without a board wipe and one with it after turn 5.

**Result**

| Piece | Mana | Impact | Speed | Creatures | Without a wipe | With a wipe | Plan success |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Birds of Paradise | 1 | 191 | 93 | 98 | 298 | 100 | +1.7 |
| Badgermole Cub | 2 | 180 | 42 | 138 | 271 | 103 | +1.1 |
| Llanowar Elves | 1 | 179 | 81 | 97 | 279 | 94 | +1.6 |
| Wild Growth | 1 | 151 | 154 | 0 | 169 | 135 | +1.7 |
| Studious First-Year | 1 | 146 | 52 | 95 | 154 | 140 | +0.3 |
| Twitching Doll | 2 | 131 | 29 | 103 | 198 | 75 | +1.2 |
| Tender Wildguide | 2 | 124 | 46 | 78 | 205 | 56 | +1.2 |
| Gilded Goose | 1 | 118 | 23 | 95 | 128 | 110 | +0.1 |
| Sylvan Caryatid | 2 | 114 | 46 | 68 | 189 | 50 | +1.2 |
| Paradise Druid | 2 | 114 | 46 | 68 | 189 | 50 | +1.2 |
| Wall of Roots | 2 | 111 | 42 | 69 | 183 | 51 | +1.1 |
| Nature's Lore | 2 | 111 | 114 | 0 | 114 | 108 | +1.3 |
| Three Visits | 2 | 111 | 114 | 0 | 114 | 108 | +1.3 |
| Emergent Sequence | 2 | 111 | 43 | 68 | 185 | 48 | +1.2 |
| Fanatic of Rhonas | 2 | 104 | 37 | 67 | 172 | 46 | +1.1 |
| Leafkin Druid | 2 | 104 | 37 | 67 | 172 | 46 | +1.1 |
| Fertile Ground | 2 | 99 | 103 | 0 | 99 | 100 | +1.2 |
| Farseek | 2 | 99 | 103 | 0 | 98 | 99 | +1.2 |
| Utopia Sprawl | 1 | 98 | 102 | 0 | 99 | 98 | +0.8 |
| Rampant Growth | 2 | 96 | 100 | 0 | 95 | 97 | +1.2 |
| Shared Roots | 2 | 96 | 100 | 0 | 95 | 97 | +1.2 |
| Into the North | 2 | 96 | 100 | 0 | 95 | 97 | +1.2 |
| Sakura-Tribe Elder | 2 | 96 | 100 | 0 | 95 | 97 | +1.2 |
| Shimmerwilds Growth | 2 | 94 | 98 | 0 | 93 | 95 | +1.1 |
| Search for Tomorrow | 1 | 93 | 97 | 0 | 94 | 93 | +0.8 |
| Edge of Autumn | 2 | 91 | 95 | 0 | 93 | 89 | +1.2 |
| Wolfwillow Haven | 2 | 89 | 92 | 0 | 83 | 93 | +1.1 |
| Glimpse the Core | 2 | 86 | 90 | 0 | 79 | 92 | +1.0 |
| Lotus Cobra | 2 | 76 | 8 | 68 | 118 | 40 | +0.4 |
| Explore | 2 | 47 | 50 | 0 | 33 | 60 | +0.5 |
| Growth Spiral | 2 | 40 | 43 | 0 | 23 | 54 | +0.5 |
| Planar Genesis | 2 | 38 | 42 | 0 | 13 | 60 | +0.1 |

The last four are the ones that leave in revision 2. Ilysian Caryatid does the same here as Paradise Druid, and `ranking.csv` has the pieces that are too slow.

The best ones in whole decks, in the place of Twitching Doll or of Fanatic of Rhonas:

| Deck | Plan success | With cards left | Creatures from the two, per game |
| --- | ---: | ---: | ---: |
| *Revision 2, with Twitching Doll and Fanatic of Rhonas* | 84.9 | 66.2 | 0.63 |
| Shared Roots instead of Twitching Doll | 84.8 | 66.2 | 0.27 |
| Tender Wildguide instead of Twitching Doll | 84.9 | 66.2 | 0.43 |
| Llanowar Elves instead of Twitching Doll | 85.2 | 66.5 | 0.41 |
| Badgermole Cub instead of Twitching Doll | 84.7 | 66.0 | 0.52 |
| Studious First-Year instead of Twitching Doll | 83.9 | 65.5 | 0.41 |
| Shared Roots instead of Fanatic of Rhonas | 85.0 | 66.3 | 0.50 |
| Tender Wildguide instead of Fanatic of Rhonas | 85.0 | 66.3 | 0.67 |
| Llanowar Elves instead of Fanatic of Rhonas | 85.3 | 66.6 | 0.66 |
| Badgermole Cub instead of Fanatic of Rhonas | 84.9 | 66.2 | 0.75 |
| Utopia Sprawl instead of Fanatic of Rhonas | 84.6 | 65.9 | 0.51 |

**Conclusion**

- **Twitching Doll should stay.** With Shared Roots in its place, the plan works as often, but Twitching Doll leaves more creatures than any other piece there: it becomes Spiders, twice as many with the commander in play. The owner decided on 30 December 2026 that it stays.
- **Fanatic of Rhonas can stay too.** The other pieces of two mana give the plan practically the same. With a creature of power 4 it makes four mana, which this test does not count, and the owner keeps it for that reason.
- **Llanowar Elves is the only one that helps the plan more,** because it costs one mana. In the place of Fanatic of Rhonas, it gives 0.5 points.
- **Studious First-Year is high in the ranking, but loses 0.9 points of plan success.** Its land needs three mana in all.
- **Ramp that gives its mana only once, or needs other creatures first, is too slow**: Nest Invader, Prosperous Innkeeper, Gala Greeters, Biomechan Engineer, Coiling Oracle, Springleaf Drum, Jaspera Sentinel and Cryptolith Rite.
- **The order depends on what a creature is worth.** If it is worth nothing, the pieces that look for a land and the Auras go first. The file ranking.csv also has the impact if a creature is worth one mana.

**Limits.** Landfall is not in the number: a land from the library is one trigger, and a creature that makes mana is none. Twitching Doll is always sacrificed on turn 5, if the commander is in play. Fanatic of Rhonas and Ilysian Caryatid always make one mana. The Bombs are assumed to give three creatures to Cryptolith Rite. The late abilities of Wolfwillow Haven and Leafkin Druid are not played.

**Files.** `run.py` writes `ranking.csv` and `decks.csv`. The turns are in `tests/5.1_ramp_ranking/pieces.py`.

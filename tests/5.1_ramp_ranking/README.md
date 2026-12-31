# Test 5.1. Which ramp pieces of 2 mana or less add most?

*Step 5, the ramp of turn 2. It decides which pieces change. The whole study is in [Tests and results](../../manuals/test-results.md#51-which-ramp-pieces-are-the-best), and all the tests are in [their index](../README.md).*

**Question.** The owner wants ramp that never costs more than 2 mana and, if possible, looks for a land in the library: a land that has to be in hand already does not solve the most common failure of the plan, and lands are harder to destroy than artifacts and trigger landfall. Sol Ring stays. Which pieces are the best?

**Test.** Every piece takes the place of Explore in today's deck, and is compared with a card that does nothing in the same games: 2 million in today's deck, and 1 million in each of the other three versions. The turns are those of `tests/5.2_landfall_ramp/late_game.py` up to turn 6, with the real mana and what each piece really does. The number is the pressure that the piece adds:

> pressure = mana of each threat that is cast (the commander, the Bombs, and the other threats from turn 5) × the attacks it still has: 1.8 on turn 2, 1.4 on turn 3, 1 on turn 4, 0.6 on turn 5 and 0.2 on turn 6

The weights of turns 4 to 6 are those of the Bomb ranking, and the ones of turns 2 and 3 go on with the same step. A card that does nothing is 0 and Rampant Growth is 100. The standard error of today's deck is about 1 point (2 for Sol Ring).

**Result**

| Piece | Impact, today's deck | Recommended mulligan | Without Sol Ring | Without Growth Spiral | Plan success, if in hand on turn 1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Sol Ring | 670 | 539 | 583 | 659 | +23.8 |
| Search for Tomorrow | 137 | 113 | 134 | 132 | +10.3 |
| Nature's Lore | 126 | 119 | 120 | 125 | +8.9 |
| Three Visits | 126 | 119 | 120 | 125 | +8.9 |
| Farseek | 105 | 104 | 104 | 105 | +7.1 |
| Rampant Growth | 100 | 100 | 100 | 100 | +6.8 |
| Shared Roots | 100 | 100 | 100 | 100 | +6.8 |
| Emergent Sequence | 100 | 100 | 100 | 100 | +6.8 |
| Into the North | 100 | 100 | 100 | 100 | +6.8 |
| Sakura-Tribe Elder | 100 | 100 | 100 | 100 | +6.8 |
| Edge of Autumn | 95 | 97 | 96 | 95 | +6.9 |
| Glimpse the Core | 78 | 82 | 84 | 78 | +5.1 |
| Wayfarer's Bauble | 63 | 64 | 64 | 63 | -0.6 |
| Studious First-Year | 25 | 36 | 38 | 26 | -2.8 |
| Font of Fertility | 25 | 36 | 38 | 26 | -2.8 |
| Diligent Farmhand | 25 | 36 | 38 | 26 | -2.8 |
| Dawntreader Elk | 21 | 21 | 15 | 21 | -2.0 |
| Planar Genesis | 17 | 29 | 31 | 18 | -1.8 |
| Neverwinter Dryad | 12 | 25 | 28 | 13 | -3.5 |
| Embodiment of Spring | -7 | 6 | 7 | -8 | -5.9 |
| Khalni Heart Expedition | -12 | -10 | -10 | -12 | -2.3 |

To compare, a land from the hand and mana that is not a land:

| Piece | Impact, today's deck | Recommended mulligan | Without Sol Ring | Without Growth Spiral | Plan success, if in hand on turn 1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Birds of Paradise | 222 | 185 | 200 | 216 | +18.5 |
| Llanowar Elves | 190 | 160 | 177 | 186 | +16.3 |
| Arcane Signet | 173 | 152 | 146 | 171 | +10.9 |
| Utopia Sprawl | 158 | 133 | 145 | 151 | +10.8 |
| Fertile Ground | 105 | 104 | 104 | 105 | +7.0 |
| Explore | 37 | 39 | 42 | 39 | +2.6 |
| Growth Spiral | 21 | 25 | 30 | 23 | +1.4 |

Plan success with several changes, in 2 million games:

| Deck | Plan success | With cards left | Commander by turn 3 |
| --- | ---: | ---: | ---: |
| Today | 63.1 | 45.6 | 84.1 |
| Search for Tomorrow instead of Explore | 63.9 | 46.2 | 84.6 |
| The same, and a copy of Rampant Growth instead of Growth Spiral | 64.5 | 46.5 | 85.3 |
| The same, and another one instead of Planar Genesis | 65.3 | 47.1 | 86.4 |

**Conclusion**

- **Explore and Growth Spiral give less than half of what Rampant Growth gives, and Planar Genesis less than a third.** Replacing the three adds 2.1 points of plan success.
- **After Sol Ring, the best ones are Search for Tomorrow, Nature's Lore and Three Visits.** With the recommended mulligan, the last two go before Search for Tomorrow.
- **The pieces that are paid in two parts (3 mana in all) are much worse**, because they need the right mana on both turns.
- **Mana of 1 that is not a land is faster than any search.** It is the price of asking for lands.

**Limits.** There are no opponents, so nothing dies: Birds of Paradise and Llanowar Elves are worse than they look, and the resilience and the landfall of the lands are not in the number. The copies of the pieces that are already in the deck count as a second copy; for Sol Ring, the column without Sol Ring is the fair one. Into the North needs snow basics. Utopia Sprawl needs a Forest in play. Search for Tomorrow is always suspended. A piece paid in two parts counts as ramp in the mulligan only if that is better.

Run it with `python tests/5.1_ramp_ranking/run.py` (about 8 minutes on 4 cores). The three programs of this folder play their games with `pieces.py`, which has the turns and what each piece does. [Test 8.1](../8.1_deck_changes/README.md) and [Test 8.2](../8.2_new_categories/README.md) use it too, because `lib/` does not know Search for Tomorrow, Utopia Sprawl or the spells that are also lands.

## Ramp of 1 mana and draw cards of 1 mana

**Question.** Does ramp of 1 mana help, or does it compete with the draw cards of 1 mana? With Preordain and Birds of Paradise in hand on turn 1, which one goes first?

**Test.** `one_mana.py` plays the same hands in both orders: 4 million games with Birds of Paradise, and 2 million with each of the others. Only the hands in which either card can be cast on turn 1 count, 1.3% of the games. If the draw card goes first, the land is chosen for it. Hands with Sol Ring are out, because it always goes first.

**Result**

Plan success in those hands, with any of the four draw cards of 1 mana. The standard error of the difference is 0.2, and 0.4 for Search for Tomorrow:

| Piece | Ramp first | Draw first | Ramp first, with cards left | Draw first, with cards left |
| --- | ---: | ---: | ---: | ---: |
| Birds of Paradise | 83.2 | 76.3 | 63.8 | 54.8 |
| Llanowar Elves | 82.2 | 76.3 | 63.4 | 55.0 |
| Utopia Sprawl | 82.3 | 75.8 | 62.7 | 54.4 |
| Search for Tomorrow | 78.1 | 42.5 | 59.3 | 27.2 |

With Birds of Paradise, ramp first wins with 2 lands in hand (80.4 against 67.5), with 3 (86.3 against 80.5) and with 4 or more (81.5 against 79.2).

What each piece adds to plan success if it is in hand on turn 1:

| Piece | With a draw card of 1 mana in hand | Without it |
| --- | ---: | ---: |
| Birds of Paradise | +20.3 | +18.1 |
| Llanowar Elves | +16.6 | +16.2 |
| Utopia Sprawl | +12.2 | +10.5 |
| Search for Tomorrow | +7.8 | +11.0 |
| Rampant Growth (2 mana) | +7.0 | +6.8 |

Plan success of the deck with one, two or three copies, in the place of Explore, Growth Spiral and Planar Genesis (today, 63.1):

| Piece | 1 | 2 | 3 |
| --- | ---: | ---: | ---: |
| Birds of Paradise | 64.9 | 66.6 | 68.4 |
| Llanowar Elves | 64.6 | 66.1 | 67.8 |
| Utopia Sprawl | 64.1 | 65.0 | 66.1 |
| Search for Tomorrow | 63.9 | 64.5 | 64.9 |
| Rampant Growth (2 mana) | 63.6 | 64.1 | 64.9 |

**Conclusion.** Ramp goes first, and the draw card on turn 2 with the mana that is left. The two do not compete, except with Search for Tomorrow, which loses part of its value. The copies stand for similar cards, and the limits above hold: nobody kills the creatures.

Run it with `python tests/5.1_ramp_ranking/one_mana.py` (about 4 minutes on 4 cores).

## One ranking for 1 and 2 mana, with board wipes, and how many of each

**Question.** The owner wants one ranking with the pieces of 1 and 2 mana, and the proportion between them. Ramp creatures die in a board wipe and make the recovery slower, so the ones of 1 mana should bring something else, such as the colours of Birds of Paradise.

**Test.** `one_and_two.py` plays each piece in the place of Explore, 1 million games in each of three scenes. In two of them the opponents destroy all the creatures after turn 5 or after turn 4: the threats, the commander (that costs 2 more), the ramp creatures and the land of Emergent Sequence. The game then lasts two turns more, and what was cast before only counts for the attacks that it made. The impact is the mean of a game without a wipe and one with it after turn 5, and Rampant Growth is 100. The error is about 1 point.

| Piece | Mana | Dies in a wipe | Impact | No wipe | Wipe after turn 5 | Wipe after turn 4 | Wipe in 1 of 4 games |
| --- | ---: | :---: | ---: | ---: | ---: | ---: | ---: |
| Sol Ring | 1 |  | **446** | 583 | 350 | 384 | 508 |
| Wild Growth | 1 |  | **170** | 215 | 140 | 159 | 190 |
| Arcane Signet | 2 |  | **151** | 173 | 135 | 139 | 161 |
| Utopia Sprawl | 1 |  | **131** | 159 | 112 | 131 | 143 |
| Search for Tomorrow | 1 |  | **119** | 137 | 106 | 115 | 127 |
| Nature's Lore | 2 |  | **119** | 126 | 114 | 119 | 122 |
| Three Visits | 2 |  | **119** | 126 | 114 | 119 | 122 |
| Farseek | 2 |  | **105** | 105 | 104 | 105 | 105 |
| Fertile Ground | 2 |  | **104** | 105 | 104 | 105 | 105 |
| Birds of Paradise | 1 | yes | **103** | 222 | 23 | -10 | 156 |
| Rampant Growth | 2 |  | **100** | 100 | 100 | 100 | 100 |
| Shared Roots | 2 |  | **100** | 100 | 100 | 100 | 100 |
| Into the North | 2 |  | **100** | 100 | 100 | 100 | 100 |
| Sakura-Tribe Elder | 2 |  | **100** | 100 | 100 | 100 | 100 |
| Shimmerwilds Growth | 2 |  | **96** | 95 | 97 | 97 | 96 |
| Edge of Autumn | 2 |  | **92** | 95 | 90 | 93 | 93 |
| Joraga Treespeaker | 1 | yes | **92** | 205 | 15 | 11 | 143 |
| Delighted Halfling | 1 | yes | **90** | 197 | 17 | -13 | 138 |
| Wolfwillow Haven | 2 |  | **89** | 80 | 96 | 98 | 85 |
| Glimpse the Core | 2 |  | **88** | 78 | 95 | 99 | 84 |
| Llanowar Elves | 1 | yes | **86** | 190 | 15 | -14 | 133 |
| Wayfarer's Bauble | 1 |  | **76** | 63 | 85 | 87 | 70 |
| Bloom Tender | 2 | yes | **68** | 178 | -7 | -43 | 117 |
| Explore | 2 |  | **50** | 38 | 58 | 51 | 44 |
| Studious First-Year | 1 |  | **49** | 25 | 65 | 67 | 38 |
| Font of Fertility | 1 |  | **49** | 25 | 65 | 67 | 38 |
| Diligent Farmhand | 1 |  | **49** | 25 | 65 | 67 | 38 |
| Planar Genesis | 2 |  | **46** | 17 | 66 | 70 | 33 |
| Sylvan Caryatid | 2 | yes | **39** | 105 | -5 | -41 | 69 |
| Growth Spiral | 2 |  | **38** | 21 | 50 | 43 | 31 |
| Emergent Sequence | 2 | yes | **36** | 100 | -8 | -44 | 65 |
| Fanatic of Rhonas | 2 | yes | **26** | 80 | -10 | -42 | 50 |
| Lotus Cobra | 2 | yes | **6** | 31 | -11 | -36 | 17 |

The proportion, with the 15 places of today or with 13. The pieces enter in this order: Wild Growth, Utopia Sprawl, Search for Tomorrow, Birds of Paradise, Delighted Halfling and four Elves; the rest are the best ones of 2 mana that survive a wipe, and then Planar Genesis and Explore:

| Ramp pieces | Of 1 mana | Plan success | With cards left | Pressure, no wipe | Pressure, wipe | Mean | Mana of turn 6 after the wipe |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 15, today | 0 | 63.1 | 45.6 | 11.88 | 11.61 | 11.75 | 5.96 |
| 15 | 0 | 63.1 | 45.0 | 11.94 | 12.23 | 12.09 | 6.46 |
| 15 | 1 | 64.9 | 46.4 | 12.11 | 12.32 | 12.22 | 6.54 |
| 15 | 2 | 66.2 | 47.4 | 12.24 | 12.38 | 12.31 | 6.59 |
| 15 | 3 | 66.9 | 48.0 | 12.30 | 12.40 | 12.35 | 6.61 |
| 15 | 4 | 68.2 | 49.0 | 12.42 | 12.31 | 12.37 | 6.51 |
| 15 | 5 | 69.0 | 49.8 | 12.50 | 12.22 | 12.36 | 6.42 |
| 15 | 6 | 69.7 | 50.3 | 12.56 | 12.11 | 12.34 | 6.31 |
| 15 | 7 | 70.4 | 50.8 | 12.63 | 12.01 | 12.32 | 6.23 |
| 15 | 8 | 70.9 | 51.2 | 12.68 | 11.89 | 12.29 | 6.12 |
| 15 | 9 | 71.3 | 51.5 | 12.71 | 11.77 | 12.24 | 6.02 |
| 13 | 0 | 63.0 | 46.0 | 11.89 | 12.13 | 12.01 | 6.42 |
| 13 | 1 | 64.5 | 47.4 | 12.02 | 12.19 | 12.10 | 6.46 |
| 13 | 2 | 65.2 | 47.9 | 12.09 | 12.21 | 12.15 | 6.49 |
| 13 | 3 | 65.7 | 48.3 | 12.13 | 12.22 | 12.18 | 6.50 |
| 13 | 4 | 66.7 | 49.2 | 12.23 | 12.11 | 12.17 | 6.39 |
| 13 | 5 | 67.5 | 49.8 | 12.30 | 12.00 | 12.15 | 6.30 |
| 13 | 6 | 68.1 | 50.3 | 12.36 | 11.87 | 12.11 | 6.19 |
| 13 | 7 | 68.6 | 50.7 | 12.40 | 11.73 | 12.07 | 6.08 |
| 13 | 8 | 69.0 | 50.9 | 12.43 | 11.58 | 12.01 | 5.96 |
| 13 | 9 | 69.2 | 51.1 | 12.45 | 11.42 | 11.94 | 5.84 |

**Conclusion**

- **The best pieces of 1 mana are the ones that survive:** Wild Growth, Utopia Sprawl and Search for Tomorrow.
- **Birds of Paradise is worth 222 without a wipe and 23 with it.** It is the best creature because it makes both colours. If only one game in four has a wipe, only Sol Ring, Wild Growth and Arcane Signet are better.
- **Four or five of 1 mana besides Sol Ring, with 15 pieces, and three or four with 13.** Each creature after that adds plan success, but takes away more when there is a wipe.
- **All this is for today's deck.** In [revision 2](../8.1_deck_changes/README.md), Search for Tomorrow and Utopia Sprawl give the plan less than a land searcher of 2 mana ([Test 5.4](../5.4_ramp_second_function/README.md)). The owner takes only Wild Growth and Birds of Paradise. Search for Tomorrow is slow later in the game, and Utopia Sprawl stays in reserve.

**Limits.** That half of the games have a wipe after turn 5 is an assumption. The owner says that the opponents usually feel threatened after the first Bomb, but the owner would try to counter the wipe, and the simulator does not play that. So the ramp creatures may be better than the mean says. Removal of one creature is not played. The mana that Fanatic of Rhonas and Ilysian Caryatid make with a big creature, the eternalize of the first one and the legendary Bombs of Delighted Halfling are not counted. Utopia Sprawl needs a Forest in play, and the first land is chosen for it. Arbor Elf counts like Llanowar Elves.

Run it with `python tests/5.1_ramp_ranking/one_and_two.py` (about 10 minutes on 4 cores).

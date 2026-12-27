# Which ramp pieces of 2 mana or less add most?

**Question.** The owner wants ramp that never costs more than 2 mana and, if possible, looks for a land in the library: a land that has to be in hand already does not solve the most common failure of the plan, and lands are harder to destroy than artifacts and trigger landfall. Sol Ring stays. Which pieces are the best?

**Test.** Every piece takes the place of Explore in today's deck, and is compared with a card that does nothing in the same games: 2 million in today's deck, and 1 million in each of the other three versions. The turns are those of `tests/test_landfall_ramp/late_game.py` up to turn 6, with the real mana and what each piece really does. The number is the pressure that the piece adds:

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
| Utopia Sprawl | 252 | 209 | 223 | 245 | +19.9 |
| Birds of Paradise | 222 | 185 | 200 | 216 | +18.5 |
| Llanowar Elves | 190 | 160 | 177 | 186 | +16.3 |
| Arcane Signet | 173 | 152 | 146 | 171 | +10.9 |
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

**Limits.** There are no opponents, so nothing dies: Birds of Paradise and Llanowar Elves are worse than they look, and the resilience and the landfall of the lands are not in the number. The copies of the pieces that are already in the deck count as a second copy; for Sol Ring, the column without Sol Ring is the fair one. Into the North needs snow basics. Utopia Sprawl is taken as if it could go on any land and make both colours, so it is somewhat overrated. Search for Tomorrow is always suspended. A piece paid in two parts counts as ramp in the mulligan only if that is better.

Run it with `python tests/test_ramp_ranking/run.py` (about 8 minutes on 4 cores).

## Ramp of 1 mana and draw cards of 1 mana

**Question.** Does ramp of 1 mana help, or does it compete with the draw cards of 1 mana? With Preordain and Birds of Paradise in hand on turn 1, which one goes first?

**Test.** `one_mana.py` plays the same hands in both orders: 4 million games with Birds of Paradise, and 2 million with each of the others. Only the hands in which either card can be cast on turn 1 count, 1.3% of the games. If the draw card goes first, the land is chosen for it. Hands with Sol Ring are out, because it always goes first.

**Result**

Plan success in those hands, with any of the four draw cards of 1 mana. The standard error of the difference is 0.2, and 0.4 for Search for Tomorrow:

| Piece | Ramp first | Draw first | Ramp first, with cards left | Draw first, with cards left |
| --- | ---: | ---: | ---: | ---: |
| Birds of Paradise | 83.2 | 76.3 | 63.8 | 54.8 |
| Llanowar Elves | 82.2 | 76.3 | 63.4 | 55.0 |
| Utopia Sprawl | 83.2 | 81.6 | 63.9 | 60.0 |
| Search for Tomorrow | 78.1 | 42.5 | 59.3 | 27.2 |

With Birds of Paradise, ramp first wins with 2 lands in hand (80.4 against 67.5), with 3 (86.3 against 80.5) and with 4 or more (81.5 against 79.2).

What each piece adds to plan success if it is in hand on turn 1:

| Piece | With a draw card of 1 mana in hand | Without it |
| --- | ---: | ---: |
| Utopia Sprawl | +22.2 | +19.3 |
| Birds of Paradise | +20.3 | +18.1 |
| Llanowar Elves | +16.6 | +16.2 |
| Search for Tomorrow | +7.8 | +11.0 |
| Rampant Growth (2 mana) | +7.0 | +6.8 |

Plan success of the deck with one, two or three copies, in the place of Explore, Growth Spiral and Planar Genesis (today, 63.1):

| Piece | 1 | 2 | 3 |
| --- | ---: | ---: | ---: |
| Utopia Sprawl | 65.1 | 67.1 | 69.1 |
| Birds of Paradise | 64.9 | 66.6 | 68.4 |
| Llanowar Elves | 64.6 | 66.1 | 67.8 |
| Search for Tomorrow | 63.9 | 64.5 | 64.9 |
| Rampant Growth (2 mana) | 63.6 | 64.1 | 64.9 |

**Conclusion.** Ramp goes first, and the draw card on turn 2 with the mana that is left. The two do not compete, except with Search for Tomorrow, which loses part of its value. The copies stand for similar cards, and the limits above hold: nobody kills the creatures, and Utopia Sprawl is somewhat overrated.

Run it with `python tests/test_ramp_ranking/one_mana.py` (about 4 minutes on 4 cores).

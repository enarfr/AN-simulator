# Test 8.1. Which changes add the most?

*Step 8, the final deck. It decides the order of the changes. The whole study is in [Tests and results](../../manuals/test-results.md#81-which-changes-add-the-most), and all the tests are in [their index](../README.md).*

**Question.** Each step of the study starts with the deck of the one before. How good is the deck after each step, what does each of the 17 cards add, and what happens if something is done differently?

**Test.** One program has all the steps. The deck starts as it is today, and each step changes the mulligan rule or some cards and leaves the deck for the next one. All the versions play the same 2 million games.

The games are those of [Test 5.1](../5.1_ramp_ranking/README.md) (`pieces.py`), because the main simulator does not play two of the new cards: Search for Tomorrow, which is suspended on turn 1, and Utopia Sprawl, which needs a Forest. For the decks without them, the part `check` compares both programs, and all the games are the same.

*Plan success* is the commander and a Bomb in play by turn 4. *With cards left* also asks for three or more useful cards in hand. The games are decided on turn 6 or 7, so there are two more columns, the plan by turn 5 and a second Bomb by turn 6. The margin is ± 0.07 points, and less in the comparisons.

**Result**

| Deck after step... | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1. Today | 63.1 | 45.6 | 84.1 | 82.3 | 58.7 |
| 2. The new mulligan rule | 64.3 | 49.2 | 79.6 | 85.2 | 64.1 |
| 3. Four lands that enter untapped | 68.8 | 53.0 | 83.1 | 87.1 | 66.0 |
| 4. Two draw cards | 69.4 | 53.5 | 83.5 | 87.5 | 66.4 |
| 5. Seven ramp pieces become five better ones and two Bombs | 75.0 | 59.9 | 84.3 | 90.3 | 72.9 |
| 6. Two expensive cards become Bombs | 77.7 | 62.1 | 84.4 | 92.2 | 78.4 |
| **7. Two answers become Bombs: the final deck** | 79.7 | 63.6 | 84.5 | 93.5 | 82.9 |

And this is what is missing when the plan does not work:

| Deck after step... | No commander on turn 3 | No Bomb | No mana for it | 3 or more spare lands | Cards in the opening hand |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1. Today | 15.9 | 10.7 | 10.3 | 4.2 | 6.60 |
| 2. The new mulligan rule | 20.4 | 5.7 | 9.6 | 3.0 | 6.55 |
| 3. Four lands that enter untapped | 16.9 | 5.8 | 8.6 | 3.0 | 6.55 |
| 4. Two draw cards | 16.5 | 5.7 | 8.4 | 2.9 | 6.55 |
| 5. Seven ramp pieces become five better ones and two Bombs | 15.7 | 4.6 | 4.7 | 3.1 | 6.51 |
| 6. Two expensive cards become Bombs | 15.6 | 3.3 | 3.5 | 3.1 | 6.53 |
| 7. Two answers become Bombs: the final deck | 15.5 | 2.3 | 2.5 | 3.1 | 6.55 |

## The 17 changes, from the one that adds most

Each change was measured twice: on its own in today's deck, and by taking it away from the final one. The *mean gain* is the mean of the two, for the two percentages. The mulligan rule goes first because it needs no cards. The last two columns are the deck with that change and all the ones above:

|  | Leaves | Comes in | Why the first one leaves | Price (€) | Mean gain | Plan success | With cards left |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: |
|  | *Today* |  |  |  |  | 63.1 | 45.6 |
|  | *The new mulligan rule* |  |  |  | +1.47 | 64.3 | 49.2 |
| 1 | Lotus Cobra | Birds of Paradise | It gives nothing on a turn without a land | 6.95 | +1.55 | 65.8 | 50.6 |
| 2 | Koma, Cosmos Serpent | Applied Geometry | It costs 7, and it is not one of the cards that the owner keeps | 0.15 | +1.45 | 67.9 | 52.3 |
| 3 | Kenrith's Transformation | Multiversal Recruitment | It answers a single creature, and 13 answers are enough | 10.83 | +1.45 | 69.8 | 53.8 |
| 4 | Rapid Hybridization | Tyranid Invasion | The same | 0.38 | +1.45 | 71.4 | 55.0 |
| 5 | Gruff Triplets | Biowaste Blob | It costs 6, and it is not one of the cards that the owner keeps | 0.50 | +1.42 | 72.7 | 56.1 |
| 6 | Myriad Landscape | Barkchannel Pathway | It always enters tapped | 5.31 | +1.31 | 74.4 | 57.5 |
| 7 | Explore | Wild Growth | It needs another land in hand | 0.38 | +1.28 | 75.9 | 58.6 |
| 8 | Littjara Mirrorlake | Willowrush Verge | It always enters tapped | 6.97 | +1.09 | 77.1 | 59.7 |
| 9 | Mosswort Bridge | Waterlogged Grove | It always enters tapped | 0.68 | +0.90 | 77.9 | 60.4 |
| 10 | Twitching Doll | The Earth King | It dies in a board wipe, and 13 ramp pieces are enough | 1.44 | +0.86 | 77.8 | 61.3 |
| 11 | Planar Genesis | Search for Tomorrow | It needs both colours, and its land enters tapped | 0.12 | +0.86 | 78.6 | 61.9 |
| 12 | Ilysian Caryatid | Irenicus's Vile Duplication | It dies in a board wipe, and 13 ramp pieces are enough | 9.48 | +0.84 | 78.1 | 62.5 |
| 13 | Growth Spiral | Utopia Sprawl | It needs another land in hand, and both colours | 1.48 | +0.76 | 78.6 | 62.6 |
| 14 | Island | Misty Rainforest | It makes one colour, and Misty Rainforest triggers landfall twice | 28.06 | +0.43 | 79.2 | 63.1 |
| 15 | Opt | Serum Visions | It scries only one card | 0.53 | +0.21 | 79.3 | 63.4 |
| 16 | Brainstorm | Portent | It hardly chooses the next cards | 0.44 | +0.20 | 79.6 | 63.5 |
| 17 | Fanatic of Rhonas | Shared Roots | It only makes green, and it dies in a board wipe | 0.30 | +0.15 | 79.7 | 63.6 |

*The prices are the cheapest version of each card on Scryfall, on 28 December 2026: 74 € in all, and 32 € the first nine.*

The points that each one adds, as the first change and as the last one:

|  | In today's deck: plan success | With cards left | The final deck loses without it: plan success | With cards left |
| --- | ---: | ---: | ---: | ---: |
| The new mulligan rule | +1.23 | +3.64 | −2.14 | +3.16 |
| Birds of Paradise | +1.73 | +1.55 | +1.47 | +1.44 |
| Applied Geometry | +2.42 | +1.70 | +0.94 | +0.73 |
| Multiversal Recruitment | +2.41 | +1.70 | +0.95 | +0.73 |
| Tyranid Invasion | +2.42 | +1.70 | +0.94 | +0.72 |
| Biowaste Blob | +2.36 | +1.66 | +0.94 | +0.72 |
| Barkchannel Pathway | +1.72 | +1.38 | +1.15 | +1.01 |
| Wild Growth | +1.72 | +1.30 | +1.27 | +0.82 |
| Willowrush Verge | +1.49 | +1.18 | +0.91 | +0.79 |
| Waterlogged Grove | +1.25 | +0.98 | +0.75 | +0.63 |
| The Earth King | +1.62 | +1.80 | −0.48 | +0.52 |
| Search for Tomorrow | +1.28 | +1.04 | +0.66 | +0.46 |
| Irenicus's Vile Duplication | +1.57 | +1.76 | −0.49 | +0.52 |
| Utopia Sprawl | +1.25 | +0.91 | +0.64 | +0.25 |
| Misty Rainforest | +0.40 | +0.35 | +0.51 | +0.48 |
| Serum Visions | +0.15 | +0.27 | +0.13 | +0.27 |
| Portent | +0.33 | +0.13 | +0.27 | +0.06 |
| Shared Roots | +0.15 | +0.17 | +0.12 | +0.16 |

## The six new Bombs

The simulator only knows what a Bomb costs, so these six are a suggestion. They come from the ranking of [Test 6.1](../6.1_bomb_ranking/README.md), and all of them cost 4 mana:

| Bomb | With Adrix and Nev, Twincasters in play |
| --- | --- |
| Applied Geometry | Two 6/6 that copy one of your permanents. If it is a land, landfall triggers twice. It cannot copy the commander, because the copies would be legendary too |
| Biowaste Blob | It copies itself in each of your upkeeps, and so do its copies: 1, 3, 9, 27. Each one gives +1/+1 to all of them. It does nothing until the next turn |
| Irenicus's Vile Duplication | Two copies of the commander that fly and are not legendary. With all three in play, one token becomes eight |
| Multiversal Recruitment | The same without flying, and later again from the graveyard, for 7 mana |
| The Earth King | Two 4/4. Later, when they attack, each one brings a basic land |
| Tyranid Invasion | Six 3/3 with trample, against three opponents |

## If something is done differently

In each step:

| The deck of step 1, with... | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Today's hands, with the new order to put cards back | 62.6 | 46.8 | 82.7 | 82.1 | 58.7 |
| The same, and the new hands of 7 cards | 64.9 | 48.2 | 81.4 | 83.8 | 62.0 |
| The same, and the new small hands: the whole rule | 64.3 | 49.2 | 79.6 | 85.2 | 64.1 |
| The whole rule, but 6 cards are only kept with a ramp piece | 64.9 | 48.9 | 80.8 | 84.5 | 63.2 |
| The whole rule, and 7 cards also need a land that makes green | 65.1 | 49.4 | 80.7 | 86.0 | 64.6 |

| The deck of step 2, with this change: | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Only Littjara Mirrorlake becomes Willowrush Verge | 65.8 | 50.5 | 80.8 | 85.8 | 64.7 |
| Only Mosswort Bridge becomes Waterlogged Grove | 65.6 | 50.2 | 80.5 | 85.6 | 64.5 |
| Only Myriad Landscape becomes Barkchannel Pathway | 66.1 | 50.7 | 81.1 | 86.0 | 64.8 |
| Only Island becomes Misty Rainforest | 64.7 | 49.6 | 80.0 | 85.6 | 64.5 |
| Only the three that always enter tapped become two Forests and an Island | 67.8 | 52.1 | 82.1 | 86.2 | 65.0 |
| The four, and a Forest instead of an Other | 70.5 | 53.4 | 84.3 | 88.1 | 67.3 |
| The four, and two Forests instead of two Others | 72.0 | 53.5 | 85.3 | 89.0 | 68.5 |
| Before the change, if any land paid for anything | 68.2 | 52.3 | 83.3 | 88.2 | 67.4 |
| Before the change, if any land paid for anything and none entered tapped | 72.7 | 55.9 | 86.5 | 89.6 | 68.8 |
| After it, if any land paid for anything | 71.0 | 54.7 | 85.1 | 88.6 | 67.9 |
| After it, if any land paid for anything and none entered tapped | 72.7 | 55.9 | 86.5 | 89.6 | 68.8 |

| The deck of step 3, with this change: | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Only Brainstorm becomes Portent | 69.2 | 53.1 | 83.4 | 87.4 | 66.3 |
| Only Opt becomes Serum Visions | 69.0 | 53.3 | 83.2 | 87.2 | 66.2 |
| Both, and Gitaxian Probe becomes Abundant Harvest | 69.4 | 53.9 | 83.6 | 87.7 | 66.6 |
| Both, and Abundant Harvest instead of an Other | 70.3 | 53.8 | 84.1 | 88.3 | 67.8 |
| The five draw cards become cards that do nothing | 63.9 | 51.0 | 80.5 | 82.5 | 58.9 |

| The deck of step 5, but... | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 15 pieces: Into the North and Edge of Autumn instead of the two Bombs | 74.0 | 57.3 | 86.5 | 89.2 | 68.1 |
| 14 pieces: Into the North instead of one Bomb | 74.7 | 58.9 | 85.5 | 89.9 | 70.6 |
| 12 pieces: another Bomb instead of Shared Roots | 74.8 | 60.5 | 82.7 | 90.6 | 74.8 |
| 11 pieces: the same, and another Bomb instead of Fertile Ground | 74.1 | 60.6 | 80.9 | 90.7 | 76.4 |
| 13 pieces, none of 1 mana except Sol Ring | 73.5 | 58.5 | 84.0 | 90.5 | 72.7 |
| Birds of Paradise is Into the North | 74.3 | 59.3 | 83.9 | 90.3 | 72.7 |
| Fertile Ground is Into the North | 75.0 | 59.9 | 84.3 | 90.3 | 72.8 |
| Tangled Florahedron leaves: a Forest, and Into the North instead of a Bomb | 74.5 | 58.2 | 85.0 | 90.0 | 70.7 |
| A Forest instead of one Bomb | 74.8 | 58.9 | 85.2 | 90.0 | 70.8 |
| Only the five ramp pieces: the other two stay | 74.0 | 57.3 | 86.5 | 89.3 | 68.2 |
| The two Bombs cost 5 | 73.5 | 58.4 | 84.2 | 89.5 | 72.0 |

| The deck of step 5, with this change: | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Only Koma, Cosmos Serpent becomes Applied Geometry | 76.4 | 61.1 | 84.3 | 91.3 | 75.8 |
| Only Gruff Triplets becomes Biowaste Blob | 76.4 | 61.1 | 84.3 | 91.3 | 75.8 |
| The two new Bombs cost 5 | 76.6 | 61.0 | 84.4 | 91.7 | 77.7 |
| Rampaging Baloths becomes a Bomb of 4 too | 78.8 | 62.9 | 84.5 | 92.9 | 80.8 |

| The deck of step 6, with this change: | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Only one answer becomes a Bomb of 4 | 78.8 | 62.9 | 84.5 | 92.9 | 80.8 |
| The two new Bombs cost 5 | 78.9 | 62.9 | 84.5 | 93.1 | 82.3 |
| A Forest and a ramp piece (Into the North) instead of the two Bombs | 80.4 | 62.3 | 86.7 | 93.5 | 80.4 |
| Two more answers become Bombs of 4 | 81.2 | 64.8 | 84.6 | 94.4 | 86.5 |

In the final deck:

| The final deck, but... | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: | ---: | ---: |
| *The final deck* | 79.7 | 63.6 | 84.5 | 93.5 | 82.9 |
| The six new Bombs cost 5 | 76.3 | 60.3 | 84.5 | 91.8 | 80.7 |
| Without Misty Rainforest: the Island stays | 79.2 | 63.2 | 84.0 | 93.2 | 82.6 |
| Fertile Ground is Into the North | 79.7 | 63.7 | 84.5 | 93.5 | 82.9 |
| 15 ramp pieces: Into the North and Edge of Autumn instead of two Bombs | 80.3 | 62.3 | 86.8 | 93.4 | 80.2 |
| 14 ramp pieces: Into the North instead of a Bomb | 80.2 | 63.1 | 85.8 | 93.5 | 81.7 |
| 12 ramp pieces: another Bomb instead of Shared Roots | 78.9 | 63.7 | 83.0 | 93.4 | 84.0 |
| 11 ramp pieces: the same, and another Bomb instead of Fertile Ground | 77.6 | 63.4 | 81.1 | 93.2 | 84.8 |
| 37 lands: a Forest instead of a Bomb | 80.1 | 63.0 | 85.5 | 93.6 | 81.8 |
| 38 lands: two Forests instead of two Bombs | 80.3 | 62.1 | 86.4 | 93.6 | 80.5 |
| 37 lands: a Forest instead of an Other | 81.0 | 63.7 | 85.5 | 94.2 | 83.9 |
| Rampaging Baloths becomes a Bomb of 4 too | 80.5 | 64.3 | 84.6 | 94.0 | 84.8 |
| Two more answers become Bombs of 4 | 81.2 | 64.8 | 84.6 | 94.4 | 86.5 |
| Today's mulligan rule | 81.8 | 60.5 | 90.3 | 91.7 | 78.3 |
| 6 cards are only kept with a ramp piece | 81.2 | 63.6 | 86.2 | 93.0 | 82.2 |
| 7 cards also need a land that makes green | 80.1 | 63.7 | 85.0 | 93.9 | 83.3 |

**Conclusion**

- **Plan success goes from 63.1 to 79.7, and success with cards left from 45.6 to 63.6.** The lands and the ramp are the steps that add most.
- **The new mulligan rule and the first nine cards give 89% of the gain in plan success,** and 82% of the gain with cards left.
- **A new Bomb has to cost 4.** If the six cost 5, plan success loses 3.4 points.
- **The numbers of cards are balanced.** With 14 or 15 ramp pieces, plan success gains about half a point, and success with cards left loses that or more. With 12, plan success loses 0.8 and the other one hardly changes, and with 11 both are lower.
- **One more land in place of an Other is worth 1.3 points of plan success,** and it takes nothing with cards left. The simulator does not know what the Other was worth.
- **With six cards, the rule can always ask for a ramp piece.** It gives 1.4 points of plan success, and success with cards left does not change. Turns 5 and 6 are slightly worse.
- **The answers have a price that the simulator does not see.** With 13 instead of 15, there is one in hand by turn 5 in 83.5% of the games instead of 87.8%.

**Limits.** There are no opponents: nobody counters a Bomb or removes the commander. All the Bombs of 4 mana are worth the same here. And the changes are a proposal: `data/decklist.txt` has not changed.

An earlier version of this test, from 24 December 2026, had ten changes, with Garruk Wildspeaker and Rite of Replication among the new Bombs. They reached 75.0 and 58.9. The rankings of [ramp](../5.1_ramp_ranking/README.md) and [Bombs](../6.1_bomb_ranking/README.md) came later, and this version uses them.

Run it with `python tests/8.1_deck_changes/run.py` (18 minutes). Add `check`, `steps`, `options`, `changes`, `order` or `final` to run only that part.

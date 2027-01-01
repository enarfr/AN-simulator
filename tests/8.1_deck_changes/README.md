# Test 8.1. What is one more card of each type worth?

*Step 8, revision 2 of the deck. It checks the numbers of each type, and plays every step. The whole study is in [Tests and results](../../manuals/test-results.md#81-what-is-one-more-card-of-each-type-worth), and all the tests are in [their index](../README.md).*

**Question.** Each step of the study starts with the deck of the one before. How good is the deck after each step, what is one more card of each type worth, what does each of the 17 changes add, and what happens if something is done differently?

**Test.** One program has all the steps. The deck starts as it is today, and each step changes the mulligan rule or some cards and leaves the deck for the next one. The last one is revision 2, the list that the owner decided on 30 December 2026. Four cards have changed since then, and only [the last two parts](#from-revision-1-to-revision-2) play them. All the versions play the same 2 million games.

The games are those of [Test 5.1](../5.1_ramp_ranking/README.md) (`pieces.py`), because the main simulator does not play some of the cards: the spells with a land on the other face, and in the comparisons, Search for Tomorrow and Utopia Sprawl. The part `check` tests two things. The 17 changes and the four that came later give the list of `data/revision-2.txt`, and for the decks without those cards, both programs play the same games, one by one.

From step 2 on, the mulligan rule is the one that the owner decided with revision 2. It is the rule of [Test 2.1](../2.1_deck_optimization/README.md), but a hand of six cards always needs two lands and a ramp piece. On 31 December the owner chose another one for the final list, in [Test 8.4](../8.4_mulligan_rule/README.md).

*Plan success* is the commander and a Bomb in play by turn 4. *With cards left* also asks for three or more useful cards in hand. The games are decided on turn 6 or 7, so there are two more columns, the plan by turn 5 and a second Bomb by turn 6. The margin is ± 0.07 points, and less in the comparisons.

**Result**

| Deck after step... | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1. Today | 63.1 | 45.6 | 84.1 | 82.3 | 58.7 |
| 2. The new mulligan rule | 64.9 | 48.9 | 80.8 | 84.5 | 63.2 |
| 3. Three lands that enter untapped | 69.2 | 52.4 | 84.1 | 86.1 | 64.9 |
| 4. Two draw cards | 69.7 | 52.9 | 84.4 | 86.6 | 65.3 |
| 5. Four ramp pieces become two better ones and two Bombs | 76.0 | 59.6 | 86.4 | 89.7 | 71.9 |
| 6. Five expensive or weak cards become Bombs | 81.3 | 63.6 | 86.6 | 92.8 | 81.0 |
| 7. Two answers become answers that are also lands | 83.5 | 66.1 | 88.3 | 93.9 | 82.5 |
| **8. Misty Rainforest, the last land: revision 2** | 84.8 | 66.1 | 89.4 | 94.5 | 83.4 |

And this is what is missing when the plan does not work:

| Deck after step... | No commander on turn 3 | No Bomb | No mana for it | 3 or more spare lands | Cards in the opening hand |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1. Today | 15.9 | 10.7 | 10.3 | 4.2 | 6.60 |
| 2. The new mulligan rule | 19.2 | 6.0 | 9.9 | 2.9 | 6.49 |
| 3. Three lands that enter untapped | 15.9 | 6.1 | 8.8 | 2.9 | 6.49 |
| 4. Two draw cards | 15.6 | 6.0 | 8.7 | 2.8 | 6.49 |
| 5. Four ramp pieces become two better ones and two Bombs | 13.6 | 5.0 | 5.4 | 2.9 | 6.44 |
| 6. Five expensive or weak cards become Bombs | 13.4 | 3.0 | 2.3 | 2.9 | 6.47 |
| 7. Two answers become answers that are also lands | 11.7 | 2.9 | 2.0 | 2.8 | 6.51 |
| 8. Misty Rainforest, the last land: revision 2 | 10.6 | 2.8 | 1.8 | 3.2 | 6.53 |

Revision 1, the 18 changes that this study had proposed, gets 83.1% and 65.9% with the same mulligan rule. Its tables are in [its own folder](../../revisions/revision-1/README.md).

## One more card of each type

The points that revision 2 gains or loses with one card more or one fewer of each type. An Other leaves for the card that comes in, or comes in for the card that leaves:

| Type | In revision 2 | One more: plan success | With cards left | One fewer: plan success | With cards left |
| --- | ---: | ---: | ---: | ---: | ---: |
| Land | 39 | +1.1 | −0.3 | −1.2 | +0.2 |
| Ramp piece of two mana | 13 | +1.0 | −0.2 | −1.1 | 0.0 |
| Bomb of four mana | 22 | +0.8 | +0.6 | −0.9 | −0.7 |
| Draw card of one mana | 5 | +0.6 | 0.0 | −0.7 | −0.2 |

Here the land is a Forest; the ramp piece that comes in is Into the North, and the one that leaves is Fanatic of Rhonas; the Bomb that comes in is Tyranid Invasion, and the one that does not is The Earth King; the draw card that comes in is Abundant Harvest, and the one that does not is Serum Visions.

Any type gains if an Other leaves, because the simulator does not know what the Others do. If the exchange is between lands, ramp and Bombs, the numbers are balanced. The rows are in [the last table](#if-something-is-done-differently).

## The 39 lands

[Test 3.2](../3.2_land_count/README.md) decides the number with these games. The deck after step 6 has 36 lands, counting Tangled Florahedron:

| Lands, with Forests in the places of Others | Plan success | With cards left | Commander on turn 3 | Second Bomb by turn 6 | 3 or more spare lands |
| --- | ---: | ---: | ---: | ---: | ---: |
| 36, as after step 6 | 81.3 | 63.6 | 86.6 | 81.0 | 2.9 |
| 37 | 82.6 | 63.6 | 87.7 | 82.0 | 3.4 |
| 38 | 83.9 | 63.4 | 88.7 | 82.8 | 4.0 |
| 39 | 85.0 | 63.0 | 89.5 | 83.6 | 4.6 |
| 40 | 86.0 | 62.4 | 90.3 | 84.3 | 5.3 |
| 41 | 87.0 | 61.6 | 91.0 | 84.9 | 6.1 |
| 42 | 87.8 | 60.7 | 91.7 | 85.5 | 6.9 |

Each Forest adds between 0.9 and 1.3 points of plan success, and the first ones add most. Success with cards left hardly changes up to 38. From there on it falls, because more games have lands to spare.

Revision 2 has 39, but two of them are spells with a land on the other face, Sink into Stupor and Bridgeworks Battle ([Test 8.2](../8.2_new_categories/README.md)). With them, there are cards left more often than with plain lands:

| Lands | Plan success | With cards left | Commander on turn 3 | Second Bomb by turn 6 | 3 or more spare lands |
| --- | ---: | ---: | ---: | ---: | ---: |
| 38: the deck after step 7, with Sink into Stupor and Bridgeworks Battle | 83.5 | 66.1 | 88.3 | 82.5 | 2.8 |
| **39: and Misty Rainforest, revision 2** | 84.8 | 66.1 | 89.4 | 83.4 | 3.2 |
| 39: and a Forest, instead of Misty Rainforest | 84.7 | 66.0 | 89.3 | 83.3 | 3.2 |
| 40: revision 2, and a Forest in the place of an Other | 85.9 | 65.8 | 90.2 | 84.2 | 3.8 |
| 41: and two Forests, in the places of two Others | 86.9 | 65.3 | 91.0 | 84.9 | 4.4 |
| 38: revision 2, with a Bomb of 4 mana in the place of an Island | 84.7 | 67.1 | 88.7 | 84.8 | 2.8 |
| 37: and another one in the place of a Forest | 84.2 | 67.7 | 87.8 | 85.7 | 2.3 |
| 40: revision 2, with a Forest in the place of a Bomb | 85.0 | 65.2 | 90.2 | 82.0 | 3.8 |

**The last land and a Bomb of four mana are worth almost the same for the plan.** With the Bomb in the place of an Island, plan success loses 0.1 points, success with cards left gains 1.0, and there is a second Bomb by turn 6 in 1.4 points more of the games.

## The 17 changes, from the one that adds most

Each change was measured twice: on its own in today's deck, and by taking it away from revision 2. The *mean gain* is the mean of the two, for the two percentages. The mulligan rule goes first because it needs no cards. The last two columns are the deck with that change and all the ones above:

|  | Leaves | Comes in | Why the first one leaves | Price (€) | Mean gain | Plan success | With cards left |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: |
|  | *Today* |  |  |  |  | 63.1 | 45.6 |
|  | *The new mulligan rule* |  |  |  | +2.22 | 64.9 | 48.9 |
| 1 | Planar Genesis | Irenicus's Vile Duplication | It needs a land that may not be there | 9.29 | +1.92 | 66.9 | 51.3 |
| 2 | Growth Spiral | The Earth King | It needs one more land in hand | 1.38 | +1.52 | 68.4 | 53.2 |
| 3 | Lotus Cobra | Birds of Paradise | It needs one more land in hand | 7.44 | +1.46 | 70.1 | 54.7 |
| 4 | Kenrith's Transformation | Bridgeworks Battle | It was there to stop other commanders, and the owner prefers to play another way | 1.24 | +1.46 | 71.8 | 56.5 |
| 5 | Rampaging Baloths | Multiversal Recruitment | It is slow to win by turn 7 | 11.01 | +1.43 | 73.5 | 57.9 |
| 6 | Avenger of Zendikar | Applied Geometry | It costs 7, so it arrives late | 0.15 | +1.43 | 74.9 | 59.0 |
| 7 | Hornet Queen | Springleaf Parade | It costs 7, for an impact similar to the one of Deep Forest Hermit | 9.21 | +1.42 | 76.3 | 60.0 |
| 8 | Gruff Triplets | Biowaste Blob | It is expensive, and it does not finish the game | 0.52 | +1.40 | 77.4 | 60.8 |
| 9 | Myriad Landscape | Barkchannel Pathway | The owner has rarely used its ability | 5.16 | +1.30 | 78.8 | 62.1 |
| 10 | Explore | Wild Growth | It needs one more land in hand | 0.38 | +1.25 | 80.3 | 63.1 |
| 11 | Rapid Hybridization | Sink into Stupor | The owner can usually deal with creatures in combat | 7.59 | +1.20 | 81.3 | 64.3 |
| 12 | Littjara Mirrorlake | Willowrush Verge | The owner has rarely used its copy | 6.51 | +1.10 | 82.4 | 65.2 |
| 13 | Up the Beanstalk | Misty Rainforest | It is useful, but slow | 27.68 | +0.97 | 83.8 | 65.3 |
| 14 | Mosswort Bridge | Waterlogged Grove | The owner prefers a Forest to its ability | 0.64 | +0.86 | 84.4 | 65.8 |
| 15 | Opt | Serum Visions | It scries only one card | 0.56 | +0.20 | 84.6 | 66.1 |
| 16 | Brainstorm | Portent | On turn 1, it hardly chooses the next cards | 0.39 | +0.18 | 84.8 | 66.1 |
| 17 | Deep Forest Hermit | Garruk, Curse Breaker | It has a low impact | 1.98 | 0.00 | 84.8 | 66.1 |

*The reasons are the owner's, except for the two draw cards. [Section 8](../../manuals/test-results.md#the-17-changes) of the document has them all. The pairs only keep the deck at 99 cards: which card leaves for which one matters only in the lands. The prices are the cheapest version of each card on Scryfall, on 30 December 2026: 91 € in all, and 60 € the first twelve.*

The points that each one adds, as the first change and as the last one:

|  | In today's deck: plan success | With cards left | Revision 2 loses without it: plan success | With cards left |
| --- | ---: | ---: | ---: | ---: |
| The new mulligan rule | +1.83 | +3.30 | +0.16 | +3.58 |
| Irenicus's Vile Duplication, for Planar Genesis | +2.62 | +2.54 | +0.92 | +1.61 |
| The Earth King, for Growth Spiral | +2.27 | +2.17 | +0.55 | +1.10 |
| Birds of Paradise, for Lotus Cobra | +1.73 | +1.55 | +1.31 | +1.26 |
| Bridgeworks Battle, for Kenrith's Transformation | +1.68 | +1.76 | +1.13 | +1.27 |
| Multiversal Recruitment, for Rampaging Baloths | +2.42 | +1.70 | +0.94 | +0.67 |
| Applied Geometry, for Avenger of Zendikar | +2.41 | +1.69 | +0.94 | +0.66 |
| Springleaf Parade, for Hornet Queen | +2.31 | +1.62 | +1.04 | +0.71 |
| Biowaste Blob, for Gruff Triplets | +2.36 | +1.66 | +0.93 | +0.66 |
| Barkchannel Pathway, for Myriad Landscape | +1.72 | +1.38 | +1.12 | +0.98 |
| Wild Growth, for Explore | +1.72 | +1.30 | +1.18 | +0.77 |
| Sink into Stupor, for Rapid Hybridization | +1.36 | +1.52 | +0.87 | +1.05 |
| Willowrush Verge, for Littjara Mirrorlake | +1.50 | +1.18 | +0.92 | +0.79 |
| Misty Rainforest, for Up the Beanstalk | +1.96 | +0.63 | +1.32 | −0.02 |
| Waterlogged Grove, for Mosswort Bridge | +1.26 | +0.98 | +0.67 | +0.55 |
| Serum Visions, for Opt | +0.16 | +0.27 | +0.11 | +0.27 |
| Portent, for Brainstorm | +0.33 | +0.13 | +0.23 | +0.04 |
| Garruk, Curse Breaker, for Deep Forest Hermit | 0.00 | 0.00 | 0.00 | 0.00 |

## Revision 2, card by card

These are the 99 cards of 30 December. The new ones are in bold. Since then, Overlord of the Hauntwoods and one more Forest have come in for two Islands, Arcane Denial for Fertile Ground, and Fierce Guardianship for Idol of Oblivion:

| Type | Cards |
| --- | --- |
| Land (39) | 11 Forest; 10 Island; Breeding Pool; Command Tower; Dreamroot Cascade; Exotic Orchard; Flooded Grove; Fountainport; Hinterland Harbor; Rejuvenating Springs; Vineglimmer Snarl; Yavimaya Coast; Yavimaya, Cradle of Growth; **Barkchannel Pathway**; **Misty Rainforest**; **Waterlogged Grove**; **Willowrush Verge**; and three that are also spells: Tangled Florahedron, **Sink into Stupor** and **Bridgeworks Battle** |
| Ramp (13) | *One mana:* Sol Ring; **Birds of Paradise**; **Wild Growth**. *Two:* Fanatic of Rhonas; Farseek; Fertile Ground; Ilysian Caryatid; Nature's Lore; Rampant Growth; Sakura-Tribe Elder; Tangled Florahedron; Three Visits; Twitching Doll |
| Bomb (22) | *Four mana:* **Applied Geometry**; **Biowaste Blob**; Esika's Chariot; **Irenicus's Vile Duplication**; **Multiversal Recruitment**; **The Earth King**. *The rest:* Access Denied; Awaken the Woods; **Garruk, Curse Breaker**; Invoke the Ancients; Multiple Choice; Nissa, Ascended Animist; Octomancer; Pest Infestation; Quantum Misalignment; Scute Swarm; Sicarian Infiltrator; Spell Swindle; **Springleaf Parade**; Sylvan Offering; Tendershoot Dryad; Vivien, Monsters' Advocate |
| Draw (5) | Gitaxian Probe; Ponder; **Portent**; Preordain; **Serum Visions** |
| Other (23) | **Sink into Stupor**; **Bridgeworks Battle**. *Counterspells and protection:* An Offer You Can't Refuse; Counterspell; Heroic Intervention; Mana Leak; Negate; Three Steps Ahead. *Removal:* Beast Within; Cyclonic Rift; Ezuri's Predation. *Cards that draw:* Garruk, Primal Hunter; Idol of Oblivion; Ohran Frostfang; Rhystic Study; Season of Weaving; Toski, Bearer of Secrets. *The rest:* Combine Chrysalis; Concordant Crossroads; Craterhoof Behemoth; Koma, Cosmos Serpent; Parallel Lives; Somberwald Beastmaster |

*Tangled Florahedron, Sink into Stupor and Bridgeworks Battle are in two rows, because each of them has two types.*

## The seven new Bombs

The simulator only knows what a Bomb costs. What each one does is in the ranking of [Test 6.1](../6.1_bomb_ranking/README.md):

| Bomb | Mana | With Adrix and Nev, Twincasters in play |
| --- | ---: | --- |
| Applied Geometry | 4 | Two 6/6 that copy one of your permanents. If it is a land, landfall triggers twice. It cannot copy the commander, because the copies would be legendary too |
| Biowaste Blob | 4 | It copies itself in each of your upkeeps, and so do its copies: 1, 3, 9, 27. Each one gives +1/+1 to all of them. It does nothing until the next turn |
| Irenicus's Vile Duplication | 4 | Two copies of the commander that fly and are not legendary. With all three in play, one token becomes eight |
| Multiversal Recruitment | 4 | The same without flying, and later again from the graveyard, for 7 mana |
| The Earth King | 4 | Two 4/4. Later, when they attack, each one brings a basic land |
| Garruk, Curse Breaker | 5 | Two 4/4 with trample, or +2/+2 and trample for every attacker. A creature of power 4 or more that enters draws a card |
| Springleaf Parade | 5 | Six 1/1 that make mana of any colour from the next turn on, and so do all the other creature tokens |

## If something is done differently

In each step:

| The deck of step 1, with... | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Today's hands, with the new order to put cards back | 62.7 | 46.8 | 82.7 | 82.1 | 58.7 |
| The same, and the new hands of 7 cards | 64.9 | 48.2 | 81.4 | 83.8 | 62.0 |
| The same, and the new hands of 5 cards or fewer: the whole rule | 64.9 | 48.9 | 80.8 | 84.5 | 63.2 |
| The rule of Test 2.1, that also keeps 6 cards with three lands and a Bomb | 64.3 | 49.2 | 79.6 | 85.2 | 64.1 |
| The whole rule, and 7 cards also need a land that makes green | 65.7 | 49.0 | 82.0 | 85.3 | 63.7 |

| The deck of step 2, with this change: | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Only Littjara Mirrorlake becomes Willowrush Verge | 66.5 | 50.1 | 82.0 | 85.1 | 63.8 |
| Only Mosswort Bridge becomes Waterlogged Grove | 66.2 | 49.9 | 81.7 | 84.9 | 63.6 |
| Only Myriad Landscape becomes Barkchannel Pathway | 66.7 | 50.4 | 82.3 | 85.3 | 64.0 |
| The three become two Forests and an Island | 68.4 | 51.8 | 83.3 | 85.5 | 64.2 |
| The three, and Misty Rainforest instead of an Island | 69.5 | 52.6 | 84.4 | 86.4 | 65.2 |
| The three, and Misty Rainforest instead of an Other | 71.1 | 52.9 | 85.5 | 87.3 | 66.4 |
| The three, and a Forest instead of an Other | 70.9 | 52.8 | 85.3 | 87.2 | 66.2 |
| The three, and two Forests instead of two Others | 72.6 | 53.0 | 86.5 | 88.2 | 67.5 |
| Before the change, if any land paid for anything | 68.9 | 52.0 | 84.6 | 87.6 | 66.6 |
| Before the change, if any land paid for anything and none entered tapped | 73.5 | 55.6 | 87.9 | 89.1 | 68.1 |
| After it, if any land paid for anything | 71.8 | 54.4 | 86.5 | 88.1 | 67.1 |
| After it, if any land paid for anything and none entered tapped | 73.5 | 55.6 | 87.9 | 89.1 | 68.1 |

| The deck of step 3, with this change: | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Only Brainstorm becomes Portent | 69.6 | 52.5 | 84.3 | 86.4 | 65.1 |
| Only Opt becomes Serum Visions | 69.4 | 52.7 | 84.2 | 86.3 | 65.0 |
| Both, and Gitaxian Probe becomes Abundant Harvest | 69.8 | 53.3 | 84.5 | 86.8 | 65.5 |
| Both, and Abundant Harvest instead of an Other | 70.7 | 53.1 | 85.0 | 87.4 | 66.6 |
| The five draw cards become cards that do nothing | 64.4 | 50.6 | 81.6 | 81.4 | 57.7 |

| The deck of step 5, but... | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Only the two pieces of 1 mana: Growth Spiral and Planar Genesis stay | 72.7 | 55.4 | 86.2 | 88.0 | 66.9 |
| 15 pieces: Into the North and Edge of Autumn instead of the two Bombs | 74.2 | 56.5 | 88.0 | 88.6 | 67.1 |
| 14 pieces: Into the North instead of one Bomb | 75.3 | 58.2 | 87.3 | 89.2 | 69.7 |
| 12 pieces: another Bomb instead of Fanatic of Rhonas | 76.5 | 60.7 | 85.5 | 90.0 | 73.9 |
| 11 pieces: the same, and another Bomb instead of Ilysian Caryatid | 76.3 | 61.1 | 84.1 | 90.1 | 75.4 |
| Revision 1: Utopia Sprawl and Search for Tomorrow, instead of Fanatic of Rhonas and Ilysian Caryatid | 75.6 | 59.2 | 85.4 | 89.3 | 71.5 |
| 13 pieces, none of 1 mana except Sol Ring | 74.4 | 58.0 | 85.4 | 89.6 | 71.7 |
| Birds of Paradise is Into the North, or Shared Roots | 75.3 | 58.9 | 85.9 | 89.6 | 71.7 |
| Wild Growth is Into the North, or Shared Roots | 75.2 | 58.8 | 85.9 | 89.7 | 71.8 |
| Fertile Ground is Into the North, or Shared Roots | 76.0 | 59.6 | 86.4 | 89.6 | 71.8 |
| Tangled Florahedron leaves: a Forest, and Into the North instead of a Bomb | 75.0 | 57.3 | 86.7 | 89.1 | 69.6 |
| A Forest instead of one Bomb | 75.8 | 58.4 | 87.5 | 89.3 | 69.8 |
| The two Bombs cost 5 | 74.4 | 57.9 | 86.4 | 88.9 | 71.1 |

| The deck of step 5, with this change: | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Only Gruff Triplets becomes Biowaste Blob | 77.6 | 60.8 | 86.5 | 90.7 | 74.8 |
| Only Rampaging Baloths becomes Multiversal Recruitment | 77.6 | 60.8 | 86.5 | 90.7 | 74.9 |
| Only Avenger of Zendikar becomes Applied Geometry | 77.6 | 60.8 | 86.5 | 90.7 | 74.9 |
| Only Hornet Queen becomes Springleaf Parade | 77.7 | 60.9 | 86.4 | 90.5 | 73.6 |
| Only Deep Forest Hermit becomes Garruk, Curse Breaker | 76.0 | 59.6 | 86.4 | 89.7 | 71.9 |
| The three new Bombs of 4 mana cost 5 | 79.8 | 62.1 | 86.6 | 92.2 | 80.1 |
| The five, and Sicarian Infiltrator becomes a Bomb of 4 | 81.7 | 63.9 | 86.6 | 92.9 | 81.3 |
| The five, and another Other becomes a Bomb of 4 | 82.2 | 64.3 | 86.7 | 93.3 | 83.1 |

| The deck of step 6, with this change: | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Only Rapid Hybridization becomes Sink into Stupor | 82.3 | 64.8 | 87.3 | 93.2 | 81.7 |
| Only Kenrith's Transformation becomes Bridgeworks Battle | 82.5 | 65.0 | 87.6 | 93.4 | 81.9 |
| Two Bombs of 4 instead of the two spells with a land | 82.9 | 64.8 | 86.7 | 93.7 | 84.9 |
| Two Bombs of 5 instead of the two spells with a land | 82.2 | 64.1 | 86.7 | 93.5 | 84.4 |
| Two Forests instead of the two spells with a land | 83.9 | 63.4 | 88.7 | 94.0 | 82.8 |
| A Forest and a ramp piece (Into the North) instead of the two spells with a land | 83.7 | 63.4 | 88.6 | 94.0 | 82.8 |

In revision 2:

| Revision 2, but... | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: | ---: | ---: |
| *Revision 2* | 84.8 | 66.1 | 89.4 | 94.5 | 83.4 |
| Revision 1, with its 18 changes | 83.1 | 65.9 | 87.8 | 94.1 | 83.7 |
| The five new Bombs of 4 mana cost 5 | 82.4 | 63.8 | 89.4 | 93.7 | 82.2 |
| 38 lands: Misty Rainforest does not come in, and Up the Beanstalk stays | 83.5 | 66.1 | 88.3 | 93.9 | 82.5 |
| 38 lands: an Other instead of an Island | 83.9 | 66.5 | 88.7 | 94.1 | 82.9 |
| 38 lands: Tyranid Invasion, or another Bomb of 4, instead of an Island | 84.7 | 67.1 | 88.7 | 94.6 | 84.8 |
| 37 lands: two Bombs of 4 instead of an Island and a Forest | 84.2 | 67.7 | 87.8 | 94.4 | 85.7 |
| 40 lands: a Forest instead of a Bomb | 85.0 | 65.2 | 90.2 | 94.5 | 82.0 |
| A Forest instead of an Island | 85.0 | 66.3 | 89.6 | 94.7 | 83.6 |
| Two Forests instead of the two spells with a land | 85.1 | 63.1 | 89.7 | 94.7 | 83.7 |
| 37 lands: the two answers stay, and the two spells with a land do not come in | 82.8 | 63.7 | 87.8 | 93.5 | 82.1 |
| 15 ramp pieces: Into the North and Edge of Autumn instead of two Bombs | 84.7 | 64.2 | 90.8 | 94.3 | 80.4 |
| 14 ramp pieces: Into the North instead of a Bomb | 84.9 | 65.3 | 90.2 | 94.4 | 82.0 |
| 12 ramp pieces: another Bomb instead of Fanatic of Rhonas | 84.6 | 66.7 | 88.5 | 94.6 | 84.7 |
| 11 ramp pieces: the same, and another Bomb instead of Ilysian Caryatid | 83.8 | 66.8 | 87.3 | 94.4 | 85.6 |
| Utopia Sprawl and Search for Tomorrow, instead of Fanatic of Rhonas and Ilysian Caryatid | 84.0 | 65.4 | 88.4 | 94.3 | 83.2 |
| Utopia Sprawl instead of an Other | 85.5 | 65.6 | 89.7 | 94.8 | 84.0 |
| Utopia Sprawl instead of Fertile Ground | 84.4 | 65.7 | 88.8 | 94.3 | 83.2 |
| Utopia Sprawl instead of an Island | 84.6 | 66.1 | 89.1 | 94.5 | 83.4 |
| Utopia Sprawl instead of a Bomb | 84.6 | 65.0 | 89.7 | 94.3 | 81.8 |
| Shared Roots instead of Twitching Doll | 84.8 | 66.1 | 89.4 | 94.5 | 83.4 |
| Brainstorm stays, instead of Portent | 84.6 | 66.1 | 89.2 | 94.4 | 83.3 |
| Opt stays, instead of Serum Visions | 84.7 | 65.8 | 89.3 | 94.4 | 83.3 |
| Brainstorm and Opt stay | 84.4 | 65.8 | 89.1 | 94.3 | 83.2 |
| Sicarian Infiltrator becomes a Bomb of 4 | 85.1 | 66.4 | 89.4 | 94.6 | 83.6 |
| Garruk, Curse Breaker becomes a Bomb of 4 | 85.1 | 66.4 | 89.4 | 94.6 | 83.6 |
| Two answers more become Bombs of 4 | 86.3 | 67.1 | 89.5 | 95.4 | 87.1 |
| With today's mulligan rule | 84.6 | 62.5 | 92.8 | 92.8 | 79.0 |
| With the rule of Test 2.1, that also keeps 6 cards with three lands and a Bomb | 83.2 | 66.2 | 87.5 | 95.0 | 84.2 |
| 7 cards also need a land that makes green | 85.4 | 66.1 | 90.1 | 95.0 | 83.8 |

## From revision 1 to revision 2

On 30 December, revision 2 had another mulligan rule and five other cards. This plays them one after another. The last four rows are the changes since then. The owner put Overlord of the Hauntwoods in the place of an Island, [Test 8.3](../8.3_basic_lands/README.md) chose the numbers of Forests and Islands, and on 1 January 2027 two counterspells came in for a ramp piece and an Other. The reasons are in [their own document](../../manuals/revision-2-changes.md), which is updated each time that revision 2 changes:

| The deck of the row above, with... | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: | ---: | ---: |
| *Revision 1, with its own mulligan rule* | 81.5 | 65.9 | 85.9 | 94.5 | 84.4 |
| The mulligan rule of the owner | 83.1 | 65.9 | 87.8 | 94.1 | 83.7 |
| Fanatic of Rhonas, instead of Utopia Sprawl | 83.4 | 66.2 | 88.2 | 94.2 | 83.8 |
| Ilysian Caryatid, instead of Search for Tomorrow | 83.8 | 66.5 | 88.7 | 94.3 | 83.9 |
| Springleaf Parade, instead of Hornet Queen | 84.7 | 67.1 | 88.7 | 94.6 | 84.8 |
| Garruk, Curse Breaker, instead of Deep Forest Hermit | 84.7 | 67.1 | 88.7 | 94.6 | 84.8 |
| Island, instead of Tyranid Invasion | 84.8 | 66.1 | 89.4 | 94.5 | 83.4 |
| Overlord of the Hauntwoods, instead of Island | 84.4 | 66.8 | 88.7 | 94.5 | 84.6 |
| Forest, instead of Island | 84.5 | 67.0 | 88.9 | 94.6 | 84.7 |
| Arcane Denial, instead of Fertile Ground | 83.3 | 66.7 | 87.8 | 94.0 | 83.8 |
| Fierce Guardianship, instead of Idol of Oblivion | 83.3 | 66.7 | 87.8 | 94.0 | 83.8 |

Garruk, Curse Breaker and Deep Forest Hermit both cost 5, so the simulator sees no difference, and for it a counterspell is one more Other. The three Others that revision 1 did not choose are here the ones that the owner has taken out.

## The next decisions

The cards that the owner could still change, on revision 2 as it is now. The questions are in [the same document](../../manuals/revision-2-changes.md#the-next-decisions). An Other in the place of another card is Crashing Drawbridge, which the owner is considering. The last two rows are already answered: there are no more spell-lands for now, and Sicarian Infiltrator stays:

| Revision 2, with... | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: | ---: | ---: |
| *Revision 2* | 83.3 | 66.7 | 87.8 | 94.0 | 83.8 |
| Tyranid Invasion instead of an Other | 84.0 | 67.3 | 87.8 | 94.5 | 85.6 |
| Shared Roots instead of an Other | 84.5 | 67.0 | 88.9 | 94.6 | 84.7 |
| Utopia Sprawl instead of an Other | 84.3 | 66.7 | 88.5 | 94.4 | 84.5 |
| Abundant Harvest instead of an Other | 83.9 | 66.9 | 88.2 | 94.5 | 84.8 |
| An Other instead of a Bomb | 82.4 | 66.1 | 87.7 | 93.5 | 81.8 |
| An Other instead of a draw card | 82.6 | 66.4 | 87.4 | 93.5 | 82.8 |
| An Other instead of a ramp piece | 82.0 | 66.4 | 86.6 | 93.5 | 83.1 |
| Disciple of Freyalise instead of an Island | 83.2 | 68.0 | 87.8 | 94.0 | 83.8 |
| Tyranid Invasion instead of Sicarian Infiltrator | 83.6 | 67.0 | 87.8 | 94.1 | 84.1 |

**Conclusion**

- **Plan success goes from 63.1 to 84.8, and success with cards left from 45.6 to 66.1.** The ramp and the Bombs are the steps that add most.
- **The new mulligan rule and the first twelve cards give 89% of the gain in plan success,** and 96% of the gain with cards left.
- **With six cards, the rule should always ask for a ramp piece.** In revision 2, the rule of Test 2.1 loses 1.6 points of plan success, and gains 0.1 with cards left.
- **Ilysian Caryatid and Fanatic of Rhonas are worth keeping.** With Utopia Sprawl and Search for Tomorrow in their places, as in revision 1, plan success loses 0.8 points, and success with cards left 0.7.
- **The new Bombs of 4 mana have to cost 4.** If the five cost 5, plan success loses 2.4 points.
- **The numbers of cards are balanced.** Between lands, ramp and Bombs, one card more or one fewer changes plan success by 0.1 to 0.2 points. A Bomb in the place of a land or of a ramp piece leaves more cards in hand.
- **Twitching Doll and Shared Roots give the plan the same.** The owner keeps Twitching Doll, because it is ramp that also makes tokens ([Test 5.4](../5.4_ramp_second_function/README.md)).
- **Brainstorm and Opt are instants, and sorceries take their places.** The owner's conclusion about Brainstorm is that its value is to find an answer at instant speed, in the middle or at the end of the game, and the simulator does not measure it. If the two stay, revision 2 loses 0.4 points of plan success, and 0.3 with cards left.

**Limits.** There are no opponents: nobody counters a Bomb or removes the commander. All the Bombs of 4 mana are worth the same here. Utopia Sprawl makes only blue, as if that colour had always been chosen when it entered. Three cards make more mana than the simulator counts: Ilysian Caryatid and Fanatic of Rhonas with a creature of power 4, and Springleaf Parade with its tokens. And `data/decklist.txt` still has today's deck, because all the tests start from it.

**Earlier versions.** The one of 24 December 2026 had ten changes, with Garruk Wildspeaker and Rite of Replication among the new Bombs, and reached 75.0 and 58.9. The rankings of [ramp](../5.1_ramp_ranking/README.md) and [Bombs](../6.1_bomb_ranking/README.md) came later. The one of 28 December had 17 changes and 36 lands. The one of 30 December, with 18 changes and 38 lands, is revision 1.

Run it with `python tests/8.1_deck_changes/run.py` (about 25 minutes on 4 cores). Add `check`, `steps`, `options`, `lands`, `changes`, `order`, `final`, `types`, `revisions` or `decisions` to run only that part.

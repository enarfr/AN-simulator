# Test 8.1. What is one more card of each type worth?

*Step 8, the proposed deck. It checks the numbers of each type, and plays every step. The whole study is in [Tests and results](../../manuals/test-results.md#81-what-is-one-more-card-of-each-type-worth), and all the tests are in [their index](../README.md).*

**Question.** Each step of the study starts with the deck of the one before. How good is the deck after each step, what is one more card of each type worth, what does each of the 18 changes add, and what happens if something is done differently?

**Test.** One program has all the steps. The deck starts as it is today, and each step changes the mulligan rule or some cards and leaves the deck for the next one. All the versions play the same 2 million games.

The games are those of [Test 5.1](../5.1_ramp_ranking/README.md) (`pieces.py`), because the main simulator does not play two of the new cards: Search for Tomorrow, which is suspended on turn 1, and Utopia Sprawl, which needs a Forest. For the decks without them, the part `check` compares both programs, and all the games are the same.

*Plan success* is the commander and a Bomb in play by turn 4. *With cards left* also asks for three or more useful cards in hand. The games are decided on turn 6 or 7, so there are two more columns, the plan by turn 5 and a second Bomb by turn 6. The margin is ± 0.07 points, and less in the comparisons.

**This is not a closed list of changes.** The owner decides them one by one. Until now, the owner has decided to use the new mulligan rule and has accepted 38 lands, and two cards stay: Koma, Cosmos Serpent and Twitching Doll. The rankings of each type of card are in [section 8](../../manuals/test-results.md#8-the-proposed-deck) of the document.

**Result**

| Deck after step... | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1. Today | 63.1 | 45.6 | 84.1 | 82.3 | 58.7 |
| 2. The new mulligan rule | 64.3 | 49.2 | 79.6 | 85.2 | 64.1 |
| 3. Four lands that enter untapped | 68.8 | 53.0 | 83.1 | 87.1 | 66.0 |
| 4. Two draw cards | 69.4 | 53.5 | 83.5 | 87.5 | 66.4 |
| 5. Six ramp pieces become four better ones and two Bombs | 74.9 | 59.8 | 84.2 | 90.3 | 72.8 |
| 6. Gruff Triplets and another Other become Bombs | 77.6 | 62.0 | 84.4 | 92.2 | 78.4 |
| 7. Two answers become Bombs | 79.7 | 63.6 | 84.5 | 93.5 | 82.9 |
| **8. Two Others become lands: the proposed deck** | 81.5 | 65.9 | 85.9 | 94.5 | 84.4 |

And this is what is missing when the plan does not work:

| Deck after step... | No commander on turn 3 | No Bomb | No mana for it | 3 or more spare lands | Cards in the opening hand |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1. Today | 15.9 | 10.7 | 10.3 | 4.2 | 6.60 |
| 2. The new mulligan rule | 20.4 | 5.7 | 9.6 | 3.0 | 6.55 |
| 3. Four lands that enter untapped | 16.9 | 5.8 | 8.6 | 3.0 | 6.55 |
| 4. Two draw cards | 16.5 | 5.7 | 8.4 | 2.9 | 6.55 |
| 5. Six ramp pieces become four better ones and two Bombs | 15.8 | 4.6 | 4.7 | 3.1 | 6.51 |
| 6. Gruff Triplets and another Other become Bombs | 15.6 | 3.3 | 3.5 | 3.1 | 6.53 |
| 7. Two answers become Bombs | 15.5 | 2.3 | 2.5 | 3.1 | 6.55 |
| 8. Two Others become lands: the proposed deck | 14.1 | 2.2 | 2.2 | 3.0 | 6.59 |

## One more card of each type

The points that the proposed deck gains or loses with one card more or one fewer of each type. An Other leaves for the card that comes in, or comes in for the card that leaves:

| Type | In the proposed deck | One more: plan success | With cards left | One fewer: plan success | With cards left |
| --- | ---: | ---: | ---: | ---: | ---: |
| Land | 38 | +1.1 | −0.1 | −1.2 | −0.1 |
| Ramp piece of two mana | 13 | +1.4 | +0.1 | −1.7 | −0.5 |
| Bomb of four mana | 23 | +0.8 | +0.6 | −0.9 | −0.7 |
| Draw card of one mana | 5 | +0.6 | +0.1 | −0.7 | −0.3 |

Here the land is a Forest; the ramp piece that comes in is Into the North, and the one that leaves is Twitching Doll; the Bomb that does not come in is Applied Geometry; the draw card that comes in is Abundant Harvest, and the one that does not is Serum Visions.

Any type gains if an Other leaves, because the simulator does not know what the Others do. If the exchange is between lands, ramp and Bombs, the numbers are balanced. The rows are in [the last table](#if-something-is-done-differently).

## The 38 lands

[Test 3.2](../3.2_land_count/README.md) decides the number with these games. The deck after step 7 has 36 lands, counting Tangled Florahedron. Up to 38, each one more adds more than a point of plan success, and success with cards left hardly changes. From 39 on, fewer games have cards left:

| Lands, with Forests in the places of Others | Plan success | With cards left | Commander on turn 3 | Second Bomb by turn 6 | 3 or more spare lands |
| --- | ---: | ---: | ---: | ---: | ---: |
| 36, as after step 7 | 79.7 | 63.6 | 84.5 | 82.9 | 3.1 |
| 37 | 80.9 | 63.6 | 85.5 | 83.9 | 3.6 |
| **38** | 82.1 | 63.4 | 86.4 | 84.8 | 4.2 |
| 39 | 83.2 | 63.0 | 87.3 | 85.6 | 4.9 |
| 40 | 84.2 | 62.4 | 88.0 | 86.3 | 5.6 |
| 41 | 85.1 | 61.7 | 88.7 | 87.0 | 6.5 |

Not all the ways to reach 38 are the same. Sink into Stupor and Bridgeworks Battle are spells with a land on the other face, and they come from [Test 8.2](../8.2_new_categories/README.md):

| 38 lands | Plan success | With cards left | Commander on turn 3 | Second Bomb by turn 6 | 3 or more spare lands |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Sink into Stupor and Bridgeworks Battle, in the places of two Others: the proposed deck** | 81.5 | 65.9 | 85.9 | 84.4 | 3.0 |
| Two Forests, in the places of two Others | 82.1 | 63.4 | 86.4 | 84.8 | 4.2 |
| A Forest and an Island, in the places of two Others | 81.8 | 63.1 | 86.1 | 84.6 | 4.2 |
| Two Forests, in the places of two of the new Bombs | 80.2 | 62.0 | 86.3 | 80.4 | 4.2 |
| Sink into Stupor and Bridgeworks Battle in step 7, in place of its two Bombs | 79.6 | 64.4 | 85.8 | 80.0 | 2.9 |
| Two Forests in step 7, in place of its two Bombs | 80.2 | 62.0 | 86.3 | 80.4 | 4.2 |

The proposed deck takes the first one. The lands that take the places of Bombs hardly help, because then the Bombs are missing. The last two rows keep the two answers that leave in step 7. With the two spells that are also lands, that deck needs only 16 new cards and has 15 answers.

To the simulator, all the Others are the same card. So these tables do not say which two should leave, and the owner has to choose them. The two spells that come in are answers. If two answers leave, the deck still has 13. If two slow cards leave, it has 15.

With those two in the deck, more lands take fewer cards, but another Other has to leave for each one:

| Lands, with the two spells that are also lands | Plan success | With cards left | Commander on turn 3 | Second Bomb by turn 6 | 3 or more spare lands |
| --- | ---: | ---: | ---: | ---: | ---: |
| 38: the proposed deck | 81.5 | 65.9 | 85.9 | 84.4 | 3.0 |
| 39: and a Forest, in the place of an Other | 82.7 | 65.8 | 86.8 | 85.3 | 3.5 |
| 40: and two Forests, in the places of two Others | 83.7 | 65.5 | 87.6 | 86.0 | 4.0 |

## The 18 changes, from the one that adds most

Each change was measured twice: on its own in today's deck, and by taking it away from the proposed one. The *mean gain* is the mean of the two, for the two percentages. The mulligan rule goes first because it needs no cards. The last two columns are the deck with that change and all the ones above:

|  | Leaves | Comes in | Why the first one leaves | Price (€) | Mean gain | Plan success | With cards left |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: |
|  | *Today* |  |  |  |  | 63.1 | 45.6 |
|  | *The new mulligan rule* |  |  |  | +1.50 | 64.3 | 49.2 |
| 1 | Lotus Cobra | Birds of Paradise | It gives nothing on a turn without a land | 7.44 | +1.45 | 65.8 | 50.6 |
| 2 | An Other | Applied Geometry | The owner chooses which Other leaves | 0.15 | +1.43 | 67.9 | 52.3 |
| 3 | Kenrith's Transformation | Multiversal Recruitment | It answers a single creature, and 13 answers are enough | 11.01 | +1.42 | 69.8 | 53.8 |
| 4 | An Other | Bridgeworks Battle | The deck needs 38 lands. The owner chooses which Other leaves | 1.24 | +1.42 | 71.4 | 55.5 |
| 5 | Rapid Hybridization | Tyranid Invasion | It answers a single creature, and 13 answers are enough | 0.38 | +1.42 | 72.9 | 56.8 |
| 6 | Gruff Triplets | Biowaste Blob | It costs 6, and it is not one of the cards that the owner keeps | 0.52 | +1.39 | 74.3 | 57.8 |
| 7 | Myriad Landscape | Barkchannel Pathway | It always enters tapped | 5.16 | +1.27 | 75.8 | 59.1 |
| 8 | Explore | Wild Growth | It needs another land in hand | 0.38 | +1.23 | 77.2 | 60.2 |
| 9 | An Other | Sink into Stupor | The deck needs 38 lands. The owner chooses which Other leaves | 7.59 | +1.16 | 78.3 | 61.4 |
| 10 | Littjara Mirrorlake | Willowrush Verge | It always enters tapped | 6.51 | +1.06 | 79.4 | 62.3 |
| 11 | Fanatic of Rhonas | The Earth King | It only makes green, it dies in a board wipe, and 13 ramp pieces are enough | 1.38 | +1.00 | 79.4 | 63.4 |
| 12 | Mosswort Bridge | Waterlogged Grove | It always enters tapped | 0.64 | +0.87 | 80.1 | 64.0 |
| 13 | Planar Genesis | Search for Tomorrow | It needs both colours, and its land enters tapped | 0.12 | +0.86 | 80.9 | 64.6 |
| 14 | Ilysian Caryatid | Irenicus's Vile Duplication | It dies in a board wipe, and 13 ramp pieces are enough | 9.29 | +0.84 | 80.4 | 65.2 |
| 15 | Growth Spiral | Utopia Sprawl | It needs another land in hand, and both colours | 1.44 | +0.57 | 80.6 | 65.1 |
| 16 | Island | Misty Rainforest | It makes one colour, and Misty Rainforest triggers landfall twice | 27.68 | +0.44 | 81.2 | 65.6 |
| 17 | Opt | Serum Visions | It scries only one card | 0.56 | +0.20 | 81.3 | 65.8 |
| 18 | Brainstorm | Portent | On turn 1, it hardly chooses the next cards | 0.39 | +0.19 | 81.5 | 65.9 |

*The prices are the cheapest version of each card on Scryfall, on 30 December 2026: 82 € in all, and 42 € the first twelve.*

The points that each one adds, as the first change and as the last one:

|  | In today's deck: plan success | With cards left | The proposed deck loses without it: plan success | With cards left |
| --- | ---: | ---: | ---: | ---: |
| The new mulligan rule | +1.23 | +3.64 | −2.00 | +3.15 |
| Birds of Paradise | +1.73 | +1.55 | +1.29 | +1.25 |
| Applied Geometry | +2.42 | +1.70 | +0.90 | +0.68 |
| Multiversal Recruitment | +2.41 | +1.70 | +0.90 | +0.68 |
| Bridgeworks Battle | +1.65 | +1.74 | +1.05 | +1.25 |
| Tyranid Invasion | +2.42 | +1.70 | +0.90 | +0.66 |
| Biowaste Blob | +2.36 | +1.66 | +0.89 | +0.66 |
| Barkchannel Pathway | +1.72 | +1.38 | +1.05 | +0.94 |
| Wild Growth | +1.72 | +1.30 | +1.16 | +0.73 |
| Sink into Stupor | +1.36 | +1.50 | +0.78 | +1.00 |
| Willowrush Verge | +1.49 | +1.18 | +0.84 | +0.74 |
| The Earth King | +1.80 | +1.95 | −0.38 | +0.64 |
| Waterlogged Grove | +1.25 | +0.98 | +0.67 | +0.58 |
| Search for Tomorrow | +1.28 | +1.04 | +0.66 | +0.45 |
| Irenicus's Vile Duplication | +1.57 | +1.76 | −0.50 | +0.52 |
| Utopia Sprawl | +1.07 | +0.78 | +0.39 | +0.02 |
| Misty Rainforest | +0.40 | +0.35 | +0.51 | +0.48 |
| Serum Visions | +0.15 | +0.27 | +0.12 | +0.26 |
| Portent | +0.33 | +0.13 | +0.26 | +0.05 |

## The proposed deck, card by card

These would be the 99 cards with the 18 changes. The new ones are in bold:

| Type | Cards |
| --- | --- |
| Land (38) | 11 Forest; 9 Island; Breeding Pool; Command Tower; Dreamroot Cascade; Exotic Orchard; Flooded Grove; Fountainport; Hinterland Harbor; Rejuvenating Springs; Vineglimmer Snarl; Yavimaya Coast; Yavimaya, Cradle of Growth; **Barkchannel Pathway**; **Misty Rainforest**; **Waterlogged Grove**; **Willowrush Verge**; and three that are also spells: Tangled Florahedron, **Sink into Stupor** and **Bridgeworks Battle** |
| Ramp (13) | *One mana:* Sol Ring; **Birds of Paradise**; **Search for Tomorrow**; **Utopia Sprawl**; **Wild Growth**. *Two:* Farseek; Fertile Ground; Nature's Lore; Rampant Growth; Sakura-Tribe Elder; Three Visits; Twitching Doll; and Tangled Florahedron |
| Bomb (23) | *Four mana:* Esika's Chariot; **Applied Geometry**; **Biowaste Blob**; **Irenicus's Vile Duplication**; **Multiversal Recruitment**; **The Earth King**; **Tyranid Invasion**. *The rest:* Access Denied; Awaken the Woods; Deep Forest Hermit; Hornet Queen; Invoke the Ancients; Multiple Choice; Nissa, Ascended Animist; Octomancer; Pest Infestation; Quantum Misalignment; Scute Swarm; Sicarian Infiltrator; Spell Swindle; Sylvan Offering; Tendershoot Dryad; Vivien, Monsters' Advocate |
| Draw (5) | Gitaxian Probe; Ponder; Preordain; **Portent**; **Serum Visions** |
| Other (23) | **Sink into Stupor**; **Bridgeworks Battle**; and 21 of these 24, because the owner has to choose three that leave. *Counterspells and protection:* An Offer You Can't Refuse; Counterspell; Heroic Intervention; Mana Leak; Negate; Three Steps Ahead. *Removal:* Beast Within; Cyclonic Rift; Ezuri's Predation. *Cards that draw:* Garruk, Primal Hunter; Idol of Oblivion; Ohran Frostfang; Rhystic Study; Season of Weaving; Toski, Bearer of Secrets; Up the Beanstalk. *The rest:* Avenger of Zendikar; Combine Chrysalis; Concordant Crossroads; Craterhoof Behemoth; Koma, Cosmos Serpent; Parallel Lives; Rampaging Baloths; Somberwald Beastmaster |

*Tangled Florahedron, Sink into Stupor and Bridgeworks Battle are in two rows, because each of them has two types.*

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
| Both, and Abundant Harvest instead of an Other | 70.4 | 53.8 | 84.1 | 88.3 | 67.8 |
| The five draw cards become cards that do nothing | 63.9 | 51.0 | 80.5 | 82.5 | 58.9 |

| The deck of step 5, but... | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 15 pieces: Into the North and Edge of Autumn instead of the two Bombs | 73.9 | 57.3 | 86.5 | 89.2 | 68.1 |
| 14 pieces: Into the North instead of one Bomb | 74.6 | 58.8 | 85.5 | 89.9 | 70.6 |
| 12 pieces: another Bomb instead of Twitching Doll | 74.7 | 60.4 | 82.7 | 90.6 | 74.7 |
| 11 pieces: the same, and another Bomb instead of Fertile Ground | 74.0 | 60.5 | 80.8 | 90.7 | 76.3 |
| 13 pieces, none of 1 mana except Sol Ring | 73.5 | 58.5 | 84.0 | 90.5 | 72.8 |
| Birds of Paradise is Into the North | 74.3 | 59.3 | 83.8 | 90.3 | 72.7 |
| Fertile Ground is Into the North | 74.9 | 59.8 | 84.2 | 90.3 | 72.8 |
| Tangled Florahedron leaves: a Forest, and Into the North instead of a Bomb | 74.4 | 58.1 | 85.0 | 89.9 | 70.7 |
| A Forest instead of one Bomb | 74.7 | 58.7 | 85.2 | 90.0 | 70.7 |
| Only the four ramp pieces: the other two stay | 73.9 | 57.1 | 86.4 | 89.2 | 68.1 |
| The two Bombs cost 5 | 73.4 | 58.3 | 84.2 | 89.5 | 71.9 |

| The deck of step 5, with this change: | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Only an Other becomes Applied Geometry | 76.4 | 61.0 | 84.3 | 91.3 | 75.8 |
| Only Gruff Triplets becomes Biowaste Blob | 76.3 | 61.0 | 84.3 | 91.3 | 75.7 |
| The two new Bombs cost 5 | 76.5 | 60.9 | 84.4 | 91.6 | 77.7 |
| Rampaging Baloths becomes a Bomb of 4 too | 78.7 | 62.9 | 84.4 | 92.9 | 80.8 |

| The deck of step 6, with this change: | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Only one answer becomes a Bomb of 4 | 78.7 | 62.8 | 84.4 | 92.9 | 80.8 |
| The two new Bombs cost 5 | 78.8 | 62.8 | 84.5 | 93.1 | 82.3 |
| A Forest and a ramp piece (Into the North) instead of the two Bombs | 80.4 | 62.3 | 86.7 | 93.5 | 80.4 |
| Two more answers become Bombs of 4 | 81.2 | 64.7 | 84.6 | 94.4 | 86.5 |

In the proposed deck:

| The proposed deck, but... | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: | ---: | ---: |
| *The proposed deck* | 81.5 | 65.9 | 85.9 | 94.5 | 84.4 |
| The six new Bombs cost 5 | 78.7 | 63.1 | 85.9 | 93.2 | 82.7 |
| Without Misty Rainforest: the Island stays | 81.0 | 65.4 | 85.4 | 94.3 | 84.1 |
| 22 Bombs: Applied Geometry does not come in, and its Other stays | 80.6 | 65.2 | 85.8 | 94.0 | 82.4 |
| Brainstorm stays, instead of Portent | 81.3 | 65.8 | 85.7 | 94.4 | 84.3 |
| The three instants that look for a card stay: Brainstorm, Opt and Planar Genesis | 80.5 | 65.1 | 85.0 | 94.2 | 84.2 |
| Fertile Ground is Into the North | 81.5 | 65.9 | 85.9 | 94.5 | 84.4 |
| Search for Tomorrow is Into the North, or Shared Roots | 82.0 | 66.4 | 86.5 | 94.6 | 84.6 |
| Utopia Sprawl is Into the North, or Shared Roots | 81.9 | 66.3 | 86.5 | 94.7 | 84.6 |
| Search for Tomorrow is Into the North, and Utopia Sprawl is Shared Roots | 82.3 | 66.7 | 87.0 | 94.8 | 84.7 |
| Shared Roots instead of Twitching Doll | 81.5 | 65.9 | 85.9 | 94.5 | 84.4 |
| 15 ramp pieces: Into the North and Edge of Autumn instead of two Bombs | 82.2 | 64.5 | 88.1 | 94.4 | 81.7 |
| 14 ramp pieces: Into the North instead of a Bomb | 82.0 | 65.4 | 87.1 | 94.5 | 83.2 |
| 12 ramp pieces: another Bomb instead of Twitching Doll | 80.7 | 66.0 | 84.4 | 94.5 | 85.5 |
| 11 ramp pieces: the same, and another Bomb instead of Fertile Ground | 79.4 | 65.6 | 82.6 | 94.3 | 86.3 |
| 36 lands: the two Others stay, and the two spells with a land do not come in | 79.7 | 63.6 | 84.5 | 93.5 | 82.9 |
| Two Forests instead of the two spells with a land | 82.1 | 63.4 | 86.4 | 94.8 | 84.8 |
| 39 lands: a Forest instead of a Bomb | 81.8 | 65.2 | 86.8 | 94.6 | 83.3 |
| 39 lands: a Forest instead of an Other | 82.7 | 65.8 | 86.8 | 95.1 | 85.3 |
| Rampaging Baloths becomes a Bomb of 4 too | 82.3 | 66.5 | 86.0 | 95.0 | 86.3 |
| Two answers more become Bombs of 4 | 83.0 | 66.9 | 86.0 | 95.4 | 87.9 |
| Today's mulligan rule | 83.5 | 62.7 | 91.5 | 92.6 | 79.7 |
| 6 cards are only kept with a ramp piece | 83.1 | 65.9 | 87.8 | 94.1 | 83.7 |
| 7 cards also need a land that makes green | 82.0 | 65.9 | 86.4 | 95.0 | 84.8 |

**Conclusion**

- **Plan success goes from 63.1 to 81.5, and success with cards left from 45.6 to 65.9.** The lands and the ramp are the steps that add most.
- **The upgrade should have 38 lands, two more than today,** in the places of two Others. If those two are spells that are also lands, both percentages go up. The owner accepted the number on 30 December 2026, but not yet which two cards come in and which two leave.
- **The new mulligan rule and the first twelve cards give 92% of the gain in plan success,** and 91% of the gain with cards left.
- **With six cards, the rule should always ask for a ramp piece.** It gives 1.6 points of plan success, and success with cards left does not change. Turns 5 and 6 are slightly worse. The steps were played without this part of the rule.
- **A new Bomb has to cost 4.** If the six cost 5, plan success loses 2.9 points.
- **The numbers of cards are balanced.** With 14 or 15 ramp pieces, plan success gains 0.5 or 0.7 points, and success with cards left loses 0.5 or 1.4. With 12, plan success loses 0.9, and with 11, 2.2.
- **A 39th land in place of another Other would still add 1.1 points of plan success,** and it would take 0.1 with cards left. The simulator does not know what the Other is worth, so the study stops at 38.
- **Twitching Doll and Shared Roots give the plan the same.** The owner keeps Twitching Doll, because it is ramp that also makes tokens ([Test 5.4](../5.4_ramp_second_function/README.md)).
- **Search for Tomorrow and Utopia Sprawl are the weakest of the four new ramp pieces here.** With a land searcher of two mana in the place of the first one, plan success gains 0.5 points, and success with cards left 0.5. In the place of the second one, 0.4 and 0.4. With two of them in the places of both, 0.8 and 0.8.
- **Brainstorm, Opt and Planar Genesis are instants that look for a card, and sorceries take their places.** The owner's conclusion about Brainstorm is that its value is to find an answer at instant speed, in the middle or at the end of the game, and the simulator does not measure it. If the three stay, the proposed deck loses 1.0 points of plan success, and 0.8 with cards left.
- **The answers have a price that the simulator does not see.** With 13 instead of 15, there is one in hand by turn 5 in 83.5% of the games instead of 87.8%.

**Limits.** There are no opponents: nobody counters a Bomb or removes the commander. All the Bombs of 4 mana are worth the same here. Utopia Sprawl makes only blue, as if that colour had always been chosen when it entered. And the changes are a proposal: `data/decklist.txt` has not changed.

An earlier version of this test, from 24 December 2026, had ten changes, with Garruk Wildspeaker and Rite of Replication among the new Bombs. They reached 75.0 and 58.9. The rankings of [ramp](../5.1_ramp_ranking/README.md) and [Bombs](../6.1_bomb_ranking/README.md) came later, and this version uses them. The one of 28 December had 17 changes and 36 lands, with Koma, Cosmos Serpent and Twitching Doll among the cards that leave.

Run it with `python tests/8.1_deck_changes/run.py` (about 20 minutes). Add `check`, `steps`, `options`, `lands`, `changes`, `order`, `final` or `types` to run only that part.

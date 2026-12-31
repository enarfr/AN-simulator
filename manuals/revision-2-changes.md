# AN-simulator: From Revision 1 to Revision 2

*The changes between the two revisions of the Adrix and Nev, Twincasters deck, and the next decisions. Updated on 31 December 2026.*

**Revision 1** was the proposal of this study: 18 changes to the owner's deck, and a new mulligan rule. **Revision 2** is the list that the owner decided on 30 December 2026, card by card, with the changes made to it since then. This document has only what is different between the last deck of revision 1 and revision 2, and the [next decisions](#the-next-decisions). It is updated each time that revision 2 changes.

The numbers come from a simulator that plays the first eight turns of the deck, without opponents. The plan is to have the commander in play on turn 3, and to cast a **Bomb**, one of the main threats of the deck, by the end of turn 4. *Plan success* is the percentage of games that do it. *With cards left* is the percentage that do it and still have three or more useful cards in hand.

All the decks play the same 2 million games, with the same shuffles. The margin of a percentage is ± 0.07 points, and less in the comparisons. The program and its tables are in [Test 8.1](../tests/8.1_deck_changes/README.md#from-revision-1-to-revision-2), and the reasons for the other cards of the deck are in [*Tests and results*](test-results.md), which describes the list of 30 December.

## The changes

**The mulligan rule and six cards are different,** and the other 93 cards are the same. The plan works in 84.5% of the games, instead of 81.5%. There are cards left in 67.0%, instead of 65.9%. The mulligan rule gives about half of what the plan gains, and Springleaf Parade is the card that adds most to it.

This table makes the changes one after another. Each one starts from the deck of the row above. The first six give the list of 30 December, and the last two are the changes of 31 December:

|  | Leaves | Comes in | It adds | Plan success | It adds | With cards left |
| --- | --- | --- | ---: | ---: | ---: | ---: |
|  | *Revision 1* |  |  | *81.5* |  | *65.9* |
| 1 | *Six-card hands without ramp* | *A mulligan to five cards* | +1.6 | 83.1 | 0.0 | 65.9 |
| 2 | Utopia Sprawl | Fanatic of Rhonas | +0.3 | 83.4 | +0.3 | 66.2 |
| 3 | Search for Tomorrow | Ilysian Caryatid | +0.3 | 83.8 | +0.3 | 66.5 |
| 4 | Hornet Queen | Springleaf Parade | +0.9 | 84.7 | +0.6 | 67.1 |
| 5 | Deep Forest Hermit | Garruk, Curse Breaker | 0.0 | 84.7 | 0.0 | 67.1 |
| 6 | Tyranid Invasion | Island | +0.1 | 84.8 | −1.0 | 66.1 |
| 7 | Island | Overlord of the Hauntwoods | −0.4 | 84.4 | +0.7 | 66.8 |
| 8 | Island | Forest | +0.2 | **84.5** | +0.2 | **67.0** |

*The points that each change adds are calculated before rounding. An Island comes in with change 6 and leaves with change 7, so the two together put Overlord of the Hauntwoods in the place of Tyranid Invasion.*

![What each change adds. The mulligan rule adds 1.6 points of plan success. Fanatic of Rhonas and Ilysian Caryatid add 0.3 each, to the two percentages. Springleaf Parade adds 0.9 and 0.6. Garruk, Curse Breaker adds nothing. The Island adds 0.1 to the plan, and takes away 1.0 with cards left. Overlord of the Hauntwoods takes away 0.4 from the plan, and adds 0.7 with cards left. The Forest adds 0.2 to the two](figures/changes-01-what-each-one-adds.png)

*Figure 1. What each change adds to the two percentages.*

### The reason for each change

**1. The mulligan rule.** With six cards, the hand always needs two lands and a ramp piece. The rule of revision 1 also kept six cards with three or more lands and a Bomb, and no ramp. Those hands are slow. Without them, the commander is not in play on turn 3 in 12.2% of the games, instead of 14.1%. In exchange there are more mulligans: the opening hand has 6.52 cards on average instead of 6.59, and the plan is done by turn 5 in 94.1% of the games instead of 94.5%.

**2 and 3. Fanatic of Rhonas and Ilysian Caryatid, instead of Utopia Sprawl and Search for Tomorrow.** The first two were already in the owner's deck, and revision 1 took them out. The owner keeps them because in many games there has been a creature with power 4, and then they make four and two mana. The simulator does not count that extra mana, and even so each of them adds 0.3 points to both percentages. Utopia Sprawl stays in reserve, in case the deck wants more cheap ramp. Search for Tomorrow is useful on turn 1, but later it is slow, and a dead card.

The price is that the two creatures die in a board wipe. The ramp ranking ([Test 5.4](../tests/5.4_ramp_second_function/README.md)) scores the mana of each piece and the creatures that it leaves in play, and the mana of Rampant Growth is 100:

| Piece | Score | Without a board wipe | With one after turn 5 |
| --- | ---: | ---: | ---: |
| Ilysian Caryatid | 114 | 189 | 50 |
| Fanatic of Rhonas | 104 | 172 | 46 |
| Utopia Sprawl | 98 | 99 | 98 |
| Search for Tomorrow | 93 | 94 | 93 |

*The score has a board wipe in half of the games. The extra mana of the first two is not in it.*

**4. Springleaf Parade, instead of Hornet Queen.** It costs five mana and not seven, so there is no mana for the Bomb in 1.6% of the games, instead of 2.5%. For the owner, what matters is its tokens: they make mana, and a lot of mana has a very large impact. The simulator does not count that mana. Hornet Queen leaves because of its cost, and because its impact is similar to the one of Deep Forest Hermit, except that its tokens fly. The ranking of Bombs ([Test 6.1](../tests/6.1_bomb_ranking/README.md)) scores what a card puts on the table with the commander in play. Springleaf Parade is 6th of 140 there, with 22.4 points, and Hornet Queen gets 3.8. Springleaf Parade costs 9.21 €.

**5. Garruk, Curse Breaker, instead of Deep Forest Hermit.** Both cost five mana, so to the simulator they are the same. The owner prefers Garruk because he is versatile: he draws cards, and he can finish the game. Deep Forest Hermit has a low impact. In the ranking he is 8th, with 21.5 points, and it is 30th, with 13.4. The other four finishers of the deck, Craterhoof Behemoth, Season of Weaving, Somberwald Beastmaster and Koma, Cosmos Serpent, cost six or more, and one of them is ready by turn 6 in 18.9% of the games. With Garruk there is a finisher in 29.4% ([Test 6.2](../tests/6.2_expensive_cards/README.md)). He costs 1.98 €.

**6. An Island, instead of Tyranid Invasion.** Revision 1 took out an Island for Misty Rainforest, and brought in one more Bomb of four mana. In the owner's list of 30 December, the basics stayed as they were. The commander is not in play on turn 3 in 10.6% of the games, instead of 11.3%. But success with cards left loses 1.0 points, and a second Bomb by turn 6 comes in 83.4% of the games, instead of 84.8%. That is why this land was the first of the next decisions, and change 7 is the answer.

**7. Overlord of the Hauntwoods, instead of an Island.** The owner made this change on 31 December, so the deck has 38 lands again, and 23 Bombs. Success with cards left gains 0.7 points, and a second Bomb by turn 6 comes in 84.6% of the games, instead of 83.4%. The price is a land: the commander is not in play on turn 3 in 11.3% of the games, instead of 10.6%, and the plan loses 0.4 points. With Tyranid Invasion in that place, which costs four mana and not five, it would only lose 0.1. But Overlord puts more on the table: it is 11th in the ranking of Bombs, with 21.1 points, and Tyranid Invasion is 22nd, with 17.6. Among the cards that are not in the deck, only The Theorist, Jace Beleren is higher, and it costs 36.55 €. The simulator does not count two things that Overlord does. It brings a land of every basic type each time that it enters or attacks, or two with the commander in play. And with impending it can be cast for three mana, as an enchantment that becomes a creature after four turns. It costs 8.24 €.

**8. A Forest, instead of an Island.** The 20 basics are now 12 Forests and 8 Islands. [Test 8.3](../tests/8.3_basic_lands/README.md) plays the deck with the 21 ways of splitting them, and pays every spell with its real cost, colours included. The owner's rule is that plan success decides. If several splits are less than 0.2 points apart, the best one is the one that can pay for a counterspell most often:

| Forests | Islands | Plan success | With cards left | {U}{U} on turn 5 | Counterspells that can be paid |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 9 | 11 | 83.79 | 66.25 | 95.9 | 98.2 |
| 10 | 10 | 84.13 | 66.57 | 95.0 | 97.8 |
| 11 | 9 | 84.36 | 66.79 | 94.0 | 97.4 |
| **12** | **8** | **84.52** | **66.95** | **92.8** | **96.8** |
| 13 | 7 | 84.58 | 67.03 | 91.4 | 96.2 |
| 14 | 6 | 84.56 | 67.04 | 89.8 | 95.5 |
| 15 | 5 | 84.45 | 66.98 | 88.0 | 94.7 |
| 16 | 4 | 84.28 | 66.88 | 86.0 | 93.8 |

*Here the percentages have two decimals, because the splits are very close. The last column is the mean of the five counterspells of the deck, if all the blue mana of turn 5 is kept for them.*

![Plan success and the counterspells that can be paid on turn 5, for 0 to 20 Forests. The plan hardly changes between 10 and 16 Forests, and it falls at both ends. The counterspells that can be paid go down with each Island that leaves](figures/changes-02-the-basics.png)

*Figure 2. The 21 ways of splitting the 20 basics.*

13 Forests and 7 Islands give the highest plan. 12 and 8 are only 0.06 points below, and they can pay for more counterspells, so they win. 11 and 9, the basics that there were, are 0.20 points below, on the very limit of the tie. So the change is small, and the deck was already almost at its best point. What it adds comes from the commander, which is not in play on turn 3 in 11.1% of the games, instead of 11.3%. What it costs is blue mana: there is {U}{U} on turn 5 in 92.8% of the games, instead of 94.0%.

If any mana paid for any colour, the plan would work in 86.6% of the games. So no other change in the colours of the lands can add more than 2.1 points. The first of the [next decisions](#the-next-decisions) is another way to win a part of them, and the best split depends on it.

**The three Others that revision 1 left open.** An *Other* is a card that is not a land, a ramp piece, a Bomb or a draw card. Three more of them had to leave, and the owner has chosen which:

- **Avenger of Zendikar** is very strong, and it closes a game in two turns. But it costs seven, it arrives late, and it is hard to get going. The owner is sorry to lose it.
- **Rampaging Baloths** can be explosive with landfall, but it is slow to win by turn 7.
- **Up the Beanstalk** is useful, and it draws cards, but it is slow. It stays in reserve.

To the simulator all the Others are the same card, so this choice does not change the numbers.

### The deck before and after

|  | Revision 1 | Revision 1, new mulligan rule | Revision 2, 30 December | **Revision 2, now** |
| --- | ---: | ---: | ---: | ---: |
| Lands | 38 | 38 | 39 | 38 |
| Bombs | 23 | 23 | 22 | 23 |
| **Plan success** | 81.5 | 83.1 | 84.8 | **84.5** |
| **With cards left** | 65.9 | 65.9 | 66.1 | **67.0** |
| No commander on turn 3 | 14.1 | 12.2 | 10.6 | 11.1 |
| No Bomb on turn 4 | 2.2 | 2.4 | 2.8 | 2.4 |
| No mana for the Bomb | 2.2 | 2.3 | 1.8 | 2.0 |
| The plan by turn 5 | 94.5 | 94.1 | 94.5 | 94.6 |
| A second Bomb by turn 6 | 84.4 | 83.7 | 83.4 | 84.7 |
| Three or more lands to spare on turn 4 | 3.0 | 2.8 | 3.2 | 2.7 |

*The first two rows are numbers of cards, and the others are percentages of the games. All of them have 13 ramp pieces, 5 draw cards and 23 Others. Three cards have two types, and count twice.*

## What the owner has answered

The list of 30 December left six questions. On 31 December the owner answered five of them:

- **The 39th land does not stay.** It is change 7.
- **There are no more spell-lands for now.** They are spells with a land on the other face, and the deck has Sink into Stupor and Bridgeworks Battle. A third one, Disciple of Freyalise in the place of an Island, would leave the plan as it is, and add 1.4 points with cards left.
- **Sicarian Infiltrator stays.** It draws cards, which matters later in the game. On turn 4 it is not bad either: it makes some blockers, and refills the hand. The simulator only sees its cost, and with Tyranid Invasion in its place the two percentages would gain 0.3 points.
- **The owner evaluates the Others.** Each one does something that the simulator does not know, and what matters is what they do in the middle and at the end of the game.
- **Elder Gargaroth and the cards with myriad put much less pressure than the ranking says.** They have no impact when they enter, only when they attack. Elder Gargaroth is versatile, though. The nine of them are apart from the main list of Bombs, as before. Scion of Calamity also has myriad, but it is 20th in that list, because the owner accepted it before. It is not in the deck.

The sixth one, the board wipes, is still open.

## The next decisions

Revision 2 leaves three questions for the owner. When one of them is decided, it moves to the list of changes, with the numbers of the deck after it.

1. **Should a hand of seven cards also need a land that makes green?** The mulligan rule counts lands, ramp pieces and Bombs, but it does not look at colours. In 2.2% of the games, the hand that is kept has seven cards and no land that makes green, for example two Islands, a ramp piece and a Bomb. If those hands went back too, the plan would gain 0.4 points without changing a card, and success with cards left would be the same. The basics depend on this answer. With that rule the deck could do with fewer Forests, and the owner's rule for the basics would choose 10 Forests and 10 Islands: 84.8% and 66.6%, with {U}{U} on turn 5 in 94.9% of the games. The 11 and 9 that there were would give 84.9%, as much as 12 and 8.
2. **Does Crashing Drawbridge come in, and which card leaves?** For the owner, the great difficulty of this deck is to attack with haste, because it is not in its colours. Concordant Crossroads and Crashing Drawbridge are the only two cards that the owner has found. With both, at least one is among the first twelve cards, the ones seen by turn 5, in 23% of the games. With only one of them, it is 12%. To the simulator, Crashing Drawbridge is one more Other. In the place of another Other, nothing changes. In the place of a draw card the plan loses 0.6 points, in the place of a Bomb 0.9, and in the place of a ramp piece 1.1. An Other that is worth little at the table could also leave for a Bomb of four mana, a ramp piece or a draw card, and then the plan would gain between 0.6 and 1.0 points. Utopia Sprawl and Up the Beanstalk are still in reserve.
3. **How often does a board wipe come before turn 6?** The ramp ranking assumes one in half of the games. In revision 2, five ramp pieces die in a wipe: Birds of Paradise, Fanatic of Rhonas, Ilysian Caryatid, Tangled Florahedron and Twitching Doll. In that ranking, Shared Roots, which finds a land for two mana, beats Fanatic of Rhonas if there is a wipe in more than 56% of the games, Ilysian Caryatid in more than 63%, and Twitching Doll in more than 80%. Birds of Paradise is always better.

### What each decision would change

Each row is revision 2 with one change. Decision 3 is not here, because it does not move a card on its own:

| Comes in | Leaves | Decision | Plan success | With cards left | Price (€) |
| --- | --- | --- | ---: | ---: | ---: |
| *Revision 2, now* |  |  | *84.5* | *67.0* |  |
| *A mulligan* | *Seven cards with no green land* | 1 | 84.9 | 66.9 |  |
| Tyranid Invasion | *An Other* | 2 | 85.3 | 67.5 | 0.38 |
| Shared Roots | *An Other* | 2 | 85.5 | 66.9 | 0.31 |
| Utopia Sprawl | *An Other* | 2 | 85.4 | 66.7 | 1.44 |
| Abundant Harvest | *An Other* | 2 | 85.1 | 67.0 | 0.06 |
| Crashing Drawbridge | *An Other* | 2 | 84.5 | 67.0 | 0.83 |
| Crashing Drawbridge | *A Bomb of four mana* | 2 | 83.6 | 66.3 |  |
| Crashing Drawbridge | *A draw card* | 2 | 83.9 | 66.7 |  |
| Crashing Drawbridge | *A ramp piece of two mana* | 2 | 83.5 | 66.9 |  |

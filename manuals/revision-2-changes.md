# AN-simulator: From Revision 1 to Revision 2

*The changes between the two revisions of the Adrix and Nev, Twincasters deck, and the next decisions. Updated on 31 December 2026.*

**Revision 1** was the proposal of this study: 18 changes to the owner's deck, and a new mulligan rule. **Revision 2** is the list that the owner decided on 30 December 2026, card by card. This document has only what is different between the last deck of revision 1 and revision 2, and the [next decisions](#the-next-decisions). It is updated each time that revision 2 changes.

The numbers come from a simulator that plays the first eight turns of the deck, without opponents. The plan is to have the commander in play on turn 3, and to cast a **Bomb**, one of the main threats of the deck, by the end of turn 4. *Plan success* is the percentage of games that do it. *With cards left* is the percentage that do it and still have three or more useful cards in hand.

All the decks play the same 2 million games, with the same shuffles. The margin of a percentage is ± 0.07 points, and less in the comparisons. The program and its tables are in [Test 8.1](../tests/8.1_deck_changes/README.md#from-revision-1-to-revision-2), and the reasons for the other cards of the deck are in [*Tests and results*](test-results.md).

## The changes

**The mulligan rule and five cards are different,** and the other 94 cards are the same. The plan works in 84.8% of the games, instead of 81.5%. There are cards left in 66.1%, instead of 65.9%. The mulligan rule gives about half of what the plan gains, and Springleaf Parade is the card that adds most.

This table makes the changes one after another. Each one starts from the deck of the row above:

|  | Leaves | Comes in | It adds | Plan success | It adds | With cards left |
| --- | --- | --- | ---: | ---: | ---: | ---: |
|  | *Revision 1* |  |  | *81.5* |  | *65.9* |
| 1 | *Six-card hands without ramp* | *A mulligan to five cards* | +1.6 | 83.1 | 0.0 | 65.9 |
| 2 | Utopia Sprawl | Fanatic of Rhonas | +0.3 | 83.4 | +0.3 | 66.2 |
| 3 | Search for Tomorrow | Ilysian Caryatid | +0.3 | 83.8 | +0.3 | 66.5 |
| 4 | Hornet Queen | Springleaf Parade | +0.9 | 84.7 | +0.6 | 67.1 |
| 5 | Deep Forest Hermit | Garruk, Curse Breaker | 0.0 | 84.7 | 0.0 | 67.1 |
| 6 | Tyranid Invasion | Island | +0.1 | **84.8** | −1.0 | **66.1** |

*The points that each change adds are calculated before rounding.*

![What each change adds. The mulligan rule adds 1.6 points of plan success. Fanatic of Rhonas and Ilysian Caryatid add 0.3 each, to the two percentages. Springleaf Parade adds 0.9 and 0.6. Garruk, Curse Breaker adds nothing. The Island adds 0.1 to the plan, and takes away 1.0 with cards left](figures/changes-01-what-each-one-adds.png)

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

**6. An Island, instead of Tyranid Invasion.** Revision 1 took out an Island for Misty Rainforest, and brought in one more Bomb of four mana. In the owner's list, no basic leaves. The commander is not in play on turn 3 in 10.6% of the games, instead of 11.3%. But success with cards left loses 1.0 points, and a second Bomb by turn 6 comes in 83.4% of the games, instead of 84.8%. That is why this land is the first of the [next decisions](#the-next-decisions).

**The three Others that revision 1 left open.** An *Other* is a card that is not a land, a ramp piece, a Bomb or a draw card. Three more of them had to leave, and the owner has chosen which:

- **Avenger of Zendikar** is very strong, and it closes a game in two turns. But it costs seven, it arrives late, and it is hard to get going. The owner is sorry to lose it.
- **Rampaging Baloths** can be explosive with landfall, but it is slow to win by turn 7.
- **Up the Beanstalk** is useful, and it draws cards, but it is slow. It stays in reserve.

To the simulator all the Others are the same card, so this choice does not change the numbers.

### The deck before and after

|  | Revision 1 | Revision 1, new mulligan rule | **Revision 2** |
| --- | ---: | ---: | ---: |
| Lands | 38 | 38 | 39 |
| Bombs | 23 | 23 | 22 |
| **Plan success** | 81.5 | 83.1 | **84.8** |
| **With cards left** | 65.9 | 65.9 | **66.1** |
| No commander on turn 3 | 14.1 | 12.2 | 10.6 |
| No Bomb on turn 4 | 2.2 | 2.4 | 2.8 |
| No mana for the Bomb | 2.2 | 2.3 | 1.8 |
| The plan by turn 5 | 94.5 | 94.1 | 94.5 |
| A second Bomb by turn 6 | 84.4 | 83.7 | 83.4 |
| Three or more lands to spare on turn 4 | 3.0 | 2.8 | 3.2 |

*The first two rows are numbers of cards, and the others are percentages of the games. Both decks have 13 ramp pieces, 5 draw cards and 23 Others. Three cards have two types, and count twice.*

## The next decisions

Revision 2 leaves six questions for the owner. When one of them is decided, it moves to the list of changes, with the numbers of the deck after it.

**The numbers favour two changes together:** Disciple of Freyalise in the place of an Island, and Tyranid Invasion in the place of Sicarian Infiltrator. The plan would work in 85.2% of the games, and 68.0% would have cards left. The deck would still have 39 lands, no Other would leave, and the two cards cost 3.60 €. If the cards left matter more than the plan, the first three decisions together give 84.9% and 68.6%, with 38 lands.

1. **Does the 39th land stay?** With Tyranid Invasion in the place of an Island, the plan loses 0.1 points, and success with cards left gains 1.0. Tyranid Invasion is the best Bomb of four mana that is not in the deck, 22nd in the ranking with 17.6 points, without counting The Theorist, Jace Beleren, which costs 36.55 €. The owner finds it only fine, and Inscription of Insight, which is 28th, good. To the simulator, the two are practically the same.
2. **Does a third spell-land come in?** Sink into Stupor and Bridgeworks Battle are spells with a land on the other face, and there could be another one. Disciple of Freyalise in the place of an Island leaves the plan practically the same, and adds 1.6 points with cards left. As a land, it costs 3 life to enter untapped. Sea Gate Restoration gives almost as much, 84.7% and 67.5%, but it costs 27.38 €. The owner thinks that both can be useful.
3. **Does Sicarian Infiltrator stay?** It is the lowest Bomb of the deck, 110th in the ranking with 6.7 points. Tyranid Invasion in its place costs one mana less, and adds 0.3 points to both percentages. If an Island leaves for a Bomb too, the deck needs two of them, and the other one could be Inscription of Insight.
4. **Which Other could leave next?** Any land, ramp piece, Bomb or draw card in the place of an Other adds between 0.6 and 1.1 points of plan success. The simulator does not know what each Other does, so only the owner can say which of the 23 is worth the least at the table. [Section 8](test-results.md#the-others) of *Tests and results* has them all. The two cards in reserve are part of this question. Utopia Sprawl only helps the plan if an Other leaves for it, and it takes away 0.5 points with cards left. Up the Beanstalk is an Other itself. It draws a card for each spell with a mana value of 5 or more, and revision 2 has 21 of them.
5. **How often does a board wipe come before turn 6?** The ramp ranking assumes one in half of the games. In revision 2, five ramp pieces die in a wipe: Birds of Paradise, Fanatic of Rhonas, Ilysian Caryatid, Tangled Florahedron and Twitching Doll. In that ranking, Shared Roots, which finds a land for two mana, beats Fanatic of Rhonas if there is a wipe in more than 56% of the games, Ilysian Caryatid in more than 63%, and Twitching Doll in more than 80%. Birds of Paradise is always better.
6. **Which other cards count as Bombs?** The ranking keeps nine cards apart until the owner decides: eight with myriad or a similar ability, and Elder Gargaroth. The best three are Broodbirth Viper, with 16.3 points, Giant Space Amoeba, with 15.7, and Elder Gargaroth, with 15.3. They cost five mana, like Sicarian Infiltrator. In its place they would put more on the table, but they would not help the plan.

**The basics are not in this list.** With a Forest in the place of an Island, the two percentages gain 0.2 points. But the best lands, and the best numbers of Forests and Islands, need a test of their own, which the owner has left for later. It is one of the questions for new tests in [section 9](test-results.md#9-what-is-still-open) of *Tests and results*.

### What each decision would change

Each row is revision 2 with one change, or with several. Decisions 5 and 6 are not here, because they do not move a card on their own:

| Comes in | Leaves | Decision | Lands | Plan success | With cards left | Price (€) |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| *Revision 2* |  |  | 39 | *84.8* | *66.1* |  |
| Tyranid Invasion | Island | 1 | 38 | 84.7 | 67.1 | 0.38 |
| Disciple of Freyalise | Island | 2 | 39 | 84.9 | 67.7 | 3.22 |
| Tyranid Invasion | Sicarian Infiltrator | 3 | 39 | 85.1 | 66.4 | 0.38 |
| Tyranid Invasion, Inscription of Insight | Island, Sicarian Infiltrator | 1 and 3 | 38 | 85.0 | 67.3 | 0.56 |
| Disciple of Freyalise, Tyranid Invasion | Island, Forest | 1 and 2 | 38 | 84.6 | 68.4 | 3.60 |
| **Disciple of Freyalise, Tyranid Invasion** | **Island, Sicarian Infiltrator** | 2 and 3 | 39 | **85.2** | **68.0** | 3.60 |
| Disciple of Freyalise, Tyranid Invasion, Inscription of Insight | Island, Forest, Sicarian Infiltrator | 1, 2 and 3 | 38 | 84.9 | 68.6 | 3.78 |
| Forest | *An Other* | 4 | 40 | 85.9 | 65.8 |  |
| Disciple of Freyalise | *An Other* | 2 and 4 | 40 | 85.8 | 67.3 | 3.22 |
| Tyranid Invasion | *An Other* | 4 | 39 | 85.6 | 66.7 | 0.38 |
| Utopia Sprawl | *An Other* | 4 | 39 | 85.5 | 65.6 | 1.44 |

![The same changes, with plan success on one axis and success with cards left on the other. With Disciple of Freyalise and Tyranid Invasion in the places of an Island and Sicarian Infiltrator, both are better](figures/changes-02-the-next-decisions.png)

*Figure 2. The same changes. The dashed lines are revision 2: above them and to their right, both percentages are better.*

# Test 7.4. Which are the best counterspells for this deck?

*Step 7, the answers of turns 5 to 7. It supports the step. Two of its counterspells came into the deck on the next day, and all the tests are in [their index](../README.md).*

**Question.** On 31 December 2026 the owner asked for a ranking of the 20 best counterspells, searched in Scryfall. Access Denied and Spell Swindle are not in it: for the owner they are Bombs, and they are in [Test 6.1](../6.1_bomb_ranking/README.md). Mystic Genesis follows the same rule. Which counterspells stop the most of what matters, with the mana that this deck has left?

**Test.** Scryfall gives 440 green and blue cards that counter or deflect something, and 130 were scored from their text. A program gave the others an optimistic score, and the best of them were read. They only stop one colour or one type, or work only in our own turn, or are worse copies of a card of the list.

> score = the share of the plays that matter that the card stops in the rounds after our turns 4, 5 and 6, plus what else it gives, minus what else it costs. 100 is Counterspell

- **When it can be paid.** Revision 2, as it was on that day, plays 200,000 games, with the mulligan rule of [Test 8.4](../8.4_mulligan_rule/README.md), and the program looks at the mana of each turn, with its colours. A counterspell counts whole if it is paid besides the main play of the turn, the commander or a Bomb. If it can only be paid instead of the second Bomb, it counts from 30 to 70%, and more the more mana is left. Instead of the commander or the first Bomb, it counts from 0 to 35%.
- **What it stops.** 602 cards that the rivals can cast, in four classes: 102 board wipes, 80 that win the game, 350 commanders and 70 that stop our own play, such as removal and counterspells. They weigh 60, 20, 8 and 12%, because the owner wants to counter the board wipes, and beats the creatures in combat. Inside a class, the most played cards in EDHREC weigh more, and those that a rival has the mana for on that turn.
- **What the rival can pay.** The counterspells with a tax look at the mana that is left to a typical rival, with 37 lands, 10 ramp pieces and Sol Ring.
- **What else it gives or costs,** counted in cards. A card is worth 15% of stopping an important play, a card for a rival takes half of that, and the commander costs two cards if it is sacrificed. Creatures for a rival cost nothing, as in the ranking of Bombs.

These weights are assumptions. Each one has limits, and the program repeats the ranking 4,000 times with other values between them.

**What the owner did with it.** On 1 January 2027, Fierce Guardianship came in for Idol of Oblivion, and Arcane Denial for Fertile Ground, a ramp piece. The deck has seven counterspells now, and not five. What the two changes cost is in [From revision 1 to revision 2](../../manuals/revision-2-changes.md). The tables are the ones of 31 December, and "in the deck" is the list of that day.

**Result**

The best 20. "Rank in the variants" is where the card falls in 90% of them. The board wipes that can only be stopped instead of the main play count in part, as in the score:

| Rank | Card | Mana cost | Score | Rank in the variants | Board wipes that it stops (%) | In the deck | Price | Why |
| ---: | --- | --- | ---: | :---: | ---: | :---: | ---: | --- |
| 1 | Mana Drain | {U}{U} | 130 | 1-5 | 64 |  | 47.25 € | The mana of the spell comes back on our next turn. Game Changer |
| 2 | Force of Will | {3}{U}{U} | 125 | 1-6 | 90 |  | 53.28 € | Free with another blue card in hand. Game Changer |
| 3 | Fierce Guardianship | {2}{U} | 117 | 2-8 | 86 |  | 45.77 € | Free with the commander in play. No creatures. Game Changer |
| 4 | Flare of Denial | {1}{U}{U} | 115 | 2-31 | 90 |  | 4.09 € | Free if the commander is sacrificed |
| 5 | Artistic Refusal | {4}{U}{U} | 113 | 2-21 | 58 |  | 0.16 € | The commander and the tokens pay for most of it, and it also draws two and discards one |
| 6 | Arcane Denial | {1}{U} | 108 | 3-21 | 69 |  | 2.35 € | One blue mana is enough. The rival draws two cards, and we draw one |
| 7 | Force of Negation | {1}{U}{U} | 107 | 4-15 | 85 |  | 54.92 € | Free in the turn of a rival with another blue card in hand. No creatures |
| 8 | Swan Song | {U} | 105 | 5-16 | 79 |  | 13.91 € | Enchantments, instants and sorceries. The rival gets a 2/2 with flying |
| 9 | Pact of Negation | {0} | 103 | 3-50 | 66 |  | 13.58 € | Free, but the next turn is for paying {3}{U}{U} |
| 10 | An Offer You Can't Refuse | {U} | 101 | 7-46 | 80 | yes | 3.75 € | No creatures. The rival gets two Treasures |
| 11 | Counterspell | {U}{U} | 100 | 7-14 | 64 | yes | 1.23 € | Any spell, with no conditions |
| 12 | Mana Sculpt | {1}{U}{U} | 98 | 4-23 | 51 |  | 0.75 € | With the commander, a Wizard, the mana of the spell comes back |
| 13 | Three Steps Ahead | {U} | 98 | 4-21 | 51 | yes | 4.03 € | Three mana to counter. Later it also copies a creature, or draws |
| 14 | Wizard's Retort | {1}{U}{U} | 97 | 10-19 | 62 |  | 0.17 € | With the commander, another Counterspell |
| 15 | Wild Unraveling | {U}{U} | 95 | 11-21 | 63 |  | 0.07 € | {U}{U} if a small creature takes two -1/-1 counters |
| 16 | Ice Out | {1}{U}{U} | 94 | 12-23 | 62 |  | 0.08 € | {U}{U} if a token is sacrificed |
| 17 | Long River's Pull | {U}{U} | 94 | 12-44 | 64 |  | 0.41 € | Any spell, but the rival draws a card if it is not a creature |
| 18 | Deprive | {U}{U} | 93 | 14-39 | 64 |  | 0.64 € | A land goes back to our hand |
| 19 | Louisoix's Sacrifice | {U} | 92 | 10-66 | 75 |  | 0.38 € | No creatures. One mana if the commander is sacrificed, or three. It also stops abilities |
| 20 | Abjure | {U} | 91 | 8-94 | 76 |  | 1.66 € | A blue token has to be sacrificed, or the commander |

The other two counterspells of the deck are lower: Negate is 25th, with 88, and Mana Leak is 70th, with 73. All the candidates are in `results.csv`.

How often each cost can be paid besides the commander or a Bomb, in % of the games (`payments.csv`):

| Turn | {U} | {1}{U} | {U}{U} | {2}{U} | {1}{U}{U} | {2}{U}{U} | {3}{U}{U} |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 59 | 24 | 20 | 11 | 9 | 6 | 4 |
| 5 | 83 | 56 | 52 | 31 | 29 | 20 | 16 |
| 6 | 89 | 74 | 70 | 55 | 53 | 40 | 33 |
| 7 | 93 | 83 | 80 | 71 | 69 | 58 | 50 |

**Conclusion**

- **The mana decides.** On turn 5 a counterspell of one mana can be paid besides the main play in 83% of the games, one of two mana in half of them, and one of three in less than a third. That is why the first ten are free, cost one or two mana, or are paid with creatures.
- **The commander makes some cards much better here than in other decks.** With it in play, Fierce Guardianship is free, Wizard's Retort costs {U}{U} and Mana Sculpt gives the mana back. It can pay for Flare of Denial, and the tokens pay for Artistic Refusal, which costs 0.16 €.
- **Mana Leak is the first one to leave.** A rival who casts a board wipe can also pay the {3} in 24% of the cases on turn 4, and in 44% on turn 6 (`taxes.csv`). Arcane Denial costs the same, and it is 6th.
- **From the 14th to the 30th there is little between them.** They are 11 points apart. The first four of them have the effect of Counterspell with a small condition, so the price or the taste of the owner can decide.
- **Bracket 3 allows three Game Changers,** and the deck had two, Rhystic Study and Cyclonic Rift. Fierce Guardianship is the third one, so Mana Drain and Force of Will do not fit now.

**If the weights were others**

- **Only board wipes:** Fierce Guardianship is the first and Force of Negation the third. Negate is 15th, and Spider-Sense 9th.
- **The four classes the same:** the cards that do not stop creatures fall. Fierce Guardianship is 14th, Swan Song 34th, Force of Negation 44th and An Offer You Can't Refuse 43rd.
- **Seven cards are among the best 15 in both cases and in the ranking:** Mana Drain, Force of Will, Fierce Guardianship, Flare of Denial, Artistic Refusal, Arcane Denial and Pact of Negation.
- **Some cards depend a lot on one assumption.** Flare of Denial, Louisoix's Sacrifice and Abjure depend on what it costs to lose the commander, Pact of Negation on the next turn, and An Offer You Can't Refuse and Long River's Pull on what the rival gets. Artistic Refusal depends on how many creatures are left untapped to pay for it.

**Limits.** The simulator has no opponents, so what they cast comes from how popular each card is, and not from the owner's table. What is lost by keeping mana for an answer is one of the assumptions. Each card is scored alone. Two counterspells that need the commander, or another blue card, fail together, and that is not counted. With the mulligan rule that there was before, which is the one of the manuals, the best 20 are the same, in the same order. The prices are those of the cheapest print in Scryfall on 31 December 2026, and for Counterspell the second one, because the first, 0.02 €, looks like a mistake.

Run it with `python tests/7.4_counterspell_ranking/run.py` (about 2 minutes). `check.py` repeats the numbers in other ways: the games are those of Test 5.1 one by one, the mana agrees with a count of the sources in 20,000 hands, and the value of 17 cards agrees with a second program that reads the text of each card and follows one play at a time.

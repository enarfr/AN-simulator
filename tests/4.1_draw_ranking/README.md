# Test 4.1. Which draw card of 0 or 1 mana is the best one on turn 1?

*Step 4, the draw cards of turn 1. It decides the change. The whole study is in [Tests and results](../../manuals/test-results.md#41-which-draw-card-is-best-on-turn-1), and all the tests are in [their index](../README.md).*

**Question.** How much does each draw card of mana value 0 or 1 add to the plan when it is in hand on turn 1, with the real mana of the deck and the real text of the card? Would another one do better than the five of today's deck?

**Test.** 28 cards. Eight were already in the project: the five of the deck, and Consider, Serum Visions and Elven Farsight from [Test 4.2](../4.2_scry_cards/README.md). The other 20 come from a search in Scryfall. Each one is in today's deck with four of its draw cards, and plays the same games as a card that does nothing for the plan. The cards that are not in the deck take the place of Brainstorm.

- **The mana is the real one.** Each card needs its colour, and lands that enter tapped do not pay for it on turn 1.
- **The text is the real one.** Scry, surveil, putting cards back, shuffling, taking a land or a creature, drawing on the next turn and fixing the mana work as each card says (`lib/draw.py`). The player takes the option with the best chance of casting a Bomb by turn 4.
- **The mana of turn 1 pays for one draw card.** With several in hand, the best one goes first. Gitaxian Probe costs no mana, so it can wait: if the land of turn 1 pays for another one, that one is cast, and Probe is cast on turn 2. If not, Probe is cast on turn 1.
- **If a card cannot be cast on turn 1, it is cast later**, when there is mana left.

**Result**

Points that each card adds. The cards of the deck are in bold. The order is the one of the first column of points, *plan success*: the commander and a Bomb in play by turn 4. *With cards left* also asks for 3 or more useful cards in hand. The two columns of *cast on turn 1* come from the deck without other draw cards, and the last two count all the games, also the ones in which the card never comes.

| Rank | Card in hand on turn 1 | Plan success | With cards left | Plan success, if it is the only draw card in hand | If there is another one | Cast on turn 1 | Plan success, if cast on turn 1 | All the games: plan success | All the games: with cards left |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | **Ponder** | +13.9 | +7.7 | +15.3 | +8.2 | 59% | +21.3 | +1.00 | +0.52 |
| 2 | Portent | +13.3 | +6.6 | +15.0 | +6.3 | 59% | +21.3 | +0.91 | +0.39 |
| 3 | **Preordain** | +13.0 | +7.7 | +14.4 | +7.4 | 59% | +19.9 | +0.92 | +0.51 |
| 4 | Serum Visions | +12.1 | +7.1 | +13.7 | +5.6 | 59% | +19.2 | +0.84 | +0.46 |
| 5 | Abundant Harvest | +11.9 | +4.8 | +13.1 | +7.1 | 61% | +18.5 | +0.82 | +0.32 |
| 6 | **Gitaxian Probe** | +10.9 | +1.3 | +11.2 | +9.5 | 100% | +11.1 | +0.97 | +0.06 |
| 7 | Elven Farsight | +10.1 | +2.3 | +11.2 | +5.9 | 61% | +15.3 | +0.71 | +0.13 |
| 8 | Mishra's Bauble | +10.1 | +0.6 | +10.2 | +9.5 | 100% | +10.4 | +0.80 | −0.16 |
| 9 | Urza's Bauble | +10.1 | +0.6 | +10.2 | +9.5 | 100% | +10.4 | +0.80 | −0.16 |
| 10 | Sleight of Hand | +9.9 | +3.7 | +11.3 | +4.3 | 59% | +15.8 | +0.71 | +0.24 |
| 11 | **Opt** | +9.7 | +3.3 | +11.0 | +4.5 | 59% | +15.4 | +0.69 | +0.21 |
| 12 | Consider | +9.7 | +3.3 | +11.0 | +4.1 | 59% | +15.4 | +0.68 | +0.21 |
| 13 | Commune with Beavers | +9.7 | +0.7 | +10.7 | +5.4 | 61% | +15.0 | +0.68 | +0.01 |
| 14 | Careful Study | +9.6 | −2.3 | +11.0 | +4.1 | 59% | +15.3 | +0.68 | −0.14 |
| 15 | Oath of Nissa | +9.5 | +0.5 | +10.6 | +5.3 | 61% | +14.8 | +0.67 | −0.01 |
| 16 | Arcum's Astrolabe | +8.9 | +1.1 | +9.9 | +4.9 | 72% | +12.5 | +0.63 | +0.05 |
| 17 | Adventurous Impulse | +8.9 | −0.5 | +9.9 | +4.9 | 61% | +13.9 | +0.62 | −0.07 |
| 18 | Ancient Stirrings | +8.9 | −2.6 | +9.9 | +5.0 | 61% | +14.6 | +0.61 | −0.24 |
| 19 | Commune with Dinosaurs | +8.6 | −3.2 | +9.6 | +4.8 | 61% | +14.2 | +0.59 | −0.28 |
| 20 | Chromatic Star | +8.2 | +0.4 | +9.3 | +4.0 | 78% | +11.0 | +0.57 | −0.04 |
| 21 | **Brainstorm** | +8.0 | +3.5 | +9.2 | +3.0 | 59% | +12.5 | +0.59 | +0.27 |
| 22 | Seed of Hope | +7.9 | −0.4 | +8.8 | +4.3 | 61% | +12.7 | +0.56 | −0.07 |
| 23 | Commune with Spirits | +7.9 | −2.4 | +8.8 | +4.3 | 61% | +13.1 | +0.55 | −0.22 |
| 24 | Conjurer's Bauble | +7.2 | −0.4 | +8.1 | +3.5 | 78% | +9.6 | +0.51 | −0.05 |
| 25 | Abundant Growth | +7.0 | +0.1 | +7.7 | +3.9 | 61% | +10.2 | +0.49 | −0.03 |
| 26 | Insist | +6.4 | −0.5 | +7.1 | +3.3 | 61% | +9.8 | +0.45 | −0.07 |
| 27 | Reach Through Mists | +6.1 | −0.5 | +7.0 | +2.5 | 59% | +9.6 | +0.43 | −0.07 |
| 28 | Commune with Nature | +2.7 | −3.9 | +3.2 | +0.7 | 61% | +4.4 | +0.21 | −0.30 |

The margin (95%) is 0.2 points or less in the first two columns, up to 0.4 in the other ones of turn 1, and 0.03 or less when all the games count. **The first six places are clear.** After them there are many ties: places 7 to 9, 11 to 15, 16 to 18 and 21 to 23. The four companions of the five cards of the deck include Brainstorm, the weakest one, and that gives them a small advantage, of 0.3 points at most.

What the best cards do together, each deck with its own mulligan:

| Draw cards | Today's deck: plan success | With cards left | Recommended deck: plan success | With cards left |
| --- | ---: | ---: | ---: | ---: |
| The five of today | 63.1 | 45.6 | 66.5 | 52.8 |
| Portent instead of Brainstorm | 63.5 | 45.7 | 66.8 | 52.9 |
| Also Serum Visions instead of Opt | 63.6 | 46.0 | 67.0 | 53.2 |
| Portent and Mishra's Bauble instead of Brainstorm and Opt | 63.6 | 45.3 | 66.9 | 52.5 |
| Portent, Serum Visions and Abundant Harvest instead of Brainstorm, Opt and Gitaxian Probe | 63.4 | 46.2 | 66.8 | 53.4 |

The order of casting, in the hands of today's deck that have two draw cards or more on turn 1. Plan success, and with cards left in brackets:

| Hand on turn 1 | How often | The best one first, and Gitaxian Probe waits | Gitaxian Probe first, and both on turn 1 | The one that sees most cards first |
| --- | ---: | ---: | ---: | ---: |
| Gitaxian Probe and one card of 1 mana | 1.2% | 66.9 (50.4) | 67.8 (52.6) | 66.9 (50.4) |
| Two or more cards of 1 mana | 1.8% | 61.8 (52.9) | 61.8 (52.9) | 60.2 (51.7) |

**Conclusion**

- **Ponder is the best card for turn 1.** It adds 13.9 points if it is in hand, and 21.3 if it is also cast. Portent, Preordain, Serum Visions and Abundant Harvest follow it, also in the recommended deck. With cards left, the first five are the same ones, and Portent is the fourth.
- **Choosing is worth more than drawing.** A card that only draws, such as Reach Through Mists, adds 6.1 points. More than half of what Ponder adds comes from choosing among the three cards that it sees.
- **A second card of 1 mana is worth about half,** because the mana of turn 1 pays for only one. If there is another draw card in hand, Ponder falls from 15.3 to 8.2 points.
- **Gitaxian Probe is the best companion.** It costs no mana, so it only falls from 11.2 to 9.5. In all the games it adds 0.97 points, almost as many as Ponder. The two free Baubles are as good next to another draw card. The three hardly add to success with cards left.
- **Brainstorm hardly chooses.** The two cards that it puts back are the draws of the next two turns, so it does not see more cards than one that only draws. Three quarters of its 8.0 points are what Reach Through Mists gives. The rest comes from having the best card first, and from the ramp that shuffles the library: in about 4 of every 10 games in which it is cast on turn 1, one of the two cards does not come back. It is the weakest of the five for plan success, although with cards left it adds more than Opt and Gitaxian Probe. The owner's conclusion is that its value comes later: in the middle or at the end of the game, it can find an answer at instant speed. The simulator does not measure that.
- **The best change is Portent and Serum Visions instead of Brainstorm and Opt.** It adds 0.5 points of plan success in today's deck, and 0.4 with cards left. It is a small gain: five basic lands in the place of the five draw cards give 3.4 points more of plan success, although 0.4 less with cards left ([4.3_one_mana_draw](../4.3_one_mana_draw/README.md)).
- **Gitaxian Probe can stay.** Abundant Harvest instead of it takes 0.2 points of plan success and gives 0.3 with cards left. Mishra's Bauble is free too, but it leaves fewer useful cards.
- **Letting Gitaxian Probe wait costs almost nothing.** With Probe first, the other card would choose knowing one card more, and those hands would gain 0.8 points of plan success, and 2.2 with cards left. But they are 1.2% of the games, so the deck would only gain 0.01 and 0.03.
- **The best card has to go first.** Casting the one that sees most cards would take 1.6 points from the hands with two or more cards of 1 mana, and 0.03 from the deck.
- **Cards that dig for a land leave fewer useful cards.** Commune with Dinosaurs or Ancient Stirrings add almost 9 points of plan success, but they take 3.2 and 2.6 from success with cards left.
- **The real mana matters.** Blue cards are cast on turn 1 in 59% of the games, green ones in 61%, colourless ones in 78% and free ones always. Elven Farsight, for example, would be fifth if any land paid for anything.

**Checks**

- `check.py` repeats every cast of more than 80,000 games from the text of the 28 cards, with its own program: the hand and the library change only as the text allows, and the option taken is always one of the best. It also tries 15,120 payments with the mana of Chromatic Star and Arcum's Astrolabe. Nothing is wrong.
- It also looks at the order of casting in more than 15,000 games that start with Gitaxian Probe and another draw card. Gitaxian Probe waits in the games in which another one can be cast on turn 1, and in no other. With four wrong orders on purpose, it notices all of them.
- With the old order of casting, the simulator plays the same games as before, one by one, in seven decks of 150,000 games.
- This test brought two changes to the simulator. Brainstorm puts back the land that makes fewer colours when two are worth the same for the plan (0.3% of the games, +0.03 points), and the order of casting is the one of above (1.8% of the games, +0.02 points). The other reports were calculated again with both on 27 December. Today's deck goes from 63.0 to 63.1 there too, and no recommendation changes.

**Limits**

- Only the plan is measured. What a card does later, such as looking at the hand of a rival or finding protection, is not. The 2 life that Gitaxian Probe costs is not counted either.
- Arcum's Astrolabe needs snow mana: the test takes all the basic lands as snow ones.
- Reach Through Mists stands for any blue card that only draws for one mana, and Insist for the green ones.
- Left out: Mystic Remora, which depends on the rivals; Sensei's Divining Top, which asks for mana every turn; and the cards that need a creature or a second payment to draw. Eye of Jace and other cards of Test 6 look at cards but do not draw one, so they are not here either.

**Next steps**

1. Decide which of these cards come in, and whether Brainstorm and Opt leave.
2. Try the cards that only scry or surveil, such as Eye of Jace, with this model.
3. Give the draw cards a value after turn 4, when protection matters more than lands.

Run it with `python tests/4.1_draw_ranking/run.py` (a minute and a half; with the numbers of some parts, such as `run.py 3 5`, only those are played). `check.py` takes a minute and a half. The results are in `results.csv`.

# AN-simulator: Optimization Report

> **Revision 1 of the deck.** This is a copy from 30 December 2026, and it does not change any more. The document in use is [manuals/optimization-report.md](../../manuals/optimization-report.md).

*How many cards of each type the Adrix and Nev, Twincasters deck should play, and which opening hands it should keep. Test 2.1, which was called Test 7 until 28 December 2026. Written on 22 December 2026. Calculated again on 24 December 2026 with the real mana base (the colours of every card, and the lands that enter tapped), on 26 and 27 December 2026 with the real text of the draw spells, and on 27 December 2026 with your three decisions about X spells, Vineglimmer Snarl and blue mana.*

## Summary

The plan of the deck is to have **the commander and a Bomb in play by turn 4** (a Bomb is one of its main threats). With the lands that it has, the plan works today in 63.1% of games. With the deck and the mulligan recommended here it works in 66.4%. What improves most is the hand that is left: the games that complete the plan *and* still have 3 or more useful cards in hand, neither lands nor ramp, go from 45.6% to 52.8%.

**What changes in this version.** The simulator now follows three decisions of yours. An X spell costs 5 mana in all, or 4 if that is all the mana. On turn 1, Vineglimmer Snarl enters tapped if there is nothing to cast with it. And blue mana is the last to be spent, to leave a counterspell open. Success with cards left goes up 0.1 points, and the other rates below stay the same (section 1). So does the recommendation: the numbers of cards, the mulligan and the four cards to take out do not change.

**What the real mana base costs.** Each spell needs its colours, and a land that enters tapped gives no mana until the next turn. That takes 8.1 points of plan success from today's deck and 6.3 from the recommended one (section 1). It also says which ramp pieces to take out, and that asking for a land that makes green helps a little (section 6).

**Cards of each type**

|  | Lands | Ramp | Bombs | Draw | Others | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Today | 36 | 15 | 17 | 5 | 26 | 99 |
| **Recommended** | **37** | **11** | **20** | **5** | **26** | **99** |
| Change | +1 | −4 | +3 | 0 | 0 |  |

Take out Planar Genesis, Growth Spiral, Lotus Cobra and Explore. Put in three Bombs that cost 5 mana or less, and a Forest.

**Mulligan rules:** keep the hand if it has…

| Hand | Today | Recommended |
| --- | --- | --- |
| 7 cards with a Bomb | 2+ lands and 1+ ramp | 2+ lands and 1+ ramp |
| 7 cards without a Bomb | 2+ lands and 1+ ramp | 3 or 4 lands and exactly 1 ramp |
| 6 cards | 2+ lands and 1+ ramp | 2+ lands and 1+ ramp, or 3+ lands and 1+ Bomb |
| 5 cards | 2+ lands and 1+ ramp | 2+ lands, or 1 land and 1+ ramp |
| 4 cards | 2+ lands and 1+ ramp | Any hand |
| *Put back first* | Others | Ramp (keep 1), then lands (keep 3), then Others |

The first mulligan is free, so there are two hands of 7 cards, with the same rule. With 6, 5 or 4 cards, first put cards back and then apply the rule to the ones that are left.

**Final success rates**

| Percentage of games | Today | Recommended | Change |
| --- | ---: | ---: | ---: |
| **Plan success:** commander and a Bomb in play by turn 4 | 63.1 | **66.4** | +3.3 |
| **Success with cards left:** the same, and 3 or more useful cards still in hand | 45.6 | **52.8** | +7.2 |
| Plan completed by turn 5 | 82.3 | 87.8 | +5.5 |
| Second Bomb cast by turn 6 | 58.7 | 71.6 | +12.9 |
| Commander in play on turn 3 | 84.1 | 78.6 | −5.5 |

*Changes are calculated before rounding.*

- **How to read them.** Both success rates come from one model and from the same games; the second one just asks for one more thing. The recommended deck completes the plan in 66.4% of games: in 52.8% with 3 or more useful cards left, and in 13.6% with fewer.
- **What it costs.** The commander is slower. Section 3 explains why the plan still works more often.
- **What comes next.** With four better lands and cheaper Bombs, the same numbers of cards reach 73.0% and 58.8% (section 6).
- **What is still open.** How many ramp pieces to play: from 10 to 12, success with cards left changes by less than 0.7 points. And how many draw spells: with two of the five, both rates would go up 0.9 points, but the simulator does not measure what the others find later in the game (section 4).

## 1. What is being optimized

### The two success rates

- **Plan success.** The commander and a Bomb are in play by turn 4.
- **Success with cards left.** The same, and at the end of turn 4 there are still 3 or more useful cards in hand. A useful card is one that is neither a land nor a ramp piece: a Bomb, a draw spell or one of the Others (the rest of the deck).

The study looks for the highest success with cards left, and gives plan success next to it at every step.

### Why plan success alone is not enough

If only plan success counted, the deck would play more lands and fewer Bombs. This is the best version found with that goal. Its mulligan is stricter too: it asks for a Bomb in every hand of 7 cards, and for ramp in every hand of 5 or more.

|  | Today | Best found for plan success alone | Recommended |
| --- | ---: | ---: | ---: |
| Lands / ramp / Bombs | 36 / 15 / 17 | 41 / 11 / 16 | 37 / 11 / 20 |
| Plan success (%) | 63.1 | 71.8 | 66.4 |
| Success with cards left (%) | 45.6 | 46.1 | 52.8 |
| No useful card left after turn 8 (%) | 49.9 | 61.7 | 43.3 |
| Average opening hand (cards) | 6.60 | 6.07 | 6.46 |

It completes the plan more often, but it has less left to play. The recommended version gives up part of that speed to have cards for the rest of the game.

### How each decision was made

The criteria were agreed before the search, and the study set the exact figures. They apply in this order:

1. **The highest success with cards left wins.**
2. **If two options are less than 0.5 points apart, the one that does better on turns 5 and 6 wins.** This is measured with the average of two other rates, "plan completed by turn 5" and "second Bomb cast by turn 6". That average is higher than the success rates (70.5% today) because it gives the deck more turns, not because the result is better. It only serves to choose between two similar options. If they are less than 0.1 points apart there too, the first criterion decides.
3. **Two limits.** At most 5.3% of games with 3 or more spare lands in hand on turn 4, and an average opening hand of at least 6.4 cards.
4. **The 26 Others and the 5 draw spells stay.** The simulator does not know what the Others do in a real game, or what the draw spells find later, so it must not decide how many there are.

### One deck and one simulator

All the success rates come from the same simulator and the same decklist, card by card, with its real mana and the text of its draw spells:

- **Spells.** Each one needs the mana that it really costs, with its colours. An X spell costs 5 in all, or 4 with exactly 4 mana to spend.
- **Lands.** Each one makes the colours that its text says. A land that enters tapped gives no mana until the next turn. Littjara Mirrorlake, Mosswort Bridge and Myriad Landscape always do. Dreamroot Cascade, Hinterland Harbor and Vineglimmer Snarl depend on the other lands, and the simulator checks it in every game. On turn 1, Vineglimmer Snarl also enters tapped if there is nothing to cast with it.
- **Ramp.** Each piece does what its text says. Nature's Lore brings a land that can be used at once, the one of Rampant Growth enters tapped, and Fanatic of Rhonas only makes green.
- **Draw spells.** Each one does what its text says. Opt and Preordain scry, Ponder puts three cards back in any order or shuffles, and Brainstorm draws three cards and puts two back. The player takes the option with the best chance of casting a Bomb by turn 4 and, if two are equal, the one that is more likely to leave 3 useful cards in hand.

With several lands to choose from, it plays the one that helps most on that turn and the next two. All the versions play the same 2 million games, up to turn 8, so their differences do not come from luck.

New cards are generic. A new Bomb costs 5 mana, one of them green, unless stated otherwise. A new ramp piece costs 2 and makes either colour, and the new land is a Forest. Tangled Florahedron counts as a land and as a ramp piece, so the real list has 27 Others.

A simplified deck, in which every Bomb costs 5, any land pays for anything and a draw spell only draws a card, was used only to search faster and to test how safe the choice is. Its success rates are lower, and only appendix A quotes them.

The simulator has no opponents or combat. It says how often the deck reaches a position, not how often it wins.

### What colours and tapped lands cost

The same games, first without the real mana base and then with each part of it:

| Percentage of games | Today: plan success | Today: with cards left | Recommended: plan success | Recommended: with cards left |
| --- | ---: | ---: | ---: | ---: |
| Any land pays for anything, and at once | 71.2 | 51.7 | 72.8 | 57.9 |
| Only lands that enter tapped count | 66.9 | 48.5 | 69.7 | 55.5 |
| Only colours count | 67.4 | 49.1 | 69.5 | 55.5 |
| **Both, as in a real game** | **63.1** | **45.6** | **66.4** | **52.8** |

- **Colours and tapped lands cost today's deck about 4 points of plan success each,** and 8.1 together.
- **Almost all that tapped lands cost comes from three of them.** With basics in place of Littjara Mirrorlake, Mosswort Bridge and Myriad Landscape, the recommended deck completes the plan 3.3 points more often. The three that only enter tapped sometimes are practically as good as a basic, because they make both colours.
- **The recommended deck loses less, because of the ramp pieces that leave.** In the first version of this report two of the four were your choice, because the simulator could not tell them apart. Now it can. If Rampant Growth and Farseek leave instead of Planar Genesis and Lotus Cobra, the plan works 1.7 points less often ([3.1_color_sources](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/3.1_color_sources/README.md)).

### What the text of the draw spells adds

In the first versions of this report, Ponder and Brainstorm only drew a card, without choosing it. These are the rates with that rule and with the real text, in the same games:

| Percentage of games | Today: plan success | Today: with cards left | Recommended: plan success | Recommended: with cards left |
| --- | ---: | ---: | ---: | ---: |
| Ponder and Brainstorm only draw a card | 62.3 | 44.2 | 65.6 | 51.4 |
| **Real text of the draw spells** | **63.1** | **45.6** | **66.4** | **52.8** |

- **Both decks gain about the same,** because both play the same five spells. That is why the recommendation does not change.
- **The five spells give today's deck 4.4 points of plan success and 1.9 with cards left,** compared with five cards that do nothing for the plan. With the old rules, the simulator said 3.6 and 0.5 ([4.3_one_mana_draw](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/4.3_one_mana_draw/README.md)).
- **An error is corrected too.** From turn 4 on, the scry of Opt and Preordain sent away the Bombs that it saw. The correction changes 3% of the games, almost all of them after turn 4, and adds less than 0.1 points to these rates.
- **On 27 December it was calculated again with two more details.** On turn 1 the best draw spell goes first, so Gitaxian Probe can wait, and Brainstorm puts back the land that makes fewer colours. Together they add less than 0.05 points, and no decision changes ([4.1_draw_ranking](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/4.1_draw_ranking/README.md)).

### What your three decisions change

Until 27 December 2026, an X spell was always cast for 4 mana, Vineglimmer Snarl always showed a card if there was one, and the simulator did not look at which mana was left. This is how you play them, and how the simulator does it now:

- **X spells.** Awaken the Woods, Multiple Choice and Sylvan Offering are cast for 5 mana in all, or for 4 with exactly 4 mana to spend. They do not wait for a fifth mana. Pest Infestation always costs 5, because its X counts twice and it cannot cost 4.
- **Vineglimmer Snarl.** On turn 1, with no draw spell of 1 mana and no Sol Ring in hand, it enters tapped, so that no card is shown. In any other case it enters untapped if there is a Forest or an Island to show.
- **Blue mana.** The generic part of a cost is paid first with colourless and green mana, so that as much blue as possible is left for a counterspell. No spell of the same turn is lost because of it.

These are the rates before and after, with the same games:

| Percentage of games | Today: before | Today: now | Recommended: before | Recommended: now |
| --- | ---: | ---: | ---: | ---: |
| Plan success | 63.1 | 63.1 | 66.4 | 66.4 |
| Success with cards left | 45.5 | 45.6 | 52.7 | 52.8 |
| Plan completed by turn 5 | 82.3 | 82.3 | 87.8 | 87.8 |
| Second Bomb cast by turn 6 | 58.7 | 58.7 | 71.6 | 71.6 |
| No useful card left after turn 8 | 50.7 | 49.9 | 44.3 | 43.3 |

- **A larger X leaves less mana for the other spells,** so there are a few more cards left, on turn 4 and later. It does not delay the plan or the second Bomb.
- **Vineglimmer Snarl hardly matters,** and the order of the mana changes no rate, because nobody casts anything against the deck in the simulator.
- **The recommendation does not change.** Of the 120 decks, 37 / 11 / 20 is still the one with the highest success with cards left, and the mulligan rule is the same.

## 2. The optimization, step by step

The deck and the mulligan depend on each other, so they were searched in turns until neither changed. To make the result easier to follow, this section starts from today's version and adds the four final decisions one at a time.

Each one follows from the one before. Today's deck has more ramp than it needs and too few Bombs, so some cards change (step 1). With less ramp, today's mulligan rejects too many hands, so it has to change too: which cards go back (step 2), what to ask of 7 cards (step 3), and what to accept with fewer (step 4).

| Step | Decision | Plan success | Success with cards left | Commander on turn 3 | Second Bomb by turn 6 | Opening hand |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
|  | Today's deck and mulligan | 63.1 | 45.6 | 84.1 | 58.7 | 6.60 |
| 1 | 4 ramp out, 3 Bombs and 1 land in | 68.0 (+4.9) | 49.7 (+4.1) | 85.7 | 66.1 | 6.36 |
| 2 | Put back ramp and lands before Others | 67.1 (−1.0) | 51.2 (+1.5) | 82.9 | 66.2 | 6.34 |
| 3 | Ask for a Bomb with 7 cards | 67.9 (+0.8) | 51.5 (+0.3) | 81.6 | 68.0 | 6.18 |
| 4 | Accept small hands without ramp | 66.4 (−1.5) | 52.8 (+1.3) | 78.6 | 71.6 | 6.46 |
|  | **Total change** | **+3.3** | **+7.2** | −5.5 | +12.9 | −0.14 |

*Percentage of games; the opening hand is in cards. In brackets, the points gained or lost in that step, calculated before rounding. They depend on the steps that come before.*

![How games end on turn 4 after each step](figures/steps.png)

*Figure 1. How games end on turn 4 after each step. In the blue ones the plan is complete. The others are sorted by the first thing that is missing.*

### Step 1. Deck: fewer ramp pieces, more Bombs

**Plan success 63.1% → 68.0%. Success with cards left 45.6% → 49.7%.**

**Question.** Others and draw spells take 31 places. How should the other 68 be shared between lands, ramp and Bombs?

**Test.** 120 decks, with 32 to 43 lands, 7 to 16 ramp pieces and Bombs in the places that are left.

![Success rates with more lands or more ramp pieces](figures/lands_ramp.png)

*Figure 2. What happens with more lands (left) or more ramp (right) in place of Bombs, always with the final mulligan. The dots mark the best value of each line.*

Lands and ramp make the plan faster, up to 41 lands or 13 ramp pieces. But they take the place of Bombs, and the spare ones stay in hand with nothing to do. That is why success with cards left is best with fewer of them, 37 lands and 11 ramp pieces, and the second Bomb with fewer still.

**Decision.** 37 lands, 11 ramp pieces and 20 Bombs. Of the 120 decks, it is the one with the highest success with cards left. This is the way there, one card at a time and still with today's mulligan:

| Change | Lands / ramp / Bombs | Plan success | Success with cards left |
| --- | --- | ---: | ---: |
| Today's deck | 36 / 15 / 17 | 63.1 | 45.6 |
| Planar Genesis → Bomb | 36 / 14 / 18 | 64.7 | 47.2 |
| Growth Spiral → Bomb | 36 / 13 / 19 | 65.8 | 48.2 |
| Lotus Cobra → Bomb | 36 / 12 / 20 | 66.5 | 49.1 |
| Explore → Forest | 37 / 11 / 20 | 68.0 | 49.7 |

These four are the ramp pieces that add least to the plan (appendix C), and each one has a reason:

- **Planar Genesis** needs both colours on turn 2, and its land enters tapped.
- **Growth Spiral** needs both colours too, and another land in hand.
- **Lotus Cobra** gives nothing in a turn without a land.
- **Explore** needs another land in hand.

The simulator only sees the first turns: a spare Explore or Growth Spiral still draws a card and puts a land into play later in the game.

The last change is also a safety margin. If every Bomb in the deck cost 5 mana, 36 / 12 / 20 would lose 1.0 points of success with cards left against the best deck for that case, and 37 / 11 / 20 only 0.4.

**Consequence.** There is no Bomb in hand in 8.7% of games instead of 10.7%, and the commander is a little faster than before. But today's mulligan asks for a ramp piece in every hand, and now there are fewer of them. It rejects more hands (1.21 mulligans per game instead of 0.87), and the average opening hand falls to 6.36 cards, below the limit of 6.4. So the mulligan has to change too.

### Step 2. Mulligan: put back spare ramp and lands, not Others

**Plan success 68.0% → 67.1%. Success with cards left 49.7% → 51.2%.**

**Question.** With hands of 6 cards or fewer, some cards go to the bottom of the library. Which ones? Today, Others go first.

**Test.** The 120 possible orders, each with 7 ways of setting cards aside.

**Decision.** Set aside 3 lands, 1 ramp piece and 1 Bomb, if you have them. Put back the rest in this order: ramp, lands, Others, draw spells and Bombs. Among the lands, first the ones that enter tapped and the ones that make a colour that you already have.

**Consequence.** The hand keeps cards to play. An Other counts as a useful card on turn 4, while a second ramp piece or a fourth land does not. In exchange there is less mana: the commander is in play on turn 3 in 82.9% of games instead of 85.7%, and plan success falls 1.0 points.

### Step 3. Mulligan: ask for a Bomb with 7 cards

**Plan success 67.1% → 67.9%. Success with cards left 51.2% → 51.5%.**

**Question.** Should the opening hand have a Bomb?

**Test.** Every possible hand of 7 cards: what happens if it is kept, against what happens after a mulligan.

![Success with cards left of each opening hand](figures/hands.png)

*Figure 3. Success with cards left (%) of each first hand of 7 cards, if it is kept. Taking a mulligan gives 45%: blue hands are better than that, and red ones are worse. The black line surrounds the hands that the new rule keeps.*

**Decision.** Keep 7 cards with 2 or more lands, 1 or more ramp pieces and a Bomb. There is one exception: hands with 3 or 4 lands and exactly 1 ramp piece are kept without a Bomb, because they give 56% and 52%, more than a mulligan. The second hand of 7 cards uses the same rule: asking for less there gives practically the same success rates, but fewer second Bombs.

The line also includes five rare hands that are worse than a mulligan. Rejecting them would add 0.1 points of success with cards left and take away 0.8 of plan success, so the simpler rule stays.

**Consequence.** There is no Bomb in hand in 4.9% of games instead of 6.9%. But more hands are rejected: 1.45 mulligans per game, and an average opening hand of 6.18 cards. That is again below the limit, so the small hands have to ask for less.

### Step 4. Mulligan: accept small hands without ramp

**Plan success 67.9% → 66.4%. Success with cards left 51.5% → 52.8%.**

**Question.** What is enough to keep a hand of 6, 5 or 4 cards?

**Test.** 23,520 combinations of rules for hands of 7, 6 and 5 cards with the simplified deck, and 128 of them again with the real one.

**Decision.**

- **6 cards:** 2+ lands and 1+ ramp, or 3+ lands and 1+ Bomb.
- **5 cards:** 2+ lands, or 1 land and 1+ ramp.
- **4 cards:** any hand.

**Consequence.** After the first mulligan, which is free, each one costs a card. That is why a slower hand is better than a smaller one. The average opening hand goes back to 6.46 cards, within the limit, and turns 5 and 6 improve: the second Bomb arrives by turn 6 in 71.6% of games instead of 68.0%. In exchange, the commander is in play on turn 3 in only 78.6% of games, and plan success falls 1.5 points.

This is the step that costs most plan success, and the one to reconsider if turn 4 matters most to you. There is an option in between: always ask for ramp with 6 cards. Success with cards left stays at 52.6% and plan success goes back to 67.8%. It was not chosen because it does a little worse on turns 5 and 6, and because its average opening hand, 6.37 cards, is just below the limit.

### What the deck and the mulligan give separately

|  | Plan success | Success with cards left |
| --- | ---: | ---: |
| Today's deck and mulligan | 63.1 | 45.6 |
| New deck, today's mulligan | 68.0 | 49.7 |
| Today's deck, new mulligan | 64.3 | 49.2 |
| **New deck and new mulligan** | **66.4** | **52.8** |

- **The mulligan gives half of the improvement** in success with cards left (3.6 of 7.2 points), and it needs no new cards.
- **The new deck gives the other half.** With the new mulligan, it completes the plan 2.1 points more often than today's deck, and casts a second Bomb by turn 6 in 71.6% of games instead of 64.1%.

## 3. Why the plan works more often with a slower commander

The commander is in play on turn 3 in 78.6% of games instead of 84.1%, and without it the plan practically never works. One would expect fewer successes. But the plan can fail in three ways, and the other two are now less common:

| Percentage of games | Today | Recommended | Change |
| --- | ---: | ---: | ---: |
| The commander is not in play on turn 3 | 15.9 | 21.4 | +5.5 |
| The commander is in play, but there is no Bomb in hand | 10.7 | 4.1 | −6.5 |
| There is a Bomb in hand, but not the mana for it | 10.3 | 8.1 | −2.3 |
| **The plan is completed** | **63.1** | **66.4** | **+3.3** |

*Changes are calculated before rounding.*

Of every 100 games, 5.5 more fail because of the commander and 8.8 fewer because of the Bomb or its mana. That is why plan success goes up 3.3 points.

The slower games are the ones that start with 6 or 5 cards, which are now more common:

| Cards kept | Games (%) | Commander on turn 3 (%) | Plan success (%) | Success with cards left (%) |
| --- | ---: | ---: | ---: | ---: |
| 7 | 77.8 → 61.0 | 85.2 → 88.2 | 65.3 → 76.1 | 52.1 → 65.5 |
| 6 | 11.7 → 25.1 | 84.9 → 68.7 | 64.3 → 56.2 | 34.9 → 41.4 |
| 5 | 5.5 → 12.8 | 83.9 → 56.0 | 58.6 → 43.9 | 16.3 → 19.1 |
| 4 or 3 | 5.0 → 1.2 | 65.3 → 38.4 | 31.2 → 26.6 | 1.8 → 3.3 |

*Each cell goes from today to the recommended version.*

There are fewer hands of 7 cards, but they do better in everything. Hands of 6 or 5 cards complete the plan less often, but more of them do it with cards left. And almost no game starts with 4 cards or fewer.

## 4. What the result depends on

Each row changes one thing in the recommended version. With another number of Others or draw spells, the deck is the best one found for that case:

| If… | Lands / ramp / Bombs | Plan success | Success with cards left |
| --- | --- | ---: | ---: |
| **Recommended:** new Bombs cost 5, 26 Others, 5 draw spells | 37 / 11 / 20 | **66.4** | **52.8** |
| The new Bombs cost 4 | 37 / 11 / 20 | 69.1 | 55.4 |
| The new Bombs cost 6 | 37 / 11 / 20 | 63.4 | 50.8 |
| Basics replace the three lands that always enter tapped | 37 / 11 / 20 | 69.7 | 55.6 |
| There are 20 Others | 38 / 11 / 25 | 70.9 | 55.0 |
| There are 32 Others | 36 / 10 / 16 | 59.4 | 48.8 |
| There are 2 draw spells, Ponder and Preordain | 39 / 10 / 22 | 67.3 | 53.7 |
| There are no draw spells | 39 / 10 / 24 | 66.6 | 53.3 |
| Only the first two changes of step 1 are made (13 ramp pieces) | 36 / 13 / 19 | 65.5 | 51.5 |

- **The new Bombs have to be cheap.** With the commander in play on turn 3, a Bomb that costs 4 can be cast on turn 4 even if the fourth land does not arrive. One that costs 6 usually has to wait. In this report, a *cheap Bomb* costs 4 or less. Today's deck has two, Scute Swarm and Esika's Chariot, and three more that can be cast for 4: Awaken the Woods (X = 2), Multiple Choice (X = 3) and Sylvan Offering (X = 3).
- **Three lands matter as much as the whole new deck.** Basics in place of the three that always enter tapped add 3.3 points of plan success. All the changes of section 2 together add 3.3.
- **The 26 Others are what limits the deck most.** With 20, plan success goes up 4.4 points, because most of the free places go to Bombs. Whether that is worth it depends on what those six cards do in a real game.
- **Two draw spells would be enough for this plan, but the difference is small.** If only Ponder and Preordain stay, both rates go up 0.9 points. With none, plan success is practically the same and success with cards left goes up 0.5 (with the old rules, 1.9). The five stay because the simulator does not measure what they find later in the game, such as protection. If you need the places, the first to leave are Gitaxian Probe, Opt and Brainstorm.
- **The number of ramp pieces is still under review.** It is not a strong result: from 10 to 12 pieces, success with cards left changes by less than 0.7 points, and with 13 it loses 1.3. What is clear is that 15 are more than this plan needs.

## 5. What one more card of each type adds

Each row puts one more card of that type in place of an Other. The figures are points gained or lost:

| One more… | Today: plan success | Today: with cards left | Recommended: plan success | Recommended: with cards left |
| --- | ---: | ---: | ---: | ---: |
| Basic land | +1.8 | +0.5 | +1.5 | +0.4 |
| Ramp piece of 2 mana | +0.7 | −0.3 | +1.6 | +0.5 |
| 5-mana Bomb | +1.4 | +0.8 | +0.7 | +0.5 |
| 4-mana Bomb | +2.4 | +1.7 | +1.7 | +1.5 |
| Draw spell | +0.4 | −0.1 | +0.4 | −0.1 |

- **Today's deck asks for Bombs.** One more ramp piece takes away success with cards left.
- **The recommended deck is balanced.** A land, a ramp piece and a 5-mana Bomb add between 0.4 and 0.5 points of success with cards left, so no swap between them gains much.
- **The ramp piece of this table is a good one:** it makes either colour and needs nothing else, unlike the four that leave. In the recommended deck it gives 0.8 points more of plan success than a 5-mana Bomb, and the same with cards left, but it does worse on turns 5 and 6. That is why the criteria still prefer the Bomb.
- **The draw spell of this table only draws a card.** Ponder and Preordain also choose it, and that is worth more: each one gives today's deck about 1 point of plan success and 0.5 with cards left (appendix C).
- **A cheap Bomb is the best card to add,** in both decks and for both rates.

To estimate a swap, subtract one row from another.

## 6. Next steps

### Improvements that are already measured

This study decided how many cards of each type to play, not which ones. Choosing the lands and the Bombs well gives more plan success than all the changes in section 2. Each row adds one change to the previous ones:

| Change | Plan success | Success with cards left |
| --- | ---: | ---: |
| Recommended version | 66.4 | 52.8 |
| 1. Four lands that enter untapped: Willowrush Verge, Waterlogged Grove and Barkchannel Pathway instead of the three that always enter tapped, and Misty Rainforest instead of an Island | 70.6 (+4.2) | 56.4 (+3.6) |
| 2. The three new Bombs cost 4 mana instead of 5 | 73.0 (+2.4) | 58.8 (+2.4) |
| 3. Hands of 7 cards also need a land that makes green | 73.1 (+0.2) | 58.7 (−0.1) |
| 4. Hands of 6 cards always need a ramp piece | 74.8 (+1.7) | 58.7 (0.0) |

The first two need new cards, and the simulator only sees what those cost and which colours they need or make. The last two are free, because they only change which hands you keep. The third one follows from the colours: on turn 2, every ramp piece except Sol Ring needs green. With the cards of the recommended version, it gives 66.9% and 52.8%, and turns 5 and 6 improve by 0.5 points. By the criteria of section 1 it is better than the recommended rule, so it is worth adding if you do not mind one more thing to remember. The fourth one is the option described in step 4: more speed on turn 4 in exchange for slightly worse turns 5 and 6.

**What came after.** The study goes on in [Tests and results](test-results.md). It takes this mulligan rule, and then it chooses real cards, one type at a time: the lands, the draw spells, the ramp, the Bombs and the answers. Its [last section](test-results.md#8-the-proposed-deck) has how many cards of each type it proposes, and the ranking of each type. Your answers settled two ideas of the first version of this report:

- **A Bomb of 4 mana in place of Hornet Queen.** It would add 1.9 points of plan success and 1.5 with cards left, but Hornet Queen stays.
- **Creatures of 1 mana that make mana.** Three of them in place of ramp pieces of 2 mana would add 3.1 and 2.9, but they do not bring a land, and they die in a board wipe. Only Birds of Paradise comes in, because it makes both colours. The other new pieces of 1 mana survive a wipe: Wild Growth, Utopia Sprawl and Search for Tomorrow.

### What to optimize next

Some ideas of the first versions are already done: which ramp pieces to play ([5.1_ramp_ranking](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/5.1_ramp_ranking/README.md)), which draw spells ([4.1_draw_ranking](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/4.1_draw_ranking/README.md) and [4.2_scry_cards](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/4.2_scry_cards/README.md)), and how good each Bomb is ([6.1_bomb_ranking](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/6.1_bomb_ranking/README.md)). These are left:

1. **The numbers of cards, with the new ones.** This search used generic Bombs of 5 mana and the ramp of today, and it may be too hard on ramp. A spare piece counts as a useless card, and extra mana cannot go into larger X spells or into casting the commander again. If the landfall of late ramp counts, 12 or 13 pieces are the best number ([5.2_landfall_ramp](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/5.2_landfall_ramp/README.md)), and the proposed deck plays 13. With the cards of this report there is also a more cautious version with 13: change only Planar Genesis and Growth Spiral for two Bombs, and always ask for ramp with 6 cards. It gives 66.4% plan success and 51.2% with cards left.
2. **The basics.** In today's deck, 13 Forests and 8 Islands instead of 11 and 10 already add 0.3 points of plan success ([3.1_color_sources](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/3.1_color_sources/README.md)). The best numbers have not been searched for together with the new lands.
3. **Protection for the plan.** Nobody removes the commander in the simulator. The deck has 10 protection or removal cards that cost 3 or less, and one is in hand in 59% of the games that complete the plan. With a chance of losing the commander or the Bomb, the search could say how many of the 26 Others should be protection. They are a quarter of the deck, and this study has not touched them.
4. **The Bombs with real mana.** The ranking gives a value to each one, but with perfect mana. The next one can use this mana base.
5. **Real games.** Note the cards kept, the turn of the commander and of the first Bomb, and the useful cards in hand on turn 4. With 30 games the margin is ±17 points, and with 100, ±9. That is enough to find a large error in the simulator, not to choose between two similar decks.

## Appendix

### A. Method and checks

**Search.** The first search used the simplified deck: every Bomb costs 5, every ramp piece costs 2, any land pays for anything and a draw spell only draws a card, so its results can be calculated exactly. It compared 23,520 mulligan rules and 237 decks in turns, from three very different starting decks, and always ended in the same place. The search was then repeated with the real mana base and the real draw spells, for 120 decks and 128 rules. The recommended deck has the highest success with cards left with the real mana, and it is one of the four that stay within 0.5 points of the best in both cases. Of the other three, 38 / 10 / 20 is as good on turns 5 and 6, but it has 0.2 points less of success with cards left. The other two, 38 / 11 / 19 and 39 / 10 / 19, do worse on those turns. The deck 37 / 10 / 21 does better on them, but it loses 0.6 points in the simplified deck.

**What the text of the cards leaves open.** The simulator assumes a table of four. The life of Breeding Pool is always paid. Exotic Orchard makes each colour in 7 of 8 games. The abilities of Fountainport, Littjara Mirrorlake, Mosswort Bridge and Myriad Landscape are not used.

**Lower figures in other documents.** The simplified deck completes the plan less often (61.7% with the recommended version), because it ignores that Sol Ring and some Bombs are cheaper. The tests before this study used it, and gave about 61% for today's deck. The first version of this report, without colours or tapped lands, gave 70.3% for today's deck and 71.9% for the recommended one. The second version, in which Ponder and Brainstorm still only drew a card, gave 62.3% and 65.6%.

**Precision.** With 2 million games, each success rate has a margin of ±0.07 points (95%). Differences between versions are more precise, because they all play the same games.

**Checks.**

- Without your three decisions, the simulator plays the same games as before them, one by one: 1.5 million were compared. In the same way, with the old rules of the draw spells and without colours or tapped lands, it played those of the first version, except for the corrected error and when Gitaxian Probe waits for turn 2. The simplified deck still gives the same results as the exact calculation.
- `tests/4.3_one_mana_draw/check.py` looks at every draw spell of more than 80,000 games. The hand and the library only change as the text of the card allows, and the option taken is always one of the best. `independent.py`, another program that plays the whole plan, gives the same rates.
- `tests/3.1_color_sources/check.py` repeats 6,000 games with another program and its own table of the cards. It finds no illegal play, no spell left in hand that could be paid, and no payment that could have left more blue mana.
- The table of colour sources of Frank Karsten, used by many players, comes out again: 17 of its 19 numbers are the same, and the other two differ by one ([3.1_color_sources](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/3.1_color_sources/README.md)).

### B. Names and files

The study is in `tests/2.1_deck_optimization/deck-optimization.ipynb`, and the simulator in `lib/optimization.py`, with the rules of the mana in `lib/mana.py` and those of the draw spells in `lib/draw.py`. What each card costs, makes, needs or draws is read from its text by `lib/cards.py`. The tables use these short names:

| In this report | Column in the tables |
| --- | --- |
| Plan success | `T4` |
| Success with cards left | `T4g3` |
| Plan completed by turn 5, and second Bomb cast by turn 6 | `T5`, `B2` |
| The average of those two (turns 5 and 6) | `tie` |
| Commander in play on turn 3 | `C3` |

All the versions quoted in this report are in `tests/2.1_deck_optimization/report.csv`, and the table on colours and tapped lands in `mana.csv`, in the same folder. Each of the other tables of that folder is explained in the cell of the notebook that writes it.

### C. What each card of today's deck adds

Points gained with each card in place of an Other, with the new mulligan:

| Cards | Mana | Plan success | Success with cards left |
| --- | ---: | ---: | ---: |
| Sol Ring | 1 | +3.7 | +1.5 |
| Breeding Pool | – | +3.1 | +1.7 |
| Scute Swarm and Esika's Chariot | 3 or 4 | +2.4 to +2.5 | +1.9 to +2.1 |
| Sylvan Offering, Multiple Choice and Awaken the Woods | 5 (or 4) | +2.3 to +2.4 | +1.9 |
| The other eight lands that make both colours | – | +1.8 to +2.2 | +0.6 to +1.0 |
| Forest and Yavimaya, Cradle of Growth | – | +2.0 | +0.8 |
| Tangled Florahedron | 2 | +1.9 | +1.1 |
| Island | – | +1.7 | +0.6 |
| Three Visits and Nature's Lore | 2 | +1.5 | +0.3 |
| Fountainport | – | +1.4 | +0.3 |
| Twitching Doll, Ilysian Caryatid, Farseek, Fertile Ground, Sakura-Tribe Elder, Rampant Growth | 2 | +1.2 to +1.3 | +0.1 to +0.2 |
| The other ten Bombs of 5 mana | 5 | +1.1 | +0.7 |
| Fanatic of Rhonas | 2 | +1.1 | −0.1 |
| Ponder | 1 | +1.0 | +0.5 |
| Gitaxian Probe | 0 | +0.9 | 0.0 |
| Preordain | 1 | +0.9 | +0.5 |
| Mosswort Bridge | – | +0.9 | −0.1 |
| Lotus Cobra | 2 | +0.8 | −0.4 |
| Opt | 1 | +0.7 | +0.2 |
| Invoke the Ancients | 5 | +0.6 | +0.4 |
| Littjara Mirrorlake | – | +0.6 | −0.4 |
| Explore and Growth Spiral | 2 | +0.5 to +0.6 | −0.4 to −0.3 |
| Brainstorm | 1 | +0.6 | +0.2 |
| Myriad Landscape | – | +0.3 | −0.6 |
| Planar Genesis | 2 | +0.2 | −0.7 |
| Hornet Queen | 7 | −0.2 | −0.1 |

The simulator only sees the type and the mana of a card, and the text of the draw spells. Two cards with the same ones come out equal, even if one of them is much better in a real game.

### D. Trying another change

The notebook takes about 14 minutes. To try a single change, run this from the repository root:

```python
from lib.optimization import B, D, L, O, R, real_deck, rule_policy, simulate, summary

seven = [{"L": 2, "R": 1, "B": 1}, {"L": 3, "Lmax": 4, "R": 1, "Rmax": 1}]
six = [{"L": 2, "R": 1}, {"L": 3, "B": 1}]
five = [{"L": 2}, {"L": 1, "R": 1}]
rule = rule_policy((seven, seven, six, five, {}), n_mulligans=4,
                   priority=(R, L, O, D, B), hold={"L": 3, "R": 1, "B": 1})

# Planar Genesis and Growth Spiral out, a Bomb of 5 mana and one of 4 with both colours in.
# An Island out, Waterlogged Grove in
deck = real_deck(["Planar Genesis", "Growth Spiral", "Island"],
                 ["B", ("B", 4, "GU"), "Waterlogged Grove"], real_costs=True)
print(summary(simulate(deck, rule)))
```

It prints 67.1% plan success (`T4`) and 52.9% success with cards left (`T4g3`), give or take 0.1 points. New cards go by name if they are in `data/candidates.txt`. To use another one, add its name there and run `python -m lib.cards`.

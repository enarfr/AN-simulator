# AN-simulator: Tests and Results

*How many cards of each type the Adrix and Nev, Twincasters deck should play, which hands it should keep, and which cards could change. Updated on 27 December 2026.*

This document brings together all the tests in this repository, and tells them as one story: how to get from today's deck to one that follows its plan more often. To read it, you only need to know how to play Magic. How the simulator works is explained in another document, the [Simulation manual](simulation-manual.md). Each of the two can be read without the other.

If you only want the answer, it is in the summary. Section 1 has what you need to understand the tables. Sections 2 to 6 are the tests, one question after another. Section 7 lists what is still to be decided, and section 8 says where everything is.

| | |
| --- | --- |
| **The answer** | [Summary](#summary) |
| **To understand it** | [1. Before starting](#1-before-starting) |
| **The tests** | [2. What stops the plan today?](#2-what-stops-the-plan-today) · [3. How many cards of each type?](#3-how-many-cards-of-each-type) · [4. Which hands are worth keeping?](#4-which-hands-are-worth-keeping) · [5. What do colours and tapped lands cost?](#5-what-do-colours-and-tapped-lands-cost) · [6. Which cards come in, and which leave?](#6-which-cards-come-in-and-which-leave) |
| **What is left** | [7. What is still open](#7-what-is-still-open) · [8. Where everything is](#8-where-everything-is) |

## Summary

The deck wants its commander in play on turn 3 and, by the end of turn 4, a **Bomb**: one of its main threats. The tests have played millions of games to see how often this works. With today's deck, it works in **63.1%** of them. With ten changes and another way of choosing the opening hand, it would work in **74.9%**, and there would also be more cards left to play. Figure 1 compares today's deck with the two that come out of the tests.

![The four main percentages of today's deck, the Test 7 deck and the proposal. The proposal is the best in all four](figures/results-01-three-decks.png)

*Figure 1. Today's deck, the one that Test 7 recommends, and the proposal, which adapts it to how the owner plays.*

**How many cards of each type**

| | Lands | Ramp | Bombs | Draw | Others | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Today | 36 | 15 | 17 | 5 | 26 | 99 |
| Test 7, the best numbers | 37 | 11 | 20 | 5 | 26 | 99 |
| **The proposal** | **37** | **13** | **22** | **5** | **22** | **99** |

**Which hands to keep.** This is what a hand needs to be kept, with today's rule and with the one that Test 7 recommends. The tests call the second one the *new hands*:

| Cards | Today | Recommended |
| --- | --- | --- |
| 7, with a Bomb | 2 or more lands, and ramp | 2 or more lands, and ramp |
| 7, without a Bomb | 2 or more lands, and ramp | 3 or 4 lands, and exactly 1 ramp piece |
| 6 | 2 or more lands, and ramp | 2 or more lands and ramp, or 3 or more lands and a Bomb |
| 5 | 2 or more lands, and ramp | 2 or more lands, or 1 land and ramp |
| 4 | 2 or more lands, and ramp. If not, 3 cards | Any hand |
| *What goes to the bottom first* | Others | Ramp (keep 1), then lands (keep 3), then Others |

**What the tests say, in five answers**

- **What stops the plan is mostly a missing land,** and after that, a missing Bomb. More ramp would hardly help ([section 2](#2-what-stops-the-plan-today)).
- **The deck has more ramp than it needs, and too few Bombs.** The best numbers are 37 lands, 11 ramp pieces and 20 Bombs. If ramp also has to trigger landfall, 12 or 13 pieces are just as good ([section 3](#3-how-many-cards-of-each-type)).
- **The recommended way of choosing hands costs nothing,** and it gives half of what Test 7 gains in success with cards left. It accepts slower hands to avoid small ones ([section 4](#4-which-hands-are-worth-keeping)).
- **Three lands that always enter tapped cost 3.4 points of plan success,** about as much as all of Test 7 gives. They are Littjara Mirrorlake, Mosswort Bridge and Myriad Landscape ([section 5](#5-what-do-colours-and-tapped-lands-cost)).
- **A new Bomb should cost four mana.** Which one it is matters less for the plan ([section 6](#6-which-cards-come-in-and-which-leave)).

**What is not decided.** The ten changes are a proposal that the deck's owner has not accepted yet, and the decklist has not changed. One of the five new Bombs, Garruk Wildspeaker, has already been ruled out, so another 4-mana Bomb has to take its place. The rule for the hands is only a recommendation too. It needs no new cards, so it can be tried in the next game.

**What the percentages mean.** They say how often the deck gets into position when nobody is in the way. They do not say how many games it wins.

## 1. Before starting

### 1.1 The deck and its plan

The commander is *Adrix and Nev, Twincasters*. It costs four mana, {2}{G}{U}, and while it is in play, every effect that makes tokens for its player makes twice as many. So the deck wants to have it in play soon, and to follow it with cards that make many tokens:

| Turn | What the plan needs |
| :---: | --- |
| 1 | A land, and a cheap draw spell if there is one |
| 2 | A land and a ramp piece |
| 3 | A land, and the **commander**: three lands and the ramp piece pay for its four mana |
| 4 | A land, and a **Bomb**, which already makes twice as many tokens |

### 1.2 The types of card

Each of the 99 cards has one type, which says what it does for the plan:

| Type | Today | What it is | For example |
| --- | ---: | --- | --- |
| **Land** | 36 | Gives mana, and only one can be played each turn | Forest, Command Tower |
| **Ramp** | 15 | Gives extra mana, on top of the lands | Rampant Growth, Sol Ring |
| **Bomb** | 17 | One of the main threats. Most of them make tokens | Hornet Queen, Esika's Chariot |
| **Draw** | 5 | Costs one mana or none, and finds other cards | Ponder, Gitaxian Probe |
| **Other** | 26 | Everything else: answers, protection, and threats that are too slow for the plan | Counterspell, Craterhoof Behemoth |

Some terms appear all the time:

- A **useful card** is a Bomb, a draw spell or an Other. These are the cards that are still worth something when there is already enough mana.
- An **answer** is a card that removes, counters or protects something. Most answers are Others.
- **Tangled Florahedron** is a ramp piece with a land on its other side. The numbers in this document count it as both, so there is one fewer Other, and they still add up to 99.
- A **mulligan** means sending the opening hand back and taking another one. The first one is free, and each one after it costs a card, which goes to the bottom of the library. So the hands have 7, 7, 6, 5, 4 and 3 cards.

### 1.3 How success is measured

There are two main percentages:

- **Plan success.** The commander is in play, and a Bomb has been cast by the end of turn 4.
- **Success with cards left.** The same, and there are still three or more useful cards in hand at the end of turn 4.

The second one is there because the first one can be fooled. With more and more lands, the Bomb comes on time more often, but the hand runs out of things to do. [Section 3.1](#31-the-best-numbers-test-7) has an example.

Two more percentages look at the slower games: the **plan by turn 5**, and a **second Bomb by turn 6**.

### 1.4 How to read the tables

- **Each percentage comes from playing the deck many times:** from half a million to four million games for each row, unless a test says otherwise. A computer shuffles, plays and counts.
- **A *point* is the difference between two percentages.** From 63% to 65% is two points. Most differences are calculated before rounding, so the last digit does not always match.
- **The margin is small.** The luck of the shuffles moves a percentage by 0.1 points or so. That is why the same deck gets 64.2, 64.3 or 64.4 in three different tests. A difference between two rows of a table is more precise, because both decks see the same shuffles.
- **When a card comes in, another one leaves.** The deck always has 99. In most tests an Other leaves, because the simulator does not know what it is worth. So "one more land adds two points" means two points *for the plan*. It does not mean that every Other is worse than a land.
- **New cards are often generic.** "A 4-mana Bomb" is any Bomb with that cost. The simulator sees what it costs, not what it does.

### 1.5 Not all the numbers can be compared

The simulator has become more realistic since the first tests, and some questions needed another kind of calculation. So the same deck gets different percentages in different tests. This does not mean that one of them is wrong: they answer different questions.

| Model | What it takes into account | Plan success of today's deck | Who uses it |
| --- | --- | ---: | --- |
| **A. First simulator** | Only the type of each card. Any land pays for anything, and every Bomb needs five mana. If a step of the plan is missing, the game counts as a failure | 60.9% | Tests 1 to 5 |
| **B. First simulator, with the real cards** | The same, plus what a few cards really do, such as the draw spells that choose a card. It also checks the mana on turn 1 | 61.0% | Test 6 |
| **C. Today's simulator** | What each card costs, its colours, the lands that enter tapped, and the text of the draw spells. It plays eight turns, and the plan can also come late | **63.1%** | Test 7, and most of the others |
| **D. Mana in play** | Another idea, from Frank Karsten: how much mana the cards on the table add up to. It does not know the plan | – | mana_curve, ramp_draw_split |
| **E. Exact chances** | Formulas, without playing any games. They answer questions such as how often there is an answer in hand | – | overlap_cards, and parts of others |
| **F. Pressure** | A score for each Bomb, from its text | – | bomb_ranking |

**Only compare a number with others in the same table.** Each test says at the start which model it uses. If a number comes from another one, the text says so.

One more warning about model C. It gave other numbers for today's deck before it was finished: 70.3% when it did not know about colours or tapped lands, and 62.3% when Ponder and Brainstorm only drew a card. You may find them in old copies of the documents. All the numbers here are from 27 December 2026.

### 1.6 Where to find each test, and the road ahead

These two tables are for finding a test by its name. Tests 1 to 7 are notebooks:

| Test | What it asks | Model | Section |
| --- | --- | :---: | :---: |
| Test 1 | What should go to the bottom after a mulligan? | A | [4.1](#41-what-goes-to-the-bottom-if-only-the-plan-counts-tests-1-and-3) |
| Test 2 | How many mulligans are worth taking? | A | [2.1](#21-how-much-do-mulligans-help-test-2) |
| Test 3 | Does the order for the bottom depend on the number of mulligans? | A | [4.1](#41-what-goes-to-the-bottom-if-only-the-plan-counts-tests-1-and-3) |
| Test 4 | What does one more card of each type add? | A | [2.2](#22-what-would-help-the-plan-most-test-4) |
| Test 5 | What should an opening hand have? | A | [4.2](#42-what-should-a-hand-have-test-5) |
| Test 6 | Which cheap cards that look at the library help most? | B | [6.1](#61-cheap-cards-that-look-at-the-library-test-6) |
| Test 7 | Which numbers of cards and which hands work best together? | C, E | [3.1](#31-the-best-numbers-test-7), [4.3](#43-the-hands-that-leave-cards-to-play-test-7), [4.5](#45-what-test-7s-answer-depends-on) |

The others are folders in `tests/`. Many of their questions come from videos about building Commander decks, whose advice is collected in this repository's [Knowledge library](../Knowledge_library/README.md). That advice is for any deck, and these tests check whether it is good for this one.

| Test | What it asks | Model | Section |
| --- | --- | :---: | :---: |
| bomb_ranking | Which are the best Bombs for this deck? | F | [6.4](#64-which-are-the-best-bombs-bomb_ranking) |
| color_sources | What do colours and tapped lands cost? | C | [5](#5-what-do-colours-and-tapped-lands-cost) |
| deck_changes | What do the ten changes give? | C | [6.6](#66-the-ten-changes-deck_changes) |
| draw_ranking | Which draw card is best on turn 1? | C | [6.3](#63-which-draw-card-is-best-on-turn-1-draw_ranking) |
| expensive_cards | Do the expensive cards arrive in time? | C | [6.5](#65-do-the-expensive-cards-arrive-in-time-expensive_cards) |
| glue_cards | What do the bad hands lack? | C, E | [4.6](#46-what-do-the-bad-hands-lack-glue_cards) |
| interaction_swaps | What if answers leave, or become counterspells? | C | [3.7](#37-what-if-answers-become-something-else-interaction_swaps) |
| land_count | How many lands? | C, E | [3.2](#32-would-more-lands-be-better-land_count) |
| landfall_ramp | How many ramp pieces, if they trigger landfall? | C | [3.3](#33-is-a-late-ramp-piece-worth-more-with-landfall-landfall_ramp) |
| mana_curve | Are there too many expensive cards? | D | [3.5](#35-is-the-curve-wrong-mana_curve) |
| new_categories | Is there another kind of card that helps the plan? | C, pilot | [6.7](#67-other-kinds-of-card-new_categories-a-pilot) |
| one_mana_draw | What do the five draw spells add? | C | [6.2](#62-what-the-five-draw-spells-add-one_mana_draw) |
| overlap_cards | How should a card with two jobs be counted? | E | [3.8](#38-how-should-a-card-with-two-jobs-be-counted-overlap_cards) |
| ramp_draw_split | Ramp, or more draw? | D | [3.4](#34-ramp-or-more-draw-ramp_draw_split) |
| run_time | How fast is the simulator? It is in the [manual](simulation-manual.md#13-speed-and-what-is-kept-on-the-disk) | – | – |
| templates | How many answers? | C, E | [3.6](#36-how-many-answers-templates) |

But the tests are easier to follow in another order, in which each question comes from what the one before left open. Figure 2 shows the whole road, and the numbers on the right say how far the deck has come after each answer. They almost always go up, but not at every step.

![The six questions in this document, with their answers, their tests, and the two percentages after each one: from 63.1 and 45.5 today to 74.9 and 58.8 with the proposal](figures/results-02-the-story.png)

*Figure 2. The questions in sections 2 to 7. On the right, plan success and success with cards left after each answer (model C).*

## 2. What stops the plan today?

The first tests looked for what holds the plan back. They use the first simulator (model A), which is simple but good enough for this question.

### 2.1 How much do mulligans help? (Test 2)

> **Model A** · 1 million games for each row · `test2-mulligan-count.ipynb`

**Question.** A bad hand can be swapped for another one, but from the second time on, it costs a card. How many mulligans are worth taking?

**How it was done.** Today's deck keeps a hand if it has at least two lands and a ramp piece. It was played with a limit of 0, 1, 2, 3, 4 and 5 mulligans.

**Result.** It is on the left side of Figure 3. The first mulligan is free, and it adds 10.9 points. The second one adds 5.0, the third 2.0, the fourth 0.6, and the fifth nothing.

![On the left, plan success with a limit of 0 to 5 mulligans: from 42.3 to 60.9. On the right, how the games end: in 26 of every 100 the third or the fourth land is missing, and in 12.5 there is no Bomb](figures/results-03-what-stops-the-plan.png)

*Figure 3. What mulligans give (left), and what is missing when the plan fails (right). Model A.*

**What it means.** Mulligans repair many hands, but not all of them. Even with five, the plan fails in 39 of every 100 games, and the right side of Figure 3 shows why. In 26 of every 100 games, the third or the fourth land does not come, which is two thirds of those 39 failures. In another 12.5 of every 100, there is no Bomb. Everything else adds up to less than one game in a hundred.

**Limits.** Here a four-card hand that completes the plan is as good as a seven-card one. That is not true in a real game, and section 4 comes back to it.

### 2.2 What would help the plan most? (Test 4)

> **Model A** · 1 million games for each point · `test4-card-count-sensitivity.ipynb`, `data/test4_results.csv`

**Question.** If lands and Bombs are what is missing, how much does each one add? And do they keep helping when there are already many of them?

**How it was done.** One type of card changes at a time, and the Others make room for it: from 32 to 45 lands, from 10 to 25 ramp pieces, from 10 to 25 Bombs, and from 0 to 10 draw spells.

**Result.** Figure 4 has a line for each type of card. In today's deck, one more land adds 2.0 points and one more Bomb adds 1.4. A draw spell or a ramp piece adds only 0.5. The more cards there are of a type, the less each one adds, and ramp falls the fastest: the 11th piece adds 1.2 points, and the 16th 0.5. With 20 other series of shuffles, these gains move by only 0.01 or 0.02 points.

![Points that one more card of each type adds, from seven cards fewer than today to nine more. The line for lands is the highest, followed by the one for Bombs. Draw spells and ramp pieces are much lower](figures/results-04-one-more-card.png)

*Figure 4. What one more card of each type adds, depending on how many there are. Model A.*

**What it means.** The deck is short of lands and Bombs, and it has all the ramp that it needs.

**Limits.** This test cannot say when to stop: for the plan alone, the 45th land still adds 1.3 points. A deck with 45 lands would complete its plan, and then it would have nothing else to do. To find the right numbers, the cards left in hand have to count too. That is the next question.

## 3. How many cards of each type?

### 3.1 The best numbers (Test 7)

> **Model C** · 600,000 games for each of the 120 decks, and 2 million for the final ones · `test7-deck-optimization.ipynb`, `data/test7_*.csv` · Full study: [optimization report](optimization-report.md)

**Question.** The 26 Others and the 5 draw spells take up 31 places. How should the other 68 be shared among lands, ramp pieces and Bombs? The Others stay because the simulator does not know what they do in a real game, so it should not decide how many there are.

**How it was done.** Test 7 changed two things: the numbers of cards, which are covered here, and the hands to keep, which are in [section 4.3](#43-the-hands-that-leave-cards-to-play-test-7). Each depends on the other, so they were searched in turns until neither of them changed. There were 120 decks, with 32 to 43 lands, 7 to 16 ramp pieces, and Bombs in the other places. The rules for choosing the winner were set before the search:

1. The highest success with cards left wins.
2. If two decks are less than 0.5 points apart, the one that does better on turns 5 and 6 wins.
3. There are two limits. At most 5.3% of the games can have three or more spare lands in hand on turn 4, and the opening hand must have at least 6.4 cards on average.

**Result.** On the left of Figure 5, plan success keeps growing up to 41 lands. On the right, success with cards left is highest with **37 lands, 11 ramp pieces and 20 Bombs**. Lands and ramp make the plan faster, but they take the place of Bombs, and the spare ones stay in hand with nothing to do.

![Two tables with 120 decks each. Plan success is highest around 41 lands and 11 or 12 ramp pieces, and success with cards left around 37 lands and 11 ramp pieces](figures/results-05-lands-and-ramp.png)

*Figure 5. The 120 decks, all with the new hands of section 4.3. The darker, the better. The places that are not lands or ramp pieces are Bombs: 68 minus the two numbers. Model C.*

This is the path from today's deck to that one, one card at a time and still with today's hands:

| Change | Lands / ramp / Bombs | Plan success | With cards left |
| --- | :---: | ---: | ---: |
| Today's deck | 36 / 15 / 17 | 63.1 | 45.5 |
| Planar Genesis → Bomb | 36 / 14 / 18 | 64.7 | 47.1 |
| Growth Spiral → Bomb | 36 / 13 / 19 | 65.8 | 48.1 |
| Lotus Cobra → Bomb | 36 / 12 / 20 | 66.5 | 49.0 |
| Explore → Forest | 37 / 11 / 20 | **68.0** | **49.6** |

These four ramp pieces are the ones that add the least to the plan. Planar Genesis and Growth Spiral need both colours on turn 2. Growth Spiral and Explore need another land in hand, and Lotus Cobra gives nothing on a turn without a land.

**What if only the plan counted?** This was tried too, and it shows why there are two percentages:

| | Today | Best for the plan alone | Test 7 |
| --- | ---: | ---: | ---: |
| Lands / ramp / Bombs | 36 / 15 / 17 | 41 / 11 / 16 | 37 / 11 / 20 |
| Plan success | 63.1 | **71.8** | 66.4 |
| Success with cards left | 45.5 | 46.0 | **52.7** |
| No useful card left after turn 8 | 50.7 | 62.6 | 44.3 |

*Each deck with its own way of keeping hands.*

The deck in the middle completes its plan more often than the others. But in 63 of every 100 games it has nothing left to play after turn 8.

**What it means.** Four ramp pieces can leave, and Bombs should take most of their places. Those Bombs have to be cheap, as [section 4.5](#45-what-test-7s-answer-depends-on) shows.

**Limits**

- **The number of ramp pieces is not a firm result.** From 10 to 12, success with cards left changes by less than 0.5 points, and with 13 it loses 1.3. What is clear is that 15 is more than this plan needs.
- **The number of Others was not searched.** Section 4.5 also shows what would change with more of them, or fewer.

The other tests in this section look at each number again, one by one. The question is always the same: did Test 7 miss anything?

### 3.2 Would more lands be better? (land_count)

> **Model C**, and exact chances · 1 million games for each row · [tests/test_land_count](../tests/test_land_count/README.md)

**Question.** The advice in the videos has gone from 40 lands to 36, and then to 38. Frank Karsten, whose calculations many players use, has a formula that also counts cheap ramp and draw. Which number is good for this deck?

**How it was done.** The test plays Test 7's deck and hands, with more lands in place of Others. In Test 7, lands took the place of Bombs, so this is a different question.

**Result**

| Lands | Plan success | With cards left | Second Bomb by turn 6 | 3 or more spare lands |
| ---: | ---: | ---: | ---: | ---: |
| 36 | 64.6 | 51.9 | 70.1 | 3.0 |
| 37 (Test 7) | 66.4 | 52.7 | 71.6 | 3.5 |
| 38 | 67.9 | 53.0 | 72.7 | 4.0 |
| 39 | 69.6 | 53.6 | 74.0 | 4.7 |
| 40 | 70.9 | 53.6 | 74.9 | 5.4 |
| 41 | 72.4 | 53.8 | 76.0 | 6.1 |
| 43 | 74.9 | 53.2 | 77.9 | 8.0 |

Karsten's formula asks for 35.8 lands in today's deck and 37.4 in the Test 7 deck. By its count they have 35.4 and 36.4, because for Karsten, Tangled Florahedron is only part of a land.

And what if a land leaves? Swapping one land for a cheap draw spell loses between 1.0 and 1.5 points of plan success. Swapping it for a ramp piece loses about 1 point.

**What it means.** **38 or 39 lands is a good number, if they take the place of Others.** From 39 on, success with cards left hardly changes, and with 40 there are already too many games with spare lands. No land should leave for a single draw spell or ramp piece.

**Limits.** The simulator does not know what the Others that leave are worth. And which lands the deck plays matters more than having one more or one fewer ([section 5](#5-what-do-colours-and-tapped-lands-cost)).

### 3.3 Is a late ramp piece worth more with landfall? (landfall_ramp)

> **Model C**, with other rules after turn 4 · 500,000 games for each row · [tests/test_landfall_ramp](../tests/test_landfall_ramp/README.md)

**Question.** For Test 7, a ramp piece that comes late is a dead card. But the deck's owner plays ramp for another reason too: it puts lands into play, and that triggers *landfall*, which is what some cards do each time a land enters. How often does this happen? And how many ramp pieces does it justify?

**How it was done.** Three cards in the deck fill the table when lands enter: Scute Swarm, Rampaging Baloths and Avenger of Zendikar. The test plays until turn 8 and looks at the ramp that is cast on turns 5 to 7. After turn 4, the mana goes to the most expensive threat first, and answers stay in hand.

**Result.** A late ramp piece finds one of the three in play in 13% of the cases: one time in eight. With twice as many landfall cards, it would be one time in three.

The second question is how many pieces to play, if each one that leaves becomes a 5-mana Bomb:

| Ramp pieces | Plan success | With cards left | The same, if spare ramp that does something also counts |
| ---: | ---: | ---: | ---: |
| 15 (today) | 64.2 | 49.0 | 51.9 |
| 14 | 64.0 | 49.6 | 52.3 |
| **13** | **63.4** | **49.9** | **52.4** |
| **12** | **62.8** | **50.1** | **52.4** |
| 11 | 61.6 | 49.7 | 51.8 |
| 10 | 60.0 | 48.8 | 50.8 |

*Today's deck with the new hands. The last column also counts as useful a spare Explore or Growth Spiral, and any other piece that brings in a land while a landfall card is in play.*

**What it means.** Landfall is a good reason for choosing *which* ramp to play, but not for playing 15 pieces. **Counting it, 12 or 13 is the best number.** The first ones to leave are those that do not bring in a land: Fertile Ground, Ilysian Caryatid, Fanatic of Rhonas and Twitching Doll.

**Limits.** The test counts how often landfall happens, not what it is worth. One land with Scute Swarm late in the game can be worth much more than a card.

### 3.4 Ramp, or more draw? (ramp_draw_split)

> **Model D** · From 300,000 to 1 million games for each point · [tests/test_ramp_draw_split](../tests/test_ramp_draw_split/README.md)

**Question.** One of the videos gives 24 places to ramp and draw together, and splits them by the cost of the commander: with a 4-mana commander, 12 and 12. Is it a good rule?

**How it was done.** The test uses Karsten's model, which plays the cards by their cost and adds up the mana of everything that is in play at the end. The more, the better. It does not know this deck's plan, so its numbers cannot be compared with those of the previous tests.

**Result.** With a 4-mana commander:

| How long the game is | Best number of ramp pieces, out of 24 | Numbers that lose less than 1% |
| --- | ---: | ---: |
| 7 turns, with spells that draw two cards | 24 | 18 to 24 |
| 7 turns, with cards that draw every turn | 24 | 20 to 24 |
| 10 turns, with spells that draw two cards | 10 | 6 to 14 |
| 10 turns, with cards that draw every turn | 10 | 6 to 16 |

**What it means.** The video's rule is good for long games. If the game is decided by turn 7, draw has little time to pay for itself. The owner says that these games are decided on turn 6 or 7, so a little more ramp than 12 is reasonable. Being off by two or three pieces costs little. Even with 16 instead of 12, there is between 0.4% and 1.3% less mana in play in a long game, and between 1.5% and 1.7% more in a short one.

**Limits.** There are no opponents, and the model does not read what the cards say. A draw spell is worth only the cards that it lets you cast. Finding the one you need does not count.

### 3.5 Is the curve wrong? (mana_curve)

> **Model D** · From 300,000 to 1 million games for each curve · [tests/test_mana_curve](../tests/test_mana_curve/README.md)

**Question.** The *curve* is how many cards there are of each cost. The videos give two tables for a 4-mana commander, and in both of them almost nothing costs 5 or more. This deck has 22 such cards. Is that a problem?

**How it was done.** The model is the same as before. All the decks have 38 lands and 12 ramp pieces, and only the cost of the other cards changes.

**Result.** The best curve found counts as 100:

| Curve | 7 turns | 10 turns |
| --- | ---: | ---: |
| **This deck** | **97.6** | **90.8** |
| First table from the videos | 96.2 | 83.8 |
| Second table from the videos | 95.4 | 83.6 |
| This deck, with 4 of its most expensive cards at 3 mana | 98.4 | 88.7 |
| This deck, with 9 of its most expensive cards at 3 mana | 96.9 | 84.8 |

**What it means.** **The deck's curve is not wrong.** It does better than both tables. Swapping four of the most expensive cards for cheaper ones helps a little in short games, and it does the opposite in long ones. Swapping nine is worse in both.

**Limits.** This model does not punish a slow start, because nobody attacks, and it does not reward keeping mana for an answer. As far as the curve goes, the deck does not have too many expensive cards. Whether they arrive in time is another question, which [section 6.5](#65-do-the-expensive-cards-arrive-in-time-expensive_cards) answers.

### 3.6 How many answers? (templates)

> **Model C**, and exact chances · 1 million games for each row · [tests/test_templates](../tests/test_templates/README.md)

**Question.** Test 7 did not touch the 26 Others, and 11 of them are answers. (There are 15 in the deck, but the other four count as Bombs.) The advice in the videos has gone from 18 answers down to 8 or 12. Where should this deck stop?

**How it was done.** The deck has 38 lands, 12 ramp pieces and 12 draw cards. The answers go from 18 down to 8, and 5-mana Bombs take their places.

**Result**

| Answers | Plan success | With cards left | One in hand by turn 5 | Two by turn 7 |
| ---: | ---: | ---: | ---: | ---: |
| 18 | 67.9 | 52.7 | 92.3 | 77.4 |
| 15 | 70.2 | 54.0 | 87.8 | 66.9 |
| **12** | **71.6** | **54.8** | **80.8** | **53.5** |
| 10 | 72.4 | 55.1 | 74.3 | 42.9 |
| 8 | 72.9 | 55.3 | 65.9 | 31.5 |

**What it means.** **About 12 answers is a good place to stop.** From 18 to 12, plan success gains 3.7 points, and the chance of having an answer by turn 5 loses 11.5. From 12 to 8, the first gains only 1.3, and the second loses 14.9. The owner adds another reason: at that table, the other players stop threats too. So two or three of the 15 can leave.

The test also played the four versions of the advice exactly as they are, with their own lands, ramp and draw. From May 2025 to October 2026, their plan success is 67.0, 66.1, 71.6 and 72.9%. Only the first change made this deck worse, because two lands became ramp pieces.

**Limits.** Without opponents, the test can say what the answers cost, but not what they give.

### 3.7 What if answers become something else? (interaction_swaps)

> **Model C** · 2 million games for each row · [tests/test_interaction_swaps](../tests/test_interaction_swaps/README.md)

**Question.** If two or three answers can leave, what should take their places? And what if other cards become counterspells?

**How it was done.** The test plays Test 7's deck and hands, with a few cards swapped.

**Result**

| Change | Plan success | With cards left | A cheap counterspell in hand on turn 4 |
| --- | ---: | ---: | ---: |
| *None* | 66.4 | 52.7 | 37.9 |
| 2 answers become a land and a ramp piece | 69.5 | 53.5 | 32.2 |
| 2 answers become Bombs | 67.8 | 53.6 | 31.6 |
| 4 answers become a land, a ramp piece and 2 Bombs | 70.9 | 54.4 | 25.1 |
| 4 answers become Bombs | 68.8 | 54.3 | 24.6 |
| 3 Others become 2-mana counterspells | 66.4 | 52.7 | 54.0 |
| The 3 new Bombs become Others | 63.5 | 50.7 | 37.9 |
| Access Denied and Spell Swindle do not count as Bombs | 64.7 | 51.6 | 37.9 |

**What it means.** Each answer that leaves gives 0.6 or 0.7 points of plan success if it becomes a 5-mana Bomb, and about 1.5 if it becomes a land or a ramp piece. If Others that are not answers become counterspells, the plan loses nothing, and there is one ready much more often.

**Limits.** To the simulator, all the Others are the same card, so it does not say which ones should leave. The last row is about a doubt with two Bombs: Access Denied and Spell Swindle need something to counter. If they did not count, plan success would be up to 1.7 points lower.

### 3.8 How should a card with two jobs be counted? (overlap_cards)

> **Exact chances** (model E) · [tests/test_overlap_cards](../tests/test_overlap_cards/README.md)

**Question.** Some cards do two jobs, such as an answer that also draws. If the deck needs 12 draw cards and 12 answers, does a card like that count for both?

**How it was done.** The deck has 12 ramp pieces, 12 draw cards and 12 answers, and some cards do both of the last two jobs. Each card can be used only once. How often is there a different card for each need?

**Result**

| Cards with two jobs | Places used in all | One of each by turn 5 | 1 ramp, 2 draw and 2 answers by turn 7 |
| ---: | ---: | ---: | ---: |
| 0 | 36 | 50.6 | 21.2 |
| 2 | 34 | 50.4 | 20.5 |
| 4 | 32 | 49.6 | 18.8 |
| 6 | 30 | 48.1 | 16.1 |
| 8 | 28 | 45.4 | 12.5 |

**What it means.** Counting a card twice is a small mistake if there are few of them. With eight, it is a large one. **Counting each of them as one and a half** is right in most cases. They are still better than cards with one job: with four of them in the same 36 places, there is one of each by turn 5 in 57.0% of the games instead of 50.6%.

**Limits.** The test assumes that the card does both jobs as well as a card that does only one. In practice, it often costs more mana, or it is slower.

### 3.9 Where the deck is now

Test 7's numbers take the deck from 63.1% to **68.0%** of plan success, and from 45.5% to **49.6%** with cards left. The other tests agree with them, and add three notes: one or two more lands are good if they replace Others, 12 or 13 ramp pieces are as good as 11 if landfall matters, and two or three answers can leave.

But there is a new problem. Today's rule asks for a ramp piece in every hand, and now there are fewer of them. So more hands are sent back, and the opening hand falls from 6.60 cards to 6.36 on average, below the limit of 6.4. The rule for the hands has to change with the deck.

## 4. Which hands are worth keeping?

A mulligan involves two rules, and the player decides both: which hands to keep, and which cards go to the bottom. The first tests looked for the best rules when only the plan counts. Test 7 looked again, counting the cards left in hand too.

### 4.1 What goes to the bottom, if only the plan counts (Tests 1 and 3)

> **Model A** · 1 million games for each order · `test1-mulligan-priority.ipynb` and `test3-priority-vs-mulligans.ipynb`, `data/test3_results.csv`

**Question.** With a hand of six cards or fewer, something has to go to the bottom of the library. In which order? And does the best order depend on how many mulligans are allowed?

**How it was done.** There are five types of card, so there are 120 possible orders. Test 1 tried all of them with at most two mulligans, and Test 3 with limits from 0 to 5.

**Result.** The best order is Others, ramp, draw spells, Bombs and lands, with any limit from two to five mulligans. The worst ones start with Bombs or lands:

| Order, from the first one to go | With 2 mulligans | With 5 mulligans |
| --- | ---: | ---: |
| **Others, ramp, draw, Bombs, lands** | **58.2** | **60.9** |
| The worst one | 55.4 | 56.3 |

**What it means.** If only the plan counts, an Other is a card that does nothing, and in this simulator a second ramp piece does nothing either. So they go first, and it makes no difference which of the two goes before the other. This is why today's rule puts Others at the front.

**Limits.** An Other does something in a real game. When the goal is success with cards left, the answer changes, and section 4.3 has the new one.

### 4.2 What should a hand have? (Test 5)

> **Model A** · 1 million games for each rule · `test5-mulligan-criterion.ipynb`, `data/test5_results.csv`

**Question.** Today's rule asks for two lands and a ramp piece. Would it be better to ask for more, or for less?

**How it was done.** The test tried 85 rules, with 0 to 4 lands, 0 to 2 ramp pieces, 0 to 2 Bombs and 0 or 1 draw spell. A strict rule finds better cards, but it takes more mulligans. To show that price, a second percentage gives less value to the games that start with fewer cards: 0.9 with six, 0.75 with five and 0.5 with four.

**Result.** These are the best three, with the average number of cards in the opening hand:

| The hand needs at least... | Plan success | With less value for small hands | Opening hand |
| --- | ---: | ---: | ---: |
| 2 lands, 1 ramp piece and 1 Bomb | 64.0 | **58.7** | 6.15 |
| 2 lands and 1 ramp piece (today) | 60.9 | 58.5 | 6.60 |
| 3 lands and 1 ramp piece | 63.4 | 57.2 | 5.94 |

**What it means.** Also asking for a Bomb gives 3.1 more points of plan success, but it costs almost half a card on average. If small hands are worth less, the two rules are practically the same.

**Limits.** How much less a small hand is worth was chosen, not measured. And the same rule is used for every hand, whether it has seven cards or four. The next test does better in both ways.

### 4.3 The hands that leave cards to play (Test 7)

> **Model C** · 2 million games for each row · `test7-deck-optimization.ipynb`, `data/test7_report.csv` and `data/test7_hands.csv` · Full study: [optimization report](optimization-report.md)

**Question.** With the numbers from section 3.1 (37 lands, 11 ramp pieces and 20 Bombs), which rule gives the highest success with cards left? It can be different for hands of 7, 6, 5 and 4 cards.

**How it was done.** The test looked at the 120 orders for the bottom, each one with 7 ways of setting cards aside, and at 23,520 rules for what to keep. A simplified deck, which can be calculated exactly, was used to choose the best 128 rules, and those were tried again with the real deck. The three decisions below are explained one at a time, in the order in which each one makes the next one necessary.

**Result.** There are four steps from today's deck to the Test 7 deck. The table has the percentages after each one, with the average number of cards in the opening hand, and Figure 6 shows how the games end:

| Step | Decision | Plan success | With cards left | Opening hand |
| :---: | --- | ---: | ---: | ---: |
| | Today's deck and hands | 63.1 | 45.5 | 6.60 |
| 1 | The new numbers of cards (section 3.1) | 68.0 (+4.9) | 49.6 (+4.1) | 6.36 |
| 2 | Put back ramp and lands instead of Others | 67.0 (−1.0) | 51.1 (+1.5) | 6.34 |
| 3 | Ask for a Bomb with 7 cards | 67.9 (+0.8) | 51.4 (+0.3) | 6.18 |
| 4 | Accept small hands without ramp | **66.4** (−1.5) | **52.7** (+1.3) | 6.46 |

**Step 2: what goes to the bottom.** First, set aside up to three lands, one ramp piece and one Bomb, which stay in hand. The rest goes back in this order: ramp, lands, Others, draw spells and Bombs. A second ramp piece or a fourth land does little on turn 4, and an Other is a card to play later. In Test 1, the Others went first. Here they are worth keeping, because the cards left in hand count.

![Five bars: today's deck, and one for each step up to the Test 7 deck. The games that do the plan with cards left grow from 45.5 to 52.7. The ones without a Bomb fall from 10.7 to 4.1, and the ones without a commander grow from 15.9 to 21.4](figures/results-06-how-games-end.png)

*Figure 6. How the games end after each step of Test 7. In blue, the plan is done. In the other colours, the first thing that is missing. Model C.*

**Step 3: seven cards.** Figure 7 shows all the opening hands. Taking another mulligan is worth 45%, so the blue hands are better than trying again, and the red ones are worse.

![Success with cards left for each opening hand, by its lands and ramp pieces, with a Bomb and without one. The best hand has three lands, one ramp piece and a Bomb: 82. Without a Bomb, only the hands with three or four lands and one ramp piece are kept: 56 and 52](figures/results-07-which-hands.png)

*Figure 7. Success with cards left (%) if each hand of seven cards is kept. The black line surrounds the ones that the new rule keeps. Model C.*

With a Bomb, two or more lands and one or more ramp pieces are enough. Without one, the hand is kept only with three or four lands and exactly one ramp piece. The line also includes five hands that are a little worse than a mulligan, such as two lands and three ramp pieces with a Bomb. They are rare, and leaving them out would make the rule harder to remember.

**Step 4: six cards or fewer.** From the second mulligan on, each new hand costs a card, so a slow hand is better than a smaller one:

- With **six** cards, two lands and a ramp piece are enough, or three lands and a Bomb.
- With **five**, two lands are enough, or one land and a ramp piece.
- With **four**, any hand is kept.

**What it means.** The new hands and the new numbers of cards are worth about the same:

| | Plan success | With cards left |
| --- | ---: | ---: |
| Today's deck, today's hands | 63.1 | 45.5 |
| **Today's deck, new hands** | **64.3** | **49.1** |
| New deck, today's hands | 68.0 | 49.6 |
| New deck, new hands | 66.4 | 52.7 |

The second row needs no new cards, and on its own it gives 3.6 of the 7.2 points of success with cards left.

**Limits.** Step 4 is the one that costs the most plan success. There is a middle way: always asking for a ramp piece with six cards. It gives 67.8% and 52.6%, but turns 5 and 6 are a little worse, and the opening hand has 6.37 cards, just below the limit. For a player who cares most about turn 4, it is a good option.

### 4.4 Why the plan works more often with a slower commander

One of Test 7's numbers is a surprise. The commander is in play on turn 3 in 78.6% of the games, down from 84.1% today. And still, the plan works more often. There are three ways to fail, and the other two happen less often than before (model C, 2 million games):

| Percentage of games | Today | Test 7 | Change |
| --- | ---: | ---: | ---: |
| The commander is not in play on turn 3 | 15.9 | 21.4 | +5.5 |
| It is in play, but there is no Bomb in hand | 10.7 | 4.1 | −6.5 |
| There is a Bomb, but no mana for it | 10.4 | 8.1 | −2.3 |
| **The plan works** | **63.1** | **66.4** | **+3.3** |

These causes are not the same as in Figure 3, because the first simulator does not see the mana. For it, a turn without a land is a failure. Here, a turn without a land can still have mana for a Bomb that costs four.

### 4.5 What Test 7's answer depends on

> **Model C** · 2 million games for each row · `test7-deck-optimization.ipynb`, `data/test7_report.csv`, `data/test7_no_draw.csv` and `data/test7_marginal.csv`

**Question.** Test 7 took some things for granted: 26 Others, 5 draw spells, and new Bombs that cost 5 mana. How much would the answer change if they were different?

**How it was done.** Each row changes one thing. For the rows with another number of Others or of draw spells, the best numbers of lands, ramp pieces and Bombs were searched for again.

**Result**

| If... | Lands / ramp / Bombs | Plan success | With cards left |
| --- | :---: | ---: | ---: |
| *Nothing changes* | 37 / 11 / 20 | 66.4 | 52.7 |
| The new Bombs cost 4 mana | 37 / 11 / 20 | 69.0 | 55.3 |
| The new Bombs cost 6 mana | 37 / 11 / 20 | 63.4 | 50.7 |
| There are 20 Others | 38 / 11 / 25 | 70.8 | 54.9 |
| There are 32 Others | 36 / 10 / 16 | 59.4 | 48.7 |
| There are 2 draw spells, Ponder and Preordain | 39 / 10 / 22 | 67.3 | 53.6 |
| There are no draw spells | 39 / 10 / 24 | 66.5 | 53.3 |

And these are the points that one more card adds in place of an Other. To estimate a swap, subtract one row from another:

| One more... | Today: plan success | Today: with cards left | Test 7: plan success | Test 7: with cards left |
| --- | ---: | ---: | ---: | ---: |
| Basic land | +1.8 | +0.5 | +1.5 | +0.4 |
| 2-mana ramp piece | +0.7 | −0.3 | +1.6 | +0.5 |
| 5-mana Bomb | +1.4 | +0.8 | +0.7 | +0.5 |
| 4-mana Bomb | +2.4 | +1.7 | +1.7 | +1.5 |
| Spell that only draws a card | +0.4 | −0.1 | +0.4 | −0.1 |

*Each deck with its own way of keeping hands.*

**What it means**

- **A 4-mana Bomb is the best card to add,** in both decks and for both percentages. With the commander on turn 3, it can be cast on turn 4 even if the fourth land does not come. A 6-mana Bomb usually has to wait.
- **The Others are what limits the deck the most.** With six fewer, plan success goes up 4.4 points. Whether that is worth it depends on what those six cards do in a real game.
- **Two draw spells would be enough for this plan,** but the difference is less than a point. The five stay because the simulator does not measure what they find later.
- **The Test 7 deck is balanced.** One more land, ramp piece or 5-mana Bomb adds almost the same with cards left, so no swap between them gains much. In today's deck, one more ramp piece even lowers success with cards left.

**Limits.** Asking for *three* cards left is a decision too. If success asked for four, the best deck would have 35 lands, 10 ramp pieces and 23 Bombs. If it asked for two, it would have 41, 11 and 16. The number of ramp pieces hardly changes, but the numbers of lands and Bombs do.

### 4.6 What do the bad hands lack? (glue_cards)

> **Model C**, and exact chances · 1 million games for each row · [tests/test_glue_cards](../tests/test_glue_cards/README.md)

**Question.** One of the videos uses the word *glue* for the cheap cards that are good with any hand, such as the ones that draw a card. It suggests swapping eight expensive cards for them. To know which glue a deck needs, it says, look at the bad hands and ask what would have saved them. What do this deck's bad hands say?

**How it was done.** First, exact chances were used to look at all the seven-card opening hands that the new rule sends back, and at the card that would have changed that. Then, the Test 7 deck was played with its eight most expensive Others swapped for other cards.

**Result.** The new rule sends back 58% of the first hands in today's deck, and 63% in the Test 7 deck. This is what would have saved them:

| | Today's deck | Test 7 deck |
| --- | ---: | ---: |
| A ramp piece | 44% | 57% |
| A land | 20% | 15% |
| A Bomb | 16% | 8% |
| Either a Bomb or a land | 3% | 3% |
| Nothing: two cards would have to change | 17% | 16% |

And this is what the eight places give with other cards:

| The eight most expensive Others become... | Plan success | With cards left | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: |
| *They stay* | 66.4 | 52.7 | 71.6 |
| 8 spells that draw a card and cost one blue mana | 68.8 | 51.5 | 78.2 |
| 8 copies of Preordain | 71.5 | 55.0 | 82.4 |
| 8 ramp pieces | 74.4 | 50.0 | 78.9 |
| 8 Bombs that cost 5 mana | 70.3 | 55.0 | 84.6 |
| **2 lands, 2 ramp pieces and 4 Bombs** | **75.0** | **55.3** | **83.9** |

**What it means.** **This deck's glue is ramp, not draw.** In the Test 7 deck, more than half of the bad hands only lacked a ramp piece. Cards that are ramp and something else, such as Tangled Florahedron, are the best answer. Cheap draw helps only if it also chooses the card.

**Limits.** The new rule asks for ramp in almost every hand, so it is no surprise that ramp is what is missing. And eight copies of Preordain are only an experiment, because a Commander deck can have only one.

### 4.7 Where the deck is now

With the numbers from section 3 and these hands, the deck is at **66.4%** and **52.7%**. This is what Test 7 recommends. All these numbers already count colours and tapped lands, but the lands themselves have not changed yet: the deck still has today's. The next section looks at them one by one.

## 5. What do colours and tapped lands cost?

> **Model C** · 1 million games for each row · [tests/test_color_sources](../tests/test_color_sources/README.md)

**Question.** The first tests assumed that any land pays for anything. In a real game, the commander needs a green and a blue source on turn 3, and some lands enter tapped. How much does this cost, and which lands would help?

**How it was done.** The test plays today's deck with the new hands, first without these two problems and then with each one. After that, it plays the same deck with other lands.

### 5.1 What they cost

| Today's deck, with the new hands | Plan success | With cards left | Commander on turn 3 |
| --- | ---: | ---: | ---: |
| Any land pays for anything, right away | 72.8 | 55.8 | 86.5 |
| Only tapped lands count | 68.2 | 52.3 | 83.3 |
| Only colours count | 68.9 | 53.0 | 82.9 |
| **Both, as in a real game** | **64.4** | **49.1** | **79.6** |

**Colours and tapped lands cost the plan 8 points**, about four each. The deck has enough sources of both colours: 29 of green and 24 of blue, and the commander needs 16 of each. It still loses those points, because the plan needs green on turn 2 and both colours on turn 3, and there is no time to wait.

### 5.2 Which lands cost most

![What each land in the deck adds or takes away, compared with a Forest. Myriad Landscape, Littjara Mirrorlake and Mosswort Bridge take away between 1.1 and 1.4 points. Breeding Pool adds 1.3](figures/results-08-lands-of-the-deck.png)

*Figure 8. Each land in today's deck, compared with a Forest in its place. From Test 7, with its deck and its hands. Model C.*

Figure 8 has the answer. **Three lands always enter tapped, and each of them costs more than a point:** Myriad Landscape, Littjara Mirrorlake and Mosswort Bridge. With three basics in their places, plan success goes from 64.4% to 67.8%. The three that only sometimes enter tapped are practically as good as a basic, because they make both colours. Breeding Pool is the best of all: it makes both colours, it enters untapped, and some ramp pieces can find it.

### 5.3 How many dual lands

A *dual land* makes both colours. The deck has nine of them, and more would help, but only if they enter untapped:

| Today's deck, with the new hands and... | Plan success | With cards left |
| --- | ---: | ---: |
| No dual lands, only basics in their place | 59.5 | 45.3 |
| **9 dual lands (today)** | **64.4** | **49.1** |
| 15, and the new ones always enter untapped | 66.0 | 50.4 |
| 21, and the new ones always enter untapped | 66.7 | 51.0 |
| 30, and no basics at all | 55.9 | 42.7 |
| 15, and the new ones always enter **tapped** | 56.5 | 42.8 |

With 30, there are no basics left, and Rampant Growth and Sakura-Tribe Elder have nothing to find. The deck in the last row is even worse than the one without any dual lands. The videos say that a quarter of the lands may enter tapped. For this deck, which uses all its mana on turns 2, 3 and 4, that is too many.

The new lands in that table are ideal ones, and few real lands are as good. Here each real land takes the place of an Island, in a deck that already has basics instead of the three slow lands:

| Dual land | Plan success | With cards left | Why |
| --- | ---: | ---: | --- |
| **Waterlogged Grove** | **+0.39** | +0.32 | Both colours, and always untapped |
| **Willowrush Verge** | **+0.38** | +0.31 | Its green needs a Forest or an Island in play |
| **Barkchannel Pathway** | **+0.36** | +0.29 | Its colour is chosen when it is played |
| **Misty Rainforest** | **+0.35** | +0.32 | It finds Breeding Pool, or the basic that is missing |
| Botanical Sanctum | +0.15 | +0.11 | From the fourth land on, it enters tapped |
| Turbulent Wilderness | +0.05 | +0.08 | It depends on the opponents' lands |
| Sodden Verdure | −0.03 | +0.03 | It needs two basics to enter untapped |
| Simic Guildgate | −0.54 | −0.42 | It always enters tapped |

### 5.4 Four lands to swap

| Leaves | Comes in |
| --- | --- |
| Littjara Mirrorlake | Willowrush Verge |
| Mosswort Bridge | Waterlogged Grove |
| Myriad Landscape | Barkchannel Pathway |
| An Island | Misty Rainforest |

With these four, today's deck goes from 64.4% to **68.8%**, and from 49.1% to **52.9%** with cards left. Most of the gain comes from the three slow lands that leave.

### 5.5 Two more things that depend on colours

**Which ramp piece should leave.** Each one was swapped for a 5-mana Bomb, with the four new lands in the deck:

| Piece that leaves | Plan success | With cards left | Why |
| --- | ---: | ---: | --- |
| Planar Genesis | +0.76 | +1.41 | It needs both colours on turn 2, and its land enters tapped |
| Growth Spiral | +0.55 | +1.13 | It needs both colours, and another land in hand |
| Explore | +0.45 | +1.01 | It needs another land in hand |
| Lotus Cobra | +0.25 | +1.11 | It gives nothing on a turn without a land |
| Fanatic of Rhonas | −0.13 | +0.73 | It only makes green |
| The other 2-mana pieces | −0.25 to −0.45 | +0.46 to +0.65 | They bring in a land, or they make both colours |
| Tangled Florahedron | −1.01 | −0.54 | It is also a land |
| Sol Ring | −2.57 | −0.53 | It gives two mana for one |

That is why the first four are the ones that leave in Test 7.

**The green land.** On turn 2, all the ramp pieces except Sol Ring need green. If the seven-card hands also need a land that makes it, plan success goes from 64.4% to 65.1%, and success with cards left from 49.1% to 49.3%. Asking for both colours is no better: 64.8% and 48.1%.

### 5.6 What it means, and its limits

The lands are the easiest thing to fix. **Four of them give more plan success than all of Test 7's changes together.** With Test 7's deck and hands, they take it from 66.4% to **70.6%**, and from 52.7% to **56.3%** with cards left.

**Limits.** The simulator does not use the lands' other abilities, such as making tokens or copying a creature. If those abilities win games at your table, that is not in these numbers. Some things depend on the opponents, and there the simulator has to assume something: a table of four players, and each colour in half of the decks.

There is still room for improvement here: 13 Forests and 8 Islands, instead of 11 and 10, already give today's deck 0.3 more points. Nobody has looked yet for the best basics to go with the new lands.

## 6. Which cards come in, and which leave?

So far, a new card was only a type and a cost. This section looks at real cards: first the cheap ones that find others, then Bombs and expensive cards, then the ten changes, and finally some new kinds of card.

### 6.1 Cheap cards that look at the library (Test 6)

> **Model B** · 1 million games for each card · `test6-scry-cards.ipynb`, `data/test6_results.csv`

**Question.** *Scrying* or *surveilling* means looking at the next cards of the library and sending away the ones that are not needed. Turn 1 has one spare mana. Which one-mana card uses it best?

**How it was done.** A search on Scryfall, a public database of Magic cards, found 47 cards in these colours that cost one mana or less and scry or surveil. The ones that need more mana, an attack or a creature were left out, and 29 were tried in place of an Other. The land played on turn 1 has to be untapped and make the colour of the card.

**Result.** These are the best ones, with three references:

| One more... | Points of plan success |
| --- | ---: |
| Eye of Jace | +1.20 |
| Elven Farsight | +1.07 |
| Serum Visions | +1.00 |
| Glistener Seer | +0.93 |
| Mystic Speculation, Otherworldly Gaze | +0.91 |
| Candy Trail, Giant's Boulder, Iron Suitcase | +0.78 |
| *A land* | *+2.08* |
| *A Bomb* | *+1.35* |
| *A ramp piece* | *+0.50* |

When several of them are played together, they add almost the sum: Serum Visions, Elven Farsight, Eye of Jace and Glistener Seer give +3.89.

**What it means.** The best ones are worth about as much as Preordain, which is already in the deck (+1.05), and about half as much as a land. They are good cards for the plan, but not what the deck needs most.

**Limits.** This model is simple: in it, Ponder and Brainstorm only draw a card, and only the plan counts. It left two questions open. What do the deck's draw spells really add, if each one does what its text says? And would others do it better?

### 6.2 What the five draw spells add (one_mana_draw)

> **Model C** · From 500,000 to 2 million games for each row · [tests/test_one_mana_draw](../tests/test_one_mana_draw/README.md)

**Question.** Today's deck plays Ponder, Preordain, Opt, Brainstorm and Gitaxian Probe. How many more games work because of them?

**How it was done.** The test plays today's deck and hands twice: with the five, and with five cards that do nothing in their places. Each spell does what its text says, and the player takes the best option for casting a Bomb by turn 4.

**Result.** With the five, the plan works in 63.1% of the games, and without them in 58.6%. **They add 4.4 points of plan success, and 1.8 with cards left.** Half of that is because they find a Bomb, and the other half because the commander comes on time more often. One by one:

| Card | Plan success | With cards left | Part that comes from choosing the card |
| --- | ---: | ---: | ---: |
| Ponder | +1.0 | +0.5 | +0.6 |
| Gitaxian Probe | +1.0 | +0.1 | – |
| Preordain | +0.9 | +0.5 | +0.5 |
| Opt | +0.7 | +0.2 | +0.3 |
| Brainstorm | +0.6 | +0.3 | +0.1 |

And other cards in the same five places:

| Five... | Plan success | With cards left |
| --- | ---: | ---: |
| 2-mana ramp pieces | +2.8 | −2.2 |
| **Today's draw spells** | **+4.4** | **+1.8** |
| 5-mana Bombs | +5.9 | +3.3 |
| Basic lands | +7.8 | +1.5 |
| 4-mana Bombs | +10.1 | +7.1 |

**What it means.** The five are useful, and better than more ramp. But five lands or five Bombs would help the plan more. What makes a draw spell good is that it chooses the card, not just that it draws one.

**Limits.** Only the first turns are measured. What these cards find later, such as protection, is not. That is why they stay in every version of the deck.

### 6.3 Which draw card is best on turn 1? (draw_ranking)

> **Model C** · 4 million games for each card · [tests/test_draw_ranking](../tests/test_draw_ranking/README.md)

**Question.** If choosing is what matters, is there a card that chooses better than the deck's five?

**How it was done.** The test has 28 cards that cost zero or one mana and draw a card: the deck's five and 23 more. Each one was put in today's deck with four of its draw spells, in place of Brainstorm if it is not one of the five. It was compared with a card that does nothing.

**Result.** Figure 9 shows the 28 cards in order. These gains are much larger than the ones in the last section, because they only count the games with the card in hand on turn 1, which are six of every hundred. Over all the games, Ponder adds 1.0 points.

![The 28 cards in order. Ponder adds 13.9 points of plan success, Portent 13.3, Preordain 13.0, Serum Visions 12.1 and Abundant Harvest 11.9. Brainstorm is 21st, with 8.0](figures/results-09-draw-cards.png)

*Figure 9. What each card adds in the games where it is in hand on turn 1, for the two percentages. Model C.*

- **Ponder is the best one,** followed by Portent, Preordain, Serum Visions and Abundant Harvest. They choose among several cards.
- **A card that only draws is worth much less.** Reach Through Mists adds 6.1 points, less than half as much as Ponder.
- **Gitaxian Probe is the best companion.** It costs no mana, so it does not take the place of another spell on turn 1.
- **Brainstorm is the weakest of the five for the plan.** The two cards that it puts back are the next two draws, so it hardly chooses.
- **Some cards help the plan but empty the hand.** Commune with Dinosaurs and Ancient Stirrings look for a land, so they leave fewer useful cards.

The best change for the deck is Portent and Serum Visions in place of Brainstorm and Opt:

| Draw cards | Today: plan success | Today: with cards left | Test 7: plan success | Test 7: with cards left |
| --- | ---: | ---: | ---: | ---: |
| Today's five | 63.1 | 45.5 | 66.4 | 52.7 |
| Portent and Serum Visions instead of Brainstorm and Opt | 63.6 | 45.8 | 66.9 | 53.0 |

**What it means.** The deck can gain about half a point with two one-mana cards. It is a small gain, but an easy one. At the table, if there are several one-mana draw spells in hand on turn 1, the best one should go first. Gitaxian Probe can go before it, because it is free: the other spell will then choose with one more card in hand.

**Limits.** From seventh place on, there are many ties. As before, nothing after the plan is measured. The cards from Test 6 that look but do not draw, such as Eye of Jace, have not been tried yet with this model.

### 6.4 Which are the best Bombs? (bomb_ranking)

> **Model F** · A score, not games · 171 cards · [tests/test_bomb_ranking](../tests/test_bomb_ranking/README.md)

**Question.** Test 7 asks for more Bombs, and the simulator only sees what they cost. Which ones put the most on the table if they are cast on turn 4, with the commander in play?

**How it was done.** Each card has a number, its *pressure*: what it does when it arrives, and what it keeps giving on the next turns. What is ready to attack earlier counts more, because the games end on turn 6 or 7. The value of each effect was not decided by hand. The owner gave an opinion on 43 cards, and the program looked for the values that agree best with it. In the end, they agree on 95% of the pairs of cards that the owner values differently. The list has 140 of the 171 cards. Most of the others are listed separately, because they cost 6 mana or more, or because they start one turn later.

**Result.** Figure 10 has the best 25 cards, with their pressure:

![The best 25 of the 140 Bombs. Quantum Misalignment has 40.5, Tendershoot Dryad 34.8 and Octomancer 28.8. Twelve of the 25 are already in the deck](figures/results-10-bombs.png)

*Figure 10. The best 25 of the 140 cards. Here there is always enough mana. Awaken the Woods, Sylvan Offering and Springleaf Parade can be cast for more or less, and they are counted at 5. Model F.*

- **The deck already has the best three,** and 12 of the best 25.
- The best four that it does not have are *The Theorist, Jace Beleren*; *Springleaf Parade*; *Garruk, Curse Breaker*; and *Overlord of the Hauntwoods*.
- Two 3-mana cards would be among the best 12, if the owner accepts Bombs of that cost: Council of Reeds and Chittering Dispatcher. So would Biowaste Blob, which costs 4 mana and makes its first copy one turn later.

**What it means.** The deck's Bombs are well chosen, so there is no hurry to change them. The list is for choosing the new ones.

**Limits.** From 12th place on, the cards are close to each other. The ranking assumes that there is always enough mana. With real mana, the 4-mana Bombs would move up: Esika's Chariot, for example, from 10th place to 5th. And where the list and the owner disagree, the owner's opinion counts more: Vivien, Monsters' Advocate deserves better than 20th place, and Garruk Wildspeaker worse than 25th.

### 6.5 Do the expensive cards arrive in time? (expensive_cards)

> **Model C**, with the rules of section 3.3 after turn 4 · 2 million games for each deck · [tests/test_expensive_cards](../tests/test_expensive_cards/README.md)

**Question.** The curve is not a reason to cut expensive cards (section 3.5). But the owner says that the games are decided on turn 6 or 7. The deck has nine cards that cost 6 mana or more, and only one of them, Hornet Queen, counts as a Bomb. Which ones arrive in time?

**How it was done.** The test plays today's deck with the new hands until turn 8. A card arrives when it is in hand and there is enough mana for it, even if the mana goes to something else.

**Result.** First, the mana. Figure 11 shows how often there is enough for a card that costs 5, 6, 7 or 8. On turn 6, only 41% of the games have seven mana, and 14% have eight.

![Games with 5, 6, 7 and 8 mana or more, by turn. On turn 6, 70% have six mana, 41% seven and 14% eight. On turn 7, 81, 58 and 34%](figures/results-11-expensive-cards.png)

*Figure 11. How often there is that much mana. Model C.*

Then, the cards. When one of the nine reaches the hand by turn 7, this is how often there has been mana for it:

| Cards | Mana | By turn 6 (%) | By turn 7 (%) |
| --- | :---: | ---: | ---: |
| Gruff Triplets; Rampaging Baloths; Season of Weaving | 6 | 56.5 to 59.1 | 74.5 to 76.9 |
| Avenger of Zendikar; Hornet Queen; Koma, Cosmos Serpent; Somberwald Beastmaster | 7 | 32.2 to 33.4 | 52.3 to 53.1 |
| Craterhoof Behemoth; Ezuri's Predation | 8 | 10.8 | 29.2 to 29.3 |

On turn 6, 44% of the games have at least one of the nine stuck in hand, because there has never been enough mana for it.

The owner finishes games with three of them: Craterhoof Behemoth, Season of Weaving and Somberwald Beastmaster. One of the three is ready in 12.4% of the games by turn 6, and in 18.9% by turn 7. With one more finisher that costs 5, it would be 21.6% and 28.8%.

**What it means.** **Nine is too many for games that end on turn 6 or 7.** The ones that stay should win the game, or almost, when they arrive. The owner keeps six of them for that reason. Of the other three, Koma and Gruff Triplets are the ones to leave, because Rampaging Baloths is one of the landfall cards. And a cheaper finisher would be worth more than another expensive one.

**Limits.** With opponents, everything arrives a little later. The mana from Treasures is not counted.

### 6.6 The ten changes (deck_changes)

> **Model C** · 2 million games for each row · [tests/test_deck_changes](../tests/test_deck_changes/README.md)

**Question.** This is where the road ends. If all the answers are put together with what the owner has said about how the deck is played, which cards should change, and what does each change give?

These are the owner's conditions:

- Games are decided on turn 6 or 7.
- Ramp has to put a land into play, because of landfall.
- The other players also stop threats, so about 12 answers are enough.
- Avenger of Zendikar, Hornet Queen, Craterhoof Behemoth, Somberwald Beastmaster, Ezuri's Predation and Season of Weaving stay.

**How it was done.** Today's deck was changed one step at a time.

**Result.** There are five steps. The first one is the new rule for the hands, and the other four swap the ten cards. Figure 12 shows the two percentages after each step, and the table has the cards:

![Plan success and success with cards left after each of the five steps. They go from 63.1 to 74.9, and from 45.5 to 58.8](figures/results-12-ten-changes.png)

*Figure 12. The two percentages after each step. Model C.*

| Leaves | Comes in | Why |
| --- | --- | --- |
| Littjara Mirrorlake | Willowrush Verge | It always enters tapped (section 5) |
| Mosswort Bridge | Waterlogged Grove | The same |
| Myriad Landscape | Barkchannel Pathway | The same |
| Island | Misty Rainforest | It finds Breeding Pool, and it triggers landfall twice |
| Koma, Cosmos Serpent | Applied Geometry | It costs 7 (section 6.5) |
| Gruff Triplets | Biowaste Blob | It costs 6 |
| Fertile Ground | Garruk Wildspeaker | Ramp that does not bring in a land (section 3.3) |
| Ilysian Caryatid | Forest | The same |
| Kenrith's Transformation | Rite of Replication | It answers only one creature (section 3.6) |
| Rapid Hybridization | Irenicus's Vile Duplication | The same |

In the end, the plan works by turn 5 in 91.4% of the games instead of 82.3%, and a second Bomb comes by turn 6 in 79.5% instead of 58.7%.

**What it means.** Swapping the four lands and the two expensive threats gives more than two thirds of the gain in plan success. And **what matters most in a new Bomb is that it costs 4.** If all five of them cost 5, plan success loses 3.1 points. For the simulator, any other Bomb of that cost would give almost the same, so these five names are only a suggestion. This is good news, because **the owner has ruled out Garruk Wildspeaker**: another 4-mana Bomb can take its place, and the percentages will hardly move. Relm's Sketching, which does the same as Rite of Replication, is one that the test suggests.

Other decisions change the result more. Each row changes one thing in the proposal:

| The proposal, but... | Plan success | With cards left | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: |
| *As it is: 37 lands and 13 ramp pieces* | *74.9* | *58.8* | *79.5* |
| The five Bombs cost 5 mana | 71.8 | 55.7 | 77.3 |
| Planar Genesis and Lotus Cobra leave instead of Fertile Ground and Ilysian Caryatid | 76.9 | 60.5 | 80.8 |
| Explore and Growth Spiral leave instead of Fertile Ground and Ilysian Caryatid | 76.6 | 59.8 | 80.5 |
| 15 ramp pieces | 75.1 | 57.9 | 78.1 |
| 12 ramp pieces | 74.3 | 59.2 | 80.7 |
| 11 ramp pieces | 73.1 | 58.9 | 81.5 |
| 36 lands, and one more Bomb | 74.4 | 59.3 | 80.5 |
| 38 lands, and one Bomb fewer | 75.3 | 58.1 | 78.3 |
| Rampaging Baloths leaves too, for another 4-mana Bomb | 75.9 | 59.5 | 81.7 |
| Today's hands | 76.4 | 55.5 | 75.0 |
| With six cards, always a ramp piece | 76.2 | 58.7 | 78.6 |
| With seven cards, also a land that makes green | 75.2 | 58.8 | 79.8 |

- **Which ramp leaves is a matter of taste, with a price.** For the plan alone, Planar Genesis and Lotus Cobra are the worst pieces, and swapping out those two instead would give 2.0 more points. The proposal keeps them because one of them can bring in a land, and the other one gives mana for each land.
- **Fewer ramp pieces cost the plan more than they give back.** With 12 instead of 13, plan success loses 0.6 points, and success with cards left gains 0.4. With 11, the plan loses 1.8 points, and success with cards left gains only 0.1.
- **One more land, or one fewer, is closer to an even trade.** With 38 lands, plan success gains 0.4 points, and success with cards left loses 0.7. With 36, the plan loses 0.5 points, and success with cards left gains 0.5.
- **The hands can ask for a little more.** Always asking for ramp with six cards gives 1.3 more points of plan success, but turns 5 and 6 are slightly worse.

**Limits.** There are no opponents. The answers that leave have a price that the simulator does not see: the chance of having one by turn 5 goes from 87.8% to 83.5%. And all the 4-mana Bombs are the same here, although Rite of Replication needs a creature worth copying, and Biowaste Blob does nothing until the next turn.

### 6.7 Other kinds of card (new_categories, a pilot)

> **A pilot, with an earlier version of model C** · 400,000 games for each row · [tests/test_new_categories](../tests/test_new_categories/README.md)

**Question.** All the tests so far move the same five types of card. Is there another kind that helps the plan without emptying the hand?

**How it was done.** This is a first look, or *pilot*. It was measured with an earlier version of the simulator, the one that GitHub keeps as commit `70732dd`, of 24 December 2026. In that version, Ponder and Brainstorm only draw a card and some rules about colours are simpler. So its numbers cannot be compared with the ones in the other sections: today's deck with the new hands gets 63.4% and 48.0% here, instead of 64.3% and 49.1%. The programs of the pilot only run with that version, as [section 8](#8-where-everything-is) explains.

Four Others leave, and four cards of a new kind come in:

- A **spell-land** is a spell with a land on its other side. It is played as a land only if no real land can do the same, and in hand it counts as a useful card.
- A **landcycler** can be discarded, for one or two mana, to look for a land.
- A **tutor** looks for a Bomb, or for ramp.
- A **shield** protects the commander.

**Result**

| Four Others become... | Today's deck: plan success | With cards left | With the ten changes: plan success | With cards left |
| --- | ---: | ---: | ---: | ---: |
| *Nothing changes* | 63.4 | 48.0 | 75.4 | 58.2 |
| **Spell-lands that can enter untapped** | **69.5** | **53.4** | **80.0** | **61.9** |
| 1-mana landcyclers | 66.1 | 50.4 | 78.4 | 60.6 |
| Spell-lands that always enter tapped | 64.1 | 48.7 | 76.6 | 58.7 |
| 1-mana tutors | 64.2 | 48.1 | 76.3 | 58.4 |
| 3-mana tutors | 63.5 | 48.0 | 75.5 | 58.2 |
| 2-mana landcyclers | 59.3 | 45.3 | 69.8 | 54.0 |
| *Basic lands* | 69.8 | 48.7 | 80.2 | 56.8 |
| *4-mana Bombs* | 70.7 | 53.5 | 78.9 | 60.5 |

**What the owner thinks of the spell-lands.** The owner only considers the ones that can enter untapped, by paying 3 life, and does not see them as a new kind of card: each one belongs to the type of its spell. Sink into Stupor and Bridgeworks Battle are Others, and Disciple of Freyalise and Sea Gate Restoration are Draw. The owner finds Sink into Stupor good, and thinks that Bridgeworks Battle, Disciple of Freyalise and Sea Gate Restoration can be useful. Turntimber Symbiosis would only be worth it with enough creatures in the deck. Hydroelectric Specimen is ruled out, because the owner prefers a counterspell against board wipes. And among the real lands, the owner sees Barkchannel Pathway, one of the ten changes, as a must.

The pilot also tried the five that are not ruled out, one after another. With all of them, the deck with the ten changes goes from 75.4% to 81.1%, and from 58.2% to 62.8% with cards left:

| Spell-lands, in the deck with the ten changes | Plan success | With cards left |
| --- | ---: | ---: |
| None | 75.4 | 58.2 |
| Sink into Stupor and Bridgeworks Battle | 77.9 | 60.2 |
| The same, and Disciple of Freyalise | 79.1 | 61.2 |
| The same, and Sea Gate Restoration | 80.1 | 61.9 |
| All five: the same, and Turntimber Symbiosis | 81.1 | 62.8 |

**Are there enough creatures for Turntimber Symbiosis?** It costs seven mana, looks at the top seven cards of the library, and puts a creature from among them into play. When it can be cast on turn 6, there is a creature Bomb among those seven cards 38.1% of the time in today's deck, and 42.9% with the ten changes. If expensive creatures that are not Bombs also count, such as Craterhoof Behemoth, it is 62.9% and 59.5%. This was measured with 1 million games, without colours.

**The shields** need an opponent, so here somebody tries to remove the commander in 15% or in 30% of the rounds. Four shields that cost nothing win back 3 or 6 points. If they cost one or two mana, they win back practically nothing, because the plan has already used all the mana.

**What it means.** **Of the four kinds, spell-lands that can enter untapped help the most.** They help the plan almost as much as four more lands, and they do not empty the hand. Protection helps the plan only if it is free, and tutors come too late for the first turns.

**Limits.** The test does not know what the four Others were worth, how good the spell side of each card is, or what paying 3 life for each spell-land costs in a real game. The rule for the hands was not searched again for these cards. It is not decided which of them come in, or which cards leave.

## 7. What is still open

### 7.1 Decisions for the owner

1. **Which of the ten changes to make.** None of them has been accepted yet, although the owner sees Barkchannel Pathway as a must. If the five new Bombs come in, another card has to take the place of Garruk Wildspeaker.
2. **How many ramp pieces to play, from 11 to 13, and which ones leave.** For the plan alone, the first ones to leave are Planar Genesis, Growth Spiral, Explore and Lotus Cobra. For landfall, they are Fertile Ground and Ilysian Caryatid.
3. **Whether to use the recommended rule for the hands,** and whether it should ask for more: a ramp piece with six cards, or a land that makes green with seven. The rule needs no new cards, so it can be tried in the next game.
4. **The draw spells.** Portent and Serum Visions could take the places of Brainstorm and Opt.
5. **The spell-lands from the pilot:** which ones come in, and which cards leave.
6. **The Bombs that do not fit the rules of the ranking.** Council of Reeds and Chittering Dispatcher cost 3 mana, and Biowaste Blob starts one turn later.

### 7.2 Questions for new tests

- **A ranking of ramp pieces,** like the one for the Bombs. It has not been made. There is only an idea of how to measure them.
- **The lands, all together.** Which basics and dual lands go best with the new cards, and not only how many.
- **Protection.** How many answers should there be, if somebody tries to remove the commander? Today, in 59% of the games that complete the plan, there is an answer in hand that costs three mana or less. The pilot is only a first look.
- **The new kinds of card, with today's simulator,** and with the rule for the hands searched again.
- **The cheap cards that look but do not draw,** such as Eye of Jace, with today's simulator. And what a draw spell is worth after turn 4.
- **The Bombs with real mana.** The ranking assumes that there is always enough.
- **Real games.** Write down the opening hand, the turn of the commander and of the first Bomb, and the useful cards in hand on turn 4. With 30 games the margin is ±17 points, and with 100 it is ±9. That is not enough to choose between two similar decks, but it would reveal a large mistake in the simulator.

## 8. Where everything is

All the tests were run again on 27 December 2026, with the program as it is now, and they gave the numbers in this document. The pilot was repeated too, with its own version of the simulator.

Once the environment is ready and active (the [README](../README.md) explains how), the notebooks are opened with `jupyter lab`, and the other tests are run from the main folder of the repository. For example:

```bash
python tests/test_land_count/run.py
```

**The pilot is the exception.** It does not run with today's simulator, which no longer has some of the functions that its programs use. It only runs with the version that it was measured with: commit `70732dd` on GitHub, of 24 December 2026. To repeat it, get a separate copy of the repository at that commit, and put the folder `tests/test_new_categories` in it.

The table below has the program of each test, the files with its results, and how long it takes. In each folder in `tests/`, the results are next to the program, with a `README.md` that has more tables than this document.

| Test | Program | Results | Time |
| --- | --- | --- | ---: |
| Tests 1 to 6 | The notebooks `test1-…` to `test6-…` | `data/test1_*` to `data/test6_*`. Test 2's results are only in its notebook | 8 min in all |
| Test 7 | `test7-deck-optimization.ipynb` | `data/test7_*.csv`. The versions in this document are in `test7_report.csv` | 14 min |
| bomb_ranking | `tests/test_bomb_ranking/run.py` | `results.csv`, `cards.csv` | 10 s |
| color_sources | `tests/test_color_sources/run.py` | `results.csv`, `lands.csv`, `ramp.csv`, `cards.csv` | 1.5 min |
| deck_changes | `tests/test_deck_changes/run.py` | `results.csv` | 1 min |
| draw_ranking | `tests/test_draw_ranking/run.py` | `results.csv` | 1.5 min |
| mana_curve | `tests/test_mana_curve/run.py` | `results.csv` | 40 s |
| new_categories | `tests/test_new_categories/run.py` and `late_faces.py`. They only run with the simulator of commit `70732dd` | `results_1.csv` to `results_5.csv` | 4 min |
| The other nine | `run.py`, in the folder of each one: expensive_cards, glue_cards, interaction_swaps, land_count, landfall_ramp, one_mana_draw, overlap_cards, ramp_draw_split and templates | `results.csv` | 30 s or less each |

There is one more notebook, `main-simulator.ipynb`. It is an introduction to the first simulator, and it plays different games each time, so its numbers move a little. Tests 1 to 4 answer the same questions with more care. The [optimization report](optimization-report.md) is the full study of Test 7, and the [Simulation manual](simulation-manual.md) explains how the games are played and how they are checked.

Two results in section 2 are not stored in any file. What is missing when the plan fails (Figure 3) is calculated by the program that draws the figures, `manuals/figures/make_figures.py`. Test 4's gains with other shuffles are an average of 20 seeds, from 1,000,000 to 20,000,000.

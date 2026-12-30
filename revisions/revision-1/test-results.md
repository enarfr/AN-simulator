# AN-simulator: Tests and Results

> **Revision 1 of the deck.** This is a copy from 30 December 2026, and it does not change any more. The document in use is [manuals/test-results.md](../../manuals/test-results.md).

*What to change in the Adrix and Nev, Twincasters deck, and why: all the tests in the order of a game, on one deck that changes step by step. Updated on 30 December 2026.*

This document brings together all the tests in this repository. They follow a game. First, what stops the plan today. Then the opening hand, the lands, turns 1, 2 and 4, and turns 5 to 7. Each step starts with the deck that the one before has left, changes it, and leaves it for the next one. The last step is the deck that this study proposes: how many cards of each type, and the rankings to choose them.

It is written for Commander players with a technical background. How the simulator works is explained in another document, the [Simulation manual](simulation-manual.md), and each of the two can be read without the other.

| | |
| --- | --- |
| **The results** | [Summary](#summary) |
| **Before the tests** | [How to read this document](#how-to-read-this-document) |
| **The steps** | [1. The starting point](#1-the-starting-point) · [2. The opening hand](#2-the-opening-hand) · [3. The lands](#3-the-lands) · [4. Turn 1: the draw cards](#4-turn-1-the-draw-cards) · [5. Turn 2: the ramp](#5-turn-2-the-ramp) · [6. Turn 4: the Bombs](#6-turn-4-the-bombs) · [7. Turns 5 to 7: the answers](#7-turns-5-to-7-the-answers) · [8. The proposed deck](#8-the-proposed-deck) |
| **What is left** | [9. What is still open](#9-what-is-still-open) · [10. Programs and data](#10-programs-and-data) |

## Summary

The plan of the deck is to have its commander in play on turn 3, and to cast a **Bomb**, one of its main threats, by the end of turn 4. With today's deck, the plan works in **63.1%** of the simulated games. With another mulligan rule and 18 other cards, it would work in **81.5%**. The games that also leave three or more useful cards in hand would go from **45.6%** to **65.9%** (Figure 1). Two of those cards take the deck from 36 lands to **38**, the number that this study suggests.

![Plan success and success with cards left after each step. They go from 63.1 to 81.5, and from 45.6 to 65.9. The lands and the ramp are the steps that add most](figures/results-01-the-steps.png)

*Figure 1. The two main percentages after each step. Every step starts with the deck of the one before.*

| Step | Question | Answer | Plan success | With cards left |
| --- | --- | --- | ---: | ---: |
| [1. The starting point](#1-the-starting-point) | What stops the plan today? | The commander comes late, there is no Bomb, or there is no mana for it | 63.1 | 45.6 |
| [2. The opening hand](#2-the-opening-hand) | Which hands are worth keeping? | With seven cards, ask for a Bomb too, unless the rest is very good. With fewer, accept slower hands | 64.3 | 49.2 |
| [3. The lands](#3-the-lands) | Which ones, and how many? | Colours and tapped lands cost about 8 points, and four better lands win back more than half. The deck needs 38, and the last two come in at step 8 | 68.8 | 53.0 |
| [4. Turn 1](#4-turn-1-the-draw-cards) | Which draw cards are the best? | The ones that choose among several cards. Two of the five change | 69.4 | 53.5 |
| [5. Turn 2](#5-turn-2-the-ramp) | Which ramp pieces, and how many? | 13 instead of 15, with four more of one mana | 74.9 | 59.8 |
| [6. Turn 4](#6-turn-4-the-bombs) | Which Bombs, and which expensive cards? | Bombs of four mana. Of the nine expensive cards, one leaves | 77.6 | 62.0 |
| [7. Turns 5 to 7](#7-turns-5-to-7-the-answers) | How many answers does the deck need? | 13 instead of 15 | 79.7 | 63.6 |
| [8. The proposed deck](#8-the-proposed-deck) | How many cards of each type, and which ones? | 38 lands, 13 ramp pieces, 23 Bombs, 5 draw cards and 23 Others. Each type has its ranking, to choose the cards | **81.5** | **65.9** |

**How many cards of each type**

| | Lands | Ramp | Bombs | Draw | Others |
| --- | ---: | ---: | ---: | ---: | ---: |
| Today | 36 | 15 | 17 | 5 | 27 |
| Leave | 4 | 6 | 0 | 2 | 6 |
| Come in | 6 | 4 | 6 | 2 | 2 |
| **The proposed deck** | **38** | **13** | **23** | **5** | **23** |
| *Its ranking* | [Lands](#the-lands) | [Ramp](#the-ramp) | [Bombs](#the-bombs) | [Draw cards](#the-draw-cards) | [None](#the-others) |

*In all, 18 cards leave and 18 come in. Three cards count twice: Tangled Florahedron, as a land and as a ramp piece, and two new spells that are also lands, as lands and as Others.*

This is not a closed list of changes. The owner will decide them one by one, and [section 8](#8-the-proposed-deck) has the ranking of each type for that, with the cards of today's deck and the ones that this study uses.

**Which hands to keep.** This is what a hand needs, with today's rule and with the recommended one:

| Cards | Today | Recommended |
| --- | --- | --- |
| 7, with a Bomb | 2 or more lands, and ramp | 2 or more lands, and ramp |
| 7, without a Bomb | 2 or more lands, and ramp | 3 or 4 lands, and exactly 1 ramp piece |
| 6 | 2 or more lands, and ramp | 2 or more lands, and ramp |
| 5 | 2 or more lands, and ramp | 2 or more lands, or 1 land and ramp |
| 4 | 2 or more lands, and ramp. If not, 3 cards | Any hand |
| *What goes to the bottom first* | Others | Ramp (keep 1), then lands (keep 3), then Others |

*The steps of this study also keep six cards with three or more lands and a Bomb. For the proposed deck it is better to always ask for a ramp piece: 83.1% instead of 81.5%, with the same cards left ([section 8.1](#81-what-is-one-more-card-of-each-type-worth)).*

**Conclusions**

- **The plan needs its mana on time.** The changes that help most are the ones that save a mana, or a turn: lands that enter untapped, ramp of one mana, and Bombs of four mana instead of five.
- **The new mulligan rule needs no new cards.** On its own, it adds 1.2 points of plan success and 3.6 with cards left. The owner will use it ([section 2](#2-the-opening-hand)).
- **Three lands that always enter tapped cost 3.4 points of plan success.** They are Littjara Mirrorlake, Mosswort Bridge and Myriad Landscape ([section 3](#3-the-lands)).
- **The upgrade should have 38 lands, two more than today,** counting Tangled Florahedron. They take the places of two Others. Up to 38, each land adds more than a point of plan success, and the games keep their spare cards ([section 3.2](#32-how-many-lands)).
- **For the owner, the value of Brainstorm is not in these numbers.** It is to find an answer at instant speed, in the middle or at the end of the game, and this simulator does not measure it. For the plan, it is the weakest of the five draw cards ([section 4.1](#41-which-draw-card-is-best-on-turn-1)).
- **The deck has too much ramp, and part of it is slow.** Explore, Growth Spiral and Planar Genesis give half of what Rampant Growth gives, or less ([section 5](#5-turn-2-the-ramp)).
- **A new Bomb should cost four mana.** If the six new ones cost five, the proposed deck would lose 2.9 points ([section 6](#6-turn-4-the-bombs)).
- **What still stops the proposed deck is the commander.** It is not in play on turn 3 in 14.1% of the games, and that is three quarters of the failures. The best candidates to improve it are more spells that are also lands: with two more, the plan would work in 83.1% of the games, and in 67.8% with cards left ([section 8.2](#82-which-spells-can-also-be-lands)).

**What is decided, and what is not.** The owner will use the new mulligan rule, and has accepted 38 lands. Two cards stay by the owner's decision: Koma, Cosmos Serpent and Twitching Doll. The other changes are open, and the decklist has not changed. [Section 9](#9-what-is-still-open) has the decisions that are left.

**What the percentages mean.** They are goldfish percentages: there are no opponents. They measure how often the deck assembles its plan, not how often it wins.

## How to read this document

### The plan and the types of card

The commander, *Adrix and Nev, Twincasters*, costs {2}{G}{U} and doubles the tokens that are created under its controller's control. The plan is to cast it on turn 3, and a card that makes many tokens on turn 4:

| Turn | What the plan needs |
| :---: | --- |
| 1 | A land, and a one-mana card if there is one: ramp or a draw card |
| 2 | A land and a ramp piece |
| 3 | A land and the **commander**, paid for with three lands and the ramp piece |
| 4 | A land and a **Bomb**, whose tokens the commander doubles |

Each of the 99 cards has one type, which says what it does for the plan:

| Type | Today | What it is | Examples |
| --- | ---: | --- | --- |
| **Land** | 36 | The lands | Forest, Command Tower |
| **Ramp** | 15 | Mana on top of the land drops | Rampant Growth, Sol Ring |
| **Bomb** | 17 | The main threats. Most of them make tokens | Hornet Queen, Esika's Chariot |
| **Draw** | 5 | Card draw and selection for one mana or none | Ponder, Gitaxian Probe |
| **Other** | 27 | The rest: interaction, protection, and threats that are too slow for the plan | Counterspell, Craterhoof Behemoth |

Three terms appear in most of the tests:

- A **useful card** is a Bomb, a Draw or an Other: a card that is still worth something in hand when there is enough mana.
- An **answer** is a card that removes, counters or protects something. Most answers are Others.
- **Tangled Florahedron** can be a ramp piece or a land, and the numbers in this document count it as both. So the numbers of the five types add up to 100, with 99 cards.

### The percentages

- **Plan success.** The commander is in play, and a Bomb has been cast by the end of turn 4.
- **Success with cards left.** The same, with three or more useful cards still in hand at the end of turn 4.

Plan success alone favours decks with too many lands, which cast their Bomb on time and have nothing else to do. The second percentage corrects that, and [section 1.3](#13-the-best-numbers-of-each-type-test-21) has an example.

When the plan does not work, the first thing that was missing counts: the **commander** on turn 3, a **Bomb** in hand, or the **mana** to cast it. These three causes and plan success add up to 100.

Two more percentages look at the slower games: the **plan by turn 5**, and a **second Bomb by turn 6**.

### One deck and one simulator

All the percentages of the plan come from the same simulator, with the real cards of the deck: their costs, their colours, the lands that enter tapped, and the text of the draw cards. The first tests used a simpler one. They have been repeated with today's, so their numbers are new too.

- **Each step starts with the deck of the one before.** The versions of that deck play the same 2 million games, with the same shuffles, and their percentages are at the end of each step.
- **The tests inside a step may use another deck,** because they were made at different times: today's, or the one that Test 2.1 recommends, with 37 lands, 11 ramp pieces and 20 Bombs. Each test says which one. The rows of a table can always be compared with each other.
- **Precision.** With a million games, the margin at 95% confidence is ± 0.1 points. The same deck can get 64.2, 64.3 or 64.4 in different tests, because they do not play the same games.
- **Gains are more precise than percentages.** In each test, all the decks see the same shuffles. The gain of swapping one card has a margin of ± 0.03 points with a million games, instead of ± 0.13 with separate shuffles ([manual, section 10](simulation-manual.md#10-compare-two-decks)). They are calculated before rounding, so the last digit does not always match.
- **When a card comes in, another one leaves.** In most tests it is an Other, because the simulator does not know what an Other is worth. So "one more land adds two points" is a statement about the plan. It does not mean that every Other is worse than a land.
- **New cards are often generic.** "A 4-mana Bomb" is any Bomb with that cost, because the simulator only sees what it costs.

Some questions need another kind of measure, such as exact chances or a score for each card. The tests that use one explain it.

### The tests

The number of a test is its step and its place in it. In each step, one or two tests **decide** what changes. The others **support** it: they check the answer, or look at a question next to it. Figure 2 has all of them.

![The eight steps in the order of a game, each one with its question, the tests that decide it and the ones that support it](figures/results-02-the-tests.png)

*Figure 2. The 23 tests, by step. The ones in bold decide what changes in the deck.*

Many of the questions come from videos about building Commander decks, whose advice is collected in the [Knowledge library](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/Knowledge_library/README.md) of this repository. That advice is for any deck, and these tests check whether it holds for this one.

## 1. The starting point

Today's deck has 36 lands, 15 ramp pieces, 17 Bombs, 5 draw cards and 27 Others. A hand is kept if it has two lands and a ramp piece. After a mulligan, the Others are the first cards to go to the bottom. All the tests use the London mulligan with the first one free: each new hand has seven cards, and when one is kept, one card goes to the bottom for each mulligan after the first. So the hands have 7, 7, 6, 5, 4 and 3 cards.

### 1.1 What stops the plan today?

> **Test 1.1** · Decides what to look for · 2 million games for each row · [tests/1.1_mulligan_count](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/1.1_mulligan_count/README.md)

**Question.** How often does the plan work, and what is missing when it does not? Would more mulligans solve it?

**How it was done.** Today's deck and today's rule, with a limit of 0 to 5 mulligans.

**Result.** The first mulligan, which is free, adds 10.4 points of plan success (Figure 3, left). The second one adds 4.8, the third 1.9, the fourth 0.5, and the fifth nothing. Success with cards left is highest with two mulligans, and from there on each one takes a little away.

![On the left, plan success and success with cards left with a limit of 0 to 5 mulligans: they go from 45.5 to 63.1, and from 37.5 to 45.6. On the right, how the games end: in 15.9 of every 100 there is no commander on turn 3, in 10.7 there is no Bomb, and in 10.3 there is no mana for it](figures/results-03-what-stops-the-plan.png)

*Figure 3. What mulligans give (left), and how the games end with up to five of them (right).*

The plan fails in 36.9 of every 100 games, and it has three causes. In 15.9, the commander is not in play on turn 3. In 10.7 it is, but there is no Bomb in hand on turn 4. In the other 10.3 there is a Bomb, but no mana for it.

**What it means**

- **More mulligans are not the answer.** The rule has to ask for something else, and [step 2](#2-the-opening-hand) looks for it.
- **The three causes need different cards.** The commander needs lands and ramp on the first three turns. The other two causes need more Bombs, and cheaper ones.
- **Part of the problem is the lands.** If any land paid for anything, right away, the plan would work in 71.2% of the games. [Step 3](#3-the-lands) looks at them.

**Limits.** A plan that is one turn late counts as a failure. By turn 5, it is done in 82.3% of the games.

### 1.2 What would one more card of each type add?

> **Test 1.2** · Decides what to look for · 2 million games for each row · [tests/1.2_one_more_card](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/1.2_one_more_card/README.md)

**Question.** Which type of card would help today's deck most, and does it keep helping when there are more of them?

**How it was done.** From one to eight Others leave, and cards of a single type take their places.

**Result.** Figure 4 has the points that they add. These are the ones of the first card, and of the eight:

| Others that become... | One: plan success | With cards left | Eight: plan success | With cards left |
| --- | ---: | ---: | ---: | ---: |
| **4-mana Bombs** | **+2.4** | **+1.7** | **+13.2** | **+8.6** |
| Lands | +1.8 | +0.5 | +11.3 | −1.7 |
| 5-mana Bombs | +1.4 | +0.8 | +7.8 | +3.8 |
| Draw cards, like Preordain | +0.9 | +0.5 | +5.6 | +2.7 |
| Ramp pieces, like Rampant Growth | +0.7 | −0.3 | +3.7 | −6.6 |

![Points that one to eight more cards of each type add. For the plan, the highest lines are the ones for 4-mana Bombs and lands. With cards left, the Bombs keep growing, the lands stop at three and the ramp falls](figures/results-04-one-more-card.png)

*Figure 4. What the new cards add to plan success (left) and to success with cards left (right).*

**What it means**

- **A 4-mana Bomb is the best card to add,** for both percentages. With the commander on turn 3, it can be cast on turn 4 even if the fourth land does not come. One that costs five gives half as much.
- **Lands help the plan almost as much, but they empty the hand.** After three more, success with cards left starts to fall.
- **More ramp hardly helps.** The deck has enough pieces. What can improve is which ones they are, and [step 5](#5-turn-2-the-ramp) looks at that.

**Limits.** The simulator does not know what the Others that leave are worth. So this study only takes out an Other when there is another reason for it, in steps 6 and 7.

### 1.3 The best numbers of each type (Test 2.1)

> **Test 2.1** · Supports it · 600,000 games for each of the 120 decks, and 2 million for the final ones · [tests/2.1_deck_optimization](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/2.1_deck_optimization/deck-optimization.ipynb) · Full study: [optimization report](optimization-report.md)

**Question.** If the Others and the draw cards stay, how should the rest of the places be shared among lands, ramp pieces and Bombs?

**How it was done.** There were 120 decks, with 32 to 43 lands, 7 to 16 ramp pieces, and Bombs in the other places. The best mulligan rule depends on the numbers of cards and the other way round, so the test searched for both in turns until neither of them changed. The rule is in [section 2.1](#21-which-hands-leave-cards-to-play). The criteria were fixed before the search:

1. The highest success with cards left wins.
2. If two decks are less than 0.5 points apart, the one that does better on turns 5 and 6 wins.
3. There are two limits. At most 5.3% of the games can have three or more spare lands in hand on turn 4, and the opening hand must have at least 6.4 cards on average.

**Result.** Plan success keeps growing up to 41 lands (Figure 5, left), but success with cards left is highest with **37 lands, 11 ramp pieces and 20 Bombs** (right). Lands and ramp make the plan faster, but they take the place of Bombs, and the spare ones do nothing in hand.

![Two tables with 120 decks each. Plan success is highest around 41 lands and 11 or 12 ramp pieces, and success with cards left around 37 lands and 11 ramp pieces](figures/results-05-lands-and-ramp.png)

*Figure 5. The 120 decks, all with the mulligan rule of section 2.1. The darker, the better. The places that are not lands or ramp pieces are Bombs.*

If plan success were the only criterion, the best deck would be another one:

| | Today | Best for the plan alone | Best with cards left |
| --- | ---: | ---: | ---: |
| Lands / ramp / Bombs | 36 / 15 / 17 | 41 / 11 / 16 | 37 / 11 / 20 |
| Plan success | 63.1 | **71.8** | 66.4 |
| Success with cards left | 45.6 | 46.1 | **52.8** |
| No useful card left after turn 8 | 49.9 | 61.7 | 43.3 |

*Each deck with its own mulligan rule.*

The deck in the middle completes its plan more often than the others, but in 62 of every 100 games it has nothing left to play after turn 8. That is why there are two percentages.

**What it means.** The direction is clear: **fewer ramp pieces, and Bombs in their places.** The exact number of ramp pieces is not. From 10 to 12, success with cards left changes by less than 0.7 points, and with 13 it loses 1.3.

These numbers are for generic cards, and they depend on what the new ones cost:

| If... | Lands / ramp / Bombs | Plan success | With cards left |
| --- | :---: | ---: | ---: |
| *Nothing changes: the new Bombs cost 5 mana* | 37 / 11 / 20 | 66.4 | 52.8 |
| The new Bombs cost 4 mana | 37 / 11 / 20 | 69.1 | 55.4 |
| The new Bombs cost 6 mana | 37 / 11 / 20 | 63.4 | 50.8 |
| Three of the ramp pieces cost 1 mana | 37 / 11 / 20 | 69.6 | 55.7 |
| There are six Others fewer | 38 / 11 / 25 | 70.9 | 55.0 |
| There are six Others more | 36 / 10 / 16 | 59.4 | 48.8 |

**Limits.** So the rest of this study does not copy these numbers. It chooses real cards, one type at a time, and with cheaper ramp and cheaper Bombs the numbers move: the proposed deck has 38 lands, 13 ramp pieces and 23 Bombs.

### Where the deck starts

| | Plan success | With cards left | Commander late | No Bomb | No mana for it |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Today** | **63.1** | **45.6** | 15.9 | 10.7 | 10.3 |

The next steps follow a game. The first one is the opening hand, because it needs no new cards.

## 2. The opening hand

The opening hand is the first decision of a game, and changing it needs no new cards. A mulligan rule has two parts: which hands to keep, and which cards go to the bottom. Today's rule asks the same of every hand, two lands and a ramp piece, and puts back the Others first.

### 2.1 Which hands leave cards to play?

> **Test 2.1** · Decides the step · 2 million games for each row · [tests/2.1_deck_optimization](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/2.1_deck_optimization/deck-optimization.ipynb) · Full study: [optimization report](optimization-report.md)

**Question.** Which rule gives the highest success with cards left? It can be different for hands of 7, 6, 5 and 4 cards.

**How it was done.** The test looked at the 120 orders for the bottom, each one with 7 ways of setting cards aside, and at 23,520 rules for what to keep. A simplified deck, which can be calculated exactly, was used to choose the best 128 rules, and those were played with the real cards. The search used the numbers of cards that the same test recommends: 37 lands, 11 ramp pieces and 20 Bombs. Here the rule is measured with today's deck.

**Result.** The new rule has three parts. The table adds them one after another:

| Today's deck, with... | Plan success | With cards left | Opening hand |
| --- | ---: | ---: | ---: |
| Today's rule | 63.1 | 45.6 | 6.60 |
| 1. Another order to put cards back | 62.6 | 46.8 | 6.59 |
| 2. The same, and seven cards with a Bomb | **64.9** | 48.2 | 6.38 |
| 3. The same, and slower hands with six cards or fewer | 64.3 | **49.2** | 6.55 |

**1. What goes to the bottom.** First, set aside up to three lands, one ramp piece and one Bomb, which stay in hand. The rest goes back in this order: ramp, lands, Others, draw cards and Bombs. A second ramp piece or a fourth land does little on turn 4, and an Other is a card to play later.

**2. Seven cards.** Figure 6 has the value of each opening hand. Another mulligan is worth 45%, so the blue hands are better than a mulligan, and the red ones are worse.

![Success with cards left for each opening hand, by its lands and ramp pieces, with a Bomb and without one. The best hand has three lands, one ramp piece and a Bomb: 82. Without a Bomb, only the hands with three or four lands and one ramp piece are kept: 56 and 52](figures/results-06-which-hands.png)

*Figure 6. Success with cards left (%) if each hand of seven cards is kept, in the deck that Test 2.1 recommends. The black line surrounds the ones that the new rule keeps.*

With a Bomb, two or more lands and one or more ramp pieces are enough. Without one, the hand is kept only with three or four lands and exactly one ramp piece. The line also includes five hands that are a little worse than a mulligan, such as two lands and three ramp pieces with a Bomb. They are rare, and leaving them out would make the rule harder to remember.

**3. Six cards or fewer.** From the second mulligan on, each new hand costs a card, so a slow hand is better than a smaller one:

- With **six** cards, two lands and a ramp piece are enough, or three lands and a Bomb.
- With **five**, two lands are enough, or one land and a ramp piece.
- With **four**, any hand is kept.

**What it means.** With the new rule, the plan works more often although the commander is slower:

| Percentage of games | Today's hands | New hands | Change |
| --- | ---: | ---: | ---: |
| The commander is not in play on turn 3 | 15.9 | 20.4 | +4.5 |
| It is in play, but there is no Bomb in hand | 10.7 | 5.7 | −5.0 |
| There is a Bomb, but no mana for it | 10.3 | 9.6 | −0.7 |
| **The plan works** | **63.1** | **64.3** | **+1.2** |

The gain is larger on the next turns. The plan is done by turn 5 in 85.2% of the games instead of 82.3%, and there is a second Bomb by turn 6 in 64.1% instead of 58.7%.

**Limits.** The third part gives cards and takes plan success. If turn 4 is what matters most, there is a middle way: always asking for a ramp piece with six cards too. It gives 64.9% and 48.9%. In the proposed deck, that option is the best one ([section 8.1](#81-what-is-one-more-card-of-each-type-worth)).

### 2.2 What should go to the bottom first?

> **Test 2.2** · Supports it · 500,000 games for each order, and 2 million for the ones in the table · [tests/2.2_bottom_order](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/2.2_bottom_order/README.md)

**Question.** After the second mulligan one card goes to the bottom, after the third two, and so on. Which ones should go first?

**How it was done.** Five types of card can be put in 120 orders. Today's deck and hands were played with all of them, first with two mulligans at most and then with five. The two lands and the ramp piece that every hand needs only go back if there is nothing else.

**Result.** These are the best orders, today's, and the one of the new rule:

| The first ones to go back | Plan success | With cards left |
| --- | ---: | ---: |
| Others, ramp, draw, lands and Bombs: the best one for the plan | **63.3** | 45.8 |
| Others, ramp, draw, Bombs and lands: today's | 63.1 | 45.6 |
| Ramp, lands, Others, draw and Bombs, but a third land and a Bomb stay: the new rule | 62.6 | 46.8 |
| Ramp, lands, Others, draw and Bombs: the best one with cards left | 61.7 | **46.9** |

With two mulligans at most, the best orders also start with the Others for the plan, and with ramp and lands for the cards that are left.

**What it means.** Each percentage asks for a different order. For the plan alone, the Others go first, as today. To have something left, it is better to keep them, and to put back the second ramp piece and the spare lands. **In both cases, the Bombs are the last to go:** the orders that start with them lose up to 4.4 points. If a third land and a Bomb stay too, as in the new rule, the plan gets back one of the points that it lost, and the cards that are left hardly change.

**Limits.** The hands that are kept are today's. With the new ones, Test 2.1 compared the 120 orders again.

### 2.3 Should every hand need the same?

> **Test 2.3** · Supports it · 1 million games for each rule · [tests/2.3_keep_rule](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/2.3_keep_rule/README.md)

**Question.** Today's rule asks the same of every hand. Is it the best rule of that kind, and does it help to ask for something different when there are fewer cards?

**How it was done.** Today's deck was played with 85 rules. They ask for up to four lands, two ramp pieces, two Bombs and one draw card, and always the same in every hand.

**Result.** The best ones, and some of the others:

| Every hand needs at least... | Plan success | With cards left | Commander on turn 3 | Opening hand |
| --- | ---: | ---: | ---: | ---: |
| 2 lands, 1 ramp piece and 1 Bomb | **66.4** | 44.3 | 77.5 | 6.15 |
| **2 lands and 1 ramp piece (today)** | 63.1 | 45.6 | 84.1 | 6.60 |
| 3 lands and 1 ramp piece | 62.7 | 35.0 | 86.0 | 5.94 |
| 1 land and 1 ramp piece | 56.8 | 44.1 | 75.0 | 6.83 |
| 2 lands | 51.9 | 41.7 | 67.2 | 6.95 |
| *Nothing: the first hand is kept* | 45.5 | 37.5 | 59.2 | 7.00 |
| *The new rule of Test 2.1* | 64.4 | **49.2** | 79.6 | 6.55 |

**What it means.** **Today's rule is already the best one that asks the same of every hand,** if the cards that are left count. Asking for a Bomb too gives 3.2 points more of plan success, but the hands are smaller, and success with cards left loses 1.3. The new rule does better because it asks for the Bomb only with seven cards, and for less with five or four.

**Limits.** The order for the bottom is today's, Others first. These rules cannot say "a Bomb, or three lands", and the ones of Test 2.1 can.

### 2.4 What do the bad hands lack?

> **Test 2.4** · Supports it · 1 million games for each row, and exact chances · [tests/2.4_glue_cards](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/2.4_glue_cards/README.md)

**Question.** One of the videos calls *glue* the cheap cards that are good with any hand, such as the ones that draw a card, and suggests swapping eight expensive cards for them. To know which glue a deck needs, it says, look at the bad hands and ask what would have saved them. What do this deck's bad hands lack?

**How it was done.** First, exact chances were used to look at all the seven-card hands that the new rule sends back, and at the card that would have changed that. Then, the deck that Test 2.1 recommends was played with its eight most expensive Others swapped for other cards.

**Result.** The new rule sends back 58% of the first hands in today's deck, and 63% in the recommended one. This is what would have saved them:

| | Today's deck | Test 2.1's deck |
| --- | ---: | ---: |
| A ramp piece | 44% | 57% |
| A land | 20% | 15% |
| A Bomb | 16% | 8% |
| Either a Bomb or a land | 3% | 3% |
| Nothing: two cards would have to change | 17% | 16% |

And this is what the eight places give with other cards:

| The eight most expensive Others become... | Plan success | With cards left | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: |
| *They stay* | 66.5 | 52.8 | 71.6 |
| 8 spells that draw a card and cost one blue mana | 68.8 | 51.8 | 78.2 |
| 8 copies of Preordain | 71.5 | 55.3 | 82.3 |
| 8 ramp pieces | 74.4 | 50.1 | 78.9 |
| 8 Bombs that cost 5 mana | 70.3 | 55.1 | 84.6 |
| **2 lands, 2 ramp pieces and 4 Bombs** | **75.1** | **55.4** | **83.9** |

**What it means.** **For the plan, this deck's glue is ramp:** it is what most of the bad hands lack, and eight more pieces give 74.4%, against 71.5% with eight copies of Preordain. **With cards left it is the other way round,** 50.1% against 55.3%, because ramp empties the hand. Draw that does not choose the card gives less than Preordain in both. [Step 4](#4-turn-1-the-draw-cards) looks at which draw cards choose best.

**Limits.** The new rule asks for ramp in almost every hand, so ramp was likely to be what is missing. Eight copies of Preordain are only an experiment, because the deck can have only one. And the test does not say if ramp that does something else is better, because it only counts the mana of a piece.

### The deck after step 2

No card changes, only the mulligan:

| | Plan success | With cards left | Commander late | No Bomb | No mana for it |
| --- | ---: | ---: | ---: | ---: | ---: |
| Before | 63.1 | 45.6 | 15.9 | 10.7 | 10.3 |
| **After** | **64.3** | **49.2** | 20.4 | 5.7 | 9.6 |

**What is still missing.** The games without a Bomb have been cut in half. In exchange, the commander is late in one game out of five. The next step looks at what the commander needs first: lands.

## 3. The lands

After the new mulligan rule, the commander is late in 20.4% of the games, and that is the most common failure. Its first cause is in the lands. The commander needs a green and a blue source on turn 3, and a land that enters tapped gives its mana a turn later.

### 3.1 What do colours and tapped lands cost?

> **Test 3.1** · Decides the step · 1 million games for each row · [tests/3.1_color_sources](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/3.1_color_sources/README.md)

**Question.** How much does the plan lose because of the colours and of the lands that enter tapped, and which lands would help?

**How it was done.** The test plays today's deck with the new hands, first without these two problems and then with each one. After that, it plays the same deck with other lands.

**Result**

| Today's deck, with the new hands | Plan success | With cards left | Commander on turn 3 |
| --- | ---: | ---: | ---: |
| Any land pays for anything, right away | 72.8 | 55.9 | 86.5 |
| Only tapped lands count | 68.3 | 52.4 | 83.4 |
| Only colours count | 68.9 | 53.1 | 82.9 |
| **Both, as in a real game** | **64.4** | **49.2** | **79.6** |

**Colours and tapped lands cost the plan about 8 points**, some four each. The deck has enough sources of both colours: 29 of green and 24 of blue, and the commander needs 16 of each. It still loses those points, because the plan needs green on turn 2 and both colours on turn 3, and there is no time to wait.

**Which lands cost most.** Figure 7 compares each land with a Forest in its place.

![What each land in the deck adds or takes away, compared with a Forest. Myriad Landscape, Littjara Mirrorlake and Mosswort Bridge take away between 1.0 and 1.4 points. Breeding Pool adds 1.3](figures/results-07-lands-of-the-deck.png)

*Figure 7. Each land in today's deck, compared with a Forest in its place. From Test 2.1, with the numbers of cards and the hands that it recommends.*

**Three lands always enter tapped, and each of them costs a point or more:** Myriad Landscape, Littjara Mirrorlake and Mosswort Bridge. With three basics in their places, plan success goes from 64.4% to 67.8%. The three that only sometimes enter tapped are practically as good as a basic, because they make both colours. Breeding Pool is the best of all: it makes both colours, it enters untapped, and some ramp pieces can find it.

**How many dual lands.** The deck has nine lands that make both colours. More would help, but only if they enter untapped:

| Today's deck, with the new hands and... | Plan success | With cards left |
| --- | ---: | ---: |
| No dual lands, only basics in their place | 59.5 | 45.4 |
| **9 dual lands (today)** | **64.4** | **49.2** |
| 15, and the new ones always enter untapped | 66.0 | 50.5 |
| 21, and the new ones always enter untapped | 66.7 | 51.1 |
| 30, and no basics at all | 55.9 | 42.8 |
| 15, and the new ones always enter **tapped** | 56.5 | 42.9 |

With 30, there are no basics left, and Rampant Growth and Sakura-Tribe Elder have nothing to find. The deck in the last row is even worse than the one without any dual lands. The videos say that a quarter of the lands may enter tapped. For this deck, which uses all its mana on turns 2, 3 and 4, that is too many.

The new lands in that table are ideal ones, and few real lands are as good. Here each real land takes the place of an Island, in a deck that already has basics instead of the three slow lands:

| Dual land | Plan success | With cards left | Why |
| --- | ---: | ---: | --- |
| **Waterlogged Grove** | **+0.39** | +0.32 | Both colours, and always untapped |
| **Willowrush Verge** | **+0.38** | +0.31 | Its green needs a Forest or an Island in play |
| **Barkchannel Pathway** | **+0.36** | +0.29 | Its colour is chosen when it is played |
| **Misty Rainforest** | **+0.34** | +0.32 | It finds Breeding Pool, or the basic that is missing |
| Botanical Sanctum | +0.15 | +0.11 | From the fourth land on, it enters tapped |
| Turbulent Wilderness | +0.05 | +0.08 | It depends on the opponents' lands |
| Sodden Verdure | −0.03 | +0.03 | It needs two basics to enter untapped |
| Simic Guildgate | −0.54 | −0.41 | It always enters tapped |

**What it means.** The three slow lands should leave, and the four best dual lands should come in. Most of the gain comes from the ones that leave.

**Limits.** The simulator does not use the lands' other abilities, such as making tokens or copying a creature, so their value is not in these numbers. Some things depend on the opponents, and there the simulator has to assume something: a table of four players, and each colour in half of the decks. The best basics to go with the new lands have not been searched for either. With 13 Forests and 8 Islands, instead of 11 and 10, today's deck already gains 0.3 points.

### 3.2 How many lands?

> **Test 3.2** · Decides the number of lands · 2 million games for each row, and exact chances · [tests/3.2_land_count](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/3.2_land_count/README.md)

**Question.** The advice in the videos has gone from 40 lands to 36, and then to 38. Frank Karsten's formula also counts cheap ramp and draw. Which number is good for this deck?

**How it was done.** The right number depends on the ramp and on the Bombs, and the next steps change both. So the test plays the deck that step 7 leaves, with more lands in place of Others. The same had been done before with the deck that Test 2.1 recommends.

**Result.** The lands that come in are Forests, and Tangled Florahedron counts as a land:

| Lands | Plan success | With cards left | Commander on turn 3 | 3 or more spare lands |
| ---: | ---: | ---: | ---: | ---: |
| 36 (today) | 79.7 | 63.6 | 84.5 | 3.1 |
| 37 | 80.9 | 63.6 | 85.5 | 3.6 |
| **38** | **82.1** | **63.4** | **86.4** | **4.2** |
| 39 | 83.2 | 63.0 | 87.3 | 4.9 |
| 40 | 84.2 | 62.4 | 88.0 | 5.6 |
| 41 | 85.1 | 61.7 | 88.7 | 6.5 |

In Test 2.1's deck, which has 37 lands and Bombs of five mana, the best numbers were 38 and 39. Success with cards left goes from 52.8% to 53.1% and 53.7%, and from there on it hardly changes.

Karsten's formula asks for 35.8 lands in today's deck and 37.4 in Test 2.1's, with the mana values as printed. With the 5 mana that the owner pays for an X spell, it asks for 36.5 and 38.2. By its count the decks have 35.4 and 36.4, because it counts Tangled Florahedron as part of a land.

**What it means.** **The upgrade should have 38 lands, two more than today,** and the owner has accepted that suggestion. Up to 38, each land adds more than a point of plan success, and success with cards left hardly changes. From 39 on, the plan still gains, but fewer games have cards left, and with 40 more than 5% of them have three or more spare lands on turn 4.

The two lands should take the places of Others. If two of the new Bombs leave instead, 38 lands give only 80.2%, and 62.0% with cards left. And no land should leave for ramp or draw: in Test 2.1's deck, swapping one for a ramp piece loses about a point of plan success, and for a cheap draw spell, between 1.0 and 1.5.

The deck of the next steps still has 36 lands. The other two come in at the end, in [step 8](#8-the-proposed-deck), which also looks at which ones they should be.

**Limits.** The simulator does not know what the two Others that leave are worth, so the owner has to choose them.

### The deck after step 3

| Leaves | Comes in | Why |
| --- | --- | --- |
| Littjara Mirrorlake | Willowrush Verge | It always enters tapped |
| Mosswort Bridge | Waterlogged Grove | The same |
| Myriad Landscape | Barkchannel Pathway | The same |
| An Island | Misty Rainforest | Misty Rainforest makes the colour that is missing, and it triggers landfall twice |

| | Plan success | With cards left | Commander late | No Bomb | No mana for it |
| --- | ---: | ---: | ---: | ---: | ---: |
| Before | 64.3 | 49.2 | 20.4 | 5.7 | 9.6 |
| **After** | **68.8** | **53.0** | 16.9 | 5.8 | 8.6 |

Each of the first three adds between 1.3 and 1.8 points on its own, and Misty Rainforest 0.4. If any land paid for anything, right away, plan success would be 72.7%. The four lands win back 4.5 of the 8.4 points that were lost.

**What is still missing.** The commander is on time again in more games, but it is still the first cause of failure. The rest has to come from the spells of the first turns.

## 4. Turn 1: the draw cards

On turn 1 the plan needs only a land, so there is one spare mana. Today's deck plays five draw cards for it: Ponder, Preordain, Opt, Brainstorm and Gitaxian Probe, which is free. This step asks if they are the best ones.

### 4.1 Which draw card is best on turn 1?

> **Test 4.1** · Decides the step · 4 million games for each card · [tests/4.1_draw_ranking](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/4.1_draw_ranking/README.md)

**Question.** Of all the cards that cost zero or one mana and draw a card, which ones help the plan most?

**How it was done.** The test has 28 cards: the deck's five and 23 more. Each one was put in today's deck with four of its draw spells, in place of Brainstorm if it is not one of the five. It was compared with a card that does nothing. Each card does what its text says, and the player takes the option with the best chance of casting a Bomb by turn 4.

**Result.** Figure 8 has the 28 cards in order. These gains only count the games with the card in hand on turn 1, which are six of every hundred, so they are much larger than the ones over all the games. Over all of them, Ponder adds 1.0 points.

![The 28 cards in order. Ponder adds 13.9 points of plan success, Portent 13.3, Preordain 13.0, Serum Visions 12.1 and Abundant Harvest 11.9. Brainstorm is 21st, with 8.0](figures/results-08-draw-cards.png)

*Figure 8. What each card adds in the games where it is in hand on turn 1, for the two percentages.*

- **Ponder is the best one,** followed by Portent, Preordain, Serum Visions and Abundant Harvest. They choose among several cards.
- **A card that only draws is worth much less.** Reach Through Mists adds 6.1 points, less than half as much as Ponder.
- **Gitaxian Probe is the best companion.** It costs no mana, so it does not take the place of another spell on turn 1.
- **Brainstorm is the weakest of the five for the plan.** The two cards that it puts back are the draws of turns 2 and 3. So, until turn 4, it finds no more cards than one that only draws.
- **Some cards help the plan but empty the hand.** Commune with Dinosaurs and Ancient Stirrings look for a land, so they leave fewer useful cards.

**What it means.** For the plan, Portent and Serum Visions should take the places of Brainstorm and Opt. At the table, if there are several one-mana draw spells in hand on turn 1, the best one should go first. Gitaxian Probe can go before it, because it is free: the other spell will then choose with one more card in hand.

**What Brainstorm is worth later.** The owner's conclusion is that its value is not on turn 1. In the middle or at the end of the game, it can find an answer at instant speed, such as a counterspell in a rival's turn. **This simulator does not measure it,** because it has no rivals. If Brainstorm stays instead of Portent, the proposed deck loses only 0.3 points of plan success, and almost nothing with cards left.

Opt and Planar Genesis are also instants that look for a card, and this study changes the three for sorceries: Portent, Serum Visions and Search for Tomorrow. If the three stay, the proposed deck loses 1.0 points of plan success, and 0.8 with cards left.

**Limits.** From seventh place on, there are many ties. Only the first turns are measured. What these cards find later, such as protection, is not.

### 4.2 Are the cards that only scry good enough?

> **Test 4.2** · Supports it · 2 million games for each card · [tests/4.2_scry_cards](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/4.2_scry_cards/README.md)

**Question.** Some one-mana cards scry or surveil, but do not draw. They also choose the next cards. Are they as good as the draw cards?

**How it was done.** A search on Scryfall found 47 cards in these colours that cost one mana or less and scry or surveil. The ones that need more mana, an attack or a creature were left out. The rest are of a few kinds, by how many cards they see and by their colour, and the test plays one of each. It takes the place of an Other in today's deck, and then the place of Brainstorm.

**Result.** These are the points that each one adds:

| Card | It sees | It draws | In place of an Other: plan success | With cards left | In place of Brainstorm: plan success | With cards left |
| --- | :---: | :---: | ---: | ---: | ---: | ---: |
| **Portent** | 3 | Yes | **+0.87** | **+0.37** | **+0.33** | **+0.13** |
| **Serum Visions** | 2 | Yes | **+0.82** | **+0.45** | **+0.27** | **+0.20** |
| Elven Farsight | 3 | A creature | +0.69 | +0.11 | +0.14 | −0.12 |
| Consider | 1 | Yes | +0.65 | +0.18 | +0.10 | −0.06 |
| Eye of Jace | 3 | No | +0.69 | −0.11 | +0.13 | −0.35 |
| Mystic Speculation | 3 | No | +0.57 | −0.13 | +0.02 | −0.36 |
| Candy Trail | 2 | No | +0.50 | −0.35 | −0.06 | −0.59 |
| Wild Hypothesis | 2 | No | +0.43 | −0.35 | −0.13 | −0.60 |
| Faerie Seer | 2 | No | +0.42 | −0.31 | −0.14 | −0.57 |
| Sentinel Totem | 1 | No | +0.26 | −0.62 | −0.31 | −0.87 |
| Wall of Runes | 1 | No | +0.23 | −0.54 | −0.34 | −0.80 |
| *A Forest* | | | *+1.81* | *+0.51* | *+1.23* | *+0.27* |

**What it means.** A card that only scries helps the plan, but it is not replaced in hand. So **all of them lose success with cards left**, and they are worse than the ones that also draw. None of them comes in.

**Limits.** Eye of Jace surveils one card in every upkeep. Here it sees the three cards of the plan's turns at once. What it does after turn 4 is not measured.

### 4.3 What do the five draw cards add?

> **Test 4.3** · Supports it · From 500,000 to 2 million games for each row · [tests/4.3_one_mana_draw](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/4.3_one_mana_draw/README.md)

**Question.** How many more games work because of the five draw cards? Would other cards do more in their places?

**How it was done.** The test plays today's deck and hands twice: with the five, and with five cards that do nothing in their places. Then, with other cards there.

**Result.** With the five, the plan works in 63.1% of the games, and without them in 58.7%. **They add 4.4 points of plan success, and 1.9 with cards left.** Half of that is because they find a Bomb, and the other half because the commander comes on time more often. One by one, Ponder and Gitaxian Probe add 1.0, Preordain 0.9, Opt 0.7 and Brainstorm 0.6. These are other cards in the same five places:

| Five... | Plan success | With cards left |
| --- | ---: | ---: |
| 2-mana ramp pieces | +2.8 | −2.2 |
| **Today's draw spells** | **+4.4** | **+1.9** |
| 5-mana Bombs | +5.9 | +3.3 |
| Basic lands | +7.8 | +1.5 |
| 4-mana Bombs | +10.1 | +7.1 |

**What it means.** The five are useful, and better than more ramp. Five lands or five Bombs would help the plan more, but the draw cards stay because the simulator does not measure what they find after turn 4.

**Limits.** The same as in Test 4.1: only the first turns count.

### The deck after step 4

| Leaves | Comes in | Why |
| --- | --- | --- |
| Brainstorm | Portent | On turn 1, it hardly chooses the next cards |
| Opt | Serum Visions | It scries only one card |

| | Plan success | With cards left | Commander late | No Bomb | No mana for it |
| --- | ---: | ---: | ---: | ---: | ---: |
| Before | 68.8 | 53.0 | 16.9 | 5.8 | 8.6 |
| **After** | **69.4** | **53.5** | 16.5 | 5.7 | 8.4 |

It is a small step, because the deck already plays Ponder and Preordain, two of the best three. There are two other options with Abundant Harvest. In place of Gitaxian Probe, it would add 0.4 points with cards left and nothing to the plan. In place of an Other, 1.0 points of plan success and 0.3 with cards left.

**What is still missing.** The commander still comes late in 16.5% of the games, and in another 8.4% there is a Bomb but no mana for it. Both depend on the ramp, which is next.

## 5. Turn 2: the ramp

The ramp piece of turn 2 pays for the commander on turn 3 and helps with the Bomb on turn 4. The owner asks five things of it:

- It never costs more than two mana. Sol Ring stays.
- If possible, it looks for a land in the library. That triggers landfall, and a land is harder to destroy than an artifact or a creature.
- The pieces that need another land in hand should leave, because a missing land is the most common problem.
- A piece of one mana has to bring something else, such as the colours of Birds of Paradise.
- Ramp that also makes creatures or tokens is better, and after that, ramp that triggers landfall.

### 5.1 Which ramp pieces are the best?

> **Test 5.1** · Decides which pieces · From 1 to 4 million games for each row · [tests/5.1_ramp_ranking](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/5.1_ramp_ranking/README.md)

**Question.** Which pieces of one or two mana help most? And how many should cost one mana?

**How it was done.** Each of 33 pieces takes the place of Explore in today's deck, and is compared with a card that does nothing. The games go on until turn 6. The score is the *pressure* that the piece adds. Each threat that is cast counts for its mana, multiplied by the attacks that it still has: 1.8 if it is cast on turn 2, 1 on turn 4 and 0.2 on turn 6. Rampant Growth is 100. The ramp creatures die in a board wipe, so each piece also plays the same games with one after turn 5, and two turns more. The final score is the mean of the two.

**Result.** Figure 9 has the best pieces, and the ones that the deck plays today:

![Ramp pieces in order. After Sol Ring, with 446, the best ones are Wild Growth, with 170, Arcane Signet, Utopia Sprawl, Search for Tomorrow, Nature's Lore and Three Visits. Birds of Paradise has 222 without a wipe and 23 with it. Explore, Planar Genesis, Growth Spiral, Fanatic of Rhonas and Lotus Cobra are the last ones](figures/results-09-ramp-pieces.png)

*Figure 9. What each piece adds, if Rampant Growth is 100: without a board wipe, with one after turn 5, and the mean of the two. In bold, the pieces of today's deck; in brackets, their mana. Sol Ring goes on beyond the edge, with a mean of 446.*

- **The best pieces of one mana are the ones that survive a wipe:** Wild Growth, Utopia Sprawl and Search for Tomorrow.
- **Most of the best ones of two mana are already in the deck:** Nature's Lore, Three Visits, Farseek, Fertile Ground, Rampant Growth and Sakura-Tribe Elder. Shared Roots does the same as Rampant Growth. Arcane Signet is the best of all, but it is an artifact, and the owner prefers the ones that look for a land.
- **Birds of Paradise is the best creature,** because it makes both colours. It is worth 222 without a wipe, and 23 with it.
- **Five of the deck's pieces are at the bottom of the figure.** Explore and Growth Spiral need another land in hand. Growth Spiral and Planar Genesis need both colours on turn 2. Lotus Cobra gives nothing on a turn without a land, and Fanatic of Rhonas only makes green.
- **Ilysian Caryatid and Twitching Doll** are not in the figure. By turn 6 they do the same as Sylvan Caryatid, another creature that makes any colour, which gets 39. [Test 5.4](#54-what-if-the-creatures-of-a-ramp-piece-count-too) looks at what else a piece like Twitching Doll does.

**Ramp or a draw card first?** With a ramp piece and a draw card of one mana in hand on turn 1, the ramp goes first. With Birds of Paradise, the plan then works in 83.2% of the games, and in 76.3% if the draw card goes first. With the other pieces it is the same, and the draw card is cast on turn 2 with the mana that is left. So the pieces of one mana do not compete with the draw cards of step 4.

**How many of one mana.** With 13 pieces, this is what changes with the number of them that cost one mana, not counting Sol Ring:

| Of one mana | Plan success | With cards left | Pressure without a wipe | With a wipe | Mean |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 63.0 | 46.0 | 11.89 | 12.13 | 12.01 |
| 2 | 65.2 | 47.9 | 12.09 | 12.21 | 12.15 |
| 3 | 65.7 | 48.3 | 12.13 | **12.22** | **12.18** |
| **4** | **66.7** | **49.2** | 12.23 | 12.11 | 12.17 |
| 6 | 68.1 | 50.3 | 12.36 | 11.87 | 12.11 |
| 9 | 69.2 | 51.1 | 12.45 | 11.42 | 11.94 |

*Today's deck with today's hands. The first three to come in are Wild Growth, Utopia Sprawl and Search for Tomorrow, the fourth one is Birds of Paradise, and the rest are other creatures.*

**What it means.** Four pieces of one mana should come in: the three that are not creatures, and Birds of Paradise. Each creature after that helps the plan, but takes away more when there is a wipe. This is for today's deck. In the proposed one, two of the four help less than a land searcher of two mana, and [section 8](#the-ramp) compares them.

**Limits.** That there is a board wipe in half of the games is an assumption. The owner says that the opponents usually feel threatened after the first Bomb, but the owner would try to counter the wipe, and the simulator does not play that. The landfall of the lands is not in the score. Search for Tomorrow is always suspended, and Utopia Sprawl needs a Forest in play.

### 5.2 How many ramp pieces?

> **Test 5.2** · Decides how many · 500,000 games for each row, until turn 8 · [tests/5.2_landfall_ramp](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/5.2_landfall_ramp/README.md)

**Question.** For the plan, a ramp piece that comes late is a dead card. But the owner also plays ramp to trigger landfall. How often does this happen, and how many pieces does it justify?

**How it was done.** Three cards in the deck make tokens or counters with landfall: Scute Swarm, Rampaging Baloths and Avenger of Zendikar. The test plays until turn 8 and looks at the ramp that is cast on turns 5 to 7. After turn 4, the mana goes to the most expensive threat first, and answers stay in hand.

**Result.** A late ramp piece finds one of the three in play in 13% of the cases, one time in eight. With twice as many landfall cards, it would be one time in three.

If each ramp piece that leaves becomes a 5-mana Bomb:

| Ramp pieces | Plan success | With cards left | The same, if spare ramp that does something also counts |
| ---: | ---: | ---: | ---: |
| 15 (today) | 64.2 | 49.2 | 52.0 |
| 14 | 64.0 | 49.7 | 52.4 |
| **13** | **63.5** | **50.0** | **52.5** |
| **12** | **62.8** | **50.1** | **52.5** |
| 11 | 61.6 | 49.7 | 51.9 |
| 10 | 60.0 | 48.9 | 50.8 |

*Today's deck with the new hands. The last column also counts as useful a spare Explore or Growth Spiral, and any other piece that brings in a land while a landfall card is in play.*

**What it means.** Landfall is a good reason for choosing *which* ramp to play, but not for playing 15 pieces. **Counting it, 12 or 13 is the best number.** The new pieces agree. This is the deck of this study, after step 4, with the pieces of Test 5.1, and with a Bomb of four mana for each piece that leaves:

| Ramp pieces | Plan success | With cards left | Second Bomb by turn 6 |
| ---: | ---: | ---: | ---: |
| 15 | 73.9 | 57.3 | 68.1 |
| 14 | 74.6 | 58.8 | 70.6 |
| **13** | **74.9** | **59.8** | **72.8** |
| 12 | 74.7 | 60.4 | 74.7 |
| 11 | 74.0 | 60.5 | 76.3 |

With 13 the plan works more often than with any other number. With fewer, there are a few more games with cards left.

**Limits.** The test counts how often landfall happens, not what it is worth. One land with Scute Swarm late in the game can be worth much more than a card.

### 5.3 Ramp, or more draw?

> **Test 5.3** · Supports it · From 300,000 to 1 million games for each point, with another model · [tests/5.3_ramp_draw_split](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/5.3_ramp_draw_split/README.md)

**Question.** One of the videos gives 24 places to ramp and draw together, and splits them by the cost of the commander: 12 and 12 for a commander of four mana. Is it a good rule?

**How it was done.** Frank Karsten's model plays the cards by their cost, and measures the *mana in play*: the mana value of everything in play at the end of each turn, added up over the turns. It does not know this deck's plan, so its numbers cannot be compared with those of the other tests.

**Result.** With a 4-mana commander:

| How long the game is | Best number of ramp pieces, out of 24 | Numbers that lose less than 1% |
| --- | ---: | ---: |
| 7 turns, with spells that draw two cards | 24 | 18 to 24 |
| 7 turns, with cards that draw every turn | 24 | 20 to 24 |
| 10 turns, with spells that draw two cards | 10 | 6 to 14 |
| 10 turns, with cards that draw every turn | 10 | 6 to 16 |

**What it means.** The video's rule is good for long games. If the game is decided by turn 7, draw has little time to pay for itself. The owner says that these games are decided on turn 6 or 7, so 13 pieces are reasonable. Being off by two or three costs little: with 16 instead of 12, there is between 0.4% and 1.3% less mana in play in a long game, and between 1.5% and 1.7% more in a short one.

**Limits.** There are no opponents, and the model does not read the texts. A draw spell is worth only the cards that it lets you cast, and finding the one you need does not count.

### 5.4 What if the creatures of a ramp piece count too?

> **Test 5.4** · Supports it · 600,000 games for each row · [tests/5.4_ramp_second_function](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/5.4_ramp_second_function/README.md)

**Question.** Test 5.1 only counts the mana of a piece. But this deck wants many creatures, and its commander doubles the tokens. Which pieces are the best if what they leave in play counts too?

**How it was done.** A search on Scryfall found the pieces of one or two mana that are or make a creature or a token. Each piece takes the place of Shared Roots in the deck that step 7 leaves, where Shared Roots was in the place of Twitching Doll. The score adds two things: the mana, as in Test 5.1, and the creatures that the piece leaves in play. Each creature counts as half a mana of threat, which is an assumption of the test.

**Result.** [Section 8](#the-ramp) has the ranking. These are whole decks, each one with another piece in the place of Shared Roots:

| Piece | Plan success | With cards left | Creatures from the new ramp, per game |
| --- | ---: | ---: | ---: |
| *Shared Roots* | *79.6* | *63.6* | *0.14* |
| **Twitching Doll** | 79.7 | 63.6 | **0.50** |
| Tender Wildguide | 79.7 | 63.6 | 0.30 |
| Llanowar Elves | 80.0 | 63.9 | 0.28 |
| Badgermole Cub | 79.5 | 63.5 | 0.38 |
| Studious First-Year | 78.6 | 62.8 | 0.28 |

**What it means.** **Twitching Doll can stay in the deck, and Shared Roots does not need to come in.** The plan works as often, and Twitching Doll leaves more creatures than any other piece: it becomes a Spider for each turn that it has made mana, and the commander doubles them. The owner has decided that it stays, because it is ramp that also works with the rest of the deck.

**Limits.** The order depends on what a creature is worth. If it is worth nothing, the pieces that look for a land and the two Auras go first. Landfall is not in the score. Twitching Doll is always sacrificed on turn 5, if the commander is in play.

### The deck after step 5

| Leaves | Comes in | Why | Score, before and after |
| --- | --- | --- | ---: |
| Explore | Wild Growth | It needs another land in hand | 50 → 170 |
| Growth Spiral | Utopia Sprawl | It needs another land in hand, and both colours | 38 → 131 |
| Planar Genesis | Search for Tomorrow | It needs both colours, and its land enters tapped | 46 → 119 |
| Lotus Cobra | Birds of Paradise | It gives nothing on a turn without a land | 6 → 103 |
| Fanatic of Rhonas | A Bomb: The Earth King | It only makes green, it dies in a wipe, and 13 pieces are enough | 26 |
| Ilysian Caryatid | A Bomb: Irenicus's Vile Duplication | It dies in a wipe, and 13 pieces are enough | 39 |

| | Plan success | With cards left | Commander late | No Bomb | No mana for it |
| --- | ---: | ---: | ---: | ---: | ---: |
| Before | 69.4 | 53.5 | 16.5 | 5.7 | 8.4 |
| **After** | **74.9** | **59.8** | 15.8 | 4.6 | 4.7 |

This is the step that adds the most. The four new pieces give 4.5 of the 5.5 points of plan success, and 3.7 of the 6.3 with cards left. The two Bombs give the rest. Some parts of the step can change:

| The deck after step 5, but... | Plan success | With cards left |
| --- | ---: | ---: |
| *As it is* | *74.9* | *59.8* |
| Birds of Paradise is a land searcher of two mana, Into the North | 74.3 | 59.3 |
| No piece of one mana, except Sol Ring | 73.5 | 58.5 |
| Tangled Florahedron leaves too, for a Forest, and Into the North comes in instead of a Bomb | 74.4 | 58.1 |
| The two new Bombs cost five mana | 73.4 | 58.3 |

- **Birds of Paradise can be left out** for 0.6 points, if the wipes matter more than the colours.
- **Tangled Florahedron stays,** although it dies in a wipe, because it is also a land.
- **Fertile Ground** gives the same as a land searcher. Into the North would also trigger landfall, but it needs snow basics.

**What is still missing.** The games without mana for the Bomb have been cut almost in half, because there is more mana, and because the two new Bombs cost four. There is still no Bomb in 4.6% of the games. The next step looks at which ones to play, and at the cards that are too expensive.

## 6. Turn 4: the Bombs

On turn 4 the commander is in play, and a Bomb makes twice as many tokens. The simulator only sees what a Bomb costs. So this step needs two answers: which cards put most on the table, and which ones are too expensive to arrive in time. The games of this deck are decided on turn 6 or 7.

### 6.1 Which are the best Bombs?

> **Test 6.1** · Decides what comes in · A score for 205 cards, without games, and 2 million games for each row about the cost · [tests/6.1_bomb_ranking](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/6.1_bomb_ranking/README.md)

**Question.** Which cards put the most on the table if they are cast on turn 4, with the commander in play?

**How it was done.** Each card has a score, its *pressure*: what it does when it arrives, plus what it keeps giving on the next turns. What is ready to attack earlier counts more, because the games end on turn 6 or 7. The value of each effect was fitted to the owner's opinions on more than 50 cards. The result agrees with the owner in 94% of the pairs of cards that the owner values differently. The main list has 140 of the 205 cards. The others are listed apart: 24 that the owner has ruled out, 18 that cost 6 mana or more, 15 that make their first token on turn 5, and 8 with myriad or a similar ability.

**Result.** Figure 10 has the best 25 cards:

![The best 25 of the 140 Bombs. Quantum Misalignment has 39.4, Tendershoot Dryad 33.2 and Octomancer 28.5. Twelve of the 25 are already in the deck](figures/results-10-bombs.png)

*Figure 10. The best 25 of the 140 cards, with perfect mana. Awaken the Woods, Sylvan Offering and Springleaf Parade can be cast for more or less, and they are counted at 5.*

- **The deck already has the best three,** and 12 of the best 25.
- The best four that it does not have are *The Theorist, Jace Beleren*; *Springleaf Parade*; *Garruk, Curse Breaker*; and *Biowaste Blob*. The last one is the least certain of the top 10, because it needs at least two turns to be a threat.
- **The best Bombs of 4 mana** are Jace, Biowaste Blob, Esika's Chariot, Multiversal Recruitment, Applied Geometry, Tyranid Invasion and Irenicus's Vile Duplication. The Earth King and Oko, the Ringleader come next, clearly behind.
- **Each 5-mana Bomb that becomes a 4-mana one adds about 1 point of plan success.** With a 4-mana Bomb in place of Sicarian Infiltrator, the lowest of the deck's Bombs, today's deck goes from 63.1% to 64.1%. The colours hardly matter: with two blue mana in the cost, the gain is 0.8.

**What it means.** Of these 25, the deck has 11 of the 17 that are counted at 5 mana, but only one of the 8 that cost 4, Esika's Chariot. So the list is most useful for choosing new Bombs of 4 mana. This study takes six of the eight that the deck does not have. It leaves out Jace, because it costs more than 36 €, and Oko, the last one.

**Limits.** From 12th place on, the cards are close to each other. The ranking assumes that there is always enough mana. With real mana, the 4-mana Bombs would move up: Esika's Chariot from 12th place to 6th, and Biowaste Blob from 10th to 5th. And where the list and the owner disagree, the owner's opinion counts more: Vivien, Monsters' Advocate deserves better than 21st place, and Deep Forest Hermit better than 30th.

### 6.2 Do the expensive cards arrive in time?

> **Test 6.2** · Decides what leaves · 2 million games for each deck, until turn 8 · [tests/6.2_expensive_cards](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/6.2_expensive_cards/README.md)

**Question.** The deck has nine cards that cost 6 mana or more, and only one of them, Hornet Queen, counts as a Bomb. Which ones arrive in time?

**How it was done.** The test plays today's deck with the new hands until turn 8. A card arrives when it is in hand and there is enough mana for it, even if the mana goes to something else.

**Result.** On turn 6, only 41% of the games have seven mana, and 13% have eight (Figure 11).

![Games with 5, 6, 7 and 8 mana or more, by turn. On turn 6, 70% have six mana, 41% seven and 13% eight. On turn 7, 81, 57 and 34%](figures/results-11-expensive-cards.png)

*Figure 11. How often there is that much mana, in today's deck with the new hands.*

When one of the nine cards reaches the hand by turn 7, this is how often there has been mana for it:

| Cards | Mana | By turn 6 (%) | By turn 7 (%) |
| --- | :---: | ---: | ---: |
| Gruff Triplets; Rampaging Baloths; Season of Weaving | 6 | 56.4 to 58.9 | 74.3 to 76.8 |
| Avenger of Zendikar; Hornet Queen; Koma, Cosmos Serpent; Somberwald Beastmaster | 7 | 31.9 to 33.0 | 51.7 to 52.4 |
| Craterhoof Behemoth; Ezuri's Predation | 8 | 10.5 | 28.9 to 29.0 |

On turn 6, 44% of the games have at least one of the nine stuck in hand, because there has never been enough mana for it.

The owner finishes games with four of them: Craterhoof Behemoth, Season of Weaving, Somberwald Beastmaster and Koma, Cosmos Serpent. One of the four is ready in 15.6% of the games by turn 6, and in 23.8% by turn 7. With one more finisher that costs 5, it would be 24.6% and 33.2%.

Koma needs a little time. With the commander in play, it makes two 3/3 in every upkeep. By the owner's next turn there are eight, and six of them can attack. It can also protect itself. For the owner, the game is probably decided if Koma lasts two rounds. If Koma only counted two turns after it is cast, one of the four would be ready in 12.4% and 19.5% of the games.

**What it means.** **Nine is too many for games that end on turn 6 or 7.** The ones that stay should win the game, or almost, when they arrive. The owner keeps seven of them for that reason: the four finishers, Avenger of Zendikar, Hornet Queen and Ezuri's Predation. Of the other two, Gruff Triplets is the one to leave, because Rampaging Baloths is one of the landfall cards. And a cheaper finisher would be worth more than another expensive one.

**Limits.** With opponents, everything arrives a little later. The mana from Treasures is not counted.

### 6.3 Is the curve wrong?

> **Test 6.3** · Supports it · From 300,000 to 1 million games for each curve, with the model of Test 5.3 · [tests/6.3_mana_curve](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/6.3_mana_curve/README.md)

**Question.** The videos give two curves for a 4-mana commander, and in both of them almost nothing costs 5 or more. This deck has 25 such cards, counting 5 mana for its four X spells. Is that a problem?

**How it was done.** All the decks have 38 lands and 12 ramp pieces, and only the cost of the other cards changes. The measure is the mana in play.

**Result.** The best curve found counts as 100:

| Curve | 7 turns | 10 turns |
| --- | ---: | ---: |
| **This deck** | **97.8** | **91.3** |
| First table from the videos | 96.2 | 83.8 |
| Second table from the videos | 95.4 | 83.6 |
| This deck, with 4 of its most expensive cards at 3 mana | 98.7 | 89.3 |
| This deck, with 9 of its most expensive cards at 3 mana | 97.4 | 85.5 |

**What it means.** **The deck's curve is not wrong.** It does better than both tables. Swapping a few of the most expensive cards for cheaper ones helps in short games, and it does the opposite in long ones. So the reason to change one of them is not the curve, but the length of the games.

**Limits.** This model does not punish a slow start, because nobody attacks, and it does not reward holding mana for an answer.

### The deck after step 6

| Leaves | Comes in | Why |
| --- | --- | --- |
| Gruff Triplets | A Bomb: Biowaste Blob | It costs 6. The other two that cost 6 have another job: landfall, and finishing the game |
| An Other | A Bomb: Applied Geometry | The games without a Bomb are still one of the causes of failure. The owner has to choose which Other leaves |

| | Plan success | With cards left | Commander late | No Bomb | No mana for it |
| --- | ---: | ---: | ---: | ---: | ---: |
| Before | 74.9 | 59.8 | 15.8 | 4.6 | 4.7 |
| **After** | **77.6** | **62.0** | 15.6 | 3.3 | 3.5 |

Each of the two adds the same, whichever card leaves. With only one, plan success would be 76.4%, and 61.0% with cards left. If they cost 5 mana, the step would give 1.6 points instead of 2.7. If Rampaging Baloths also left for another Bomb of 4 mana, plan success would be 78.7%, and 62.9% with cards left.

**What is still missing.** There is a second Bomb by turn 6 in 78.4% of the games, up from 58.7% today. The last places to look at are the answers.

## 7. Turns 5 to 7: the answers

After turn 4 the deck has to protect its board and stop the other players. The simulator has no opponents, so it can say what an answer costs to the plan, but not what it gives. The owner adds that at that table the other players stop threats too.

### 7.1 How many answers?

> **Test 7.1** · Decides the step · 1 million games for each row, and exact chances · [tests/7.1_templates](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/7.1_templates/README.md)

**Question.** The deck has 15 answers, and four of them also count as Bombs. The advice in the videos has gone from 18 answers down to 8 or 12. Where should this deck stop?

**How it was done.** The deck has 38 lands, 12 ramp pieces and 12 draw cards. The answers go from 18 down to 8, and 5-mana Bombs take their places.

**Result**

| Answers | Plan success | With cards left | One in hand by turn 5 | Two by turn 7 |
| ---: | ---: | ---: | ---: | ---: |
| 18 | 68.0 | 52.8 | 92.3 | 77.4 |
| 15 | 70.2 | 54.1 | 87.8 | 66.9 |
| **12** | **71.7** | **54.9** | **80.8** | **53.5** |
| 10 | 72.4 | 55.2 | 74.3 | 42.9 |
| 8 | 72.9 | 55.4 | 65.9 | 31.5 |

**What it means.** **About 12 answers is a good place to stop.** From 18 to 12, plan success gains 3.7 points, and the chance of having an answer by turn 5 loses 11.5. From 12 to 8, the first gains only 1.2, and the second loses 14.9. So two or three of the 15 can leave.

The test also played the four versions of the advice exactly as they are, with their own lands, ramp and draw. From May 2025 to October 2026, their plan success is 67.0, 66.1, 71.7 and 72.9%. Only the first change made this deck worse, because two lands became ramp pieces.

**Limits.** Without opponents, the test can say what the answers cost, but not what they give.

### 7.2 What should take their places?

> **Test 7.2** · Supports it · 2 million games for each row · [tests/7.2_interaction_swaps](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/7.2_interaction_swaps/README.md)

**Question.** If two or three answers can leave, what should take their places? And what if other cards become counterspells?

**How it was done.** The test plays the deck and the hands that Test 2.1 recommends, with a few cards swapped.

**Result**

| Change | Plan success | With cards left | A cheap counterspell in hand on turn 4 |
| --- | ---: | ---: | ---: |
| *None* | 66.4 | 52.8 | 37.9 |
| 2 answers become a land and a ramp piece | 69.5 | 53.6 | 32.2 |
| 2 answers become 5-mana Bombs | 67.8 | 53.7 | 31.6 |
| 4 answers become a land, a ramp piece and 2 Bombs | 70.9 | 54.5 | 25.1 |
| 4 answers become 5-mana Bombs | 68.9 | 54.4 | 24.6 |
| 3 Others become 2-mana counterspells | 66.4 | 52.8 | 54.0 |
| The 3 new Bombs become Others | 63.6 | 50.8 | 37.9 |
| Access Denied and Spell Swindle do not count as Bombs | 64.8 | 51.7 | 37.9 |

**What it means.** In that deck, a land and a ramp piece give more plan success than two 5-mana Bombs. In the deck of this study, with 4-mana Bombs, both options are good:

| The deck after step 6, and two answers become... | Plan success | With cards left | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: |
| **Two 4-mana Bombs** | 79.7 | **63.6** | **82.9** |
| Two 5-mana Bombs | 78.8 | 62.8 | 82.3 |
| A Forest and a ramp piece | **80.4** | 62.3 | 80.4 |

The step takes the Bombs, because they also leave more to play on turns 5 to 7. If Others that are not answers become counterspells, the plan loses nothing, and there is one ready much more often.

**Limits.** To the simulator, all the Others are the same card, so it does not say which ones should leave. The last row of the first table covers a doubt about two Bombs: Access Denied and Spell Swindle need a spell to counter. If they did not count, plan success would be up to 1.7 points lower.

### 7.3 How should a card with two jobs be counted?

> **Test 7.3** · Supports it · Exact chances · [tests/7.3_overlap_cards](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/7.3_overlap_cards/README.md)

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

**What it means.** Counting a card twice is a small mistake if there are few of them, and a large one with eight. **Counting each of them as one and a half** is right in most cases. They are still better than cards with one job: with four of them in the same 36 places, there is one of each by turn 5 in 57.0% of the games instead of 50.6%.

**Limits.** The test assumes that the card does both jobs as well as a card that does only one. In practice, it often costs more mana, or it is slower.

### The deck after step 7

| Leaves | Comes in | Why |
| --- | --- | --- |
| Kenrith's Transformation | A Bomb: Multiversal Recruitment | It answers only one creature, and 13 answers are enough |
| Rapid Hybridization | A Bomb: Tyranid Invasion | The same |

| | Plan success | With cards left | Commander late | No Bomb | No mana for it |
| --- | ---: | ---: | ---: | ---: | ---: |
| Before | 77.6 | 62.0 | 15.6 | 3.3 | 3.5 |
| **After** | **79.7** | **63.6** | 15.5 | 2.3 | 2.5 |

The price is in the answers. With 13 instead of 15, there is one in hand by turn 5 in 83.5% of the games instead of 87.8%.

**What is still missing.** Of every 100 games, 20.3 do not do the plan, and in 15.5 of them the commander is not in play on turn 3. The next step brings in the two lands that are missing, and then it looks at each type of card on its own.

## 8. The proposed deck

The deck that step 7 leaves has 36 lands, and what fails most is still the commander on turn 3. This step brings in the two lands of [section 3.2](#32-how-many-lands), in the places of two Others. That completes the deck that this study proposes:

|  | Plan success | With cards left | Commander late | No Bomb | No mana for it |
| --- | ---: | ---: | ---: | ---: | ---: |
| Today's deck and hands | 63.1 | 45.6 | 15.9 | 10.7 | 10.3 |
| The deck of step 7 | 79.7 | 63.6 | 15.5 | 2.3 | 2.5 |
| **The proposed deck** | **81.5** | **65.9** | 14.1 | 2.2 | 2.2 |

**It is not a closed list of changes.** The owner will decide them one by one. This section has what those decisions need: how many cards of each type the deck should have, what one more or one fewer is worth, and the ranking of each type. In the rankings, the last column says what this study does with each card, and any other card of the same type can take its place.

**What the owner has already decided:** the new mulligan rule, 38 lands, and that two cards stay: Koma, Cosmos Serpent, because it finishes games, and Twitching Doll, instead of Shared Roots. For the owner, Barkchannel Pathway is a must.

### How many cards of each type

| Type | Today | Leave | Come in | Proposed |
| --- | ---: | ---: | ---: | ---: |
| [Lands](#the-lands) | 36 | 4 | 6 | **38** |
| [Ramp](#the-ramp) | 15 | 6 | 4 | **13** |
| [Bombs](#the-bombs) | 17 | 0 | 6 | **23** |
| [Draw cards](#the-draw-cards) | 5 | 2 | 2 | **5** |
| [Others](#the-others) | 27 | 6 | 2 | **23** |

*In all, 18 cards leave and 18 come in. Three cards count twice: Tangled Florahedron, as a land and as a ramp piece, and two of the new ones, Sink into Stupor and Bridgeworks Battle, as lands and as Others.*

Figure 12 has how the games end after each step. The games without a Bomb, or without mana for it, have almost disappeared. The commander is late only a little less often than today:

![Bars with how the games end after each step. The games that do the plan with cards left grow from 45.6 to 65.9. The ones without a Bomb fall from 10.7 to 2.2, the ones without mana for it from 10.3 to 2.2, and the ones without a commander from 15.9 to 14.1](figures/results-12-how-games-end.png)

*Figure 12. How the games end after each step. In blue, the plan is done. In the other colours, the first thing that is missing.*

### 8.1 What is one more card of each type worth?

> **Test 8.1** · Checks the numbers of the proposed deck · 2 million games for each row · [tests/8.1_deck_changes](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/8.1_deck_changes/README.md)

**Question.** The deck has 99 places, so one more card of a type is one fewer of another. What does each exchange give?

**How it was done.** The proposed deck plays the same games again with one card more or one fewer of each type. An Other leaves for the card that comes in, or comes in for the card that leaves.

**Result.** The points that each exchange adds or takes away:

| Type | Proposed | One more: plan success | With cards left | One fewer: plan success | With cards left |
| --- | ---: | ---: | ---: | ---: | ---: |
| Land | 38 | +1.1 | −0.1 | −1.2 | −0.1 |
| Ramp piece of two mana | 13 | +1.4 | +0.1 | −1.7 | −0.5 |
| Bomb of four mana | 23 | +0.8 | +0.6 | −0.9 | −0.7 |
| Draw card of one mana | 5 | +0.6 | +0.1 | −0.7 | −0.3 |

And these are other numbers of cards, where the exchange is with the Bombs:

|  | Plan success | With cards left | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: |
| *The proposed deck: 38 lands, 13 ramp pieces and 23 Bombs* | *81.5* | *65.9* | *84.4* |
| 39 lands, and one Bomb fewer | 81.8 | 65.2 | 83.3 |
| 14 ramp pieces, and one Bomb fewer | 82.0 | 65.4 | 83.2 |
| 15 ramp pieces, and two Bombs fewer | 82.2 | 64.5 | 81.7 |
| 12 ramp pieces, and one Bomb more | 80.7 | 66.0 | 85.5 |
| 11 ramp pieces, and two Bombs more | 79.4 | 65.6 | 86.3 |
| The six new Bombs cost five mana | 78.7 | 63.1 | 82.7 |

**What it means**

- **Any type gains if an Other leaves,** because the simulator does not know what the Others do. The limit is what each of them is worth at the table, and only the owner can judge that.
- **One more ramp piece or one more land helps the plan most,** and hardly changes how often there are cards left. A Bomb helps the plan less, but it is the one that leaves the most cards.
- **Between lands, ramp and Bombs, the numbers are balanced.** One more land or ramp piece in place of a Bomb gains 0.3 or 0.5 points of plan success, and loses 0.7 or 0.5 with cards left. With one ramp piece fewer, the plan loses 0.9.
- **The new Bombs have to cost four mana.** If the six cost five, plan success loses 2.9 points.
- **With six cards, the hands should always have a ramp piece.** Then the proposed deck gets 83.1% and 65.9%. The rule that the steps of this study use also keeps six cards with three lands and a Bomb.
- **The new hands leave more cards.** With today's rule, the plan would work in 83.5% of the games, but only 62.7% would have cards left.

The test also plays the 18 changes one after another, from the one that adds most to the one that adds least. That list is in [its folder](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/8.1_deck_changes/README.md).

**Limits.** There are no opponents, so what the answers give is not in the numbers. And all the Bombs of four mana are the same here, although Applied Geometry cannot copy the commander, and Biowaste Blob does nothing until the next turn.

### The lands

Four leave and six come in. Each land was compared with a basic in its place. For the ones in today's deck, it is a Forest (Test 2.1, Figure 7):

| Land | Plan success | With cards left | Why | The study |
| --- | ---: | ---: | --- | --- |
| Breeding Pool | +1.3 | +1.0 | Both colours, untapped, and some ramp pieces find it | stays |
| Yavimaya Coast | +0.2 | +0.1 | Both colours, and it always enters untapped | stays |
| Command Tower | +0.2 | +0.1 | Both colours, and it always enters untapped | stays |
| Rejuvenating Springs | +0.2 | +0.1 | Both colours, and it always enters untapped | stays |
| Flooded Grove | +0.1 | +0.1 | Both colours, and it always enters untapped | stays |
| Exotic Orchard | +0.1 | +0.1 | Both colours, and it always enters untapped | stays |
| Yavimaya, Cradle of Growth | 0.0 | 0.0 | It makes a Forest of every land | stays |
| Hinterland Harbor | −0.1 | −0.1 | Both colours, and it may enter tapped | stays |
| Dreamroot Cascade | −0.1 | −0.1 | Both colours, and it may enter tapped | stays |
| Vineglimmer Snarl | −0.2 | −0.2 | Both colours, and it may enter tapped | stays |
| Fountainport | −0.5 | −0.4 | Colourless, and it always enters untapped | stays |
| Mosswort Bridge | −1.0 | −0.9 | Green, and it always enters tapped | **leaves** |
| Littjara Mirrorlake | −1.3 | −1.1 | Blue, and it always enters tapped | **leaves** |
| Myriad Landscape | −1.4 | −1.3 | Colourless, and it always enters tapped | **leaves** |

*The other lands of today are 11 Forests, 10 Islands and Tangled Florahedron.*

For the new ones, it is an Island, in a deck that no longer has the three slow lands (Test 3.1):

| Land | Plan success | With cards left | Why | Price (€) | The study |
| --- | ---: | ---: | --- | ---: | --- |
| Waterlogged Grove | +0.39 | +0.32 | Both colours, and always untapped | 0.64 | **comes in** |
| Willowrush Verge | +0.38 | +0.31 | Its green needs a Forest or an Island in play | 6.51 | **comes in** |
| Barkchannel Pathway | +0.36 | +0.29 | Its colour is chosen when it is played. For the owner, a must | 5.16 | **comes in** |
| Misty Rainforest | +0.34 | +0.32 | It finds Breeding Pool, or the basic that is missing | 27.68 | **comes in** |
| Botanical Sanctum | +0.15 | +0.11 | From the fourth land on, it enters tapped | 1.52 |  |
| Turbulent Wilderness | +0.05 | +0.08 | It depends on the opponents' lands | 6.17 |  |
| Sodden Verdure | −0.03 | +0.03 | It needs two basics to enter untapped | 0.29 |  |
| Simic Guildgate | −0.54 | −0.41 | It always enters tapped | 0.07 |  |

- **The three that always enter tapped are the first ones to leave.** If only one of them stays, the proposed deck loses between 0.7 and 1.0 points of plan success. The fourth land that leaves is an Island.
- **Misty Rainforest can wait.** It costs 28 €, and without it the proposed deck loses 0.5 points.
- **Fountainport** is worse than a basic for the plan, but the simulator does not count the tokens and the cards that it gives later.
- **The other two new lands** are spells with a land on the other face. The next section compares them.
- **The basics are still open.** This study has not searched for the best numbers of Forests and Islands to go with these lands and with the new ramp.

### 8.2 Which spells can also be lands?

> **Test 8.2** · Chooses the two lands, and looks ahead · 2 million games for each row · [tests/8.2_new_categories](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/8.2_new_categories/README.md)

**Question.** After step 7, what fails most is the commander on turn 3. More lands or more ramp help, but they empty the hand. Is there a card that does the two things?

**How it was done.** A *spell-land* is a modal double-faced card with a spell and a land. The test only uses the ones that can enter untapped, by paying 3 life. A spell-land is played as a land if there is no other land in hand, or if with the others the commander, a Bomb or a ramp piece would have to wait. If not, it stays in hand as a useful card. Four of them take the places of four Others, in today's deck and in the one that step 7 leaves, with 36 lands. They are compared with other cards in the same places.

**Result**

| Four Others become... | Today's deck, new hands: plan success | With cards left | The deck of step 7: plan success | With cards left | Commander late |
| --- | ---: | ---: | ---: | ---: | ---: |
| *Nothing changes* | 64.3 | 49.2 | 79.7 | 63.6 | 15.5 |
| **Spell-lands** | **70.3** | **55.5** | **83.1** | **67.8** | **12.9** |
| Basic lands | 70.9 | 50.2 | 83.7 | 61.9 | 12.5 |
| 4-mana Bombs | 71.1 | 54.5 | 82.3 | 65.5 | 15.3 |
| 2-mana ramp pieces | 67.9 | 47.5 | 84.1 | 62.5 | 11.6 |
| One-mana draw cards | 66.9 | 49.7 | 81.9 | 63.4 | 14.1 |

**What it means.** **Spell-lands are the best lands to add.** They help the plan almost as much as four basics, and they are the ones that leave the most cards.

**The owner's view.** The owner only considers the ones that can enter untapped, and does not see them as a new kind of card: each one belongs to the type of its spell. The owner finds Sink into Stupor good, and thinks that Bridgeworks Battle, Disciple of Freyalise and Sea Gate Restoration can be useful. Turntimber Symbiosis would only be worth it with enough creatures in the deck. Hydroelectric Specimen is ruled out, because the owner prefers a counterspell against board wipes. These are the ones that are not ruled out, added one after another in place of Others:

| Spell-lands | Lands in all | Its spell is | Price (€) | Plan success | With cards left |
| --- | ---: | --- | ---: | ---: | ---: |
| None: the deck of step 7 | 36 |  |  | 79.7 | 63.6 |
| Sink into Stupor | 37 | Other | 7.59 | 80.5 | 64.6 |
| **The same, and Bridgeworks Battle: the proposed deck** | **38** | Other | 1.24 | **81.5** | **65.9** |
| The same, and Disciple of Freyalise | 39 | Draw | 3.22 | 82.5 | 67.0 |
| The same, and Sea Gate Restoration | 40 | Draw | 27.38 | 83.1 | 67.8 |
| All five: the same, and Turntimber Symbiosis | 41 | – | 3.30 | 84.0 | 68.8 |

Which ones they are hardly matters for the plan. With two Forests instead of the first two, the proposed deck would get 82.1% and 63.4%. **More spell-lands could come next:** with them the deck can go beyond 38 lands and still have more cards left, but each one needs another Other to leave.

If Turntimber Symbiosis comes in instead of Sea Gate Restoration, the result is practically the same, 83.4% and 68.0%. On turn 6, its spell finds a creature Bomb among the seven cards that it looks at 38% of the time in today's deck, and 63% if expensive creatures that are not Bombs also count.

A pilot with an earlier version of the simulator tried [other kinds of card](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/earlier_versions/new_categories/README.md). Landcyclers of one mana gave between half and two thirds as much as spell-lands. Tutors came too late for the first turns. Protection for the commander helped the plan only if it was free.

**Limits.** The test does not know what the Others that leave were worth, how good the spell side of each card is, or what paying 3 life for each spell-land costs in a real game. The mulligan rule was not searched again for these cards.

### The ramp

Six leave and four come in. Test 5.4 put each piece in the same place of the proposed deck. *Its mana* is the score of Test 5.1, and *its creatures* are the ones that it leaves in play, with each one counted as half a mana of threat. The impact is the sum of the two, and the mana of Rampant Growth is 100. *Plan success* is what the piece adds to a card that does nothing:

| Piece | Mana | Impact | Its mana | Its creatures | Plan success | Price (€) | The study |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Birds of Paradise | 1 | 166 | 89 | 76 | +2.1 | 7.44 | **comes in** |
| Badgermole Cub | 2 | 161 | 49 | 112 | +1.5 | 47.73 |  |
| Llanowar Elves | 1 | 155 | 79 | 76 | +2.0 | 0.18 |  |
| Wild Growth | 1 | 137 | 140 | 0 | +2.1 | 0.38 | **comes in** |
| Studious First-Year | 1 | 128 | 54 | 74 | +0.6 | 0.17 |  |
| Twitching Doll | 2 | 120 | 37 | 84 | +1.7 |  | stays (decided) |
| Tender Wildguide | 2 | 117 | 54 | 63 | +1.7 | 0.52 |  |
| Nature's Lore; Three Visits | 2 | 112 | 114 | 0 | +1.8 |  | stays |
| Ilysian Caryatid | 2 | 109 | 54 | 55 | +1.7 |  | **leaves** |
| Sylvan Caryatid; Paradise Druid | 2 | 109 | 54 | 55 | +1.7 | 1.34; 0.15 |  |
| Wall of Roots | 2 | 107 | 51 | 57 | +1.6 | 0.26 |  |
| Emergent Sequence | 2 | 106 | 51 | 55 | +1.6 | 0.13 |  |
| Utopia Sprawl | 1 | 103 | 105 | 0 | +1.3 | 1.44 | **comes in** |
| Gilded Goose | 1 | 101 | 28 | 74 | +0.4 | 0.63 |  |
| Fertile Ground | 2 | 100 | 103 | 0 | +1.7 |  | stays |
| Fanatic of Rhonas | 2 | 100 | 45 | 55 | +1.5 |  | **leaves** |
| Leafkin Druid | 2 | 100 | 45 | 55 | +1.5 | 0.11 |  |
| Farseek | 2 | 100 | 103 | 0 | +1.6 |  | stays |
| Rampant Growth; Sakura-Tribe Elder | 2 | 97 | 100 | 0 | +1.6 |  | stays |
| Shared Roots; Into the North | 2 | 97 | 100 | 0 | +1.6 | 0.31; 0.98 |  |
| Shimmerwilds Growth | 2 | 96 | 99 | 0 | +1.6 | 0.20 |  |
| Edge of Autumn | 2 | 93 | 96 | 0 | +1.6 | 0.20 |  |
| Wolfwillow Haven | 2 | 91 | 94 | 0 | +1.5 | 0.16 |  |
| Glimpse the Core | 2 | 89 | 92 | 0 | +1.5 | 0.21 |  |
| Search for Tomorrow | 1 | 87 | 90 | 0 | +1.1 | 0.12 | **comes in** |
| Lotus Cobra | 2 | 70 | 15 | 55 | +0.7 |  | **leaves** |
| Planar Genesis | 2 | 47 | 50 | 0 | +0.5 |  | **leaves** |
| Explore | 2 | 46 | 48 | 0 | +0.9 |  | **leaves** |
| Growth Spiral | 2 | 38 | 40 | 0 | +0.8 |  | **leaves** |

*A piece without creatures has an impact 2 or 3 points lower than its mana, because the other ramp creatures of the deck come a little later. Ilysian Caryatid has the numbers of Paradise Druid, because it does the same here. Sol Ring and Tangled Florahedron are not in the table. Sol Ring stays: in Test 5.1 it got 446. Tangled Florahedron stays because it is also a land.*

- **Growth Spiral, Explore, Planar Genesis and Lotus Cobra are the last four.** In today's deck they were among the last ones too.
- **Fanatic of Rhonas and Ilysian Caryatid leave so that two Bombs come in.** If the first one stays instead of its Bomb, the plan gains 0.4 points, and success with cards left loses 0.6. With the second one, 0.5 and 0.5. As creatures, they die in a board wipe.
- **Twitching Doll stays.** With Shared Roots in its place, the proposed deck would get 81.5% and 65.9%, practically the same. For the owner, it is interesting because it is ramp that also makes tokens if it stays in play for several turns. The owner doubts that the deck has enough landfall cards to pay for the land of Shared Roots.
- **Search for Tomorrow and Utopia Sprawl are the two to look at again.** In today's deck they help the plan more than Rampant Growth, but in the proposed one they help less. With a land searcher of two mana in the place of Search for Tomorrow, the deck would get 82.0% and 66.4%, and in the place of Utopia Sprawl, 81.9% and 66.3%. With Shared Roots and Into the North in the places of both, 82.3% and 66.7%. Into the North needs snow basics.
- **Badgermole Cub leaves the most creatures, but it does not help the plan more,** and it costs 48 €.

### The Bombs

None leaves and six come in. Test 6.1 scores what each card puts on the table if it is cast on turn 4 with the commander in play. These are the best 26 of its 140 cards, the other Bombs of the deck, and two more of four mana that the owner still considers:

| Rank | Card | Mana | Pressure | The owner says | Price (€) | The study |
| ---: | --- | ---: | ---: | --- | ---: | --- |
| 1 | Quantum Misalignment | 5 | 39.4 | very good |  | stays |
| 2 | Tendershoot Dryad | 5 | 33.2 | very good |  | stays |
| 3 | Octomancer | 5 | 28.5 | very good |  | stays |
| 4 | The Theorist, Jace Beleren | 4 | 23.1 | very good | 36.55 |  |
| 5 | Awaken the Woods | 5 | 22.4 | very good |  | stays |
| 6 | Springleaf Parade | 5 | 22.4 | very good | 9.21 |  |
| 7 | Nissa, Ascended Animist | 5 | 22.1 | good |  | stays |
| 8 | Garruk, Curse Breaker | 5 | 21.5 | very good | 1.98 |  |
| 9 | Access Denied | 5 | 21.4 | good |  | stays |
| 10 | Biowaste Blob | 4 | 21.3 | good | 0.52 | **comes in** |
| 11 | Overlord of the Hauntwoods | 5 | 21.1 | good | 8.24 |  |
| 12 | Esika's Chariot | 4 | 20.8 | very good |  | stays |
| 13 | Sylvan Offering | 5 | 20.1 | good |  | stays |
| 14 | Ember Island Production | 5 | 19.8 | good | 0.20 |  |
| 15 | Invoke the Ancients | 5 | 19.3 | good |  | stays |
| 16 | Spell Swindle | 5 | 18.7 | good |  | stays |
| 17 | Multiversal Recruitment | 4 | 18.3 | good | 11.01 | **comes in** |
| 18 | The Notary Hobbits | 5 | 18.2 | good | 0.29 |  |
| 19 | Applied Geometry | 4 | 18.1 | good | 0.15 | **comes in** |
| 20 | Scion of Calamity | 5 | 17.9 | good | 2.25 |  |
| 21 | Vivien, Monsters' Advocate | 5 | 17.8 | very good |  | stays |
| 22 | Tyranid Invasion | 4 | 17.6 | fine | 0.38 | **comes in** |
| 23 | Irenicus's Vile Duplication | 4 | 17.1 | good | 9.29 | **comes in** |
| 24 | Pest Infestation | 5 | 15.6 | good |  | stays |
| 25 | The Earth King | 4 | 14.7 | good | 1.38 | **comes in** |
| 26 | Oko, the Ringleader | 4 | 14.5 | fine | 0.45 |  |
| 28 | Inscription of Insight | 4 | 13.7 | good | 0.18 |  |
| 30 | Deep Forest Hermit | 5 | 13.4 | good |  | stays |
| 31 | Bestial Incursion | 4 | 13.0 | fine | 0.02 |  |
| 57 | Multiple Choice | 5 | 10.8 |  |  | stays |
| 59 | Scute Swarm | 3 | 10.7 |  |  | stays |
| 110 | Sicarian Infiltrator | 5 | 6.7 |  |  | stays |
| – | Hornet Queen | 7 | 3.8 |  |  | stays |

*Hornet Queen costs too much for the main list, so it has no rank.*

- **For the plan, only the cost counts.** Any Bomb of four mana gives it the same, so this ranking is for choosing among them. The six of this study are the best ones of four mana that the deck does not have, without Jace, because of its price.
- **If one of the six does not come in and its Other stays,** the proposed deck loses 0.9 points of plan success, and 0.7 with cards left.
- **Sicarian Infiltrator is the lowest of the deck's Bombs.** In today's deck, a Bomb of four mana in its place adds a point of plan success (Test 6.1).
- **Where the ranking and the owner disagree, the owner's opinion counts more.** Vivien, Monsters' Advocate and Deep Forest Hermit deserve better places.

### The draw cards

Two leave and two come in. Test 4.1 measured 28 cards that cost one mana or less. The points are for the games where the card is in hand on turn 1, which are six of every hundred. These are the best 12, and Brainstorm:

| Rank | Card | Plan success | With cards left | Speed | Price (€) | The study |
| ---: | --- | ---: | ---: | --- | ---: | --- |
| 1 | Ponder | +13.9 | +7.7 | Sorcery |  | stays |
| 2 | Portent | +13.3 | +6.6 | Sorcery | 0.39 | **comes in** |
| 3 | Preordain | +13.0 | +7.7 | Sorcery |  | stays |
| 4 | Serum Visions | +12.1 | +7.1 | Sorcery | 0.56 | **comes in** |
| 5 | Abundant Harvest | +11.9 | +4.8 | Sorcery | 0.06 |  |
| 6 | Gitaxian Probe | +10.9 | +1.3 | Sorcery |  | stays |
| 7 | Elven Farsight | +10.1 | +2.3 | Sorcery | 0.16 |  |
| 8 | Mishra's Bauble | +10.1 | +0.6 | Artifact | 1.67 |  |
| 9 | Urza's Bauble | +10.1 | +0.6 | Artifact | 6.60 |  |
| 10 | Sleight of Hand | +9.9 | +3.7 | Sorcery | 0.15 |  |
| 11 | Opt | +9.7 | +3.3 | Instant |  | **leaves** |
| 12 | Consider | +9.7 | +3.3 | Instant | 0.63 |  |
| 21 | Brainstorm | +8.0 | +3.5 | Instant |  | **leaves** |

- **The two changes are small.** If Brainstorm stays instead of Portent, the proposed deck loses 0.3 points of plan success, and if Opt stays instead of Serum Visions, 0.1.
- **The best five are all sorceries.** The owner sees the value of Brainstorm in finding an answer at instant speed later in the game, and the simulator does not measure it. If the three instants that look for a card stay (Brainstorm, Opt and Planar Genesis), the proposed deck loses 1.0 points of plan success, and 0.8 with cards left.
- **Abundant Harvest is the best one that does not come in.** In place of an Other, it would add 0.6 points of plan success.

### The Others

Six leave and two come in. **Here there is no ranking.** To the simulator all the Others are the same card, so any six can leave with the same result for the plan. What each one does at the table is for the owner to judge. These are the 27 of today's deck, by what they do. For the ones that cost six mana or more, the table has how often there has been enough mana by turn 7, if the card is in hand (Test 6.2):

| Card | Mana | What it does | Mana for it by turn 7 | The study |
| --- | ---: | --- | ---: | --- |
| *Counterspells and protection* |  |  |  |  |
| An Offer You Can't Refuse | 1 | Only noncreature spells |  |  |
| Counterspell | 2 |  |  |  |
| Mana Leak | 2 |  |  |  |
| Negate | 2 | Only noncreature spells |  |  |
| Three Steps Ahead | 3 | It can also draw, or copy a creature |  |  |
| Heroic Intervention | 2 | It saves the whole board |  |  |
| *Removal* |  |  |  |  |
| Beast Within | 3 | Any permanent |  |  |
| Cyclonic Rift | 2 | With 7 mana, everything that the opponents have |  |  |
| Ezuri's Predation | 8 | Every opponent's creature | 29% |  |
| Kenrith's Transformation | 2 | Only one creature, but it draws a card |  | **leaves** |
| Rapid Hybridization | 1 | Only one creature |  | **leaves** |
| *Cards that draw* |  |  |  |  |
| Up the Beanstalk | 2 | A card when it enters, and one for each spell of 5 mana or more |  |  |
| Idol of Oblivion | 2 | A card in each turn with a new token |  |  |
| Rhystic Study | 3 | A card when an opponent does not pay |  |  |
| Toski, Bearer of Secrets | 4 | A card for each creature that hits |  |  |
| Ohran Frostfang | 5 | The same, and deathtouch in the attack |  |  |
| Garruk, Primal Hunter | 5 | Also a 3/3 each turn. As a Bomb, it would be the 33rd of the ranking |  |  |
| *Finishers, for the owner* |  |  |  |  |
| Season of Weaving | 6 | It draws, copies, or returns everything that is not a token | 76% |  |
| Koma, Cosmos Serpent | 7 | A 3/3 in every upkeep, and it protects itself | 52% | stays (decided) |
| Somberwald Beastmaster | 7 | Three creatures, and deathtouch for the tokens | 52% |  |
| Craterhoof Behemoth | 8 | Trample and more power for every creature | 29% |  |
| *Other threats, and help for the tokens* |  |  |  |  |
| Concordant Crossroads | 1 | Haste for every creature |  |  |
| Combine Chrysalis | 2 | The tokens fly |  |  |
| Parallel Lives | 4 | It doubles the tokens, as the commander does |  |  |
| Rampaging Baloths | 6 | A 4/4 for each landfall | 77% |  |
| Gruff Triplets | 6 | Three 3/3 with trample | 74% | **leaves** |
| Avenger of Zendikar | 7 | A Plant for each land, which grows with landfall | 52% |  |

- **This study takes out three of them.** Kenrith's Transformation and Rapid Hybridization leave because the deck has more answers than it needs, and these two answer only one creature. Gruff Triplets leaves because it is expensive and does not finish the game.
- **The owner has to choose three more.** One makes room for the last Bomb, and the other two for the new lands. Rampaging Baloths is a candidate. The study kept it for its landfall, but only two other cards of the deck use landfall, Scute Swarm and Avenger of Zendikar.
- **The two that come in, Sink into Stupor and Bridgeworks Battle, are answers and also lands.** So the deck can have 15 answers again, as today, if the three that the owner chooses are not answers. With 15, there is one in hand by turn 5 in 87.8% of the games, and with 13, in 83.5%.

## 9. What is still open

### Decisions for the owner

The mulligan rule and the number of lands are decided, and Koma, Cosmos Serpent and Twitching Doll stay. These are the decisions that are left:

1. **Which cards leave and which ones come in, one by one.** [Section 8](#8-the-proposed-deck) has the number and the ranking of each type. The owner already sees Barkchannel Pathway as a must.
2. **Which three Others leave,** besides Kenrith's Transformation, Rapid Hybridization and Gruff Triplets. To the simulator they are all the same card.
3. **Which two lands take the deck to 38.** Sink into Stupor and Bridgeworks Battle are a suggestion, and two basics would also do. More spells that are also lands could come later.
4. **Whether Brainstorm leaves.** Portent is better for the plan, by 0.3 points in the proposed deck, but it is a sorcery, and the owner sees the value of Brainstorm in finding an answer at instant speed ([section 4.1](#41-which-draw-card-is-best-on-turn-1)). Opt and Planar Genesis are instants too.
5. **Whether Search for Tomorrow and Utopia Sprawl come in,** or two land searchers of two mana, such as Shared Roots and Into the North. In the proposed deck, the searchers give 0.8 points more of plan success, and 0.8 more with cards left.
6. **How often a board wipe comes before turn 6.** The ramp ranking assumes one in half of the games. If there are more, a land searcher of two mana is better than Birds of Paradise. If there are fewer, a second creature of one mana would also help.
7. **Which other cards count as Bombs.** The ranking keeps the cards with myriad or a similar ability apart, and also Elder Gargaroth, until the owner decides.

### Questions for new tests

- **Which lands, and how many basics.** The study has not searched for the best 38 lands, or for the best numbers of Forests and Islands to go with the new ramp. Utopia Sprawl also needs a Forest in play.
- **The mulligan rule, for the proposed deck.** It was searched for a deck with other ramp and with Bombs of five mana.
- **Protection.** How many answers should there be, if somebody tries to remove the commander? Today, in 59% of the games that complete the plan, there is an answer in hand that costs three mana or less.
- **The Bombs with real mana.** The ranking assumes that there is always enough.
- **After turn 4.** What a draw card or an Other is worth later in the game, which decides how many of them to play. One example is how often Brainstorm finds an answer in time.
- **Real games.** Write down the opening hand, the turn of the commander and of the first Bomb, and the useful cards in hand on turn 4. With 30 games the margin is ± 17 points, and with 100 it is ± 9. That is not enough to choose between two similar decks, but it would reveal a large error in the simulator.

## 10. Programs and data

Each test is a folder in [`tests/`](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/README.md), with its number and its name. The results are next to the program, with a `README.md` that has more tables than this document. The tests are run from the main folder of the repository. For example:

```bash
python tests/3.2_land_count/run.py
```

The environment is explained in the [README](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/README.md). Test 2.1 is a notebook, `deck-optimization.ipynb`, that is opened with `jupyter lab`, and the [optimization report](optimization-report.md) is its full study.

Until 28 December 2026, the tests had other names. The first ones were notebooks with a number, and they used a simpler simulator. Their questions are now in other tests, which use today's:

| Test | Folder | Before |
| --- | --- | --- |
| 1.1 | `1.1_mulligan_count` | Test 2, repeated with today's simulator |
| 1.2 | `1.2_one_more_card` | Test 4, repeated |
| 2.1 | `2.1_deck_optimization` | Test 7 |
| 2.2 | `2.2_bottom_order` | Tests 1 and 3, repeated |
| 2.3 | `2.3_keep_rule` | Test 5, repeated |
| 2.4 | `2.4_glue_cards` | glue_cards |
| 3.1 | `3.1_color_sources` | color_sources |
| 3.2 | `3.2_land_count` | land_count |
| 4.1 | `4.1_draw_ranking` | draw_ranking |
| 4.2 | `4.2_scry_cards` | Test 6, repeated |
| 4.3 | `4.3_one_mana_draw` | one_mana_draw |
| 5.1 | `5.1_ramp_ranking` | ramp_ranking |
| 5.2 | `5.2_landfall_ramp` | landfall_ramp |
| 5.3 | `5.3_ramp_draw_split` | ramp_draw_split |
| 5.4 | `5.4_ramp_second_function` | It is new, from 30 December |
| 6.1 | `6.1_bomb_ranking` | bomb_ranking |
| 6.2 | `6.2_expensive_cards` | expensive_cards |
| 6.3 | `6.3_mana_curve` | mana_curve |
| 7.1 | `7.1_templates` | templates |
| 7.2 | `7.2_interaction_swaps` | interaction_swaps |
| 7.3 | `7.3_overlap_cards` | overlap_cards |
| 8.1 | `8.1_deck_changes` | deck_changes, now with 18 changes |
| 8.2 | `8.2_new_categories` | new_categories, now with today's simulator |

The old notebooks and the pilot of new_categories are in [`tests/earlier_versions/`](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/earlier_versions/README.md). `tests/run_time` measures how fast the simulator is, and the [Simulation manual](simulation-manual.md#12-performance-and-cache) explains it.

All the tests were run again on 27 and 28 December 2026, and they gave the numbers in this document. On 30 December, the tests that play the proposed deck and Utopia Sprawl were run again (5.1, 6.2, 8.1 and 8.2), because the deck now has 38 lands, Koma and Twitching Doll, and Utopia Sprawl makes only one colour. The steps are played by the program of Test 5.1, because it knows two cards that the main simulator does not have yet: Search for Tomorrow, which is suspended, and Utopia Sprawl, which needs a Forest. For the decks without those two cards, the games are the same as in the main simulator, one by one.

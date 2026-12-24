# AN-simulator: Optimization Report

*How many cards of each type the Adrix and Nev, Twincasters deck should play, and which opening hands it should keep. Test 7, 22 December 2026.*

## Summary

The plan of the deck is to have **the commander and a Bomb in play by turn 4** (a Bomb is one of its main threats). Today the plan works in 70.3% of games. With the deck and the mulligan recommended here it works in 71.9%. What improves most is the hand that is left: the games that complete the plan *and* still have 3 or more useful cards in hand, neither lands nor ramp, go from 50.1% to 56.4%.

**Cards of each type**

|  | Lands | Ramp | Bombs | Draw | Others | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Today | 36 | 15 | 17 | 5 | 26 | 99 |
| **Recommended** | **37** | **11** | **20** | **5** | **26** | **99** |
| Change | +1 | −4 | +3 | 0 | 0 |  |

Take out Explore, Growth Spiral and two other 2-mana ramp pieces. Put in three Bombs that cost 5 mana or less, and one land.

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
| **Plan success:** commander and a Bomb in play by turn 4 | 70.3 | **71.9** | +1.6 |
| **Success with cards left:** the same, and 3 or more useful cards still in hand | 50.1 | **56.4** | +6.3 |
| Plan completed by turn 5 | 85.2 | 90.0 | +4.8 |
| Second Bomb cast by turn 6 | 60.9 | 73.3 | +12.4 |
| Commander in play on turn 3 | 90.9 | 83.4 | −7.5 |

- **How to read them.** Both success rates come from one model and from the same games; the second one just asks for one more thing. The recommended deck completes the plan in 71.9% of games: in 56.4% with 3 or more useful cards left, and in 15.5% with fewer.
- **What it costs.** The commander is slower. Section 3 explains why the plan still works more often.
- **What comes next.** With cheaper Bombs and cheaper ramp, the same numbers of cards reach 77.6% and 61.1% (section 6).

## 1. What is being optimized

### The two success rates

- **Plan success.** The commander and a Bomb are in play by turn 4.
- **Success with cards left.** The same, and at the end of turn 4 there are still 3 or more useful cards in hand. A useful card is one that is neither a land nor a ramp piece: a Bomb, a draw spell or one of the Others (the rest of the deck).

The study looks for the highest success with cards left, and gives plan success next to it at every step.

### Why plan success alone is not enough

If only plan success counted, the deck would play more lands and fewer Bombs. This is the best version found with that goal. Its mulligan is stricter too: it asks for a Bomb in every hand of 7 cards and for ramp in every hand.

|  | Today | Best found for plan success alone | Recommended |
| --- | ---: | ---: | ---: |
| Lands / ramp / Bombs | 36 / 15 / 17 | 40 / 12 / 16 | 37 / 11 / 20 |
| Plan success (%) | 70.3 | 76.8 | 71.9 |
| Success with cards left (%) | 50.1 | 49.0 | 56.4 |
| No useful card left after turn 8 (%) | 57.7 | 66.5 | 49.7 |
| Average opening hand (cards) | 6.60 | 6.13 | 6.46 |

It completes the plan more often, but it has less left to play than today's deck. The recommended version gives up part of that speed to have cards for the rest of the game.

### How each decision was made

The criteria were agreed before the search, and the study set the exact figures. They apply in this order:

1. **The highest success with cards left wins.**
2. **If two options are less than 0.5 points apart, the one that does better on turns 5 and 6 wins.** This is measured with the average of two other rates, "plan completed by turn 5" and "second Bomb cast by turn 6". That average is higher than the success rates (73.1% today) because it gives the deck more turns, not because the result is better. It only serves to choose between two similar options.
3. **Two limits.** At most 5.3% of games with 3 or more spare lands in hand on turn 4, and an average opening hand of at least 6.4 cards.
4. **The 26 Others and the 5 draw spells stay.** The simulator does not know what those cards do in a real game, so it must not decide how many there are.

### One deck and one simulator

All the success rates come from the same simulator and the same decklist, card by card, with the mana that each card really needs. All the versions play the same 2 million games, up to turn 8, so their differences do not come from luck. New cards are generic, and new Bombs cost 5 mana unless stated otherwise. Tangled Florahedron counts as a land and as a ramp piece, so the real list has 27 Others.

A simplified deck, in which every Bomb costs 5, was used only to search faster and to test how safe the choice is. Its success rates are lower, and only appendix A quotes them.

The simulator has no opponents, combat or colours. It says how often the deck reaches a position, not how often it wins.

## 2. The optimization, step by step

The deck and the mulligan depend on each other, so they were searched in turns until neither changed. To make the result easier to follow, this section starts from today's version and adds the four final decisions one at a time.

Each one follows from the one before. Today's deck has more ramp than it needs and too few Bombs, so some cards change (step 1). With less ramp, today's mulligan rejects too many hands, so it has to change too: which cards go back (step 2), what to ask of 7 cards (step 3), and what to accept with fewer (step 4).

| Step | Decision | Plan success | Success with cards left | Commander on turn 3 | Second Bomb by turn 6 | Opening hand |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
|  | Today's deck and mulligan | 70.3 | 50.1 | 90.9 | 60.9 | 6.60 |
| 1 | 4 ramp out, 3 Bombs and 1 land in | 73.6 (+3.4) | 53.0 (+2.9) | 90.8 | 67.2 | 6.36 |
| 2 | Put back ramp and lands before Others | 72.7 (−0.9) | 54.7 (+1.6) | 88.1 | 67.5 | 6.34 |
| 3 | Ask for a Bomb with 7 cards | 73.8 (+1.1) | 55.1 (+0.4) | 86.8 | 69.6 | 6.18 |
| 4 | Accept small hands without ramp | 71.9 (−1.9) | 56.4 (+1.3) | 83.4 | 73.3 | 6.46 |
|  | **Total change** | **+1.6** | **+6.3** | −7.5 | +12.4 | −0.14 |

*Percentage of games; the opening hand is in cards. In brackets, the points gained or lost in that step, calculated before rounding. They depend on the steps that come before.*

![How games end on turn 4 after each step](../data/test7_steps.png)

*Figure 1. How games end on turn 4 after each step. In the blue ones the plan is complete. The others are sorted by the first thing that is missing.*

### Step 1. Deck: fewer ramp pieces, more Bombs

**Plan success 70.3% → 73.6%. Success with cards left 50.1% → 53.0%.**

**Question.** Others and draw spells take 31 places. How should the other 68 be shared between lands, ramp and Bombs?

**Test.** 120 decks, with 32 to 43 lands, 7 to 16 ramp pieces and Bombs in the places that are left.

![Success rates with more lands or more ramp pieces](../data/test7_lands_ramp.png)

*Figure 2. What happens with more lands (left) or more ramp (right) in place of Bombs, always with the final mulligan. The dots mark the best value of each line.*

Lands and ramp make the plan faster, up to 40 lands or 13 ramp pieces. But they take the place of Bombs, and the spare ones stay in hand with nothing to do. That is why success with cards left is best with fewer of them, 36 lands and 11 ramp pieces, and the second Bomb with fewer still.

**Decision.** 37 lands, 11 ramp pieces and 20 Bombs. This is the way there, one card at a time and still with today's mulligan:

| Change | Lands / ramp / Bombs | Plan success | Success with cards left |
| --- | --- | ---: | ---: |
| Today's deck | 36 / 15 / 17 | 70.3 | 50.1 |
| Explore → Bomb | 36 / 14 / 18 | 71.5 | 51.4 |
| Growth Spiral → Bomb | 36 / 13 / 19 | 72.6 | 52.5 |
| Another ramp piece → Bomb | 36 / 12 / 20 | 73.0 | 53.1 |
| Another ramp piece → land | 37 / 11 / 20 | 73.6 | 53.0 |

Explore and Growth Spiral go first because they only work as ramp with an extra land in hand. The simulator cannot tell the other 2-mana ramp pieces apart, so the other two are your choice.

The last change is a safety margin. If every Bomb in the deck cost 5 mana, 36 / 12 / 20 would lose 1.0 points of success with cards left against the best deck for that case, and 37 / 11 / 20 only 0.4.

**Consequence.** There is no Bomb in hand in 9.6% of games instead of 12.1%, and the commander is as fast as before. But today's mulligan asks for a ramp piece in every hand, and now there are fewer of them. It rejects more hands (1.20 mulligans per game instead of 0.87), and the average opening hand falls to 6.36 cards, below the limit of 6.4. So the mulligan has to change too.

### Step 2. Mulligan: put back spare ramp and lands, not Others

**Plan success 73.6% → 72.7%. Success with cards left 53.0% → 54.7%.**

**Question.** With hands of 6 cards or fewer, some cards go to the bottom of the library. Which ones? Today, Others go first.

**Test.** The 120 possible orders, each with 7 ways of setting cards aside.

**Decision.** Set aside 3 lands, 1 ramp piece and 1 Bomb, if you have them. Put back the rest in this order: ramp, lands, Others, draw spells and Bombs.

**Consequence.** The hand keeps cards to play. An Other counts as a useful card on turn 4, while a second ramp piece or a fourth land does not. In exchange there is less mana: the commander is in play on turn 3 in 88.1% of games instead of 90.8%, and plan success falls 0.9 points.

### Step 3. Mulligan: ask for a Bomb with 7 cards

**Plan success 72.7% → 73.8%. Success with cards left 54.7% → 55.1%.**

**Question.** Should the opening hand have a Bomb?

**Test.** Every possible hand of 7 cards: what happens if it is kept, against what happens after a mulligan.

![Success with cards left of each opening hand](../data/test7_hands.png)

*Figure 3. Success with cards left (%) of each first hand of 7 cards, if it is kept. Taking a mulligan gives 48%: blue hands are better than that, and red ones are worse. The black line surrounds the hands that the new rule keeps.*

**Decision.** Keep 7 cards with 2 or more lands, 1 or more ramp pieces and a Bomb. There is one exception: hands with 3 or 4 lands and exactly 1 ramp piece are kept without a Bomb, because they give 59% and 52%, more than a mulligan. The second hand of 7 cards uses the same rule: asking for less there gives practically the same success rates, but fewer second Bombs.

The line also includes five rare hands that are worse than a mulligan. Rejecting them would add 0.2 points of success with cards left and take away 0.8 of plan success, so the simpler rule stays.

**Consequence.** There is no Bomb in hand in 5.4% of games instead of 7.7%. But more hands are rejected: 1.45 mulligans per game, and an average opening hand of 6.18 cards. That is again below the limit, so the small hands have to ask for less.

### Step 4. Mulligan: accept small hands without ramp

**Plan success 73.8% → 71.9%. Success with cards left 55.1% → 56.4%.**

**Question.** What is enough to keep a hand of 6, 5 or 4 cards?

**Test.** 23,520 combinations of rules for hands of 7, 6 and 5 cards.

**Decision.**

- **6 cards:** 2+ lands and 1+ ramp, or 3+ lands and 1+ Bomb.
- **5 cards:** 2+ lands, or 1 land and 1+ ramp.
- **4 cards:** any hand.

**Consequence.** After the first mulligan, which is free, each one costs a card. That is why a slower hand is better than a smaller one. The average opening hand goes back to 6.46 cards, within the limit, and turns 5 and 6 improve: the second Bomb arrives by turn 6 in 73.3% of games instead of 69.6%. In exchange, the commander is in play on turn 3 in only 83.4% of games, and plan success falls 1.9 points.

This is the step that costs most plan success, and the one to reconsider if turn 4 matters most to you. There is an option in between: always ask for ramp with 6 cards. Success with cards left stays at 56.4% and plan success goes back to 73.6%. It was not chosen because it does a little worse on turns 5 and 6, and because its average opening hand, 6.37 cards, is just below the limit.

### What the deck and the mulligan give separately

|  | Plan success | Success with cards left |
| --- | ---: | ---: |
| Today's deck and mulligan | 70.3 | 50.1 |
| New deck, today's mulligan | 73.6 | 53.0 |
| Today's deck, new mulligan | 71.8 | 54.2 |
| **New deck and new mulligan** | **71.9** | **56.4** |

- **The mulligan gives two thirds of the improvement** in success with cards left (4.1 of 6.3 points), and it needs no new cards.
- **The new deck gives the rest.** With the new mulligan, both decks complete the plan practically as often, but the new one has 2.2 points more of success with cards left and casts a second Bomb by turn 6 in 73.3% of games instead of 67.1%.

## 3. Why the plan works more often with a slower commander

The commander is in play on turn 3 in 83.4% of games instead of 90.9%, and without it the plan practically never works. One would expect fewer successes. But the plan can fail in three ways, and the other two are now less common:

| Percentage of games | Today | Recommended | Change |
| --- | ---: | ---: | ---: |
| The commander is not in play on turn 3 | 9.1 | 16.6 | +7.5 |
| The commander is in play, but there is no Bomb in hand | 12.1 | 4.6 | −7.5 |
| There is a Bomb in hand, but not enough mana for it | 8.5 | 6.9 | −1.6 |
| **The plan is completed** | **70.3** | **71.9** | **+1.6** |

Of every 100 games, 7.5 more fail because of the commander and 9.1 fewer because of the Bomb or its mana. That is why plan success goes up 1.6 points.

The slower games are the ones that start with 6 or 5 cards, which are now more common:

| Cards kept | Games (%) | Commander on turn 3 (%) | Plan success (%) | Success with cards left (%) |
| --- | ---: | ---: | ---: | ---: |
| 7 | 77.8 → 61.0 | 91.9 → 93.5 | 72.5 → 82.2 | 57.3 → 69.9 |
| 6 | 11.7 → 25.1 | 91.8 → 72.5 | 71.7 → 60.5 | 38.3 → 43.8 |
| 5 | 5.5 → 12.8 | 91.0 → 60.5 | 66.2 → 48.7 | 18.4 → 21.4 |
| 4 or 3 | 5.0 → 1.2 | 72.4 → 43.0 | 36.8 → 31.6 | 2.1 → 4.1 |

*Each cell goes from today to the recommended version.*

There are fewer hands of 7 cards, but they do better in everything. Hands of 6 or 5 cards complete the plan less often, but more of them do it with cards left. And almost no game starts with 4 cards or fewer.

## 4. What the result depends on

Each row changes one thing in the recommended version. With another number of Others or draw spells, the deck is the best one found for that case:

| If… | Lands / ramp / Bombs | Plan success | Success with cards left |
| --- | --- | ---: | ---: |
| **Recommended:** new Bombs cost 5, 26 Others, 5 draw spells | 37 / 11 / 20 | **71.9** | **56.4** |
| The new Bombs cost 4 | 37 / 11 / 20 | 74.3 | 58.6 |
| The new Bombs cost 6 | 37 / 11 / 20 | 68.7 | 54.3 |
| There are 20 Others | 38 / 12 / 24 | 77.5 | 58.5 |
| There are 32 Others | 35 / 11 / 16 | 64.4 | 52.4 |
| There are no draw spells | 37 / 12 / 24 | 72.4 | 58.4 |
| Only the first two changes of step 1 are made (13 ramp pieces) | 36 / 13 / 19 | 72.5 | 56.2 |

- **The new Bombs have to be cheap.** With the commander in play on turn 3, a Bomb that costs 4 can be cast on turn 4 even if the fourth land does not arrive. One that costs 6 usually has to wait. In this report, a *cheap Bomb* costs 4 or less. Today's deck has five: Scute Swarm, Awaken the Woods (X = 2), Esika's Chariot, Multiple Choice (X = 3) and Sylvan Offering (X = 3).
- **The 26 Others are what limits the deck most.** With 20, plan success goes up 5.6 points, because most of the free places go to Bombs. Whether that is worth it depends on what those six cards do in a real game.
- **The five draw spells were kept on purpose.** Without them, success with cards left goes up 2.0 points, or 1.5 if Ponder and Brainstorm count as "scry 2, draw a card". Plan success hardly changes. What they find later in the game, such as protection, is not measured.
- **The number of ramp pieces is still under review.** It is not a strong result: from 10 to 13 pieces, success with cards left changes by less than 0.5 points. What is clear is that 15 are more than this plan needs.

## 5. What one more card of each type adds

Each row puts one more card of that type in place of an Other. The figures are points gained or lost:

| One more… | Today: plan success | Today: with cards left | Recommended: plan success | Recommended: with cards left |
| --- | ---: | ---: | ---: | ---: |
| Land | +1.5 | +0.1 | +1.4 | +0.2 |
| Ramp piece | +0.5 | −0.5 | +1.6 | +0.4 |
| 5-mana Bomb | +1.5 | +0.8 | +0.7 | +0.5 |
| 4-mana Bomb | +2.5 | +1.7 | +1.6 | +1.3 |
| Draw spell | +0.5 | −0.1 | +0.4 | −0.1 |

- **Today's deck asks for Bombs.** One more ramp piece takes away success with cards left.
- **The recommended deck is balanced.** A land, a ramp piece and a 5-mana Bomb add between 0.2 and 0.5 points of success with cards left, so no swap between them gains much.
- **A cheap Bomb is the best card to add,** in both decks and for both rates.

To estimate a swap, subtract one row from another.

## 6. Next steps

### Improvements that are already measured

This study decided how many cards of each type to play, not which ones. Choosing cheaper cards gives more plan success than all the changes in section 2. Each row adds one change to the previous ones:

| Change | Plan success | Success with cards left |
| --- | ---: | ---: |
| Recommended version | 71.9 | 56.4 |
| 1. The three new Bombs cost 4 mana instead of 5 | 74.3 (+2.4) | 58.6 (+2.2) |
| 2. Hornet Queen (7 mana) is replaced with another Bomb that costs 4 | 75.8 (+1.5) | 59.7 (+1.1) |
| 3. Three 2-mana ramp pieces are replaced with three that cost 1, such as Llanowar Elves, Birds of Paradise or Utopia Sprawl | 77.6 (+1.8) | 61.1 (+1.5) |
| 4. Hands of 6 cards always need a ramp piece | 79.6 (+2.0) | 61.3 (+0.2) |

The first three depend on finding cards that are good enough: the simulator only sees what they cost. The fourth is the option described in step 4, more speed on turn 4 in exchange for slightly worse turns 5 and 6.

### What to optimize next

The first two could change the number of lands and ramp pieces, so they go first:

1. **Ramp (pending review).** The simulator may be too hard on ramp. A spare piece counts as a useless card, and extra mana cannot go into larger X spells or into casting the commander again. The next version should allow both, and then repeat the search with 10 to 15 pieces. Until then, there is a more cautious version with 13: change only Explore and Growth Spiral for two Bombs, and always ask for ramp with 6 cards. It gives 73.8% plan success and 56.1% with cards left.
2. **Colours and tapped lands.** The simulator ignores both: any land pays for anything, and at once. In today's deck, 22 of the 35 lands make green, 20 make blue and 9 make both, so three lands taken at random lack one of the two colours 11% of the time. Adding this will lower all the success rates, and it will show how many two-colour lands the deck needs.
3. **Protection for the plan.** Nobody removes the commander in the simulator. The deck has 10 protection or removal cards that cost 3 or less, and one is in hand in 59% of the games that complete the plan. With a chance of losing the commander or the Bomb, the search could say how many of the 26 Others should be protection. They are a quarter of the deck, and this study has not touched them.
4. **Draw spells.** The simulator would cut all five (section 4), but Ponder and Brainstorm only "draw a card" in it. Give them their real text, and then compare 0 to 5 draw spells again.
5. **The quality of each Bomb.** All Bombs count the same once they are cast. Giving each one a value, such as the power it puts into play when Adrix and Nev double its tokens, would show whether a cheaper but weaker Bomb is worth it.
6. **Real games.** Note the cards kept, the turn of the commander and of the first Bomb, and the useful cards in hand on turn 4. With 30 games the margin is ±16 points, and with 100, ±9. That is enough to find a large error in the simulator, not to choose between two similar decks.

## Appendix

### A. Method and checks

**Search.** The first search used the simplified deck: every Bomb costs 5 and every ramp piece costs 2, so its results can be calculated exactly. It compared 23,520 mulligan rules and 237 decks in turns, from three very different starting decks, and always ended in the same place. The search was then repeated with the real costs, for 120 decks and 128 rules. The recommended deck is one of the only two that stay within 0.5 points of the best in both cases. The other one is 38 / 11 / 19, which does worse on turns 5 and 6.

**Lower figures in other documents.** The simplified deck completes the plan less often (61.7% with the recommended version), because it ignores that Sol Ring and some Bombs are cheaper. For the same reason, the previous tests gave about 61% for today's deck.

**Precision.** With 2 million games, each success rate has a margin of ±0.07 points (95%). Differences between versions are more precise, because they all play the same games.

**Checks.** The simulator gives the same results as the one of the previous tests and as the exact calculation. A second program, written separately in plain Python, also gives the same results for today's deck, for the recommended one and for the last row of section 6.

### B. Names and files

The study is in `test7-deck-optimization.ipynb`, and the simulator in `lib/optimization.py`. The tables use these short names:

| In this report | Column in the tables |
| --- | --- |
| Plan success | `T4` |
| Success with cards left | `T4g3` |
| Plan completed by turn 5, and second Bomb cast by turn 6 | `T5`, `B2` |
| The average of those two (turns 5 and 6) | `tie` |
| Commander in play on turn 3 | `C3` |

All the versions quoted in this report are in `data/test7_report.csv`. The other tables, `data/test7_*.csv`, are written by the cell of the notebook that explains them.

### C. What each card of today's deck adds

Points gained with each card in place of an Other, with the new mulligan:

| Cards | Mana | Plan success | Success with cards left |
| --- | ---: | ---: | ---: |
| Sol Ring | 1 | +3.7 | +1.1 |
| Scute Swarm, Awaken the Woods, Esika's Chariot, Multiple Choice, Sylvan Offering | 3 or 4 | +2.4 | +1.9 |
| Tangled Florahedron | 2 | +2.0 | +1.2 |
| The other eleven Bombs, except Hornet Queen | 5 | +1.2 | +0.8 |
| The eleven other 2-mana ramp pieces | 2 | +1.2 | −0.1 |
| Preordain | 1 | +1.1 | +0.2 |
| Opt | 1 | +0.8 | 0.0 |
| Gitaxian Probe | 0 | +0.9 | −0.1 |
| Ponder, Brainstorm | 1 | +0.5 | −0.1 |
| Explore, Growth Spiral | 2 | +0.6 | −0.4 |
| Hornet Queen | 7 | −0.3 | −0.1 |

The simulator only sees the type, the cost and the scry of a card. Two cards with the same ones come out equal, even if one of them is much better in a real game.

### D. Trying another change

The notebook takes about 6 minutes. To try a single change, run this from the repository root:

```python
from lib.optimization import B, D, L, O, R, real_deck, rule_policy, simulate, summary

seven = [{"L": 2, "R": 1, "B": 1}, {"L": 3, "Lmax": 4, "R": 1, "Rmax": 1}]
six = [{"L": 2, "R": 1}, {"L": 3, "B": 1}]
five = [{"L": 2}, {"L": 1, "R": 1}]
rule = rule_policy((seven, seven, six, five, {}), n_mulligans=4,
                   priority=(R, L, O, D, B), hold={"L": 3, "R": 1, "B": 1})

# Explore and Growth Spiral out, two Bombs in
deck = real_deck(["Explore", "Growth Spiral"], "BB", real_costs=True)
print(summary(simulate(deck, rule)))
```

It prints 72.5% plan success (`T4`) and 56.2% success with cards left (`T4g3`), give or take 0.1 points.

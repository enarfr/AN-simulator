---
title: The Math Behind Your Ramp and Card Draw Ratio
author: Rebell Lily
channel: https://www.youtube.com/@RebellLily
url: https://www.youtube.com/watch?v=IQVw-XCrntQ
published: 2026-03-26
duration: 22:38
read: 2026-12-23
deck: f23f7eaf
report: 9d4bd63a
topics: ramp, draw, lands, mana curve, template
cards:
- Divination
- Explore
- Rampant Growth
- Skyshroud Claim
- Adrix and Nev, Twincasters
- Growth Spiral
---

# The Math Behind Your Ramp and Card Draw Ratio

By Rebell Lily, published on YouTube on 26 March 2026: <https://www.youtube.com/watch?v=IQVw-XCrntQ>. The rules are the author's, in our words. `Limits`, `Checks` and `Applied to this project` are ours.

## In short

Ramp and draw share 24 places, over at least 38 lands. What decides the split is the cost of the commander: 12 and 12 if it costs 4, more ramp if it costs more, and more draw if it costs less. Ramp is worth the most before the deck starts working, and draw after that. If the deck fails, repair the lands first, then the ramp and then the draw.

**For this deck:** 12 and 12. The recommended deck, with 11 and 14, is already there. In our own model the split holds, but only if the games are long: when they end on turn 7, more ramp is better. This deck's games are decided on turn 6 or 7, so a little more ramp than 12 is reasonable (see the last section).

## Rules

### RL-RATIO-1: Give ramp and draw 24 places together, over at least 38 lands
- **When:** Sharing out the deck, before choosing any card.
- **Do:** Reserve 24 places for both. Each piece that you add to one comes out of the other, never out of the lands.
- **Why:** They need each other. With ramp alone you run out of cards, and with draw alone you cannot cast what you draw. The 38 lands keep late ramp from being useless (RL-RAMP-5).
- **Limits:** MS-LAND-1 and 4 ask for 41 or 42 lands, with the double-faced ones included.
- **Basis:** Judgement: the video gives the 24 without explaining it
- **Source:** [11:14](https://www.youtube.com/watch?v=IQVw-XCrntQ&t=674s), [18:38](https://www.youtube.com/watch?v=IQVw-XCrntQ&t=1118s), [20:24](https://www.youtube.com/watch?v=IQVw-XCrntQ&t=1224s)

### RL-RATIO-2: Split the 24 by the cost of the commander
- **When:** Deciding how much ramp and how much draw to play.
- **Do:** Take the split from this scale:
  - 1 or 2 mana: 8 ramp and 16 draw
  - 3 mana: 10 and 14
  - 4 mana: 12 and 12
  - 5 or 6 mana: 14 and 10
  - 7 or more: 16 and 8
- **Why:** The more mana the plan needs before it starts, the longer each ramp piece is useful. A cheap commander soon has the mana it needs, and what runs out is the hand.
- **Limits:** It depends on how long the games are: in short ones, more ramp is better (see Checks). If the card that starts your plan is not the commander, use the cost of that card. SS-RAMP-8 counts the ramp in another way, by how much you want one in the first hand. EL-PLAN-5 leaves the ramp out of an aggressive deck whose first turns are full. HX-RAMP-1 also makes the ramp grow with the cost, but its numbers are higher, because it counts a card in every job that it does.
- **Basis:** Judgement: the video does not calculate it. Our model gives nearly the same scale in games of 10 turns
- **Source:** [19:09](https://www.youtube.com/watch?v=IQVw-XCrntQ&t=1149s), [19:41](https://www.youtube.com/watch?v=IQVw-XCrntQ&t=1181s), [20:03](https://www.youtube.com/watch?v=IQVw-XCrntQ&t=1203s), [20:40](https://www.youtube.com/watch?v=IQVw-XCrntQ&t=1240s)

### RL-RATIO-3: Repair in this order: lands, ramp, draw
- **When:** The deck does not work and you do not know where to start.
- **Do:** Look at when it fails. If you cannot play during the first three turns, it is the lands. If you play every turn but always a step behind the table, it is the ramp. If you run out of cards from turn 5 to 7, it is the draw.
- **Why:** It goes from the failure that loses the game at once to the one that takes longest. The scarcest of the three limits the other two: with 28 lands, neither ramp nor draw helps.
- **Basis:** Judgement
- **Source:** [14:09](https://www.youtube.com/watch?v=IQVw-XCrntQ&t=849s), [14:56](https://www.youtube.com/watch?v=IQVw-XCrntQ&t=896s), [15:43](https://www.youtube.com/watch?v=IQVw-XCrntQ&t=943s), [16:44](https://www.youtube.com/watch?v=IQVw-XCrntQ&t=1004s), [17:03](https://www.youtube.com/watch?v=IQVw-XCrntQ&t=1023s)

### RL-RATIO-4: Play ramp below the cost that starts your plan, and expensive draw above it
- **When:** Choosing the cost of the ramp and draw cards.
- **Do:** Name the mana that your plan needs to start, usually the cost of the commander. Ramp and the cards that prepare the plan must cost less. Draw can cost more.
- **Why:** Before that point you have a full hand and little mana, so ramp is worth the most. After it you have mana and few cards, so draw is.
- **Basis:** Judgement
- **Source:** [9:20](https://www.youtube.com/watch?v=IQVw-XCrntQ&t=560s), [10:15](https://www.youtube.com/watch?v=IQVw-XCrntQ&t=615s), [10:59](https://www.youtube.com/watch?v=IQVw-XCrntQ&t=659s), [17:51](https://www.youtube.com/watch?v=IQVw-XCrntQ&t=1071s), [19:18](https://www.youtube.com/watch?v=IQVw-XCrntQ&t=1158s)

### RL-RATIO-5: Compare all the spells of the deck with this second table
- **When:** Looking at the curve with the ramp and the draw included.
- **Do:** Use the row of your commander's cost. The row for 4 mana adds up to 61 cards, which is what 38 lands leave.
- **Why:** The curve says how much mana you need and when, and ramp and draw have to match it.
- **Limits:** The video only says that it comes from the one on the curve, two weeks before. That one has other numbers, for 39 cards (RL-CURVE-3). Use each table only for the cards that it counts.
- **Basis:** Judgement
- **Source:** [12:04](https://www.youtube.com/watch?v=IQVw-XCrntQ&t=724s), [18:16](https://www.youtube.com/watch?v=IQVw-XCrntQ&t=1096s), [18:28](https://www.youtube.com/watch?v=IQVw-XCrntQ&t=1108s)

| Commander | 1 mana | 2 | 3 | 4 | 5 | 6 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 mana | 9 | **17** | 17 | 12 | 5 | 2 |
| 3 mana | 9 | 18 | **13** | 14 | 5 | 2 |
| 4 mana | 6 | 20 | 19 | **10** | 4 | 2 |
| 5 mana | 4 | 16 | 20 | 12 | **6** | 2 |
| 6 mana | 2 | 14 | 20 | 15 | 5 | **3** |

### RL-RATIO-6: Measure ramp and draw in turns: one land and one card make a turn
- **When:** Comparing a ramp spell with a draw spell.
- **Do:** Count half a turn for each extra land and half for each extra card. Rampant Growth is worth half a turn. Skyshroud Claim, Divination and Explore are worth a whole one.
- **Why:** Each turn gives everybody one card and one land. It puts mana and cards in the same unit.
- **Limits:** It ignores what the spell costs, and when you cast it. It also counts the land of Explore even when you have no second land to play (see the last section).
- **Basis:** Definition
- **Source:** [2:35](https://www.youtube.com/watch?v=IQVw-XCrntQ&t=155s), [3:48](https://www.youtube.com/watch?v=IQVw-XCrntQ&t=228s), [4:13](https://www.youtube.com/watch?v=IQVw-XCrntQ&t=253s)

## Checks

**Does the split of RL-RATIO-2 hold?** The video argues it and does not calculate it, so we did, in [5.3_ramp_draw_split](../../tests/5.3_ramp_draw_split/README.md). The measure is the mana in play, with 38 lands and 24 places.

- **In games of 10 turns, yes.** For every commander from 2 to 8 mana, the author's split reaches at least 99.5% of the best result.
- **In games of 7 turns, no.** There, almost everything should be ramp. The author's split still keeps 94 to 99%.

**The voice and the screen disagree.** The voice gives 14 ramp and 10 draw to every commander from 5 to 8 mana. The scale at [20:40](https://www.youtube.com/watch?v=IQVw-XCrntQ&t=1240s) gives 16 and 8 from 7 on. We use the screen, because it is the summary and our model agrees with it.

**The table of RL-RATIO-5** does not have the same total in every row: from 59 to 62 cards. Only the row for 3 and the one for 4 mana leave exactly 38 lands.

**Already in the library.** *38 lands or more, 12 ramp and 12 draw* is RL-CUT-2 and RL-CUT-3. *Ramp that comes late is no better than a land* is RL-RAMP-5, and *cheap ramp, before the commander* is RL-RAMP-3. *Cut ramp with a cheap commander, and draw with an expensive one* is RL-CUT-6, which fits this scale.

**Left out.** The author's website, which does all this by itself.

## Applied to this project

*Plan success* and *success with cards left* are the two rates of the [optimization report](../../manuals/optimization-report.md).

| | The author | This deck | Recommended in the report |
| --- | ---: | ---: | ---: |
| Lands | 38 or more | 36 | 37 |
| Ramp | 12 | 15 | 11 |
| Draw (the Draw tag) | 12 | 15 | 14 |
| Ramp and draw | 24 | 30 | 25 |

- **The report goes in the author's direction** in the three groups, with a different method.
- **Is 11 or 12 ramp enough?** This video and our model say yes for long games, and that more is better if the games are decided around turn 7. The owner says that they are, on turn 6 or 7. Counting also what late ramp does with landfall, the best number is 12 or 13 ([5.2_landfall_ramp](../../tests/5.2_landfall_ramp/README.md)). In both cases the difference between 12 and 16 pieces is small: between 1 and 2% of the mana in play. The report takes ramp out for Bombs and a land, not for draw, so this alone does not close its question.
- **RL-RATIO-6 misleads in this deck.** By that count, Explore and Growth Spiral are worth twice as much as a Rampant Growth. In the report they are two of the three worst ramp pieces (appendix C), because they only put a land into play if you have a spare one in hand.
- **RL-RATIO-4 is met.** All the ramp costs 2 or less, below the 4 of Adrix and Nev, Twincasters.

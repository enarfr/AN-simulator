---
title: How To Build Your Landbase with MATH
author: Rebell Lily
channel: https://www.youtube.com/@RebellLily
url: https://www.youtube.com/watch?v=FIZ8Kerv3eA
published: 2025-01-02
duration: 11:16
read: 2026-12-23
deck: f23f7eaf
report: 9d4bd63a
topics: lands, tapped lands, flood
cards:
- Fountainport
- Generous Ent
- Littjara Mirrorlake
- Lórien Revealed
- Mosswort Bridge
- Myriad Landscape
- Tangled Florahedron
---

# How To Build Your Landbase with MATH

By Rebell Lily, published on YouTube on 2 January 2025: <https://www.youtube.com/watch?v=FIZ8Kerv3eA>. The rules are the author's, in our words. `Limits`, `Checks` and `Applied to this project` are ours.

## In short

Commander decks play too few lands. The ideal number would be 43, but hardly anybody wants that many, so play 40 and never fewer than 36. Cover the difference with cards that can find a land, and choose lands that do something else, so that drawing too many is not a problem.

**For this deck:** 40 is too many. In the simulator, 38 or 39 lands are the most that it takes before it floods as much as the report allows, and [revision 2](../../manuals/test-results.md#8-revision-2) of the deck has 39, but two of them are also spells. The rule on tapped lands is too generous here: three lands that enter tapped already cost 3.4 points of plan success.

## Rules

### RL-LAND-1: Choose the number of lands by how often you accept missing the fourth one
- **When:** Deciding how many lands to play, if the commander or the plan needs about 4 mana.
- **Do:** Take the number from the author's scale. It gives the chance of having four lands by turn 4: 70% with 36 lands, 75% with 38, 79% with 40 and 85% with 43.
- **Why:** Every land that you take out is paid for with more mulligans. Commanders cost about 3.5 mana on average, so the fourth land is a good measure for most decks.
- **Limits:** Without a mulligan the real chances are lower, and with the free one they are higher (see Checks). MS-LAND-2 has a table for commanders of 2 to 6 mana, without mulligans.
- **Basis:** Calculation, not checked: those figures are for 12 cards, and by turn 4 you have seen 11. With 11 they are 62%, 68%, 73% and 79%
- **Source:** [7:01](https://www.youtube.com/watch?v=FIZ8Kerv3eA&t=421s), [7:26](https://www.youtube.com/watch?v=FIZ8Kerv3eA&t=446s), [7:41](https://www.youtube.com/watch?v=FIZ8Kerv3eA&t=461s)

### RL-LAND-2: Start from 40 lands, and never go below 36
- **When:** Starting a deck, or checking one that often lacks mana.
- **Do:** Play 40. Treat 36 as the border that you do not cross, not as the normal number.
- **Why:** 17 lands of 40 cards is a proven proportion in Limited, and the same proportion gives 43 in 100. The 36 of the average deck on EDHREC is the proportion of an aggressive deck, and Commander decks are slower than that.
- **Limits:** It is the oldest of the author's numbers. Later ones are 36 (RL-RAMP-4) and 38 (RL-RATIO-1, RL-CUT-3). SS-LAND-1 also starts from about 38.
- **Basis:** Judgement: 43 comes from the proportion, and 40 is a round number that the author prefers
- **Source:** [2:31](https://www.youtube.com/watch?v=FIZ8Kerv3eA&t=151s), [3:27](https://www.youtube.com/watch?v=FIZ8Kerv3eA&t=207s), [7:49](https://www.youtube.com/watch?v=FIZ8Kerv3eA&t=469s)

### RL-LAND-3: Cover the lands you do not play with cards that find one
- **When:** The deck plays fewer than 43 lands.
- **Do:** Add a landcycler for each land that is missing: three with 40 lands, more with fewer. In green, ramp spells also work, and mana rocks in the other colours.
- **Why:** A landcycler is a land when you need one, and a spell when you have enough.
- **Basis:** Judgement
- **Source:** [8:20](https://www.youtube.com/watch?v=FIZ8Kerv3eA&t=500s), [8:37](https://www.youtube.com/watch?v=FIZ8Kerv3eA&t=517s)

### RL-LAND-4: Make almost half of the lands do something else
- **When:** The number of lands is decided and you are choosing which ones.
- **Do:** In the author's example, 18 of the 40 lands do more than make mana. At least 10 are double-faced cards with a spell on one side, 4 have cycling and 4 have an ability that uses spare mana, such as Fountainport. The other 22 are fetch lands, dual lands and basics.
- **Why:** With this many lands you will draw some that you do not need. These turn them into cards or into something to do.
- **Limits:** Most of them enter tapped (RL-LAND-5), and the colourless ones make colours harder (RL-COLOR-1). MS-LAND-4 hides only three, on top of 39 lands.
- **Basis:** Judgement
- **Source:** [8:46](https://www.youtube.com/watch?v=FIZ8Kerv3eA&t=526s), [9:09](https://www.youtube.com/watch?v=FIZ8Kerv3eA&t=549s), [9:44](https://www.youtube.com/watch?v=FIZ8Kerv3eA&t=584s), [10:32](https://www.youtube.com/watch?v=FIZ8Kerv3eA&t=632s)

### RL-LAND-5: Let at most a quarter of the lands enter tapped
- **When:** Choosing dual lands, lands with cycling and double-faced cards.
- **Do:** Play no more than 10 of them in 40 lands.
- **Why:** In Commander, spending all your mana on each of the first turns matters less than having enough lands later.
- **Limits:** It is a maximum, not a free allowance. A deck with a plan for turns 2, 3 and 4 pays for each one (see the last section). HX-LAND-2 plays two at most.
- **Basis:** Judgement
- **Source:** [9:26](https://www.youtube.com/watch?v=FIZ8Kerv3eA&t=566s), [9:35](https://www.youtube.com/watch?v=FIZ8Kerv3eA&t=575s)

## Checks

**The scale counts one card too many.** With 12 cards its figures are right. But by turn 4 you have seen 11: 7 in the hand and 4 draws. The author counts 11 in the video on card draw, three months later. The free mulligan, which the video leaves out, more than makes up for it: with 40 lands the chance is 88%. The complete table is in [3.2_land_count](../../tests/3.2_land_count/README.md).

**43 is a proportion for 100 cards.** With the 99 of a real deck it is 42.

**The cited source does not say 43.** The video says that Frank Karsten's updated formula still gives 43 lands. In [the article](https://www.tcgplayer.com/content/article/How-Many-Lands-Do-You-Need-in-Your-Deck-An-Updated-Analysis/cd1c1a24-d439-4a8e-b369-b936edb0b38a/), 43.35 is a step on the way, before taking away 1.35 for the free mulligan and the first draw. The final formula is 31.42 + 3.13 × mean mana value − 0.28 × cheap draw and ramp spells. For a mean of 3 it recommends 40 or 41, minus one for every three or four of those cheap spells. Karsten calls the Commander version a rough estimate, because it comes from 60-card decks.

**So the video and its source disagree about cutting lands.** The video says never to cut one for ramp or draw. Karsten does, at a slow rate. In our [test](../../tests/3.2_land_count/README.md), exchanging them one for one loses with draw and gains nothing with ramp, as the video says. Karsten's rate gains with ramp. With cheap draw it loses a little if the spell only draws a card, and gains a little if it also chooses it, as Preordain does. So he is right as well, as long as the spells are good.

**Already in the library**

- *Do not cut lands for ramp* is RL-RAMP-5 and RL-CUT-3. This video adds another reason: a mana rock is a land that you pay for, it takes your turn, and the opponents can destroy it ([5:26](https://www.youtube.com/watch?v=FIZ8Kerv3eA&t=326s)). It also says the same about draw spells ([4:46](https://www.youtube.com/watch?v=FIZ8Kerv3eA&t=286s)).
- *When to play mana rocks* is RL-RAMP-1 and RL-RATIO-2. Here they are for commanders that cost a lot or need many colours ([5:56](https://www.youtube.com/watch?v=FIZ8Kerv3eA&t=356s)).

## Applied to this project

*Plan success* and *success with cards left* are the two rates of the [optimization report](../../manuals/optimization-report.md).

| Rule | In this deck |
| --- | --- |
| RL-LAND-1 and 2 | It has 35 lands and Tangled Florahedron: at the border even if that card counts as a whole land. The report asks for 37. If the places come from Others, 38 or 39 are better still: plan success goes from 66.5 to 67.9 or 69.6, and success with cards left from 52.8 to 53.1 or 53.7. At 40 the games with three or more spare lands reach the report's limit. Revision 2 of the deck has 39, and two of them are also spells ([3.2_land_count](../../tests/3.2_land_count/README.md)) |
| RL-LAND-3 | It has no landcycler. Generous Ent and Lórien Revealed cost 1 mana to turn into a land, and they fit its colours. With 37 lands and both of them, you have four lands by turn 4 as often as with 39 (70%, instead of 65%), and you flood as with 37: 8 or more lands by turn 7 in 9% of games, instead of 12% |
| RL-LAND-4 | 5 of the 36 do something else, against almost half in the example: Fountainport, Littjara Mirrorlake, Mosswort Bridge, Myriad Landscape and Tangled Florahedron |
| RL-LAND-5 | Met: 4 always enter tapped, and three more do it sometimes. But three of the first four (Littjara Mirrorlake, Mosswort Bridge and Myriad Landscape) cost 3.4 points of plan success compared with basics ([3.1_color_sources](../../tests/3.1_color_sources/README.md)). The owner does not use their abilities, so they are the first lands to leave ([8.1_deck_changes](../../tests/8.1_deck_changes/README.md)) |

**What could be tested.** Landcyclers in the simulator, with the 1 mana that they cost. The figures above only count cards.

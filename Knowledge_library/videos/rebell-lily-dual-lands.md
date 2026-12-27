---
title: How Many Dual Lands Should You Run?
author: Rebell Lily
channel: https://www.youtube.com/@RebellLily
url: https://www.youtube.com/watch?v=OZej1qGSfYk
published: 2025-01-09
duration: 10:55
read: 2026-12-23
deck: f23f7eaf
report: 3fb3402e
topics: colours, dual lands, lands
cards:
- Dauthi Slayer
- Hammer of Bogardan
- Jeska, Thrice Reborn
- Kaalia, Zenith Seeker
- Kelsien, the Plague
- Nath of the Gilt-Leaf
- Ravenous Rats
- Tymna the Weaver
- Adrix and Nev, Twincasters
- Counterspell
- Exotic Orchard
- Invoke the Ancients
- Waterlogged Grove
- Misty Rainforest
- Willowrush Verge
- Barkchannel Pathway
- Turbulent Wilderness
- Sodden Verdure
- Botanical Sanctum
---

# How Many Dual Lands Should You Run?

By Rebell Lily, published on YouTube on 9 January 2025: <https://www.youtube.com/watch?v=OZej1qGSfYk>. The rules are the author's, in our words. `Limits`, `Checks` and `Applied to this project` are ours.

## In short

Do not share the lands evenly between the colours, or in proportion to the cards of each colour. Give more to the colours that you need early or several times in the same spell, starting with the commander. Frank Karsten's table gives the exact numbers. The quick way is to fill the deck with basics, compare percentages, draw test hands and then change basics for dual lands.

**For this deck:** the split of its basics is good, and the commander has sources to spare. Even so, colours take about 4 points of plan success, because the plan needs the right colour on three turns in a row. The title's question has an answer here: each dual land adds about 0.3 points up to 15 of them, but only if it always enters untapped, and few of the real ones do. Of the seven that we tried, four are worth it (see the last section).

## Rules

### RL-COLOR-1: Give more sources to the colours needed early or several times in one spell
- **When:** Sharing the lands between two or more colours.
- **Do:** Look at two things in each spell: how many symbols of the same colour it has, and on which turn you want to cast it. Dauthi Slayer needs more black sources than Ravenous Rats, because it has two symbols. It also needs more than Hammer of Bogardan needs of red, which has two as well but is cast later.
- **Why:** Every turn that passes is one more chance to draw the land that is missing.
- **Basis:** Calculation, checked: with 99 cards, two symbols on turn 2 need 30 sources and on turn 4 they need 26, and one symbol on turn 2 needs 19
- **Source:** [0:18](https://www.youtube.com/watch?v=OZej1qGSfYk&t=18s), [1:11](https://www.youtube.com/watch?v=OZej1qGSfYk&t=71s), [1:26](https://www.youtube.com/watch?v=OZej1qGSfYk&t=86s)

### RL-COLOR-2: Take the number of sources from Karsten's table
- **When:** You want to know whether a spell can be cast on its turn.
- **Do:** Look it up by its cost and its number of coloured symbols. For a gold card, look up each colour on its own and add one. These are the numbers for 99 cards:

  | Symbols of one colour | Costs 1 | 2 | 3 | 4 | 5 | 6 | 7 |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
  | One | 19 | 19 | 18 | 16 | 15 | 14 | |
  | Two | | 30 | 28 | 26 | 23 | 22 | 20 |
  | Three | | | 36 | 33 | 30 | 28 | 26 |

- **Why:** With that number of sources the colours are right on that turn at least 9 times out of 10.
- **Limits:** It assumes that you already have enough lands for the spell, and it looks at one spell at a time. Meeting it does not make a whole plan run smoothly (see the last section).
- **Basis:** Calculation, checked in [test_color_sources](../../tests/test_color_sources/README.md): all the numbers come out the same except two, which differ by one source (one symbol at 1 mana, and two at 4). The video quotes the numbers for 60 cards
- **Source:** [2:05](https://www.youtube.com/watch?v=OZej1qGSfYk&t=125s), [2:30](https://www.youtube.com/watch?v=OZej1qGSfYk&t=150s)

### RL-COLOR-3: Count each land for every colour it can make, and ramp as half
- **When:** Counting the sources of a deck.
- **Do:** A dual land or a fetch land is a whole source of each of its colours. A mana rock or a mana creature is half a source. A draw spell is only a fraction: the sources of that colour divided by the cards in the deck.
- **Why:** Rocks and creatures need mana before they make any.
- **Limits:** Karsten gives half only to mana creatures. Rocks, and spells that search for a land, count as three quarters.
- **Basis:** Calculation, not checked: these weights are Karsten's estimates
- **Source:** [3:15](https://www.youtube.com/watch?v=OZej1qGSfYk&t=195s), [7:30](https://www.youtube.com/watch?v=OZej1qGSfYk&t=450s)

### RL-COLOR-4: Set the numbers by the pattern of each turn, not card by card
- **When:** The deck has many different costs and you cannot satisfy them all.
- **Do:** Sort the spells by the turn on which you want to cast them, and look for what repeats. A deck with Nath of the Gilt-Leaf wants green on turn 1 for its elves, has easy costs on turn 2 and many spells with two black symbols on turn 3. Those are the turns to plan for.
- **Why:** A Commander deck has one copy of each card, but its packages repeat the same costs, and that is where its consistency comes from.
- **Basis:** Judgement
- **Source:** [4:36](https://www.youtube.com/watch?v=OZej1qGSfYk&t=276s), [4:59](https://www.youtube.com/watch?v=OZej1qGSfYk&t=299s), [5:22](https://www.youtube.com/watch?v=OZej1qGSfYk&t=322s)

### RL-COLOR-5: Decide the commander's colours by the turn on which you want it
- **When:** The commander has two or more colours.
- **Do:** Look up its cost for the turn when you need it. If making all its colours at once would take an impossible number of lands, settle for each colour and each pair: for Kaalia, Zenith Seeker on turn 3, 19 sources of each colour and 30 lands that make one of any two. A commander that can wait, like Kelsien, the Plague, needs less. With two commanders, favour the one that comes first: Tymna the Weaver before Jeska, Thrice Reborn.
- **Why:** It is the one card that you always have, so it is the one that you can plan for.
- **Limits:** With Karsten's table the pair is 29, not 30.
- **Basis:** Calculation, checked: 18 + 1 of each colour, 28 + 1 of each pair and 36 + 1 of all three
- **Source:** [5:44](https://www.youtube.com/watch?v=OZej1qGSfYk&t=344s), [6:10](https://www.youtube.com/watch?v=OZej1qGSfYk&t=370s), [6:41](https://www.youtube.com/watch?v=OZej1qGSfYk&t=401s), [7:07](https://www.youtube.com/watch?v=OZej1qGSfYk&t=427s)

### RL-COLOR-6: Adjust in this order: basics, test hands, dual lands
- **When:** Building the lands without doing any calculation, on Moxfield or a similar site.
- **Do:** Fill all the places with basics, in round numbers. Compare the percentage of lands that make each colour with the percentage of spells that need it, and lean towards the colour of the early spells. Draw a few hands. Then change basics for dual lands, one of each colour at a time, and look at the percentages again.
- **Why:** Even with basics alone you can see whether the split works. Dual lands improve it from there.
- **Limits:** The percentages do not see how many symbols a spell has, or when you cast it. The video does not say how many dual lands are enough, although its title asks it.
- **Basis:** Judgement
- **Source:** [7:53](https://www.youtube.com/watch?v=OZej1qGSfYk&t=473s), [8:34](https://www.youtube.com/watch?v=OZej1qGSfYk&t=514s), [9:15](https://www.youtube.com/watch?v=OZej1qGSfYk&t=555s), [9:31](https://www.youtube.com/watch?v=OZej1qGSfYk&t=571s), [9:57](https://www.youtube.com/watch?v=OZej1qGSfYk&t=597s)

## Checks

**Numbers.** The ones in the video match [Karsten's article](https://www.tcgplayer.com/content/article/How-Many-Sources-Do-You-Need-to-Consistently-Cast-Your-Spells-A-2022-Update/dc23a7d2-0a16-4c0b-ad36-586fcca03ad8/), except for two: the pair of RL-COLOR-5 and the value of mana rocks in RL-COLOR-3. The article has other weights that the video leaves out: three quarters for Exotic Orchard, and 0.8 for a double-faced card with a land on one side.

**What the table assumes.** Its Commander numbers are for a deck with 41 lands. What counts is the share of the lands, so with fewer lands you need fewer sources. We repeated the calculation with 36: one or two sources fewer for one symbol, and two or three fewer for two or three symbols.

**From the screen.** At [5:42](https://www.youtube.com/watch?v=OZej1qGSfYk&t=342s), the deck of RL-COLOR-4 ends up with 19 green and 28 black sources, as in the table. Most of the example cards are only on screen.

**Corrections to the captions.** They are automatic. The names of the commanders and of Dauthi Slayer were fixed from the slides.

## Applied to this project

*Plan success* is the rate of the [optimization report](../../manuals/optimization-report.md): the commander and a Bomb in play by turn 4. Its simulator counts the colours of the mana and the lands that enter tapped, and these tests are in [test_color_sources](../../tests/test_color_sources/README.md).

| Rule | In this deck |
| --- | --- |
| RL-COLOR-1 and 4 | Its plan needs green on turn 2 for the ramp, both colours on turn 3 for the commander, and whatever the Bomb asks for on turn 4, usually green |
| RL-COLOR-2 | With its 36 lands, only two cards lack sources: Counterspell on turn 2 (it needs 28 blue and there are 20) and Invoke the Ancients (32 green, and there are 29). Counterspell is not a real problem: turn 2 is for ramp, and by turn 4 it needs about 23 and there are 24 |
| RL-COLOR-5 | Adrix and Nev, Twincasters needs 16 of each colour. It has 29 green and 24 blue, counting the ramp |
| RL-COLOR-6 | 22 of the 35 lands make green and 20 make blue, with 9 that make both. 42 of the 64 spells need green and 24 need blue, so there is room to lean towards green: with 13 Forests and 8 Islands plan success is 64.7, and it is 64.4 with today's 11 and 10 |

**How many dual lands?** Plan success is 59.5 without any, 64.4 with today's 9, 66.0 with 15 and 66.7 with 21. With 30 and no basics it falls to 55.9, because the ramp has nothing to find. This only holds for ideal dual lands, which always enter untapped: six more that enter tapped lower it to 56.5.

**Which ones?** Waterlogged Grove, Misty Rainforest, Willowrush Verge and Barkchannel Pathway add 0.3 to 0.4 points each in place of an Island. Turbulent Wilderness, Sodden Verdure and Botanical Sanctum do little better than a basic. They depend on what is in play and often enter tapped on turn 3, when the commander needs the mana. The owner chose the first four. Three of them take the places of the lands that always enter tapped, and with all four the plan goes from 64.3 to 68.8.

**What it changes in the report.** Not the numbers of cards that it recommends, which are the same as when any land paid for anything. But it does change the ramp pieces to take out: Planar Genesis, Growth Spiral, Lotus Cobra and Explore. Rampant Growth and Farseek stay, because they find the colour that is missing.

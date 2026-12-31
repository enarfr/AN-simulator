---
title: Your Deck Keeps Breaking Without Glue Cards
author: Rebell Lily
channel: https://www.youtube.com/@RebellLily
url: https://www.youtube.com/watch?v=wU9uB1tXjCA
published: 2026-07-16
duration: 8:51
read: 2026-12-23
deck: f23f7eaf
report: 9d4bd63a
topics: mulligan, consistency, card selection
cards:
- Heraldic Banner
- Merfolk Looter
- Satyr Wayfinder
- Sheoldred, the Apocalypse
- Wall of Omens
- Growth Spiral
- Tangled Florahedron
---

# Your Deck Keeps Breaking Without Glue Cards

By Rebell Lily, published on YouTube on 16 July 2026: <https://www.youtube.com/watch?v=wU9uB1tXjCA>. The rules are the author's, in our words. `Limits`, `Checks` and `Applied to this project` are ours.

## In short

If one half of the deck wants to win early and the other half late, you will often draw a bit of each and be able to use neither. The remedy is not a more powerful card but *glue*: cheap cards that are good with any hand, because they find what is missing or serve both halves. To know which glue your deck needs, ask each bad hand which card would have saved it.

**For this deck:** we asked its bad hands, and the most common answer is a ramp piece. Cheap draw, the usual glue, also helps if it chooses the card, but lands and ramp help more.

## Rules

### RL-GLUE-1: Add cheap cards that are good with any hand
- **When:** The deck has two plans that are strong at different moments, and you often draw half of each.
- **Do:** Add one of these: a card that exchanges what you do not need for what you do, such as Merfolk Looter; one that leaves something in play and replaces itself, such as Wall of Omens or Satyr Wayfinder; or one that helps both halves, such as Heraldic Banner. The further apart the two plans are, the more you need.
- **Why:** They do not win games. They make your worst hands playable.
- **Limits:** They do not develop your board (RL-SCALE-2), and later in the game they are worse than draw that repeats (RL-DRAW-3). Their job is the first turns. HX-CORE-2 plays no cheap blue draw.
- **Basis:** Judgement
- **Source:** [2:39](https://www.youtube.com/watch?v=wU9uB1tXjCA&t=159s), [3:18](https://www.youtube.com/watch?v=wU9uB1tXjCA&t=198s), [5:08](https://www.youtube.com/watch?v=wU9uB1tXjCA&t=308s), [6:18](https://www.youtube.com/watch?v=wU9uB1tXjCA&t=378s), [7:40](https://www.youtube.com/watch?v=wU9uB1tXjCA&t=460s)

### RL-GLUE-2: Do not cover clunky hands with a powerful card
- **When:** You are about to add an expensive all-round card, such as Sheoldred, the Apocalypse, because the deck does not run well.
- **Do:** First make the two halves of the deck work together.
- **Why:** That card may win the game, but your hands are as bad as before, and the deck looks more and more like all the others.
- **Basis:** Judgement
- **Source:** [3:39](https://www.youtube.com/watch?v=wU9uB1tXjCA&t=219s), [3:57](https://www.youtube.com/watch?v=wU9uB1tXjCA&t=237s), [4:11](https://www.youtube.com/watch?v=wU9uB1tXjCA&t=251s)

### RL-GLUE-3: Ask each bad hand which card would have saved it
- **When:** The deck is nearly finished and you are polishing it.
- **Do:** Draw about ten opening hands. For each one that you would barely keep, name the one card that would have made its first turns work. The kind of card that comes up again and again is the one to add.
- **Why:** It is very hard to guess it in advance, and your own deck tells you.
- **Basis:** Judgement
- **Source:** [6:36](https://www.youtube.com/watch?v=wU9uB1tXjCA&t=396s), [6:44](https://www.youtube.com/watch?v=wU9uB1tXjCA&t=404s), [7:03](https://www.youtube.com/watch?v=wU9uB1tXjCA&t=423s)

### RL-GLUE-4: Start with eight, in place of cards of 4 and 5 mana
- **When:** You know which kind of glue the deck needs.
- **Do:** Exchange eight of the more expensive cards, around 4 and 5 mana, for eight cheaper ones. Play test hands, look at your mulligans and adjust.
- **Why:** Those are the first costs that fill up with cards.
- **Limits:** In this deck, cheap draw spells are not the best use of those eight places (see Checks).
- **Basis:** Judgement
- **Source:** [7:25](https://www.youtube.com/watch?v=wU9uB1tXjCA&t=445s), [7:40](https://www.youtube.com/watch?v=wU9uB1tXjCA&t=460s)

## Checks

**The video has no numbers,** so we tried its method on this deck, in [2.4_glue_cards](../../tests/2.4_glue_cards/README.md). Instead of ten hands we looked at all the possible ones that the mulligan of the report sends back.

| What would have saved the hand | Today's deck | Recommended deck |
| --- | ---: | ---: |
| A ramp piece | 44% | 57% |
| A land | 20% | 15% |
| A Bomb, or a Bomb or a land | 19% | 11% |
| Two changes | 17% | 16% |

**Does cheap draw work as glue?** A little, and more if it also chooses the card. Eight spells that only draw one, in place of the most expensive Others of the recommended deck, add 2.4 points of plan success and take 1.0 from success with cards left. Eight copies of Preordain would add 5.0 and 2.5, more than eight Bombs of 5 mana (3.9 and 2.3), although a real deck can only have one. Two lands, two ramp pieces and four Bombs in the same places add 8.6 and 2.6.

**It disagrees with two earlier videos only in appearance.** RL-DRAW-3 and RL-SCALE-2 say that cheap card selection gives little. They talk about the whole game, and this one about the first hand.

**Corrections to the captions.** They are automatic. Merfolk Looter, Satyr Wayfinder and the rest were fixed from the screen.

## Applied to this project

*Plan success* and *success with cards left* are the two rates of the [optimization report](../../manuals/optimization-report.md).

- **RL-GLUE-1.** This deck does not have two opposite plans, but it does have two halves: ramp that is only good early, and Bombs that are only good later. Its five cheap draw spells already do the job of glue between them.
- **RL-GLUE-3.** The glue that it asks for is a ramp piece that is still useful later, such as Tangled Florahedron (a land when you do not need ramp) or Growth Spiral (draws a card). It is not a reason to add ramp without more: the mulligan rule asks for one in almost every hand, so it is natural that it is what is missing. How much ramp to play is still open.
- **RL-GLUE-4.** Exchanging cards and testing is what the report does with the simulator, with a million hands instead of ten.

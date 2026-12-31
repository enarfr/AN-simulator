# Knowledge library

Rules for building and playing the deck, taken from videos by other people. Each file in `videos/` covers one video: its rules, how far they were checked, and what they mean for this project. The author and a link to the exact minute are always given.

## How to use it

1. Find the topic in the first table and open the rules it points to.
2. Look at `When` and `Limits` to see whether the rule applies, and at "Where the rules disagree" below. Look at `Basis` to see how solid it is. A checked calculation weighs more than a judgement.
3. Before proposing a change in the deck, read "The owner's answers".
4. When a rule supports a decision, cite its identifier (for example, `RL-RAMP-5`).

These rules are general advice. When one disagrees with the simulator, find out what each of them measures before choosing.

## Rules by topic

| Topic | Rules |
| --- | --- |
| How many cards of each function | [RL-CUT-2, 3 and 7](videos/rebell-lily-cutting-cards.md), [RL-RATIO-1 and 2](videos/rebell-lily-ramp-draw-ratio.md), [RL-REMOVAL-2](videos/rebell-lily-how-much-removal.md), [RL-DRAW-6](videos/rebell-lily-card-draw.md) |
| How many lands, and which | [RL-LAND-1 to 5](videos/rebell-lily-how-many-lands.md), [RL-RAMP-4 and 5](videos/rebell-lily-how-much-ramp.md), [RL-CUT-3](videos/rebell-lily-cutting-cards.md) |
| Colours and dual lands | [RL-COLOR-1 to 6](videos/rebell-lily-dual-lands.md) |
| How much ramp, and how much draw | [RL-RATIO-1 to 3](videos/rebell-lily-ramp-draw-ratio.md), [RL-RAMP-4, 5 and 9](videos/rebell-lily-how-much-ramp.md), [RL-CUT-6](videos/rebell-lily-cutting-cards.md), [RL-DRAW-6](videos/rebell-lily-card-draw.md) |
| Which ramp to play | [RL-RAMP-1 to 3, 6 to 8 and 10 to 12](videos/rebell-lily-how-much-ramp.md), [RL-RATIO-4 and 6](videos/rebell-lily-ramp-draw-ratio.md) |
| Which draw to play | [RL-DRAW-1 to 5](videos/rebell-lily-card-draw.md), [RL-RATIO-4 and 6](videos/rebell-lily-ramp-draw-ratio.md), [RL-GLUE-1](videos/rebell-lily-glue-cards.md) |
| Mana curve | [RL-CURVE-1 to 5](videos/rebell-lily-mana-curve.md), [RL-RATIO-5](videos/rebell-lily-ramp-draw-ratio.md), [RL-CUT-4 and 9](videos/rebell-lily-cutting-cards.md) |
| How much interaction, and which | [RL-REMOVAL-1 to 5](videos/rebell-lily-how-much-removal.md), [RL-COUNTER-2, 3, 5 and 11](videos/rebell-lily-how-many-counterspells.md), [RL-CUT-5](videos/rebell-lily-cutting-cards.md) |
| Which counterspells to play | [RL-COUNTER-6 to 10](videos/rebell-lily-how-many-counterspells.md) |
| Themes, and cards with several jobs | [RL-OVERLAP-1 to 5](videos/rebell-lily-overlap-cards.md), [RL-SCALE-1](videos/rebell-lily-escalation.md), [RL-CUT-9](videos/rebell-lily-cutting-cards.md) |
| What to cut, and in which order | [RL-CUT-1 and 4 to 10](videos/rebell-lily-cutting-cards.md) |
| The deck does not run well: what to repair | [RL-RATIO-3](videos/rebell-lily-ramp-draw-ratio.md), [RL-GLUE-1 to 4](videos/rebell-lily-glue-cards.md), [RL-DRAW-1](videos/rebell-lily-card-draw.md) |
| During the game: what to stop, and when | [RL-COUNTER-1 and 4](videos/rebell-lily-how-many-counterspells.md), [RL-SCALE-2 to 4](videos/rebell-lily-escalation.md) |

## Where the rules disagree

All the rules are by the same author, so most of these are changes of mind or different ways of counting. "What to use" is for this deck.

| Question | What they say | What to use |
| --- | --- | --- |
| How many lands | RL-LAND-2: 40. RL-RAMP-4: 36. RL-RATIO-1 and RL-CUT-3, the latest: 38 | 38 or 39, and [revision 2](../manuals/test-results.md#8-revision-2) of the deck has 39. Each land adds about a point of plan success if it takes the place of an Other, but from 39 on fewer games have cards left. Two of the 39 are also spells, so they do not empty the hand ([test](../tests/3.2_land_count/README.md)). In the place of a Bomb of 4 mana, the last land gives the plan 0.1 points more, and 1.0 fewer with cards left ([test](../tests/8.1_deck_changes/README.md)) |
| May a land leave for ramp or draw? | RL-RAMP-5 and RL-CUT-3: never. Frank Karsten, their source: one for every three or four cheap spells | Not one for one: in the [test](../tests/3.2_land_count/README.md) it loses with both. Karsten's exchange loses between 0.5 and 0.8 points with spells that only draw a card. It gains between 0.4 and 1.1 with others like Preordain, that also choose it, and 2 or 3 with ramp, because most of the places come from Others |
| How many lands may enter tapped | RL-LAND-5: up to a quarter. Our [test](../tests/3.1_color_sources/README.md): each one costs about 1.1 points of plan success | As few as possible. Each one has to earn its place with what else it does. The three that always enter tapped do not: their owner never uses their abilities |
| How many answers | RL-REMOVAL-2: 12 to 18. RL-COUNTER-2: about 12. RL-CUT-5: 8 to 12, and the first thing to cut | 12, which is where cutting stops paying ([test](../tests/7.1_templates/README.md)). The deck has 15, 4 of them also Bombs. In revision 2 two of them leave, the removal for a single creature, and the two that come in are also lands. So it still has 15, and the two new ones help the plan as lands |
| Will somebody else stop the threats? | RL-SCALE-4: at a casual table, do not count on it. The owner of this deck: the others do | At these tables, count on it. It is the reason why about 12 answers are enough |
| More counterspells or fewer answers | RL-COUNTER-3: up to 8 counterspells. RL-CUT-5: cut answers first | Both fit: add counterspells in place of removal or of other Others, not of Bombs ([test](../tests/7.2_interaction_swaps/README.md)) |
| How much draw | RL-DRAW-6: at least 8. RL-CUT-2: 12. RL-RATIO-2: from 8 to 16 | They count different things. 12 in all with a 4-mana commander, and 8 of them should draw more than once |
| Is cheap draw good? | RL-DRAW-3 and RL-SCALE-2: it adds little. RL-GLUE-1: it saves bad hands | Both are true, at different moments: cheap draw is for the first turns, and engines for a long game. In this deck, the five cheap spells add 4.4 points of plan success ([test](../tests/4.3_one_mana_draw/README.md)), but ramp saves more hands than draw ([test](../tests/2.4_glue_cards/README.md)) |
| Cards with two jobs | RL-CUT-9, RL-COUNTER-10 and RL-REMOVAL-4: prefer them. RL-OVERLAP-1: do not count them twice | Prefer them, and count each as one and a half ([test](../tests/7.3_overlap_cards/README.md)). The best ones do both jobs with the same play |
| Which curve to follow | RL-CURVE-3 and RL-RATIO-5 give two different tables for the same commander | Each one for the cards that it counts. Neither is a reason to cut: this deck's curve does better than both ([test](../tests/6.3_mana_curve/README.md)) |

## How the numbers have changed

The author's template for a commander of 4 mana, by date. The latest row is the one to use.

| Date | Lands | Ramp | Draw | Answers | Theme | From |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| January 2025 | 40 | | | | | RL-LAND-2 |
| April 2025 | 40 | | 8 | | | RL-DRAW-6 |
| May 2025 | 38 | 10 | 12 | 18 | 21 | RL-REMOVAL-2 |
| July 2025 | 36 | 12 | 12 | 18 | 21 | RL-RAMP-4 |
| March and April 2026 | 38 | 12 | 12 | 10 to 12 | 25 | RL-RATIO-1, RL-OVERLAP-2 |
| October 2026 | 38 | 12 | 12 | 8 to 12 | 24 | RL-CUT-2 |
| December 2026 | | | | about 12 | | RL-COUNTER-2 |
| *This deck today* | 36 | 15 | 15 | 15 | 17 Bombs | |
| *Recommended in the [report](../manuals/optimization-report.md)* | 37 | 11 | 14 | 15 | 20 Bombs | |
| *[Revision 2](../manuals/revision-2-changes.md), the list of the owner* | 38 | 13 | 14 | 15 | 23 Bombs | |

In the last three rows some cards count twice. [7.1_templates](../tests/7.1_templates/README.md) plays each version with this deck. From July 2025 on, each one works better than the one before.

## Tests

What the videos say, tried on this deck, in the order of a game. Each folder has the program, the results and an explanation. [Tests and results](../manuals/test-results.md) puts them together, with the ones that do not come from a video.

| Question | Answer | Test |
| --- | --- | --- |
| What do the bad hands lack? | A ramp piece, in about half of them | [2.4_glue_cards](../tests/2.4_glue_cards/README.md) |
| What do colours and tapped lands cost? Which dual lands are worth it? | 8 points of plan success. Of the eight dual lands that we tried, four are better than a basic, by 0.3 to 0.4 points each: Waterlogged Grove, Misty Rainforest, Willowrush Verge and Barkchannel Pathway | [3.1_color_sources](../tests/3.1_color_sources/README.md) |
| How many lands? | 38 or 39, two or three more than today, if they replace Others | [3.2_land_count](../tests/3.2_land_count/README.md) |
| Which draw card is the best one on turn 1? | Ponder. Portent and Serum Visions instead of Brainstorm and Opt add 0.5 points | [4.1_draw_ranking](../tests/4.1_draw_ranking/README.md) |
| What do the five cheap draw spells give? | 4.4 points of plan success. Five lands or five Bombs would give more | [4.3_one_mana_draw](../tests/4.3_one_mana_draw/README.md) |
| Which ramp pieces are the best? | After Sol Ring, Wild Growth, Utopia Sprawl, Search for Tomorrow, Nature's Lore and Three Visits, if the ones that need another land in hand and the mana rocks are left out. Explore and Growth Spiral give half of what Rampant Growth gives, or less | [5.1_ramp_ranking](../tests/5.1_ramp_ranking/README.md) |
| What is a late ramp piece worth, if it triggers landfall? | It does it one time in eight. Counting it, 12 or 13 pieces are the best number, and with 14 it hardly changes | [5.2_landfall_ramp](../tests/5.2_landfall_ramp/README.md) |
| 24 places: how much ramp and how much draw? | 12 and 12 if the games are long. More ramp if they end around turn 7 | [5.3_ramp_draw_split](../tests/5.3_ramp_draw_split/README.md) |
| Do the expensive cards arrive in time? | By turn 7, those of 6 mana in 76% of the games in which you draw them, those of 7 in 52% and those of 8 in 29% | [6.2_expensive_cards](../tests/6.2_expensive_cards/README.md) |
| Is the curve wrong? | No. It has many expensive cards, and that is not a fault | [6.3_mana_curve](../tests/6.3_mana_curve/README.md) |
| What does each template give? How many answers? | Each version is better than the one before, except the one of July 2025. 12 answers | [7.1_templates](../tests/7.1_templates/README.md) |
| What if answers leave, or become counterspells? | Each one that leaves gives 0.6 or 0.7 points if it becomes a Bomb, and about 1.5 if it becomes a land or a ramp piece. Counterspells in place of Others cost nothing | [7.2_interaction_swaps](../tests/7.2_interaction_swaps/README.md) |
| How much is a card with two jobs worth? | Almost two cards if there are few of them, and one and a half if there are many | [7.3_overlap_cards](../tests/7.3_overlap_cards/README.md) |
| Which cards should change, with the owner's answers? | 17, in the list that the owner has decided: revision 2. With them and the new mulligan rule, plan success goes from 63.1 to 84.8 | [8.1_deck_changes](../tests/8.1_deck_changes/README.md) |
| How many Forests, and how many Islands? | 12 and 8, of the 20 basics. Between 10 and 16 Forests the plan hardly moves. It gains more if a hand of seven cards also needs a land that makes green | [8.3_basic_lands](../tests/8.3_basic_lands/README.md) |

## The owner's answers

The videos left six doubts that only the owner of the deck could settle. These are the answers, of 23, 24, 27, 30 and 31 December 2026. The points are of plan success, measured step by step in [8.1_deck_changes](../tests/8.1_deck_changes/README.md).

| Question | Answer | What it changes |
| --- | --- | --- |
| On which turn are the games decided? | On turn 6 or 7 | There is no time for nine cards of 6 or more mana: on turn 6, 44% of the games have one stuck in hand ([test](../tests/6.2_expensive_cards/README.md)). RL-COUNTER-3 asks for 8 counterspells, and the deck has 7 |
| Which expensive cards are untouchable? | First, seven of the nine. With revision 2, five: Craterhoof Behemoth, Somberwald Beastmaster, Season of Weaving, Koma, Cosmos Serpent and Ezuri's Predation | Gruff Triplets, Rampaging Baloths and Avenger of Zendikar become Bombs of 4 mana, and Hornet Queen becomes one of 5, Springleaf Parade: +5.2 |
| How much removal do the tables demand? | The other players also stop threats | About 12 answers are enough. Kenrith's Transformation and Rapid Hybridization become two answers that are also lands, Bridgeworks Battle and Sink into Stupor: +2.2 |
| What is a spare ramp piece worth late in the game? | Ramp is there to bring lands, because of landfall. That is why there are no mana rocks. It never costs more than 2 mana, and the pieces that need another land in hand should leave. The ones of 1 mana have to bring something else, because creatures die in a board wipe | 12 or 13 pieces fit best ([test](../tests/5.2_landfall_ramp/README.md)). Explore, Growth Spiral, Planar Genesis and Lotus Cobra leave, and Wild Growth, Birds of Paradise and two Bombs of 4 mana come in: +6.3 ([test](../tests/5.1_ramp_ranking/README.md)) |
| Are the abilities of Littjara Mirrorlake, Mosswort Bridge and Myriad Landscape used? | Rarely. Mosswort Bridge was used a lot in the past, but the owner now prefers a Forest | The three leave |
| Would more untapped dual lands be welcome? | Yes: Willowrush Verge, Waterlogged Grove and Barkchannel Pathway in those three places, and Misty Rainforest as one land more, instead of Up the Beanstalk | +4.3 with the first three, and +1.3 with the last one |

Nine more things to remember when choosing cards:

- For the new Bombs, the owner prefers the best ones. Landfall is an extra.
- Ezuri's Predation is a board wipe that leaves this deck ahead, because the commander doubles its tokens and only one of each two fights. Season of Weaving and Craterhoof Behemoth finish the game, and Somberwald Beastmaster makes blocking a bad idea.
- Koma, Cosmos Serpent also finishes the game. With the commander in play there are eight of its 3/3 by the owner's next turn, and it protects itself.
- Twitching Doll stays, because it is ramp that also makes tokens. The owner doubted that three landfall cards were enough to prefer ramp that brings a land late in the game, and in revision 2 there is only one.
- Ilysian Caryatid and Fanatic of Rhonas stay. In many games there has been a creature with power 4, and their extra mana has made the difference. The simulator does not count it.
- What is hard for this deck is to attack with haste, because it is not in its colours. Concordant Crossroads gives it, and the owner is considering Crashing Drawbridge.
- Elder Gargaroth and the cards with myriad have no impact when they enter, only when they attack, so they put much less pressure than their numbers say.
- Sicarian Infiltrator stays, although other Bombs cost less. It draws cards, and that matters later in the game.
- The value of Brainstorm is to find an answer at instant speed, in the middle or at the end of the game. The simulator does not measure it: in the [ranking](../tests/4.1_draw_ranking/README.md), it is only 21st because of what it does on turn 1.

**The list.** On 30 December 2026 the owner decided [revision 2](../manuals/test-results.md#8-revision-2) of the deck, card by card. It has 17 other cards and the new mulligan rule, and each card has its reason there. On 31 December, Overlord of the Hauntwoods and one more Forest took the places of two Islands.

**Still for the owner to decide:** whether a hand of seven cards also needs a land that makes green, and two more questions. They are in [From revision 1 to revision 2](../manuals/revision-2-changes.md#the-next-decisions), which is updated each time that revision 2 changes.

## Videos

| Video | Author | Published | Rules |
| --- | --- | --- | --- |
| [How To Build Your Landbase with MATH](https://www.youtube.com/watch?v=FIZ8Kerv3eA) | [Rebell Lily](https://www.youtube.com/@RebellLily) | 2 January 2025 | [RL-LAND-1 to 5](videos/rebell-lily-how-many-lands.md) |
| [How Many Dual Lands Should You Run?](https://www.youtube.com/watch?v=OZej1qGSfYk) | [Rebell Lily](https://www.youtube.com/@RebellLily) | 9 January 2025 | [RL-COLOR-1 to 6](videos/rebell-lily-dual-lands.md) |
| [Which Card Draw Spells Are Actually Good?](https://www.youtube.com/watch?v=TK35fgkHbEQ) | [Rebell Lily](https://www.youtube.com/@RebellLily) | 10 April 2025 | [RL-DRAW-1 to 6](videos/rebell-lily-card-draw.md) |
| [Why Commander Isn't About Value—It's About Escalation](https://www.youtube.com/watch?v=gzFKhwSer8o) | [Rebell Lily](https://www.youtube.com/@RebellLily) | 24 April 2025 | [RL-SCALE-1 to 4](videos/rebell-lily-escalation.md) |
| [How Much Removal Do You Need in Commander?](https://www.youtube.com/watch?v=e2KYdKjcXm0) | [Rebell Lily](https://www.youtube.com/@RebellLily) | 8 May 2025 | [RL-REMOVAL-1 to 5](videos/rebell-lily-how-much-removal.md) |
| [How Much Ramp Should You Play?](https://www.youtube.com/watch?v=N5MIB7TAwtw) | [Rebell Lily](https://www.youtube.com/@RebellLily) | 31 July 2025 | [RL-RAMP-1 to 12](videos/rebell-lily-how-much-ramp.md) |
| [Why Your Commander is Breaking Your Mana Curve](https://www.youtube.com/watch?v=n-lkO7rysVE) | [Rebell Lily](https://www.youtube.com/@RebellLily) | 12 March 2026 | [RL-CURVE-1 to 5](videos/rebell-lily-mana-curve.md) |
| [The Math Behind Your Ramp and Card Draw Ratio](https://www.youtube.com/watch?v=IQVw-XCrntQ) | [Rebell Lily](https://www.youtube.com/@RebellLily) | 26 March 2026 | [RL-RATIO-1 to 6](videos/rebell-lily-ramp-draw-ratio.md) |
| [Why Overlap Cards Are Killing Your Deck](https://www.youtube.com/watch?v=-AIaqN4N100) | [Rebell Lily](https://www.youtube.com/@RebellLily) | 4 April 2026 | [RL-OVERLAP-1 to 5](videos/rebell-lily-overlap-cards.md) |
| [Your Deck Keeps Breaking Without Glue Cards](https://www.youtube.com/watch?v=wU9uB1tXjCA) | [Rebell Lily](https://www.youtube.com/@RebellLily) | 16 July 2026 | [RL-GLUE-1 to 4](videos/rebell-lily-glue-cards.md) |
| [Forbidden Trick To Cutting Cards in Your Commander Deck](https://www.youtube.com/watch?v=IBdPiZOu9LI) | [Rebell Lily](https://www.youtube.com/@RebellLily) | 15 October 2026 | [RL-CUT-1 to 10](videos/rebell-lily-cutting-cards.md) |
| [How Many Counterspells Should You Actually Play?](https://www.youtube.com/watch?v=xkF17re51kI) | [Rebell Lily](https://www.youtube.com/@RebellLily) | 3 December 2026 | [RL-COUNTER-1 to 11](videos/rebell-lily-how-many-counterspells.md) |

## Adding videos

In Claude Code, use the project's skill with one or more addresses:

```text
/video-to-rules https://www.youtube.com/watch?v=... https://www.youtube.com/watch?v=...
```

Each video gets its own file. The skill also relates the new rules to the ones above, and tests what matters for the deck.

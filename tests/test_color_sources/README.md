# How many dual lands, and what do colours cost?

**Question.** A video asks in its title how many dual lands to run, and gives a method but no number (RL-COLOR-6). Another one allows a quarter of the lands to enter tapped (RL-LAND-5). The report's simulator ignores both things: any land pays for anything, and at once. What changes when they count? And which dual lands are worth it, among the ones that exist?

**Test.** `colors.py` plays the first four turns with the rules of `lib/optimization.py` and adds the coloured mana of every spell, the lands that enter tapped, and the colours that each ramp piece really makes. It was checked in two ways:

- Without colours or tapped lands it gives the same rates as the report's simulator: 71.7 and 54.2, against 71.8 and 54.2.
- Karsten's table of sources, which the video uses, comes out again: 17 of its 19 numbers are the same, and the other two differ by one source.

The deck is today's, with the mulligan recommended in the report. The error is about 0.1 points.

**Result**

| Today's deck | Plan success | With cards left | Commander on turn 3 |
| --- | ---: | ---: | ---: |
| As in the report: no colours, no tapped lands | 71.7 | 54.2 | 86.2 |
| Only tapped lands | 67.8 | 51.4 | 83.1 |
| Only colours | 67.3 | 50.9 | 82.0 |
| **Both, as in a real game** | **63.4** | **48.0** | **78.9** |

| Changes in the lands, with both | Plan success | With cards left |
| --- | ---: | ---: |
| No dual lands: basics instead of the 9 | 58.8 | 44.3 |
| 6 dual lands | 63.6 | 48.1 |
| **9 dual lands (today)** | **63.4** | **48.0** |
| 12 dual lands, the new ones untapped | 64.3 | 48.6 |
| 15 dual lands, the new ones untapped | 65.2 | 49.3 |
| 21 dual lands, the new ones untapped | 66.0 | 50.0 |
| 30 dual lands, the new ones untapped | 66.0 | 50.1 |
| 15 dual lands, the new ones **tapped** | 55.2 | 41.8 |
| Basics instead of Littjara Mirrorlake, Mosswort Bridge and Myriad Landscape | 67.2 | 50.9 |
| The same, and 15 dual lands | 68.9 | 52.2 |
| 13 Forests and 8 Islands, instead of 11 and 10 | 63.8 | 48.4 |
| 9 Forests and 12 Islands | 62.6 | 47.2 |

The new dual lands of that table are ideal ones: they always enter untapped and make both colours from the first turn. Most of the real ones do not. Here each one takes the place of an Island, in a deck that already has basics instead of the three lands that always enter tapped:

| Dual land | Plan success | With cards left | What it does |
| --- | ---: | ---: | --- |
| None: basics instead of those three | 67.2 | 50.9 | |
| An ideal one | +0.4 | +0.4 | |
| Waterlogged Grove, or Misty Rainforest | +0.4 | +0.4 | They enter untapped. Misty Rainforest finds Breeding Pool |
| Willowrush Verge | +0.4 | +0.3 | It makes green once there is a basic in play |
| Barkchannel Pathway | +0.4 | +0.3 | You choose its colour when you play it |
| Turbulent Wilderness | +0.1 | +0.2 | It depends on what the opponents have |
| Sodden Verdure | −0.1 | 0.0 | It needs two basics to enter untapped |
| Botanical Sanctum | −0.2 | −0.1 | It enters tapped from the fourth land on, and with ramp that is turn 3 |

| The same deck, with several of them | Plan success | With cards left |
| --- | ---: | ---: |
| Willowrush Verge, Waterlogged Grove and Barkchannel Pathway instead of the three that enter tapped | 68.0 | 51.5 |
| **The same, and Misty Rainforest instead of an Island** | **68.3** | **51.8** |
| Four ideal dual lands in those places | 68.4 | 51.8 |

Which ramp piece costs the least? Each one leaves, and a Bomb of 5 mana comes in. The deck has those four lands:

| Piece that leaves | Plan success | With cards left |
| --- | ---: | ---: |
| Growth Spiral | +0.7 | +1.2 |
| Explore | +0.5 | +1.1 |
| Planar Genesis | +0.1 | +1.0 |
| Fanatic of Rhonas | 0.0 | +0.9 |
| Any other spell or creature of 2 mana | −0.1 | +0.7 or +0.8 |
| Tangled Florahedron | −0.9 | −0.5 |
| Sol Ring | −2.4 | −0.3 |

Two more results:

- **Mulligan.** If the hands of 7 cards also need a land that makes green, plan success goes up to 64.2, and success with cards left stays at 48.0.
- **Recommended deck.** With both effects it gives 64.3 and 50.4, still better than today's. Which ramp leaves matters now: without Fanatic of Rhonas and Planar Genesis, instead of Rampant Growth and Farseek, it gives 65.0 and 51.0.

Karsten's table is for 41 lands, and with fewer lands fewer sources are enough. Repeating his calculation with the 36 of this deck, only two cards lack sources:

| Card | In the table | With 36 lands | The deck has |
| --- | ---: | ---: | ---: |
| Counterspell, on turn 2 | 30 blue | 28 | 19.8 |
| Invoke the Ancients, on turn 5 | 36 green | 32 | 29.1 |

The commander needs 16 of each colour and has 29.1 and 24.2. The complete list is in `cards.csv`.

**Conclusion**

- **The real rates are about 8 points lower than the report's.** The comparison between decks holds: the recommended one is still better.
- **Tapped lands matter as much as colours.** The three lands that always enter tapped cost 3.7 points between them. A dual land that enters tapped is much worse than a basic, so the "quarter of the lands" of RL-LAND-5 is too many for a deck that uses all its mana on turns 2, 3 and 4.
- **An ideal dual land adds about 0.3 points, up to 15 of them. Of the real ones, few do.** Of the seven that we tried, four are better than a basic: Waterlogged Grove, Misty Rainforest, Willowrush Verge and Barkchannel Pathway. With them the deck has 13, and it is hard to go further. Among the ones that it already plays, Exotic Orchard, Vineglimmer Snarl and Dreamroot Cascade (the three replaced in the row of 6) give no more than a basic.
- **By plan success alone, the first ramp to leave is Growth Spiral and Explore.** The rates count a spare one as nothing, although it draws a card and puts a land into play.
- **Meeting Karsten's table is not enough.** The commander has sources to spare, and colours still cost 4.4 points, because the plan needs green on turn 2, both colours on turn 3 and the Bomb's on turn 4.

**Limits.** It does not see what the lands with abilities do later in the game. Exotic Orchard makes both colours in three of every four games, and Myriad Landscape is never activated, because it would take the mana of a whole turn. The generic cards of the recommended deck are Forests and Bombs with one green mana.

Run it with `/home/enarf/miniforge3/envs/AN-simulator/bin/python tests/test_color_sources/run.py` (three minutes; add a number from `1` to `5` to run only that part, in a minute or less).

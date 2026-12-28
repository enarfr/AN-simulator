# Test 3.1. How many dual lands, and what do colours cost?

*Step 3, the lands. It decides the change. The whole study is in [Tests and results](../../manuals/test-results.md#31-what-do-colours-and-tapped-lands-cost), and all the tests are in [their index](../README.md).*

**Question.** A video asks in its title how many dual lands to run, and gives a method but no number (RL-COLOR-6). Another one allows a quarter of the lands to enter tapped (RL-LAND-5). What do colours and tapped lands cost this deck? And which dual lands are worth it, among the ones that exist?

**Test.** The simulator (`lib/optimization.py`) pays for every spell with its coloured mana, and a land that enters tapped gives none until the next turn. The rules are in `lib/mana.py`. They were checked in three ways:

- `check.py` repeats 6,000 games with its own table of the cards, written by hand, the plain rules of Magic and three decisions of the owner: when an X spell costs 4 mana, when Vineglimmer Snarl shows a card, and that as much blue mana as possible stays untapped. It finds no illegal play, and no spell left in hand that could be paid. It also tries almost a million payments against every way of tapping the lands, and all of them agree.
- Without colours, tapped lands and the text of the draw spells, the simulator plays the same games as before it had them, one by one. There are only two differences: an error corrected on 26 December (from turn 4 on, a scry sent away the Bombs), and Gitaxian Probe, which may now wait on turn 1.
- Karsten's table of sources, which the video uses, comes out again: 17 of its 19 numbers are the same, and the other two differ by one source.

The deck is today's, with the mulligan recommended in the [report](../../manuals/optimization-report.md). Each version plays the first million of its games, and the error is about 0.1 points.

**Result**

| Today's deck | Plan success | With cards left | Commander on turn 3 |
| --- | ---: | ---: | ---: |
| No colours, no tapped lands | 72.8 | 55.9 | 86.5 |
| Only tapped lands | 68.3 | 52.4 | 83.4 |
| Only colours | 68.9 | 53.1 | 82.9 |
| **Both, as in a real game** | **64.4** | **49.2** | **79.6** |

| Changes in the lands, with both | Plan success | With cards left |
| --- | ---: | ---: |
| No dual lands: basics instead of the 9 | 59.5 | 45.4 |
| 6 dual lands | 64.2 | 49.1 |
| **9 dual lands (today)** | **64.4** | **49.2** |
| 12 dual lands, the new ones untapped | 65.2 | 49.9 |
| 15 dual lands, the new ones untapped | 66.0 | 50.5 |
| 21 dual lands, the new ones untapped | 66.7 | 51.1 |
| 30 dual lands, the new ones untapped, and no basics | 55.9 | 42.8 |
| 15 dual lands, the new ones **tapped** | 56.5 | 42.9 |
| Basics instead of Littjara Mirrorlake, Mosswort Bridge and Myriad Landscape | 67.8 | 52.1 |
| The same, and 15 dual lands | 69.4 | 53.4 |
| 13 Forests and 8 Islands, instead of 11 and 10 | 64.7 | 49.5 |
| 9 Forests and 12 Islands | 63.6 | 48.6 |

With 30 dual lands the plan gets worse because the ramp has nothing to find: Rampant Growth and Sakura-Tribe Elder look for basics.

The new dual lands of that table are ideal ones: they always enter untapped and make both colours from the first turn. Most of the real ones do not. Here each one takes the place of an Island, in a deck that already has basics instead of the three lands that always enter tapped:

| Dual land | Plan success | With cards left | What it does |
| --- | ---: | ---: | --- |
| None: basics instead of those three | 67.8 | 52.1 | |
| Waterlogged Grove | +0.4 | +0.3 | It makes both colours and always enters untapped |
| Misty Rainforest | +0.3 | +0.3 | It finds Breeding Pool, or a basic of the colour that is missing |
| Willowrush Verge | +0.4 | +0.3 | It makes green once there is a Forest or an Island in play |
| Barkchannel Pathway | +0.4 | +0.3 | You choose its colour when you play it |
| Botanical Sanctum | +0.2 | +0.1 | It enters tapped from the fourth land on, and with ramp that is turn 3 |
| Turbulent Wilderness | 0.0 | +0.1 | It depends on what the opponents have |
| Sodden Verdure | 0.0 | 0.0 | It needs two basics to enter untapped |
| Simic Guildgate | −0.5 | −0.4 | It always enters tapped |

| The same deck, with several of them | Plan success | With cards left |
| --- | ---: | ---: |
| Willowrush Verge, Waterlogged Grove and Barkchannel Pathway instead of the three that enter tapped | 68.6 | 52.7 |
| **The same, and Misty Rainforest instead of an Island** | **68.9** | **53.0** |
| Waterlogged Grove in those four places | 68.9 | 53.0 |

Which ramp piece costs the least? Each one leaves, and a Bomb of 5 mana comes in. The deck has those four lands:

| Piece that leaves | Plan success | With cards left | Why |
| --- | ---: | ---: | --- |
| Planar Genesis | +0.8 | +1.4 | It needs both colours on turn 2, and its land enters tapped |
| Growth Spiral | +0.5 | +1.1 | It needs both colours, and another land in hand |
| Explore | +0.4 | +1.0 | It needs another land in hand |
| Lotus Cobra | +0.2 | +1.1 | It gives nothing in a turn without a land |
| Fanatic of Rhonas | −0.1 | +0.7 | It only makes green |
| Any other spell or creature of 2 mana | −0.2 to −0.5 | +0.5 to +0.6 | |
| Tangled Florahedron | −1.0 | −0.6 | It is also a land |
| Sol Ring | −2.6 | −0.5 | |

Two more results:

- **Mulligan.** If the hands of 7 cards also need a land that makes green, plan success goes from 64.4 to 65.1, and success with cards left from 49.2 to 49.4. Asking for both colours is no better: 64.8 and 48.2.
- **Recommended deck.** It gives 66.4 and 52.8, still better than today's. Which ramp leaves matters: with Explore, Growth Spiral, Rampant Growth and Farseek out, as the report said when any land paid for anything, it would give 64.8 and 51.3.

Karsten's table is for 41 lands, and with fewer lands fewer sources are enough. Repeating his calculation with the 36 of this deck, only two cards lack sources:

| Card | In the table | With 36 lands | The deck has |
| --- | ---: | ---: | ---: |
| Counterspell, on turn 2 | 30 blue | 28 | 19.8 |
| Invoke the Ancients, on turn 5 | 36 green | 32 | 29.1 |

The commander needs 16 of each colour and has 29.1 and 24.2. The complete list is in `cards.csv`.

**Conclusion**

- **Colours and tapped lands take about 8 points of plan success.** The comparison between decks holds: the recommended one is still better.
- **Tapped lands matter as much as colours.** The three lands that always enter tapped cost 3.4 points between them. A dual land that enters tapped is much worse than a basic, so the "quarter of the lands" of RL-LAND-5 is too many for a deck that uses all its mana on turns 2, 3 and 4.
- **An ideal dual land adds about 0.3 points, up to 15 of them. Of the real ones, few do.** Of the eight that we tried, four are clearly better than a basic: Waterlogged Grove, Misty Rainforest, Willowrush Verge and Barkchannel Pathway. With them the deck has 13, and it is hard to go further. Among the ones that it already plays, Exotic Orchard, Vineglimmer Snarl and Dreamroot Cascade (the three replaced in the row of 6) give hardly more than a basic.
- **The first ramp to leave is Planar Genesis, Growth Spiral, Explore and Lotus Cobra.** The rates count a spare one as nothing, although Explore and Growth Spiral draw a card and put a land into play, and Lotus Cobra pays for more with landfall.
- **Meeting Karsten's table is not enough.** The commander has sources to spare, and colours still cost about 4 points, because the plan needs green on turn 2, both colours on turn 3 and the Bomb's on turn 4.

**Limits.** It does not see what the lands with abilities do later in the game, and Myriad Landscape is never activated, because it would take the mana of a whole turn. What the text of the cards leaves open is decided in `lib/mana.py`: a table of four, Breeding Pool always untapped, Exotic Orchard with each colour in 7 of 8 games, and opponents with eight lands from turn 4 on. The generic cards of the recommended deck are Forests and Bombs with one green mana.

Run it with `python tests/3.1_color_sources/run.py` (about a minute and a half; add a number from `1` to `5` to run only that part). `check.py` takes less than a minute. `colors.py` is the first version of these rules, from before they were in the simulator, and no test uses it any more. It does not have the three decisions of the owner: for it, an X spell always costs 5.

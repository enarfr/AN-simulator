# What changes in the deck with the owner's answers?

**Question.** The videos left six doubts that only the owner of the deck could settle. The answers are in the [library](../../Knowledge_library/README.md). Which changes follow from them and from the rules, and what does each one give?

**Test.** Today's deck changes one step at a time, and every version plays the 2 million games of the [report](../../manuals/optimization-report.md), with the colours of the mana, the lands that enter tapped and the text of the draw spells. *Plan success* is the commander and a Bomb in play by turn 4. *With cards left* also asks for 3 or more useful cards in hand. The games are decided on turn 6 or 7, so there are two more columns: the plan by turn 5, and a second Bomb by turn 6. The error is less than 0.1 points.

**Result**

| Step | Plan success | With cards left | Plan by turn 5 | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: | ---: |
| Today's deck, with its mulligan | 63.1 | 45.6 | 82.3 | 58.7 |
| 1. The mulligan of the [report](../../manuals/optimization-report.md) | 64.3 | 49.2 | 85.2 | 64.1 |
| 2. Four lands that enter untapped | 68.8 | 53.0 | 87.1 | 66.0 |
| 3. Koma, Cosmos Serpent and Gruff Triplets become 2 Bombs of 4 mana | 72.5 | 55.9 | 89.7 | 72.7 |
| 4. Fertile Ground and Ilysian Caryatid become a Bomb of 4 and a Forest | 72.7 | 57.1 | 89.8 | 74.6 |
| **5. Kenrith's Transformation and Rapid Hybridization become 2 Bombs of 4** | **75.0** | **58.9** | **91.4** | **79.5** |

The deck keeps the two limits of the report: 3.3% of games with 3 or more spare lands on turn 4 (at most 5.3), and 6.56 cards in the opening hand (at least 6.4).

These are the ten changes:

| Leaves | Comes in | Reason |
| --- | --- | --- |
| Littjara Mirrorlake | Willowrush Verge | It enters tapped, and its ability is never used |
| Mosswort Bridge | Waterlogged Grove | The same |
| Myriad Landscape | Barkchannel Pathway | The same |
| Island | Misty Rainforest | It finds Breeding Pool, which makes both colours, and triggers landfall twice |
| Koma, Cosmos Serpent | Applied Geometry | It costs 7, and it is not one of the untouchable cards |
| Gruff Triplets | Biowaste Blob | It costs 6, and it is not one of them either |
| Fertile Ground | Garruk Wildspeaker | Ramp that does not bring a land |
| Ilysian Caryatid | Forest | The same. There are 37 lands, counting Tangled Florahedron |
| Kenrith's Transformation | Rite of Replication | An answer for a single creature. The other players also stop threats, and RL-CUT-5 cuts this kind first |
| Rapid Hybridization | Irenicus's Vile Duplication | The same. There are 13 answers left, with the seven counterspells and the two board wipes |

The simulator only knows what a Bomb costs, so these five are a suggestion. All of them cost 4 mana:

| Bomb | With Adrix and Nev, Twincasters in play | Decks with this commander that play it | Price |
| --- | --- | ---: | ---: |
| Applied Geometry | Two 6/6 that copy one of your permanents. If it is a land, landfall triggers twice | 15% | 0.18 € |
| Biowaste Blob | It copies itself in each of your upkeeps, and so do its copies: 1, 3, 9, 27. Each one gives +1/+1 to all of them | 28% | 0.48 € |
| Garruk Wildspeaker | Two 3/3, or two untapped lands. After untapping the lands, on the next turn he can finish the game: +3/+3 and trample for the whole board | Not on the list | 2.46 € |
| Rite of Replication | Two copies of any creature on the table, or ten for 9 mana | 66% | 0.23 € |
| Irenicus's Vile Duplication | Two flying copies of the commander that are not legendary. With all three, one token becomes eight | 40% | 9.30 € |

Applied Geometry and Rite of Replication cannot copy the commander, because the copies would be legendary too. If one of the five does not fit, Relm's Sketching (0.27 €) does the same as Rite of Replication for 4 mana, and also copies lands. The four lands cost about 40 €, and Misty Rainforest is 28 of them.

What happens if something is done differently:

| The deck of step 5, but... | Plan success | With cards left | Plan by turn 5 | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: | ---: |
| the five Bombs cost 5 mana | 71.8 | 55.7 | 89.7 | 77.3 |
| Explore and Growth Spiral leave, and Fertile Ground and Ilysian Caryatid stay | 76.6 | 59.9 | 92.5 | 80.5 |
| Planar Genesis and Lotus Cobra leave, and Fertile Ground and Ilysian Caryatid stay | 76.9 | 60.6 | 92.5 | 80.8 |
| 15 ramp pieces: without the third Bomb and the Forest | 75.1 | 58.0 | 91.4 | 78.1 |
| 12 ramp pieces: Fanatic of Rhonas becomes a Bomb of 4 | 74.3 | 59.3 | 91.3 | 80.7 |
| 11 ramp pieces: Rampant Growth too | 73.1 | 59.0 | 90.9 | 81.5 |
| 36 lands: a sixth Bomb instead of the Forest | 74.4 | 59.3 | 91.1 | 80.5 |
| 38 lands: a second Forest instead of the fifth Bomb | 75.3 | 58.2 | 91.4 | 78.3 |
| Rampaging Baloths becomes a Bomb of 4 too | 75.9 | 59.6 | 92.0 | 81.7 |
| with the old mulligan | 76.4 | 55.6 | 89.6 | 75.0 |
| 6 cards are only kept with a ramp piece | 76.2 | 58.7 | 90.7 | 78.6 |
| 7 cards also need a land that makes green | 75.2 | 58.8 | 91.7 | 79.8 |

**Conclusion**

- **Plan success goes from 63.1 to 75.0, and success with cards left from 45.6 to 58.9.** The lands and the two expensive threats give two thirds of the first gain.
- **What matters most in a new Bomb is that it costs 4.** If the five cost 5, plan success loses 3.2 points.
- **Planar Genesis and Lotus Cobra are better cuts than Fertile Ground and Ilysian Caryatid, if only the plan counts:** 2.0 points more of plan success and 1.7 with cards left. The first one needs both colours on turn 2, and the second one a new land. The proposal keeps them because of landfall: Planar Genesis can bring a land, and Lotus Cobra gives mana for each one.
- **Keeping Explore and Growth Spiral has a price too:** 1.6 points of plan success and 1.0 with cards left. In exchange, a spare one still draws a card and puts a land into play. If that counts as a useful card, keeping them is better: 61.3 against 59.9.
- **From 13 to 11 ramp pieces, plan success falls and success with cards left hardly moves.** Which number to play is still the owner's decision.
- **From 36 to 38 lands the two rates move in opposite directions,** and by little: each one more gives up to 0.5 points of plan success and takes up to 0.7 with cards left. The 37 are a middle point.
- **The mulligan can ask for a little more.** Always asking for ramp with 6 cards gives 1.3 points of plan success, in exchange for slightly worse turns 5 and 6. Asking also for a land that makes green with 7 cards gives 0.3, and improves those two turns.
- **Step 5 has a cost that the simulator does not see.** The chance of an answer in hand by turn 5 goes from 87.8% to 83.5%.

**Limits.** There are no opponents: nobody counters a Bomb or removes the commander. All the Bombs of 4 are worth the same here, although Rite of Replication needs a creature worth copying and Biowaste Blob does nothing until the next turn. The prices are from Scryfall and the percentages from EDHREC, on 23 and 24 December 2026.

`data/decklist.txt` has not changed. Run the test with `python tests/test_deck_changes/run.py` (about a minute; add `1`, `2`, `3` or `4` to run only that part).

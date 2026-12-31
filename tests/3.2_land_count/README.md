# Test 3.2. How many lands?

*Step 3, the lands. It decides the number of lands, and the new ones come in at steps 7 and 8. The whole study is in [Tests and results](../../manuals/test-results.md#32-how-many-lands), and all the tests are in [their index](../README.md).*

**Question.** Since January 2025 the same author has started from 40, 36 and 38 lands (RL-LAND-2, RL-RAMP-4, RL-CUT-3), always saying not to cut any for ramp or draw. Frank Karsten, whom the videos cite, does subtract lands for cheap ramp and draw. Which number fits this deck?

**Test.** Five parts: the exact chance of four lands by turn 4, Karsten's formula applied to this deck, the plan of the report with 36 to 43 lands, lands exchanged for ramp or cheap draw, and the deck of the study with 36 to 42 lands. The last part is in the program of [Test 8.1](../8.1_deck_changes/README.md), which has the deck of each step. *Plan success* and *success with cards left* are the two rates of the [report](../../manuals/optimization-report.md).

**Result**

1. The video counts 12 cards by turn 4, but they are 11. With a free mulligan, which the video leaves out, the real chances are better than its own:

   | Four lands by turn 4 | 36 | 37 | 38 | 40 | 43 |
   | --- | ---: | ---: | ---: | ---: | ---: |
   | The video (12 cards) | 70.3% | 72.9% | 75.4% | 79.9% | 85.7% |
   | 11 cards | 62.1% | 64.9% | 67.6% | 72.6% | 79.3% |
   | 11 cards and a free mulligan | 80.7% | 82.7% | 84.5% | 87.7% | 91.5% |

2. Karsten's formula (31.42 + 3.13 × mean mana value − 0.28 × cheap ramp and draw) asks for 35.8 lands in today's deck, which has 35.4, and for 37.4 in the recommended one, which has 36.4. Tangled Florahedron counts as 0.38 of a land. That is with the mana values as printed, where X is 0. With the 5 mana for which the owner casts the four X spells, it asks for 36.5 and 38.2.

3. The recommended deck, with more lands in place of Others:

   | Lands | Plan success | With cards left | Second Bomb | 3 or more spare lands |
   | ---: | ---: | ---: | ---: | ---: |
   | 36 | 64.6 | 52.0 | 70.2 | 3.0 |
   | 37 (recommended) | 66.5 | 52.8 | 71.6 | 3.5 |
   | 38 | 67.9 | 53.1 | 72.7 | 4.0 |
   | 39 | 69.6 | 53.7 | 74.0 | 4.6 |
   | 40 | 70.9 | 53.7 | 74.9 | 5.3 |
   | 41 | 72.4 | 53.9 | 76.0 | 6.1 |
   | 43 | 74.9 | 53.4 | 77.9 | 7.9 |

4. Exchanges, with everything else equal:
   - One land for one cheap draw spell loses 1.5 points of plan success. Three for three lose 4.4. If the spell also chooses the card, as Preordain does, one for one loses 1.0.
   - Karsten's exchange is one land for three or four cheap spells, with the other places taken from Others:

     | One land and some Others become... | Plan success | With cards left |
     | --- | ---: | ---: |
     | *Nothing changes* | 66.5 | 52.8 |
     | 3 spells that only draw a card | 65.7 | 51.8 |
     | 4 spells that only draw a card | 66.0 | 51.7 |
     | 3 copies of Preordain | 66.9 | 53.3 |
     | 4 copies of Preordain | 67.6 | 53.7 |
     | 3 ramp pieces | 68.6 | 52.9 |
     | 4 ramp pieces | 69.6 | 52.8 |

   - With 48 lands and ramp pieces in total, the best split is 37 and 11 (66.5 and 52.8, in the grid of the report). With 38 and 10 it is almost the same (66.3 and 52.5), with 36 and 12 it loses a point (65.5 and 52.2), and it is clearly worse at both ends: 61.0 with 33/15 and 62.3 with 41/7.

5. The right number depends on the ramp and on the Bombs, and the study changes both. This is the deck that its step 6 leaves, with Forests in place of Others, in 2 million games for each row:

   | Lands | Plan success | With cards left | Commander on turn 3 | Second Bomb | 3 or more spare lands |
   | ---: | ---: | ---: | ---: | ---: | ---: |
   | 36, as after step 6 | 81.3 | 63.6 | 86.6 | 81.0 | 2.9 |
   | 37 | 82.6 | 63.6 | 87.7 | 82.0 | 3.4 |
   | 38 | 83.9 | 63.4 | 88.7 | 82.8 | 4.0 |
   | 39 | 85.0 | 63.0 | 89.5 | 83.6 | 4.6 |
   | 40 | 86.0 | 62.4 | 90.3 | 84.3 | 5.3 |
   | 41 | 87.0 | 61.6 | 91.0 | 84.9 | 6.1 |
   | 42 | 87.8 | 60.7 | 91.7 | 85.5 | 6.9 |

   Parts 3 and 5 use different decks and different mulligan rules, so their percentages cannot be compared with each other.

**Conclusion**

- **The deck should have 38 or 39 lands, two or three more than today,** if they replace Others. In the deck of the study, each land adds about a point of plan success. Up to 38, success with cards left hardly changes, and from 39 on it falls.
- **Revision 2 has 39, and two of them are also spells:** Sink into Stupor and Bridgeworks Battle. So 66.1% of its games have cards left, more than with any number of plain lands. The owner accepted 38 on 30 December 2026, and then decided this list. The last land can be looked at again: with a Bomb of 4 mana in the place of an Island, the plan loses 0.1 points, and success with cards left gains 1.0 ([Test 8.1](../8.1_deck_changes/README.md)).
- **In the recommended deck of the report, 38 or 39 lands are a good number too.** Success with cards left hardly changes between 39 and 41, and the 40 of RL-LAND-2 already reaches the report's limit of 5.3% of games with 3 or more spare lands.
- **"Do not cut lands for draw" is right one for one.** It loses between 1.0 and 1.5 points of plan success: a land also brings the colours, and a draw spell needs them.
- **Karsten's slower exchange depends on the spell.** With spells that only draw a card it loses between 0.5 and 0.8 points, and 1 point of success with cards left. With copies of Preordain, which stand for spells that also choose the card, it gains between 0.4 and 1.1. The gain comes from the Others that leave, not from the land.
- **"Do not cut lands for ramp" is right one for one too.** From 37 lands down, each land that becomes a ramp piece loses about a point, and more below 35. Karsten's exchange does gain here, 2 or 3 points of plan success, because it brings two or three more ramp pieces in place of Others. Success with cards left stays the same.

**Limits.** Each land added here takes the place of an Other, and the simulator does not know what an Other is worth. All the lands that come in or leave are basics, Forests and Islands in turns. Which land it is matters more than one land more or less (see [3.1_color_sources](../3.1_color_sources/README.md)).

Run it with `python tests/3.2_land_count/run.py` (15 seconds), and the last part with `python tests/8.1_deck_changes/run.py lands` (three minutes).

# Earlier versions of the tests

The first six tests, and a pilot. Their questions are now in other tests, with today's simulator, so nothing in the study comes from this folder. It is kept because it has the first answers and how they were found.

## Tests 1 to 6

These notebooks use the first simulator (`lib/simulation.py`), which only knows the type of each card. Any land pays for anything, no land enters tapped, every Bomb costs 5 mana, and a draw spell only draws a card. They only measure plan success: the commander and a Bomb in play by turn 4. With it, today's deck does the plan in about 61% of the games, and in 63.1% with today's simulator.

| Test | Question | What it said | Now |
| --- | --- | --- | --- |
| 1 | With up to two mulligans, which cards go to the bottom first? | Others, then ramp, draw cards, Bombs and lands: 58.2% | [2.2_bottom_order](../2.2_bottom_order/README.md) |
| 2 | How many mulligans are worth taking? | Up to five. The plan goes from 42.3% without any to 60.9% | [1.1_mulligan_count](../1.1_mulligan_count/README.md) |
| 3 | Does the best order change with the number of mulligans? | No. The order of Test 1 is always the best one | [2.2_bottom_order](../2.2_bottom_order/README.md) |
| 4 | What does one more card of each type add? | A land 2.0 points, a Bomb 1.4, and a ramp piece or a draw card 0.5 | [1.2_one_more_card](../1.2_one_more_card/README.md) |
| 5 | What should every hand have? | Two lands and a ramp piece. With a Bomb too, the plan works in 64.0%, but the hands are smaller | [2.3_keep_rule](../2.3_keep_rule/README.md) |
| 6 | Which one-mana cards that scry or surveil help most? | Eye of Jace, with 1.2 points, Elven Farsight and Serum Visions | [4.2_scry_cards](../4.2_scry_cards/README.md) |

They still work: open them with `jupyter lab`, from the main folder of the repository. Each one writes its results and figures here.

## The pilot of new categories

[new_categories](new_categories/README.md) tried four kinds of card that the deck does not have: spell-lands, landcyclers, tutors and protection. [Test 8.2](../8.2_new_categories/README.md) repeats the spell-lands with today's simulator. The other three were clearly worse, and they have not been repeated.

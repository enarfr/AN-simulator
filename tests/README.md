# Tests

All the tests of the deck, in the order of a game. The number of a test is its step and its place in it. Each step starts with the deck of the one before, changes it, and leaves it for the next one. [Tests and results](../manuals/test-results.md) tells the whole study with its figures, and each folder has the details of its test.

*Plan* is how often the commander and a Bomb are in play by turn 4. *With cards left* also asks for three or more useful cards in hand. Both are the ones of the deck after the step. Step 8 is [revision 2](../manuals/test-results.md#8-revision-2), the list that the owner decided on 30 December 2026. The next two rows are that list with the changes of 31 December, and the same one with the mulligan rule that the owner chose that day. The last row is the list as it is now, with that rule and the two counterspells of 1 January 2027. [From revision 1 to revision 2](../manuals/revision-2-changes.md) has those changes. Tests 7.4 and 7.5 use that rule too. The other tests and the manuals use the one before it.

| Step | Plan | With cards left | Tests that decide | Tests that support |
| --- | ---: | ---: | --- | --- |
| 1. The starting point | 63.1 | 45.6 | [1.1 Mulligans, and what is missing](1.1_mulligan_count/README.md) · [1.2 One more card of each type](1.2_one_more_card/README.md) | [2.1 The best numbers of each type](2.1_deck_optimization/README.md) |
| 2. The opening hand | 64.9 | 48.9 | [2.1 The hands that leave cards](2.1_deck_optimization/README.md) | [2.2 What goes to the bottom first](2.2_bottom_order/README.md) · [2.3 The same rule for every hand](2.3_keep_rule/README.md) · [2.4 What the bad hands lack](2.4_glue_cards/README.md) |
| 3. The lands | 69.2 | 52.4 | [3.1 Colours and tapped lands](3.1_color_sources/README.md) · [3.2 How many lands](3.2_land_count/README.md) | |
| 4. Turn 1: the draw cards | 69.7 | 52.9 | [4.1 Ranking of draw cards](4.1_draw_ranking/README.md) | [4.2 Cards that only scry](4.2_scry_cards/README.md) · [4.3 What the five of the deck add](4.3_one_mana_draw/README.md) |
| 5. Turn 2: the ramp | 76.0 | 59.6 | [5.1 Ranking of ramp pieces](5.1_ramp_ranking/README.md) · [5.2 Landfall, and how many pieces](5.2_landfall_ramp/README.md) | [5.3 Ramp or draw](5.3_ramp_draw_split/README.md) · [5.4 Ramp that makes creatures](5.4_ramp_second_function/README.md) |
| 6. Turn 4: the Bombs | 81.3 | 63.6 | [6.1 Ranking of Bombs](6.1_bomb_ranking/README.md) · [6.2 Expensive cards](6.2_expensive_cards/README.md) | [6.3 The curve](6.3_mana_curve/README.md) |
| 7. Turns 5 to 7: the answers | 83.5 | 66.1 | [7.1 How many answers](7.1_templates/README.md) | [7.2 What takes their places](7.2_interaction_swaps/README.md) · [7.3 Cards with two jobs](7.3_overlap_cards/README.md) · [7.4 Ranking of counterspells](7.4_counterspell_ranking/README.md) · [7.5 How much the deck draws](7.5_card_draw/README.md) |
| 8. Revision 2 of the deck | 84.8 | 66.1 | [8.1 One more card of each type](8.1_deck_changes/README.md) · [8.2 Spells that are also lands](8.2_new_categories/README.md) | |
| 8. Revision 2, 31 December | 84.5 | 67.0 | [8.3 Forests and Islands](8.3_basic_lands/README.md) | |
| 8. The same, with the new mulligan rule | 87.0 | 67.1 | [8.4 Which hands to keep](8.4_mulligan_rule/README.md) | |
| 8. Revision 2, as it is now | 86.0 | 66.9 | [7.4 Ranking of counterspells](7.4_counterspell_ranking/README.md) | |

There are two more folders. [run_time](run_time/README.md) measures how fast the simulator is, and checks that its games do not change. [earlier_versions](earlier_versions/README.md) has the first tests, which used a simpler simulator.

## Run a test

From the main folder of the repository, with the environment of the [README](../README.md):

```bash
python tests/3.2_land_count/run.py
```

Each program writes its results next to it. Test 2.1 is a notebook. Some tests share code: 5.1 plays the games of the steps (`pieces.py`), 8.1 has the changes of each step, which 8.3 and 8.4 also use, and 5.2 plays until turn 8 (`late_game.py`). The mulligan rule of the last two rows is in 8.4 (`mulligan.py`), and 7.4 and 7.5 play with it.

## Add a test

1. Look for the step where its answer could change something. That is the first number.
2. Take the next free place in that step, and a short name for the question: `4.4_card_name`.
3. Leave in the folder the program, its results and a `README.md` with the question, the test, the result, the conclusion and the limits.
4. Add it to the table above, and to its step in [Tests and results](../manuals/test-results.md). If it changes the deck, the steps after it have to be played again with `tests/8.1_deck_changes/run.py`. If only some cards of revision 2 change, they go to [From revision 1 to revision 2](../manuals/revision-2-changes.md), to `data/revision-2.txt`, and to `SINCE` and the parts `revisions` and `decisions` of that program. When the whole list changes, the documents of the one before are kept in [revisions](../revisions/README.md) first.

## The names until 28 December 2026

The tests used to have a name without a number, and the first ones were notebooks called Test 1 to Test 7.

| Before | Now |
| --- | --- |
| Test 1 and Test 3 | [2.2_bottom_order](2.2_bottom_order/README.md), repeated with today's simulator |
| Test 2 | [1.1_mulligan_count](1.1_mulligan_count/README.md), repeated |
| Test 4 | [1.2_one_more_card](1.2_one_more_card/README.md), repeated |
| Test 5 | [2.3_keep_rule](2.3_keep_rule/README.md), repeated |
| Test 6 | [4.2_scry_cards](4.2_scry_cards/README.md), repeated |
| Test 7, in the main folder and in `data/` | [2.1_deck_optimization](2.1_deck_optimization/README.md) |
| `test_glue_cards` | [2.4_glue_cards](2.4_glue_cards/README.md) |
| `test_color_sources` | [3.1_color_sources](3.1_color_sources/README.md) |
| `test_land_count` | [3.2_land_count](3.2_land_count/README.md) |
| `test_draw_ranking` | [4.1_draw_ranking](4.1_draw_ranking/README.md) |
| `test_one_mana_draw` | [4.3_one_mana_draw](4.3_one_mana_draw/README.md) |
| `test_ramp_ranking` | [5.1_ramp_ranking](5.1_ramp_ranking/README.md) |
| `test_landfall_ramp` | [5.2_landfall_ramp](5.2_landfall_ramp/README.md) |
| `test_ramp_draw_split` | [5.3_ramp_draw_split](5.3_ramp_draw_split/README.md) |
| `test_bomb_ranking` | [6.1_bomb_ranking](6.1_bomb_ranking/README.md) |
| `test_expensive_cards` | [6.2_expensive_cards](6.2_expensive_cards/README.md) |
| `test_mana_curve` | [6.3_mana_curve](6.3_mana_curve/README.md) |
| `test_templates` | [7.1_templates](7.1_templates/README.md) |
| `test_interaction_swaps` | [7.2_interaction_swaps](7.2_interaction_swaps/README.md) |
| `test_overlap_cards` | [7.3_overlap_cards](7.3_overlap_cards/README.md) |
| `test_deck_changes` | [8.1_deck_changes](8.1_deck_changes/README.md), with the 17 changes of revision 2 |
| `test_new_categories` | [8.2_new_categories](8.2_new_categories/README.md), with today's simulator |
| `test_run_time` | [run_time](run_time/README.md) |

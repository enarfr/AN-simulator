# Testing what a video says

## When to write a test

`scripts/odds.py` is enough for a probability of drawing cards. Write a test when a claim would change a decision about this deck, and neither the library nor the report answers it. Also when two rules disagree and a calculation can tell which one fits this deck. Do not test preferences.

## Where it goes

Everything about a test goes in `tests/<step>.<place>_<reason>/`, at the root of the repository: the scripts, the results and a `README.md`. The step is the part of the game that it is about, and the place is the next free one: `tests/README.md` has the eight steps and how to add a test. The entries that use it link to that folder. If a test on the same subject exists, extend it.

```markdown
# Test <step>.<place>. <The question, in a few words>

*<Its step. Whether it decides it or supports it, and a link to `manuals/test-results.md` and to the index.>*

**Question.** <What the video says, with the rule, and what is in doubt.>
**Test.** <How it was measured, and what each number means.>
**Result.** <A table with the numbers that matter.>
**Conclusion.** <The answer, and what it changes for the rule and for the deck.>
**Limits.** <What the test does not see.>

Run it with `...` (<time>).
```

The conclusion is about the rule. Whether the deck changes is the user's decision.

## How to do it well

- **Compare like with like.** Same games, same number of cards and the same measure in every row. Before writing that two sources disagree, check that they count the same thing.
- **Check the test first.** Reproduce a number that is already known: the report's, or one from the source that the video cites. If it does not come out, the rest is worth nothing.
- **Say how precise it is.** With 2 million games, the plan rates have an error of about 0.03 points. Do not comment on differences smaller than that.
- **Count the time.** A million games of one deck take about a second. The simulator already uses every processor, so run one simulation after another.

## The project's simulator

It needs the environment's Python: `/home/enarf/miniforge3/envs/AN-simulator/bin/python`. This runs the recommended deck and mulligan of the report, with any change in its cards:

```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.optimization import B, D, L, O, R, real_deck, rule_policy, simulate, summary

SEVEN = [{"L": 2, "R": 1, "B": 1}, {"L": 3, "Lmax": 4, "R": 1, "Rmax": 1}]
RULE = rule_policy((SEVEN, SEVEN, [{"L": 2, "R": 1}, {"L": 3, "B": 1}], [{"L": 2}, {"L": 1, "R": 1}], {}),
                   n_mulligans=4, priority=(R, L, O, D, B), hold={"L": 3, "R": 1, "B": 1})
CUT, ADD = ["Planar Genesis", "Growth Spiral", "Lotus Cobra", "Explore"], ["B", "B", "B", "L"]   # 37 lands, 11 ramp, 20 Bombs

# Three more changes: an Island becomes a dual land, Negate a Bomb of 4 mana with one green, and Mana Leak a ramp piece
deck = real_deck(CUT + ["Island", "Negate", "Mana Leak"], ADD + ["Waterlogged Grove", ("B", 4, "G"), "R"], real_costs=True)
result = summary(simulate(deck, RULE, n_sim=2_000_000))
print(result["T4"], result["T4g3"])     # plan success, success with cards left
```

Without changes it gives 66.4 and 52.8, the report's rates. The cards that come in can be a type (a new Bomb costs 5 mana, and new lands are a Forest, an Island, a Forest...), a type with its mana, or the name of a card of the deck or of `data/candidates.txt`. For any other card, add its name there and run `python -m lib.cards`: it prints which colours each land makes and how it enters, to check that it has understood the text.

Every spell is paid with the lands and the ramp in play, with its colours, and a land that enters tapped gives nothing until the next turn. What the simulator does not see: opponents, what a card does once it is in play, and any difference between the Others apart from their cost.

`tests/8.1_deck_changes/run.py` has the whole study, one deck that changes step by step, and its function `play` plays the deck after any changes. `tests/5.2_landfall_ramp/late_game.py` plays the same games up to turn 8, and follows the landfall cards and the expensive ones.

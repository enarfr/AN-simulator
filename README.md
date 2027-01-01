# AN-simulator

Monte Carlo simulation framework for optimizing Commander (EDH) deck composition
with Adrix and Nev, Twincasters as commander. Features a predefined gameplan, with
detailed mulligan logic and failure diagnostics.

This project focuses on evaluating how card-type distributions (Lands, Ramp, Bombs, Draw)
affect the probability of successfully executing a multi-turn gameplan.

Check the primer of the deck for more information: https://moxfield.com/decks/YOujHfMqzkqnsIXzll97FQ

---

## 📚 Documentation

| To know... | Read |
| --- | --- |
| Which cards change in revision 2 of the deck, which hands to keep and why, in the order of a game | [Tests and results](manuals/test-results.md) ([PDF](manuals/test-results.pdf)) |
| What changes from revision 1 to revision 2 of the deck, card by card, and the next decisions | [From revision 1 to revision 2](manuals/revision-2-changes.md) ([PDF](manuals/revision-2-changes.pdf)) |
| How the simulator works, how to use it and how to change a rule | [Simulation manual](manuals/simulation-manual.md) ([PDF](manuals/simulation-manual.pdf)) |
| How the recommended numbers and mulligan were found, in full detail | [Optimization report](manuals/optimization-report.md) ([PDF](manuals/optimization-report.pdf)) |
| Which hands to keep with the final list. The owner chose this rule on 31 December 2026, and the manuals still have the one before it | [Test 8.4](tests/8.4_mulligan_rule/README.md) |
| What each test asks, how to run it and how to add another one | [Tests](tests/README.md) |
| What other players advise for building and playing Commander decks, in their videos or with their own decks, turned into rules | [Knowledge library](Knowledge_library/README.md) |
| How to write the primer of the deck with `/deck-primer`, in the style of Hydrax | [Deck primer](.claude/skills/deck-primer/SKILL.md) |
| How to take a change to `main` with `/git-agent`, and what it can decide on its own | [Git agent](.claude/skills/git-agent/SKILL.md) |
| What these documents said in the earlier revisions of the deck | [Revisions](revisions/README.md) |
| What has changed in the project, and when | [Changelog](CHANGELOG.md) |

*Tests and results* and the *Simulation manual* are the main ones, and each can be read without the other.
The first one starts with a summary of revision 2 of the deck, the list that the owner decided on 30 December 2026.
*From revision 1 to revision 2* is short, and it is updated each time that revision 2 changes. After a change
in them, `python manuals/figures/make_figures.py` draws their figures again, and `python manuals/make_pdf.py`
makes the four PDFs.

---

## 📌 Features

- Numba-accelerated Monte Carlo simulation
- Custom mulligan logic (free mulligan + priority bottoming)
- Turn-by-turn gameplan execution
- Detailed failure diagnostics (turn + operation)
- Grid search optimization over deck compositions
- Sensitivity analysis of card counts
- The real decklist with its mana base: costs, colors and lands that enter tapped
---

## 🎴 Deck Model

- Deck size: 99 cards
- Card encoding:
  - `0` → Other
  - `1` → Land
  - `2` → Ramp
  - `3` → Bomb
  - `4` → Draw

- The simulator can also run on the individual cards of the deck (see below)

- Gameplan is defined as per-turn required card plays
- Optional Draw cards can replace themselves when played

---

### Individual cards

- `data/decklist.txt`: mainboard with its Moxfield tags (`1 Sol Ring #Ramp`)
- `data/deck_cards.json`: the same cards with their Scryfall data and category
- `data/revision-2.txt`: revision 2 of the deck as it is now, the list of the owner with the changes made since
  30 December 2026. The tests start from `data/decklist.txt`, the deck before all of them
- After editing the decklist, run `python -m lib.cards` to rebuild the JSON (add
  `--refresh` to download the card data again). It queries the Scryfall API, which needs no account or key

In `main-simulator.ipynb`, which has the other parameters:

```python
from lib.cards import load_deck
from lib.simulation import simulate_games

cards, base_deck, card_types, card_scry = load_deck()
simulate_games(N_sim, base_deck, t_land, t_ramp, t_bomb, t_draw, gameplan,
               N_mulligans, priority, seed, card_types, card_scry)
```

`category` is the category of the card in the deck. `simulation_category` is what
the current model does with it:

- Draw: only the draw spells castable on turn 1 (mana value 1). The other Draw
  cards count as Other
- FreeDraw: Gitaxian Probe, cast for free on any turn. Also the draw cards of mana
  value 0 that are not in the deck, such as Mishra's Bauble
- RampLand: Tangled Florahedron, either a ramp piece or the turn-1 land drop. As
  a land it enters tapped, so no 1-mana draw spell can be cast that turn

In `lib/simulation.py`, the scry of Opt and Preordain is resolved before drawing. Cards
the gameplan still misses stay on top, in mulligan priority order; the rest go to the
bottom. Ponder and Brainstorm count there as plain "draw a card". `lib/optimization.py`
follows the real text of the four (see [Draw spells](#draw-spells)).

### Mana base

`lib/simulation.py` only counts cards of each type. `lib/optimization.py` pays for every
spell with the lands and the ramp in play:

- Each spell needs its amount of mana and its colors
- An X spell costs 5 mana in all. With exactly 4 mana to spend, it is cast for 4
- Generic mana comes from green sources before blue ones, to leave blue mana for a counterspell
- A land that enters tapped gives no mana until the next turn. Some depend on what is in
  play or in hand, such as Dreamroot Cascade or Vineglimmer Snarl. The Snarl shows no card on
  turn 1 if there is nothing to cast for 1 mana
- If there are several lands in hand, it plays the one that helps most in this turn and
  the next two

`lib/cards.py` reads all this from the text of the cards, and leaves it in the JSON:
`color_identity` is the color identity of the card, checked against the commander's, and
`mana` has the colors of its cost, the ones that it makes and how it enters.
`python -m lib.cards` prints what it has understood of each land. The rules are in
`lib/mana.py`, and `tests/3.1_color_sources/check.py` tests them.

```python
from lib.optimization import real_deck, rule_policy, simulate, summary

keep = rule_policy({"L": 2, "R": 1}, 5)       # 2+ lands and 1+ ramp, up to 5 mulligans
deck = real_deck(real_costs=True)
print(summary(simulate(deck, keep), ("T4",)))

# One land for another. New cards go in data/candidates.txt, and then python -m lib.cards
deck = real_deck(["Mosswort Bridge"], ["Waterlogged Grove"], real_costs=True)

# Any land pays for anything, and at once
deck = real_deck(real_costs=True, colours=False, tapped=False)

# Ponder and Brainstorm only draw a card, as in lib/simulation.py
deck = real_deck(real_costs=True, texts=False)
```

A rule can also ask for a ramp piece of one mana, and keep the cheapest ramp piece and the
cheapest Bomb. The one that the owner uses is an example: `tests/8.4_mulligan_rule/mulligan.py`.

`T4` is the success rate of the gameplan. `summary` without a second argument gives all
the metrics, and the [optimization report](manuals/optimization-report.md) uses them to
choose the numbers of cards and the mulligan.

### Draw spells

`lib/optimization.py` resolves each draw card of 0 or 1 mana as its text says (`lib/draw.py`).
Those of the deck:

- Opt and Preordain: scry 1 or 2, then draw a card
- Ponder: look at the top three cards and put them back in any order, or shuffle. Then draw
  a card
- Brainstorm: draw three cards, then put two cards from the hand on top of the library
- Gitaxian Probe: draw a card, for no mana

The mana of turn 1 pays for only one of them. With several in hand, the best one for turn 1
goes first (`BEST_FIRST`, in the order of [4.1_draw_ranking](tests/4.1_draw_ranking/README.md)).
Gitaxian Probe costs no mana, so it can wait: if the land of turn 1 pays for another draw card,
that one is cast, and Probe is cast on turn 2. If not, Probe is cast on turn 1.

The best ramp pieces of 1 and 2 mana are in
[5.1_ramp_ranking](tests/5.1_ramp_ranking/README.md).

It also knows 23 other cards, to try them in the deck: some draw first and scry later, take
one of the next cards, bring their card on the next turn or fix the mana.
The same test compares all of them. To add one more, put it in `data/candidates.txt` and run
`python -m lib.cards`.

The player takes the option with the best chance of casting a Bomb by turn 4. Between equal
ones, the one that is most likely to leave 3 useful cards in hand. What the player knows of
the top of the library is lost when a card looks for a land, because the library is shuffled.

`lib/cards.py` reads the rule from the text of the card and leaves it in the field `draw` of
the JSON. A draw card with another kind of text raises an error, so that it is never played
wrong. `tests/4.3_one_mana_draw/check.py` and `tests/4.1_draw_ranking/check.py` test the
text and the choices.

---

## 🚀 Getting Started

### 1. Clone the repository
```
git clone https://github.com/enarfr/AN-simulator.git
cd AN-simulator
```

### 2. Create a Conda environment (recommended)
```
conda env create -f environment.yml
conda activate AN-simulator
```

### 3. Run the notebook

```
jupyter lab
```
Open notebook: main-simulator.ipynb and execute cells sequentially

## 📊 Output
The simulator reports:
* Overall success rate
* Failure rate
* Failure breakdown by turn and operation
* Mulligan usage statistics

## 🧠 Performance Notes
* The simulation is compiled with Numba, and uses all the cores of the processor
* A million games with the real mana take about 0.8 seconds on an 8-core Ryzen 7 3800X
* The compiled code and the rates of the decks that have been played are kept in
  `~/.cache/an-simulator`, or in the folder that the variable `AN_SIMULATOR_CACHE` says. The first
  run after a change of `lib/` takes 18 seconds more
* `tests/run_time` measures the speed, and checks that nothing out of date is used

## ⚠️ Disclaimer
This tool evaluates only the modeled gameplan.
It does not account for interaction, opponent disruption,
or alternative lines of play. Mana colors and tapped lands count
in `lib/optimization.py`, but not in `lib/simulation.py`.

Use results as decision support, not absolute truth.

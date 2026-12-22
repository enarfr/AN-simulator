# AN-simulator

Monte Carlo simulation framework for optimizing Commander (EDH) deck composition
with Adrix and Nev, Twincasters as commander. Features a predefined gameplan, with
detailed mulligan logic and failure diagnostics.

This project focuses on evaluating how card-type distributions (Lands, Ramp, Bombs, Draw)
affect the probability of successfully executing a multi-turn gameplan.

Check the primer of the deck for more information: https://moxfield.com/decks/YOujHfMqzkqnsIXzll97FQ

---

## 📌 Features

- Numba-accelerated Monte Carlo simulation
- Custom mulligan logic (free mulligan + priority bottoming)
- Turn-by-turn gameplan execution
- Detailed failure diagnostics (turn + operation)
- Grid search optimization over deck compositions
- Sensitivity analysis of card counts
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
- After editing the decklist, run `python -m lib.cards` to rebuild the JSON (add
  `--refresh` to download the card data again). It queries the Scryfall API, which needs no account or key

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
- FreeDraw: Gitaxian Probe, cast for free on any turn
- RampLand: Tangled Florahedron, either a ramp piece or the turn-1 land drop. As
  a land it enters tapped, so no 1-mana draw spell can be cast that turn

Scry and surveil of the simulated draw spells (Opt and Preordain) are resolved
before drawing. Cards the gameplan still misses stay on top, in mulligan priority
order; the rest go to the bottom or the graveyard. Ponder and Brainstorm are not
scry and still count as plain "draw a card".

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
* Core simulation is compiled with Numba
* First execution includes compilation overhead
* Subsequent runs are significantly faster
* Parallel execution uses prange

## ⚠️ Disclaimer
This tool evaluates only the modeled gameplan.
It does not account for interaction, mana color constraints,
opponent disruption, or alternative lines of play.

Use results as decision support, not absolute truth.


# Changelog

## Individual cards and tests (2026-12-22)

### Simulator

- **Individual cards**: besides decks of card types, the simulator accepts the real
  decklist (`data/decklist.txt`), with Scryfall data and categories (`lib/cards.py`).
- **Cards with their own rules**: Tangled Florahedron (ramp piece or tapped turn-1
  land) and Gitaxian Probe (free on any turn).
- **Scry and surveil** of Opt and Preordain are resolved before drawing.
- **Reproducible runs**: optional `seed`, independent of the number of threads.
- **Per-game results**: new `play_games`; `simulate_games` aggregates its output.

### Fixes

- Opening-hand requirements above 7 cards raise an error instead of returning an
  uninitialized deck.
- `LRBD_grid_search` skips decks with more than N cards instead of crashing.
- The failure report takes its labels from the gameplan instead of a fixed list.
- The notebook describes the plan that is actually simulated (land drop on turns 1-4).

### Changes that affect existing code

- `print_simulation_report` needs a new argument, `gameplan`.
- The default bottoming priority is now O > R > D > B > L.
- Draw operations in the gameplan are optional on every turn, not only turn 1.

### Tests

Each notebook runs on its own, with 1,000,000 games per point and a common seed. Tests 1-5
use the type deck L36 R15 B17 D5; Test 6 uses the real decklist. "Success" means
completing the gameplan, not winning the game.

| Notebook | Question | Result |
|---|---|---|
| Test 1 | Which cards to bottom first? | O > R > D > B > L (tied with R > O > D > B > L): 58.23% with 2 mulligans |
| Test 2 | How many mulligans? | 42.32% with none, 53.19% with 1, 60.87% with 5. The fifth adds only 0.01 points |
| Test 3 | Does the best priority depend on the number of mulligans? | No, the same one is best from 2 to 5 mulligans |
| Test 4 | What does one more card of each type add? | Land +2.01, Bomb +1.38, Draw +0.53, Ramp +0.50 points, in place of an Other card |
| Test 5 | Which hands to keep? | 2 lands + 1 ramp + 1 bomb: 58.66% weighted by hand size, against 58.51% for 2 lands + 1 ramp. The ranking depends on the chosen weights |
| Test 6 | Which 1-mana scry or surveil card helps most? | Checking turn-1 mana: Eye of Jace +1.20, Elven Farsight +1.07, Serum Visions +1.00 points. One more land adds +2.08 |

# AN-simulator: Simulation Manual

*How the Monte Carlo simulator of the Adrix and Nev, Twincasters Commander deck works, and what it has found. Describes the code as of 22 December 2026 (commit `fcd4efd`).*

## Summary

AN-simulator estimates how often a 99-card Commander deck completes a fixed four-turn plan: play a land every turn, a ramp piece on turn 2, the commander on turn 3 and a "Bomb" on turn 4. It shuffles, mulligans and plays the plan a million times per configuration, and reports the percentage of games that complete it.

- **The current deck model completes the plan in 60.9% of games**, with up to 5 mulligans and hands kept on 2 lands and 1 ramp piece.
- **Lands are the main limit.** One more land in place of a card with no role in the plan adds about 2.0 points, against 1.4 for a Bomb and 0.5 for a ramp piece or a 1-mana draw spell.
- **Mulligans matter more than any single card.** Going from none to 2 adds 15.9 points; the fifth adds almost nothing.
- **When bottoming cards, put back Others first and lands last** (Other > Ramp > Draw > Bomb > Land).

"Success" means completing this plan. It is not a win rate.

## 1. Scope

### 1.1 Question the simulator answers

Given a deck composition, a mulligan policy and a turn-by-turn plan, what is the probability of having the required cards in hand on the turn each one is needed? Comparing that probability across configurations shows which changes to the deck or to the mulligan policy help the plan most.

### 1.2 What is modelled

| Element | Treatment |
|---|---|
| Library | 99 cards, shuffled uniformly. The commander is outside it and always available |
| Cards | Reduced to a role: Land, Ramp, Bomb, Draw or Other |
| Mulligans | London mulligan with a free first one, keep requirements and a bottoming priority |
| Turns | Turns 1 to 4, with a draw every turn, including turn 1 |
| Draw spells | 1-mana spells that replace themselves, cast on turn 1 if available |
| Scry and surveil | Resolved before the draw for Opt and Preordain (individual-card deck only) |
| Special cards | Tangled Florahedron and Gitaxian Probe have their own rules (individual-card deck only) |

### 1.3 What is not modelled

- **Opponents:** no interaction, removal, counterspells or combat.
- **Colours:** any land pays for anything. The only exception is the "real lands" scenario of Test 6, which checks turn-1 mana.
- **Mana costs:** the plan assumes that the scheduled lands and ramp piece pay for the scheduled spells. Individual ramp and Bomb costs are not checked, nor are lands that enter tapped, except in the special cases above.
- **Other lines of play:** a game that misses a step counts as a failure, even if a real player could recover a turn later.
- **Other draw and selection:** draw spells that cost more than 1 mana count as Other. Ponder and Brainstorm count as "draw a card".
- **Quality of the hand:** a successful game with 4 cards counts the same as one with 7, except in the weighted metric of Test 5.

The results are therefore best used to compare options, not as absolute predictions about real games.

### 1.4 Code covered

| File | Purpose |
|---|---|
| `lib/simulation.py` | Simulation core: shuffle, mulligan, game loop, aggregation |
| `lib/cards.py` | Builds the individual-card deck from the decklist and Scryfall data |
| `lib/analysis.py` | Printed report, grid search over compositions, one-variable sweeps |
| `lib/scry_study.py` | Extended game loop for the scry and surveil candidates of Test 6 |
| `main-simulator.ipynb` | Interactive entry point |
| `test1` to `test6` notebooks | The six studies reported in section 3 |
| `data/` | Decklist, card data, result tables and figures |

## 2. Methodology

### 2.1 Deck representation

A deck is an array of 99 card ids. A second array, `card_types`, gives the type code of each id:

| Code | Type | Role in the plan |
|---|---|---|
| 0 | Other | None |
| 1 | Land | Land drop, turns 1 to 4 |
| 2 | Ramp | Ramp piece, turn 2 |
| 3 | Bomb | Main threat, turn 4 |
| 4 | Draw | Optional 1-mana draw spell, turn 1 |
| 5 | RampLand | Tangled Florahedron: ramp piece or turn-1 land |
| 6 | FreeDraw | Gitaxian Probe: free draw spell on any turn |

There are two ways to build a deck:

- **Type deck.** The ids are the type codes themselves, so only the counts matter. Tests 1 to 5 use 36 Lands, 15 Ramp, 17 Bombs, 5 Draw and 26 Others.
- **Individual-card deck.** `load_deck()` returns the real decklist, one id per distinct card, with its type and its scry or surveil amount. Test 6 uses it.

The individual-card deck has 35 Lands, 14 Ramp plus Tangled Florahedron, 17 Bombs, 4 Draw spells (Brainstorm, Opt, Ponder and Preordain) plus Gitaxian Probe, and 27 Others. The type deck is consistent with it if Tangled Florahedron is counted as both a land and a ramp piece, which leaves one Other fewer.

Categories come from the Moxfield tags in `data/decklist.txt`. A card with several tags takes the first of Bomb, Ramp and Draw. Untagged lands are Lands, and everything else is Other.

### 2.2 The gameplan

The gameplan is a list of operations per turn, and it is an input. All the studies use this one:

| Turn | Operations checked | What it represents |
|---|---|---|
| 1 | Land, then Draw (optional) | Land and a 1-mana draw spell if there is one |
| 2 | Land, Ramp | Land and a ramp piece |
| 3 | Land | Land, then Adrix and Nev with 4 mana |
| 4 | Land, Bomb | Land and a Bomb with 5 mana |

Casting the commander is not an operation because it is always available from the command zone: if the lands and the ramp piece arrive on time, so does it.

### 2.3 Mulligan procedure

Function `mulligan()` repeats these steps, up to `N_mulligans` mulligans:

1. Shuffle the full deck (Fisher-Yates) and draw 7 cards.
2. Bottom cards if required. The opening hand and the first mulligan bottom none; the second mulligan bottoms 1, the third 2, and so on.
3. Keep the hand if it meets the minimum of each type (`t_land`, `t_ramp`, `t_bomb`, `t_draw`). Otherwise mulligan again.

The last hand is kept whatever it contains. The procedure also stops before the hand becomes smaller than the total number of required cards. With 2 lands and 1 ramp required, that limit is 3 cards, so more than 5 mulligans has no effect.

**Choosing the cards to bottom.** Cards that satisfy a keep requirement are locked first. The remaining cards are bottomed in the order given by `priority`. For example, with a requirement of 2 lands and 1 ramp, priority O > R > D > B > L and 2 cards to bottom, the hand L L R O O R O locks L L R and bottoms two Others.

### 2.4 Playing a game

```text
hand = kept opening hand
for each turn in the gameplan:
    draw a card
    cast every FreeDraw spell in hand
    for each operation of the turn:
        if it is Draw:  cast one 1-mana draw spell if possible, otherwise skip
        else:           play a card of that type
                        if there is none: record turn and operation, game fails
game succeeds if every operation was completed
```

A missing draw spell never causes a failure. Every other missing card ends the game at once, so each failed game has exactly one recorded cause: the first step it missed.

Three rules apply only to the individual-card deck:

- **Scry and surveil.** Before drawing, the simulator looks at the top cards. It keeps on top those the rest of the plan still lacks, starting with the last type in the bottoming priority (lands), and sends the others away. If several draw spells are in hand, the one with the largest scry goes first.
- **Tangled Florahedron.** It is a ramp piece, but it can be the turn-1 land when there is no other land. It is also used that way when there is another ramp piece and either fewer than 4 lands or no draw spell to cast. It enters tapped, so no 1-mana spell is cast that turn.
- **Gitaxian Probe.** It is cast as soon as it is drawn, on any turn, at no mana cost.

### 2.5 Estimation and precision

The success rate is the share of successful games, *p*. Its standard error is √(*p*(1 − *p*)/*N*). With *N* = 1,000,000 games and *p* near 60%, the 95% confidence interval is about ±0.10 points.

Differences between configurations can be much more precise than that when both see the same shuffles. All tests use the seed 2026 for this purpose, but a shared seed only keeps the shuffles aligned while both configurations take the same mulligans in every game. This was checked for this manual:

| Comparison | Same shuffles? |
|---|---|
| Bottoming priorities (Tests 1 and 3) | Yes, identical |
| Number of Bombs or Draw spells (Test 4) | Yes, up to the replaced cards |
| Scry and surveil candidates (Test 6) | Yes, up to the replaced card |
| Number of Lands or Ramp (Tests 4 and 6) | No, the mulligans change and the games diverge |
| Maximum number of mulligans (Test 2) | No, they diverge after the first extra mulligan |
| Keep criteria (Test 5) | No |

Where the shuffles diverge, differences below about 0.1 points from a single run should not be trusted. Section 3 gives figures averaged over 20 seeds where this matters.

### 2.6 Implementation

- The core is compiled with Numba and runs in parallel. The first call includes compilation, which took about 13 s on an 8-core Ryzen 7 3800X; after that, a million games took about 0.4 s.
- Games run in fixed blocks of 4,096. Each block sets its own seed (`seed` + block number), so a seeded result does not depend on the number of threads. Without a seed, results vary from run to run.
- `play_games()` returns the outcome of every game: success, turn and operation of the failure, and mulligans taken. `simulate_games()` aggregates it into a success rate and a failure table.
- Requirements that are negative or add up to more than 7 cards raise an error.

### 2.7 Running the simulator

Create the environment once:

```bash
conda env create -f environment.yml
```

Then, from the repository root with that environment active:

```python
import numpy as np
from lib.simulation import simulate_games
from lib.analysis import print_simulation_report

gameplan = [np.array(t, dtype=np.uint8) for t in ([1, 4], [1, 2], [1], [1, 3])]
# 36 Lands, 15 Ramp, 17 Bombs, 5 Draw, 26 Others
deck = np.repeat(np.array([1, 2, 3, 4, 0], dtype=np.uint8), [36, 15, 17, 5, 26])

N_sim, N_mulligans = 1_000_000, 5
rate, failures, mulligans = simulate_games(
    N_sim, deck,
    2, 1, 0, 0,             # keep: lands, ramp, bombs, draw
    gameplan, N_mulligans,
    (0, 2, 4, 3, 1),        # bottoming priority O > R > D > B > L
    2026)                   # seed
print_simulation_report(rate, failures, mulligans, N_sim, N_mulligans, gameplan)
```

This prints a success rate of 60.87%. Listing the same cards in another order changes the seeded shuffles, and with them the result by a few hundredths of a point. To use the real decklist, replace `deck` with the output of `load_deck()` and pass `card_types` and `card_scry` after the seed. After editing `data/decklist.txt`, rebuild the card data with `python -m lib.cards`, which queries Scryfall for new cards.

## 3. Results

Unless stated otherwise, results use the type deck (36 Lands, 15 Ramp, 17 Bombs, 5 Draw, 26 Others), hands kept on 2 lands and 1 ramp, up to 5 mulligans, priority O > R > D > B > L, 1,000,000 games per point and seed 2026. "Points" are percentage points of success rate.

### 3.1 Baseline and causes of failure

The baseline completes the plan in **60.87%** of games (±0.10). The other 39.13% fail at these steps:

| First step missed | % of all games | % of failed games |
|---|---:|---:|
| Turn 1, land | 0.05 | 0.1 |
| Turn 2, land | 0.15 | 0.4 |
| Turn 2, ramp | 0.47 | 1.2 |
| Turn 3, land | 9.26 | 23.7 |
| Turn 4, land | 16.74 | 42.8 |
| Turn 4, Bomb | 12.47 | 31.9 |

Two thirds of the failures are a missing third or fourth land, and almost all the rest a missing Bomb. Turn 2 rarely fails because the keep requirements already secure its cards.

### 3.2 Bottoming priority (Tests 1 and 3)

**Question:** when a mulligan requires bottoming cards, which types should go first?

All 120 possible orders were tested. **O > R > D > B > L** is the best, exactly tied with R > O > D > B > L, at 58.23% with 2 mulligans. The worst order gives 55.41%. The same order has the highest estimate for every limit from 2 to 5 mulligans.

The top orders are very close. Swapping the last two types (O > R > D > L > B) costs 0.018 ± 0.021 points with 5 mulligans, so those two are effectively equal. What matters is to bottom Others or spare ramp first, and to protect Bombs and lands.

![Success rate of the best bottoming priorities by maximum number of mulligans](../data/test3_top5_priorities.png)

*Figure 1. Best five bottoming priorities by maximum number of mulligans (Test 3).*

### 3.3 Number of mulligans (Test 2)

**Question:** how many mulligans are worth taking to find a hand that meets the requirements?

| Maximum mulligans | Success rate (%) | Gain (points) | Mean hand size |
|---:|---:|---:|---:|
| 0 | 42.32 | | 7.00 |
| 1 (free) | 53.19 | +10.87 | 7.00 |
| 2 | 58.23 | +5.04 | 6.78 |
| 3 | 60.27 | +2.04 | 6.67 |
| 4 | 60.86 | +0.59 | 6.62 |
| 5 | 60.87 | +0.01 | 6.60 |

The first two mulligans provide most of the benefit, and the fifth provides practically none. The model does not penalise a small hand beyond the cards it loses, so it probably overstates the value of the later ones in a real game.

### 3.4 Card counts (Test 4)

**Question:** what does one more card of each type add, and when do the returns diminish?

Each type was varied on its own, with Others making up the difference. The last column averages 20 seeds:

| Type | Range tested | Success rate over the range (%) | Gain of +1 from the baseline (points) | Same, 20 seeds |
|---|---|---|---:|---:|
| Land | 32 to 45 | 52.08 to 75.72 | +2.01 | +2.02 ± 0.01 |
| Bomb | 10 to 25 | 46.24 to 68.59 | +1.38 | +1.37 ± 0.004 |
| Draw | 0 to 10 | 57.65 to 63.15 | +0.53 | +0.52 ± 0.004 |
| Ramp | 10 to 25 | 56.60 to 64.09 | +0.50 | +0.51 ± 0.01 |

*± is a 95% confidence interval.*

- **Lands** add the most, and their returns fall slowly: the 45th land still adds 1.28 points.
- **Bombs** add the most when there are few: from +2.74 at 10 to +0.62 at 24.
- **Ramp** loses value fastest: from +1.20 at 10 to about +0.2 beyond 22.
- **Draw** spells add a modest and steady amount, from +0.73 to +0.40.

No type reaches a maximum within its range, because extra lands or Bombs never hurt this plan. That is a limit of the model: it cannot see flooding or the value of the Others that are cut, so it does not give an optimal land count.

![Success rate and marginal gain by number of cards of each type](../data/test4_summary.png)

*Figure 2. Success rate (line) and gain per extra card (bars) for each type (Test 4). The dotted line marks the baseline.*

### 3.5 Keep criterion (Test 5)

**Question:** which minimum requirements should an opening hand meet?

The test covers 85 criteria. As stricter criteria lead to smaller hands, they are ranked by a weighted success rate, where a success counts 1.00 with 7 cards, 0.90 with 6, 0.75 with 5, 0.50 with 4, 0.25 with 3 and 0 with fewer. These weights are a judgement, not a result.

| Keep at least | Weighted (%) | Raw (%) | With 6 or more cards (%) | Mean mulligans | Mean hand size |
|---|---:|---:|---:|---:|---:|
| 2 lands, 1 ramp, 1 Bomb | 58.66 | 63.97 | 52.22 | 1.50 | 6.15 |
| 2 lands, 1 ramp | 58.51 | 60.87 | 56.21 | 0.87 | 6.60 |
| 3 lands, 1 ramp | 57.16 | 63.45 | 49.64 | 1.75 | 5.94 |
| 3 lands, 1 ramp, 1 Bomb | 56.12 | 62.75 | 40.58 | 2.03 | 5.78 |
| 1 land, 1 ramp, 1 Bomb | 53.11 | 56.01 | 50.09 | 1.08 | 6.45 |

**The first two are practically tied on the weighted metric.** The published run shows a lead of 0.15 points for requiring a Bomb, but over 20 seeds it averages 0.055 ± 0.020. The choice depends on how much a small hand hurts:

- If only completing the plan matters, also require a Bomb: it adds 3.0 points of raw success.
- If hands of 6 or more cards matter, require 2 lands and 1 ramp: it is the best of the 85 on that metric.

![The 15 best keep criteria under three metrics](../data/test5_top_criteria.png)

*Figure 3. Best 15 keep criteria by weighted success (Test 5). L, R, B and D are the minimum lands, ramp, Bombs and draw spells.*

### 3.6 One-mana scry and surveil cards (Test 6)

**Question:** which 1-mana card with scry or surveil would help the plan most in place of an Other?

This test uses the individual-card deck. Of the 47 cards found on Scryfall, 29 were simulated; the others are already in the deck, cannot work on turn 1 without extra help, or are not cards for the library. There are two scenarios: "any mana", where the turn-1 land pays for any spell unless it is Tangled Florahedron, and "real lands", where that land must be untapped and give the right colour. The deck completes the plan in 61.73% and 60.99% of games respectively.

| Change | Real lands (points) | Any mana (points) |
|---|---:|---:|
| Add Eye of Jace | +1.20 | +1.16 |
| Add Elven Farsight | +1.07 | +1.20 |
| Add Serum Visions | +1.00 | +1.25 |
| Add Glistener Seer | +0.93 | +1.16 |
| Add Mystic Speculation or Otherworldly Gaze | +0.91 | +1.14 |
| *Reference: add a Land* | +2.08 | +2.03 |
| *Reference: add a Bomb* | +1.35 | +1.35 |
| *Reference: add a Ramp piece* | +0.50 | +0.51 |
| *Reference: Preordain, already in the deck* | +1.05 | +1.32 |
| *Reference: Opt, already in the deck* | +0.74 | +0.92 |

The standard error of the candidates is about 0.01 points. The best ones are worth about as much as Preordain and more than a ramp piece, but less than a Bomb and about half as much as a land. Their effects nearly add up: Serum Visions, Elven Farsight, Eye of Jace and Glistener Seer together give +3.89 with real lands.

Six of the 29 need an opposing creature or spell (Condescend, for example). They were simulated as if they always had it, so their values are upper limits.

![Gain in success rate of each scry or surveil candidate](../data/test6_scry_cards.png)

*Figure 4. Gain of each candidate with real lands (Test 6). Grey bars are upper limits.*

### 3.7 What the results suggest

1. **For the deck:** if the goal is this plan, the most effective change is another land in place of an Other, followed by another Bomb. More ramp adds little.
2. **For mulligans:** keep hands with at least 2 lands and 1 ramp. Taking up to 2 or 3 mulligans to find them captures nearly all the benefit.
3. **For bottoming:** put back cards with no role in the plan first, then spare ramp. Keep lands and Bombs.

These conclusions hold for this gameplan and the assumptions in section 1.3. Before cutting a card, weigh what it does outside the plan: the simulator gives every Other a value of zero.

### 3.8 Where the data is

| Study | Notebook | Data in `data/` |
|---|---|---|
| Test 1 | `test1-mulligan-priority.ipynb` | `test1_best_priority.json` |
| Test 2 | `test2-mulligan-count.ipynb` | In the notebook output |
| Test 3 | `test3-priority-vs-mulligans.ipynb` | `test3_results.csv` |
| Test 4 | `test4-card-count-sensitivity.ipynb` | `test4_results.csv` |
| Test 5 | `test5-mulligan-criterion.ipynb` | `test5_results.csv` |
| Test 6 | `test6-scry-cards.ipynb` | `test6_results.csv` |

The failure breakdown (3.1), the check of shared shuffles (2.5) and the 20-seed averages (3.4 and 3.5) were computed for this manual with `play_games()` and are not stored in the repository. The 20 seeds are 1,000,000 to 20,000,000 in steps of 1,000,000.

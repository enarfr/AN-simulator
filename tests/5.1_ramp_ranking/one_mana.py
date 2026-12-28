"""Does ramp of 1 mana compete with the draw cards of 1 mana, and which one goes first on turn 1?

    python tests/5.1_ramp_ranking/one_mana.py

It writes one_mana.csv here. The games are those of pieces.py, in this folder. The two orders are played with the same hands,
and only the hands in which either card could be cast on turn 1 count. Sol Ring always goes first, so hands with it are out.
"""
import csv

import numpy as np
from pieces import DRAW1, FIRST_CAST, HERE, LANDS1, MILLION, MINE, NAMES, RAMP1, TODAY, _games, library, make_deck, rates

CARDS = [c["name"] for c in library.load_deck()[0]]
DRAW = ["Ponder", "Preordain", "Opt", "Brainstorm"]
SLOTS = ["Growth Spiral", "Planar Genesis"]                     # after Explore, what the next copies replace
ONE_MANA = ["Birds of Paradise", "Llanowar Elves", "Utopia Sprawl", "Search for Tomorrow"]


def play(piece, copies=1, draw_first=False, no_draw=False, seed=2026):
    deck = list(make_deck(piece, without=DRAW if no_draw else ()))
    for name in SLOTS[:copies - 1]:
        deck[0][deck[0] == CARDS.index(name)] = deck[4].slot
    deck[4] = deck[4]._replace(draw_first=draw_first)
    return _games(MILLION, *deck, *TODAY, seed)


def mean(x):
    return x.mean(axis=0), x.std(axis=0) / len(x) ** 0.5


rows = []


def save(**row):
    rows.append({k: round(float(v), 3) if isinstance(v, (float, np.floating)) else v for k, v in row.items()})
    print(" | ".join(f"{k}: {v}" for k, v in rows[-1].items()), flush=True)


def orders(piece, millions):
    """The two orders in the same hands."""
    parts = []
    for k in range(millions):
        a, b = play(piece, seed=2026 + k), play(piece, draw_first=True, seed=2026 + k)
        both = (a[:, FIRST_CAST] == 1) & (b[:, FIRST_CAST] == 2)
        parts.append((rates(a)[both], rates(b)[both], a[both][:, [LANDS1, RAMP1]]))
    a, b, hand = (np.concatenate(x) for x in zip(*parts))
    lands, ramp = hand.T
    groups = {"all": lands > 0, "1 land": lands == 1, "2 lands": lands == 2, "3 lands": lands == 3, "4+ lands": lands > 3,
              "no other ramp": ramp == 0, "other ramp": ramp > 0,
              "2 lands, other ramp": (lands == 2) & (ramp > 0), "2 lands, no other ramp": (lands == 2) & (ramp == 0),
              "3+ lands, other ramp": (lands > 2) & (ramp > 0), "3+ lands, no other ramp": (lands > 2) & (ramp == 0)}
    for name, g in groups.items():
        if g.sum() < 100:
            continue
        gain, error = mean((a - b)[g])
        row = {"part": "order", "piece": piece, "hands": name, "% of games": 100 * g.sum() / millions / MILLION}
        for i, n in enumerate(NAMES):
            row |= {f"{n}, ramp first": a[g, i].mean(), f"{n}, draw first": b[g, i].mean(), f"error of {n}": error[i]}
        save(**row)


def decks():
    """One, two or three pieces, in the place of Explore, Growth Spiral and Planar Genesis."""
    save(part="deck", piece="today", copies=0, **dict(zip(NAMES, mean(rates(play("Explore")))[0])))
    for piece in ["Rampant Growth"] + ONE_MANA:
        for copies in (1, 2, 3):
            save(part="deck", piece=piece, copies=copies, **dict(zip(NAMES, mean(rates(play(piece, copies)))[0])))


def rivals():
    """What a piece adds to a card that does nothing, with the four draw cards of 1 mana and without them."""
    for no_draw in (False, True):
        nothing = rates(play(None, no_draw=no_draw))
        for piece in ["Rampant Growth"] + ONE_MANA:
            gain, error = mean(rates(play(piece, no_draw=no_draw)) - nothing)
            save(part="rivals", piece=piece, draw="without" if no_draw else "with", **dict(zip(NAMES, gain)),
                 **{f"error of {n}": e for n, e in zip(NAMES, error)})


def company():
    """What a piece adds when it is in hand on turn 1, with a draw card of 1 mana in hand too and without it."""
    nothing = [rates(play(None, seed=2026 + k)) for k in range(2)]
    for piece in ["Rampant Growth"] + ONE_MANA:
        found = {}
        for k in range(2):
            g = play(piece, seed=2026 + k)
            for name, chosen in (("with", g[:, DRAW1] > 0), ("without", g[:, DRAW1] == 0)):
                found.setdefault(name, []).append((rates(g) - nothing[k])[chosen & (g[:, MINE] > 0)])
        for name, parts in found.items():
            gain, error = mean(np.concatenate(parts))
            save(part="company", piece=piece, draw=name, **dict(zip(NAMES, gain)), **{f"error of {n}": e for n, e in zip(NAMES, error)})


if __name__ == "__main__":
    for piece in ONE_MANA:
        orders(piece, 4 if piece == "Birds of Paradise" else 2)
    decks()
    rivals()
    company()
    with open(HERE / "one_mana.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, list(dict.fromkeys(k for r in rows for k in r)))
        writer.writeheader()
        writer.writerows(rows)

"""What the rivals cast, and the mana that they have for it.

plays.csv has 602 plays that matter to this deck, with the data of Scryfall. There are four classes:

    wipe        board wipes that take a table of tokens
    win         what wins the game, or wins it soon if it stays
    commander   the most played commanders
    stop        what stops our own play: removal, counterspells, fogs and protection from an attack

`part` is the part of our table, or of our play, that is lost. `mana paid` is what it really costs, if it is not the mana value: Blasphemous Act
costs 2 on a full table. With `x`, a spell takes all the mana that they have. `in our turn` is how often it is cast in our own turn.
"""
import csv
from pathlib import Path

import numpy as np
from numba import njit

TURNS = (4, 5, 6)                        # our turns: the plays are those of the rivals in the round after each one
KINDS = ("wipe", "win", "commander", "stop")
LIMIT = 13                               # taxes, creatures and power are counted from 0 to 12
CROWD = 3.0                              # creatures of a typical rival. The one who casts a board wipe has half
IN_OUR_TURN = 0.5                        # chance that a rival still has in our turn the mana that is left, because most of it is spent in theirs


@njit
def mana_of_a_rival(n, seed, lands=37, ramp=10, turns=9):
    """[turn, mana]: share of the games with each mana from 0 to 20, for a deck of 37 lands, 10 ramp pieces of 2 mana and Sol Ring, with one free
    mulligan. A hand stays with 3 to 5 lands, or with 2 and a ramp piece. The ramp goes first, and each piece gives one mana from the next turn on."""
    np.random.seed(seed)
    out = np.zeros((turns + 1, 21))
    deck = np.zeros(99, dtype=np.int64)
    deck[:lands], deck[lands:lands + ramp], deck[lands + ramp] = 1, 2, 3
    for _ in range(n):
        for tries in range(4):
            for k in range(7 + turns):
                j = np.random.randint(k, 99)
                deck[k], deck[j] = deck[j], deck[k]
            in_hand, some_ramp = (deck[:7] == 1).sum(), (deck[:7] >= 2).sum()
            if 3 <= in_hand <= 5 or in_hand == 2 and some_ramp > 0:
                break
        pieces, ring = (deck[:7] == 2).sum(), (deck[:7] == 3).any()
        played = rocks = 0
        for t in range(1, turns + 1):
            new = deck[6 + t]
            in_hand, pieces, ring = in_hand + (new == 1), pieces + (new == 2), ring or new == 3
            if in_hand > 0:
                in_hand, played = in_hand - 1, played + 1
            mana = played + rocks
            out[t, min(mana, 20)] += 1
            if ring and mana >= 1:
                mana, rocks, ring = mana + 1, rocks + 2, False       # it pays for itself, and gives one more on this turn
            spent = 0
            while pieces > 0 and mana - spent >= 2 and spent < 4:
                spent, pieces, rocks = spent + 2, pieces - 1, rocks + 1
    return out / n


MANA = mana_of_a_rival(400_000, 1)


def plays():
    """The columns of plays.csv. A play that can come in our turn is there twice: `share` is how often it comes in each one."""
    with open(Path(__file__).with_name("plays.csv"), encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    twice = [(r, ours, s) for r in rows for ours, s in ((0, 1 - float(r["in our turn"])), (1, float(r["in our turn"]))) if s > 0]
    out = {k: np.array([float(r[k]) for r, *_ in twice]) for k in rows[0] if k not in ("class", "card")}
    out["class"], out["card"] = np.array([KINDS.index(r["class"]) for r, *_ in twice]), np.array([r["card"] for r, *_ in twice])
    out["our turn"], out["share"] = np.array([o for _, o, _ in twice]), np.array([s for *_, s in twice])
    out["mana value"] = np.where(out["x"] > 0, 7, out["mana value"])
    return out


PLAYS = plays()


def hits():
    """For each kind of counterspell, the plays that it can stop. `anything` also takes the spells that cannot be countered."""
    of = lambda *kinds: np.any([PLAYS[k] > 0 for k in kinds], axis=0)
    spell, value = ~of("cannot be countered"), PLAYS["mana value"]
    out = {
        "anything": np.ones(len(spell), bool), "any": spell, "noncreature": spell & ~of("creature"),
        "noncreature, in the turn of a rival": spell & ~of("creature") & ~of("our turn"), "creature": spell & of("creature"),
        "creature or planeswalker, countered or not": of("creature", "planeswalker"), "creature or planeswalker": spell & of("creature", "planeswalker"),
        "creature or enchantment": spell & of("creature", "enchantment"), "artifact or enchantment": spell & of("artifact", "enchantment"),
        "artifact, creature or planeswalker": spell & of("artifact", "creature", "planeswalker"),
        "enchantment, instant or sorcery": spell & of("enchantment", "instant", "sorcery"), "instant or sorcery": spell & of("instant", "sorcery"),
        "instant": spell & of("instant"), "sorcery": spell & of("sorcery"), "legendary": spell & of("legendary"),
        "from the command zone": spell & (PLAYS["class"] == KINDS.index("commander")), "removal": spell & (PLAYS["class"] == KINDS.index("stop")),
        "mana value 1": spell & (value == 1), "mana value 2": spell & (value == 2), "mana value 2 or less": spell & (value <= 2),
        "mana value 4 or less": spell & (value <= 4), "mana value 4 or more": spell & (value >= 4)}
    return out


HITS = hits()


def mana_for(turn):
    """The mana of a rival in the round after our turn: half of them are one turn ahead."""
    return (MANA[turn] + MANA[turn + 1]) / 2


def money():
    """For each play and turn: how often a rival has the mana for it, and then how often a tax of 0 to 12 can also be paid."""
    n, mana = len(PLAYS["mana paid"]), np.arange(MANA.shape[1])
    can, tax = np.zeros((n, len(TURNS))), np.zeros((n, len(TURNS), LIMIT))
    for k, turn in enumerate(TURNS):
        for i in range(n):
            x = PLAYS["x"][i] > 0
            paid = 6 if x else PLAYS["mana paid"][i]
            there = mana_for(turn) * (mana >= paid)
            can[i, k] = there.sum()
            for t in range(LIMIT):
                left = float(t == 0) if x else (mana_for(turn) * (mana >= paid + t)).sum() / max(there.sum(), 1e-9)
                tax[i, k, t] = left * (IN_OUR_TURN if PLAYS["our turn"][i] and t else 1)
    return can, tax


CAN, TAX = money()


def as_many(mean):
    """Chance that a rival has as many creatures as us or more, when we have 0 to 12: a negative binomial with that mean."""
    r, p = 2.0, 2.0 / (2.0 + mean)
    out, below, term = [], 0.0, p ** r
    for n in range(LIMIT):
        out.append(1 - below)
        below, term = below + term, term * (n + r) / (n + 1) * (1 - p)
    return np.array(out)


AS_MANY = np.array([as_many(CROWD * (0.5 if kind == "wipe" else 1.0)) for kind in KINDS])

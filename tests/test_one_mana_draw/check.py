"""Are the draw spells of lib/draw.py resolved as their text says, and does the player take the best option?

    python tests/test_one_mana_draw/check.py

A minute. The simulator runs without being compiled, and two things are checked each time that a draw spell is cast:

1. Text. The hand and the library change only as the card allows.
2. Choice. Another program, written apart, plays whole sequences of draws one by one, and gives a value to every option.
   The option that the simulator took has to be one of the best. (`chance`, in lib/draw.py, follows a tree instead.)
"""
import os
import random
import sys
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from itertools import permutations, product
from pathlib import Path

os.environ["NUMBA_DISABLE_JIT"] = "1"
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
from lib import draw, mana, optimization as sim
from lib.cards import load_deck
from lib.optimization import B, L, R, real_deck, rule_policy, simulate
from lib.simulation import RAMP_LAND

np.seterr(over="ignore")                              # the random numbers overflow on purpose
sim.HORIZON = 6
NAMES = [c["name"] for c in load_deck()[0]]
FINDERS = {"Farseek", "Nature's Lore", "Three Visits", "Rampant Growth", "Sakura-Tribe Elder"}
X_SPELLS = {"Awaken the Woods", "Multiple Choice", "Sylvan Offering"}       # 5 mana, but 4 are enough on turn 4
SCRY = {"Opt": 1, "Preordain": 2}
RULE = rule_policy({"L": 2, "R": 1}, 5)
GOOD_ENOUGH = 1e-8


# --- Another way of giving a value to an option: whole sequences of draws ---------------------------------------
def group(cards, c):
    kind = cards.types[c]
    if kind == L:
        return "green" if cards.mana[c, mana.OFFERS] & 1 else "land"
    if NAMES[c] == "Sol Ring":
        return "sol"
    if kind in (R, RAMP_LAND):
        return "search" if NAMES[c] in FINDERS else "ramp"
    if NAMES[c] in X_SPELLS:
        return "bombX"
    if kind == B and cards.cost[c] <= 5:
        return "bomb4" if cards.cost[c] <= 4 else "bomb5"
    return "nothing"


def play(start, draws, known, goal):
    """What a sequence of draws is worth. If the library is shuffled when some of its `known` cards are still there,
    None and how many had been drawn."""
    turn, base, now, drop, commander, green, hand = start
    hand, i = Counter(hand), 0
    while True:
        if drop and hand["green"] + hand["land"]:
            first = hand["green"] and (not green or not hand["land"])
            hand["green" if first else "land"] -= 1
            green, base, now = green or bool(first), base + 1, now + 1
        while True:
            if hand["sol"] and now >= 1:
                hand["sol"] -= 1
                now, base = now + 1, base + 2
            if not commander and green and now >= 4:
                commander, now = True, now - 4
            if commander and (hand["bomb4"] and now >= 4 or hand["bomb5"] and now >= 5 or hand["bombX"] and now >= (4 if turn == 4 else 5)):
                left = hand["bomb4"] + hand["bombX"] + hand["bomb5"] + hand["nothing"] - 1
                return 1 + 1e-6 * (left >= 3) if turn <= goal else 0.3
            if not (hand["ramp"] or hand["search"]) or not green or now < 2:
                break
            if hand["search"]:
                hand["search"] -= 1
                if i < known:
                    return None, i
            else:
                hand["ramp"] -= 1
            now, base = now - 2, base + 1
        if turn > goal:
            return 0.0
        turn, now, drop = turn + 1, base, True
        hand[draws[i]] += 1
        i += 1


def value(start, top, share, goal):
    """The mean, when the next cards are `top` and the others come at random, each kind with its `share`."""
    n, mean = goal + 1 - start[0], 0.0
    top = list(top)[:n]
    for rest in product(share, repeat=n - len(top)):
        worth = play(start, top + list(rest), len(top), goal)
        if isinstance(worth, tuple):                  # from here on, everything is at random
            return value(start, top[:worth[1]], share, goal)
        for k in rest:
            worth *= share[k]
        mean += worth
    return mean


def shares(cards, library):
    count = Counter("ramp" if (g := group(cards, c)) in ("sol", "search") else g for c in library)
    return {k: v / len(library) for k, v in count.items()}


# --- The two checks, after each draw spell ----------------------------------------------------------------------
def watch(seed, done, wrong):
    cast, shuffle, rng = sim.cast_spell, sim.shuffle_library, random.Random(seed)

    def new_cast(j, hand, size, deck, pos, known, cards, board, pool, played, turn, commander, *others):
        name, pos, known = NAMES[hand[j]], int(pos), int(known)
        before, library = [int(c) for k, c in enumerate(hand[:size]) if k != j], [int(c) for c in deck[pos:]]
        out = size2, pos2, known2, *_ = cast(j, hand, size, deck, pos, known, cards, board, pool, played, turn, commander, *others)
        after, rest = [int(c) for c in hand[:size2]], [int(c) for c in deck[pos2:]]
        n, goal, below = SCRY.get(name, 3), max(turn, 4), library[SCRY.get(name, 3):max(known - pos, 0)]
        kinds = lambda cs: [group(cards, c) for c in cs]
        makes_green = (mana.GREEN, mana.EITHER, mana.GROVE, mana.VERGE, mana.RAMP + mana.GREEN, mana.RAMP + mana.EITHER)
        green = (mana.count(board.rest, mana.LAND_TYPES) & mana.YAVIMAYA > 0
                 or any(mana.count(sources, place) for sources in (board.now, board.later) for place in makes_green))
        start = lambda cs: (turn, int(mana.sources(board)), int(mana.total(pool)), not played, bool(commander), green, Counter(kinds(cs)))
        done[name] += 1
        fair = len(after) == len(before) + 1
        if name == "Brainstorm":
            fair &= rest[2:] == library[3:] and Counter(before + library[:3]) == Counter(after + rest[:2]) and known2 == pos2 + 2
            took = rest[:2]
        else:
            fair &= after[:-1] == before
            seen = [after[-1]] + rest
            if name == "Ponder":
                kept = known2 == pos + 3
                fair &= Counter(seen) == Counter(library) and (not kept or seen[3:] == library[3:])
                took = seen[:3] if kept else None
                done["Ponder: shuffles"] += not kept
            else:
                stays = len(seen) - (len(library) - n)        # how many of the cards that it looks at stay on top
                fair &= 0 <= stays <= n and seen[stays:] == library[n:] and not Counter(seen[:stays]) - Counter(library[:n])
                fair &= known2 == max(known, pos + n)
                took = seen[:stays]
        if not fair:
            wrong.append((name, "is not resolved as its text says"))
        if turn > 1 or rng.random() < 0.2:                    # on turn 1 there are many sequences, so only some are checked
            share = shares(cards, library[max(n, known - pos):])
            draws = lambda top: value(start(before + [top[0]]), kinds(top[1:]), share, goal) if top else at_random(share)
            at_random = lambda odds: sum(p * value((*start(before)[:6], start(before)[6] + Counter([k])), [], odds, goal) for k, p in odds.items())
            if name == "Brainstorm":
                whole, options = before + library[:3], {}
                for a, b in permutations(range(len(whole)), 2):
                    key = tuple(kinds((whole[a], whole[b])))
                    if key not in options:
                        options[key] = value(start([c for i, c in enumerate(whole) if i not in (a, b)]), key, share, goal)
                mine = options[tuple(kinds(took))]
            elif name == "Ponder":
                options = {top: draws(top) for top in permutations(library[:3])} | {None: at_random(shares(cards, library))}
                mine = options[took and tuple(took)]
            else:
                options = {top: draws(list(top) + below) for k in range(n + 1) for top in permutations(library[:n], k)}
                mine = options[tuple(took)]
            done["choices"] += 1
            if mine < max(options.values()) - GOOD_ENOUGH:
                wrong.append((name, "turn", turn, mine, max(options.values()), [NAMES[c] for c in before], [NAMES[c] for c in library[:3]]))
        return out

    def new_shuffle(deck, pos, state):
        old, state = Counter(int(c) for c in deck[pos:]), shuffle(deck, pos, state)
        done["libraries shuffled by a land search"] += 1
        if old != Counter(int(c) for c in deck[pos:]):
            wrong.append("a shuffle loses cards")
        return state

    sim.cast_spell, sim.shuffle_library = new_cast, new_shuffle


def games(seed, seconds=50):
    done, wrong, end = Counter(), [], time.time() + seconds
    watch(seed, done, wrong)
    while time.time() < end:
        simulate(real_deck(real_costs=True), RULE, 50, seed)
        seed += 1
        done["games"] += 50
    return done, wrong


if __name__ == "__main__":
    done, wrong = Counter(), []
    with ProcessPoolExecutor(8) as pool:
        for d, w in pool.map(games, range(1000, 9000, 1000)):
            done, wrong = done + d, wrong + w
    print(", ".join(f"{v:,} {k}" for k, v in done.most_common()))
    print("Wrong:", len(wrong), *wrong[:5], sep="\n  " if wrong else " ")
    sys.exit(bool(wrong))

"""Frank Karsten's model of a Commander game, with draw spells added.

The rules are those of "What's an Optimal Mana Curve and Land/Ramp Count for Commander?":
https://www.tcgplayer.com/content/article/What-s-an-Optimal-Mana-Curve-and-Land-Ramp-Count-for-Commander/e22caad1-b04b-4f8a-951b-a41e9f08da14/

Every card is a permanent without text, and the only thing that counts is its cost. The measure is
the *mana in play*: at the end of each turn, the cost of all the permanents in play, added up over
the turns. A 2-mana card cast on turn 2 of a game of 7 turns adds 2 x 6 = 12. Ramp and draw add
nothing by themselves: they are worth what they let you cast.
"""
import numpy as np
from numba import njit, prange

LAND, ROCK, SOL_RING, DRAW = 0, 9, 10, 11    # codes from 1 to 8 are cards of that cost
TURNS = 10
ONCE, ENGINE = 1, 2                          # draw 2 cards, or one more card in each later turn
GOLDEN = np.uint64(0x9E3779B97F4A7C15)


@njit(inline='always')
def _mix(x):
    x = (x ^ (x >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9)
    x = (x ^ (x >> np.uint64(27))) * np.uint64(0x94D049BB133111EB)
    return x ^ (x >> np.uint64(31))


@njit(inline='always')
def _shuffle(deck, start, stop, state):
    for i in range(start, stop):
        state += GOLDEN
        j = i + int(_mix(state) % np.uint64(len(deck) - i))
        deck[i], deck[j] = deck[j], deck[i]
    return state


@njit(inline='always')
def worth(cost):
    """What a permanent counts for. Karsten gives a 6-mana card 6.2; the same step goes on above it."""
    return cost + 0.2 * max(0, cost - 5)


@njit
def _open(deck, base, h, stream):
    """Karsten's mulligan. Leaves in h how many cards of each code are kept, and the library in deck[7:]."""
    for attempt in range(5):
        state = _mix(stream + np.uint64(attempt))
        deck[:] = base
        state = _shuffle(deck, 0, 7, state)
        h[:] = 0
        for k in range(7):
            h[deck[k]] += 1
        back = max(0, attempt - 1)           # the first mulligan is free
        while back > 0 and h[ROCK] > 1:
            h[ROCK] -= 1
            back -= 1
        while back > 0 and h[LAND] + h[SOL_RING] > 3 and h[LAND] > 0:
            h[LAND] -= 1
            back -= 1
        while back > 0:
            for c in (DRAW, 8, 7, 6, 5, 4, 3, 2, 1, ROCK, LAND):
                if h[c] > 0:
                    h[c] -= 1
                    break
            back -= 1
        lands, sol = h[LAND], h[SOL_RING] > 0
        if attempt == 4:
            break
        if attempt < 2:
            if (sol and 1 <= lands <= 5) or (3 - attempt <= lands <= 5 and lands + h[ROCK] <= 5):
                break
        elif 2 <= lands <= 4 or (lands == 1 and sol):
            break
    return state


@njit
def _game(deck, base, h, commander, kind, price, policy, stream, out):
    state = _open(deck, base, h, stream)
    _shuffle(deck, 7, 7 + 40, state)
    pos, lands, rocks, engines, board, total, waiting = 7, 0, 0, 0, 0.0, 0.0, True
    for turn in range(1, TURNS + 1):
        for _ in range(1 + engines):
            if pos < 47:
                h[deck[pos]] += 1
                pos += 1
        if h[LAND] > 0:
            h[LAND] -= 1
            lands += 1
        mana = start = lands + rocks
        held = lambda c: h[c] + (waiting and c == commander)
        stop = False
        if h[SOL_RING] > 0 and mana >= 1:
            h[SOL_RING] -= 1
            rocks += 2
            mana += 1
            start += 1
            stop = turn == 1
        if not stop:
            if turn <= 2 and h[ROCK] > 0 and mana >= 2:
                h[ROCK] -= 1
                rocks += 1
                mana -= 1
            n = mana
            if 3 <= turn <= 4 and h[ROCK] > 0 and 2 <= n and 1 <= n - 1 <= 8 and held(n - 1) > 0:
                h[ROCK] -= 1
                rocks += 1
                mana -= 1
            # Draw: 0 with the mana left over, 1 before the rest, 2 before the rest if few cards are left to cast
            to_cast = int(waiting)
            for c in range(1, 9):
                to_cast += h[c]
            early = policy == 1 or (policy == 2 and to_cast <= 2)
            keep_for = commander if waiting and commander <= mana else 0        # the commander goes first
            while early and h[DRAW] > 0 and mana - keep_for >= price:
                h[DRAW] -= 1
                mana -= price
                if kind == ENGINE:
                    engines += 1
                else:
                    for _ in range(2):
                        if pos < 47:
                            h[deck[pos]] += 1
                            pos += 1
            n = mana
            if n >= 3 and (n > 8 or held(n) == 0):
                a, b = 2, min(n - 2, 8)
                if held(a) > 0 and held(b) > (a == b):
                    for c in (a, b):
                        if waiting and c == commander:
                            waiting = False
                            out[2] = turn
                        else:
                            h[c] -= 1
                        board += worth(c)
                        mana -= c
            while True:
                best = 0
                for c in range(min(mana, 8), 0, -1):
                    if held(c) > 0:
                        best = c
                        break
                if best == 0:
                    break
                if waiting and best == commander:
                    waiting = False
                    out[2] = turn
                else:
                    h[best] -= 1
                board += worth(best)
                mana -= best
            while h[DRAW] > 0 and mana >= price:
                h[DRAW] -= 1
                mana -= price
                if kind == ENGINE:
                    engines += 1
                else:
                    for _ in range(2):
                        if pos < 47:
                            h[deck[pos]] += 1
                            pos += 1
            while h[ROCK] > 0 and mana >= 1 and start >= 2:
                h[ROCK] -= 1
                rocks += 1
                mana -= 1
        total += board
        if turn == 7:
            out[0] = total
    out[1] = total


@njit(parallel=True)
def _games(n, base, commander, kind, price, policy, seed):
    out = np.zeros((n, 3))
    chunk = 2048
    root = _mix(np.uint64(seed) * GOLDEN)
    for c in prange((n + chunk - 1) // chunk):
        deck, h = np.empty_like(base), np.zeros(12, dtype=np.int64)
        for i in range(c * chunk, min((c + 1) * chunk, n)):
            out[i, 2] = 99
            _game(deck, base, h, commander, kind, price, policy, _mix(root + np.uint64(i)) & ~np.uint64(15), out[i])
    return out


def mana_in_play(lands, ramp, curve, commander=4, draw=0, kind=ONCE, price=3, policy=0, n=300_000, seed=5):
    """Mean mana in play over 7 and over 10 turns, and chance (%) of the commander on its turn or before.
    `ramp` counts Sol Ring and pieces of 2 mana that give 1. `curve` is how many cards cost 1, 2, 3..."""
    curve = list(curve) + [0] * (8 - len(curve))
    codes = np.array([LAND, SOL_RING, ROCK, *range(1, 9), DRAW], dtype=np.uint8)
    base = np.repeat(codes, [lands, 1, ramp - 1, *curve, draw])
    assert len(base) == 99, f"{len(base)} cards"
    out = _games(n, base, commander, kind, price, policy, seed)
    return out[:, 0].mean(), out[:, 1].mean(), 100 * (out[:, 2] <= commander).mean()

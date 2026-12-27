"""Does another program give the same rates? The plan of today's deck, with the real text of its draw spells.

    python tests/test_one_mana_draw/independent.py

A minute and a half. The games are played in plain Python, without using lib/optimization.py or lib/draw.py: another way of reading
the decklist, of doing the mulligan, of playing the turns and of choosing what a draw spell does. Any land pays for anything
and at once, so this checks the plan and the draw spells. tests/test_color_sources/check.py does it with the mana.
At the end it compares its rates with those of the simulator, in the same conditions.
"""
import random
import sys
import time
from functools import lru_cache
from itertools import permutations
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SECONDS, PROCESSES = 80, 10
LOOKS = {"Ponder": 3, "Brainstorm": 3, "Preordain": 2, "Opt": 1}                  # cards that each spell sees
ORDER = ["Ponder", "Preordain", "Opt", "Brainstorm"]                              # with several in hand, the first one
FIVE = [*LOOKS, "Gitaxian Probe"]
BOMBS = {"Scute Swarm": 3, "Esika's Chariot": 4, "Hornet Queen": 7}               # the others cost 5
CHEAPER = {"Sylvan Offering", "Multiple Choice", "Awaken the Woods"}              # but these cost 4 on turn 4, if there is no more
NEVER = 99


def read_deck():
    """A card is (type, mana, name). The types are L, R, B, O, D (draw spell), P (Gitaxian Probe), F (Tangled Florahedron)."""
    cards = []
    for line in open(ROOT / "data/decklist.txt"):
        if line.startswith("#") or not line.strip():
            continue
        n, rest = line.strip().split(" ", 1)
        name, *tags = rest.split(" #")
        if "Commander" in tags:
            continue
        cards += int(n) * [("F", 2, name) if name == "Tangled Florahedron" else ("L", 0, name) if not tags else
                           ("B", BOMBS.get(name, 5), name) if "Bomb" in tags else ("R", 1 if name == "Sol Ring" else 2, name) if "Ramp" in tags else
                           ("P", 0, name) if name == "Gitaxian Probe" else ("D", 1, name) if name in LOOKS else ("O", 0, name)]
    assert len(cards) == 99
    return cards


DECK = read_deck()
WITHOUT = [("O", 0, "nothing") if c[2] in FIVE else c for c in DECK]


# --- Mulligan: 2 or more lands and a ramp piece, five times at most, the first one free ----------------------------
def job(c, land):
    """What a card counts as in the opening hand. Tangled Florahedron can be a land or a ramp piece."""
    return "L" if c[0] == "F" and land else "R" if c[0] == "F" else "D" if c[0] == "P" else c[0]


def mulligan(cards, rng):
    for tries in range(6):
        order = rng.sample(cards, 99)
        seven = order[:7]
        for land in (True, False) if any(c[0] == "R" for c in seven) else (False, True):
            n = {t: sum(job(c, land) == t for c in seven) for t in "ORDBL"}
            good = n["L"] >= 2 and n["R"] >= 1
            if good or not any(c[0] == "F" for c in seven):
                break
        if good:
            break
    back, out = max(tries - 1, 0), {}
    for t in "ORDBL":                          # first the cards that are not needed
        out[t] = min(back, max(n[t] - {"L": 2, "R": 1}.get(t, 0), 0))
        back -= out[t]
    for t in "ORDBL":
        more = min(back, n[t] - out[t])
        out[t], back = out[t] + more, back - more
    hand = []
    for c in sorted(seven, key=lambda c: c[0] in "FP"):
        if out[job(c, land)] > 0:
            out[job(c, land)] -= 1
        else:
            hand.append(c)
    return hand, order[7:]


# --- What an option is worth: the chance of a Bomb by turn 4, and 0.3 of the chance of having it a turn later ------
KINDS = "LRSaxbO"                              # land, ramp, Sol Ring, Bomb of 4 or less, X spell, Bomb of 5, the rest


def kind(c):
    if c[0] in "RF":
        return "S" if c[2] == "Sol Ring" else "R"
    return "L" if c[0] == "L" else "x" if c[2] in CHEAPER else ("a" if c[1] <= 4 else "b") if c[0] == "B" and c[1] <= 5 else "O"


def tally(cards):
    return tuple(sum(kind(c) == k for c in cards) for k in KINDS)


@lru_cache(None)
def end_of_turn(turn, mana, now, drop, commander, hand):
    """Play the turn. Returns the value if a Bomb is cast, and if not, the state of the next turn."""
    lands, ramp, ring, cheap, x, dear, rest = hand
    if drop and lands:
        lands, mana, now = lands - 1, mana + 1, now + 1
    while True:
        if ring and now >= 1:
            ring, now, mana = ring - 1, now + 1, mana + 2
        if not commander and now >= 4:
            commander, now = True, now - 4
        if commander and (cheap and now >= 4 or dear and now >= 5 or x and (now >= 5 or now == turn == 4)):
            return (1 + 1e-6 * (cheap + x + dear + rest > 3) if turn <= 4 else 0.3), None
        if not ramp or now < 2:
            return None, (turn + 1, mana, mana, True, commander, (lands, ramp, ring, cheap, x, dear, rest))
        ramp, now, mana = ramp - 1, now - 2, mana + 1


def with_card(state, k):
    return *state[:5], tuple(n + (x == k) for n, x in zip(state[5], KINDS))


@lru_cache(300_000)
def worth(state, known, odds):
    """`known` are the next cards, and the rest come with the frequencies of `odds`."""
    value, after = end_of_turn(*state)
    return value if after is None else 0.0 if state[0] > 4 else before_drawing(after, known, odds)


def before_drawing(state, known, odds):
    if known:
        return worth(with_card(state, known[0]), known[1:], odds)
    return sum(p * worth(with_card(state, k), (), odds) for k, p in odds)


def frequencies(cards):
    n = tally(cards)
    n = (n[0], n[1] + n[2], 0, *n[3:])                                            # Sol Ring counts as one more ramp piece
    return tuple((k, x / len(cards)) for k, x in zip(KINDS, n) if x)


def resolve(name, hand, library, seen, state, rng):
    """The next card is library[0], and the first `seen` are known. Returns the hand, the library and `seen`."""
    n = LOOKS[name]
    if name == "Brainstorm":                   # between equal options, lands and ramp go back before the rest
        cards = sorted(hand + library[:3], key=lambda c: (KINDS.index(kind(c)), {"O": 0, "B": 1}.get(c[0], 2)))
        library, best, tried = library[3:], (-1,), set()
        odds = frequencies(library)
        for second, first in permutations(range(len(cards)), 2):
            back = kind(cards[first]), kind(cards[second])
            if back not in tried:
                tried.add(back)
                left = [c for i, c in enumerate(cards) if i not in (first, second)]
                value = worth((*state, tally(left)), back, odds)
                if value > best[0] + 1e-9:
                    best = value, left, [cards[first], cards[second]]
        return best[1], best[2] + library, 2
    state = *state, tally(hand)
    if name == "Ponder":
        odds, best = frequencies(library[3:]), (-1,)
        for order in permutations(library[:3]):
            value = before_drawing(state, tuple(map(kind, order)), odds)
            if value > best[0] + 1e-9:
                best = value, list(order)
        if before_drawing(state, (), frequencies(library)) > best[0] + 1e-9:
            library = rng.sample(library, len(library))
            return hand + library[:1], library[1:], 0
        library = best[1] + library[3:]
        return hand + library[:1], library[1:], 2
    seen = max(seen, n)
    odds, below = frequencies(library[seen:]), library[n:seen]
    best = before_drawing(state, tuple(map(kind, below)), odds), []
    for m in range(1, n + 1):
        for order in permutations(library[:n], m):
            value = before_drawing(state, tuple(map(kind, [*order, *below])), odds)
            if value > best[0] + 1e-9:
                best = value, list(order)
    library = best[1] + library[n:]
    return hand + library[:1], library[1:], len(best[1]) + len(below) - 1


# --- The game --------------------------------------------------------------------------------------------------------
def game(cards, rng):
    """Whether the commander and a Bomb are in play by turn 4, and whether 3 useful cards are also left."""
    hand, library = mulligan(cards, rng)
    lands = extra = seen = 0
    commander = done = NEVER

    def count(types):
        return sum(c[0] in types for c in hand)

    def draw():
        nonlocal library, seen
        hand.append(library[0])
        library, seen = library[1:], max(seen - 1, 0)

    def play(card):
        hand.remove(card)
        return card

    def land():
        cards = [c for c in hand if c[0] == "L"]
        return bool(cards and play(cards[0]))

    def probe():
        while count("P"):
            play(next(c for c in hand if c[0] == "P"))
            draw()

    def florahedron():
        """Whether the land of turn 1 is Tangled Florahedron, that enters tapped."""
        return count("F") and (not count("L") or count("R") and (count("L") < 4 or not count("D")))

    for turn in range(1, 5):
        draw()
        # Gitaxian Probe waits for turn 2 if the mana of turn 1 is for another draw spell
        waits = turn == 1 and count("D") and count("L") and not florahedron() and all(c[2] != "Sol Ring" for c in hand)
        if not waits:
            probe()
        late, played = 0, False                # `late` is the mana that comes on the next turn
        if turn == 1 and florahedron():
            play(next(c for c in hand if c[0] == "F"))
            late, played = 1, True
        elif land():
            lands, played = lands + 1, True
        mana = lands + extra
        while True:
            if commander == NEVER and mana >= 4:
                commander, mana = turn, mana - 4
            # with 4 mana on turn 4, an X spell costs 4 too, but it goes after the others
            costs = {c: (4, 0) if c[2] in CHEAPER and mana == turn == 4 else (c[1], 1) for c in hand if c[0] == "B"}
            bombs = [c for c in costs if costs[c][0] <= mana] if commander <= turn else []
            spells = sorted((c for c in hand if c[0] == "D"), key=lambda c: ORDER.index(c[2]))
            ramp = sorted((c for c in hand if c[0] in "RF" and c[1] <= mana), key=lambda c: (c[0] == "F", c[2] in ("Explore", "Growth Spiral"), c[1]))
            if bombs:
                mana, done = mana - costs[play(max(bombs, key=costs.get))][0], min(done, turn)
            elif ramp and not (commander < turn and mana > 5 and spells):
                card = play(ramp[0])
                mana -= card[1]
                if card[2] == "Sol Ring":
                    late, extra, mana = (late + 2, extra, mana) if turn == 1 else (late, extra + 2, mana + 2)
                elif card[2] in ("Explore", "Growth Spiral"):
                    draw()
                    if land():
                        lands, mana = lands + 1, mana + 1
                else:
                    late += 1
            elif mana and spells:
                name, mana = play(spells[0])[2], mana - 1
                state = turn, lands + extra + late, mana, not played, commander < NEVER
                hand[:], library, seen = resolve(name, hand, library, seen, state, rng)
                if not waits:
                    probe()
                if not played and land():
                    lands, mana, played = lands + 1, mana + 1, True
            else:
                break
        extra += late
    return done <= 4, done <= 4 and count("OBDP") >= 3


def many_games(seed):
    """Number of games, and how many go well: with the five and without them, for each of the two rates."""
    rng, end, n, good = random.Random(seed), time.time() + SECONDS, 0, [0] * 4
    while time.time() < end:
        good = [a + b for a, b in zip(good, (*game(DECK, rng), *game(WITHOUT, rng)))]
        n += 1
    return n, *good


if __name__ == "__main__":
    with Pool(PROCESSES) as pool:
        n, *good = map(sum, zip(*pool.map(many_games, range(PROCESSES))))
    sys.path.insert(0, str(ROOT))
    from lib import optimization as sim
    sim.HORIZON = 4
    from lib.optimization import real_deck, rule_policy, simulate, summary
    rule, rates = rule_policy({"L": 2, "R": 1}, 5), []
    for change in ((), (FIVE, "OOOOO")):
        rates += summary(simulate(real_deck(*change, real_costs=True, colours=False, tapped=False), rule, 2_000_000), ("T4", "T4g3")).values()
    print(f"{n:,} games of this program, and 2,000,000 of the simulator")
    for name, a, b in zip(("plan success", "with cards left", "plan success without the five", "with cards left, without the five"), good, rates):
        p = a / n
        error = 100 * (p * (1 - p) / n) ** 0.5
        print(f"{name:35} {100 * p:.2f} (error {error:.2f})   simulator {b:.2f}   {'agree' if abs(100 * p - b) < 3.5 * error else 'DO NOT AGREE'}")

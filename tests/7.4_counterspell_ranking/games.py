"""The games of tests/5.1_ramp_ranking/pieces.py with revision 2 and its mulligan rule, looking at what is left for a counterspell on each turn.
The list is the one of 31 December 2026, the day of the ranking: two of its counterspells came in on the next day.

`_play` is taken from pieces.py as text, and a few lines are added to it. They only read the hand, the mana and the board, so the games are
the same ones: check.py compares them. The answers of the deck are never cast in our own turn, so they do not take the mana of anything else.
"""
import sys
import types
from pathlib import Path

import numpy as np

HERE, ROOT = Path(__file__).resolve().parent, Path(__file__).resolve().parents[2]
sys.path[:0] = [str(HERE.parent / "8.1_deck_changes"), str(HERE.parent / "5.1_ramp_ranking"), str(HERE.parent / "8.4_mulligan_rule"), str(ROOT)]
import pieces
from lib.mana import bits
from lib.optimization import cheapest_stay
from mulligan import NEED, RULE
from run import DECEMBER_31, deck_with

FIRST, LAST = 3, 7                                       # the turns that are written
# What is written on each of them. After the first three, the bits are those of COSTS
LOOKS = ("ALONE",           # the costs that can be paid with all the mana of the turn
         "LEFT",            # and those that can still be paid after the main play of the turn
         "PLAY",            # the main play: 1 the commander, 2 a Bomb, 0 if there is none
         "BLUES",           # blue cards in hand after it
         "ISLAND",          # whether an Island is in play
         "THERE",           # at the end of the turn: whether the commander is in play
         "CREATURES",       # the creatures in play, with the commander
         "POWER",           # the greatest power among them
         "CAST",            # the Bombs that have been cast
         "MANA",            # all the mana of the turn
         "ISLANDS",         # Islands in hand
         "TOKENS")          # Bombs that have left a blue creature
ALONE, LEFT, PLAY, BLUES, ISLAND, THERE, CREATURES, POWER, CAST, MANA, ISLANDS, TOKENS = range(len(LOOKS))
# The costs: mana, green and blue
COSTS = {"U": (1, 0, 1), "1U": (2, 0, 1), "UU": (2, 0, 2), "GU": (2, 1, 1), "2U": (3, 0, 1), "1UU": (3, 0, 2), "UUU": (3, 0, 3), "1GU": (3, 1, 1),
         "GUU": (3, 1, 2), "3U": (4, 0, 1), "2UU": (4, 0, 2), "1UUU": (4, 0, 3), "1GUU": (4, 1, 2), "GGUU": (4, 2, 2), "4U": (5, 0, 1),
         "3UU": (5, 0, 2), "4UU": (6, 0, 2), "2": (2, 0, 0)}

LOOK = '''
class Seen(NamedTuple):
    cost: np.ndarray        # one row for each of COSTS
    blue: np.ndarray        # whether each card is blue
    bodies: np.ndarray      # creatures that a Bomb leaves, without and with the commander
    power: np.ndarray       # and the greatest power among them
    island: np.ndarray      # whether each card is an Island
    token: np.ndarray       # whether a Bomb leaves a blue creature besides the commander


@in_game
def _look(hand, size, cards, seen, pool, there, island, look):
    """What can be paid with all the mana of the turn, and what can still be paid after its main play: the commander if it is not in play,
    or else any one of the Bombs in hand."""
    alone = left = play = 0
    blue = most = 0
    look[LOOK_MANA] = total(pool)
    for j in range(size):
        blue += seen.blue[hand[j]]
        look[LOOK_ISLANDS] += seen.island[hand[j]]
    for k in range(len(seen.cost)):
        if pay(pool, seen.cost[k, 0], seen.cost[k, 1], seen.cost[k, 2]).free >= 0:
            alone |= 1 << k
    if not there:
        rest = pay(pool, m.COMMANDER_MANA, cards.commander[0], cards.commander[1])
        if rest.free >= 0:
            play, most = 1, blue
            for k in range(len(seen.cost)):
                if pay(rest, seen.cost[k, 0], seen.cost[k, 1], seen.cost[k, 2]).free >= 0:
                    left |= 1 << k
    else:
        for j in range(size):
            if cards.types[hand[j]] == B:
                rest = pay_card(pool, cards, hand[j])
                if rest.free >= 0:
                    play, most = 2, max(most, blue - seen.blue[hand[j]])
                    for k in range(len(seen.cost)):
                        if pay(rest, seen.cost[k, 0], seen.cost[k, 1], seen.cost[k, 2]).free >= 0:
                            left |= 1 << k
    look[LOOK_ALONE], look[LOOK_LEFT], look[LOOK_PLAY], look[LOOK_BLUES], look[LOOK_ISLAND] = alone, left, play, most if play else blue, island


@in_game
def _play(scene, deck, hand, size, cards, extra, ramp, seen, board, state, memory, notes, out, looked):'''


def source():
    """The text of pieces.py with the lines that look."""
    text = Path(pieces.__file__).read_text(encoding="utf-8")

    def change(old, new):
        nonlocal text
        assert text.count(old) == 1, (text.count(old), old)
        text = text.replace(old, new)
    change("@in_game\ndef _play(scene, deck, hand, size, cards, extra, ramp, board, state, memory, notes, out):", LOOK)
    change("    ANY = unit(m.RAMP + m.EITHER)\n", "    ANY = unit(m.RAMP + m.EITHER)\n    crowd = strong = cast = blues = 0\n")
    change("            if untouched and turn == 6:\n", """            if untouched and LOOK_FIRST <= turn <= LOOK_LAST:
                _look(hand, size, cards, seen, pool, out[COMMANDER] < NEVER, count(board.rest, m.LAND_TYPES) & m.BLUE > 0, looked[turn - LOOK_FIRST])
            if untouched and turn == 6:
""")
    change("            if types[c] == B or types[c] == O:\n                if types[c] == B:\n", """            if types[c] == B or types[c] == O:
                if types[c] == B:
                    crowd, strong, cast = crowd + seen.bodies[c, double - 1], max(strong, seen.power[c, double - 1]), cast + 1
                    blues += seen.token[c]
""")
    change("        if turn == 4:\n            for j in range(size):\n                c = types[hand[j]]\n", """        if LOOK_FIRST <= turn <= LOOK_LAST:
            look, there = looked[turn - LOOK_FIRST], out[COMMANDER] < NEVER
            look[LOOK_THERE], look[LOOK_CREATURES], look[LOOK_CAST] = there, there + dorks + crowd, cast
            look[LOOK_POWER], look[LOOK_TOKENS] = max(strong, 2 if there else 1 if dorks else 0), blues
        if turn == 4:
            for j in range(size):
                c = types[hand[j]]
""")
    change("def _games(n, base, opening, cards, extra, ramp, keep, bottom, seed, scene=QUIET, need=0):",
           "def _games(n, base, opening, cards, extra, ramp, seen, keep, bottom, seed, scene=QUIET, need=0):")
    change("    out = np.zeros((n, COLUMNS), dtype=np.float32)\n",
           "    out = np.zeros((n, COLUMNS), dtype=np.float32)\n    looks = np.zeros((n, LOOK_LAST - LOOK_FIRST + 1, LOOK_COLUMNS), dtype=np.int32)\n")
    change("            _play(scene, deck, hand, size, cards, extra, ramp, _new_board(stream), state, memory, notes, out[i])\n    return out\n",
           "            _play(scene, deck, hand, size, cards, extra, ramp, seen, _new_board(stream), state, memory, notes, out[i], looks[i])\n"
           "    return out, looks\n")
    return text


def engine():
    """pieces.py with those lines, as another module."""
    module = types.ModuleType("counterspell_games")
    module.__file__ = pieces.__file__
    module.__dict__.update({f"LOOK_{name}": k for k, name in enumerate(LOOKS)}, LOOK_COLUMNS=len(LOOKS), LOOK_FIRST=FIRST, LOOK_LAST=LAST)
    sys.modules[module.__name__] = module
    exec(compile(source(), module.__name__, "exec"), module.__dict__)
    return module


def names_of(cards):
    """The name of each card of `deck_with(DECEMBER_31)`, in the order of make_deck in pieces.py."""
    names = [c["name"] for c in pieces.library.load_deck()[0]]
    ramp = [new for _, new in DECEMBER_31 if new in pieces.PIECES]
    rest = [new for _, new in DECEMBER_31 if new not in pieces.PIECES]
    inside = len(cards.types) - len(names) - len(ramp) - len(rest)
    return names + ramp + [""] * inside + rest


# Creatures that each Bomb leaves in the round after it is cast, without and with the commander, and the greatest power among them. They are
# those of tests/6.1_bomb_ranking. Access Denied and Spell Swindle wait for a spell of a rival, so they leave none in our own turn
BOMBS = {
    "Access Denied": (0, 0, 0, 0), "Spell Swindle": (0, 0, 0, 0), "Applied Geometry": (1, 2, 6, 6), "Awaken the Woods": (3, 6, 1, 1),
    "Biowaste Blob": (1, 1, 1, 1), "Esika's Chariot": (2, 4, 2, 2), "Garruk, Curse Breaker": (1, 2, 4, 4), "Invoke the Ancients": (2, 4, 4, 4),
    "Irenicus's Vile Duplication": (1, 2, 2, 2), "Multiple Choice": (1, 2, 4, 4), "Multiversal Recruitment": (1, 2, 2, 2),
    "Nissa, Ascended Animist": (1, 2, 4, 4), "Octomancer": (2, 3, 8, 8), "Overlord of the Hauntwoods": (1, 1, 6, 6),
    "Pest Infestation": (4, 8, 1, 1), "Quantum Misalignment": (1, 2, 2, 2), "Scute Swarm": (1, 1, 1, 1), "Sicarian Infiltrator": (2, 3, 1, 1),
    "Springleaf Parade": (3, 6, 1, 1), "Sylvan Offering": (5, 10, 4, 4), "Tendershoot Dryad": (3, 5, 2, 2), "The Earth King": (2, 3, 4, 4),
    "Vivien, Monsters' Advocate": (1, 2, 3, 3)}
# Those that leave a blue creature, besides the commander: copies of the commander, and tokens or bodies that are blue
BLUE_TOKENS = {"Irenicus's Vile Duplication", "Multiple Choice", "Multiversal Recruitment", "Octomancer", "Quantum Misalignment", "Sicarian Infiltrator"}
BLUE_CARDS = {
    "Access Denied", "An Offer You Can't Refuse", "Applied Geometry", "Combine Chrysalis", "Counterspell", "Cyclonic Rift", "Gitaxian Probe",
    "Irenicus's Vile Duplication", "Koma, Cosmos Serpent", "Mana Leak", "Multiple Choice", "Multiversal Recruitment", "Negate", "Octomancer", "Ponder",
    "Portent", "Preordain", "Quantum Misalignment", "Rhystic Study", "Season of Weaving", "Serum Visions", "Sicarian Infiltrator",
    "Sink into Stupor", "Spell Swindle", "Three Steps Ahead"}
# They wait for a play of a rival, so they are not cast in our own turn
ANSWERS = ("An Offer You Can't Refuse", "Counterspell", "Mana Leak", "Negate", "Three Steps Ahead", "Beast Within", "Cyclonic Rift", "Heroic Intervention")


def play(n, seed, held=True):
    """`n` games of revision 2 with the owner's mulligan: what pieces.py writes of each one, and [game, turn, LOOKS]. With `held` False, the
    answers are cast like any other card, as in pieces.py."""
    base, opening, cards, extra, ramp = deck_with(DECEMBER_31)
    names = names_of(cards)
    deck = {names[c] for c in set(base.tolist())}
    assert {names[c] for c in set(base.tolist()) if cards.types[c] == pieces.B} == set(BOMBS) and BLUE_CARDS | set(ANSWERS) <= deck
    cost = cards.cost.copy()
    if held:
        cost[[names.index(name) for name in ANSWERS]] = 31
    of_bomb = lambda k: np.array([BOMBS.get(name, (0,) * 4)[k:k + 2] for name in names])
    whether = lambda chosen: np.array([int(name in chosen) for name in names])
    game = engine()
    seen = game.Seen(np.array(list(COSTS.values())), whether(BLUE_CARDS), of_bomb(0), of_bomb(2), whether({"Island", "Breeding Pool"}), whether(BLUE_TOKENS))
    return game._games(n, base, cheapest_stay(opening), cards._replace(cost=cost), extra, ramp, seen, *RULE, seed, pieces.SIMULATOR._replace(turns=LAST),
                       bits(NEED))

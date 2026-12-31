"""The turns of a game with any ramp piece of 2 mana or less.

lib/ only knows the ramp whose land or mana comes at once. Here there are also pieces that wait (Search for Tomorrow), that
need something in play (Utopia Sprawl, Edge of Autumn) or that leave an ability to be paid later. There are also spells with a
land on the other face, like Sink into Stupor, for tests/8.2_new_categories. The turns are those of
tests/5.2_landfall_ramp/late_game.py: the plan until turn 4, and then the most expensive threat first. run.py, one_mana.py
and one_and_two.py, in this folder, use it, and so do the three tests of step 8.
"""
import sys
from pathlib import Path
from typing import NamedTuple

import numpy as np
from numba import njit, prange

HERE, ROOT = Path(__file__).parent, Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.append(str(ROOT / "tests" / "5.2_landfall_ramp"))
from late_game import RULE, Extra, _threat, late_deck
from lib import cards as library
from lib import mana as m
from lib.compiled import in_game
from lib.draw import LAST, LIBRARY, cast_free, cast_spell, new_notes, shuffle, shuffle_library
from lib.mana import (DRAW_SPELL, GOLDEN, Board, _mix, best_land, cast_ramp, choose_ramp, count, dearest, fact, find_plays, lands_of_hand,
                      look_ahead, mana_with_land, new_memory, pay, pay_card, pay_commander, price, put_best_land, put_land, sources, start_turn,
                      total, turn_mana, unit)
from lib.optimization import (B, COST_BOMB, D, DIGS, FREE_DRAW, HAND_INDEX, L, O, R, RAMP_LAND, _draw_spell, _new_board, _open, _ramp_land,
                              _turn_1_draw, count_type, leave, rule_policy)

NEVER, MILLION = 99, 1_000_000


class Scene(NamedTuple):
    """How long the game is, and what a threat counts if it is cast on each turn. Only a creature can be cast on turn 1."""
    turns: int
    wipe: int               # the opponents destroy all the creatures after this turn, or 0
    weights: np.ndarray
    bombs_first: bool = False         # from turn 5 on, the order of lib.optimization: Bombs, then ramp up to five mana, and then Others


QUIET = Scene(6, 0, np.array((0.0, 2.2, 1.8, 1.4, 1.0, 0.6, 0.2, 0.0, 0.0)))
# After a board wipe the game lasts two turns more, and what was cast before only counts for the attacks that it made
WIPE_5 = Scene(8, 5, np.array((0.0, 1.6, 1.2, 0.8, 0.4, 0.0, 1.0, 0.6, 0.2)))
WIPE_4 = Scene(7, 4, np.array((0.0, 1.2, 0.8, 0.4, 0.0, 1.0, 0.6, 0.2, 0.0)))
SIMULATOR = QUIET._replace(bombs_first=True)          # the same games as lib.optimization, up to turn 6
TODAY = rule_policy({"L": 2, "R": 1}, 5)
# From FIRST_CAST to DRAW1 they are only for one_mana.py: what is cast first on turn 1 (1 the piece, 2 a draw card, if both are in
# hand and Sol Ring is not), the lands in hand on turn 1, the other ramp pieces, and the draw cards of 1 mana. MANA6 is the mana of
# turn 6. HAND to BOMBS4 are those of lib.optimization. BODIES are the creatures that the pieces leave in play, x the same weights.
# BLUE5 is the blue mana of turn 5, if all of it is kept for a counterspell
(DONE, COMMANDER, USEFUL4, PRESSURE, MINE, FIRST_CAST, LANDS1, RAMP1, DRAW1, MANA6, HAND, BOMBS6, LANDS4, BOMBS4, BODIES, BLUE5, COLUMNS) = range(17)


def search(cost, finds="basic", ready=False):
    return {"cost": cost, "rule": "search", "finds": finds, "ready": ready}


def source(cost, makes, ready):
    return {"cost": cost, "rule": "source", "makes": makes, "ready": ready}


# Mana value and what each piece does. The third is the ability that puts the land, if it has to be paid apart
FIRST = {"rule": "source", "makes": "", "ready": False}
PIECES = {
    "Nature's Lore": (2, search("G", "G", True)), "Three Visits": (2, search("G", "G", True)), "Farseek": (2, search("G", "U")),
    "Rampant Growth": (2, search("G")), "Shared Roots": (2, search("G")), "Emergent Sequence": (2, search("G")),
    "Into the North": (2, search("G")), "Edge of Autumn": (2, search("G")), "Sakura-Tribe Elder": (2, search("G")),
    "Glimpse the Core": (2, search("G", "G")), "Planar Genesis": (2, {"cost": "GU", "rule": "top four", "ready": False}),
    "Khalni Heart Expedition": (2, FIRST | {"cost": "G"}, (0, search(""))),
    "Studious First-Year": (1, FIRST | {"cost": "G"}, (2, search("G"))), "Font of Fertility": (1, FIRST | {"cost": "G"}, (2, search("G"))),
    "Diligent Farmhand": (1, FIRST | {"cost": "G"}, (2, search("G"))), "Embodiment of Spring": (1, FIRST | {"cost": "U"}, (2, search("G"))),
    "Neverwinter Dryad": (1, FIRST | {"cost": "G"}, (2, search("", "G"))), "Wayfarer's Bauble": (1, FIRST | {"cost": ""}, (2, search(""))),
    "Dawntreader Elk": (2, FIRST | {"cost": "G"}, (1, search("G"))),
    "Search for Tomorrow": (1, FIRST | {"cost": "G"}, (0, search("", ready=True))),       # always suspended for {G}
    "Sol Ring": (1, source("", "", True)),
    # to compare: a land from the hand, and mana that is not a land
    "Explore": (2, {"cost": "G", "rule": "from hand", "ready": True}), "Growth Spiral": (2, {"cost": "GU", "rule": "from hand", "ready": True}),
    "Utopia Sprawl": (1, source("G", "U", True)), "Birds of Paradise": (1, source("G", "GU", False)),
    "Llanowar Elves": (1, source("G", "G", False)), "Arcane Signet": (2, source("", "GU", True)),
    "Fertile Ground": (2, source("G", "GU", False)),
    # only for one_and_two.py
    "Wild Growth": (1, source("G", "G", True)), "Delighted Halfling": (1, source("G", "", False)),
    "Joraga Treespeaker": (1, FIRST | {"cost": "G"}, (2, source("G", "G", True))),
    "Sylvan Caryatid": (2, source("G", "GU", False)), "Bloom Tender": (2, source("G", "G", False)),
    "Fanatic of Rhonas": (2, source("G", "G", False)), "Lotus Cobra": (2, {"cost": "G", "rule": "landfall", "makes": "GU", "ready": True}),
    "Shimmerwilds Growth": (2, source("G", "U", False)), "Wolfwillow Haven": (2, source("G", "G", False)),
    # only for test 5.4: ramp that is, or makes, a creature or a token
    "Nest Invader": (2, FIRST | {"cost": "G"}), "Prosperous Innkeeper": (2, FIRST | {"cost": "G"}), "Gala Greeters": (2, FIRST | {"cost": "G"}),
    "Gilded Goose": (1, FIRST | {"cost": "G"}), "Badgermole Cub": (2, source("G", "G", False)), "Wall of Roots": (2, source("G", "G", True)),
    "Tender Wildguide": (2, source("G", "GU", False)), "Twitching Doll": (2, source("G", "GU", False)),
    "Paradise Druid": (2, source("G", "GU", False)), "Leafkin Druid": (2, source("G", "G", False)),
    "Biomechan Engineer": (2, FIRST | {"cost": "GU"}, (2, search(""))), "Sami's Curiosity": (1, FIRST | {"cost": "G"}, (2, search(""))),
    "Coiling Oracle": (2, FIRST | {"cost": "GU"}), "Sidequest: Raise a Chocobo": (2, FIRST | {"cost": "G"}),
    "Springleaf Drum": (1, FIRST | {"cost": ""}), "Jaspera Sentinel": (1, FIRST | {"cost": "G"}), "Cryptolith Rite": (2, FIRST | {"cost": "G"}),
}
REFERENCE = list(PIECES)[21:28]
WAITS = {"Embodiment of Spring", "Joraga Treespeaker"}                      # {T} of a creature
BASIC_FOREST = {"Glimpse the Core", "Neverwinter Dryad"}                    # not Breeding Pool
# What dies in a board wipe. The land of Emergent Sequence is a creature. Sakura-Tribe Elder has already been sacrificed
CREATURES = {"Birds of Paradise", "Llanowar Elves", "Delighted Halfling", "Joraga Treespeaker", "Sylvan Caryatid", "Bloom Tender",
             "Fanatic of Rhonas", "Lotus Cobra", "Emergent Sequence", "Ilysian Caryatid", "Twitching Doll", "Tangled Florahedron", "Badgermole Cub",
             "Wall of Roots", "Tender Wildguide", "Paradise Druid", "Leafkin Druid", "Jaspera Sentinel"}
# What a piece does besides a land or a mana each turn, for the turns of `_play`. The tokens are twice as many with the commander in play
(TREASURE, SPAWN, FOOD, GREETERS, CUB, LANDER, OFFSPRING, DOLL, TOP_CARD, HELPER, SICK_HELPER, RITE) = range(1, 13)
ROLES = {"Prosperous Innkeeper": TREASURE, "Nest Invader": SPAWN, "Gilded Goose": FOOD, "Gala Greeters": GREETERS, "Badgermole Cub": CUB,
         "Biomechan Engineer": LANDER, "Sami's Curiosity": LANDER, "Tender Wildguide": OFFSPRING, "Twitching Doll": DOLL,
         "Coiling Oracle": TOP_CARD, "Springleaf Drum": HELPER, "Jaspera Sentinel": SICK_HELPER, "Cryptolith Rite": RITE}
NO_MANA = {TREASURE, SPAWN, FOOD, GREETERS, TOP_CARD, HELPER, SICK_HELPER, RITE}        # they do not make a mana each turn by themselves
# The creatures that each piece leaves in play, and the creature tokens. Sakura-Tribe Elder is sacrificed at once. The land of
# Badgermole Cub and the one of Emergent Sequence are creatures too
BODY = dict.fromkeys(CREATURES | {"Nest Invader", "Prosperous Innkeeper", "Gala Greeters", "Gilded Goose", "Biomechan Engineer",
                                  "Coiling Oracle", "Studious First-Year"}, 1) | {"Badgermole Cub": 2}
TOKEN = {"Nest Invader": 1, "Sidequest: Raise a Chocobo": 1}
BOMB_BODIES = 3         # creatures that a Bomb gives to Cryptolith Rite, at least


class Ramp(NamedTuple):
    slot: int               # the piece that is measured
    quest: int              # the search of Khalni Heart Expedition, or -1
    suspended: int          # the search of Search for Tomorrow, two turns after it is paid, or -1
    dead: int               # a card that cannot be cast
    ability: np.ndarray     # the ability that a piece leaves, as another card, or -1
    waits: np.ndarray       # it cannot be used until the next turn
    basic: np.ndarray       # it only finds basic lands of its type
    few_lands: np.ndarray   # it needs four lands or fewer
    creature: np.ndarray    # its mana is lost in a board wipe
    forest: np.ndarray      # it needs a Forest in play (Utopia Sprawl)
    asleep: int             # a card that cannot be cast, for the piece that waits for a Forest
    halfling: int           # Delighted Halfling: its mana has any colour for the commander
    tender: int             # Bloom Tender: another mana with the commander in play
    animated: int           # Emergent Sequence
    draw_first: bool        # with the piece and a draw card of 1 mana on turn 1, the draw card goes first
    quest_card: int         # Khalni Heart Expedition and Search for Tomorrow, or -1
    suspended_card: int
    forest_card: int
    face: np.ndarray        # the land on the other face of a spell, as another card, or -1
    spell: np.ndarray       # and the spell of each of those lands, or -1
    faces: bool             # whether there is any
    role: np.ndarray        # one of ROLES, or 0
    body: np.ndarray        # BODY
    token: np.ndarray       # TOKEN


def special(piece):
    """What is not in PIECES."""
    return tuple(piece in group for group in (WAITS, BASIC_FOREST, CREATURES)) + tuple(
        piece == name for name in ("Edge of Autumn", "Utopia Sprawl", "Delighted Halfling", "Bloom Tender", "Emergent Sequence"))


def spell_land(colour, cost):
    """A spell of that cost with a land of that colour on the other face, that enters untapped, for the `swaps` of `make_deck`. In
    hand it is one of the Others."""
    return "spell-land", colour, cost


def make_deck(piece, cut="Explore", without=(), counts=True, more=(), swaps=((), ())):
    """The deck with a piece, or None for a card that does nothing, in the place of `cut`. The cards of `without` do nothing.
    `more` are pairs of a card that leaves and the piece that takes its place, and `swaps` the other changes: the cards that
    leave and the ones that take their places, as in `real_deck`, or a `spell_land`. Without `counts`, the first piece is not one
    of the ramp pieces that a hand needs to be kept."""
    def card(name, value, mana):
        return {"name": name, "cmc": value, "type_line": "", "simulation_category": "Ramp", "category": "Ramp", "tags": [], "mana": mana}
    nothing = (31, FIRST | {"cost": ""})
    pieces = [piece] + [new for _, new in more]
    names = [c["name"] for c in library.load_deck()[0]]
    first = len(names)
    # the pieces, the ability of each one that has it, and two cards that cannot be cast: only the first are in the deck
    new = [card(f"piece {k}", *(PIECES[p][:2] if p else nothing)) for k, p in enumerate(pieces)]
    with_ability = [k for k, p in enumerate(pieces) if p and len(PIECES[p]) > 2]
    if 0 not in with_ability:
        with_ability = [0] + with_ability
    new += [card(f"ability {k}", *(PIECES[pieces[k]][2] if pieces[k] and len(PIECES[pieces[k]]) > 2 else nothing)) for k in with_ability]
    faces = [a for a in swaps[1] if a[0] == "spell-land"]
    lands = [{"name": f"face {k}", "cmc": 0, "type_line": "Land", "simulation_category": "Land", "category": "Land", "tags": [],
              "mana": {"makes": colour, "enters": "untapped"}} for k, (_, colour, _) in enumerate(faces)]
    new += lands + [card("dead", *nothing), card("asleep", *nothing)]
    gone = {cut, *without, *(old for old, _ in more), *swaps[0]}
    spare = [n for n in names if n not in gone and n not in ("Forest", "Island")][:len(new) - len(pieces)]
    real = library.load_candidates
    library.load_candidates = lambda: real() | {c["name"]: c for c in new}
    try:
        add = [c["name"] for c in new]
        if piece is None:
            add[0] = "O"
        deck, info, extra = late_deck([cut, *(old for old, _ in more), *spare, *without, *swaps[0]],
                                      add + ["O"] * len(without) + [("O", a[2], a[1]) if a in faces else a for a in swaps[1]])
    finally:
        library.load_candidates = real
    ability_of = {k: first + len(pieces) + i for i, k in enumerate(with_ability)}
    dead = first + len(new) - 2
    for k, name in enumerate(spare, first + len(pieces)):
        deck[deck == k] = names.index(name)
    n = len(info.types)
    flags = {f: np.zeros(n, dtype=np.bool_) for f in ("waits", "basic", "few_lands", "creature", "forest")}
    role, body, token = np.zeros(n, dtype=np.int64), np.zeros(n, dtype=np.int64), np.zeros(n, dtype=np.int64)
    ability, single = np.full(n, -1), dict.fromkeys(("quest", "suspended", "halfling", "tender", "animated"), -1)
    for k, name in enumerate(names):
        flags["creature"][k] = name in CREATURES
        if name == "Bloom Tender":
            raise NotImplementedError(name)
    for k, p in enumerate(pieces):
        slot = first + k
        if p is None:
            continue
        info.gives[slot] = 0 if k in ability_of and len(PIECES[p]) > 2 else 2 if p == "Sol Ring" else 1
        info.digs[slot] = p in DIGS
        role[slot], body[slot], token[slot] = ROLES.get(p, 0), BODY.get(p, 0), TOKEN.get(p, 0)
        if role[slot] in NO_MANA or p == "Sidequest: Raise a Chocobo":
            info.gives[slot] = 0
        end = ability_of[k] if len(PIECES[p]) > 2 else slot
        flags["basic"][end], flags["creature"][end] = p in BASIC_FOREST, p in CREATURES
        flags["few_lands"][slot], flags["forest"][slot] = p == "Edge of Autumn", p == "Utopia Sprawl"
        if p == "Joraga Treespeaker":
            info.gives[end] = 2
        if p == "Khalni Heart Expedition":
            single["quest"] = end
        elif p == "Search for Tomorrow":
            single["suspended"] = end
        elif end != slot:
            ability[slot], flags["waits"][slot] = end, p in WAITS
        for name, field in (("Delighted Halfling", "halfling"), ("Bloom Tender", "tender"), ("Emergent Sequence", "animated")):
            if p == name:
                single[field] = slot
    # the suspended card and the one of Khalni Heart Expedition are the ones whose search is that
    owner = {f: next((first + k for k, p in enumerate(pieces) if p == name), -1)
             for f, name in (("quest", "Khalni Heart Expedition"), ("suspended", "Search for Tomorrow"))}
    ramp = Ramp(first, single["quest"], single["suspended"], dead, ability, flags["waits"], flags["basic"], flags["few_lands"],
                flags["creature"], flags["forest"], dead + 1, single["halfling"], single["tender"], single["animated"], False,
                owner["quest"], owner["suspended"],
                next((first + k for k, p in enumerate(pieces) if p == "Utopia Sprawl"), -1), np.full(n, -1), np.full(n, -1), bool(faces), role, body, token)
    types, table = info.types.copy(), info.mana.copy()
    if not counts:
        types[first] = O
    spells = [n - len(swaps[1]) + k for k, a in enumerate(swaps[1]) if a in faces]
    for spell, land in zip(spells, range(dead - len(faces), dead)):
        ramp.face[spell], ramp.spell[land] = land, spell
        types[spell], table[spell] = L, info.mana[land]         # for the mulligan it is a land
    return deck, info._replace(types=types, mana=table), info, extra, ramp


@in_game
def _only(column, bits, n, memory, or_all=True):
    """Leave in `memory` only the lands that have some of those bits in a column. If there are none, all of them stay with `or_all`."""
    kept, some = np.int64(0), False
    for k in range(n):
        some |= fact(memory.facts[memory.options[k, m.CARD]], column) & bits > 0
    if or_all and not some:
        return n
    for k in range(n):
        if fact(memory.facts[memory.options[k, m.CARD]], column) & bits > 0:
            for i in range(m.SEARCHED + 1):
                memory.options[kept, i] = memory.options[k, i]
            kept += 1
    return kept


@in_game
def _find(c, deck, pos, board, ramp, memory):
    """Leave in `memory` the lands that a search finds, and return how many options there are."""
    n = m._add_options(np.int64(0), np.int64(-1), c, not fact(memory.facts[c], m.READY), deck, pos, board, memory)
    if not ramp.basic[c]:
        return n
    return _only(m.BASIC, 1, n, memory, False)


@in_game
def _turn_over(hand, size, other):
    """Change the spell-lands of the hand to the other face. Returns how many there are."""
    n = 0
    for k in range(size):
        if other[hand[k]] >= 0:
            hand[k] = other[hand[k]]
            n += 1
    return n


@in_game
def _this_turn(n, hand, size, deck, pos, cards, board, pool, untouched, commander, memory):
    """Value of what can be cast this turn with the best of the `n` lands of `memory`, or -1 without lands."""
    if n == 0:
        return -1.0
    k, options = best_land(n, hand, size, deck, pos, cards, board, pool, untouched, commander, memory), memory.options
    after, rest = put_land(board, pool, memory.facts[options[k, m.CARD]], options[k, m.COLOUR], options[k, m.FORCED] > 0)
    used = 1 << options[k, m.PLACE] if options[k, m.PLACE] >= 0 else 0
    return look_ahead(0, after, turn_mana(after) if untouched else rest, commander, used, find_plays(hand, size, cards, memory))


@in_game
def _spell_as_land(lands, hand, size, deck, pos, cards, board, pool, untouched, commander, ramp, memory):
    """Whether a spell-land is the land of the turn: if there is no other in hand, or if with the others the commander, a Bomb or a
    ramp piece would have to wait. Returns how many lands there are to choose from in `memory`. If they are spell-lands, the ones
    of the hand are left as lands."""
    value = _this_turn(lands, hand, size, deck, pos, cards, board, pool, untouched, commander, memory)
    if _turn_over(hand, size, ramp.face) == 0:
        return lands
    n = kept = lands_of_hand(hand, size, deck, pos, board, memory)
    for k in range(n - 1, -1, -1):             # only the spell-lands
        if ramp.spell[memory.options[k, m.CARD]] < 0:
            kept -= 1
            for i in range(m.SEARCHED + 1):
                for j in range(k, kept):
                    memory.options[j, i] = memory.options[j + 1, i]
    if _this_turn(kept, hand, size, deck, pos, cards, board, pool, untouched, commander, memory) > value + DRAW_SPELL:
        return kept
    _turn_over(hand, size, ramp.spell)
    return lands_of_hand(hand, size, deck, pos, board, memory)


@in_game
def _with_shots(pool, shots, spawns, n):
    """The mana with `n` of the tokens that are sacrificed for one: first the ones that make colourless mana."""
    a = min(n, spawns)
    return m.add(m.add(pool, 0, a), m.EITHER, min(n - a, shots))


@in_game
def _play(scene, deck, hand, size, cards, extra, ramp, board, state, memory, notes, out):
    """The turns of `_play` in tests/5.2_landfall_ramp/late_game.py, with the ramp pieces of `Ramp`."""
    types = cards.types
    pos, known = np.int64(7), np.int64(0)      # `known` is up to where the library is known, as in lib.optimization
    due = NEVER                                # turn when the last counter of Search for Tomorrow is removed
    waiting, quest = -1, -1                    # an ability that cannot be used until next turn, and counters of Khalni Heart Expedition
    out[DONE] = out[COMMANDER] = NEVER
    first, wiped, moving = NEVER, False, False              # the first time that the commander was cast; an Emergent Sequence
    lost, lost_lands, cobras, halflings, tenders = 0, 0, 0, 0, 0      # what a board wipe would take
    shots, spawns, soon = 0, 0, 0              # tokens to sacrifice for a mana: of any colour, colourless, and those of the next turn
    greeters, cubs, dorks, others = 0, 0, 0, 0                # in play: also the creatures that make mana, and the ones that do not
    idle, helped, rites, doll = 0, 0, 0, 0     # Springleaf Drum without a creature, and with one; and the turn of Twitching Doll
    ANY = unit(m.RAMP + m.EITHER)
    for turn in range(1, scene.turns + 1):
        late, place = turn > 4, LAST + 1
        now_, later_, rest_ = start_turn(board)
        owed = count(rest_, m.OWED)
        board = Board(now_, later_, rest_ - unit(m.OWED) * owed)
        if scene.wipe > 0 and turn == scene.wipe + 1:
            board = Board(board.now - lost, board.later, board.rest - unit(m.COBRAS) * cobras - unit(m.LANDS) * lost_lands)
            first, wiped, halflings, tenders = out[COMMANDER], True, 0, 0
            out[COMMANDER] = NEVER
            greeters, cubs, dorks, others, spawns, doll, idle, helped = 0, 0, 0, 0, 0, 0, helped, 0
        shots, soon, greeted = shots + soon, 0, False
        if doll > 0 and turn == 5 and out[COMMANDER] < NEVER and turn - 1 - doll > 0:      # a Spider for each turn that it made mana
            board, lost = Board(board.now - ANY, board.later, board.rest), lost - ANY
            out[BODIES] += scene.weights[turn] * (2 * (turn - 1 - doll) - 1)
            doll, dorks = 0, dorks - 1
        for k in range(size):
            if hand[k] == ramp.asleep:
                hand[k] = ramp.forest_card
        for _ in range(1 + owed):
            hand[size] = deck[pos]
            size, pos = size + 1, pos + 1
        if turn == 1:
            for j in range(size):
                out[MINE] += hand[j] == ramp.slot
                out[LANDS1] += types[hand[j]] == L
                out[DRAW1] += types[hand[j]] == D
                out[RAMP1] += (types[hand[j]] == R or types[hand[j]] == RAMP_LAND) and hand[j] != ramp.slot
        if waiting >= 0:
            hand[size] = waiting
            size, waiting = size + 1, -1
        if turn == 1 and count_type(hand, size, types, FREE_DRAW) > 0:           # Gitaxian Probe may wait for turn 2
            place = _turn_1_draw(hand, size, deck, pos, cards, board, memory)
        size, pos, known, board = cast_free(hand, size, deck, pos, known, cards, board, place)

        played = False
        if turn == 1:                          # Tangled Florahedron as a land, as in lib.optimization
            j = _ramp_land(hand, size, types)
            if j >= 0:
                board = Board(board.now, board.later + unit(cards.mana[hand[j], m.MAKES]), board.rest + unit(m.LANDS))
                size, played = leave(hand, size, j), True
        pool, untouched = turn_mana(board), True
        if due == turn:                        # before the land of the turn
            lands = _find(ramp.suspended, deck, pos, board, ramp, memory)
            if lands > 0:
                size, pos, board, pool, state = put_best_land(lands, hand, size, deck, pos, cards, board, pool, untouched,
                                                              out[COMMANDER] < NEVER or wiped, state, memory)
                state, known = shuffle_library(deck, pos, state), 0
        hold, both = False, False
        if turn == 1 and out[MINE] > 0 and cards.cost[ramp.slot] == 1:
            ring = False
            for j in range(size):
                both |= types[hand[j]] == D
                ring |= cards.gives[hand[j]] == 2
            both &= not ring
        if both and ramp.draw_first:           # the land is chosen for the draw card, as if the piece were not in hand
            aside = 0
            for j in range(size - 1, -1, -1):
                if hand[j] == ramp.slot:
                    size, aside = leave(hand, size, j), aside + 1
            n = np.int64(0) if played else lands_of_hand(hand, size, deck, pos, board, memory)
            if n > 0:
                after, mana = mana_with_land(n, hand, size, deck, pos, cards, board, memory)
                hold = _draw_spell(hand, size, cards, after, mana) >= 0
                if hold:
                    n = lands_of_hand(hand, size, deck, pos, board, memory)
                    size, pos, board, pool, state = put_best_land(n, hand, size, deck, pos, cards, board, pool, untouched,
                                                                  False, state, memory)
                    played = True
            for _ in range(aside):
                hand[size] = ramp.slot
                size += 1
        lands = 0 if played else lands_of_hand(hand, size, deck, pos, board, memory)
        if ramp.faces and not played and (turn < 6 or sources(board) < COST_BOMB):
            lands = _spell_as_land(lands, hand, size, deck, pos, cards, board, pool, untouched, out[COMMANDER] < NEVER or wiped, ramp, memory)
        played |= lands > 0
        if lands > 0 and turn < 3 and not count(board.rest, m.LAND_TYPES) & (m.GREEN | m.YAVIMAYA):
            for k in range(size):
                if ramp.forest[hand[k]]:       # a Forest goes first, if there is one
                    lands = _only(m.TYPES, m.GREEN, lands, memory)
                    break
        while True:
            while lands > 0:
                entered, before, had = count(board.rest, m.FALLS), pos, board.now + board.later
                size, pos, board, pool, state = put_best_land(lands, hand, size, deck, pos, cards, board, pool, untouched,
                                                              out[COMMANDER] < NEVER or wiped, state, memory)
                lands, entered = 0, count(board.rest, m.FALLS) - entered
                if moving:
                    lost, lost_lands, moving = lost + board.now + board.later - had, lost_lands + 1, False
                if pos > before and known > before:
                    state, known = shuffle_library(deck, pos, state), 0
                if quest >= 0:
                    quest += entered
                    if quest >= 3:             # two lands, one after the other: the second time, `quest` is -1
                        quest, lands = -2, _find(ramp.quest, deck, pos, board, ramp, memory)
                elif quest == -2:
                    quest, lands = -1, _find(ramp.quest, deck, pos, board, ramp, memory)
            if ramp.faces:
                _turn_over(hand, size, ramp.spell)
            if untouched and turn == 6:
                out[MANA6] = total(pool)
            if untouched and turn == 5:
                _, _, blue, both = m.untapped(pool)
                out[BLUE5] = blue + both
            if total(pool) == 0:
                break
            untouched = False
            if out[COMMANDER] == NEVER:
                tax = 2 if wiped and first < NEVER else 0
                rest = pay(m.any_colour(pool) if halflings > 0 and pool.free > 0 else pool, m.COMMANDER_MANA + tax,
                           cards.commander[0], cards.commander[1])
                used = 0
                while rest.free < 0 and used < shots + spawns:
                    used += 1
                    rest = pay(_with_shots(pool, shots, spawns, used), m.COMMANDER_MANA + tax, cards.commander[0], cards.commander[1])
                if rest.free >= 0:
                    out[COMMANDER] = turn
                    pool = rest
                    out[PRESSURE] += scene.weights[turn] * m.COMMANDER_MANA
                    board = Board(board.now, board.later + unit(m.RAMP + m.BLUE) * tenders, board.rest)
                    lost += unit(m.RAMP + m.BLUE) * tenders
                    a = min(used, spawns)
                    spawns, shots = spawns - a, shots - (used - a)
                    out[BODIES] -= scene.weights[turn] * a
                    others += 1
                    if greeters > 0 and not greeted:
                        soon, greeted = soon + 2 * greeters, True
                    gain = idle + rites
                    if gain > 0:
                        board, lost = Board(board.now, board.later + ANY * gain, board.rest), lost + ANY * gain
                        pool, idle, helped = m.add(pool, m.EITHER, idle), 0, helped + idle
            j, ready = -1, out[COMMANDER] <= turn or wiped       # after a board wipe, a Bomb does not wait for the commander
            if scene.bombs_first:
                j = dearest(hand, size, cards, B, pool) if ready else -1
            elif ready and not (late and sources(board) < COST_BOMB):
                j = _threat(hand, size, cards, extra, pool, turn, False)
            if j < 0 and ready and shots + spawns > 0 and not (late and sources(board) < COST_BOMB):
                for used in range(1, shots + spawns + 1):
                    more = _with_shots(pool, shots, spawns, used)
                    j = dearest(hand, size, cards, B, more) if scene.bombs_first else _threat(hand, size, cards, extra, more, turn, False)
                    if j >= 0:
                        a = min(used, spawns)
                        pool, spawns, shots = more, spawns - a, shots - (used - a)
                        out[BODIES] -= scene.weights[turn] * a
                        break
            # with mana to look for a Bomb and cast it, draw spells go before ramp
            look = out[COMMANDER] < turn and total(pool) > COST_BOMB and _draw_spell(hand, size, cards, board, pool) >= 0
            if not count(board.rest, m.LAND_TYPES) & (m.GREEN | m.YAVIMAYA):
                for k in range(size):
                    if ramp.forest[hand[k]]:
                        hand[k] = ramp.asleep
            else:
                for k in range(size):
                    if hand[k] == ramp.asleep:
                        hand[k] = ramp.forest_card
            if count(board.rest, m.LANDS) > 4:  # Edge of Autumn does nothing with five lands
                for k in range(size):
                    if ramp.few_lands[hand[k]]:
                        hand[k] = ramp.dead
            if j < 0 and not look and not hold:
                other = dearest(hand, size, cards, O, pool) if scene.bombs_first and late and ready else -1
                j = other if sources(board) >= COST_BOMB else -1
                if j < 0:
                    j = choose_ramp(hand, size, cards, deck, pos, board, pool, ready, memory)
                if j < 0 and ready:
                    j = other if scene.bombs_first else _threat(hand, size, cards, extra, pool, turn, False)
            draws = j < 0
            if draws:
                j = _draw_spell(hand, size, cards, board, pool)
                if j < 0:
                    break
            c = hand[j]
            cost, green, blue = price(pool, cards, c), cards.mana[c, m.NEEDS_GREEN], cards.mana[c, m.NEEDS_BLUE]
            pool = pay(pool, cost, green, blue)
            if both and out[FIRST_CAST] == 0 and (draws or c == ramp.slot):
                out[FIRST_CAST] = 2 if draws else 1
            if draws:
                size, pos, known, board, state = cast_spell(j, hand, size, deck, pos, known, cards, board, pool, played, turn,
                                                            out[COMMANDER] < NEVER or wiped, state, notes)
                size, pos, known, board = cast_free(hand, size, deck, pos, known, cards, board, place)
                if not played:                 # it may have found the land drop
                    lands = lands_of_hand(hand, size, deck, pos, board, memory)
                    played = lands > 0
                continue
            size = leave(hand, size, j)
            role, double = ramp.role[c], 2 if out[COMMANDER] < NEVER else 1
            if ramp.body[c] + ramp.token[c] > 0:
                out[BODIES] += scene.weights[turn] * (ramp.body[c] + double * ramp.token[c])
            if (types[c] == B or ramp.body[c] + ramp.token[c] > 0) and greeters > 0 and not greeted:
                soon, greeted = soon + double * greeters, True
            if types[c] == B or (ramp.body[c] + ramp.token[c] > 0 and not ramp.creature[c]):       # creatures without mana of their own
                new = BOMB_BODIES if types[c] == B else ramp.body[c] + double * ramp.token[c]
                others += new
                gain = idle + rites * new
                if gain > 0:
                    board, lost = Board(board.now, board.later + ANY * gain, board.rest), lost + ANY * gain
                    pool, idle, helped = m.add(pool, m.EITHER, idle), 0, helped + idle
            if types[c] == B or types[c] == O:
                if types[c] == B:
                    out[DONE] = min(out[DONE], turn)
                    out[BOMBS6] += turn <= 6
                out[PRESSURE] += scene.weights[turn] * cost
            elif c == ramp.quest_card:
                quest = 0
            elif c == ramp.suspended_card:
                due = turn + 2
            elif ramp.ability[c] >= 0:         # what it leaves is another ramp piece, that costs its ability
                if ramp.waits[c]:
                    waiting = ramp.ability[c]
                else:
                    for _ in range(double if role == LANDER else 1):
                        hand[size] = ramp.ability[c]
                        size += 1
            elif role == TREASURE:
                shots += double
            elif role == SPAWN:
                spawns += double
            elif role == FOOD:
                soon += double
            elif role == GREETERS:
                greeters += 1
            elif role == TOP_CARD:
                top, pos = deck[pos], pos + 1
                if types[top] == L:
                    lands = m._add_options(np.int64(0), np.int64(-1), top, np.False_, deck, pos, board, memory)
                else:
                    hand[size] = top
                    size += 1
            elif role == HELPER or role == SICK_HELPER:
                if others > 0:
                    board, lost, helped = Board(board.now, board.later + ANY, board.rest), lost + ANY, helped + 1
                    if role == HELPER:
                        pool = m.add(pool, m.EITHER, 1)
                else:
                    idle += 1
            elif role == RITE:
                rites += 1
                if others > 0:
                    board, lost = Board(board.now + ANY * others, board.later, board.rest), lost + ANY * others
                    pool = m.add(pool, m.EITHER, (others if out[COMMANDER] < turn else 0))
            elif ramp.token[c] > 0:
                pass
            elif ramp.basic[c]:
                lands = _find(c, deck, pos, board, ramp, memory)
            else:
                had, snakes = board.now + board.later, count(board.rest, m.COBRAS)
                size, pos, board, pool, lands = cast_ramp(c, hand, size, deck, pos, board, pool, memory)
                if c == ramp.animated:
                    moving = lands > 0
                elif ramp.creature[c]:
                    lost += board.now + board.later - had
                    cobras += count(board.rest, m.COBRAS) - snakes
                    dorks += 1
                    extra_mana = cubs + (dorks - 1 if role == CUB else 0)
                    if role == CUB:            # its land makes one more, and so does each creature that makes mana
                        cubs, dorks = cubs + 1, dorks - 1
                    elif role == DOLL:
                        doll = turn
                    elif role == OFFSPRING and total(pool) >= 2:
                        pool, dorks, extra_mana = pay(pool, 2, 0, 0), dorks + double, extra_mana + double * cubs
                        out[BODIES] += scene.weights[turn] * double
                        board, lost = Board(board.now, board.later + ANY * double, board.rest), lost + ANY * double
                    if extra_mana > 0:
                        board = Board(board.now, board.later + unit(m.RAMP + m.GREEN) * extra_mana, board.rest)
                        lost += unit(m.RAMP + m.GREEN) * extra_mana
                    halflings += c == ramp.halfling
                    if c == ramp.tender:
                        tenders += 1
                        if out[COMMANDER] < NEVER:
                            board, lost = Board(board.now, board.later + unit(m.RAMP + m.BLUE), board.rest), lost + unit(m.RAMP + m.BLUE)
        if turn == 4:
            for j in range(size):
                c = types[hand[j]]
                out[USEFUL4] += c != L and c != R and c != RAMP_LAND
                out[LANDS4] += c == L
                out[BOMBS4] += c == B
    out[COMMANDER] = min(out[COMMANDER], first)


@njit(parallel=True)
def _games(n, base, opening, cards, extra, ramp, keep, bottom, seed, scene=QUIET, need=0):
    """The results of each game. `opening` are the cards as the mulligan sees them, and `need` the colours that the lands of a hand of
    7 must make, as in lib.optimization."""
    out = np.zeros((n, COLUMNS), dtype=np.float32)
    chunk = 4096
    root = _mix(np.uint64(seed) * GOLDEN)
    for c in prange((n + chunk - 1) // chunk):
        deck, hand = np.empty_like(base), np.empty(48, dtype=base.dtype)
        memory, notes = new_memory(cards), new_notes(cards)
        for i in range(c * chunk, min((c + 1) * chunk, n)):
            stream = _mix(root + np.uint64(i)) & ~np.uint64(15)
            size, _, _, state = _open(deck, base, opening, keep, bottom, HAND_INDEX, need, stream, hand)
            out[i, HAND], state = size, shuffle(deck, 7, 7 + LIBRARY, state)
            _play(scene, deck, hand, size, cards, extra, ramp, _new_board(stream), state, memory, notes, out[i])
    return out


NAMES = ("pressure", "plan success", "with cards left", "commander on turn 3")


def rates(g):
    """Pressure, plan on turn 4, the same with 3 or more useful cards left, and commander on turn 3."""
    plan = g[:, DONE] <= 4
    return np.column_stack([g[:, PRESSURE], 100.0 * plan, 100.0 * (plan & (g[:, USEFUL4] >= 3)), 100.0 * (g[:, COMMANDER] <= 3)])

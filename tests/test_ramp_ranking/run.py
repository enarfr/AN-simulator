"""Which ramp pieces of 2 mana or less add most to the deck?

    python tests/test_ramp_ranking/run.py

It writes results.csv here. Every piece takes the same place of the deck, the one of Explore, and is compared in the same
games with a card that does nothing. They count as ramp in the mulligan, unless a slow piece is better without that. The turns
are those of tests/test_landfall_ramp/late_game.py: the plan until turn 4, and then the most expensive threat first.

    pressure = mana of each threat that is cast (commander, Bombs, and other threats from turn 5) x attacks it still has

with the weights of the Bomb ranking: 1.8 on turn 2 (Sol Ring), 1.4 on turn 3, 1 on turn 4, 0.6 on turn 5 and 0.2 on turn 6. A nothing is 0, and
Rampant Growth is 100.
"""
import csv
import sys
from pathlib import Path
from typing import NamedTuple

import numpy as np
from numba import njit, prange

HERE, ROOT = Path(__file__).parent, Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.append(str(ROOT / "tests" / "test_landfall_ramp"))
from late_game import RULE, Extra, _threat, late_deck
from lib import cards as library
from lib import mana as m
from lib.compiled import in_game
from lib.draw import LAST, LIBRARY, cast_free, cast_spell, new_notes, shuffle, shuffle_library
from lib.mana import (GOLDEN, Board, _mix, cast_ramp, choose_ramp, count, fact, lands_of_hand, mana_with_land, new_memory, pay, pay_card,
                      pay_commander, price, put_best_land, sources, start_turn, total, turn_mana, unit)
from lib.optimization import (B, COST_BOMB, D, DIGS, FREE_DRAW, HAND_INDEX, L, O, R, RAMP_LAND, _draw_spell, _new_board, _open, _ramp_land,
                              _turn_1_draw, count_type, leave, rule_policy)

NEVER, MILLION = 99, 1_000_000


class Scene(NamedTuple):
    """How long the game is, and what a threat counts if it is cast on each turn."""
    turns: int
    wipe: int               # the opponents destroy all the creatures after this turn, or 0
    weights: np.ndarray


QUIET = Scene(6, 0, np.array((0.0, 0.0, 1.8, 1.4, 1.0, 0.6, 0.2, 0.0, 0.0)))
# After a board wipe the game lasts two turns more, and what was cast before only counts for the attacks that it made
WIPE_5 = Scene(8, 5, np.array((0.0, 0.0, 1.2, 0.8, 0.4, 0.0, 1.0, 0.6, 0.2)))
WIPE_4 = Scene(7, 4, np.array((0.0, 0.0, 0.8, 0.4, 0.0, 1.0, 0.6, 0.2, 0.0)))
TODAY = rule_policy({"L": 2, "R": 1}, 5)
# The last four are only for one_mana.py: what is cast first on turn 1 (1 the piece, 2 a draw card, if both are in hand and
# Sol Ring is not), the lands in hand on turn 1, the other ramp pieces, and the draw cards of 1 mana. MANA6 is the mana of turn 6
DONE, COMMANDER, USEFUL4, PRESSURE, MINE, FIRST_CAST, LANDS1, RAMP1, DRAW1, MANA6, COLUMNS = range(11)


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
    "Utopia Sprawl": (1, source("G", "GU", True)), "Birds of Paradise": (1, source("G", "GU", False)),
    "Llanowar Elves": (1, source("G", "G", False)), "Arcane Signet": (2, source("", "GU", True)),
    "Fertile Ground": (2, source("G", "GU", False)),
    # only for one_and_two.py
    "Wild Growth": (1, source("G", "G", True)), "Delighted Halfling": (1, source("G", "", False)),
    "Joraga Treespeaker": (1, FIRST | {"cost": "G"}, (2, source("G", "G", True))),
    "Sylvan Caryatid": (2, source("G", "GU", False)), "Bloom Tender": (2, source("G", "G", False)),
    "Fanatic of Rhonas": (2, source("G", "G", False)), "Lotus Cobra": (2, {"cost": "G", "rule": "landfall", "makes": "GU", "ready": True}),
    "Shimmerwilds Growth": (2, source("G", "U", False)), "Wolfwillow Haven": (2, source("G", "G", False)),
}
REFERENCE = list(PIECES)[21:28]
WAITS = {"Embodiment of Spring", "Joraga Treespeaker"}                      # {T} of a creature
BASIC_FOREST = {"Glimpse the Core", "Neverwinter Dryad"}                    # not Breeding Pool
# What dies in a board wipe. The land of Emergent Sequence is a creature. Sakura-Tribe Elder has already been sacrificed
CREATURES = {"Birds of Paradise", "Llanowar Elves", "Delighted Halfling", "Joraga Treespeaker", "Sylvan Caryatid", "Bloom Tender",
             "Fanatic of Rhonas", "Lotus Cobra", "Emergent Sequence", "Ilysian Caryatid", "Twitching Doll", "Tangled Florahedron"}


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


def special(piece):
    """What is not in PIECES."""
    return tuple(piece in group for group in (WAITS, BASIC_FOREST, CREATURES)) + tuple(
        piece == name for name in ("Edge of Autumn", "Utopia Sprawl", "Delighted Halfling", "Bloom Tender", "Emergent Sequence"))


def make_deck(piece, cut="Explore", without=(), counts=True, more=()):
    """The deck with a piece, or None for a card that does nothing, in the place of `cut`. The cards of `without` do nothing.
    `more` are pairs of a card that leaves and the piece that takes its place. Without `counts`, the first piece is not one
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
    new += [card("dead", *nothing), card("asleep", *nothing)]
    gone = {cut, *without, *(old for old, _ in more)}
    spare = [n for n in names if n not in gone and n not in ("Forest", "Island")][:len(new) - len(pieces)]
    real = library.load_candidates
    library.load_candidates = lambda: real() | {c["name"]: c for c in new}
    try:
        add = [c["name"] for c in new]
        if piece is None:
            add[0] = "O"
        deck, info, extra = late_deck([cut, *(old for old, _ in more), *spare, *without], add + ["O"] * len(without))
    finally:
        library.load_candidates = real
    ability_of = {k: first + len(pieces) + i for i, k in enumerate(with_ability)}
    dead = first + len(new) - 2
    for k, name in enumerate(spare, first + len(pieces)):
        deck[deck == k] = names.index(name)
    n = len(info.types)
    flags = {f: np.zeros(n, dtype=np.bool_) for f in ("waits", "basic", "few_lands", "creature", "forest")}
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
                next((first + k for k, p in enumerate(pieces) if p == "Utopia Sprawl"), -1))
    types = info.types.copy()
    if not counts:
        types[first] = O
    return deck, info._replace(types=types), info, extra, ramp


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
def _play(scene, deck, hand, size, cards, extra, ramp, board, state, memory, notes, out):
    """The turns of `_play` in tests/test_landfall_ramp/late_game.py, with the ramp pieces of `Ramp`."""
    types = cards.types
    pos, known = np.int64(7), np.int64(0)      # `known` is up to where the library is known, as in lib.optimization
    due = NEVER                                # turn when the last counter of Search for Tomorrow is removed
    waiting, quest = -1, -1                    # an ability that cannot be used until next turn, and counters of Khalni Heart Expedition
    out[DONE] = out[COMMANDER] = NEVER
    first, wiped, moving = NEVER, False, False              # the first time that the commander was cast; an Emergent Sequence
    lost, lost_lands, cobras, halflings, tenders = 0, 0, 0, 0, 0      # what a board wipe would take
    for turn in range(1, scene.turns + 1):
        late, place = turn > 4, LAST + 1
        now_, later_, rest_ = start_turn(board)
        owed = count(rest_, m.OWED)
        board = Board(now_, later_, rest_ - unit(m.OWED) * owed)
        if scene.wipe > 0 and turn == scene.wipe + 1:
            board = Board(board.now - lost, board.later, board.rest - unit(m.COBRAS) * cobras - unit(m.LANDS) * lost_lands)
            first, wiped, halflings, tenders = out[COMMANDER], True, 0, 0
            out[COMMANDER] = NEVER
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
            if untouched and turn == 6:
                out[MANA6] = total(pool)
            if total(pool) == 0:
                break
            untouched = False
            if out[COMMANDER] == NEVER:
                tax = 2 if wiped and first < NEVER else 0
                rest = pay(m.any_colour(pool) if halflings > 0 and pool.free > 0 else pool, m.COMMANDER_MANA + tax,
                           cards.commander[0], cards.commander[1])
                if rest.free >= 0:
                    out[COMMANDER] = turn
                    pool = rest
                    out[PRESSURE] += scene.weights[turn] * m.COMMANDER_MANA
                    board = Board(board.now, board.later + unit(m.RAMP + m.BLUE) * tenders, board.rest)
                    lost += unit(m.RAMP + m.BLUE) * tenders
            j, ready = -1, out[COMMANDER] <= turn or wiped       # after a board wipe, a Bomb does not wait for the commander
            if ready and not (late and sources(board) < COST_BOMB):
                j = _threat(hand, size, cards, extra, pool, turn, False)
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
                j = choose_ramp(hand, size, cards, deck, pos, board, pool, ready, memory)
                if j < 0 and ready:
                    j = _threat(hand, size, cards, extra, pool, turn, False)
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
            if types[c] == B or types[c] == O:
                if types[c] == B:
                    out[DONE] = min(out[DONE], turn)
                out[PRESSURE] += scene.weights[turn] * cost
            elif c == ramp.quest_card:
                quest = 0
            elif c == ramp.suspended_card:
                due = turn + 2
            elif ramp.ability[c] >= 0:         # what it leaves is another ramp piece, that costs its ability
                if ramp.waits[c]:
                    waiting = ramp.ability[c]
                else:
                    hand[size] = ramp.ability[c]
                    size += 1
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
                    halflings += c == ramp.halfling
                    if c == ramp.tender:
                        tenders += 1
                        if out[COMMANDER] < NEVER:
                            board, lost = Board(board.now, board.later + unit(m.RAMP + m.BLUE), board.rest), lost + unit(m.RAMP + m.BLUE)
        if turn == 4:
            for j in range(size):
                c = types[hand[j]]
                out[USEFUL4] += c != L and c != R and c != RAMP_LAND
    out[COMMANDER] = min(out[COMMANDER], first)


@njit(parallel=True)
def _games(n, base, opening, cards, extra, ramp, keep, bottom, seed, scene=QUIET):
    """The results of each game. `opening` are the cards as the mulligan sees them."""
    out = np.zeros((n, COLUMNS), dtype=np.float32)
    chunk = 4096
    root = _mix(np.uint64(seed) * GOLDEN)
    for c in prange((n + chunk - 1) // chunk):
        deck, hand = np.empty_like(base), np.empty(48, dtype=base.dtype)
        memory, notes = new_memory(cards), new_notes(cards)
        for i in range(c * chunk, min((c + 1) * chunk, n)):
            stream = _mix(root + np.uint64(i)) & ~np.uint64(15)
            size, _, _, state = _open(deck, base, opening, keep, bottom, HAND_INDEX, 0, stream, hand)
            state = shuffle(deck, 7, 7 + LIBRARY, state)
            _play(scene, deck, hand, size, cards, extra, ramp, _new_board(stream), state, memory, notes, out[i])
    return out


def rates(g):
    """Pressure, plan on turn 4, the same with 3 or more useful cards left, and commander on turn 3."""
    plan = g[:, DONE] <= 4
    return np.column_stack([g[:, PRESSURE], 100.0 * plan, 100.0 * (plan & (g[:, USEFUL4] >= 3)), 100.0 * (g[:, COMMANDER] <= 3)])


NAMES = ("pressure", "plan success", "with cards left", "commander on turn 3")


def measure(pieces, millions, policy=TODAY, **deck):
    """What each piece adds to a card that does nothing: in the whole deck, and in the games that start with it in hand."""
    # A slow piece may be a bad reason to keep a hand: it is measured in both ways, and the best one counts
    # The pieces that do the same are played only once
    same = {p: next(q for q in pieces if repr(PIECES[q]) == repr(PIECES[p]) and special(q) == special(p)) for p in pieces}
    ways = [(p, c) for p in dict.fromkeys(same.values()) for c in ((True, False) if len(PIECES[p]) > 2 else (True,))]
    out = {p: {"squares": 0.0} | {f"{name}{where}": 0.0 for name in NAMES for where in ("", ", if in hand")} for p in ways}
    for k in range(millions):
        nothing = rates(_games(MILLION, *make_deck(None, **deck), *policy, 2026 + k))
        for p in ways:
            g = _games(MILLION, *make_deck(p[0], counts=p[1], **deck), *policy, 2026 + k)
            more, start = rates(g) - nothing, g[:, MINE] > 0
            for column, name in enumerate(NAMES):
                out[p][name] += more[:, column].mean() / millions
                out[p][f"{name}, if in hand"] += more[start, column].mean() / millions
            out[p]["squares"] += more[:, 0].var() / millions
    for row in out.values():
        row["error of pressure"] = (row.pop("squares") / millions / MILLION) ** 0.5
    best = {}
    for (p, counts), row in out.items():
        if p not in best or row["pressure"] > best[p]["pressure"]:
            best[p] = {"a reason to keep a hand": counts} | row
    return {p: dict(best[same[p]]) for p in pieces}


VERSIONS = {
    "today's deck": {}, "recommended mulligan": {"policy": RULE},
    "without Sol Ring": {"without": ["Sol Ring"]},
    "without the ramp that puts lands from the hand": {"without": ["Growth Spiral"]},
}

if __name__ == "__main__":
    rows = []
    for version, options in VERSIONS.items():
        if len(sys.argv) > 1 and version not in sys.argv[1:]:
            continue
        found = measure(list(PIECES)[:28], 2 if version == "today's deck" else 1, **options)
        unit_ = found["Rampant Growth"]["pressure"]
        print(version)
        for p, row in sorted(found.items(), key=lambda x: -x[1]["pressure"]):
            row = {"version": version, "piece": p, "group": "to compare" if p in REFERENCE else "ranking",
                   "impact": 100 * row["pressure"] / unit_, "error of impact": 100 * row.pop("error of pressure") / unit_, **row}
            rows.append({k: round(float(v), 3) if isinstance(v, (float, np.floating)) else v for k, v in row.items()})
            print(f"  {p:26}{row['impact']:7.1f} ±{row['error of impact']:.1f}", row["a reason to keep a hand"], *(f"{row[n + w]:+7.2f}" for w in ("", ", if in hand") for n in NAMES), flush=True)
    with open(HERE / "results.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

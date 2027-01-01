"""The games of tests/5.1_ramp_ranking/pieces.py with revision 2 and its mulligan rule, until turn 7, where the cards that draw do what they say.

`_play` is taken from pieces.py as text, and some lines are added to it. They call the rules of engines.py. Without those rules the games are the
ones of pieces.py, and check.py compares them. With them, the turns are the same until there is mana for one of these cards.
"""
import sys
import types
from pathlib import Path

import numpy as np

HERE, ROOT = Path(__file__).resolve().parent, Path(__file__).resolve().parents[2]
sys.path[:0] = [*(str(HERE.parent / name) for name in ("8.1_deck_changes", "5.1_ramp_ranking", "8.4_mulligan_rule")), str(HERE), str(ROOT)]
import importlib.util

import engines as e
import pieces
from lib.cards import load_candidates, load_deck
from lib.mana import bits
from lib.optimization import cheapest_stay
from mulligan import NEED, RULE

spec = importlib.util.spec_from_file_location("deck_changes", HERE.parent / "8.1_deck_changes" / "run.py")      # every test has a run.py
changes = importlib.util.module_from_spec(spec)
spec.loader.exec_module(changes)
# The list of 1 January 2027, when the test was made. What has changed in it later is in the last versions of run.py
REVISION_2, deck_with = [*changes.FINAL.items(), *changes.SINCE[:2]], changes.deck_with

FIRST, LAST = 4, 7                                       # the turns that are written
NOTHING = ("O", 31, "")                                  # a card that does nothing, for deck_with

# What each card leaves: creature tokens without the commander, their power, the power of the card if it is a creature, and what else it does
BOARD = {
    "Access Denied": (0, 0, -1, e.DENIED), "Applied Geometry": (1, 6, -1, e.GEOMETRY), "Awaken the Woods": (3, 1, -1, e.FOREST),
    "Biowaste Blob": (0, 0, 1, e.BLOB), "Esika's Chariot": (2, 2, -1, e.CAR), "Garruk, Curse Breaker": (1, 4, -1, e.NOTHING),
    "Invoke the Ancients": (2, 4, -1, e.NOTHING), "Irenicus's Vile Duplication": (0, 0, -1, e.COPY), "Multiple Choice": (1, 4, -1, e.NOTHING),
    "Multiversal Recruitment": (0, 0, -1, e.COPY), "Nissa, Ascended Animist": (1, 4, -1, e.HORRORS), "Octomancer": (0, 0, 3, e.FROG),
    "Overlord of the Hauntwoods": (0, 0, 6, e.AVATAR), "Pest Infestation": (4, 1, -1, e.PESTS), "Quantum Misalignment": (0, 0, -1, e.MISALIGNMENT),
    "Scute Swarm": (0, 0, 1, e.SWARM), "Sicarian Infiltrator": (1, 1, 1, e.NOTHING), "Spell Swindle": (0, 0, -1, e.SWINDLE),
    "Springleaf Parade": (3, 1, -1, e.SHAPESHIFTERS), "Sylvan Offering": (4, 4, -1, e.OFFERING), "Tendershoot Dryad": (0, 0, 2, e.SAPROLINGS),
    "The Earth King": (1, 4, 2, e.EARTH), "Vivien, Monsters' Advocate": (1, 3, -1, e.NOTHING),
    # the other cards that matter for the draw
    "Toski, Bearer of Secrets": (0, 0, 1, e.NOTHING), "Ohran Frostfang": (0, 0, 2, e.NOTHING), "Koma, Cosmos Serpent": (0, 0, 6, e.SERPENTS),
    "Somberwald Beastmaster": (1, 2, 1, e.THREE_BEASTS), "Craterhoof Behemoth": (0, 0, 5, e.NOTHING), "Ezuri's Predation": (5, 4, -1, e.NOTHING),
    "Parallel Lives": (0, 0, -1, e.LIVES), "Concordant Crossroads": (0, 0, -1, e.CROSSROADS), "Combine Chrysalis": (0, 0, -1, e.CHRYSALIS)}
STEP = {"Awaken the Woods": 1, "Springleaf Parade": 1, "Sylvan Offering": 1, "Pest Infestation": 2, "Sicarian Infiltrator": 2}
STAYS, AT_ONCE = ("Rhystic Study", "Idol of Oblivion", "Toski, Bearer of Secrets", "Ohran Frostfang"), ("Garruk, Primal Hunter", "Season of Weaving")
COUNTERS = ("An Offer You Can't Refuse", "Counterspell", "Mana Leak", "Negate", "Three Steps Ahead")
# They wait for a play of a rival, so they are not cast in our own turn. The last two are spells with a land on the other face
ANSWERS = (*COUNTERS, "Beast Within", "Cyclonic Rift", "Heroic Intervention", "Sink into Stupor", "Bridgeworks Battle")
# The two that the owner added after the test, which are not in data/. The first one is free with the commander in play
NEW_COUNTERS = {"Fierce Guardianship": ("O", 3, "U"), "Arcane Denial": ("O", 2, "U")}
changes.GENERIC |= NEW_COUNTERS
PRICE = {"Three Steps Ahead": 3, "Sink into Stupor": 3, "Bridgeworks Battle": 3, "Fierce Guardianship": -1, "Arcane Denial": 2}
FINISHERS = ("Garruk, Curse Breaker", "Nissa, Ascended Animist", "Garruk, Primal Hunter", "Season of Weaving", "Somberwald Beastmaster",
             "Concordant Crossroads", "Craterhoof Behemoth", "Cyclonic Rift", "Koma, Cosmos Serpent")          # the tag that the owner gave them

# Gitaxian Probe is cast at once, and so are the Baubles, whose card comes on the next turn
FREE = ("top, coming = pos, count(board.rest, m.OWED)",
        "size, pos, known, board = cast_free(hand, size, deck, pos, known, cards, board, place)",
        "drawn[e.CHEAP] += pos - top",
        "s[e.SPENT] += pos - top + count(board.rest, m.OWED) - coming")
LAND = ("if not played:",                                # a land that has been drawn is the one of the turn, if there was none
        "    lands = lands_of_hand(hand, size, deck, pos, board, memory)",
        "    played = lands > 0")


def lines(margin, *text):
    return "".join(" " * margin + line + "\n" for line in text)


# Each pair is a piece of pieces.py that is there only once, and what takes its place
PATCHES = [
    # --- _play
    ("def _play(scene, deck, hand, size, cards, extra, ramp, board, state, memory, notes, out):",
     "def _play(scene, deck, hand, size, cards, extra, ramp, board, state, memory, notes, out, text, table, s, drawn, cast, got, luck, rows):"),
    ("    ANY = unit(m.RAMP + m.EITHER)\n", """    ANY = unit(m.RAMP + m.EITHER)
    s[:], drawn[:], cast[:], got[:], opening, bombs = 0, 0, NEVER, 0, size, 0
    s[e.MUTE] = table.mute
"""),
    # the turns of the rivals, before the card of the turn. `owed` are the ones of Portent
    ("""        for _ in range(1 + owed):
            hand[size] = deck[pos]
""", """        size, pos = e.rivals_turns(turn, out[COMMANDER] < NEVER, hand, size, deck, pos, s, drawn, luck, table)
        drawn[e.CHEAP] += owed
        for _ in range(1 + owed):
            hand[size] = deck[pos]
"""),
    ("""        size, pos, known, board = cast_free(hand, size, deck, pos, known, cards, board, place)

        played = False
""", lines(8, *FREE) + """
        played = False
"""),
    # the lands that draw
    ("""        while True:
            while lands > 0:
""", """        while True:
            port, grove = lands > 0 and e.in_hand(hand, size, text.port), lands > 0 and e.in_hand(hand, size, text.grove)
            while lands > 0:
"""),
    ("""                if pos > before and known > before:
""", """                if pos > before:
                    s[e.LOST] += max(before, known) - pos
                if pos > before and known > before:
"""),
    # after the land of the turn, what is already in play. If it draws a land, its mana is added to the one of the Bombs
    ("            if untouched and turn == 6:\n", """            if port and not e.in_hand(hand, size, text.port):
                s[e.PORT] = 1
            if grove and not e.in_hand(hand, size, text.grove):
                s[e.GROVE] = 1
            e.landfall(count(board.rest, m.FALLS), count(board.rest, m.LANDS), s)
            if s[e.BEGAN] == 0 and not table.plain:
                top, landed = pos, played
                size, pos, pool = e.begin(turn, hand, size, deck, pos, cards, text, pool, s, drawn, luck, table)
                if pos > top:
""" + lines(20, *FREE, *LAND) + """                    if played and not landed:
                        untouched = False
                        continue
            if untouched and turn == 6:
"""),
    ("""                    out[COMMANDER] = turn
                    pool = rest
""", """                    out[COMMANDER] = turn
                    pool = rest
                    s[e.DOUBLERS] += 1
                    s[e.POWER] = max(s[e.POWER], 2)
"""),
    # which card is cast
    ("                j = dearest(hand, size, cards, B, pool) if ready else -1\n",
     "                j = e.first_play(turn, hand, size, cards, text, pool, table, sources(board) < COST_BOMB) if ready else -1\n"),
    ("                other = dearest(hand, size, cards, O, pool) if scene.bombs_first and late and ready else -1\n",
     """                no_spell = _draw_spell(hand, size, cards, board, pool) < 0
                other = e.other_play(turn, hand, size, cards, text, pool, table, no_spell) if scene.bombs_first and ready else -1
"""),
    # the mana that is left. No card is cast to draw when the library is almost empty
    ("""                j = _draw_spell(hand, size, cards, board, pool)
                if j < 0:
                    break
            c = hand[j]
""", """                j = _draw_spell(hand, size, cards, board, pool) if pos < e.LAST_CARD else -1
                if j < 0:
                    j = e.dearest_engine(hand, size, cards, text, pool)
                    draws = j < 0
                if j < 0:
                    top = pos
                    size, pos, pool, board = e.last_play(turn, hand, size, deck, pos, cards, text, pool, board, s, drawn, luck, table)
                    if pos == top:
                        break
""" + lines(20, *FREE, *LAND) + """                    continue
            c = hand[j]
"""),
    ("            role, double = ramp.role[c], 2 if out[COMMANDER] < NEVER else 1\n",
     """            role, double = ramp.role[c], 2 if out[COMMANDER] < NEVER else 1
            s[e.NEW_FEROCIOUS] += text.ferocious[c]
"""),
    # the cheap draw cards. After Ponder and Portent, the three cards may go back to the library
    ("""            if draws:
                size, pos, known, board, state = cast_spell(j, hand, size, deck, pos, known, cards, board, pool, played, turn,
                                                            out[COMMANDER] < NEVER or wiped, state, notes)
""", """            if draws:
                top, had, far, rule = pos, size, max(pos, known), cards.draw[c]
                if e.digs(turn, rule, hand, size, text, table):
                    size, pos, known, board, state = e.look_for_counter(j, hand, size, deck, pos, known, cards, board, state, text)
                else:
                    size, pos, known, board, state = cast_spell(j, hand, size, deck, pos, known, cards, board, pool, played, turn,
                                                                out[COMMANDER] < NEVER or wiped, state, notes)
"""),
    ("""                size, pos, known, board = cast_free(hand, size, deck, pos, known, cards, board, place)
                if not played:                 # it may have found the land drop
""", """                drawn[e.CHEAP] += size - had + 1
                s[e.SPENT] += 1
                if (rule == ANY_ORDER or rule == ORDER_LATER) and known < top + 3:
                    s[e.LOST] += max(far, top + 3) - top
""" + lines(16, *FREE) + """                if not played:                 # it may have found the land drop
"""),
    # a Bomb or one of the Others is cast. Its X uses the mana that no other card can use
    ("                    out[DONE] = min(out[DONE], turn)\n", """                    out[DONE] = min(out[DONE], turn)
                    bombs += 1
"""),
    ("""                out[PRESSURE] += scene.weights[turn] * cost
            elif c == ramp.quest_card:
""", """                out[PRESSURE] += scene.weights[turn] * cost
                if not table.plain:
                    source, steps, top = text.source[c], 0, pos
                    if source >= 0:
                        cast[source] = min(cast[source], turn)
                    if late and text.step[c] > 0 and e.best_play(hand, size, cards, text, pool, table, False) < 0:
                        steps = total(pool) // text.step[c]
                        pool = pay(pool, text.step[c] * steps, 0, 0)
                    got[1] |= text.finisher[c]
                    size, pos = e.enter(c, cost, steps, out[COMMANDER] < NEVER, hand, size, deck, pos, cards, text, s, drawn, luck, table)
                    if pos > top:
""" + lines(24, *FREE, *LAND) + """            elif c == ramp.quest_card:
"""),
    ("""        if turn == 4:
            for j in range(size):
                c = types[hand[j]]
""", """        if not table.plain:
            size, pos = e.finish(turn, hand, size, deck, pos, cards, text, pool, s, drawn, got, luck, table)
        if ROWS_FIRST <= turn <= ROWS_LAST:
            e.write(opening, hand, size, pos, known, cards, text, pool, bombs, s, drawn, got, rows[turn - ROWS_FIRST])
        if turn == 4:
            for j in range(size):
                c = types[hand[j]]
"""),
    # --- _games
    ("def _games(n, base, opening, cards, extra, ramp, keep, bottom, seed, scene=QUIET, need=0):",
     "def _games(n, base, opening, cards, extra, ramp, keep, bottom, seed, scene, need, text, table):"),
    ("    out = np.zeros((n, COLUMNS), dtype=np.float32)\n", """    out = np.zeros((n, COLUMNS), dtype=np.float32)
    rows = np.zeros((n, ROWS_LAST - ROWS_FIRST + 1, len(e.ROW)), dtype=np.int16)
    all_drawn, all_cast = np.zeros((n, len(e.SOURCES)), dtype=np.int16), np.zeros((n, len(e.SOURCES)), dtype=np.int16)
"""),
    ("        memory, notes = new_memory(cards), new_notes(cards)\n", """        memory, notes = new_memory(cards), new_notes(cards)
        s, got, luck = np.zeros(e.SIZE, dtype=np.int64), np.zeros(2, dtype=np.int64), np.zeros(1, dtype=np.uint64)
        drawn, cast = np.zeros(len(e.SOURCES), dtype=np.int64), np.zeros(len(e.SOURCES), dtype=np.int64)
"""),
    ("""            _play(scene, deck, hand, size, cards, extra, ramp, _new_board(stream), state, memory, notes, out[i])
    return out
""", """            luck[0] = _mix(stream ^ np.uint64(0x5851F42D4C957F2D))
            if not table.plain:                # the rest of the library, that the other tests do not need
                shuffle(deck, 7 + LIBRARY, len(deck), _mix(stream ^ np.uint64(0x2545F4914F6CDD1D)))
            _play(scene, deck, hand, size, cards, extra, ramp, _new_board(stream), state, memory, notes, out[i], text, table, s, drawn, cast, got,
                  luck, rows[i])
            all_drawn[i], all_cast[i] = drawn, cast
    return out, rows, all_drawn, all_cast
"""),
]


def source():
    """The text of pieces.py with the new lines."""
    text = Path(pieces.__file__).read_text(encoding="utf-8")
    for old, new in PATCHES:
        assert text.count(old) == 1, (text.count(old), old)
        text = text.replace(old, new)
    return text


def engine():
    """pieces.py with those lines, as another module."""
    from lib.draw import ANY_ORDER, ORDER_LATER
    module = types.ModuleType("draw_games")
    module.__file__ = pieces.__file__
    module.__dict__.update(e=e, ANY_ORDER=ANY_ORDER, ORDER_LATER=ORDER_LATER, ROWS_FIRST=FIRST, ROWS_LAST=LAST)
    sys.modules[module.__name__] = module
    exec(compile(source(), module.__name__, "exec"), module.__dict__)
    return module


def with_cards(*changes):
    """The changes that make revision 2, and more: each one is a card that leaves and the one that comes in, or None for a card that does nothing."""
    deck = list(REVISION_2)
    for old, new in changes:
        new = new or NOTHING
        came_in, left = [i for i, pair in enumerate(deck) if pair[1] == old], [i for i, pair in enumerate(deck) if pair[0] == new]
        if came_in:                                      # it came in with revision 2
            deck[came_in[0]] = deck[came_in[0]][0], new
        elif left:                                       # it left with revision 2: now it stays, and what took its place goes to the new one
            deck[left[0]] = old, deck[left[0]][1]
        else:
            deck.append((old, new))
    return deck


def names_of(cards, deck=REVISION_2):
    """The name of each card of `deck_with(deck)`, in the order of make_deck in pieces.py."""
    names = [c["name"] for c in load_deck()[0]]
    ramp = [new for _, new in deck if new in pieces.PIECES]
    rest = ["" if new == NOTHING else new for _, new in deck if new not in pieces.PIECES]
    inside = len(cards.types) - len(names) - len(ramp) - len(rest)
    return names + ramp + [""] * inside + rest


def text_of(names):
    """What each card does, for engines.py. The cards with an empty name do nothing."""
    known = {c["name"]: c for c in load_deck()[0]} | load_candidates()
    board = np.array([BOARD.get(name, (0, 0, -1, e.NOTHING)) for name in names], dtype=np.int64)
    whether = lambda chosen: np.array([name in chosen for name in names])
    price = lambda name: PRICE[name] if name in PRICE else int(known[name]["cmc"])
    return e.Text(
        source=np.array([e.SOURCES.index(name) if name in e.SOURCES else -1 for name in names]),
        does=board[:, 3], tokens=board[:, 0], power=board[:, 1], body=board[:, 2],
        step=np.array([STEP.get(name, 0) for name in names]),
        engine=2 * whether(STAYS) + whether(AT_ONCE),
        # what does nothing is never cast
        answer=np.array([99 if not name else price(name) if name in ANSWERS or name in NEW_COUNTERS else 0 for name in names]),
        counter=whether((*COUNTERS, *NEW_COUNTERS)), finisher=whether(FINISHERS),
        creature=np.array(["Creature" in known.get(name, {"type_line": ""})["type_line"] for name in names]),
        ferocious=np.array([{"Fanatic of Rhonas": 3, "Ilysian Caryatid": 1}.get(name, 0) for name in names]),
        port=names.index("Fountainport"), grove=names.index("Waterlogged Grove"))


GAME = None


def play(n, seed, table=e.Table(), mute=(), swap=None, deck=REVISION_2):
    """`n` games of revision 2, or of another `deck` of `with_cards`, with the owner's mulligan. The cards of `mute` do not draw, but they do all
    the rest, and `swap` is a dictionary with cards and the ones of the deck that take their places. Returns, for each game, what pieces.py
    writes, [turn, ROW], and for each card of SOURCES how many cards it has drawn until turn 7, and the turn when it was cast."""
    global GAME
    GAME = GAME or engine()
    base, opening, cards, extra, ramp = deck_with(deck)
    names = names_of(cards, deck)
    missing = (set(BOARD) | set(ANSWERS) | set(e.SOURCES[1:]) | set(FINISHERS)) - {names[c] for c in set(base.tolist())}
    assert missing <= {old for old, _ in deck}, missing
    cost, mana = cards.cost.copy(), cards.mana.copy()
    for old, new in (swap or {}).items():
        a, b = names.index(old), names.index(new)
        cost[a], mana[a], names[a] = cost[b], mana[b], new
    text, table = text_of(names), table._replace(mute=sum(1 << e.SOURCES.index(name) for name in mute))
    text.engine[[k for k, name in enumerate(names) if name in mute]] = 0
    if table.plain:
        text = text._replace(engine=0 * text.engine)
    return GAME._games(n, base, cheapest_stay(opening), cards._replace(cost=cost, mana=mana), extra, ramp, *RULE, seed,
                       pieces.SIMULATOR._replace(turns=LAST), bits(NEED), text, table)

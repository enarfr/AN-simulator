"""
The draw cards of 0 and 1 mana with their real text, for the Monte Carlo of lib.optimization.

lib.cards reads what each one does:

  - "scry" (Opt, Preordain): look at the first cards of the library, and leave each one on top, in any
    order, or put it at the bottom. Draw a card. Surveil is the same, because the graveyard is not used.
    With "then scry" (Serum Visions) the card is drawn before. With "creature" (Elven Farsight) the card on
    top is only drawn if it is a creature.
  - "any order" (Ponder): look at three cards, and put them back in any order or shuffle. Draw a card.
    With "any order, later" (Portent) the card comes at the start of the next turn.
  - "put back" (Brainstorm): draw three cards, and put two from the hand on top, in any order.
    "discard" (Careful Study): draw two cards, and discard two from the hand.
  - "take" (Sleight of Hand, Oath of Nissa): look at the first cards, put one of them in the hand, if it is
    of the right type, and the others at the bottom.
  - "land or nonland" (Abundant Harvest): choose one, and take the next card of the library that is so.
  - "later" (Mishra's Bauble): the card comes at the start of the next turn.
  - "fix", "filter" and "filter once" (Abundant Growth, Arcum's Astrolabe, Chromatic Star): draw a card, and
    a land makes both colours, or one mana can be changed for one of any colour every turn, or only in the next
    one. The card of Chromatic Star comes with that mana.

With several of them in hand, they are cast in the order of BEST_FIRST. Gitaxian Probe is cast as soon as it is
drawn, except on turn 1 if the land pays for another draw card: then that one is cast, and Probe waits for turn 2.

The player takes the option with the best chance of casting a Bomb by turn 4 (`chance`) and, between equal
ones, the one that is most likely to leave 3 useful cards in hand. The chance is calculated with a simplified
game: lands enter untapped, and of the colours only the first source of green and the first source of blue
matter. The game that follows is the one of the simulator, with its real mana. What was known of the top of
the library is lost when a card looks for a land, because it is shuffled. The same spots come up again and again, so what
each one is worth goes to a table (`Notes`), and is not calculated twice.
"""
from typing import NamedTuple

import numpy as np
from numba import njit

from lib.compiled import in_game
from lib.mana import (BLUE, EITHER, FILTERS, FINDS, GOLDEN, GREEN, GROVE, LAND_TYPES, NEEDS_BLUE, NEEDS_GREEN, OFFERS, OWED, RAMP,
                      SHORT_TURN, STARS, VERGE, YAVIMAYA, Board, _below, count, enchant_land, sources, total, unit)
from lib.simulation import FREE_DRAW, RAMP_LAND, leave

O, L, R, B, D = range(5)                      # type codes of lib.simulation

# What a draw spell does besides drawing a card. The names are those of lib.cards, in the order of their codes. With
# "plan" it is resolved as in lib.simulation: its scry keeps what the gameplan still lacks
DRAW_RULES = ("scry", "any order", "put back", "plan", "then scry", "creature", "any order, later", "discard", "take",
              "land or nonland", "later", "fix", "filter", "filter once")
(SCRY, ANY_ORDER, PUT_BACK, PLAN, THEN_SCRY, CREATURE, ORDER_LATER, DISCARD, TAKE, LAND_OR_NOT, LATER_CARD, FIX, FILTER_CARD,
 FILTER_ONCE) = range(len(DRAW_RULES))

# With several cards of 1 mana in hand, the first one of this list is cast first: the one that adds most to the plan when
# it is cast on turn 1 (tests/test_draw_ranking)
BEST_FIRST = ("Ponder", "Portent", "Preordain", "Serum Visions", "Abundant Harvest", "Sleight of Hand", "Elven Farsight",
              "Opt", "Consider", "Careful Study", "Commune with Beavers", "Oath of Nissa", "Ancient Stirrings",
              "Commune with Dinosaurs", "Adventurous Impulse", "Commune with Spirits", "Seed of Hope", "Arcum's Astrolabe",
              "Brainstorm", "Chromatic Star", "Abundant Growth", "Insist", "Reach Through Mists", "Conjurer's Bauble",
              "Commune with Nature")
LAST = 99                                     # place in that order of a free card that can wait (Gitaxian Probe)

LIBRARY = 40                                  # cards of the library that a game may use
LATER = 0.3                                   # what a Bomb is worth if it comes a turn after turn 4
CARDS_LEFT, TIE = 3, 1e-6                     # useful cards to have left, and what they are worth: only to break ties

# Kinds of card for the decision. The first four are lands, by the colours that they make, as bits: none, green, blue
# or both. X_SPELL are the Bombs that cost 5 mana, or 4 on turn 4. FINDER are the ramp pieces that look for a land, and so
# shuffle the library. In the part of the library that is not known, they and Sol Ring count as one more ramp piece
PIECE, CHEAP, X_SPELL, DEAR, REST, FINDER, SOL_RING = range(EITHER + 1, EITHER + 8)
IN_LIBRARY = REST + 1
GIVE_UP = (0, GREEN, BLUE, EITHER, PIECE, FINDER, SOL_RING, CHEAP, X_SPELL, DEAR, REST)       # the first ones are missed least
COUNT, MANY = 7, 127                          # bits of each kind in the integer of the library, and the most that fits

# A spot in the table: what is worth, and the three integers that tell it apart from the others (see `chance`)
NOTE = np.dtype([("game", np.int64), ("hand", np.int64), ("library", np.int64), ("value", np.float64)])
TABLE = 14                                    # the table has 2 ** TABLE places


class Spot(NamedTuple):
    """What matters of a game for the decision."""
    turns: int         # that are left until turn 4, or until this one if it is later. This one counts, and 0 is the next one
    sources: int       # mana of the next turn, without another land
    mana: int          # mana that is left this turn
    drop: int          # whether a land can still be played
    commander: int
    colours: int       # colours of the sources in play, as bits
    owed: int          # cards that come at the start of the next turn, besides the one of the turn
    hand: int          # how many cards there are of each kind: CHEAP are the Bombs of 4 mana or less, DEAR those of 5, and
                       # REST the Others, the draw spells and the more expensive Bombs. As in a board (lib.mana.count)


class Notes(NamedTuple):
    """What the decisions keep from one game to the next."""
    kinds: np.ndarray       # kind of each card
    late: np.ndarray        # the same after turn 4, when an X spell costs 5 mana
    spots: np.ndarray       # the table of spots


@in_game
def shuffle(deck, start, stop, state):
    """Fisher-Yates from the top, only for positions start..stop-1."""
    for j in range(start, stop):
        state += GOLDEN
        r = j + _below(state, len(deck) - j)
        deck[j], deck[r] = deck[r], deck[j]
    return state


@in_game
def shuffle_library(deck, pos, state):
    """Shuffle what is left of the library, as far as a game may use it."""
    return shuffle(deck, pos, min(pos + LIBRARY, len(deck)), state)


# --------------------------------------------------------------------------------------
# The chance of casting a Bomb in time
# --------------------------------------------------------------------------------------

@in_game
def kind(cards, c):
    code = cards.types[c]
    if code == L:
        return cards.mana[c, OFFERS] & EITHER
    if code == R or code == RAMP_LAND:
        return SOL_RING if cards.gives[c] > 1 else FINDER if cards.mana[c, FINDS] > 0 else PIECE
    if code == B and cards.cost[c] <= 5:
        return X_SPELL if cards.short[c] else CHEAP if cards.cost[c] <= 4 else DEAR
    return REST


@njit
def new_notes(cards):
    n = len(cards.types)
    notes = Notes(np.zeros(n, dtype=np.int64), np.zeros(n, dtype=np.int64), np.zeros(1 << TABLE, dtype=NOTE))
    for c in range(n):
        k = kind(cards, c)
        notes.kinds[c], notes.late[c] = k, DEAR if k == X_SPELL else k
    return notes


@in_game
def change(s, k, n):
    """The same spot with `n` more cards of that kind in hand."""
    return Spot(s.turns, s.sources, s.mana, s.drop, s.commander, s.colours, s.owed, s.hand + n * unit(k))


@in_game
def useful(hand):
    """How many useful cards there are: the Bombs and the REST."""
    return count(hand, CHEAP) + count(hand, X_SPELL) + count(hand, DEAR) + count(hand, REST)


@in_game
def next_land(colours, hand):
    """The kind of land to play, or -1: one that makes the colours that are missing, or as many of them as possible, and
    between equal ones the one that makes fewest."""
    best, most = -1, -1
    for k in range(EITHER + 1):
        new = k & ~colours
        worth = (new & 1) + (new >> 1)
        if worth > most and count(hand, k) > 0:
            best, most = k, worth
    return best


@in_game
def finish_turn(s):
    """Play what can be played this turn. Returns whether a Bomb is cast, whether the library is shuffled, and the
    spot at the start of the next turn, before drawing."""
    turns, fixed, mana, drop, commander, colours, owed, hand = s
    k = next_land(colours, hand) if drop else -1
    if k >= 0:
        hand, colours, fixed, mana = hand - unit(k), colours | k, fixed + 1, mana + 1
    bomb = shuffled = 0
    while True:
        if count(hand, SOL_RING) > 0 and mana >= 1:
            hand, mana, fixed = hand - unit(SOL_RING), mana + 1, fixed + 2
        if not commander and colours == EITHER and mana >= 4:
            commander, mana = 1, mana - 4
        if commander and (count(hand, CHEAP) > 0 and mana >= 4 or count(hand, X_SPELL) > 0 and mana >= 4 + (turns != 1)
                          or count(hand, DEAR) > 0 and mana >= 5):
            bomb = 1
            break
        if count(hand, PIECE) + count(hand, FINDER) == 0 or not colours & GREEN or mana < 2:
            break
        if count(hand, FINDER) > 0:
            hand, shuffled = hand - unit(FINDER), 1
        else:
            hand -= unit(PIECE)
        mana, fixed = mana - 2, fixed + 1
    return bomb, shuffled, Spot(turns - 1, fixed, fixed, 1, commander, colours, 0, hand)


@in_game
def move(integer, old, new, width):
    """The cards of a hand or of a library, with the ones of the kind `old` as if they were of the kind `new`."""
    return integer + (integer >> width * old & (1 << width) - 1) * ((1 << width * new) - (1 << width * old))


@in_game
def not_missing(integer, colour, width):
    """The cards of a hand or of a library, when that colour is not missing: the lands that make it are like the ones that
    do not."""
    return move(move(integer, colour, 0, width), EITHER, EITHER - colour, width)


@in_game
def simplest(s, library):
    """The simplest spot, and the simplest library, that are worth the same when none of the next cards is known."""
    hand, have, enough = s.hand, s.colours, 5 if s.commander else 9
    for colour in (GREEN, BLUE):
        if s.colours & colour:
            hand = not_missing(hand, colour, 5)
    for k in range(EITHER + 1):
        n = count(hand, k)
        if n > 0:
            have |= k
            hand -= unit(k) * max(n - s.turns - 1, 0)          # a land each turn
    for colour in (GREEN, BLUE):
        if have & colour:
            library = not_missing(library, colour, COUNT)
    hand = move(hand, FINDER, PIECE, 5)
    # one Bomb is enough, the one that can be cast first, and the others only count as useful cards
    best, many = REST, min(useful(hand), CARDS_LEFT + 1)
    for k in (REST, DEAR, X_SPELL, CHEAP):
        n = count(hand, k)
        if n > 0:
            best, hand = k, hand - unit(k) * n
    if many > 0:
        hand += unit(best) + unit(REST) * (many - 1)
    for k in range(best, REST):                         # so do the ones of the library that are not better
        library = move(library, k, REST, COUNT)
    return Spot(s.turns, min(s.sources, enough), min(s.mana, 15), s.drop, s.commander, s.colours, s.owed, hand), library


# With their type, because Numba compiles one version of `chance` for each plain constant that it is called with, and then the
# code cannot be loaded from the disk (see `on_disk` in lib/compiled.py)
PLAY, DRAW_ONE, UNKNOWN = np.int64(0), np.int64(1), np.int64(-1)


@in_game
def chance(n, s, first, second, third, library, notes):
    """Chance of casting a Bomb in the turns that are left, plus LATER times the one of doing it in the next one, before
    drawing the next `n` cards. `first`, `second` and `third` are the kinds of the next cards, or -1 if they are not known,
    and `library` has how many there are of each kind in the rest."""
    while n == 0 or first >= 0:                         # nothing is left to chance yet
        if n > 0:
            n, s = n - 1, change(s, first, 1)
            first, second, third = second, third, UNKNOWN
            continue
        bomb, shuffled, after = finish_turn(s)
        if bomb and s.turns > 0:                        # the Bomb itself is still counted
            return 1.0 + TIE * (useful(s.hand) > CARDS_LEFT)
        if bomb or s.turns == 0:
            return LATER * bomb
        if shuffled:
            first = second = third = UNKNOWN
        n, s = 1 + s.owed, after

    s, library = simplest(s, library)
    game = n | s.turns << 8 | s.sources << 12 | s.mana << 16 | s.drop << 20 | s.commander << 21 | s.colours << 22 | s.owed << 24
    note = notes.spots[np.int64((np.uint64(s.hand) * np.uint64(0xBF58476D1CE4E5B9) ^ np.uint64(library) * GOLDEN
                                 ^ np.uint64(game) * np.uint64(0x94D049BB133111EB)) >> np.uint64(64 - TABLE))]
    if note["hand"] == s.hand and note["library"] == library and note["game"] == game:
        return note["value"]
    value, cards = 0.0, 0
    for k in range(IN_LIBRARY):
        same = library >> COUNT * k & MANY
        if same > 0:
            value += same * chance(n - 1, change(s, k, 1), UNKNOWN, UNKNOWN, UNKNOWN, library, notes)
            cards += same
    value /= max(cards, 1)
    note["game"], note["hand"], note["library"], note["value"] = game, s.hand, library, value
    return value


@in_game
def rest_of_library(deck, start, notes):
    """How many cards of each kind there are from `start` on, in one integer."""
    library = 0
    for i in range(start, len(deck)):
        k = notes.kinds[deck[i]]
        library += 1 << COUNT * (k if k < IN_LIBRARY else PIECE)
    return library


@in_game
def next_kinds(deck, start, stop, notes):
    """Kinds of the next three cards from `start` on, or -1 for the ones from `stop` on, which are not known."""
    kinds = notes.kinds
    return (kinds[deck[start]] if start < stop else UNKNOWN, kinds[deck[start + 1]] if start + 1 < stop else UNKNOWN,
            kinds[deck[start + 2]] if start + 2 < stop else UNKNOWN)


@in_game
def look(hand, size, cards, board, pool, played, turn, commander, spell, notes):
    """The spot of the game, after paying for `spell`."""
    colours = BLUE * (cards.mana[spell, NEEDS_BLUE] > 0)
    if count(board.rest, LAND_TYPES) & YAVIMAYA or cards.mana[spell, NEEDS_GREEN] > 0:
        colours |= GREEN
    both = board.now + board.later
    for makes in (GREEN, BLUE, EITHER):
        if count(both, makes) + count(both, RAMP + makes) > 0:
            colours |= makes
    if count(both, GROVE) + count(both, VERGE) + count(board.rest, FILTERS) > 0:
        colours = EITHER
    mine = 0
    for j in range(size):
        mine += unit(notes.kinds[hand[j]])
    return Spot(max(5 - turn, 1), sources(board), total(pool), int(not played), int(commander), colours,
                count(board.rest, OWED), mine)


# --------------------------------------------------------------------------------------
# The spells
# --------------------------------------------------------------------------------------

@in_game
def draws_it(rule, c, cards, takes):
    """How many cards are drawn after looking at the library, if `c` is on top."""
    return np.int64(rule == SCRY or (rule == CREATURE and cards.is_a[c] & takes > 0))


@in_game
def scry(n, rule, s, deck, pos, known, cards, takes, notes):
    """Leave each of the next `n` cards on top, in any order, or at the bottom, which is the same as skipping it. The
    library is known up to `known`. Returns the position in the deck, and up to where the library is known."""
    kinds, end = notes.kinds, max(known, pos + n)
    library, below = rest_of_library(deck, end, notes), next_kinds(deck, pos + n, end, notes)
    best, stay, i1, i2, i3 = 0.0, 0, pos, pos, pos
    if rule == CREATURE and below[0] < 0:               # nothing stays: the next card is drawn if it is a creature
        for i in range(end, len(deck)):
            value = chance(draws_it(rule, deck[i], cards, takes), s, kinds[deck[i]], UNKNOWN, UNKNOWN, library, notes)
            best += value / (len(deck) - end)
    else:
        best = chance(draws_it(rule, deck[pos + n], cards, takes), s, below[0], below[1], below[2], library, notes)
    for a in range(n):
        for b in range(-1, n):
            for c in range(-1, n):
                if b == a or (c >= 0 and (b < 0 or c == a or c == b)):
                    continue
                first, second, third = kinds[deck[pos + a]], below[0], below[1]
                if b >= 0:
                    second, third = kinds[deck[pos + b]], kinds[deck[pos + c]] if c >= 0 else below[0]
                value = chance(draws_it(rule, deck[pos + a], cards, takes), s, first, second, third, library, notes)
                if value > best + 1e-9:
                    best, stay = value, 1 + (b >= 0) + (c >= 0)
                    i1, i2, i3 = pos + a, pos + max(b, 0), pos + max(c, 0)
    top = deck[i1], deck[i2], deck[i3]
    pos += n - stay
    for i in range(stay):
        deck[pos + i] = top[i]
    return pos, end


@in_game
def any_order(n, s, deck, pos, notes, state):
    """Put back the next three cards in any order, or shuffle, before drawing `n`. Returns up to where the library is
    known, and the random state."""
    top, k, best = (deck[pos], deck[pos + 1], deck[pos + 2]), next_kinds(deck, pos, pos + 3, notes), -1.0
    library = rest_of_library(deck, pos + 3, notes)
    for a in range(3):
        for b in range(3):
            if a != b:
                c = 3 - a - b
                value = chance(n, s, k[a], k[b], k[c], library, notes)
                if value > best + 1e-9:
                    best = value
                    deck[pos], deck[pos + 1], deck[pos + 2] = top[a], top[b], top[c]
    if chance(n, s, UNKNOWN, UNKNOWN, UNKNOWN, rest_of_library(deck, pos, notes), notes) > best + 1e-9:
        return pos, shuffle_library(deck, pos, state)
    return pos + 3, state


@in_game
def find_card(hand, size, cards, k, skip, notes):
    """Position in hand of the card of that kind that is missed least, or -1: the Others go before the draw spells."""
    best, lowest = -1, 9
    for j in range(size):
        if j != skip and notes.kinds[hand[j]] == k:
            code = cards.types[hand[j]]
            order = 2 if code == D or code == FREE_DRAW else 1 if code == B else 0
            if order < lowest:
                best, lowest = j, order
    return best


@in_game
def give_up_two(rule, n, hand, size, deck, pos, known, cards, board, pool, played, turn, commander, spell, notes):
    """Draw `n` cards, and put two of the hand on top, or discard them. If the chance is the same, lands and ramp go
    before the rest. Returns the hand size, the position in the deck, and up to where the library is known."""
    for _ in range(n):
        hand[size] = deck[pos]
        size, pos = size + 1, pos + 1
    known = max(known, pos)
    s, library = look(hand, size, cards, board, pool, played, turn, commander, spell, notes), rest_of_library(deck, known, notes)
    next1, next2, next3 = next_kinds(deck, pos, known, notes)
    best, first, second = -1.0, 0, 1
    for y in GIVE_UP:
        j = find_card(hand, size, cards, y, -1, notes)
        for x in GIVE_UP:
            i = find_card(hand, size, cards, x, j, notes) if j >= 0 else -1
            if i >= 0:
                left = change(change(s, x, -1), y, -1)
                value = (chance(PLAY, left, x, y, next1, library, notes) if rule == PUT_BACK else
                         chance(PLAY, left, next1, next2, next3, library, notes))
                if value > best + 1e-9:
                    best, first, second = value, i, j
    if rule == PUT_BACK:
        pos -= 2
        deck[pos], deck[pos + 1] = hand[first], hand[second]
    size = leave(hand, size, max(first, second))
    return leave(hand, size, min(first, second)), pos, known


@in_game
def take(n, s, deck, pos, known, cards, takes, notes):
    """Which of the next `n` cards goes to the hand, as a position in the deck, or -1 if none does. `takes` are the types
    of card that can be taken, as bits, or 0 if any of them can."""
    end = max(known, pos + n)
    library, below = rest_of_library(deck, end, notes), next_kinds(deck, pos + n, end, notes)
    best, chosen = -1.0, -1
    if takes:
        best = chance(PLAY, s, below[0], below[1], below[2], library, notes)
    for i in range(pos, pos + n):
        if not takes or cards.is_a[deck[i]] & takes:
            value = chance(PLAY, change(s, notes.kinds[deck[i]], 1), below[0], below[1], below[2], library, notes)
            if value > best + 1e-9:
                best, chosen = value, i
    return chosen


@in_game
def next_card(deck, pos, stop, cards, land):
    """Position of the next card that is a land, or that is not, before `stop`, or -1."""
    for i in range(pos, stop):
        if (cards.types[deck[i]] == L) == land:
            return i
    return -1


@in_game
def worth_next(land, s, deck, pos, known, cards, library, notes):
    """What it is worth to take the next card that is a land, or that is not."""
    i = next_card(deck, pos, known, cards, land)
    if i >= 0:                                          # it is already known
        below = next_kinds(deck, i + 1, known, notes)
        return chance(PLAY, change(s, notes.kinds[deck[i]], 1), below[0], below[1], below[2], library, notes)
    value, n = 0.0, 0
    for k in range(IN_LIBRARY):
        same = library >> COUNT * k & MANY
        if same > 0 and (k <= EITHER) == land:
            value += same * chance(PLAY, change(s, k, 1), UNKNOWN, UNKNOWN, UNKNOWN, library, notes)
            n += same
    return value / max(n, 1)


@in_game
def cast_spell(j, hand, size, deck, pos, known, cards, board, pool, played, turn, commander, state, notes):
    """Resolve the draw spell hand[j], once it is paid. `known` is up to where the library is known. Returns the hand
    size, the position in the deck, `known`, the board and the random state."""
    c, now, later, rest = hand[j], board.now, board.later, board.rest
    rule, n, takes = cards.draw[c], np.int64(cards.scry[c]), cards.takes[c]
    if turn > SHORT_TURN:
        notes = Notes(notes.late, notes.late, notes.spots)
    size = leave(hand, size, j)
    if rule == LATER_CARD or rule == FILTER_ONCE:
        rest += unit(OWED) + unit(STARS) * (rule == FILTER_ONCE)
        return size, pos, max(known, pos + n), Board(now, later, rest), state
    if rule == PUT_BACK or rule == DISCARD:
        size, pos, known = give_up_two(rule, n, hand, size, deck, pos, known, cards, board, pool, played, turn, commander,
                                       c, notes)
        return size, pos, known, board, state
    if rule == FIX:
        board = enchant_land(board)
    elif rule == FILTER_CARD:
        board = Board(now, later, rest + unit(FILTERS))
    elif rule == ORDER_LATER:
        board = Board(now, later, rest + unit(OWED))
    elif rule == THEN_SCRY:
        hand[size] = deck[pos]
        size, pos = size + 1, pos + 1
    if n > 0 or rule == LAND_OR_NOT:
        s = look(hand, size, cards, board, pool, played, turn, commander, c, notes)
        if rule == ANY_ORDER or rule == ORDER_LATER:
            known, state = any_order(np.int64(rule == ANY_ORDER), s, deck, pos, notes, state)
        elif rule == SCRY or rule == THEN_SCRY or rule == CREATURE:
            pos, known = scry(n, rule, s, deck, pos, known, cards, takes, notes)
        elif rule == TAKE or rule == LAND_OR_NOT:
            if rule == TAKE:
                i = take(n, s, deck, pos, known, cards, takes, notes)
                pos += n
            else:                                       # whether it is better to take the next land than the next other card
                known = max(known, pos)
                library = rest_of_library(deck, known, notes)
                land = (worth_next(True, s, deck, pos, known, cards, library, notes)
                        > worth_next(False, s, deck, pos, known, cards, library, notes) + 1e-9)
                i = next_card(deck, pos, len(deck), cards, land)
                pos = i + 1
            if i >= 0:
                hand[size] = deck[i]
                size += 1
            return size, pos, max(known, pos), board, state
    if rule == THEN_SCRY or rule == ORDER_LATER or (rule == CREATURE and not cards.is_a[deck[pos]] & takes):
        return size, pos, known, board, state
    hand[size] = deck[pos]
    return size + 1, pos + 1, known, board, state


@in_game
def cast_free(hand, size, deck, pos, known, cards, board, before):
    """Cast the draw cards that cost no mana and go before the place `before` of the order. Their card comes now, or at the
    start of the next turn. Returns the hand size, the position in the deck, up to where the library is known and the board."""
    j = 0
    while j < size:
        c = hand[j]
        if cards.types[c] != FREE_DRAW or cards.first[c] >= before:
            j += 1
            continue
        size = leave(hand, size, j)
        if cards.draw[c] == LATER_CARD:
            board = Board(board.now, board.later, board.rest + unit(OWED))
            known = max(known, pos + np.int64(cards.scry[c]))
        else:
            hand[size] = deck[pos]
            size, pos = size + 1, pos + 1
    return size, pos, known, board

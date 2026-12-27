"""
The mana base of the real deck: colours, lands that enter tapped and what each ramp piece brings.

lib.cards reads these facts from the text of the cards. Here they become a table of numbers
(`mana_table`) and the rules of the game that depend on them, for the Monte Carlo of
lib.optimization:

  - `pay`: a spell needs its total mana and its coloured mana. Generic mana comes first from the
    colourless sources, then from the green ones, then from the blue ones, and at the end from the
    ones that make both. So as much blue mana as possible is left for a counterspell. But no spell is
    lost for that: if a later one needs the green mana, it was a blue source that paid. A spell is
    rejected only if there is no way of tapping the sources that pays for it.
  - `put_land`: a land that enters tapped gives mana from the next turn on.
  - `put_best_land`: when there are several lands to choose from (in hand, or in the library for
    a spell that looks for one), it is the one that lets the cards in hand do most this turn and
    in the next two. The same decides between two ramp pieces that give the same mana.

What the text of the cards leaves open is decided here:

  - It is a table of four players. The life of Breeding Pool is always paid.
  - Exotic Orchard makes each colour in 7 of 8 games: half of the decks have that colour, and
    there are three opponents. They have eight lands from turn 4 on, and on turn 3 in half of the
    games.
  - The abilities of the lands that do something else than making mana are not used.
"""
from typing import NamedTuple

import numpy as np
from numba import njit

from lib.compiled import in_game
from lib.simulation import RAMP_LAND, leave

L, R, B, D = 1, 2, 3, 4                       # type codes of lib.simulation
COMMANDER_MANA = 4
SHORT_TURN, SHORT_MANA = 4, 4                 # when an X spell is cast for less than usual, and for how much (see `price`)

# Colours of a source, as bits (0 is colourless). A search finds a land type, or any basic land
GREEN, BLUE, EITHER, ANY_BASIC = 1, 2, 3, 4

# Columns of the table of cards. OFFERS are all the colours that a land may bring, for the mulligan. KIND is the same
# for the lands, or the ramp pieces, that work in the same way
(NEEDS_GREEN, NEEDS_BLUE, NEEDS_BASIC, MAKES, RULE, ENTERS, ASKS, TYPES, BASIC, FINDS, READY, OFFERS, KIND) = range(13)

# Names of lib.cards, in the order of their codes
RULES = ("", "source", "landfall", "search", "from hand", "top four", "one of two", "second colour", "filter",
         "opponents' colours", "all lands are forests")
(PLAIN, SOURCE, LANDFALL, SEARCH, FROM_HAND, TOP_FOUR, ONE_OF_TWO, SECOND_COLOUR, FILTER,
 OPPONENTS, ALL_FORESTS) = range(len(RULES))
WAYS = ("untapped", "tapped", "untapped with 2+ other lands", "untapped with 2 or fewer other lands",
        "untapped with 2+ basics", "untapped if opponents have 8+ lands", "untapped with a type in play",
        "untapped with a type in hand")
(UNTAPPED, TAPPED, TWO_OTHERS, FEW_OTHERS, TWO_BASICS, RICH_OPPONENTS, TYPE_IN_PLAY, TYPE_IN_HAND) = range(len(WAYS))

# For the choice of a land, each card is an integer (see `fact`): its position in hand, the columns of the table and five
# more, which are its type, its mana, what it gives if it is a ramp piece, its place in the order in which spells are cast,
# and whether it is an X spell that can be cast for SHORT_MANA
CODE, COST, GIVES, ORDER, SHORT = range(KIND + 1, KIND + 6)
WIDTHS = (3, 3, 1, 2, 4, 3, 2, 2, 1, 3, 1, 2, 6, 3, 5, 4, 7, 1)     # bits of each one
POSITION = 6                                                        # bits of the position
SHIFTS = tuple(POSITION + sum(WIDTHS[:k]) for k in range(len(WIDTHS)))
# The land that a search is expected to find: a basic one of a colour, or a dual one
FOUND = tuple(makes << SHIFTS[TYPES] | (makes != EITHER) << SHIFTS[BASIC] for makes in range(EITHER + 1))

# The board is three integers with counts of five bits (see `Board`). Places of the sources that can be used, and of the ones
# that can be used from the next turn on: the lands that make each colour, those that work like Flooded Grove and like
# Willowrush Verge, and the other sources of each colour
GROVE, VERGE, RAMP, PLACES = 4, 5, 6, 10
# Places of the other counts. LAND_TYPES and RIVALS are not counts, but bits: the types in play, and what the opponents have.
# FILTERS change one mana for another of any colour in this turn, STARS will do it in the next one, and OWED are the cards
# that come at its start: the last three are for the draw cards (lib.draw)
COBRAS, LANDS, FALLS, BASICS, LAND_TYPES, TURN, RIVALS, DUALS, FILTERS, STARS, OWED = range(11)
YAVIMAYA = 4                                                        # in LAND_TYPES: every land is a Forest too
EIGHT_LANDS = 4                                                     # in RIVALS, with the colours of Exotic Orchard

# Look-ahead: turns after this one, what each thing is worth, and how much less it is worth a turn later. The last three
# only decide between lands that allow the same: first the ones that enter tapped, and then the ones that make both colours.
# If Vineglimmer Snarl enters tapped on turn 1, it goes between the two. It may enter untapped later, so another tapped land
# goes first, even if it was going to come next turn: that is worth 0.05 / 2, and Snarl 0.02 + 0.0025
DEPTH, DISCOUNT = np.int64(2), 0.5
FIRST_BOMB, MORE_BOMBS, COMMANDER_VALUE, FIRST_RAMP, MORE_RAMP, DRAW_SPELL = 10.0, 1.0, 10.0, 3.0, 1.0, 0.3
TAPPED_FIRST, DUAL_FIRST, SNARL_FIRST = 0.05, 0.02, 0.0025


# --------------------------------------------------------------------------------------
# Random numbers
# --------------------------------------------------------------------------------------

GOLDEN = np.uint64(0x9E3779B97F4A7C15)


@njit(inline='always')
def _mix(x):
    x = (x ^ (x >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9)
    x = (x ^ (x >> np.uint64(27))) * np.uint64(0x94D049BB133111EB)
    return x ^ (x >> np.uint64(31))


@njit(inline='always')
def _below(state, n):
    """Random integer in 0..n-1."""
    return np.int64(((_mix(state) >> np.uint64(32)) * np.uint64(n)) >> np.uint64(32))


# --------------------------------------------------------------------------------------
# Table of the cards
# --------------------------------------------------------------------------------------

def bits(letters):
    return (GREEN if "G" in letters else 0) | (BLUE if "U" in letters else 0)


def mana_table(cards, types, others=(), colours=True, tapped=True):
    """One row per card, from what lib.cards has read. `others` are more columns that tell two
    cards apart (cost, mana that they give...). Without `colours`, any mana pays for anything.
    Without `tapped`, every land can be used at once, and every ramp piece gives its mana from
    the next turn on. Without both, it is the model of Tests 1 to 7."""
    table = np.zeros((len(cards), KIND + 1), dtype=np.int64)
    for card, kind, row in zip(cards, types, table):
        data = card["mana"]
        row[NEEDS_GREEN], row[NEEDS_BLUE] = (data.get("cost", "").count(c) for c in "GU")
        row[NEEDS_BASIC] = data.get("snow", False)      # its mana comes from a snow land: the basics are taken as such
        row[MAKES], row[RULE] = bits(data.get("makes", "")), RULES.index(data.get("rule", ""))
        row[ENTERS], row[ASKS] = WAYS.index(data.get("enters", "untapped")), bits(data.get("asks", ""))
        row[TYPES], row[BASIC] = bits(data.get("types", "")), "Basic" in card["type_line"]
        row[FINDS] = ANY_BASIC if data.get("finds") == "basic" else bits(data.get("finds", ""))
        row[READY] = data.get("ready", kind == L and row[ENTERS] == UNTAPPED)
        if row[RULE] == SECOND_COLOUR and (row[MAKES], row[ASKS]) != (BLUE, EITHER):
            raise NotImplementedError(f"{card['name']}: only Willowrush Verge is modelled")
        row[OFFERS] = EITHER if row[RULE] == SECOND_COLOUR or row[FINDS] == ANY_BASIC else row[MAKES] | row[FINDS]
        if not tapped:
            row[ENTERS] = UNTAPPED
            row[READY] &= row[RULE] == SOURCE
            if row[RULE] in (LANDFALL, TOP_FOUR):
                row[RULE], row[MAKES] = SOURCE, EITHER
        if not colours:
            row[[NEEDS_GREEN, NEEDS_BLUE, NEEDS_BASIC]], row[[MAKES, OFFERS]] = 0, EITHER
            if kind == L and row[RULE] != SEARCH:
                row[RULE] = PLAIN
        if not colours and not tapped:
            row[RULE] = PLAIN if kind == L else SOURCE if row[RULE] == SEARCH else row[RULE]
            row[[ASKS, TYPES, BASIC, FINDS]] = 0
            row[READY] &= kind != L
    for group in (np.isin(types, (L,)), np.isin(types, (R, RAMP_LAND))):
        if group.any():
            table[group, KIND] = np.unique(np.column_stack([table, *others])[group], axis=0, return_inverse=True)[1].ravel()
    if table[:, KIND].max() >> WIDTHS[KIND]:
        raise NotImplementedError("too many kinds of lands or ramp pieces")
    return table


# --------------------------------------------------------------------------------------
# Paying
# --------------------------------------------------------------------------------------

class Pool(NamedTuple):
    """Mana that can still be spent this turn."""
    free: int       # colourless
    single: int     # from sources that make only one colour
    low: int        # how many of those are green: `low` if the green ones paid for the generic mana, which is the rule,
    high: int       # and `high` if the blue ones did, because a spell that comes later needs the green mana
    either: int     # from sources that make both colours


CANNOT = Pool(-1, 0, 0, 0, 0)


@in_game
def total(pool):
    return pool.free + pool.single + pool.either


@in_game
def untapped(pool):
    """The sources that are still untapped: colourless, green, blue and the ones that make both. The green ones have paid
    before the blue ones, so there is as much blue mana as possible."""
    return pool.free, pool.low, pool.single - pool.low, pool.either


@in_game
def add(pool, makes, n):
    """`n` more mana of that colour."""
    if makes == EITHER:
        return Pool(pool.free, pool.single, pool.low, pool.high, pool.either + n)
    if makes == 0:
        return Pool(pool.free + n, pool.single, pool.low, pool.high, pool.either)
    green = n if makes == GREEN else 0
    return Pool(pool.free, pool.single + n, pool.low + green, pool.high + green, pool.either)


@in_game
def through_filter(pool, forests):
    """Flooded Grove turns one coloured mana into two of any colours. Alone, it makes a colourless one."""
    if pool.single > 0:
        rest = pool.single - 1
        return Pool(pool.free, rest, max(pool.low - 1, 0), min(pool.high, rest), pool.either + 2)
    return add(pool, EITHER if pool.either > 0 else GREEN if forests else 0, 1)


@in_game
def any_colour(pool):
    """Change one mana for another of any colour, if there is one that makes less than both."""
    if pool.free > 0:
        return Pool(pool.free - 1, pool.single, pool.low, pool.high, pool.either + 1)
    if pool.single > 0:
        rest = pool.single - 1
        return Pool(0, rest, max(pool.low - 1, 0), min(pool.high, rest), pool.either + 1)
    return pool


@in_game
def pay(pool, cost, green, blue):
    """What is left after paying `cost` mana, `green` and `blue` of them coloured, or CANNOT
    (its `free` is negative). `untapped` says which sources they are."""
    free, single, low, high, either = pool
    if cost > free + single + either:
        return CANNOT
    if max(low, green) <= min(high, single - blue):     # the sources of one colour are enough
        low, high = max(low, green) - green, min(high, single - blue) - green
        single -= green + blue
    else:                                               # as many of them as possible, and the rest from the others
        greens = min(max(min(green, single - blue), low), high)
        from_green, from_blue = min(greens, green), min(single - greens, blue)
        either -= green + blue - from_green - from_blue
        if either < 0:
            return CANNOT
        single -= from_green + from_blue
        low = high = greens - from_green
    generic = max(cost - green - blue, 0)               # colourless, green, blue, and then the ones that make both
    n = min(generic, free)
    free, generic = free - n, generic - n
    n = min(generic, single)
    single -= n
    return Pool(free, single, max(low - n, 0), min(high, single), either - (generic - n))


@in_game
def price(pool, cards, c, turn):
    """The mana that a card costs now. An X spell waits until there is mana for a good X, but on turn 4 the plan needs a Bomb:
    if exactly 4 mana are left, it is cast for 4."""
    return SHORT_MANA if cards.short[c] and turn == SHORT_TURN and total(pool) == SHORT_MANA else cards.cost[c]


@in_game
def pay_card(pool, cards, c, turn):
    return pay(pool, price(pool, cards, c, turn), cards.mana[c, NEEDS_GREEN], cards.mana[c, NEEDS_BLUE])


@in_game
def pay_commander(pool, cards):
    return pay(pool, COMMANDER_MANA, cards.commander[0], cards.commander[1])


# --------------------------------------------------------------------------------------
# The board
# --------------------------------------------------------------------------------------

class Board(NamedTuple):
    """What there is in play, in three integers. The places of their counts are above, with the other constants. A board
    never changes: what puts something into play returns another one."""
    now: int        # sources that can be used
    later: int      # the ones that can be used from the next turn on
    rest: int       # the other counts


@in_game
def count(integer, place):
    """The count that an integer has in that place."""
    return integer >> 5 * place & 31


@in_game
def unit(place):
    """What has to be added to an integer to count one more in that place."""
    return 1 << 5 * place


@in_game
def fact(card, column):
    """One of the data of a card, from its integer."""
    return card >> SHIFTS[column] & (1 << WIDTHS[column]) - 1


@in_game
def mark(card):
    """The position in hand of a card, as a bit."""
    return 1 << (card & (1 << POSITION) - 1)


@in_game
def start_turn(board):
    """What entered tapped, and the creatures that make mana, can be used from now on."""
    return Board(board.now + board.later, 0, board.rest - unit(FALLS) * count(board.rest, FALLS) + unit(TURN))


@in_game
def sources(board):
    """How many mana there will be next turn, without another land."""
    n, both = count(board.rest, COBRAS), board.now + board.later
    for place in range(PLACES):
        n += count(both, place)
    return n


@in_game
def turn_mana(board):
    """The mana of the turn, before spending any of it."""
    now, types = board.now, count(board.rest, LAND_TYPES)
    free, green, blue, either = count(now, 0), count(now, GREEN), count(now, BLUE), count(now, EITHER)
    if types & YAVIMAYA:
        free, green, blue, either = 0, green + free, 0, either + blue
    if types:                                           # what Willowrush Verge needs to make green
        either += count(now, VERGE)
    else:
        blue += count(now, VERGE)
    green += count(now, RAMP + GREEN)
    either += count(now, RAMP + EITHER) + count(board.rest, COBRAS) * count(board.rest, FALLS)
    pool = Pool(free + count(now, RAMP), green + blue + count(now, RAMP + BLUE), green, green, either)
    for _ in range(count(now, GROVE)):
        pool = through_filter(pool, types & YAVIMAYA)
    for _ in range(count(board.rest, FILTERS)):
        pool = any_colour(pool)
    return pool


@in_game
def enchant_land(board):
    """A land makes both colours from now on: one of the colour with most lands."""
    now = board.now
    for place in ((GREEN, BLUE, 0) if count(now, GREEN) >= count(now, BLUE) else (BLUE, GREEN, 0)):
        if count(now, place) > 0:
            return Board(now - unit(place) + unit(EITHER), board.later, board.rest)
    return board


@in_game
def nothing_to_cast(plays):
    """Whether one mana of any colour would not cast any spell of the hand."""
    for i in range(plays.n_spells):
        card = plays.spells[i]
        if fact(card, COST) == 1 and not fact(card, NEEDS_BASIC):
            return False
    return True


@in_game
def enters_tapped(card, board, used, plays):
    """Whether a land would enter tapped now. `plays` has the lands in hand, and `used` are the cards of the hand that are
    no longer there, as bits."""
    way, asks, rest = fact(card, ENTERS), fact(card, ASKS), board.rest
    if way == UNTAPPED or way == TAPPED:
        return way == TAPPED
    if way == TWO_OTHERS:
        return count(rest, LANDS) < 2
    if way == FEW_OTHERS:
        return count(rest, LANDS) > 2
    if way == TWO_BASICS:
        return count(rest, BASICS) < 2
    if way == RICH_OPPONENTS:
        turn = count(rest, TURN)
        return turn < 3 or (turn == 3 and not count(rest, RIVALS) & EIGHT_LANDS)
    if way == TYPE_IN_PLAY:
        types = count(rest, LAND_TYPES)
        return not (types | (GREEN if types & YAVIMAYA else 0)) & asks
    # Vineglimmer Snarl shows a card of the hand to enter untapped. On turn 1, only if its mana is for something
    if count(rest, TURN) == 1 and nothing_to_cast(plays):
        return True
    for i in range(plays.n_lands):
        if not used & mark(plays.lands[i]) and fact(plays.lands[i], TYPES) & asks:
            return False
    return True


@in_game
def colours(card, option, board):
    """The colours that a land makes, for each of the ways in which it can enter."""
    rule = fact(card, RULE)
    if rule == ONE_OF_TWO:
        return option + 1
    return count(board.rest, RIVALS) & EITHER if rule == OPPONENTS else fact(card, MAKES)


@in_game
def put_land(board, pool, card, makes, tapped):
    """A land enters. Returns the board, and the mana with what it gives this turn. The lands that were already there do not
    change with it until the next turn, unless `turn_mana` is used again."""
    rule = fact(card, RULE)
    rest = board.rest + unit(LANDS) + unit(FALLS) + unit(BASICS) * fact(card, BASIC)
    rest |= unit(LAND_TYPES) * (fact(card, TYPES) | (YAVIMAYA if rule == ALL_FORESTS else 0))
    types, pool = count(rest, LAND_TYPES), add(pool, EITHER, count(rest, COBRAS))
    place = unit(GROVE if rule == FILTER else VERGE if rule == SECOND_COLOUR else makes)
    if tapped:
        return Board(board.now, board.later + place, rest), pool
    board = Board(board.now + place, board.later, rest)
    if rule == FILTER:
        return board, through_filter(pool, types & YAVIMAYA)
    if rule == SECOND_COLOUR and types:
        makes = EITHER
    return board, add(pool, makes | (GREEN if types & YAVIMAYA else 0), 1)


@in_game
def expected(board, pool, card):
    """What a ramp piece, or a land that looks for another, is expected to give. If it looks for a land, a dual one if there
    is any left. The others give what they say. Returns the board and the mana."""
    now, later, rest = board
    rule, finds, makes = fact(card, RULE), fact(card, FINDS), fact(card, MAKES)
    if rule == LANDFALL:
        return Board(now, later, rest + unit(COBRAS)), pool
    if rule == SOURCE:                                  # creatures give their mana from the next turn on. So does Sol Ring
        n = fact(card, GIVES)                           # on turn 1 if colours are ignored: it would pay for another ramp piece
        if fact(card, READY) and (makes == 0 or count(rest, TURN) > 1):
            return Board(now + unit(RAMP + makes) * n, later, rest), add(pool, makes, n)
        return Board(now, later + unit(RAMP + makes) * n, rest), pool
    if rule == SEARCH:
        if finds != ANY_BASIC and count(rest, DUALS) > 0:
            makes, rest = EITHER, rest - unit(DUALS)
        elif finds == GREEN or finds == BLUE:
            makes = finds
        else:                                           # the colour with fewer sources
            both = now + later
            green, blue = count(both, GREEN) + count(both, RAMP + GREEN), count(both, BLUE) + count(both, RAMP + BLUE)
            makes = GREEN if green <= blue else BLUE
        return put_land(Board(now, later, rest), pool, FOUND[makes], makes, not fact(card, READY))
    # Planar Genesis: a land, but its colour is not sure
    return Board(now, later + unit(RAMP + (0 if rule == TOP_FOUR else EITHER)), rest), pool


# --------------------------------------------------------------------------------------
# Which card to use
# --------------------------------------------------------------------------------------

@in_game
def dearest(hand, size, cards, code, pool, turn):
    """Position in hand of the most expensive card of that type that can be paid, or -1. If two cost the same, an X spell
    goes last, because it can be cast for more later."""
    best, most = -1, -1
    for j in range(size):
        c = hand[j]
        if cards.types[c] == code:
            worth = 2 * price(pool, cards, c, turn) - cards.short[c]
            if worth > most and pay_card(pool, cards, c, turn).free >= 0:
                best, most = j, worth
    return best


@in_game
def ramp_score(cards, c):
    """Order of the ramp pieces: the one that gives most mana first, then the ones that always
    work, and Tangled Florahedron last. -1 for the other cards."""
    if cards.types[c] == RAMP_LAND:
        return 0
    return 2 * cards.gives[c] - cards.digs[c] if cards.types[c] == R else -1


# Columns of the lands to choose from: position in hand (-1 if it does not come from the hand), card, colour that it
# makes, whether it enters tapped whatever its text says, and whether it comes from the library
PLACE, CARD, COLOUR, FORCED, SEARCHED = range(5)


class Memory(NamedTuple):
    """Working space for the choice of lands and ramp, to be used again in every game."""
    facts: np.ndarray       # each card as an integer
    spells: np.ndarray      # the spells in hand, and the lands, as integers with their position
    lands: np.ndarray
    options: np.ndarray     # lands to choose from


class Plays(NamedTuple):
    """What the look-ahead can play."""
    spells: np.ndarray      # Bombs first, from the most expensive one, then ramp and then draw spells
    lands: np.ndarray
    n_spells: int
    n_lands: int
    green: int              # mana of the commander
    blue: int


@in_game
def all_facts(cards, c):
    """A card as an integer. What does not fit is cut to the most that does."""
    code, score, facts = np.int64(cards.types[c]), ramp_score(cards, c), 0
    order = 90 + 2 * cards.cost[c] - cards.short[c] if code == B else 1 if code == D else 50 + score if score >= 0 else 0
    for column in range(SHORT + 1):
        value = (cards.mana[c, column] if column <= KIND else code if column == CODE else cards.cost[c] if column == COST else
                 cards.gives[c] if column == GIVES else order if column == ORDER else cards.short[c])
        facts |= min(value, (1 << WIDTHS[column]) - 1) << SHIFTS[column]
    return facts


@in_game
def for_less(card):
    """An X spell as a card that costs SHORT_MANA. It is still behind the others that cost the same (see `dearest`)."""
    less = fact(card, COST) - SHORT_MANA
    return card - (less << SHIFTS[COST]) - (2 * less << SHIFTS[ORDER])


@njit
def new_memory(cards):
    memory = Memory(np.zeros(len(cards.types), dtype=np.int64), np.zeros(64, dtype=np.int64), np.zeros(64, dtype=np.int64),
                    np.zeros((256, SEARCHED + 1), dtype=np.int64))
    for c in range(len(cards.types)):
        memory.facts[c] = all_facts(cards, c)
    return memory


@in_game
def find_plays(hand, size, cards, memory):
    """The spells of the hand, in the order in which they are cast, and the lands. An X spell is there twice: with its usual
    cost, and with the one that it has on turn 4 if there is no more mana."""
    spells, lands, n_spells, n_lands = memory.spells, memory.lands, 0, 0
    for j in range(size):
        card = memory.facts[hand[j]] | j
        if fact(card, CODE) == L:
            lands[n_lands] = card
            n_lands += 1
        elif fact(card, ORDER) > 0:
            for again in range(1 + fact(card, SHORT)):
                card = for_less(card) if again else card
                i = n_spells
                while i > 0 and fact(spells[i - 1], ORDER) < fact(card, ORDER):
                    spells[i] = spells[i - 1]
                    i -= 1
                spells[i] = card
                n_spells += 1
    return Plays(spells, lands, n_spells, n_lands, cards.commander[0], cards.commander[1])


@in_game
def _cast_commander(pool, value, plays):
    """The mana, whether the commander is in play, and the value, after casting it if it can be paid."""
    rest = pay(pool, COMMANDER_MANA, plays.green, plays.blue)
    if rest.free >= 0:
        return rest, True, value + COMMANDER_VALUE
    return pool, False, value


@in_game
def _cast_all(board, pool, commander, used, plays):
    """Value of what the cards in hand can still do this turn, and the game after it. `used` are the cards that have left
    the hand, as bits."""
    value, bombs, ramps, draws = 0.0, 0, 0, 0
    if not commander:
        pool, commander, value = _cast_commander(pool, value, plays)
    for i in range(plays.n_spells):
        card = plays.spells[i]
        code = fact(card, CODE)
        if used & mark(card) or (code == B and not commander) or (
                code == D and (draws > 0 or (fact(card, NEEDS_BASIC) and not count(board.rest, BASICS)))):
            continue
        if fact(card, SHORT) and fact(card, COST) == SHORT_MANA and not (
                count(board.rest, TURN) == SHORT_TURN and total(pool) == SHORT_MANA):
            continue                                   # an X spell for less, when it has its usual cost (see `price`)
        rest = pay(pool, fact(card, COST), fact(card, NEEDS_GREEN), fact(card, NEEDS_BLUE))
        if rest.free < 0:
            continue
        pool, used = rest, used | mark(card)
        if code == B:
            value += FIRST_BOMB if bombs == 0 else MORE_BOMBS
            bombs += 1
        elif code == D:
            value += DRAW_SPELL
            draws += 1
        else:
            value += FIRST_RAMP if ramps == 0 else MORE_RAMP
            ramps += 1
            board, pool = expected(board, pool, card)
            if not commander:                          # Sol Ring may pay for the commander
                pool, commander, value = _cast_commander(pool, value, plays)
    return value, board, pool, commander, used


@in_game
def look_ahead(depth, board, pool, commander, used, plays):
    """Value of what the cards in hand can still do this turn and in the `depth` turns after it, with the best land in each
    one. `used` are the cards that have left the hand, as bits."""
    value, board, pool, commander, used = _cast_all(board, pool, commander, used, plays)
    if depth == 0:
        return value
    board, best, seen = start_turn(board), -1.0, 0
    for i in range(plays.n_lands):
        card = plays.lands[i]
        rule, kind = fact(card, RULE), 1 << fact(card, KIND)
        if used & mark(card) or seen & kind:
            continue
        seen |= kind
        for option in range(2 if rule == ONE_OF_TWO else 1):
            tapped = False
            if rule == SEARCH:
                after = expected(board, pool, card)[0]
            else:
                tapped = enters_tapped(card, board, used | mark(card), plays)
                after = put_land(board, pool, card, colours(card, option, board), tapped)[0]
            best = max(best, (tapped and fact(card, ENTERS) != TYPE_IN_HAND) * TAPPED_FIRST
                       + look_ahead(depth - 1, after, turn_mana(after), commander, used | mark(card), plays))
    if best < 0:                                       # without lands in hand, one will come, but its colour is not sure
        after = Board(board.now + unit(0), board.later, board.rest + unit(LANDS) + unit(FALLS))
        best = look_ahead(depth - 1, after, turn_mana(after), commander, used, plays)
    return value + DISCOUNT * best


# --------------------------------------------------------------------------------------
# Lands and ramp of the game
# --------------------------------------------------------------------------------------

@in_game
def _count_duals(deck, pos, board, memory):
    """The board, with how many lands with both land types are left in the library."""
    n = 0
    for i in range(pos, len(deck)):
        n += fact(memory.facts[deck[i]], TYPES) == EITHER
    return Board(board.now, board.later, board.rest + unit(DUALS) * (min(n, 31) - count(board.rest, DUALS)))


@in_game
def _add_options(n, place, c, forced, deck, pos, board, memory):
    """Add to the options what the land `c` can be when it enters: itself, making one colour or the other, or, if it
    looks for a land, one of each kind among those of the library. Also for a ramp piece that looks for a land."""
    options, seen = memory.options, 0
    search, finds = fact(memory.facts[c], RULE) == SEARCH, fact(memory.facts[c], FINDS)
    for i in range(pos, len(deck) if search else pos + 1):
        land = deck[i] if search else c
        card = memory.facts[land]
        if search:
            kind, fits = 1 << fact(card, KIND), fact(card, BASIC) if finds == ANY_BASIC else fact(card, TYPES) & finds
            if fact(card, CODE) != L or seen & kind or not fits:
                continue
            seen |= kind
        for option in range(2 if fact(card, RULE) == ONE_OF_TWO else 1):
            options[n, PLACE], options[n, CARD], options[n, FORCED], options[n, SEARCHED] = place, land, forced, search
            options[n, COLOUR] = colours(card, option, board)
            n += 1
    return n


@in_game
def lands_of_hand(hand, size, deck, pos, board, memory):
    """Leave in `memory` one land of each kind in hand, and return how many options there are."""
    n, seen = np.int64(0), 0
    for j in range(size):
        card = memory.facts[hand[j]]
        kind = 1 << fact(card, KIND)
        if fact(card, CODE) == L and not seen & kind:
            seen |= kind
            forced = fact(card, RULE) == SEARCH and not fact(card, READY)
            n = _add_options(n, j, hand[j], forced, deck, pos, board, memory)
    return n


@in_game
def _take_land(deck, pos, c, state, memory):
    """Take a land that works like `c` out of the library, deck[pos:], and move down the cards above it. It is one at random
    among the equal ones, so that the order of the others does not say anything about them."""
    n, kind = 0, fact(memory.facts[c], KIND)
    for i in range(pos, len(deck)):
        card = memory.facts[deck[i]]
        n += fact(card, CODE) == L and fact(card, KIND) == kind
    n, i = _below(state, n), pos - 1
    while n >= 0:
        i += 1
        card = memory.facts[deck[i]]
        n -= fact(card, CODE) == L and fact(card, KIND) == kind
    for k in range(i, pos, -1):
        deck[k] = deck[k - 1]
    return pos + 1


@in_game
def best_land(n, hand, size, deck, pos, cards, board, pool, untouched, commander, memory):
    """Which of the `n` lands of `memory` helps most. `untouched` is whether nothing has been spent this turn."""
    options, plays, best, best_value = memory.options, find_plays(hand, size, cards, memory), 0, -1.0
    if n > 1:
        board = _count_duals(deck, pos, board, memory)
    for k in range(n):
        place, card, makes = options[k, PLACE], memory.facts[options[k, CARD]], options[k, COLOUR]
        used = 1 << place if place >= 0 else 0
        tapped = options[k, FORCED] > 0 or enters_tapped(card, board, used, plays)
        options[k, FORCED] = tapped
        if n > 1:
            after, rest = put_land(board, pool, card, makes, tapped)
            if untouched:
                rest = turn_mana(after)
            snarl = fact(card, ENTERS) == TYPE_IN_HAND and count(board.rest, TURN) == 1
            value = tapped * (SNARL_FIRST if snarl else TAPPED_FIRST) + (makes == EITHER) * DUAL_FIRST
            value += look_ahead(DEPTH, after, rest, commander, used, plays)
            if value > best_value:
                best, best_value = k, value
    return best


@in_game
def mana_with_land(n, hand, size, deck, pos, cards, board, memory):
    """The board and the mana of turn 1 with the best of the `n` lands of `memory`, before playing it."""
    pool, options = turn_mana(board), memory.options
    k = best_land(n, hand, size, deck, pos, cards, board, pool, np.True_, np.False_, memory)
    after, _ = put_land(board, pool, memory.facts[options[k, CARD]], options[k, COLOUR], options[k, FORCED] > 0)
    return after, turn_mana(after)


@in_game
def put_best_land(n, hand, size, deck, pos, cards, board, pool, untouched, commander, state, memory):
    """Put into play the best of the `n` lands of `memory` (see `best_land`). Returns the hand size, the position in the
    deck, the board, the mana and the random state."""
    options, best = memory.options, best_land(n, hand, size, deck, pos, cards, board, pool, untouched, commander, memory)
    place, c = options[best, PLACE], options[best, CARD]
    if options[best, SEARCHED]:
        state += GOLDEN
        pos = _take_land(deck, pos, c, state, memory)
        if place >= 0:                                 # the land that is sacrificed has entered too
            board = Board(board.now, board.later, board.rest + unit(FALLS))
            pool = add(pool, EITHER, count(board.rest, COBRAS))
    board, pool = put_land(board, pool, memory.facts[c], options[best, COLOUR], options[best, FORCED] > 0)
    if place >= 0:
        size = leave(hand, size, place)
    return size, pos, board, turn_mana(board) if untouched else pool, state


@in_game
def choose_ramp(hand, size, cards, deck, pos, board, pool, commander, memory):
    """Position in hand of the ramp piece to cast, or -1. Among the ones with the best score, the one that helps
    most to cast the rest of the hand."""
    best, best_score, kinds, seen, turn = -1, -1, 0, 0, count(board.rest, TURN)
    for j in range(size):
        c = hand[j]
        score = ramp_score(cards, c)
        if score >= 0 and score >= best_score and pay_card(pool, cards, c, turn).free >= 0:
            if score > best_score:
                best, best_score, kinds, seen = j, score, 0, 0
            kinds += not (seen >> cards.mana[c, KIND]) & 1
            seen |= 1 << cards.mana[c, KIND]
    if kinds < 2:
        return best
    board, plays, best_value = _count_duals(deck, pos, board, memory), find_plays(hand, size, cards, memory), -1.0
    for j in range(size):
        c = hand[j]
        if ramp_score(cards, c) == best_score and (seen >> cards.mana[c, KIND]) & 1:
            seen ^= 1 << cards.mana[c, KIND]
            after, rest = expected(board, pay_card(pool, cards, c, turn), memory.facts[c])
            value = look_ahead(DEPTH, after, rest, commander, 1 << j, plays)
            if value > best_value:
                best, best_value = j, value
    return best


@in_game
def cast_ramp(c, hand, size, deck, pos, board, pool, memory):
    """What a ramp piece does, once it is paid. Returns the hand size, the position in the deck, the board, the mana, and
    how many lands there are in `memory` to put one of them into play."""
    card, n = memory.facts[c], np.int64(0)
    rule = fact(card, RULE)
    if rule == LANDFALL or rule == SOURCE:
        board, pool = expected(board, pool, card)
    elif rule == SEARCH:
        n = _add_options(n, np.int64(-1), c, not fact(card, READY), deck, pos, board, memory)
    elif rule == FROM_HAND:                            # a card, and a land from the hand
        hand[size] = deck[pos]
        size, pos = size + 1, pos + 1
        n = lands_of_hand(hand, size, deck, pos, board, memory)
    else:                                              # Planar Genesis: a land into play, or a card to the hand
        other, pos = pos, pos + 4
        for i in range(pos - 4, pos):
            code = fact(memory.facts[deck[i]], CODE)
            if code == L:                              # it enters tapped, whatever its text says
                n = _add_options(n, np.int64(-1), deck[i], np.True_, deck, pos, board, memory)
            elif code == B:
                other = i
        if n == 0:
            hand[size] = deck[other]
            size += 1
    return size, pos, board, pool, n


@in_game
def worst_land(deck, away, cards):
    """Position among the first seven cards of the land that is missed least, for the mulligan: both colours are
    kept, and then the lands that make both and the ones that do not enter tapped. `away` are the ones that are already
    out, as bits."""
    worst, best_score = -1, -1.0
    for k in range(7):
        if cards.types[deck[k]] != L or away >> k & 1:
            continue
        seen, score = 0, 0.0
        for m in range(7):
            if m != k and cards.types[deck[m]] == L and not away >> m & 1:
                offers = cards.mana[deck[m], OFFERS]
                seen |= offers
                score += (offers & 1) + (offers >> 1) - 0.5 * (cards.mana[deck[m], ENTERS] == TAPPED)
        score += 20 * ((seen & 1) + (seen >> 1))
        if score > best_score:
            worst, best_score = k, score
    return worst

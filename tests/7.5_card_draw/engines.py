"""What the cards that draw do in a game: the rules that games.py adds to the turns of tests/5.1_ramp_ranking/pieces.py.

Most of these cards draw because of the creatures and the tokens in play, so the board is also here: what each Bomb leaves when it enters, and
what it makes on each turn after that. There are no opponents. What they would do is an assumption in `Table`, and run.py changes it.

The player follows the plan until turn 4, and casts a draw card only with the mana that is left. From turn 5 on, each turn spends as much mana as
it can. A card that stays in play and draws on each turn counts as one mana more, so between two plays that spend the same it goes first. The two
that draw all at once, Garruk, Primal Hunter and Season of Weaving, wait until there is no Bomb to cast.
"""
from typing import NamedTuple

import numpy as np

from lib.compiled import in_game
from lib.draw import ANY_ORDER, LAND_OR_NOT, ORDER_LATER, SCRY, THEN_SCRY, shuffle_library
from lib.mana import EITHER, GOLDEN, GREEN, LANDS, NEEDS_BLUE, NEEDS_GREEN, OWED, Board, _mix, add, dearest, pay, pay_card, price, total, unit
from lib.optimization import B, L, O, R, RAMP_LAND, leave

# The cards that draw, in the order of the tables of results. The first one is the five of 0 and 1 mana, all together
SOURCES = ("the five cheap draw cards", "Rhystic Study", "Idol of Oblivion", "Toski, Bearer of Secrets", "Ohran Frostfang", "Garruk, Primal Hunter",
           "Season of Weaving", "Garruk, Curse Breaker", "Sicarian Infiltrator", "Multiple Choice", "Vivien, Monsters' Advocate", "Fountainport",
           "Waterlogged Grove")
CHEAP, RHYSTIC, IDOL, TOSKI, FROSTFANG, PRIMAL, SEASON, CURSE, INFILTRATOR, CHOICE, VIVIEN, PORT, GROVE = range(len(SOURCES))

# The board is an array of numbers. The places above say how many of that card are in play, or the loyalty of a planeswalker. The other ones:
#   READY        creatures that can attack: neither the commander nor the ones that make mana
#   NEW          creatures that have entered this turn
#   TOKENS       tokens that can be sacrificed
#   POWER        the greatest power among our creatures
#   BEST         and among the tokens
#   TODAY        and among the creature tokens of this turn
#   BIG          creatures of 4 power or more that have just entered
#   MADE         whether a token has entered this turn
#   USED         how many Idols of Oblivion are tapped
#   DOUBLERS     the commander, its copies and Parallel Lives: each one doubles the tokens
#   TO_COME      Thopters of Access Denied, in the turns of the rivals, and TREASURES the ones of Spell Swindle
#   FALLS        lands of this turn that Scute Swarm has already seen
#   SPENT        cards already spent only to draw
#   DISCARDED    cards that did not fit in a hand of seven at the end of a turn
#   LOST         cards that were seen and went back to the library, less the lands that came out of it
#   LARGE        creatures of 4 power or more that can attack, and NEW_LARGE the ones of this turn
#   GROWN        mana of the lands that the Bombs have put into play, and NEW_GROWN the one of this turn
#   WOODS        Dryads of Awaken the Woods, and NEW_WOODS the ones of this turn: each one makes a mana
#   GOLD         Treasures
#   FEROCIOUS    mana that Fanatic of Rhonas and Ilysian Caryatid add with a creature of 4 power, and NEW_FEROCIOUS the one of this turn
#   TAPPED       tokens that have made mana this turn, and so do not attack
#   MUTE         cards of SOURCES that do not draw, as bits: to know what the others do without them
#   BEGAN, ATTACKED and PORTED are what is done once in each turn. The rest are cards in play
(READY, NEW, TOKENS, POWER, BEST, TODAY, BIG, MADE, USED, DOUBLERS, TO_COME, TREASURES, FALLS, SPENT, DISCARDED, LOST, LARGE, NEW_LARGE,
 GROWN, NEW_GROWN, WOODS, NEW_WOODS, GOLD, FEROCIOUS, NEW_FEROCIOUS, TAPPED, MUTE, BEGAN, ATTACKED, PORTED, BLOBS, SWARMS, DRYAD, KOMA,
 CHARIOT, OCTOMANCER, OVERLORD, NISSA, KING, PARADE, REBOUND, HASTE, WINGS, SIZE) = range(len(SOURCES), len(SOURCES) + 44)
# What is new on a turn goes to its place when the next one starts, and the last ones start again
READY_LATER = np.array(((NEW, READY), (NEW_LARGE, LARGE), (NEW_GROWN, GROWN), (NEW_WOODS, WOODS), (NEW_FEROCIOUS, FEROCIOUS)))
ONE_TURN = np.array((TODAY, MADE, USED, FALLS, TAPPED, BEGAN, ATTACKED, PORTED))
# Limits, so that the numbers fit: creatures in play, cards that double them, cards in hand, and cards out of the library
MOST, MOST_DOUBLERS, MOST_HAND, LAST_CARD = 60, 5, 44, 90
HAND_LIMIT, MOST_MANA = 7, 15                            # the last one, from tokens in a turn

# What a card does when it enters, besides its own body, its tokens and the draw of SOURCES
(NOTHING, DENIED, SWINDLE, GEOMETRY, BLOB, CAR, COPY, MISALIGNMENT, HORRORS, FROG, AVATAR, SWARM, SAPROLINGS, OFFERING, SERPENTS, THREE_BEASTS, LIVES,
 CROSSROADS, CHRYSALIS, FOREST, SHAPESHIFTERS, EARTH, PESTS) = range(23)

# What is written at the end of each turn:
#   EXTRA        cards drawn so far besides the one of each turn, less the ones spent only to draw and the ones that do not fit in the hand
#   SEEN         cards seen so far
#   SPARE        mana that has not been spent. The one of the answers in hand does not count
#   TO_CAST      cards left in hand that are not lands, ramp or answers
#   COUNTER      whether a counterspell has come so far, and FINISHER the same
#   CAST         Bombs cast so far
#   CREATURES    creatures in play that will be able to attack
ROW = ("EXTRA", "SEEN", "SPARE", "TO_CAST", "COUNTER", "FINISHER", "CAST", "CREATURES")
EXTRA, SEEN, SPARE, TO_CAST, COUNTER, FINISHER, CAST, CREATURES = range(len(ROW))


class Text(NamedTuple):
    """What each card of the deck does here."""
    source: np.ndarray      # its place in SOURCES, or -1
    does: np.ndarray        # one of the codes above
    tokens: np.ndarray      # creature tokens that it makes when it enters, without the commander
    power: np.ndarray       # and their power
    body: np.ndarray        # the power of the card itself if it is a creature, or -1
    step: np.ndarray        # mana of one more for its X, or of one more squad, if nothing else can use it
    engine: np.ndarray      # 2 if it stays in play and draws on each turn, 1 if it draws at once, and 0 if it is not cast to draw
    answer: np.ndarray      # mana of a card that waits for a play of a rival, or -1 if it is free. It is never cast in our turn. For the others, 0
    counter: np.ndarray
    finisher: np.ndarray
    creature: np.ndarray    # Vivien can cast it from the top of the library
    ferocious: np.ndarray   # mana that a ramp piece adds with a creature of 4 power
    port: int               # the card of Fountainport, and the one of Waterlogged Grove
    grove: int


class Table(NamedTuple):
    """What the opponents do, and what the player prefers."""
    rhystic: float = 1.0        # cards that Rhystic Study gives in each round, up to 3
    connects: float = 0.5       # share of the creatures that attack and get through
    blocked: int = -1           # or how many of them the rivals block in each attack, if it is not negative
    lasts: float = 1.0          # chance that a card that draws, or a creature, is still there a round later
    stays: float = 1.0          # mana that a card that draws on each turn is worth, besides its cost, when it is compared with a Bomb
    at_once: float = -2.5       # the same for the ones that draw all at once
    hold: bool = False          # from turn 5 on, the mana of a counterspell in hand is not spent
    dig: bool = False           # from turn 5 on, the cheap draw cards only look for a counterspell, if there is none in hand
    mana: bool = True           # the Bombs give the mana that their text says
    mute: int = 0               # the cards that do not draw, as bits
    plain: bool = False         # the plays of pieces.py, for check.py


@in_game
def chance(luck, p):
    """Whether something of probability `p` happens."""
    luck[0] += GOLDEN
    return np.float64(_mix(luck[0]) >> np.uint64(11)) * 2.0 ** -53 < p


@in_game
def draw(n, source, hand, size, deck, pos, s, drawn):
    """Draw `n` cards because of a card. Returns the hand size and the position in the deck."""
    if s[MUTE] >> source & 1:
        return size, pos
    for _ in range(n):
        if size < MOST_HAND and pos < LAST_CARD:
            hand[size] = deck[pos]
            size, pos = size + 1, pos + 1
            drawn[source] += 1
    return size, pos


# --------------------------------------------------------------------------------------
# The board
# --------------------------------------------------------------------------------------

@in_game
def twice(n, s):
    """How many tokens enter instead of `n`."""
    return min(n << min(s[DOUBLERS], MOST_DOUBLERS), MOST)


@in_game
def add_tokens(n, power, ready, s):
    """`n` creature tokens enter, or twice as many for each card that doubles them. The ones of the turns of the rivals can attack in our next
    turn. Returns how many they are."""
    n = twice(n, s)
    if n > 0:
        place = READY if ready else NEW
        s[place], s[TOKENS], s[MADE] = min(s[place] + n, MOST), min(s[TOKENS] + n, MOST), 1
        s[POWER], s[BEST], s[TODAY] = max(s[POWER], power), max(s[BEST], power), max(s[TODAY], power)
        if power >= 4:
            s[BIG] += n
            s[NEW_LARGE] += n
    return n


@in_game
def add_creature(power, s):
    s[NEW], s[POWER] = min(s[NEW] + 1, MOST), max(s[POWER], power)
    if power >= 4:
        s[BIG] += 1
        s[NEW_LARGE] += 1


@in_game
def copy_creature(there, s):
    """Copies of the commander that are not legendary: each one doubles the tokens again. Without it, a copy of the best creature."""
    if there:
        s[DOUBLERS] += add_tokens(1, 2, False, s)
    elif s[POWER] > 0:
        add_tokens(1, s[POWER], False, s)


@in_game
def settle(hand, size, deck, pos, s, drawn):
    """The cards that come from what has just entered: a creature of 4 power for Garruk, Curse Breaker, and a token for Idol of Oblivion."""
    if s[CURSE] > 0:
        size, pos = draw(s[BIG], CURSE, hand, size, deck, pos, s, drawn)
    s[BIG] = 0
    if s[MADE] > 0 and s[IDOL] > s[USED]:
        size, pos = draw(s[IDOL] - s[USED], IDOL, hand, size, deck, pos, s, drawn)
        s[USED] = s[IDOL]
    return size, pos


@in_game
def some_leave(s, luck, lasts):
    """What the rivals destroy in a round."""
    for place in (RHYSTIC, IDOL, TOSKI, FROSTFANG, PRIMAL, CURSE, VIVIEN, DRYAD, KOMA, CHARIOT, OCTOMANCER, OVERLORD, NISSA, KING):
        if s[place] > 0 and not chance(luck, lasts):
            s[place] = 0
    for place in (READY, LARGE, WOODS, BLOBS, SWARMS):
        for _ in range(s[place]):
            if not chance(luck, lasts):
                s[place] -= 1


@in_game
def rivals_turns(turn, there, hand, size, deck, pos, s, drawn, luck, table):
    """The turns of the rivals, and our upkeep."""
    for new, place in READY_LATER:
        s[place], s[new] = min(s[place] + s[new], MOST), 0
    s[MADE] = s[TODAY] = 0
    if table.lasts < 1:
        some_leave(s, luck, table.lasts)
    saproling = 3 if turn > 5 else 1                    # from turn 6 on there are ten permanents
    add_tokens(s[TO_COME], 1, True, s)
    add_tokens(3 * s[DRYAD], saproling, True, s)
    add_tokens(3 * s[KOMA], 3, True, s)
    if s[TREASURES] > 0:
        s[GOLD] += twice(s[TREASURES], s)
        s[MADE] = 1
    s[TO_COME] = s[TREASURES] = 0
    size, pos = settle(hand, size, deck, pos, s, drawn)
    for _ in range(3 * s[RHYSTIC]):                     # one for each rival
        if chance(luck, table.rhystic / 3):
            size, pos = draw(1, RHYSTIC, hand, size, deck, pos, s, drawn)

    for place in ONE_TURN:
        s[place] = 0
    add_tokens(s[DRYAD], saproling, False, s)
    add_tokens(s[KOMA], 3, False, s)
    if s[BLOBS] > 0 and there:                          # each Blob makes another one, and is as big as the number of them
        blobs = min(s[BLOBS] + twice(s[BLOBS], s), MOST)
        add_tokens(s[BLOBS], blobs, False, s)
        s[BLOBS] = blobs
    if s[REBOUND] > 0:
        s[REBOUND] = 0
        copy_creature(there, s)
    return settle(hand, size, deck, pos, s, drawn)


@in_game
def primal_hunter(enough, hand, size, deck, pos, s, drawn):
    """Garruk, Primal Hunter: he draws if there is a creature of `enough` power. If not, he makes a Beast of 3 power."""
    if s[PRIMAL] >= 3 and s[POWER] >= enough and not s[MUTE] >> PRIMAL & 1:
        s[PRIMAL] -= 3
        return draw(s[POWER], PRIMAL, hand, size, deck, pos, s, drawn)
    s[PRIMAL] += 1
    add_tokens(1, 3, False, s)
    return size, pos


@in_game
def attack(hand, size, deck, pos, s, drawn, luck, table):
    """The attack of the turn, if it has not been made and Toski or Ohran Frostfang is in play: each creature that gets through draws a card for
    each of them."""
    if s[ATTACKED] > 0 or s[TOSKI] + s[FROSTFANG] == 0:
        return size, pos
    n, hits = max(s[READY] + s[HASTE] * s[NEW] - s[TAPPED], 0), 0
    if s[CHARIOT] > 0 and n > 2:                        # two creatures crew it, and it attacks
        n -= 1
    if table.blocked >= 0:
        hits = max(n - table.blocked, 0)
    else:
        p = (1 + table.connects) / 2 if s[WINGS] > 0 else table.connects          # with Combine Chrysalis, half of the blocked ones fly
        for _ in range(n):
            if chance(luck, p):
                hits += 1
    s[ATTACKED] = n > 0
    for source in (TOSKI, FROSTFANG):
        size, pos = draw(hits * s[source], source, hand, size, deck, pos, s, drawn)
    return size, pos


@in_game
def begin(turn, hand, size, deck, pos, cards, text, pool, s, drawn, luck, table):
    """What is already in play does its part: the planeswalkers, the attack and the mana of the Bombs. With Concordant Crossroads, the attack waits
    for the creatures of the turn. Returns the hand size, the position in the deck and the mana."""
    s[BEGAN], mana, green = 1, s[GROWN] + s[GOLD], 0
    if s[NISSA] > 0:
        s[NISSA] += 1
        add_tokens(1, s[NISSA], False, s)
    if s[VIVIEN] > 0:
        add_tokens(1, 3, False, s)
    if s[CURSE] > 3:                                    # a Beast of 4 power, on one turn of each two
        s[CURSE] -= 3
        add_tokens(1, 4, False, s)
    elif s[CURSE] > 0:                                  # two lands untap
        s[CURSE] += 2
        mana += 2
    if s[CHARIOT] > 0 and s[READY] > 1:                 # it copies the best token when it attacks
        add_tokens(1, max(s[BEST], 2), False, s)
    if s[OVERLORD] > 0:                                 # a land, that is also a token
        s[MADE] = 1
        s[NEW_GROWN] += twice(1, s)
    if s[KING] > 0:                                     # a land for each creature of 4 power that attacks
        s[NEW_GROWN] += min(s[LARGE], 4)
    size, pos = settle(hand, size, deck, pos, s, drawn)
    if s[PRIMAL] > 0:
        size, pos = primal_hunter(3, hand, size, deck, pos, s, drawn)
        size, pos = settle(hand, size, deck, pos, s, drawn)
    if s[HASTE] == 0:
        size, pos = attack(hand, size, deck, pos, s, drawn, luck, table)
    if s[POWER] >= 4:
        green += s[FEROCIOUS]
    if s[TOSKI] + s[FROSTFANG] == 0:                    # the tokens make mana, or attack to draw
        s[TAPPED] = min(s[READY], MOST_MANA) if s[PARADE] > 0 else min(s[WOODS], MOST_MANA)
        if s[PARADE] > 0:
            mana += s[TAPPED]
        else:
            green += s[TAPPED]
    if table.mana:
        pool = add(add(pool, EITHER, mana), GREEN, green)
    if table.hold and turn > 4:
        pool = saved(hand, size, cards, text, pool)
    return size, pos, pool


@in_game
def landfall(falls, lands, s):
    """Scute Swarm: an Insect for each land, or another Swarm with six lands."""
    for _ in range(falls - s[FALLS]):
        if s[SWARMS] > 0:
            new = add_tokens(s[SWARMS], 1, False, s)
            if lands >= 6:
                s[SWARMS] = min(s[SWARMS] + new, MOST)
    s[FALLS] = falls


@in_game
def enter(c, paid, steps, there, hand, size, deck, pos, cards, text, s, drawn, luck, table):
    """A Bomb or one of the Others is cast. `steps` is how much its X grows, or the squads that are paid besides the first one."""
    source, does, n, power = text.source[c], text.does[c], text.tokens[c], text.power[c]
    less = 1 if cards.short[c] > 0 and paid < cards.cost[c] else 0                # an X spell that is cast for 4 mana
    n += steps * (2 if does == PESTS else 1)
    if text.engine[c] > 0:
        s[SPENT] += 1
    if text.body[c] >= 0:
        add_creature(text.body[c], s)
    if does == OFFERING:                                # a Treefolk of X power, and X Elves
        add_tokens(1, n - less, False, s)
        add_tokens(n - less, 1, False, s)
    elif does == GEOMETRY:                              # it has no power until it gets its counters, so Garruk does not draw for it
        s[NEW_LARGE] += add_tokens(1, 0, False, s)
        s[POWER], s[BEST], s[TODAY] = max(s[POWER], power), max(s[BEST], power), max(s[TODAY], power)
    elif source == INFILTRATOR:                         # each one draws a card
        size, pos = draw(1 + add_tokens(n, power, False, s), INFILTRATOR, hand, size, deck, pos, s, drawn)
    elif n > 0:
        new = add_tokens(n if source == CHOICE else n - less, power, False, s)
        if does == FOREST:
            s[NEW_WOODS] += new

    if source == RHYSTIC or source == IDOL or source == TOSKI or source == FROSTFANG or source == VIVIEN:
        s[source] += 1
    elif source == CURSE:                               # he has already made a Beast
        s[CURSE] = 2
    elif source == PRIMAL:
        s[PRIMAL] = 3
        size, pos = primal_hunter(4, hand, size, deck, pos, s, drawn)
    elif source == SEASON:
        size, pos = draw(5, SEASON, hand, size, deck, pos, s, drawn)
    elif source == CHOICE and less == 0:                # scry 1: a land or a ramp piece goes to the bottom
        code = cards.types[deck[pos]]
        if code == L or code == R or code == RAMP_LAND:
            pos += 1
        size, pos = draw(1, CHOICE, hand, size, deck, pos, s, drawn)
    elif does == DENIED:                                # a spell of 4 mana, in the turns of the rivals
        s[TO_COME] += 4
    elif does == SWINDLE:
        s[TREASURES] += 4
    elif does == BLOB:
        s[BLOBS] += 1
    elif does == CAR:
        s[CHARIOT] = 1
    elif does == COPY:
        copy_creature(there, s)
    elif does == MISALIGNMENT:
        copy_creature(there, s)
        s[REBOUND] = 1
    elif does == HORRORS:
        s[NISSA] = 4
    elif does == FROG:                                  # it gives a rival an Octopus of 8 power, and copies it at the end of the turn
        s[OCTOMANCER], s[TODAY] = 1, max(s[TODAY], 8)
    elif does == AVATAR:
        s[OVERLORD] = s[MADE] = 1
        s[NEW_GROWN] += twice(1, s)
    elif does == EARTH:
        s[KING] = 1
    elif does == SHAPESHIFTERS:
        s[PARADE] = 1
    elif does == SWARM:
        s[SWARMS] += 1
    elif does == SAPROLINGS:
        s[DRYAD] = 1
    elif does == SERPENTS:
        s[KOMA] = 1
    elif does == THREE_BEASTS:
        add_tokens(1, 3, False, s)
        add_tokens(1, 4, False, s)
    elif does == LIVES:
        s[DOUBLERS] += 1
    elif does == CROSSROADS:
        s[HASTE] = 1
    elif does == CHRYSALIS:
        s[WINGS] = 1
    size, pos = settle(hand, size, deck, pos, s, drawn)
    if s[HASTE] == 0:                                   # Toski and Frostfang are cast before the attack
        size, pos = attack(hand, size, deck, pos, s, drawn, luck, table)
    return size, pos


@in_game
def finish(turn, hand, size, deck, pos, cards, text, left, s, drawn, got, luck, table):
    """The end of the turn: the attack, if it was waiting for the last creature, and Octomancer copies its best token. `got` says whether a
    counterspell and a finisher have come. Then the hand goes down to seven cards. From turn 5 on, lands and ramp pieces are discarded first, but
    not the last land. After them, the most expensive cards go, and the answers are the last ones."""
    size, pos = attack(hand, size, deck, pos, s, drawn, luck, table)
    if s[OCTOMANCER] > 0 and s[TODAY] > 0:
        add_tokens(1, s[TODAY], False, s)
    size, pos = settle(hand, size, deck, pos, s, drawn)
    for j in range(size):
        got[0] |= text.counter[hand[j]]
        got[1] |= text.finisher[hand[j]]
    s[GOLD] = min(s[GOLD], total(left))                 # the Treasures are the last mana that is spent
    while size > HAND_LIMIT:
        lands, worst, least = 0, 0, 1000
        for j in range(size):
            code = cards.types[hand[j]]
            lands += code == L
            if code == L:
                value = 500 if lands == 1 or turn < 5 else 0
            elif code == R or code == RAMP_LAND:
                value = 400 if turn < 5 else 1
            else:
                value = 300 if text.answer[hand[j]] != 0 else 200 - cards.cost[hand[j]]
            if value < least:
                worst, least = j, value
        size = leave(hand, size, worst)
        s[DISCARDED] += 1
    return size, pos


# --------------------------------------------------------------------------------------
# What to cast
# --------------------------------------------------------------------------------------

CANNOT = -1000.0


@in_game
def dearest_engine(hand, size, cards, text, pool):
    """Position in hand of the most expensive draw card that can be paid, or -1."""
    best, most = -1, -1
    for j in range(size):
        c = hand[j]
        if text.engine[c] > 0 and cards.cost[c] > most and pay_card(pool, cards, c).free >= 0:
            best, most = j, cards.cost[c]
    return best


@in_game
def worth(c, pool, cards, text, table, only_bombs):
    """What a card adds to the play of the turn: its mana, and a little more or less if it is cast to draw."""
    code = cards.types[c]
    if (code != B and (code != O or only_bombs)) or text.answer[c] != 0 or pay_card(pool, cards, c).free < 0:
        return CANNOT
    engine = text.engine[c]
    return price(pool, cards, c) + (table.stays if engine == 2 else table.at_once if engine == 1 else 0.0)


@in_game
def best_play(hand, size, cards, text, pool, table, only_bombs):
    """Position in hand of the first card of the play of the turn, or -1. It is the play of up to three cards that is worth most, and the first
    card is the one that draws on each turn, if there is any, or a Bomb."""
    best, most = -1, CANNOT
    for i in range(size):
        value = worth(hand[i], pool, cards, text, table, only_bombs)
        if value == CANNOT:
            continue
        rest, then = pay_card(pool, cards, hand[i]), 0.0
        for j in range(size):
            second = worth(hand[j], rest, cards, text, table, only_bombs) if j != i else CANNOT
            if second == CANNOT:
                continue
            left, last = pay_card(rest, cards, hand[j]), 0.0
            for k in range(size):
                if k != i and k != j:
                    last = max(last, worth(hand[k], left, cards, text, table, only_bombs))
            then = max(then, second + last)
        value += then + (0.02 if text.engine[hand[i]] == 2 else 0.01 if cards.types[hand[i]] == B else 0.0) + 0.0001 * cards.cost[hand[i]]
        if value > most + 1e-9:
            best, most = i, value
    return best


@in_game
def first_play(turn, hand, size, cards, text, pool, table, only_bombs):
    """What goes before the ramp: a Bomb, and from turn 5 on also the other cards, unless more mana is needed first."""
    if table.plain or turn < 5:
        return dearest(hand, size, cards, B, pool)
    return best_play(hand, size, cards, text, pool, table, only_bombs)


@in_game
def other_play(turn, hand, size, cards, text, pool, table, no_spell):
    """What is cast when there is no Bomb to cast. Until turn 4, a draw card, if there is no Bomb in hand and no cheap card to look for it."""
    if table.plain:
        return dearest(hand, size, cards, O, pool) if turn > 4 else -1
    if turn > 4:
        return best_play(hand, size, cards, text, pool, table, False)
    for j in range(size):
        if cards.types[hand[j]] == B:
            return -1
    return dearest_engine(hand, size, cards, text, pool) if no_spell else -1


@in_game
def left_to_cast(hand, size, cards, text):
    """Cards in hand that are not lands, ramp or answers."""
    n = 0
    for j in range(size):
        code = cards.types[hand[j]]
        if code != L and code != R and code != RAMP_LAND and text.answer[hand[j]] == 0:
            n += 1
    return n


@in_game
def last_play(turn, hand, size, deck, pos, cards, text, pool, board, s, drawn, luck, table):
    """With nothing to cast: the attack that was waiting, a creature from the top of the library for Vivien, or a land that draws. It does one of
    them. Returns the hand size, the position in the deck, the mana and the board."""
    before = pos
    if s[HASTE] > 0:
        size, pos = attack(hand, size, deck, pos, s, drawn, luck, table)
    if pos > before or pos >= LAST_CARD or table.plain:
        return size, pos, pool, board
    port, grove = s[PORT] > 0 and not s[MUTE] >> PORT & 1, s[GROVE] > 0 and not s[MUTE] >> GROVE & 1
    if s[VIVIEN] > 0 and text.creature[deck[pos]] and pay_card(pool, cards, deck[pos]).free >= 0:
        size, pos = draw(1, VIVIEN, hand, size, deck, pos, s, drawn)
    elif port and s[PORTED] == 0 and s[TOKENS] > 1 and total(pool) >= 3:                 # {2}, and its own mana
        pool = pay(pool, 3, 0, 0)
        s[PORTED], s[TOKENS], s[READY] = 1, s[TOKENS] - 1, max(s[READY] - 1, 0)
        size, pos = draw(1, PORT, hand, size, deck, pos, s, drawn)
    elif grove and turn > 5 and total(pool) >= 2 and left_to_cast(hand, size, cards, text) == 0:       # {1}, and its own mana
        pool, board = pay(pool, 2, 0, 0), Board(board.now - unit(EITHER), board.later, board.rest - unit(LANDS))
        s[GROVE], s[SPENT] = 0, s[SPENT] + 1            # the land is the card that is spent
        size, pos = draw(1, GROVE, hand, size, deck, pos, s, drawn)
    return size, pos, pool, board


@in_game
def in_hand(hand, size, card):
    for j in range(size):
        if hand[j] == card:
            return True
    return False


@in_game
def has_counter(hand, size, text):
    for j in range(size):
        if text.counter[hand[j]]:
            return True
    return False


@in_game
def digs(turn, rule, hand, size, text, table):
    """Whether a cheap draw card only looks for a counterspell. The ones that do not know how are played as always."""
    return (table.dig and turn > 4 and (rule == ANY_ORDER or rule == ORDER_LATER or rule == SCRY or rule == THEN_SCRY or rule == LAND_OR_NOT)
            and not has_counter(hand, size, text))


@in_game
def look_for_counter(j, hand, size, deck, pos, known, cards, board, state, text):
    """Resolve the cheap draw card hand[j] when it only looks for a counterspell. If there is one among the cards that it sees, it goes on top. If
    not, they go to the bottom, or the library is shuffled. Returns the same as `cast_spell` of lib/draw.py."""
    rule, n = cards.draw[hand[j]], np.int64(cards.scry[hand[j]])
    size = leave(hand, size, j)
    if rule == THEN_SCRY:                               # Serum Visions draws before it looks
        hand[size] = deck[pos]
        size, pos = size + 1, pos + 1
    if rule == LAND_OR_NOT:                             # Abundant Harvest: the next card that is not a land
        while cards.types[deck[pos]] == L and pos < len(deck) - 1:
            pos += 1
    else:
        first = pos
        while first < pos + n and not text.counter[deck[first]]:
            first += 1
        found = first < pos + n
        if not found and (rule == ANY_ORDER or rule == ORDER_LATER):
            known, state = pos, shuffle_library(deck, pos, state)
        else:
            known = max(known, pos + n)
            if rule == SCRY or rule == THEN_SCRY and (found or not text.counter[hand[size - 1]]):
                pos += n - found                        # the others go to the bottom. Ponder and Portent leave them below it
            if found:
                deck[pos], deck[first] = deck[first], deck[pos]
    if rule == ORDER_LATER:
        return size, pos, known, Board(board.now, board.later, board.rest + unit(OWED)), state
    if rule != THEN_SCRY:
        hand[size] = deck[pos]
        size, pos = size + 1, pos + 1
    return size, pos, max(known, pos), board, state


@in_game
def saved(hand, size, cards, text, pool):
    """The mana without the one of the cheapest counterspell of the hand that can be paid."""
    best, rest = 99, pool
    for j in range(size):
        c = hand[j]
        if text.counter[c] and text.answer[c] < 0:
            return pool
        if text.counter[c] and text.answer[c] < best:
            after = pay(pool, text.answer[c], cards.mana[c, NEEDS_GREEN], cards.mana[c, NEEDS_BLUE])
            if after.free >= 0:
                best, rest = text.answer[c], after
    return rest


@in_game
def write(opening, hand, size, pos, known, cards, text, left, bombs, s, drawn, got, row):
    """The numbers of a turn, when it ends. `left` is the mana that has not been spent."""
    n = 0
    for j in range(size):
        c = hand[j]
        if text.answer[c] > 0:
            rest = pay(left, text.answer[c], cards.mana[c, NEEDS_GREEN], cards.mana[c, NEEDS_BLUE])
            if rest.free >= 0:
                left = rest
    for k in range(len(drawn)):
        n += drawn[k]
    row[EXTRA], row[SEEN] = n - s[SPENT] - s[DISCARDED], opening + max(pos, known) - 7 + s[LOST]
    row[SPARE], row[TO_CAST], row[COUNTER], row[FINISHER] = total(left), left_to_cast(hand, size, cards, text), got[0], got[1]
    row[CAST], row[CREATURES] = bombs, s[READY] + s[NEW]

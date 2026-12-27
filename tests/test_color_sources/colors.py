"""The plan of the report (commander and a Bomb by turn 4) with coloured mana and tapped lands.

It plays the first four turns like lib.optimization, with the same rules for the mulligan, the
ramp and the draw spells, and adds what that simulator leaves out:

  - Every spell needs its coloured mana. With only two colours, a set of spells can be paid if
    there are enough sources for each colour, for both together and in total.
  - Lands enter tapped when their text says so, and ramp makes the colour that it really makes.
  - The land of each turn is chosen by looking at what can be cast in this turn and the next two.
"""
import sys
from pathlib import Path

import numpy as np
from numba import njit, prange

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.cards import load_deck
from lib.draw import shuffle as _shuffle
from lib.optimization import (B, D, FREE_DRAW, GOLDEN, HAND_INDEX, L, O, PRIORITY, R, RAMP_LAND, _PLAN,
                              _mix, count_type, real_deck)
from lib.simulation import cast_draw

G, U, ANY = 1, 2, 3                          # colours that a card makes, as bits
# How a land enters: untapped if you have two lands, a Forest or Island, one of them in hand, at most two
# lands, two basics, or if the opponents have eight lands
UNTAPPED, TAPPED, TWO_LANDS, IN_PLAY, IN_HAND, FEW_LANDS, TWO_BASICS, RIVALS = range(8)
YAVIMAYA, GROVE, ORCHARD, VERGE, PATHWAY, FETCH = range(1, 7)                    # lands with their own rule
# What there is on the table: Yavimaya, lands like Flooded Grove and like Willowrush Verge, lands, Forests or
# Islands, basics, the turn, whether the opponents have eight lands on turn 3, and dual Forests in the library
YAV, GROVES, VERGES, N_LANDS, TYPED, BASICS, TURN, SEAT, POOLS = range(9)
FOREST_CARD, ISLAND_CARD, BASIC_CARD = 1, 2, 3                # what a ramp spell looks for

# name: (colours, how it enters, basic types, own rule)
LANDS = {
    "Forest": (G, UNTAPPED, G, 0), "Island": (U, UNTAPPED, U, 0),
    "Breeding Pool": (ANY, UNTAPPED, ANY, 0), "Command Tower": (ANY, UNTAPPED, 0, 0),
    "Yavimaya Coast": (ANY, UNTAPPED, 0, 0), "Rejuvenating Springs": (ANY, UNTAPPED, 0, 0),
    "Flooded Grove": (ANY, UNTAPPED, 0, GROVE), "Exotic Orchard": (ANY, UNTAPPED, 0, ORCHARD),
    "Dreamroot Cascade": (ANY, TWO_LANDS, 0, 0), "Hinterland Harbor": (ANY, IN_PLAY, 0, 0),
    "Vineglimmer Snarl": (ANY, IN_HAND, 0, 0), "Yavimaya, Cradle of Growth": (G, UNTAPPED, 0, YAVIMAYA),
    "Littjara Mirrorlake": (U, TAPPED, 0, 0), "Mosswort Bridge": (G, TAPPED, 0, 0),
    "Myriad Landscape": (0, TAPPED, 0, 0), "Fountainport": (0, UNTAPPED, 0, 0),
    # not in the deck, for the comparisons
    "untapped dual": (ANY, UNTAPPED, 0, 0), "tapped dual": (ANY, TAPPED, 0, 0),
    "Waterlogged Grove": (ANY, UNTAPPED, 0, 0), "Botanical Sanctum": (ANY, FEW_LANDS, 0, 0),
    "Sodden Verdure": (ANY, TWO_BASICS, ANY, 0), "Turbulent Wilderness": (ANY, RIVALS, ANY, 0),
    "Willowrush Verge": (U, UNTAPPED, 0, VERGE), "Barkchannel Pathway": (ANY, UNTAPPED, 0, PATHWAY),
    "Misty Rainforest": (ANY, UNTAPPED, 0, FETCH),
}
RAMP_MAKES = {"Fanatic of Rhonas": G, "Tangled Florahedron": G, "Sol Ring": 0}      # the others, any colour
RAMP_LOOKS = {"Nature's Lore": FOREST_CARD, "Three Visits": FOREST_CARD, "Farseek": ISLAND_CARD,
              "Rampant Growth": BASIC_CARD, "Sakura-Tribe Elder": BASIC_CARD}
# Coloured mana to cast what the plan casts: (green, blue). Nissa pays life for two of her four.
PIPS = {
    "Multiple Choice": (0, 1), "Pest Infestation": (1, 0), "Sylvan Offering": (1, 0), "Awaken the Woods": (2, 0),
    "Scute Swarm": (1, 0), "Sicarian Infiltrator": (0, 1), "Esika's Chariot": (1, 0), "Access Denied": (0, 2),
    "Deep Forest Hermit": (2, 0), "Invoke the Ancients": (4, 0), "Octomancer": (1, 1),
    "Quantum Misalignment": (0, 1), "Spell Swindle": (0, 2), "Tendershoot Dryad": (1, 0),
    "Vivien, Monsters' Advocate": (2, 0), "Hornet Queen": (3, 0), "Nissa, Ascended Animist": (2, 0),
    "Sol Ring": (0, 0), "Growth Spiral": (1, 1), "Planar Genesis": (1, 1), "Gitaxian Probe": (0, 0),
    "Brainstorm": (0, 1), "Opt": (0, 1), "Ponder": (0, 1), "Preordain": (0, 1),
}                                            # the other ramp pieces cost {1}{G}
NEVER = 99


def build(swaps=(), cut=(), add="", colours=True, tapped=True, new_pips=(1, 0)):
    """Deck for `play_games`. `swaps` changes lands: [("Forest", "untapped dual", 3), ...]. `cut` and
    `add` are those of real_deck. Without `colours`, any land pays for anything; without `tapped`,
    every land can be used at once. `new_pips` is the coloured mana of the Bombs in `add`."""
    cards = load_deck()[0]
    base, info = real_deck(cut, add, real_costs=True, texts=False)
    base = base.astype(np.int64)
    n = len(info.types)
    names = [c["name"] for c in cards] + [f"new {t}" for t in add]
    extra = sorted({new for _, new, _ in swaps if new not in names})
    names += extra
    types = np.concatenate([info.types, np.full(len(extra), L, dtype=np.uint8)])
    pad = lambda a: np.concatenate([a, np.zeros(len(extra), dtype=a.dtype)])
    cost, gives, digs, scry = pad(info.cost), pad(info.gives), pad(info.digs), pad(info.scry)
    for old, new, k in swaps:                # same positions: the games stay comparable
        places = np.flatnonzero(base == names.index(old))[:k]
        assert len(places) == k, f"not enough {old}"
        base[places] = names.index(new)
    table = np.zeros((len(names), 7), dtype=np.int64)          # green, blue, makes, enters, basic, rule, looks
    for i, name in enumerate(names):
        if types[i] == L:
            table[i, 2:6] = LANDS["Forest" if name == "new L" else name]
        elif types[i] in (R, RAMP_LAND):
            table[i, :2] = PIPS.get(name, (1, 0))
            table[i, 2], table[i, 6] = RAMP_MAKES.get(name, ANY), RAMP_LOOKS.get(name, 0)
        elif types[i] in (B, D, FREE_DRAW):
            table[i, :2] = PIPS[name] if name in PIPS else new_pips
    if not colours:
        table[:, :2] = 0
    if not tapped:
        table[:, 3] = UNTAPPED
    return base, types, cost, gives, digs, scry, table, float(colours)


@njit
def sources(lands, ramp, st):
    """Mana available as (colourless, green, blue, either)."""
    s = ramp.copy()
    if st[YAV]:                              # every land is a Forest too
        s[1] += lands[0] + lands[1]
        s[3] += lands[2] + lands[3]
    else:
        s += lands
    s[3 if st[YAV] or st[TYPED] else 2] += st[VERGES]
    if st[GROVES]:                           # it needs one coloured mana to make the others
        if s[1] + s[2] + s[3] > 0:
            s[3] += st[GROVES]
        else:
            s[0] += st[GROVES]
    return s


@njit
def put_land(lands, st, makes, rule):
    """A land that can already make mana."""
    if rule == GROVE:
        st[GROVES] += 1
    elif rule == VERGE:
        st[VERGES] += 1
    else:
        lands[makes] += 1
    st[YAV] |= rule == YAVIMAYA


@njit
def count_land(st, basic, rule, makes):
    """What a land adds to the table as soon as it enters, tapped or not. The Forests and Islands that
    make both colours are not basics."""
    st[N_LANDS] += 1
    if rule == FETCH:                        # it finds a Forest or Island of both colours while there is one
        basic = makes
        st[POOLS] -= makes == ANY
    st[TYPED] += basic > 0
    st[BASICS] += basic == G or basic == U


@njit
def can_pay(s, spent, cost, green, blue):
    """Whether one more spell can be paid. `spent` is (total, green, blue) of this turn."""
    g, u = spent[1] + green, spent[2] + blue
    return (spent[0] + cost <= s.sum() and g <= s[1] + s[3] and u <= s[2] + s[3]
            and g + u <= s[1] + s[2] + s[3])


@njit
def enters_tapped(how, table, st, hand, size, j, used):
    if how == TAPPED:
        return True
    if how == TWO_LANDS:
        return st[N_LANDS] < 2
    if how == IN_PLAY:
        return st[TYPED] == 0 and st[YAV] == 0
    if how == FEW_LANDS:
        return st[N_LANDS] > 2
    if how == TWO_BASICS:
        return st[BASICS] < 2
    if how == RIVALS:                        # three opponents with a land per turn
        return st[TURN] < 3 or (st[TURN] == 3 and st[SEAT] == 0)
    if how == IN_HAND:
        for k in range(size):
            if k != j and not (used >> k) & 1 and table[hand[k], 4] > 0:
                return False
        return True
    return False


@njit
def dry_turn(hand, size, types, cost, table, s, commander, used, ramp):
    """What the cards in hand allow this turn, without playing them. Returns its value, whether the
    commander is in play, the cards used and the ramp for the next turn."""
    value, spent, new = 0.0, np.zeros(3, dtype=np.int64), ramp.copy()
    if not commander and can_pay(s, spent, 4, 1, 1):
        commander = True
        value += 10
        spent += np.array([4, 1, 1])
    for code in (B, R):
        first = True
        while True:
            best = -1
            for j in range(size):
                c = hand[j]
                if (used >> j) & 1 or not (types[c] == code or (code == R and types[c] == RAMP_LAND)):
                    continue
                if code == B and not commander:
                    continue
                if can_pay(s, spent, cost[c], table[c, 0], table[c, 1]) and (best < 0 or cost[c] > cost[hand[best]]):
                    best = j
            if best < 0:
                break
            c = hand[best]
            used |= 1 << best
            spent += np.array([cost[c], table[c, 0], table[c, 1]])
            if code == B:
                value += 10 if first else 1
            else:
                value += 3 if first else 1
                new[table[c, 2]] += 1
            first = False
    for j in range(size):
        if types[hand[j]] == D and not (used >> j) & 1 and can_pay(s, spent, 1, table[hand[j], 0], table[hand[j], 1]):
            value += 0.3
            break
    return value, commander, used, new


@njit
def look_ahead(depth, hand, size, types, cost, table, lands, ramp, st, commander, used):
    """Best land to play now, as (value, position in hand, colours it makes), looking `depth` turns ahead."""
    best_value, best_j, best_makes = -1.0, -1, 0
    for j in range(-1, size):
        if j >= 0 and ((used >> j) & 1 or types[hand[j]] != L):
            continue                         # j = -1 is a turn without a land
        rule = table[hand[j], 5] if j >= 0 else 0
        choose = rule == PATHWAY or (rule == FETCH and st[POOLS] <= 0)        # one colour or the other
        for option in range(2 if choose else 1):
            now, after = lands.copy(), st.copy()
            tapped, makes, basic = False, 0, 0
            if j >= 0:
                c = hand[j]
                makes, basic = (option + 1 if choose else table[c, 2]), table[c, 4]
                tapped = enters_tapped(table[c, 3], table, st, hand, size, j, used)
                if not tapped:
                    put_land(now, after, makes, rule)
                count_land(after, basic, rule, makes)
            out = used | (1 << j) if j >= 0 else used
            value, com, out, new = dry_turn(hand, size, types, cost, table, sources(now, ramp, after), commander, out, ramp)
            if tapped:
                now[makes] += 1
                value += 0.05                # with everything else equal, tapped lands go first
            if depth > 1:
                after[TURN] += 1
                value += 0.95 * look_ahead(depth - 1, hand, size, types, cost, table, now, new, after, com, out)[0]
            if value > best_value:
                best_value, best_j, best_makes = value, j, makes
    if best_j < 0:                           # any land is better than none
        for j in range(size):
            if types[hand[j]] == L and not (used >> j) & 1:
                makes, rule = table[hand[j], 2], table[hand[j], 5]
                if rule == PATHWAY or (rule == FETCH and st[POOLS] <= 0):
                    makes = G
                return max(best_value, 0.0), j, makes
    return max(best_value, 0.0), best_j, best_makes


@njit
def open_hand(deck, base, types, table, keep, bottom, need, stream, hand):
    """Mulligan of lib.optimization. `need` adds that the lands must make green (1), or green and
    blue (3), in the hands of 7 cards. The lands put back are the ones that help least."""
    for a in range(len(keep)):
        state = _mix(stream + np.uint64(a))
        deck[:] = base
        state = _shuffle(deck, 0, 7, state)
        other_ramp, makes = False, 0
        for k in range(7):
            other_ramp |= types[deck[k]] == R
            if types[deck[k]] == L:
                makes |= table[deck[k], 2]
        for as_type in ((L, R) if other_ramp else (R, L)):
            n = np.zeros(5, dtype=np.int64)
            flexible = 0
            for k in range(7):
                c = types[deck[k]]
                if c == RAMP_LAND:
                    c = as_type
                    flexible += 1
                elif c == FREE_DRAW:
                    c = D
                n[c] += 1
            i = HAND_INDEX[n[O], n[L], n[R], n[B]]
            if keep[a, i] or flexible == 0:
                break
        if keep[a, i] and (a > 1 or (makes & need) == need):
            break
    left = bottom[a, i].copy()
    away = np.zeros(7, dtype=np.bool_)
    while True:                              # lands: keep both colours, and the ones that make both
        worst, best_score = -1, -1.0
        for k in range(7):
            if types[deck[k]] != L or away[k] or left[L] == 0:
                continue
            seen, score = 0, 0.0
            for m in range(7):
                if m != k and types[deck[m]] == L and not away[m]:
                    makes = table[deck[m], 2]
                    seen |= makes
                    score += (makes & 1) + (makes >> 1) - 0.5 * (table[deck[m], 3] == TAPPED)
            score += 20 * ((seen & 1) + (seen >> 1))
            if score > best_score:
                worst, best_score = k, score
        if worst < 0:
            break
        away[worst] = True
        left[L] -= 1
    for special in (False, True):
        for k in range(7):
            c = types[deck[k]]
            if (c == RAMP_LAND or c == FREE_DRAW) == special and not away[k]:
                c = as_type if c == RAMP_LAND else (D if c == FREE_DRAW else c)
                if left[c] > 0:
                    left[c] -= 1
                    away[k] = True
    size = 0
    for k in range(7):
        if not away[k]:
            hand[size] = deck[k]
            size += 1
    return size, state


@njit
def remove(hand, size, j):
    hand[j:size - 1] = hand[j + 1:size]
    return size - 1


@njit
def play(deck, hand, size, types, cost, gives, digs, scry, table, orchard, seat, depth, turns, out):
    """Turns 1 to `turns`. `out` gets the turn of the commander, that of the first Bomb, the useful cards
    and the spare Explores left after turn 4, and the Bombs cast."""
    lands, ramp, pos = np.zeros(4, dtype=np.int64), np.zeros(4, dtype=np.int64), 7       # by colour made
    st = np.zeros(9, dtype=np.int64)
    st[SEAT] = seat
    for c in deck:                           # Forests or Islands of both colours still in the library
        st[POOLS] += table[c, 4] == ANY
    for k in range(size):
        st[POOLS] -= table[hand[k], 4] == ANY
    commander, done = NEVER, NEVER
    for turn in range(1, turns + 1):
        st[TURN], step = turn, min(turn - 1, 3)
        st[POOLS] -= table[deck[pos], 4] == ANY
        hand[size] = deck[pos]
        size, pos = size + 1, pos + 1
        size, pos = cast_draw(hand, size, deck, pos, types, FREE_DRAW, scry, _PLAN, step, -1, PRIORITY)

        late = -1                            # colour of the land that enters tapped this turn
        played = False
        if turn == 1:                        # Tangled Florahedron as a land, as in lib.optimization
            n_land = count_type(hand, size, types, L)
            if n_land == 0 or (count_type(hand, size, types, R) > 0 and
                               (n_land < 4 or count_type(hand, size, types, D) == 0)):
                for j in range(size):
                    if types[hand[j]] == RAMP_LAND:
                        size, late, played = remove(hand, size, j), G, True
                        st[N_LANDS] += 1
                        break
        new = np.zeros(4, dtype=np.int64)
        spent = np.zeros(3, dtype=np.int64)
        drops = 0 if played else 1
        while True:
            while drops > 0:                 # land of the turn, or the extra one of Explore
                _, j, makes = look_ahead(depth, hand, size, types, cost, table, lands, ramp, st, commander != NEVER, 0)
                if j < 0:
                    break
                c = hand[j]
                rule = table[c, 5]
                if rule == ORCHARD and not orchard:
                    makes = 0
                if enters_tapped(table[c, 3], table, st, hand, size, j, 0):
                    lands_late = makes
                    if late >= 0:            # two tapped lands in the same turn: rare, count the first now
                        lands[late] += 1
                    late = lands_late
                else:
                    put_land(lands, st, makes, rule)
                count_land(st, table[c, 4], rule, makes)
                size = remove(hand, size, j)
                drops -= 1
            s = sources(lands, ramp, st)
            if commander == NEVER and can_pay(s, spent, 4, table[-1, 0], table[-1, 1]):
                commander = turn
                spent += np.array([4, table[-1, 0], table[-1, 1]])
            best = -1
            if commander <= turn:
                for j in range(size):
                    c = hand[j]
                    if types[c] == B and can_pay(s, spent, cost[c], table[c, 0], table[c, 1]) and (
                            best < 0 or cost[c] > cost[hand[best]]):
                        best = j
            if best >= 0:
                c = hand[best]
                spent += np.array([cost[c], table[c, 0], table[c, 1]])
                size = remove(hand, size, best)
                done = min(done, turn)
                out[4] += 1
                continue
            look_first = commander < turn and s.sum() - spent[0] > 5 and count_type(hand, size, types, D) > 0
            best, best_score = -1, -1.0
            has = (s[1] + s[3] + new[1] + new[3] > 0) + 2 * (s[2] + s[3] + new[2] + new[3] > 0)
            for j in range(size):
                c = hand[j]
                if (types[c] == R or types[c] == RAMP_LAND) and not look_first and can_pay(s, spent, cost[c], table[c, 0], table[c, 1]):
                    score = 0.0 if types[c] == RAMP_LAND else 2.0 * gives[c] - digs[c] + 0.5 * ((table[c, 2] | has) == ANY)
                    if score > best_score:
                        best, best_score = j, score
            if best >= 0:
                c = hand[best]
                spent += np.array([cost[c], table[c, 0], table[c, 1]])
                size = remove(hand, size, best)
                if digs[c]:
                    st[POOLS] -= table[deck[pos], 4] == ANY
                    hand[size] = deck[pos]
                    size, pos, drops = size + 1, pos + 1, drops + 1
                elif gives[c] > 1:           # Sol Ring
                    if turn > 1:
                        ramp[0] += gives[c]
                    else:
                        new[0] += gives[c]
                else:
                    makes, looks = table[c, 2], table[c, 6]
                    if looks == BASIC_CARD:  # the colour that is missing
                        green, blue = s[1] + s[3], s[2] + s[3]
                        makes = G if green < blue else U
                    elif looks > 0:
                        makes = ANY if st[POOLS] > 0 else looks
                        st[POOLS] -= makes == ANY
                    if looks > 0:
                        count_land(st, makes, 0, makes)
                    new[makes] += 1
                continue
            j = -1
            for k in range(size):
                if types[hand[k]] == D and can_pay(s, spent, 1, table[hand[k], 0], table[hand[k], 1]):
                    j = k
            if j < 0:
                break
            spent += np.array([1, table[hand[j], 0], table[hand[j], 1]])
            size, pos = cast_draw(hand, size, deck, pos, types, D, scry, _PLAN, step, 1, PRIORITY)
            size, pos = cast_draw(hand, size, deck, pos, types, FREE_DRAW, scry, _PLAN, step, 1, PRIORITY)
        ramp += new
        if late >= 0:
            lands[late] += 1
        if turn == 4:
            for j in range(size):
                c = hand[j]
                out[2] += types[c] != L and types[c] != R and types[c] != RAMP_LAND
                out[3] += digs[c]
    out[0], out[1] = commander, done


@njit(parallel=True)
def _games(n, base, types, cost, gives, digs, scry, table, colours, keep, bottom, need, depth, turns, seed):
    out = np.zeros((n, 5), dtype=np.int16)
    chunk = 2048
    root = _mix(np.uint64(seed) * GOLDEN)
    for c in prange((n + chunk - 1) // chunk):
        deck, hand = np.empty_like(base), np.empty(48, dtype=base.dtype)
        for i in range(c * chunk, min((c + 1) * chunk, n)):
            stream = _mix(root + np.uint64(i)) & ~np.uint64(15)
            size, state = open_hand(deck, base, types, table, keep, bottom, need, stream, hand)
            _shuffle(deck, 7, 7 + 32, state)
            orchard = not colours or _mix(stream + np.uint64(9)) % np.uint64(4) != np.uint64(0)   # 3 of 4 games
            seat = _mix(stream + np.uint64(10)) % np.uint64(2)       # half of the games
            play(deck, hand, size, types, cost, gives, digs, scry, table, orchard, seat, depth, turns, out[i])
    return out


def play_games(deck, policy, n=1_000_000, need=0, depth=3, turns=4, seed=2026):
    """Rates in %: commander on turn 3 and by turn 4, plan success, and success with cards left. With 6
    `turns`, also the second Bomb by turn 6. "spare Explore" is the success with cards left when a spare
    Explore or Growth Spiral counts as a useful card, because it draws one."""
    base, types, cost, gives, digs, scry, table, colours = deck
    pips = np.array([[1, 1, 0, 0, 0, 0, 0]]) if colours else np.zeros((1, 7), dtype=np.int64)
    out = _games(n, base, types, cost, gives, digs, scry, np.vstack([table, pips]), colours,
                 policy[0], policy[1], need, depth, turns, seed)
    plan = out[:, 1] <= 4
    rates = {"commander T3": 100 * np.mean(out[:, 0] <= 3), "commander T4": 100 * np.mean(out[:, 0] <= 4),
             "plan": 100 * np.mean(plan), "plan, cards left": 100 * np.mean(plan & (out[:, 2] >= 3))}
    if turns >= 6:
        rates["spare Explore"] = 100 * np.mean(plan & (out[:, 2] + out[:, 3] >= 3))
        rates["plan T5"] = 100 * np.mean(out[:, 1] <= 5)
        rates["second Bomb"] = 100 * np.mean(out[:, 4] >= 2)
    return rates

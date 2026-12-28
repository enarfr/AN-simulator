"""
What a 1-mana scry or surveil card adds to the gameplan (tests/earlier_versions/test6-scry-cards.ipynb).

The game is the one of lib.simulation, extended with effects its draw spells do not
have: scry without drawing, scry after drawing, scry every upkeep and scry on
casting a historic spell. The real deck is not modified: each candidate replaces
one card without a role in the plan ("Other").
"""
import numpy as np
from numba import njit, prange

from lib.cards import load_deck
from lib.simulation import FREE_DRAW, RAMP_LAND, count_type, mulligan, play_card

# Columns of the effect table
PRE, DRAW, POST, UPKEEP, HISTORIC, ELVEN, PREF, COST = range(8)
BLUE, GREEN, UNTAPPED = 1, 2, 4      # what a land gives on turn 1, and what a spell asks for

GAMEPLAN = ((1, 4), (1, 2), (1,), (1, 3))
PLAN = np.array([[1, 4], [1, 2], [1, 0], [1, 3]], dtype=np.uint8)   # 0 = no operation

# Turn-1 mana of the lands that are not a basic. Assumptions: Vineglimmer Snarl can
# reveal a land, Exotic Orchard finds both colours, there are two or more opponents.
TURN1_LANDS = {
    "Forest": GREEN | UNTAPPED, "Island": BLUE | UNTAPPED,
    "Breeding Pool": 7, "Command Tower": 7, "Exotic Orchard": 7, "Rejuvenating Springs": 7,
    "Vineglimmer Snarl": 7, "Yavimaya Coast": 7, "Yavimaya, Cradle of Growth": GREEN | UNTAPPED,
    "Flooded Grove": UNTAPPED, "Fountainport": UNTAPPED,
    "Dreamroot Cascade": 0, "Hinterland Harbor": 0, "Littjara Mirrorlake": 0,
    "Mosswort Bridge": 0, "Myriad Landscape": 0,
}


@njit
def look(n, hand, hand_size, deck, pos, types, turn, op, priority, by_deadline):
    """Scry or surveil n: the cards the plan still misses stay on top and the rest go
    away. They are sorted by mulligan priority (the user's criterion) or, with
    by_deadline, by the turn they are needed. Returns the deck position and the
    number of cards kept."""
    n = min(n, len(deck) - pos)
    kept = np.empty(n, dtype=np.uint8)
    rank = np.empty(n, dtype=np.int64)
    n_kept = 0
    used = np.zeros(n, dtype=np.bool_)
    for p in range(len(priority) - 1, -1, -1):
        code = priority[p]
        if code < 1 or code > 3:
            continue
        have = count_type(hand, hand_size, types, code)
        if code == 2:
            have += count_type(hand, hand_size, types, RAMP_LAND)
        for t in range(turn, PLAN.shape[0]):
            for o in range(PLAN.shape[1]):
                if (t == turn and o <= op) or PLAN[t, o] != code:
                    continue
                if have > 0:
                    have -= 1
                    continue
                for k in range(n):
                    c = types[deck[pos + k]]
                    if not used[k] and (c == code or (code == 2 and c == RAMP_LAND)):
                        used[k] = True
                        r = (t * 10 if by_deadline else 0) + (len(priority) - 1 - p)
                        j = n_kept
                        while j > 0 and rank[j - 1] > r:
                            rank[j], kept[j] = rank[j - 1], kept[j - 1]
                            j -= 1
                        rank[j], kept[j] = r, deck[pos + k]
                        n_kept += 1
                        break
    pos += n - n_kept
    deck[pos:pos + n_kept] = kept[:n_kept]
    return pos, n_kept


@njit
def best_spell(hand, hand_size, types, fx, code, mana):
    """Index in hand of the preferred spell of that type castable with `mana`, or -1."""
    best = -1
    for j in range(hand_size):
        c = hand[j]
        if types[c] == code and (fx[c, COST] & mana) == fx[c, COST]:
            if best < 0 or fx[c, PREF] > fx[hand[best], PREF]:
                best = j
    return best


@njit
def cast(j, hand, hand_size, deck, pos, types, fx, creature, turn, op, priority, by_deadline):
    """Cast hand[j] and resolve scry, draw, scry in that order."""
    c = hand[j]
    hand[j:hand_size - 1] = hand[j + 1:hand_size]
    hand_size -= 1
    n_kept = 0
    if fx[c, PRE] > 0:
        pos, n_kept = look(fx[c, PRE], hand, hand_size, deck, pos, types, turn, op, priority, by_deadline)
    draws = fx[c, DRAW]
    if fx[c, ELVEN]:
        # Put a kept creature on top and draw it. If nothing was kept, reveal the unknown top.
        for k in range(max(n_kept, 1)):
            if creature[deck[pos + k]]:
                card = deck[pos + k]
                for m in range(k, 0, -1):
                    deck[pos + m] = deck[pos + m - 1]
                deck[pos] = card
                draws = 1
                break
    if draws:
        hand[hand_size] = deck[pos]
        hand_size += 1
        pos += 1
    if fx[c, POST] > 0:
        pos, n_kept = look(fx[c, POST], hand, hand_size, deck, pos, types, turn, op, priority, by_deadline)
    return hand_size, pos


@njit
def play(deck, hand_size, types, fx, creature, historic, land_mana, colors, priority, by_deadline):
    hand = np.empty(16, dtype=np.uint8)
    hand[:hand_size] = deck[:hand_size]
    pos = hand_size
    upkeep = 0       # permanents in play that scry 1 every upkeep
    assistant = 0    # permanents in play that scry 1 per historic spell
    for turn in range(4):
        for _ in range(upkeep):
            pos, _k = look(1, hand, hand_size, deck, pos, types, turn, -1, priority, by_deadline)
        hand[hand_size] = deck[pos]
        hand_size += 1
        pos += 1
        mana = 0     # turn-1 mana for the optional spell
        for op in range(-1, 2):
            while True:   # free draws, as soon as they are in hand
                j = best_spell(hand, hand_size, types, fx, FREE_DRAW, 7)
                if j < 0:
                    break
                hand_size, pos = cast(j, hand, hand_size, deck, pos, types, fx, creature,
                                      turn, op, priority, by_deadline)
            if op < 0:
                continue
            code = PLAN[turn, op]
            if code == 0:
                continue
            if code == 4:
                j = best_spell(hand, hand_size, types, fx, 4, mana) if mana else -1
                if j >= 0:
                    upkeep += fx[hand[j], UPKEEP]
                    assistant += fx[hand[j], HISTORIC]
                    hand_size, pos = cast(j, hand, hand_size, deck, pos, types, fx, creature,
                                          turn, op, priority, by_deadline)
                    while True:
                        j = best_spell(hand, hand_size, types, fx, FREE_DRAW, 7)
                        if j < 0:
                            break
                        hand_size, pos = cast(j, hand, hand_size, deck, pos, types, fx, creature,
                                              turn, op, priority, by_deadline)
                continue
            found = False
            if code == 1 and turn == 0:
                n_land = count_type(hand, hand_size, types, 1)
                if n_land == 0 or (count_type(hand, hand_size, types, 2) > 0 and
                        (n_land < 4 or count_type(hand, hand_size, types, 4) == 0)):
                    hand_size, found = play_card(hand, hand_size, types, RAMP_LAND)
                if not found:
                    mana = 7
                    if colors:   # play the land that casts the best spell
                        best_j, best_pref = -1, -1
                        for j in range(hand_size):
                            if types[hand[j]] == 1:
                                s = best_spell(hand, hand_size, types, fx, 4, land_mana[hand[j]])
                                pref = fx[hand[s], PREF] if s >= 0 else 0
                                if pref > best_pref:
                                    best_j, best_pref = j, pref
                        if best_j >= 0:
                            mana = land_mana[hand[best_j]]
                            hand[best_j:hand_size - 1] = hand[best_j + 1:hand_size]
                            hand_size -= 1
                            found = True
            if not found and code == 2 and assistant:   # a historic ramp piece first
                for j in range(hand_size):
                    if types[hand[j]] == 2 and historic[hand[j]]:
                        hand[j:hand_size - 1] = hand[j + 1:hand_size]
                        hand_size -= 1
                        found = True
                        for _ in range(assistant):
                            pos, _k = look(1, hand, hand_size, deck, pos, types, turn, op, priority, by_deadline)
                        break
            if not found:
                hand_size, found = play_card(hand, hand_size, types, code)
            if not found and code == 2:
                hand_size, found = play_card(hand, hand_size, types, RAMP_LAND)
            if not found:
                return False
        if turn == 2:   # the commander is legendary, hence historic
            for _ in range(assistant):
                pos, _k = look(1, hand, hand_size, deck, pos, types, turn, 1, priority, by_deadline)
    return True


@njit(parallel=True)
def run(n_sim, base_deck, types, fx, creature, historic, land_mana, colors, by_deadline,
        n_mulligans, priority, seed):
    """Success of each game. Same chunks and seeds as lib.simulation.play_games."""
    ok = np.zeros(n_sim, dtype=np.bool_)
    chunk = 4096
    for c in prange((n_sim + chunk - 1) // chunk):
        np.random.seed(seed + c)
        for i in range(c * chunk, min((c + 1) * chunk, n_sim)):
            deck, size, _m = mulligan(base_deck, 2, 1, 0, 0, n_mulligans, priority, types)
            ok[i] = play(deck, size, types, fx, creature, historic, land_mana, colors,
                         priority, by_deadline)
    return ok


class Study:
    """Simulates the real deck with candidates in the place of "Other" cards."""

    def __init__(self, n_sim=1_000_000, seed=2026, n_mulligans=5, priority=(0, 2, 4, 3, 1)):
        self.n_sim, self.seed, self.n_mulligans, self.priority = n_sim, seed, n_mulligans, priority
        self.cards, self.deck, self.types, scry = load_deck()
        n = len(self.cards)
        self.fx = np.zeros((n, 8), dtype=np.int64)
        for i, c in enumerate(self.cards):
            if self.types[i] in (4, FREE_DRAW):
                self.fx[i, [PRE, DRAW, PREF]] = scry[i], 1, 10 * (scry[i] + 1)
                self.fx[i, COST] = BLUE if self.types[i] == 4 else 0
        kind = [c["type_line"] for c in self.cards]
        self.creature = np.array(["Creature" in k for k in kind])
        self.historic = np.array(["Artifact" in k or "Legendary" in k for k in kind])
        self.land_mana = np.array([TURN1_LANDS[c["name"]] if t == 1 else 0
                                   for c, t in zip(self.cards, self.types)], dtype=np.int64)
        self.other = [k for k, card in enumerate(self.deck) if self.types[card] == 0]

    def games(self, add=(), remove=(), colors=False, by_deadline=False):
        """Per-game success. add: effect dicts (or a type code) that replace Others;
        remove: names of deck cards that become an Other."""
        deck, types, fx = self.deck.copy(), self.types.copy(), self.fx.copy()
        creature, historic, land_mana = self.creature.copy(), self.historic.copy(), self.land_mana.copy()
        for name in remove:
            types[[c["name"] for c in self.cards].index(name)] = 0
        for slot, new in zip(self.other, add):
            i = len(types)
            row = np.zeros((1, 8), dtype=np.int64)
            code = new if isinstance(new, int) else 4
            if code == 4:
                for column, value in new.items():
                    row[0, column] = value
            types, fx = np.append(types, np.uint8(code)), np.vstack([fx, row])
            creature, historic = np.append(creature, False), np.append(historic, False)
            land_mana = np.append(land_mana, 7 if code == 1 else 0)
            deck[slot] = i
        return run(self.n_sim, deck, types, fx, creature, historic, land_mana, colors, by_deadline,
                   self.n_mulligans, self.priority, self.seed)

    def gain(self, effect, base, **options):
        """Gain in points over `base` (per-game results), its standard error, and the
        best place of the card in the casting order (first / after Preordain / last)."""
        best = None
        for place, pref in (("primera", 99), ("tras Preordain", 25), ("última", 1)):
            diff = self.games([{**effect, PREF: pref}], **options).astype(np.int8) - base.astype(np.int8)
            result = (100 * diff.mean(), 100 * diff.std() / np.sqrt(len(diff)), place)
            if best is None or result[0] > best[0]:
                best = result
        return best

"""Does each card draw what its text says?

    python tests/7.5_card_draw/check.py               # about a minute and a half on 4 cores
    python tests/7.5_card_draw/check.py 4000 7        # more games, and another seed

1. Without the rules of engines.py, the games are those of tests/5.1_ramp_ranking/pieces.py, one by one.
2. A referee follows the games of the simulator with its own table of the cards, written by hand from their text. It has each creature apart,
   with its power, and not how many there are. Each time that something happens, it says how many cards come from each permanent, and the
   simulator has to draw the same ones. It also counts the cards that enter and leave the hand. To see each play, the simulator runs without
   being compiled. Here each rival gives a card with Rhystic Study, and all the attackers get through, so that nothing depends on luck.
"""
import os
import subprocess
import sys
from collections import Counter
from multiprocessing import Pool

COMPILED = "compiled" in sys.argv
if not COMPILED:
    os.environ["NUMBA_DISABLE_JIT"] = "1"
import numpy as np

import games as g
from games import e
from lib import draw as draws
from lib import mana

np.seterr(over="ignore")                                 # the random numbers overflow on purpose
SEED, PARTS = 2027, 4
MOST, MOST_DOUBLERS = 60, 5                              # with more creatures, or cards that double them, the simulator stops counting
TOSKI, FROSTFANG, CURSE, PRIMAL, VIVIEN = ("Toski, Bearer of Secrets", "Ohran Frostfang", "Garruk, Curse Breaker", "Garruk, Primal Hunter",
                                           "Vivien, Monsters' Advocate")
CHEAP = {"Gitaxian Probe", "Ponder", "Portent", "Preordain", "Serum Visions", "Abundant Harvest"}
ONLY_DRAW = {"Rhystic Study", "Idol of Oblivion", TOSKI, FROSTFANG, PRIMAL, "Season of Weaving"}      # the card is spent to draw


def same(n=100_000):
    base, opening, *deck = g.deck_with(g.REVISION_2)
    scene = g.pieces.SIMULATOR._replace(turns=g.LAST)
    theirs = g.pieces._games(n, base, g.cheapest_stay(opening), *deck, *g.RULE, SEED, scene, g.bits(g.NEED))
    assert np.array_equal(theirs, g.play(n, SEED, e.Table(plain=True))[0])
    print(f"same: the {n:,} games are those of pieces.py when the new cards do nothing")


class Referee:
    """A game, as the cards say it."""

    def __init__(self, opening):
        self.creatures = []                  # [power, whether it is a token, whether it can attack]
        self.there, self.doublers, self.play, self.loyalty = False, 0, Counter(), {}
        self.cards = Counter()               # the ones that each permanent has drawn
        self.made, self.used = False, 0      # a token has entered this turn, and the Idols that are tapped
        self.today, self.turn, self.lands, self.rebound, self.thopters = [], 0, 0, False, 0
        self.opening, self.spent, self.looked, self.big = opening, 0, False, False

    def enter(self, powers, token=True, later=True):
        """Creatures enter at the same time."""
        new = [[power, token, not later] for power in powers]
        self.creatures += new
        self.big |= len(self.creatures) > MOST or self.doublers > MOST_DOUBLERS
        if token and new:
            self.made = True
            self.today += new
        if CURSE in self.loyalty:            # whenever a creature you control with power 4 or greater enters, draw a card
            self.cards[CURSE] += sum(power >= 4 for power in powers)

    def tokens(self, n, power, later=True):
        """Create `n` tokens: twice as many with the commander, and again with each card that says the same. Returns how many."""
        n *= 2 ** min(self.doublers, MOST_DOUBLERS)
        self.enter([power] * min(n, MOST + 1), later=later)
        return n

    def idol(self):
        """Tap: draw a card, only if a token was created this turn."""
        if self.made:
            self.cards["Idol of Oblivion"] += self.play["Idol of Oblivion"] - self.used
            self.used = self.play["Idol of Oblivion"]

    def best(self, tokens=False):
        return max((c[0] for c in self.creatures if c[1] or not tokens), default=0)

    def copy_commander(self):
        self.doublers += self.tokens(1, 2)

    def upkeep(self, ours):
        """What happens at the beginning of each upkeep, or only of ours."""
        self.tokens(self.play["Tendershoot Dryad"], 3 if self.turn > 5 else 1, later=ours)
        self.tokens(self.play["Koma, Cosmos Serpent"], 3, later=ours)
        if ours and self.there:              # each Blob makes a copy of itself, and all of them grow
            for _ in range(self.play["Biowaste Blob"]):
                if not self.big:
                    self.play["Biowaste Blob"] += 2 ** self.doublers
                    self.enter([self.play["Biowaste Blob"]] * 2 ** self.doublers)
        if ours and self.rebound:
            self.rebound = False
            self.copy_commander()

    def round(self, turn):
        """The turns of the rivals, and our untap step and our upkeep."""
        for c in self.creatures:
            c[2] = True
        self.turn, self.made, self.today = turn, False, []
        self.tokens(self.thopters, 1, later=False)
        self.made |= self.play["Treasures"] > 0
        self.thopters = self.play["Treasures"] = 0
        for _ in range(3):
            self.upkeep(ours=False)
        self.idol()
        self.cards["Rhystic Study"] += 3 * self.play["Rhystic Study"]
        self.made, self.used, self.today = False, 0, []
        self.upkeep(ours=True)
        self.idol()

    def walkers(self):
        """The planeswalkers, and what attacks by itself."""
        if "Nissa" in self.loyalty:
            self.loyalty["Nissa"] += 1
            self.tokens(1, self.loyalty["Nissa"])
        if VIVIEN in self.play:
            self.tokens(1, 3)
        if CURSE in self.loyalty:            # minus three if he stays in play
            self.loyalty[CURSE] += -3 if self.loyalty[CURSE] > 3 else 2
            if self.loyalty[CURSE] < self.before_curse:
                self.tokens(1, 4)
            self.before_curse = self.loyalty[CURSE]
        if self.play["Esika's Chariot"] and sum(c[2] for c in self.creatures) > 1:
            self.tokens(1, max(self.best(tokens=True), 2))
        self.made |= self.play["Overlord of the Hauntwoods"] > 0
        self.idol()
        if PRIMAL in self.loyalty:
            self.primal(3)

    def primal(self, enough):
        if self.loyalty[PRIMAL] >= 3 and self.best() >= enough:
            self.loyalty[PRIMAL] -= 3
            self.cards[PRIMAL] += self.best()
        else:
            self.loyalty[PRIMAL] += 1
            self.tokens(1, 3)
        self.idol()
        if self.loyalty[PRIMAL] == 0:
            del self.loyalty[PRIMAL]

    def attack(self, tapped):
        """Whenever a creature you control deals combat damage to a player, draw a card."""
        ready = sum(c[2] or self.play["Concordant Crossroads"] > 0 for c in self.creatures) - tapped
        if self.play["Esika's Chariot"] and ready > 2:
            ready -= 1                       # two creatures crew it, and it attacks
        for name in (TOSKI, FROSTFANG):
            self.cards[name] += ready * self.play[name]

    def landfall(self, n, lands):
        for _ in range(n):
            new = self.tokens(self.play["Scute Swarm"], 1)
            if lands >= 6:
                self.play["Scute Swarm"] += new

    def cast(self, name, mana):
        """What the card does when it is cast for that mana."""
        self.spent += name in ONLY_DRAW
        body = {"Biowaste Blob": 1, "Octomancer": 3, "Overlord of the Hauntwoods": 6, "Scute Swarm": 1, "Tendershoot Dryad": 2,
                "The Earth King": 2, TOSKI: 1, FROSTFANG: 2, "Koma, Cosmos Serpent": 6, "Somberwald Beastmaster": 1, "Craterhoof Behemoth": 5}
        made = {"Esika's Chariot": [(2, 2)], "Invoke the Ancients": [(2, 4)], "The Earth King": [(1, 4)], "Awaken the Woods": [(mana - 2, 1)],
                "Springleaf Parade": [(mana - 2, 1)], "Sylvan Offering": [(1, mana - 1), (mana - 1, 1)], VIVIEN: [(1, 3)],
                "Pest Infestation": [((mana - 1) // 2 * 2, 1)], "Somberwald Beastmaster": [(1, 2), (1, 3), (1, 4)], "Ezuri's Predation": [(5, 4)],
                "Multiple Choice": [(1, 4)]}
        if name == CURSE:
            self.loyalty[CURSE] = self.before_curse = 2                 # 5, and minus three for the Beast
            self.tokens(1, 4)
        elif name == PRIMAL:
            self.loyalty[PRIMAL] = 3
            self.primal(4)
        elif name == "Nissa, Ascended Animist":                         # 7, less 4 for the mana that is paid with life, and plus one
            self.loyalty["Nissa"] = 4
            self.tokens(1, 4)
        elif name == "Sicarian Infiltrator":                            # a copy for each {2} more, and each one draws
            self.enter([1], token=False)
            self.cards[name] += 1 + self.tokens((mana - 3) // 2, 1)
        elif name == "Applied Geometry":                                # a 0/0 that gets six counters later
            self.tokens(1, 0)
            for c in self.creatures:
                c[0] = c[0] or 6
        elif name == "Season of Weaving":
            self.cards[name] += 5
        elif name in ("Irenicus's Vile Duplication", "Multiversal Recruitment", "Quantum Misalignment"):
            self.copy_commander()
            self.rebound |= name == "Quantum Misalignment"
        elif name == "Access Denied":
            self.thopters += 4
        elif name == "Spell Swindle":
            self.play["Treasures"] += 4
        elif name == "Parallel Lives":
            self.doublers += 1
        if name in body:
            self.enter([body[name]], token=False)
        for n, power in made.get(name, ()):
            self.tokens(n, power)
        if name == "Multiple Choice" and mana > 4:                      # with X = 4, also scry 1 and draw a card
            self.cards[name] += 1
            self.looked = True
        if name == "Octomancer":                                        # the rival's Octopus also entered this turn
            self.today.append([8, True, False])
        self.made |= name == "Overlord of the Hauntwoods"               # its land is a token
        self.play[name] += 1
        self.idol()

    def end(self):
        if self.play["Octomancer"] and self.today:
            self.tokens(1, max(c[0] for c in self.today))
        self.idol()


class Watch:
    """Calls the referee each time that the simulator does something, and compares them."""

    def __init__(self, names):
        self.names, self.referee, self.left, self.games, self.stopped, self.checks = names, None, 0, 0, 0, 0
        for name in ("draw", "rivals_turns", "begin", "landfall", "enter", "attack", "last_play", "finish", "write", "look_for_counter"):
            setattr(e, name, getattr(self, name)(getattr(e, name)))
        g.GAME = g.engine()
        for module in (g.GAME, e, draws, mana):
            module.leave = self.leave(module.leave)
        g.GAME.cast_spell, g.GAME.cast_free = self.cast_spell(g.GAME.cast_spell), self.cast_free(g.GAME.cast_free)

    def compare(self, drawn, when):
        r = self.referee
        if not r.big:
            self.checks += 1
            for k, name in enumerate(e.SOURCES):
                if name not in ("the five cheap draw cards", VIVIEN, "Fountainport", "Waterlogged Grove"):
                    assert drawn[k] == r.cards[name], (self.games, r.turn, when, name, int(drawn[k]), r.cards[name])

    def draw(self, real):
        def watched(n, source, hand, size, *rest):
            result = real(n, source, hand, size, *rest)
            self.referee.big |= result[0] - size < n                 # there is no place for more cards
            return result
        return watched

    def rivals_turns(self, real):
        def watched(turn, there, hand, size, deck, pos, s, drawn, luck, table):
            if turn == 1:
                self.stopped += self.referee is not None and self.referee.big
                self.referee, self.left, self.games = Referee(size), 0, self.games + 1
            self.arrive(there)
            self.referee.round(turn)
            result = real(turn, there, hand, size, deck, pos, s, drawn, luck, table)
            self.compare(drawn, "the turns of the rivals")
            return result
        return watched

    def arrive(self, there):
        if there and not self.referee.there:
            self.referee.there, self.referee.doublers = True, self.referee.doublers + 1

    def begin(self, real):
        def watched(turn, hand, size, deck, pos, cards, text, pool, s, drawn, luck, table):
            self.referee.walkers()
            result = real(turn, hand, size, deck, pos, cards, text, pool, s, drawn, luck, table)
            self.compare(drawn, "the planeswalkers and the attack")
            return result
        return watched

    def landfall(self, real):
        def watched(falls, lands, s):
            self.referee.landfall(falls - s[e.FALLS], lands)
            real(falls, lands, s)
        return watched

    def enter(self, real):
        def watched(c, paid, steps, there, hand, size, deck, pos, cards, text, s, drawn, luck, table):
            self.arrive(there)
            self.referee.cast(self.names[c], paid + steps * g.STEP.get(self.names[c], 0))
            result = real(c, paid, steps, there, hand, size, deck, pos, cards, text, s, drawn, luck, table)
            self.compare(drawn, self.names[c])
            return result
        return watched

    def attack(self, real):
        def watched(hand, size, deck, pos, s, drawn, luck, table):
            before = s[e.ATTACKED]
            result = real(hand, size, deck, pos, s, drawn, luck, table)
            if s[e.ATTACKED] > before:
                self.referee.attack(s[e.TAPPED])
            return result
        return watched

    def last_play(self, real):
        def watched(turn, hand, size, deck, pos, cards, text, pool, board, s, drawn, luck, table):
            before, top, mana_ = drawn.copy(), deck[pos], e.total(pool)
            result = real(turn, hand, size, deck, pos, cards, text, pool, board, s, drawn, luck, table)
            port, grove, vivien = (drawn[k] - before[k] for k in (e.PORT, e.GROVE, e.VIVIEN))
            assert port + grove + vivien <= 1
            if vivien:                       # she has to be in play, and the card is a creature that can be paid
                assert self.referee.play[VIVIEN] and "Creature" in TYPES[self.names[top]] and cards.cost[top] <= mana_
            if port:
                assert mana_ - e.total(result[2]) == 3
                self.referee.creatures.remove(next(c for c in self.referee.creatures if c[1]))
            if grove:
                assert mana_ - e.total(result[2]) == 2
                self.referee.spent += 1
            self.compare(drawn, "the last play")
            return result
        return watched

    def finish(self, real):
        def watched(turn, hand, size, deck, pos, cards, text, left, s, drawn, got, luck, table):
            before = self.left
            result = real(turn, hand, size, deck, pos, cards, text, left, s, drawn, got, luck, table)
            self.referee.end()
            self.referee.spent += self.left - before                 # the cards that do not fit in the hand
            self.compare(drawn, "the end of the turn")
            assert result[0] <= 7
            return result
        return watched

    def leave(self, real):
        def watched(hand, size, j):
            self.left += 1
            return real(hand, size, j)
        return watched

    def cast_spell(self, real):
        def watched(j, hand, *rest):
            assert self.names[hand[j]] in CHEAP
            self.referee.spent, self.referee.looked = self.referee.spent + 1, True
            return real(j, hand, *rest)
        return watched

    def look_for_counter(self, real):
        """A cheap draw card from turn 5 on: a counterspell that it can see is drawn now, or is the next card."""
        def watched(j, hand, size, deck, pos, known, cards, board, state, text):
            name, library = self.names[hand[j]], list(deck[pos:])
            no_land = lambda c: "Land" not in TYPES.get(self.names[c], "").split("//")[0]              # the face that counts in the library
            assert self.referee.turn > 4 and not any(self.names[c] in g.COUNTERS for c in hand[:size])
            self.referee.spent, self.referee.looked = self.referee.spent + 1, True
            result = real(j, hand, size, deck, pos, known, cards, board, state, text)
            drawn = [] if name == "Portent" else [hand[result[0] - 1]]          # its card comes at the start of the next turn
            assert result[0] == size - 1 + len(drawn) and sorted(library) == sorted(deck[pos:])
            if name == "Abundant Harvest":
                assert drawn == [next(c for c in library if no_land(c))]
            else:                            # Preordain looks at two cards, and the other ones at three. Serum Visions has drawn the first one
                seen = library[:2 if name == "Preordain" else 3]
                there = [c for c in seen if self.names[c] in g.COUNTERS]
                assert not there or set(there) & {*drawn, deck[result[1]]}
                assert name != "Serum Visions" or drawn == library[:1]
            return result
        return watched

    def cast_free(self, real):
        def watched(hand, size, deck, pos, *rest):
            result = real(hand, size, deck, pos, *rest)
            self.referee.spent += result[1] - pos
            return result
        return watched

    def write(self, real):
        def watched(opening, hand, size, pos, known, cards, text, left, bombs, s, drawn, got, row):
            real(opening, hand, size, pos, known, cards, text, left, bombs, s, drawn, got, row)
            r, came = self.referee, opening + self.referee.turn + sum(drawn)
            assert opening == r.opening and size == came - self.left, (self.games, r.turn, "hand", size, came - self.left)
            assert row[e.EXTRA] == sum(drawn) - r.spent, (self.games, r.turn, "extra", row[e.EXTRA], sum(drawn) - r.spent)
            assert row[e.SEEN] >= came if r.looked else row[e.SEEN] == came, (self.games, r.turn, "seen", row[e.SEEN], came)
        return watched


TYPES = {name: c["type_line"] for name, c in ({c["name"]: c for c in g.load_deck()[0]} | g.load_candidates()).items()}


def follow(n, seed, digs):
    """Games of the deck, or with `digs`, the ones where Abundant Harvest takes the place of Idol of Oblivion and the cheap draw cards look for a
    counterspell."""
    deck = g.with_cards(("Idol of Oblivion", "Abundant Harvest")) if digs else g.REVISION_2
    watch = Watch(g.names_of(g.deck_with(deck)[2], deck))
    *_, drawn, _ = g.play(n, seed, e.Table(rhystic=3.0, connects=1.0, dig=digs), deck=deck)
    return watch.games, watch.stopped, watch.checks, drawn.sum(axis=0)


def main(n=2_000, seed=SEED):
    compiled = subprocess.Popen([sys.executable, __file__, "compiled"], env={**os.environ, "NUMBA_DISABLE_JIT": "0"})
    with Pool(PARTS, maxtasksperchild=1) as pool:        # a process for each part, because the referee changes the functions of engines.py
        found = pool.starmap(follow, [(n // PARTS, seed + k, k == PARTS - 1) for k in range(PARTS)], chunksize=1)
    assert compiled.wait() == 0
    games, stopped, checks = (sum(f[k] for f in found) for k in range(3))
    print(f"referee: {games:,} games and {checks:,} moments in them. Each card draws what its text says")
    print(f"         {stopped:,} games end with more than {MOST} creatures, or with no place for more cards, and there the referee stops")
    for name, cards in zip(e.SOURCES, sum(f[3] for f in found)):
        print(f"         {name:28} {cards:7,} cards")


if __name__ == "__main__":
    same() if COMPILED else main(*(int(x) for x in sys.argv[1:]))

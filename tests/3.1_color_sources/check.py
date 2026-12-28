"""Are the rules of lib/mana.py the ones of the game?

    python tests/3.1_color_sources/check.py

A minute. To play more games of each deck than 1,500, give the number and another seed: check.py 5000 7

1. Payments. Random sequences of payments, against a list of every way of tapping the sources. The simulator has to accept
   the ones that are possible, and to leave as much blue mana as can be left.
2. Games. A referee repeats what the simulator did, with its own table of the cards, written by hand from their text,
   and the plain rules of Magic. It looks at how each land enters, at the mana of each turn, and at whether every spell
   could be paid and none was left that could be cast. It also has the rules that the owner of the deck gave: what an X spell
   costs, when Vineglimmer Snarl enters tapped, and which sources stay untapped. To see each play, the simulator runs without
   being compiled, and then the compiled one has to give the same games.
"""
import hashlib
import os
import random
import re
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

COMPILED = "compiled" in sys.argv
if not COMPILED:
    os.environ["NUMBA_DISABLE_JIT"] = "1"
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
from lib import mana, optimization as sim
from lib.cards import load_candidates, load_deck
from lib.optimization import B, D, L, O, R
from lib.simulation import FREE_DRAW, RAMP_LAND

FOUR_LANDS = ["Willowrush Verge", "Waterlogged Grove", "Barkchannel Pathway", "Misty Rainforest"]
DECKS = {                                    # cards that leave, and cards that come in
    "today": ([], []),
    "other lands and Bombs of 4": (["Littjara Mirrorlake", "Mosswort Bridge", "Myriad Landscape", "Island", "Koma, Cosmos Serpent",
                                    "Gruff Triplets", "Fertile Ground", "Ilysian Caryatid", "Kenrith's Transformation",
                                    "Rapid Hybridization"],
                                   FOUR_LANDS + ["Applied Geometry", "Biowaste Blob", "Garruk Wildspeaker", "Forest",
                                                 "Rite of Replication", "Irenicus's Vile Duplication"]),
    "other dual lands": (["Forest"] * 3 + ["Island"] * 3 + ["Command Tower"],
                         ["Botanical Sanctum", "Sodden Verdure", "Turbulent Wilderness", "Simic Guildgate"] + FOUR_LANDS[:3]),
    "more Snarls and X spells": (["Forest"] * 2 + ["Island"] * 2 + ["Access Denied", "Hornet Queen", "Invoke the Ancients", "Octomancer",
                                  "Spell Swindle", "Quantum Misalignment", "Opt", "Ponder"],
                                 ["Vineglimmer Snarl"] * 4 + ["Awaken the Woods", "Multiple Choice", "Sylvan Offering"] * 2
                                 + ["Pest Infestation", "Biowaste Blob"])}
SEVEN = [{"L": 2, "R": 1, "B": 1}, {"L": 3, "Lmax": 4, "R": 1, "Rmax": 1}]
RULE = sim.rule_policy((SEVEN, SEVEN, [{"L": 2, "R": 1}, {"L": 3, "B": 1}], [{"L": 2}, {"L": 1, "R": 1}], {}),
                       n_mulligans=4, priority=(R, L, O, D, B), hold={"L": 3, "R": 1, "B": 1})

# --- The cards, by hand ---------------------------------------------------------------------
G, U, GU = "G", "U", "GU"
LANDS = {"Forest": G, "Island": U, "Yavimaya, Cradle of Growth": G, "Mosswort Bridge": G, "Tangled Florahedron": G,
         "Littjara Mirrorlake": U, "Myriad Landscape": "", "Fountainport": "", "Flooded Grove": "grove",
         "Exotic Orchard": "orchard", "Willowrush Verge": "verge", "Barkchannel Pathway": "pathway",
         **dict.fromkeys(("Breeding Pool", "Command Tower", "Yavimaya Coast", "Rejuvenating Springs", "Dreamroot Cascade",
                          "Hinterland Harbor", "Vineglimmer Snarl", "Waterlogged Grove", "Botanical Sanctum", "Sodden Verdure",
                          "Turbulent Wilderness", "Simic Guildgate"), GU)}
BASIC = {"Forest", "Island"}
FOREST, ISLAND = ({name, "Breeding Pool", "Sodden Verdure", "Turbulent Wilderness"} for name in ("Forest", "Island"))
TYPED = FOREST | ISLAND
ALWAYS_TAPPED = {"Littjara Mirrorlake", "Mosswort Bridge", "Myriad Landscape", "Simic Guildgate", "Tangled Florahedron"}

# Ramp that stays in play and makes mana from the next turn on, and ramp that finds a land: which ones, and whether tapped
CREATURES = {"Fanatic of Rhonas": G, "Tangled Florahedron": G, "Fertile Ground": GU, "Ilysian Caryatid": GU, "Twitching Doll": GU}
FINDS = {"Nature's Lore": (FOREST, False), "Three Visits": (FOREST, False), "Farseek": (ISLAND, True),
         "Rampant Growth": (BASIC, True), "Sakura-Tribe Elder": (BASIC, True)}

# Mana of each spell: how much, and its coloured symbols. The cost of the Others is read from Scryfall's data
COSTS = {name: (int(cost[0]), cost.count(G), cost.count(U)) for cost, names in {
    "1": "Sol Ring", "1U": "Brainstorm / Opt / Ponder / Preordain", "2GU": "Growth Spiral / Planar Genesis",
    "2G": "Explore / Fanatic of Rhonas / Farseek / Fertile Ground / Ilysian Caryatid / Lotus Cobra / Nature's Lore / "
          "Rampant Growth / Sakura-Tribe Elder / Tangled Florahedron / Three Visits / Twitching Doll",
    "3G": "Scute Swarm", "4G": "Esika's Chariot", "4U": "Irenicus's Vile Duplication",
    "4GG": "Biowaste Blob / Garruk Wildspeaker", "4GU": "Applied Geometry", "4UU": "Rite of Replication",
    "5G": "Tendershoot Dryad", "5U": "Quantum Misalignment / Sicarian Infiltrator",
    "5GG": "Deep Forest Hermit / Nissa, Ascended Animist / Vivien, Monsters' Advocate", "5GU": "Octomancer",
    "5UU": "Access Denied / Spell Swindle", "5GGGG": "Invoke the Ancients", "7GGG": "Hornet Queen",
    }.items() for name in names.split(" / ")}
COMMANDER = (4, 1, 1)
# X spells: how many X there are in the cost, and its green and blue symbols
X_SPELLS = {"Awaken the Woods": (1, 2, 0), "Multiple Choice": (1, 0, 1), "Sylvan Offering": (1, 1, 0), "Pest Infestation": (2, 1, 0)}


def printed_cost(card):
    symbols = re.findall(r"{(.+?)}", card.get("mana_cost") or card["card_faces"][0]["mana_cost"])
    assert "X" not in symbols, card["name"]
    total = sum(int(s) if s.isdigit() else 1 for s in symbols)
    return 3 if card["name"] == "Three Steps Ahead" else total, symbols.count(G), symbols.count(U)


class Mana:
    """The mana of a turn: every set of sources that may be left untapped, whatever each one paid for. A source is the
    colours that it makes, and a Flooded Grove waits apart until it is used. In `at_once` it never waits, as in the simulator."""

    def __init__(self, sources, groves=0):
        self.left = self.at_once = {((), 0)}
        self.add(sources, groves)

    def add(self, sources, groves=0):
        self.left, self.at_once = ({(tuple(sorted(old + tuple(sources))), n + groves) for old, n in ways}
                                   for ways in (self.left, self.at_once))
        for _ in range(groves):
            self.at_once = {new for state in self.at_once for new in self.use_grove(*state)}

    def pay(self, cost):
        """Whether it can be paid. If not, everything stays as it was."""
        left = self.after(cost)
        if left:
            self.left, self.at_once = left, {(rest, 0) for sources, _ in self.at_once for rest in self.tap(sources, *cost)}
        return bool(left)

    def after(self, cost):
        """Everything that may be left after paying. Empty, if there is no way of paying."""
        out, seen, waiting = set(), set(self.left), list(self.left)
        while waiting:
            sources, groves = waiting.pop()
            out |= {(rest, groves) for rest in self.tap(sources, *cost)}
            new = set(self.use_grove(sources, groves)) - seen if groves else set()
            seen |= new
            waiting += new
        return out

    @staticmethod
    def use_grove(sources, groves):
        """Alone, it makes one colourless mana. With a coloured one, two mana of any colours."""
        for colours in {""} | set(sources):
            new = list(sources) + ([GU, GU] if colours else [""])
            if colours:
                new.remove(colours)
            yield tuple(sorted(new)), groves - 1

    @staticmethod
    def tap(sources, total, green, blue):
        left = {sources} if len(sources) >= total else set()
        for symbol in G * green + U * blue + " " * (total - green - blue):
            left = {s[:i] + s[i + 1:] for s in left for i, colours in enumerate(s) if symbol == " " or symbol in colours}
        return left


def most_blue(untapped, ways):
    """Is what the simulator leaves untapped, by colours, one of the `ways`, and is there none with more sources of blue?"""
    def blue(sources):
        return sum(U in colours for colours in sources)
    ways = [sources for sources, _ in ways]
    mine = tuple(sorted(colours for colours, n in zip(("", G, U, GU), untapped, strict=True) for _ in range(n)))
    return mine in ways and blue(mine) == max(map(blue, ways))


# --- 1. Payments ----------------------------------------------------------------------------
def payments(seed, seconds=35):
    rng, end = random.Random(seed), time.time() + seconds
    paid = tried = 0
    while time.time() < end:
        kinds = ["", G, U, GU]
        sources = [k for k in kinds for _ in range(rng.choice([0, 0, 1, 1, 2, 3]))]
        pool, reference = mana.Pool(0, 0, 0, 0, 0), Mana(sources)
        for k in sources:
            pool = mana.add(pool, mana.bits(k), 1)
        for _ in range(rng.randint(1, 5)):
            if rng.random() < 0.25:                    # another source, in the middle of the turn
                k = rng.choice(kinds)
                pool = mana.add(pool, mana.bits(k), 1)
                reference.add([k])
                continue
            green, blue = rng.choice([0, 0, 1, 1, 2, 3]), rng.choice([0, 0, 1, 1, 2])
            cost = green + blue + rng.choice([0, 0, 1, 2, 3]), green, blue
            before, rest = reference.left, mana.pay(pool, *cost)
            possible = reference.pay(cost)
            tried += 1
            if (rest.free >= 0) != possible:
                raise SystemExit(f"{cost} from {before}: the simulator says {rest}")
            if possible:
                paid += 1
                pool = rest
                if not most_blue(mana.untapped(pool), reference.at_once):
                    raise SystemExit(f"{cost} from {before}: the simulator leaves {mana.untapped(pool)}")
    return f"payments: {tried:,} tried, {paid:,} possible. The simulator accepts exactly those, and leaves as much blue as can be"


# --- 2. Games -------------------------------------------------------------------------------
class Referee:
    """Repeats a game from the log of the simulator. Each entry of the log is one of the methods below."""

    def __init__(self, names, types, costs):
        self.names, self.types, self.costs = names, types, costs
        self.count = dict.fromkeys(("games", "lands", "tapped", "payments", "illegal", "missed", "for 4", "for 4, late",
                                    "not shown"), 0)

    def wrong(self, *what, kind="illegal"):
        self.count[kind] += 1
        if kind == "illegal" and self.count[kind] < 6:
            print("ILLEGAL: game", self.count["games"], "turn", self.turn, *what, flush=True)

    def check(self, condition, *what):
        if not condition:
            self.wrong(*what)

    def play(self, log, result):
        self.count["games"] += 1
        self.turn, self.commander, self.first_bomb, self.bombs6, self.useful4 = 0, 99, 99, 0, None
        self.board, self.ramp, self.cobras, self.mana = [], [], 0, None
        self.looking = self.top = None                 # what a ramp piece that has just been cast looks for, or at
        for name, *data in log + [("next_turn",)]:
            getattr(self, name)(*data)
        seen = self.commander, self.first_bomb, self.bombs6, self.useful4
        said = tuple(result[k] for k in (sim.COMMANDER, sim.DONE, sim.BOMBS6, sim.USEFUL4))
        self.check(seen == said, "the simulator says", said, "and the referee", seen)

    def start(self, hand, library, orchard, eight_lands):
        self.hand, self.library, self.orchard, self.eight_lands = hand, library, orchard, eight_lands

    # --- The board
    def yavimaya(self):
        return any(land["name"].startswith("Yavimaya, ") for land in self.board)

    def makes(self, colours):
        """What a land that says so makes now. Yavimaya turns all of them into Forests too."""
        if colours == "verge":
            colours = GU if self.yavimaya() or any(land["name"] in TYPED for land in self.board) else U
        colours = self.orchard if colours == "orchard" else colours
        return (GU if U in colours else G) if self.yavimaya() else colours

    def untapped(self):
        """Sources of the turn, and how many Flooded Groves."""
        lands = [land["makes"] for land in self.board if land["ready"]]
        sources = [self.makes(colours) for colours in lands if colours != "grove"]
        return sources + [r["makes"] for r in self.ramp if r["ready"]] + [GU] * self.cobra_mana, lands.count("grove")

    def mana_left(self):
        return max(len(sources) + groves for sources, groves in self.mana.left)

    def cost(self, c):
        """What a card costs now. An X spell costs 5 in all, but if there are 4 mana and no more, it costs 4. The two X of Pest
        Infestation cannot make 4."""
        if self.names[c] not in X_SPELLS:
            return self.costs[c]
        many, green, blue = X_SPELLS[self.names[c]]
        totals = [green + blue + many * x for x in range(1, 6)]
        four = self.mana_left() == 4 and 4 in totals
        return 4 if four else max(t for t in totals if t <= 5), green, blue

    def spells_of_one(self):
        """The draw spells of one mana, and Sol Ring."""
        return [c for c in self.hand if self.types[c] in (R, D) and self.costs[c][0] == 1]

    def shows_a_card(self, hand):
        """Vineglimmer Snarl shows a Forest or an Island of the hand, but not on turn 1 if there is no spell of one mana."""
        return (self.turn > 1 or self.spells_of_one()) and TYPED & {self.names[c] for c in hand}

    def enters_tapped(self, name, hand):
        others = [land["name"] for land in self.board]
        return (name in ALWAYS_TAPPED
                or name == "Dreamroot Cascade" and len(others) < 2
                or name == "Botanical Sanctum" and len(others) > 2
                or name == "Sodden Verdure" and sum(other in BASIC for other in others) < 2
                or name == "Hinterland Harbor" and not self.yavimaya() and not TYPED & set(others)
                or name == "Vineglimmer Snarl" and not self.shows_a_card(hand)
                or name == "Turbulent Wilderness" and (self.turn < 3 or self.turn == 3 and not self.eight_lands))

    # --- The turn
    def next_turn(self):
        if self.turn:
            for c in self.hand:                        # what the plan wants to cast, and could still be paid
                kind = self.types[c]
                wanted = kind in (R, RAMP_LAND, D) or self.commander <= self.turn and (kind == B or kind == O and self.turn > 4)
                if wanted and self.mana.after(self.cost(c)):
                    self.wrong(kind="missed")
            if self.commander == 99 and self.mana.after(COMMANDER):
                self.wrong("the commander could be cast with", self.mana.left)
            if self.turn == 4:
                self.useful4 = sum(self.types[c] in (O, B, D, FREE_DRAW) for c in self.hand)
        self.turn += 1
        if self.turn <= sim.HORIZON:
            self.hand, self.library = self.hand + self.library[:1], self.library[1:]
            for source in self.board + self.ramp:
                source["ready"] = True
            self.cobra_mana, self.spent = 0, False
            self.mana = Mana(*self.untapped())

    def draw(self, hand, library):
        """A draw spell. What it does with the library is checked in tests/4.3_one_mana_draw/check.py."""
        self.hand, self.library = hand, library

    def shuffle(self, library):
        self.check(sorted(library) == sorted(self.library), "the shuffled library has other cards")
        self.library = library

    def florahedron(self):
        c = next(c for c in self.hand if self.types[c] == RAMP_LAND)
        self.hand = [k for k in self.hand if k != c]
        self.board.append({"name": self.names[c], "makes": G, "ready": False})

    def pay(self, cost, untapped, what):
        self.count["payments"] += 1
        self.check(self.mana.pay(cost), what, cost, "cannot be paid with", self.mana.left)
        self.spent = True
        self.check(sum(untapped) == self.mana_left(), what, "leaves", untapped, "and not", self.mana_left(), "mana")
        self.check(most_blue(untapped, self.mana.at_once), what, "leaves", untapped, "and it could be", self.mana.at_once)

    def cast_commander(self, untapped):
        self.check(self.commander == 99, "the commander is already in play")
        self.pay(COMMANDER, untapped, "the commander")
        self.commander = self.turn

    def cast(self, c, untapped):
        self.check(c in self.hand, self.names[c], "is not in hand")
        cost = self.cost(c)
        if self.types[c] == B:                         # the most expensive one goes first. For 4 mana, an X spell goes last
            for k in self.hand:
                before = self.cost(k)[0] > cost[0] or cost[0] == 4 == self.cost(k)[0] and self.names[c] in X_SPELLS and (
                    self.names[k] not in X_SPELLS) if self.types[k] == B else False
                self.check(not before or not self.mana.after(self.cost(k)), self.names[k], "goes before", self.names[c])
            if self.names[c] in X_SPELLS and cost[0] == 4:
                self.count["for 4"] += 1
                self.count["for 4, late"] += self.turn > 4
        self.pay(cost, untapped, self.names[c])
        if self.types[c] == B:
            self.check(self.commander <= self.turn, "a Bomb before the commander")
            self.first_bomb = min(self.first_bomb, self.turn)
            self.bombs6 += self.turn <= 6
        if self.types[c] != D:                         # a draw spell leaves the hand when it is resolved
            self.hand = [k for k in self.hand if k != c]

    def ramp_piece(self, c, hand, library, lands):
        name = self.names[c]
        if name in FINDS:
            self.looking = FINDS[name]
        elif name in CREATURES:
            self.ramp.append({"makes": CREATURES[name], "ready": False})
        elif name == "Sol Ring":
            self.ramp += [{"makes": "", "ready": True}, {"makes": "", "ready": True}]
            self.mana.add(["", ""])
        elif name == "Lotus Cobra":
            self.cobras += 1
        elif name == "Planar Genesis":
            self.check(len(self.library) - len(library) == 4, "Planar Genesis looks at four cards")
            self.top = self.library[:4]
            self.check(lands or not any(self.types[k] == L for k in self.top), "Planar Genesis does not see a land")
            self.top = self.top if lands else None
        else:
            self.check(name in ("Explore", "Growth Spiral"), "unknown ramp piece", name)
        self.hand, self.library = hand, library

    def land(self, options, colour, tapped, hand, library, total):
        """A land enters: from the hand, or from the library with a ramp piece or with Misty Rainforest."""
        left_hand, found = list(self.hand), list(self.library)
        for c in hand:
            left_hand.remove(c)
        for c in library:
            found.remove(c)
        looking, top, falls = self.looking, self.top, 1
        self.looking = self.top = None
        if top is not None:
            c = found[0] if found else next(c for c in options if c in top)
            fetch = any(self.names[k] == "Misty Rainforest" for k in top)
            self.check(not found or fetch and self.names[c] in TYPED, "Planar Genesis cannot find", self.names[c])
        elif found:
            c = found[0]
            if looking is None:
                self.check([self.names[k] for k in left_hand] == ["Misty Rainforest"], "nothing looks for", self.names[c])
                falls = 2
            wanted = TYPED if looking is None else looking[0]
            self.check(len(found) == 1 and self.names[c] in wanted, self.names[c], "is not one of", wanted)
        else:
            self.check(len(left_hand) == 1, "one land leaves the hand, and not", left_hand)
            c = left_hand[0]
        name = self.names[c]
        self.check(name in LANDS, name, "is not a land")
        should = top is not None or looking is not None and looking[1] or self.enters_tapped(name, hand)
        self.check(tapped == should, name, "enters tapped:", tapped, "with", [land["name"] for land in self.board])
        self.count["not shown"] += name == "Vineglimmer Snarl" and tapped and bool(TYPED & {self.names[k] for k in hand})
        makes = (G if colour == mana.GREEN else U) if LANDS[name] == "pathway" else LANDS[name]
        self.board.append({"name": name, "makes": makes, "ready": not tapped})
        self.cobra_mana += self.cobras * falls
        if not self.spent:                             # nothing is tapped yet: the board as it is now
            self.mana = Mana(*self.untapped())
        else:                                          # the lands that were there are already counted
            self.mana.add([GU] * self.cobras * falls)
            if not tapped:
                self.mana.add([], 1) if makes == "grove" else self.mana.add([self.makes(makes)])
        self.hand, self.library = hand, library
        self.count["lands"] += 1
        self.count["tapped"] += tapped
        self.check(total == self.mana_left(), "the simulator counts", total, "mana, and there are", self.mana_left())

    def first_land(self, options, chosen):
        """The land of turn 1. `options` has what each one lets the player cast in three turns. Between two that let the same, and
        with nothing of one mana to cast: a land that always enters tapped, then Vineglimmer Snarl, then one that enters untapped.
        The ones that enter tapped because of what is in play are not in that order."""
        snarl, (mine, worth) = "Vineglimmer Snarl", options[chosen]
        order = {name: 0 if name in ALWAYS_TAPPED else 1 if name == snarl else 2 for name, _ in options
                 if name in ALWAYS_TAPPED or name == snarl or not self.enters_tapped(name, self.hand)}
        if mine in order and not self.spells_of_one():
            for name, value in options:
                if name in order and snarl in (name, mine):
                    self.check(value < worth - 1e-9 or order[name] >= order[mine], name, "goes before", mine)


def watch(referee):
    """The functions of the simulator leave in a log what they do, and the referee repeats it at the end of each game."""
    log, now = [], {}
    cards_of = lambda cards, start=0, stop=None: [int(c) for c in cards[start:stop]]

    def after(module, name):
        """Call the function below with the result and the arguments of `name`, each time that the simulator uses it."""
        def decorator(note):
            old = getattr(module, name)

            def new(*args):
                result = old(*args)
                note(result, *args)
                return result
            setattr(module, name, new)
        return decorator

    play, draw_spell = sim._play, sim._draw_spell

    def new_play(turns, deck, hand, size, cards, plan, priority, board, *rest):
        rivals = mana.count(board.rest, mana.RIVALS)
        orchard = "".join(c for c, bit in ((G, mana.GREEN), (U, mana.BLUE)) if rivals & bit)
        log[:] = [("start", cards_of(hand, 0, size), cards_of(deck, 7), orchard, bool(rivals & mana.EIGHT_LANDS))]
        play(turns, deck, hand, size, cards, plan, priority, board, *rest)
        *_, out = rest
        referee.play(list(log), out)

    def new_draw_spell(*args):                         # it only asks what could be paid
        n = len(log)
        result = draw_spell(*args)
        del log[n:]
        return result

    sim._play, sim._draw_spell = new_play, new_draw_spell

    @after(sim, "start_turn")
    def _(result, board):
        log.append(("next_turn",))

    @after(sim, "turn_mana")
    def _(result, board):
        if mana.count(board.rest, mana.TURN) == 1 and board.later:
            log.append(("florahedron",))

    @after(sim, "cast_free")
    def _(result, hand, size, deck, *rest):
        log.append(("draw", cards_of(hand, 0, result[0]), cards_of(deck, result[1])))

    @after(sim, "cast_spell")
    def _(result, j, hand, size, deck, *rest):
        log.append(("draw", cards_of(hand, 0, result[0]), cards_of(deck, result[1])))

    @after(sim, "shuffle_library")
    def _(result, deck, pos, state):
        log.append(("shuffle", cards_of(deck, pos)))

    @after(sim, "pay_card")
    def _(result, pool, cards, c):
        log.append(("cast", int(c), tuple(map(int, mana.untapped(result)))))

    @after(sim, "pay_commander")
    def _(result, pool, cards):
        if result.free >= 0:
            log.append(("cast_commander", tuple(map(int, mana.untapped(result)))))

    @after(sim, "cast_ramp")
    def _(result, c, hand, size, deck, *rest):
        log.append(("ramp_piece", int(c), cards_of(hand, 0, result[0]), cards_of(deck, result[1]), int(result[4])))

    @after(mana, "put_land")
    def _(result, board, pool, *land):
        now["land"] = land                             # the last one is the real one, after those of the look-ahead

    best_land, order = mana.best_land, [name for name in vars(mana) if name.endswith("_FIRST")]

    def new_best_land(n, hand, size, deck, pos, cards, board, *rest):
        best = best_land(n, hand, size, deck, pos, cards, board, *rest)
        if n > 1 and mana.count(board.rest, mana.TURN) == 1 and "values" not in now:      # again, without what breaks the ties
            values, look, kept = now.setdefault("values", []), mana.look_ahead, {name: getattr(mana, name) for name in order}
            options = rest[-1].options[:n].copy()

            def new_look(*args):
                now["depth"] = now.get("depth", 0) + 1
                value = look(*args)
                now["depth"] -= 1
                if now["depth"] == 0:
                    values.append(float(value))
                return value
            mana.look_ahead = new_look
            for name in order:
                setattr(mana, name, 0.0)
            best_land(n, hand, size, deck, pos, cards, board, *rest)
            for name, value in kept.items():
                setattr(mana, name, value)
            mana.look_ahead, rest[-1].options[:n] = look, options
            log.append(("first_land", [(referee.names[o[mana.CARD]], v) for o, v in zip(options, now.pop("values"), strict=True)], int(best)))
        return best

    mana.best_land = new_best_land

    @after(sim, "put_best_land")
    def _(result, n, hand, size, deck, pos, cards, board, pool, untouched, commander, state, memory):
        card, colour, tapped = now["land"]
        same = [int(o[mana.CARD]) for o in memory.options[:n] if (memory.facts[o[mana.CARD]], o[mana.COLOUR]) == (card, colour)]
        log.append(("land", same, int(colour), bool(tapped), cards_of(hand, 0, result[0]), cards_of(deck, result[1]),
                    int(mana.total(result[3]))))


def digest(games):
    return hashlib.sha256(games.tobytes()).hexdigest()


def play_games(name, n, seed):
    """The games of a deck with the referee: a line with the result, and their digest."""
    np.seterr(over="ignore")                           # the random numbers overflow on purpose
    cut, add = DECKS[name]
    deck, info = sim.real_deck(cut, add, real_costs=True)
    cards = load_deck()[0]
    known, names = load_candidates() | {c["name"]: c for c in cards}, [c["name"] for c in cards] + add
    costs = {c: COSTS[k] if k in COSTS else printed_cost(known[k]) for c, k in enumerate(names)
             if info.types[c] not in (L, FREE_DRAW) and k not in X_SPELLS}
    referee = Referee(names, info.types, costs)
    watch(referee)
    games = sim.simulate((deck, info), RULE, n_sim=n, seed=seed)
    count = referee.count
    assert count["games"] == n
    return (f"{name}: {n:,} games, {count['lands']:,} lands ({count['tapped']:,} tapped) and {count['payments']:,} payments. "
            f"X spells for 4 mana: {count['for 4']}, {count['for 4, late']} of them after turn 4. "
            f"Snarls that show no card: {count['not shown']}. "
            f"Illegal plays: {count['illegal']}. Spells that could still be cast: {count['missed']}", digest(games), count)


if __name__ == "__main__":
    numbers = [int(a) for a in sys.argv[1:] if a.isdigit()]
    n, seed = numbers + [1500, 1][len(numbers):]
    if COMPILED:                                       # what the compiled simulator gives, for the program below
        for cut, add in DECKS.values():
            print(digest(sim.simulate(sim.real_deck(cut, add, real_costs=True), RULE, n_sim=n, seed=seed)))
        sys.exit()
    with ProcessPoolExecutor(5) as pool:
        compiled = subprocess.Popen([sys.executable, __file__, "compiled", str(n), str(seed)], stdout=subprocess.PIPE, text=True,
                                    env={**os.environ, "NUMBA_DISABLE_JIT": "0"})
        first = pool.submit(payments, seed)
        results = [f.result() for f in [pool.submit(play_games, name, n, seed) for name in DECKS]]
        print(first.result())
    for line, _digest, count in results:
        print(line)
    same = compiled.communicate()[0].split() == [r[1] for r in results]
    print("The compiled simulator gives", "the same games" if same else "OTHER GAMES")
    # Flooded Grove is used at once, so now and then a cheap spell more could be cast
    sys.exit(not same or any(count["illegal"] or count["missed"] > n / 500 for _line, _digest, count in results))

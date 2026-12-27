"""Is every draw card of the ranking resolved as its text says, and does the player take the best option?

    python tests/test_draw_ranking/check.py

A minute and a half. The simulator runs without being compiled.

1. Each card alone. Each time that it is cast, this program rebuilds from the text of the card all the results that it
   allows, and gives a value to each one with a game of its own, that goes through whole sequences of draws. The result of
   the simulator has to be one of them, and one of the best.
2. Several cards in hand. The one that is cast has to be the best one that can be paid, by the values of results.csv.
   Gitaxian Probe has to wait for turn 2 in the games in which another one is cast on turn 1, and in no other: they are
   the same ones as with a card that does nothing in its place.
"""
import csv
import os
import sys
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from itertools import permutations, product
from pathlib import Path

os.environ["NUMBA_DISABLE_JIT"] = "1"
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
from lib import mana, optimization as sim
from lib.cards import load_candidates, load_deck
from lib.optimization import real_deck, rule_policy, simulate

np.seterr(over="ignore")                              # the random numbers overflow on purpose
sim.HORIZON = 5
RULE = rule_policy({"L": 2, "R": 1}, 5)
FIVE = ["Gitaxian Probe", "Preordain", "Opt", "Ponder", "Brainstorm"]
DECK = {c["name"]: c for c in load_deck()[0]}
SEARCHES = {"Farseek", "Nature's Lore", "Three Visits", "Rampant Growth", "Sakura-Tribe Elder"}
X_SPELLS = {"Awaken the Woods", "Multiple Choice", "Sylvan Offering"}       # 5 mana, but 4 are enough on turn 4
with open(Path(__file__).parent / "results.csv", newline="") as f:          # points of plan success if it is cast on turn 1
    WORTH = {r["card"]: (float(r["plan success, if cast"]), float(r["error of plan success, if cast"]))
             for r in csv.DictReader(f) if r["part"] == "1"}
SEVERAL = [FIVE, ["Gitaxian Probe", "Preordain", "Serum Visions", "Ponder", "Portent"],
           ["Gitaxian Probe", "Mishra's Bauble", "Abundant Harvest", "Commune with Nature", "Brainstorm"]]

# What each card does, written by hand from its text: how many cards it sees, and what it may take
SCRY = {"Opt": 1, "Preordain": 2, "Consider": 1}
TAKES = {"Sleight of Hand": (2, None), "Adventurous Impulse": (3, "Creature Land"),
         "Commune with Beavers": (3, "Artifact Creature Land"),
         "Commune with Dinosaurs": (5, "Dinosaur Land"), "Commune with Spirits": (4, "Enchantment Land"),
         "Commune with Nature": (5, "Creature"), "Oath of Nissa": (3, "Creature Land Planeswalker"),
         "Ancient Stirrings": (5, "colourless"), "Seed of Hope": (2, "Creature Land Planeswalker Artifact Enchantment")}
PLAIN = {"Conjurer's Bauble", "Reach Through Mists", "Insist", "Abundant Growth", "Arcum's Astrolabe"}
NEXT_TURN = {"Chromatic Star"}
FREE = ["Gitaxian Probe", "Mishra's Bauble", "Urza's Bauble"]
CARDS = [*SCRY, *TAKES, *PLAIN, *NEXT_TURN, "Ponder", "Portent", "Brainstorm", "Careful Study", "Serum Visions", "Elven Farsight",
         "Abundant Harvest"]


def group(card, cost):
    """What a card is for the plan."""
    line, name = card["type_line"].split(" // ")[0], card["name"]
    if "Land" in line:
        makes = card["mana"].get("makes", "") + (card["mana"].get("finds", "").replace("basic", "GU"))
        return "land" + "G" * ("G" in makes or name == "Willowrush Verge") + "U" * ("U" in makes)
    if name == "Sol Ring":
        return "sol"
    if "Ramp" in card.get("tags", ()):
        return "search" if name in SEARCHES else "ramp"
    if name in X_SPELLS:
        return "bombX"
    if card.get("category") == "Bomb" and cost <= 5:
        return "bomb4" if cost <= 4 else "bomb5"
    return "nothing"


def play(start, owed, draws, known, goal):
    """What a sequence of draws is worth, or None and how many cards were drawn, if the library is shuffled while some of
    its `known` cards are still there. `owed` are the cards to draw now, and at the start of the next turn."""
    turn, base, now, drop, commander, colours, hand = start
    hand, colours = Counter(hand), set(colours)
    now_draws, late = owed
    for k in draws[:now_draws]:
        hand[k] += 1
    i, extra = now_draws, late
    while True:
        lands = [k for k in hand if k.startswith("land") and hand[k] > 0]
        if drop and lands:
            land = min(lands, key=lambda k: (-len(set(k[4:]) - colours), len(k), k != "landG"))
            hand[land] -= 1
            colours |= set(land[4:])
            base, now = base + 1, now + 1
        while True:
            if hand["sol"] and now >= 1:
                hand["sol"] -= 1
                now, base = now + 1, base + 2
            if not commander and colours >= {"G", "U"} and now >= 4:
                commander, now = True, now - 4
            if commander and (hand["bomb4"] and now >= 4 or hand["bomb5"] and now >= 5 or hand["bombX"] and now >= (4 if turn == 4 else 5)):
                left = hand["bomb4"] + hand["bombX"] + hand["bomb5"] + hand["nothing"] - 1
                return 1 + 1e-6 * (left >= 3) if turn <= goal else 0.3
            if not (hand["ramp"] or hand["search"]) or "G" not in colours or now < 2:
                break
            if hand["search"]:
                hand["search"] -= 1
                if i < known:
                    return None, i
            else:
                hand["ramp"] -= 1
            now, base = now - 2, base + 1
        if turn > goal:
            return 0.0
        turn, now, drop = turn + 1, base, True
        for _ in range(1 + extra):
            hand[draws[i]] += 1
            i += 1
        extra = 0


def shares(kinds):
    """Share of each kind. In the unknown part of the library, Sol Ring and the ramp that searches are plain ramp."""
    count = Counter("ramp" if k in ("sol", "search") else k for k in kinds)
    return {k: n / len(kinds) for k, n in count.items()}


def value(start, owed, top, share, goal):
    """The mean, when the next cards are `top` and the others come at random, each kind with its `share`."""
    n, mean = goal + 1 - start[0] + sum(owed), 0.0
    top = list(top)[:n]
    # lands that only differ in colours that are already there are one kind
    have = set(start[5]) | {c for k, m in start[6].items() if k.startswith("land") and m > 0 for c in k[4:]}
    merged = Counter()
    for k, p in share.items():
        merged["land" + "".join(c for c in k[4:] if c not in have) if k.startswith("land") else k] += p
    for rest in product(merged, repeat=n - len(top)):
        worth = play(start, owed, top + list(rest), len(top), goal)
        if isinstance(worth, tuple):
            return value(start, owed, top[:worth[1]], share, goal)
        for k in rest:
            worth *= merged[k]
        mean += worth
    return mean


def results(name, before, library, known, get, start, share, goal):
    """Every result that the text allows, with its value: {(new hand, first cards of the library, how many of the library
    are gone, whether it is shuffled): value}. The cards are the ids of the simulator."""
    kinds = lambda cs: [get(c)[0] for c in cs]
    found = {}
    hand = lambda cs: tuple(sorted(cs))

    def add(cards, top, gone, owed=(0, 0)):
        found[hand(cards), tuple(top), gone] = (cards, kinds(list(top) + library[gone:known]), owed, share)

    if name in SCRY:
        n = SCRY[name]
        for k in range(n + 1):
            for top in permutations(library[:n], k):
                seq = list(top) + library[n:]
                found[hand(before + seq[:1]), tuple(seq[1:max(len(top), 1)]), n + (k == 0)] = (
                    before, kinds(list(top) + library[n:max(known, n)]), (1, 0), share)
    elif name == "Serum Visions":
        for k in range(3):
            for top in permutations(library[1:3], k):
                add(before + library[:1], top, 3)
    elif name == "Elven Farsight":
        for k in range(4):
            for top in permutations(library[:3], k):
                seq = list(top) + library[3:]
                draws = "Creature" in get(seq[0])[1]
                cards = before + seq[:1] if draws else before
                rest = tuple(top[draws:]) if top else ()
                # without cards on top, the next one is not known when it chooses: the value is the mean of all of them
                blind = not top and known <= 3
                found[hand(cards), rest, 3 + (draws and not top)] = (
                    before, None if blind else kinds(list(top) + library[3:max(known, 3)]), (int(draws), 0), share)
    elif name in TAKES:
        n, types = TAKES[name]
        fits = [c for c in library[:n] if types is None or any(t in get(c)[1] for t in types.split())]
        for c in fits:
            add(before + [c], (), n)
        if types is not None:
            add(before, (), n)
    elif name in ("Ponder", "Portent"):
        owed = (1, 0) if name == "Ponder" else (0, 1)
        for top in permutations(library[:3]):
            found["order", top] = (before, kinds(top), owed, share)
        found["shuffle"] = (before, [], owed, shares(kinds(library)))
    elif name == "Brainstorm":
        whole = before + library[:3]
        for a, b in permutations(range(len(whole)), 2):
            add([c for i, c in enumerate(whole) if i not in (a, b)], (whole[a], whole[b]), 3)
    elif name == "Careful Study":
        whole = before + library[:2]
        for a, b in permutations(range(len(whole)), 2):
            add([c for i, c in enumerate(whole) if i not in (a, b)], (), 2)
    elif name in PLAIN:
        add(before + library[:1], (), 1)
    elif name in NEXT_TURN:
        add(before, (), 0, (0, 1))
    values, done = {}, {}
    for key, (cards, top, owed, odds) in found.items():
        same = (tuple(sorted(kinds(cards))), None if top is None else tuple(top), owed, id(odds))
        if same not in done:
            if top is None:
                creatures = Counter((k, "Creature" in line) for k, line in (get(c) for c in library[max(known, 3):]))
                done[same] = sum(m * value(start(cards), (int(drawn), 0), [k], share, goal)
                                 for (k, drawn), m in creatures.items()) / creatures.total()
            else:
                done[same] = value(start(cards), owed, top, odds, goal)
        values[key] = done[same]
    return values


def watch(name, info, cards_by_id, done, wrong, every):
    cast = sim.cast_spell
    kinds = {i: (group(c, int(info.cost[i])), c["type_line"].split(" // ")[0] + (" colourless" if not c["mana"].get("cost") and
             not c.get("colors") else "")) for i, c in enumerate(cards_by_id)}

    def new_cast(j, hand, size, deck, pos, known, cards, board, pool, played, turn, commander, *others):
        pos, known = int(pos), int(known)
        before, library = [int(c) for k, c in enumerate(hand[:size]) if k != j], [int(c) for c in deck[pos:]]
        seen, spell = max(known - pos, 0), cards_by_id[int(hand[j])]["name"]
        if spell != name:
            raise AssertionError(spell)
        there = lambda place: mana.count(board.now, place) + mana.count(board.later, place) > 0
        colours = {c for k, cs in ((1, "G"), (2, "U"), (3, "GU")) if there(k) or there(mana.RAMP + k) for c in cs}
        colours |= set("GU") if there(mana.GROVE) or there(mana.VERGE) or mana.count(board.rest, mana.FILTERS) else set()
        colours |= {"G"} if mana.count(board.rest, mana.LAND_TYPES) & mana.YAVIMAYA else set()
        colours |= set(cards_by_id[int(hand[j])]["mana"]["cost"])
        start = lambda cs: (turn, int(mana.sources(board)), int(mana.total(pool)), not played, bool(commander), colours,
                            Counter(kinds[c][0] for c in cs))
        out = cast(j, hand, size, deck, pos, known, cards, board, pool, played, turn, commander, *others)
        size2, pos2, known2, board2, _ = out
        after, rest, gone = [int(c) for c in hand[:size2]], [int(c) for c in deck[pos2:]], int(pos2) - pos
        done[name] += 1
        late = int(name in ("Portent", "Chromatic Star"))
        more = lambda place: mana.count(board2.rest, place) - mana.count(board.rest, place)
        if more(mana.OWED) != late:
            wrong.append((name, "cards for the next turn"))
        moved = mana.count(board2.now, mana.EITHER) - mana.count(board.now, mana.EITHER)
        one_colour = any(mana.count(board.now, k) for k in (0, mana.GREEN, mana.BLUE))          # a land that it can improve
        if moved != (name == "Abundant Growth" and one_colour) or more(mana.FILTERS) != (name == "Arcum's Astrolabe"):
            wrong.append((name, "mana"))
        if name == "Abundant Harvest":
            first = {land: next(i for i, c in enumerate(library) if ("Land" in kinds[c][1]) == land) for land in (True, False)}
            taken = [land for land, i in first.items()
                     if sorted(after) == sorted(before + [library[i]]) and rest == library[i + 1:]]
            if not taken:
                wrong.append((name, "is not resolved as its text says"))
            if turn == 1 and done["choices"] % every:
                return out
            goal, unknown = max(turn, 4), library[seen:]
            share = shares([kinds[c][0] for c in unknown])
            worth = {}
            for land in (True, False):
                odds = {k: p for k, p in share.items() if k.startswith("land") == land}
                worth[land] = sum(p * value((*start(before)[:6], start(before)[6] + Counter([k])), (0, 0), [], share, goal)
                                  for k, p in odds.items()) / sum(odds.values())
            done["choices"] += 1
            if taken and worth[taken[0]] < max(worth.values()) - 1e-8:
                wrong.append((name, "choice", turn, worth))
            return out
        done["choices"] += 1
        checks_value = turn > 1 or done["choices"] % every == 0
        n_seen = {**SCRY, "Serum Visions": 3, "Elven Farsight": 3, "Ponder": 3, "Portent": 3, "Brainstorm": 3, "Careful Study": 2,
                  "Chromatic Star": 0}.get(name) if name not in TAKES and name not in PLAIN else TAKES.get(name, (1,))[0]
        unknown = library[max(n_seen, seen):]
        share = shares([kinds[c][0] for c in unknown])
        goal = max(turn, 4)
        values = results(name, before, library, seen, kinds.get, start, share, goal if checks_value else 0)
        if name in ("Ponder", "Portent"):
            whole = ([after[-1]] + rest) if name == "Ponder" else rest
            fits = sorted(after[:size2 - (name == "Ponder")]) == sorted(before) and gone == int(name == "Ponder")
            mine = ("order", tuple(whole[:3])) if known2 == pos + 3 else "shuffle"
            fits &= whole[3:] == library[3:] if mine != "shuffle" else Counter(whole) == Counter(library)
            done["shuffles"] += mine == "shuffle"
        else:
            fits, mine = False, None
            for key in values:
                cards_, top, left = key
                if sorted(after) == list(cards_) and rest == list(top) + library[left:]:
                    fits, mine = True, key
        if not fits or mine not in values:
            wrong.append((name, "is not resolved as its text says", before, library[:5], after, rest[:5]))
        elif checks_value:
            done["values"] += 1
            if values[mine] < max(values.values()) - 1e-8:
                wrong.append((name, "choice", "turn", turn, values[mine], max(values.values())))
        return out

    sim.cast_spell = new_cast


def watch_turns(name, info, cards_by_id, done, wrong):
    """Do the free cards leave the hand and bring their card, now or next turn? Does each turn start with the cards that it
    has to draw, and does the mana of Chromatic Star last for one turn only?"""
    play, free, begin, count, mix = sim._play, sim.cast_free, sim.start_turn, sim.count_type, sim.shuffle_library
    pool, game, late = sim.turn_mana, {}, ("Mishra's Bauble", "Urza's Bauble", "Portent", "Chromatic Star")

    def new_play(turns, deck, *rest):
        game.update(deck=deck, turn=0, owed=0, cast=None, back=0)
        play(turns, deck, *rest)

    def new_start(board):
        game.update(turn=game["turn"] + 1, owed=int(mana.count(board.rest, mana.OWED)), fresh=True)
        return begin(board)

    def new_count(hand, size, types, code):
        if game["fresh"]:                              # the first thing after drawing
            game["fresh"] = False
            drawn, deck = [int(c) for c in hand[size - 1 - game["owed"]:size]], [int(c) for c in game["deck"]]
            together = any(deck[i:i + len(drawn)] == drawn for i in range(7, len(deck)))     # basic lands are repeated
            done["turns"] += 1
            if game["owed"] != (game["cast"] == game["turn"] - 1 and name in late) or not together:
                wrong.append((name, "cards of the turn", game["turn"], game["cast"], game["owed"]))
        return count(hand, size, types, code)

    def new_mana(board):
        """The mana of the turn, with the board after drawing and casting the free cards."""
        owed, there = (int(mana.count(board.rest, place)) for place in (mana.OWED, mana.FILTERS))
        if owed != (game["cast"] == game["turn"] and name in late):
            wrong.append((name, "cards for the next turn", game["turn"], game["cast"], owed))
        if there != (name == "Chromatic Star" and game["cast"] == game["turn"] - 1 or name == "Arcum's Astrolabe" and game["cast"] is not None):
            wrong.append((name, "filters of the turn", game["turn"], game["cast"], there))
        return pool(board)

    def new_free(hand, size, deck, pos, known, cards, board, place):
        before, library, owed = [int(c) for c in hand[:size]], [int(c) for c in deck[pos:]], mana.count(board.rest, mana.OWED)
        out = size2, pos2, known2, board2 = free(hand, size, deck, pos, known, cards, board, place)
        after = [int(c) for c in hand[:size2]]
        mine = [c for c in before if cards_by_id[c]["name"] == name] if name in FREE else []
        want = [c for c in before if c not in mine]
        if mine:
            done[name] += 1
            game["cast"] = game["turn"]
        now = name == "Gitaxian Probe" and len(mine)
        sees = name == "Mishra's Bauble" and len(mine)
        if (after != want + library[:now] or pos2 != pos + now or mana.count(board2.rest, mana.OWED) != owed + (len(mine) - now)
                or max(known2, pos2) != max(known, pos2, pos + 1 if sees else 0)):
            wrong.append((name, "free card", before, after))
        return out

    spell = sim.cast_spell

    def new_spell(*a):
        game["cast"] = game["turn"]
        out = spell(*a)
        if name == "Brainstorm" and game["turn"] == 1:
            game["back"] = int(out[1]) + 2             # up to where the two cards that it puts back are
            done["on turn 1"] += 1
        return out

    def new_library(deck, pos, state):
        done["shuffled away"] += game["back"] > pos - 1               # the land that was looked for is already out
        game["back"] = 0
        return mix(deck, pos, state)

    sim._play, sim.cast_free, sim.start_turn, sim.count_type, sim.cast_spell = new_play, new_free, new_start, new_count, new_spell
    sim.shuffle_library, sim.turn_mana = new_library, new_mana


def bring(*ids):
    """Start every game with these cards in some of the first places, to see them cast."""
    shuffle = sim.shuffle

    def new_shuffle(deck, start, stop, state):
        state = shuffle(deck, start, stop, state)
        if start == 0:
            for n, c in enumerate(ids):
                i, k = int(np.flatnonzero(deck == c)[0]), int((state >> np.uint64(8 * n)) % np.uint64(7))
                while i > 6 and deck[k] in ids:
                    k = (k + 1) % 7
                if i > 6:
                    deck[k], deck[i] = deck[i], deck[k]
        return state

    sim.shuffle = new_shuffle


def watch_order(names, done, wrong):
    """What is in hand on turn 1 in each game, and what is cast, with its turn: [(["Island", ...], [(1, "Ponder"), ...]), ...].
    Is the best draw card that can be paid always the one that is cast? Does any free card wait, except Gitaxian Probe on
    turn 1?"""
    play, free, begin, choose, spell = sim._play, sim.cast_free, sim.start_turn, sim._draw_spell, sim.cast_spell
    record, turn = [], [0]

    def new_play(turns, deck, hand, size, *rest):
        record.append(([names[c] for c in [*hand[:size], deck[7]]], []))
        turn[0] = 0
        play(turns, deck, hand, size, *rest)

    def new_start(board):
        turn[0] += 1
        return begin(board)

    def new_free(hand, size, deck, pos, *rest):
        before = Counter(names[c] for c in hand[:size])
        out = free(hand, size, deck, pos, *rest)
        after = Counter(names[c] for c in hand[:out[0]])
        cast = before + Counter(names[c] for c in deck[pos:out[1]]) - after
        record[-1][1].extend((turn[0], name) for name in cast)
        if any(name not in FREE for name in cast) or any(name in FREE and (name != "Gitaxian Probe" or turn[0] > 1) for name in after):
            wrong.append(("free cards", turn[0], cast, after))
        return out

    def new_choose(hand, size, cards, board, pool):
        j = choose(hand, size, cards, board, pool)
        able = [names[c] for c in hand[:size] if names[c] in CARDS and mana.pay_card(pool, cards, c, turn[0]).free >= 0
                and (mana.count(board.rest, mana.BASICS) or names[c] != "Arcum's Astrolabe")]
        if (j >= 0) != bool(able):
            wrong.append(("a draw card that can be paid", able, j))
        elif len(able) > 1:
            done["choices"] += 1
            (mine, error), (best, other) = WORTH[names[hand[j]]], max(WORTH[name] for name in able)
            if best - mine > 3 * (error ** 2 + other ** 2) ** 0.5:
                wrong.append(("it is not the best one", names[hand[j]], able))
        return j

    def new_spell(j, hand, *rest):
        record[-1][1].append((turn[0], names[hand[j]]))
        return spell(j, hand, *rest)

    sim._play, sim.cast_free, sim.start_turn, sim._draw_spell, sim.cast_spell = new_play, new_free, new_start, new_choose, new_spell
    return record


def order(job):
    """The same games with Gitaxian Probe, and with a card that does nothing in its place. If another draw card is cast on
    turn 1 in the second ones, in the first ones it has to be cast too, and Gitaxian Probe on turn 2. If not, on turn 1."""
    five, seconds, first = job
    x, done, wrong, probe = len(load_deck()[0]), Counter(), [], "Gitaxian Probe"
    names = [c["name"] for c in load_deck()[0]] + five
    decks = [(name, real_deck(FIVE, [name, *five[1:]], real_costs=True)) for name in (probe, "O")]
    bring(x, x + 1 + first % 4)                        # Gitaxian Probe and another one
    record = watch_order(names, done, wrong)
    end, seed = time.time() + seconds, first
    while time.time() < end:
        both = []
        for name, deck in decks:
            names[x] = name
            record.clear()
            tries = simulate(deck, RULE, 20, seed)[:, sim.MULLIGANS]
            both.append(list(zip(record, tries)))
        for ((hand, cast), tries), ((_, twin), tries2) in zip(*both, strict=True):
            if max(tries, tries2) > 1 or probe not in hand:  # with cards at the bottom, the two hands may be different
                continue
            done["games"] += 1
            on_turn_1 = lambda casts: [name for turn, name in casts if turn == 1 and name not in FREE]
            waits = bool(on_turn_1(twin))
            done["waits"] += waits
            done["two or more"] += any(name in CARDS for name in hand)
            if [turn for turn, name in cast if name == probe] != [1 + waits] or waits and on_turn_1(cast) != on_turn_1(twin):
                wrong.append((probe, "should wait" if waits else "should not wait", cast, twin))
        seed += 1000
    return five, done, wrong


def games(job):
    name, seconds, every = job
    deck = real_deck(FIVE, [name, "O", "O", "O", "O"], real_costs=True)
    names = load_deck()[0]
    names = names + [DECK.get(name) or load_candidates()[name]] + [sim._generic("O")] * 4
    done, wrong, end, seed = Counter(), [], time.time() + seconds, 0
    bring(len(load_deck()[0]))
    if name not in FREE:
        watch(name, deck[1], names, done, wrong, every)
    watch_turns(name, deck[1], names, done, wrong)
    while time.time() < end:
        simulate(deck, RULE, 20, seed)
        seed += 1
        done["games"] += 20
    return name, done, wrong


def filters():
    """Can the mana of a turn, with the filters of Arcum's Astrolabe and Chromatic Star, pay for the same spells as when
    every way of using them is tried? Returns how many cases there are, and the wrong ones."""
    def payable(free, green, blue, both, n, cost, g, u):
        if n > 0:
            ways = [(free - 1, green, blue, both + 1)] * (free > 0) + [(free, green - 1, blue, both + 1)] * (green > 0)
            ways += [(free, green, blue - 1, both + 1)] * (blue > 0)
            if any(payable(*way, n - 1, cost, g, u) for way in ways):
                return True
        return free + green + blue + both >= cost and max(g - green, 0) + max(u - blue, 0) <= both

    cases, wrong = 0, []
    for free, green, blue, both, n in product(range(3), range(4), range(4), range(3), range(3)):
        lands = sum(many * mana.unit(makes) for makes, many in enumerate((free, green, blue, both)))
        pool = mana.turn_mana(mana.Board(lands, 0, n * mana.unit(mana.FILTERS)))
        for cost in range(1, 6):
            for g, u in product(range(3), range(3)):
                if g + u <= cost:
                    cases += 1
                    if (mana.pay(pool, cost, g, u).free >= 0) != payable(free, green, blue, both, n, cost, g, u):
                        wrong.append((free, green, blue, both, n, cost, g, u))
    return cases, wrong


if __name__ == "__main__":
    workers, only = int(sys.argv[1]) if len(sys.argv) > 1 else 8, sys.argv[2:]           # check.py 8 Ponder, or check.py 8 order
    cases, wrong = filters()
    print(f"Mana with filters: {cases} cases, {len(wrong)} wrong", *wrong[:3])
    bad = len(wrong)
    jobs = [(c, 5 if c in FREE else 45 * workers / len(CARDS), 6) for c in FREE + CARDS if not only or c in only]
    with ProcessPoolExecutor(workers, max_tasks_per_child=1) as pool:      # each job changes the simulator to watch it
        for name, done, wrong in pool.map(games, jobs):
            valued = done["values"] + (done["choices"] if name == "Abundant Harvest" else 0)
            print(f"{name:24} {done['games']:5} games, {done['turns']:5} turns, {done[name]:4} casts,"
                  f" {valued:4} choices valued, {len(wrong)} wrong", *map(str, wrong[:2]), sep="\n     " if wrong else "", flush=True)
            if name == "Brainstorm":
                print(f"     Of {done['on turn 1']} cast on turn 1, in {100 * done['shuffled away'] / done['on turn 1']:.0f}% a ramp spell"
                      " shuffles away a card that it had put back")
            bad += len(wrong)
        total = {}
        for five, done, wrong in pool.map(order, [(five, 20, k) for k in range(4) for five in SEVERAL if not only or "order" in only]):
            there, faults = total.setdefault(", ".join(five), (Counter(), []))
            there.update(done)
            faults += wrong
        for five, (done, wrong) in total.items():
            print(f"{five}:\n     {done['games']} games with Gitaxian Probe on turn 1, {done['two or more']} of them with another draw card."
                  f" It waits for turn 2 in {done['waits']}.\n     {done['choices']} choices between draw cards, {len(wrong)} wrong",
                  *map(str, wrong[:3]), sep="\n     " if wrong else "", flush=True)
            bad += len(wrong)
    print("Wrong:", bad)
    sys.exit(bad > 0)

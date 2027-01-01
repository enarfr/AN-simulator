"""How many of the 20 basic lands of revision 2 should be Forests, and how many Islands?

    python tests/8.3_basic_lands/run.py                  # all the parts
    python tests/8.3_basic_lands/run.py check splits     # only some of them: the rows of the others stay in the table

It writes results.csv here, after each part, and hands.csv. The deck is revision 2 with the change that the owner made on 31 December 2026, Overlord of the
Hauntwoods in the place of an Island: 38 lands, and 20 of them are basics, 11 Forests and 9 Islands. What has changed in the list after this test is
not in it. Only the basics change. Each version has
one Forest more, and one Island fewer, than the one before, in the same place of the deck, and all of them play the same games, those of
tests/8.1_deck_changes. The parts:

    check       the version that is chosen is the list of data/revision-2.txt without what has changed after this test, each one has the lands
                that it says, and the spells cost what is printed on them
    splits      every way of splitting the 20 basics
    again       the ones near the best, with other shuffles
    limit       the best one and the basics that there were, with many more shuffles: are they closer than TIE points?
    green       the ones near the best, and others with fewer Forests, if the hands of 7 cards also need a land that makes green
    hands       how many hands of 7 cards have to go back for that rule: hands.csv
    ceiling     the basics that there were, if any mana paid for any colour: what colours still cost
    choice      the one that the owner's rule chooses, from the table. It plays no game

The owner decides with plan success. If two versions are closer than TIE points, the one that can pay more often for a counterspell is better.
"""
import csv
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from numba import njit, prange

HERE, ROOT = Path(__file__).resolve().parent, Path(__file__).resolve().parents[2]
sys.path[:0] = [str(HERE.parent / "8.1_deck_changes"), str(HERE.parent / "5.1_ramp_ranking"), str(ROOT)]
import pieces
from lib import mana as m
from lib.cards import coloured_cost, load_candidates, load_commander, load_deck, printed_cost, read_decklist
from lib.mana import GOLDEN, bits
from lib.optimization import B, D, FREE_DRAW, HAND_INDEX, L, O, R, RAMP_LAND, _mix, _open, bomb_cost
from pieces import BLUE5, BOMBS4, BOMBS6, COMMANDER, DONE, HAND, LANDS4, SIMULATOR, USEFUL4
from run import FINAL, N, NEW_RULE, SEED, SINCE, deck_with, rates

BEFORE = [*FINAL.items(), SINCE[0]]                      # revision 2 before this test: what leaves today's deck, and what comes in
LANDS, BASICS, NOW, CHOSEN = 38, 20, 11, 12              # all the lands, the basic ones, and the Forests among them before and after this test
TIE, NEAR = 0.2, 0.4                                     # points of plan success: a tie, and what is played again
OTHER_SEEDS, MANY_SEEDS = (2028, 2029, 2030), range(2031, 2043)
FEWER = (8, 9, 10)                                       # Forests: with a land that makes green in hand, the deck can do with fewer
# The counterspells of the deck, and the blue mana of each one. On turn 5 there is always enough mana for the rest of their cost
COUNTERSPELLS = {"An Offer You Can't Refuse": 1, "Mana Leak": 1, "Negate": 1, "Counterspell": 2, "Three Steps Ahead": 2}

COLUMNS = ("part", "seed", "forests", "islands", "plan success", "with cards left", "commander on turn 3", "plan by turn 5",
           "second Bomb by turn 6", "fails: no commander on turn 3", "fails: no Bomb", "fails: no mana for the Bomb",
           "3 or more spare lands on turn 4", "cards in the opening hand", "one blue mana on turn 5", "two blue mana on turn 5",
           "counterspells that can be paid on turn 5", "plan against today's basics", "error of that difference")
rows = []


def changes(forests):
    """What leaves today's deck, and what comes in, for revision 2 with that number of Forests."""
    more = forests - NOW
    return BEFORE + [("Island", "Forest")] * more + [("Forest", "Island")] * -more


def without_colours(deck):
    """The same deck, but any mana pays for anything, as in lib.mana.mana_table without `colours`."""
    base, opening, cards, *rest = deck
    changed = []
    for info in (opening, cards):
        table = info.mana.copy()
        table[:, [m.NEEDS_GREEN, m.NEEDS_BLUE, m.NEEDS_BASIC]], table[:, [m.MAKES, m.OFFERS]] = 0, m.EITHER
        table[(info.types == L) & (table[:, m.RULE] != m.SEARCH), m.RULE], table[:, m.KIND] = m.PLAIN, 0
        for group in (info.types == L, np.isin(info.types, (R, RAMP_LAND))):         # lands that made different colours are now equal
            table[group, m.KIND] = np.unique(np.column_stack([table, info.cost, info.gives])[group], axis=0, return_inverse=True)[1].ravel()
        changed.append(info._replace(mana=table, commander=np.zeros(2, dtype=np.int64)))
    return base, *changed, *rest


def play(forests, seed=SEED, need="", colours=True):
    deck = deck_with(changes(forests))
    return pieces._games(N, *(deck if colours else without_colours(deck)), *NEW_RULE, seed, SIMULATOR, bits(need))


def test(part, forests, today, seed=SEED, **how):
    """One row of the table. `today` has the plan of each game with today's basics, or None if this is that version."""
    g = play(forests, seed, **how)
    plan, blue = g[:, DONE] <= 4, g[:, BLUE5]
    values = rates(*(g[:, c] for c in (DONE, COMMANDER, USEFUL4, BOMBS6, LANDS4, BOMBS4, HAND)))
    values += [100 * float(np.mean(blue >= 1)), 100 * float(np.mean(blue >= 2)),
               float(np.mean([100 * np.mean(blue >= needed) for needed in COUNTERSPELLS.values()]))]
    change = plan.astype(np.int8) - (plan if today is None else today)
    values += [100 * float(change.mean()), 100 * float(change.std() / np.sqrt(N))]
    rows.append(dict(zip(COLUMNS, (part, seed, forests, BASICS - forests, *(round(v, 4) for v in values)))))
    print(f"{part:7}{seed:5} {forests:3} Forests {BASICS - forests:3} Islands", *(f"{v:7.2f}" for v in values), flush=True)
    return plan


def check():
    """The list, the lands of each version and what each spell costs. No game is played."""
    listed = Counter({c["name"]: c["quantity"] for c in read_decklist(ROOT / "data" / "revision-2.txt")})
    for old, new in SINCE[2:]:                           # what has changed after this test
        listed[old] += 1
        listed[new] -= 1
    listed = +listed
    deck = Counter({c["name"]: c["quantity"] for c in read_decklist()})
    for old, new in changes(CHOSEN):
        deck[old] -= 1
        deck[new] += 1
    assert +deck == listed, (deck - listed, listed - deck)
    print(f"revision 2 with {CHOSEN} Forests is the list of data/revision-2.txt without its last {len(SINCE) - 2} changes")
    known = load_candidates() | {c["name"]: c for c in load_deck()[0]}
    kinds = {"Bomb": B, "Ramp": R, "RampLand": RAMP_LAND, "Draw": D, "FreeDraw": FREE_DRAW}
    printed = Counter()                                  # type, mana, green mana, blue mana
    for name, n in listed.items():
        card = known.get(name)
        if card and card.get("simulation_category") in kinds:
            symbols = printed_cost(card)
            assert Counter(s for s in symbols if s in "GU") == Counter(coloured_cost(card)), name
            kind = card["simulation_category"]
            cost = bomb_cost(card)[0] if kind == "Bomb" else 0 if kind == "FreeDraw" else int(card["cmc"])      # Gitaxian Probe is paid with life
            printed[kinds[kind], cost, symbols.count("G"), symbols.count("U")] += n
    for forests in range(BASICS + 1):
        base, _, cards, _, ramp = deck_with(changes(forests))
        table, types = cards.mana[base], cards.types[base]
        green, blue = (int(np.sum((types == L) & (table[:, m.BASIC] > 0) & (table[:, m.TYPES] == c))) for c in (m.GREEN, m.BLUE))
        lands = int(np.sum(types == L) + np.sum(types == RAMP_LAND) + np.sum(ramp.face[base] >= 0))
        assert (len(base), green, blue, lands) == (99, forests, BASICS - forests, LANDS), (forests, green, blue, lands)
        played = Counter(zip(types.tolist(), cards.cost[base].tolist(), table[:, m.NEEDS_GREEN].tolist(), table[:, m.NEEDS_BLUE].tolist()))
        assert Counter({k: v for k, v in played.items() if k[0] not in (L, O)}) == printed, (played, printed)
    commander = load_commander()
    assert coloured_cost(commander) == "GU" and int(commander["cmc"]) == m.COMMANDER_MANA
    print(f"the {BASICS + 1} versions have 99 cards, {LANDS} lands and the basics that they say, and the spells of the plan cost what is printed")


def splits():
    today = test("splits", NOW, None)
    for forests in range(BASICS + 1):
        if forests != NOW:
            test("splits", forests, today)


def table(*parts):
    """The rows of some parts, as they were saved."""
    with open(HERE / "results.csv", newline="") as f:
        return [r for r in csv.DictReader(f) if r["part"] in parts]


def near():
    """The versions that lose less than NEAR points to the best one, from the table, and the one that there was."""
    plan = {int(r["forests"]): float(r["plan success"]) for r in table("splits")}
    return sorted({k for k, v in plan.items() if v > max(plan.values()) - NEAR} | {NOW})


def again():
    for seed in OTHER_SEEDS:
        today = test("again", NOW, None, seed)
        for forests in near():
            if forests != NOW:
                test("again", forests, today, seed)


def mean(column, *parts):
    """The mean of a column for each version of `near`, with all the shuffles of those parts."""
    rows = table(*parts)
    return {k: float(np.mean([float(r[column]) for r in rows if int(r["forests"]) == k])) for k in near()}


def limit():
    plan = mean("plan success", "splits", "again")
    for seed in MANY_SEEDS:
        test("limit", max(plan, key=plan.get), test("limit", NOW, None, seed), seed)


def green():
    today = test("green", NOW, None, need="G")
    for forests in (*FEWER, *near()):
        if forests != NOW:
            test("green", forests, today, need="G")


@njit(parallel=True)
def _seven(n, base, opening, keep, bottom, seed, colour):
    """In each game, the cards of the hand that is kept, and whether it would go back if the hands of 7 also needed a land that makes that
    colour. The shuffles are those of `pieces._games`."""
    out = np.zeros((n, 2), dtype=np.int8)
    root = _mix(np.uint64(seed) * GOLDEN)
    for c in prange(n // 4096 + 1):
        deck, hand = np.empty_like(base), np.empty(48, dtype=base.dtype)
        for i in range(c * 4096, min((c + 1) * 4096, n)):
            stream = _mix(root + np.uint64(i)) & ~np.uint64(15)
            size, mulligans, _, _ = _open(deck, base, opening, keep, bottom, HAND_INDEX, 0, stream, hand)
            out[i, 0], out[i, 1] = size, _open(deck, base, opening, keep, bottom, HAND_INDEX, colour, stream, hand)[1] != mulligans
    return out


def hands():
    with open(HERE / "hands.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(("forests", "islands", "hands of 7 cards", "hands of 7 cards with no land that makes green"))
        for forests in range(BASICS + 1):
            base, opening, *_ = deck_with(changes(forests))
            size, back = _seven(N, base, opening, *NEW_RULE, SEED, bits("G")).T
            assert (size[back == 1] == 7).all()
            writer.writerow((forests, BASICS - forests, *(round(100 * float(np.mean(v)), 4) for v in (size == 7, back))))


def ceiling():
    test("ceiling", NOW, play(NOW)[:, DONE] <= 4, colours=False)


def by_the_rule(behind, blue):
    """The owner's rule, from the points that each version is below the best plan and the counterspells that it can pay for."""
    for k in sorted(behind):
        print(f"{k:3} Forests {BASICS - k:3} Islands: {behind[k]:.3f} points below the best plan, {blue[k]:.2f}% of the counterspells", flush=True)
    chosen = max((k for k in behind if behind[k] < TIE), key=blue.get)
    print(f"the rule chooses {chosen} Forests and {BASICS - chosen} Islands")
    return chosen


def choice():
    names = "plan success", "counterspells that can be paid on turn 5"
    plan, blue = (mean(c, "splits", "again") for c in names)
    best = max(plan, key=plan.get)
    more = np.array([float(r["plan against today's basics"]) for r in table("splits", "again", "limit")
                     if int(r["forests"]) == best])      # the best one against the basics that there were, with all the shuffles
    print(f"{NOW} Forests are {more.mean():.4f} points below {best}, with an error of {more.std(ddof=1) / np.sqrt(len(more)):.4f}: "
          f"{len(more)} shuffles of {N:,} games")
    assert by_the_rule({k: plan[best] - v for k, v in plan.items()} | {NOW: more.mean()}, blue) == CHOSEN
    print("\nif the hands of 7 cards also need a land that makes green:")
    plan, blue = ({int(r["forests"]): float(r[c]) for r in table("green")} for c in names)
    by_the_rule({k: max(plan.values()) - v for k, v in plan.items()}, blue)


def write(part):
    """The table with the new rows of this part, and those of the other parts as they were."""
    order = ["splits", "again", "limit", "green", "ceiling"]
    old = table(*(p for p in order if p != part)) if (HERE / "results.csv").exists() else []
    with open(HERE / "results.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, COLUMNS)
        writer.writeheader()
        writer.writerows(sorted(old + rows, key=lambda r: (order.index(r["part"]), int(r["seed"]), int(r["forests"]))))


if __name__ == "__main__":
    for name in sys.argv[1:] or ["check", "splits", "again", "limit", "green", "hands", "ceiling", "choice"]:
        rows.clear()
        globals()[name]()
        if rows:
            write(name)

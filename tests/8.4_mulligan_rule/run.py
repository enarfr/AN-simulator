"""Which hands should the final deck keep, and what should go to the bottom?

    python tests/8.4_mulligan_rule/run.py                 # all the parts
    python tests/8.4_mulligan_rule/run.py check rules     # only some of them: the rows of the others stay in the table

It writes results.csv here, after each part, and hands.csv. The deck is revision 2 as it was on 31 December 2026, when the owner chose the rule,
and only the mulligan changes. The rule is in mulligan.py. All the versions play the same 2 million games, those of tests/8.1_deck_changes. The parts:

    check       the rule is written again from its words, card by card, and it takes the same mulligans and keeps the same cards
    rules       the rule that there was and the new one, with four shuffles
    changes     the new rule without each one of its changes
    variants    the two versions that the owner did not choose
    basics      the new rule with other numbers of Forests and Islands, in that deck and in the one of 1 January 2027, which has two more
                counterspells and one ramp piece fewer
    lists       both rules with other lists: the one of 1 January 2027, the one of 30 December, and the deck before the revisions
    hands       what some hands are worth if they are kept, and what another mulligan is worth: hands.csv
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
from lib.draw import shuffle
from lib.mana import GOLDEN, GREEN, OFFERS, bits
from lib.optimization import B, D, FREE_DRAW, HAND_INDEX, L, O, R, RAMP_LAND, _mix, _open, cheapest_stay
from mulligan import ASIDE, FIVE, NEED, ORDER, RULE, SEVEN, THREE_MANA, policy
from pieces import BLUE5, BOMBS4, BOMBS6, COMMANDER, DONE, HAND, LANDS4, SIMULATOR, USEFUL4
from run import DECEMBER_31, FINAL, N, NEW_RULE, SEED, SINCE, deck_with, rates

SEEDS = SEED, 2028, 2029, 2030
FORESTS, BASICS = 12, 20                                 # the ones of revision 2: tests/8.3_basic_lands
JANUARY_1 = DECEMBER_31 + SINCE[2:4]                     # Arcane Denial and Fierce Guardianship instead of Fertile Ground and Idol of Oblivion
BEFORE = {"rule": NEW_RULE, "need": "", "cheapest": False}               # the rule that there was, and that the other tests use
TWO_LANDS_OR_ONE = [{"L": 2}, {"L": 1, "R": 1}]          # its hands of 5 cards
# With two lands, the first hand also asks for a draw card or for a ramp piece of one mana
STRICT = [{"L": 3, "R": 1, "B": 1}, {"L": 2, "R": 1, "B": 1, "cheap": True}, {"L": 2, "R": 1, "D": 1}] + [h for h in SEVEN if h["L"] == 1]
ONLY_TWO_LANDS = {"six": THREE_MANA[:1], "five": [h for h in FIVE if not h.get("cheap")]}
CHANGES = {                                              # the new rule without each change, from the one that adds most
    "5 cards: hands without ramp stay": {"rule": policy(five=TWO_LANDS_OR_ONE)},
    "7 cards: no land has to make green": {"need": ""},
    "4 cards: three lands are set aside": {"rule": policy(four_lands=3)},
    "7 cards: 3 or 4 lands and a ramp piece are enough": {"rule": policy(*[SEVEN + [{"L": 3, "Lmax": 4, "R": 1, "Rmax": 1}]] * 2)},
    "any ramp piece and any Bomb stay": {"cheapest": False},
    "draw cards go back before Bombs": {"rule": policy(order=(R, L, O, D, B))},
    "one land and two ramp pieces go back": {"rule": policy(*[[h for h in SEVEN if h["L"] == 2]] * 2, **ONLY_TWO_LANDS)},
    "with a single land, one ramp piece is set aside": {"rule": policy(aside=ASIDE | {"M": 0})},
    "5 cards: always three mana cards": {"rule": policy(five=THREE_MANA)}}
VARIANTS = {"5 cards as before: 2 lands, or a land and a ramp piece": CHANGES["5 cards: hands without ramp stay"],
            "with 2 lands, the first hand asks for a draw card or a ramp piece of one mana": {"rule": policy(STRICT)}}

COLUMNS = ("part", "seed", "rule", "deck", "plan success", "with cards left", "commander on turn 3", "plan by turn 5", "second Bomb by turn 6",
           "fails: no commander on turn 3", "fails: no Bomb", "fails: no mana for the Bomb", "3 or more spare lands on turn 4",
           "cards in the opening hand", "opening hands of 4 cards", "two blue mana on turn 5", "plan against the first row", "error of that difference")
rows = []


def games(rule=RULE, need=NEED, cheapest=True, changes=DECEMBER_31, seed=SEED):
    """The games of a deck with a mulligan rule. `need` is what the lands of a hand of 7 have to make, and with `cheapest`, the cheapest ramp piece
    and the cheapest Bomb stay."""
    base, opening, *rest = deck_with(changes)
    return pieces._games(N, base, cheapest_stay(opening) if cheapest else opening, *rest, *rule, seed, SIMULATOR, bits(need))


def test(part, name, deck="revision 2", first=None, seed=SEED, **how):
    """One row of the table. `first` has the plan of each game in the row to compare with, or None if it is that one."""
    g = games(seed=seed, **how)
    plan = g[:, DONE] <= 4
    values = rates(*(g[:, c] for c in (DONE, COMMANDER, USEFUL4, BOMBS6, LANDS4, BOMBS4, HAND)))
    change = plan.astype(np.int8) - (plan if first is None else first)
    values += [100 * float(np.mean(g[:, HAND] == 4)), 100 * float(np.mean(g[:, BLUE5] >= 2)), 100 * float(change.mean()),
               100 * float(change.std() / np.sqrt(N))]
    rows.append(dict(zip(COLUMNS, (part, seed, name, deck, *(round(v, 4) for v in values)))))
    print(f"{part:9}{seed} {name[:78]:78} {deck[:26]:26}", *(f"{v:6.2f}" for v in values), flush=True)
    return plan


# --- The parts ---

@njit
def _openings(n, base, opening, keep, bottom, need, seed):
    """The seven cards of each attempt of the first games, the mulligans that the rule takes, and the cards that it keeps."""
    seen, taken, kept = np.zeros((n, len(keep), 7), np.int64), np.zeros(n, np.int64), np.full((n, 7), -1)
    deck, hand = np.empty_like(base), np.empty(48, dtype=base.dtype)
    for i in range(n):
        stream = _mix(_mix(np.uint64(seed) * GOLDEN) + np.uint64(i)) & ~np.uint64(15)
        for a in range(len(keep)):
            deck[:] = base
            shuffle(deck, 0, 7, _mix(stream + np.uint64(a)))
            seen[i, a] = deck[:7]
        size, taken[i], _, _ = _open(deck, base, opening, keep, bottom, HAND_INDEX, need, stream, hand)
        kept[i, :size] = hand[:size]
    return seen, taken, kept


def told(seen, back, land):
    """The rule from its words, for seven cards, each one with its kind, its cost and whether it makes green, of which `back` go to the bottom. With
    `land`, Tangled Florahedron is a land, and if not, a ramp piece. It returns whether the hand stays, and its cards."""
    cards = [("land" if land else "ramp", *card[1:]) if card[0] == "either" else card for card in seen]
    of = {kind: sorted((c for c in cards if c[0] == kind), key=lambda c: c[1]) for kind in ("land", "ramp", "bomb", "draw", "other")}
    of["land"].sort(key=lambda c: not c[2])                                              # a land that makes green stays before the others
    lands = min(len(of["land"]), 2 if back == 3 else 3)
    aside = {"land": lands, "ramp": max(1, 3 - lands), "bomb": 1, "draw": 0, "other": 0}
    stay = {kind: list(group) for kind, group in of.items()}
    for least in (aside, dict.fromkeys(aside, 0)):                                       # first what is left over, and then what was set aside
        for kind in ("ramp", "land", "other", "bomb", "draw"):
            while back and len(stay[kind]) > least[kind]:
                stay[kind].pop()                                                         # the last one is the most expensive
                back -= 1
    n = {kind: len(group) for kind, group in stay.items()}
    size, mana = sum(n.values()), n["land"] + n["ramp"]
    three = mana >= 3 and n["ramp"] >= 1 and (n["land"] >= 2 or n["land"] == 1 and stay["ramp"][0][1] == 1)
    if size == 7:
        good = three and any(c[2] for c in stay["land"]) and (n["bomb"] or n["draw"])
    else:
        good = size == 4 or three or size == 5 and mana >= 2 and n["land"] and n["bomb"] and n["draw"]
    return bool(good), sum(stay.values(), [])


def check():
    """The rule in words against the one that is played. The two have to agree on the mulligans of each game, and on the kind and cost of each card
    that stays."""
    base, opening, *_ = deck_with(DECEMBER_31)
    kinds = {L: "land", R: "ramp", B: "bomb", D: "draw", FREE_DRAW: "draw", O: "other", RAMP_LAND: "either"}
    card = [(kinds[int(t)], c - x / 2 if t in (R, RAMP_LAND, B) else 0, bool(green) and t in (L, RAMP_LAND))     # an X spell for 4 or for 5: 4.5
            for t, c, x, green in zip(*(v.tolist() for v in (opening.types, opening.cost, opening.short, opening.mana[:, OFFERS] & GREEN)))]
    seen, taken, kept = _openings(50_000, base, cheapest_stay(opening), *RULE, bits(NEED), SEED)
    sizes = Counter()
    for hands, mulligans, hand in zip(seen.tolist(), taken.tolist(), kept.tolist()):
        for a, ids in enumerate(hands):
            cards = [card[c] for c in ids]
            first = any(c[0] == "ramp" for c in cards)                                   # with another ramp piece, it is first tried as a land
            tries = [told(cards, max(a - 1, 0), land) for land in (first, not first)]
            good, stay = next((t for t in tries if t[0]), tries[0])
            if good:
                break
        as_told = Counter((c[0], c[1] if c[0] != "land" else 0) for c in stay)           # any land is as good as another here
        played = Counter(card[c][:2] for c in hand if c >= 0)
        if played.pop(("either", 2), 0):                                                 # it counts as what the rest of the hand says
            played[next((k for k in (("land", 0), ("ramp", 2)) if as_told[k] > played[k]), "neither")] += 1
        assert a == mulligans and as_told == played, (hands, a, mulligans, as_told, played)
        sizes[len(stay)] += 1
    print(f"the rule in words and the one that is played agree in {len(taken):,} games. Cards in the opening hand: {dict(sorted(sizes.items()))}")


def rules():
    for seed in SEEDS:
        test("rules", "the new rule", first=test("rules", "the rule that there was", seed=seed, **BEFORE), seed=seed)


def changes():
    new = test("changes", "the new rule")
    for name, how in CHANGES.items():
        test("changes", name, first=new, **how)


def variants():
    new = test("variants", "the new rule")
    for name, how in VARIANTS.items():
        test("variants", name, first=new, **how)


def basics():
    for day, cards, others in (("", DECEMBER_31, (9, 10, 11, 13)), ("1 January 2027: ", JANUARY_1, (8, 9, 10, 11, 13))):
        new = None
        for forests in (FORESTS, *others):
            more = forests - FORESTS
            plan = test("basics", "the new rule", f"{day}{forests} Forests, {BASICS - forests} Islands", new,
                        changes=cards + [("Island", "Forest")] * more + [("Forest", "Island")] * -more)
            new = plan if new is None else new


def lists():
    for deck, cards in (("revision 2, 1 January 2027", JANUARY_1), ("revision 2, 30 December", FINAL), ("before the revisions", {})):
        test("lists", "the new rule", deck, test("lists", "the rule that there was", deck, changes=cards, **BEFORE), changes=cards)


@njit(parallel=True)
def _hands(n, base, opening, keep, bottom, need, seed):
    """In each game, the mulligans taken, and the lands, ramp pieces, Bombs, draw cards, ramp pieces of one mana and lands that make green of
    the hand that is kept."""
    out = np.zeros((n, 7), dtype=np.int8)
    root = _mix(np.uint64(seed) * GOLDEN)
    for c in prange(n // 4096 + 1):
        deck, hand = np.empty_like(base), np.empty(48, dtype=base.dtype)
        for i in range(c * 4096, min((c + 1) * 4096, n)):
            stream = _mix(root + np.uint64(i)) & ~np.uint64(15)
            size, out[i, 0], _, _ = _open(deck, base, opening, keep, bottom, HAND_INDEX, need, stream, hand)
            other_ramp = False
            for k in range(7):
                other_ramp |= opening.types[deck[k]] == R
            for card in hand[:size]:
                t = opening.types[card]
                t = (L if other_ramp else R) if t == RAMP_LAND else D if t == FREE_DRAW else np.int64(t)
                if t != O:
                    out[i, t] += 1
                out[i, 5] += t == R and opening.cost[card] <= 1
                out[i, 6] += t == L and opening.mana[card, OFFERS] & GREEN > 0
    return out


KINDS = (                                                # cards, hand, and which ones they are: lands, ramp, Bombs, draw cards, cheap ramp, green lands
    (7, "3 lands, 1 ramp piece and a Bomb", lambda l, r, b, d, cheap, green: (l == 3) & (r == 1) & (b > 0) & (green > 0)),
    (7, "2 lands, 1 ramp piece of 2 mana and a Bomb, without a draw card",
     lambda l, r, b, d, cheap, green: (l == 2) & (r == 1) & (b > 0) & (d == 0) & (cheap == 0) & (green > 0)),
    (7, "3 or 4 lands, 1 ramp piece and a draw card, without a Bomb",
     lambda l, r, b, d, cheap, green: (l >= 3) & (l <= 4) & (r == 1) & (b == 0) & (d > 0) & (green > 0)),
    (7, "1 land, 2 ramp pieces, one of them of 1 mana, and a Bomb",
     lambda l, r, b, d, cheap, green: (l == 1) & (r == 2) & (b > 0) & (cheap > 0) & (green > 0)),
    (7, "3 or 4 lands and 1 ramp piece, without a Bomb or a draw card",
     lambda l, r, b, d, cheap, green: (l >= 3) & (l <= 4) & (r == 1) & (b == 0) & (d == 0) & (green > 0)),
    (7, "2 lands that do not make green, a ramp piece and a Bomb", lambda l, r, b, d, cheap, green: (l == 2) & (r >= 1) & (b > 0) & (green == 0)),
    (7, "3 lands and a Bomb, without ramp", lambda l, r, b, d, cheap, green: (l == 3) & (r == 0) & (b > 0)),
    (5, "3 lands, 1 ramp piece and a Bomb", lambda l, r, b, d, cheap, green: (l == 3) & (r == 1) & (b > 0)),
    (5, "3 lands, a Bomb and a draw card, without ramp", lambda l, r, b, d, cheap, green: (l == 3) & (r == 0) & (b > 0) & (d > 0)),
    (5, "3 lands and a Bomb, without ramp or a draw card", lambda l, r, b, d, cheap, green: (l == 3) & (r == 0) & (b > 0) & (d == 0)))


def hands():
    """The first hand of each size is kept whatever it has, and then it always goes back. What comes after it follows the new rule."""
    base, opening, *_ = deck_with(DECEMBER_31)
    table = []
    for size, step in ((7, 0), (5, 3)):
        def forced(rule, value):                         # the hands before this one go back, and this one stays, goes back, or does what the rule says
            keep = rule[0].copy()
            keep[:step] = 0
            keep[step] = keep[step] if value is None else value
            return keep, rule[1]
        results = []
        for value in (1, 0):
            g = games(forced(RULE, value), "" if value else NEED)
            plan = g[:, DONE] <= 4
            results.append((plan, plan & (g[:, USEFUL4] >= 3)))
        again = [100 * float(np.mean(v)) for v in results[1]]
        kind = _hands(N, base, cheapest_stay(opening), *forced(RULE, 1), 0, SEED)[:, 1:].T
        now = _hands(N, base, cheapest_stay(opening), *forced(RULE, None), bits(NEED), SEED)[:, 0] == step
        before = _hands(N, base, opening, *forced(NEW_RULE, None), 0, SEED)[:, 0] == step
        for cards, name, which in KINDS:
            if cards == size:
                x = which(*kind)
                stays = []
                for kept in (before, now):
                    share = float(np.mean(kept[x]))
                    assert share < 0.01 or share > 0.99, (name, share)
                    stays.append("stays" if share > 0.5 else "goes back")
                values = [100 * float(np.mean(x)), *(100 * float(np.mean(v[x])) for v in results[0]), *again]
                table.append((size, name, *(round(v, 4) for v in values), *stays))
                print(f"{size} cards: {name:66}", *(f"{v:6.2f}" for v in values), *stays, flush=True)
    with open(HERE / "hands.csv", "w", newline="") as f:
        csv.writer(f).writerows([("cards", "hand", "how often", "plan if it stays", "with cards left if it stays", "plan with another mulligan",
                                  "with cards left with another mulligan", "before", "now"), *table])


def write(part):
    """The table with the new rows of this part, and those of the other parts as they were."""
    order, old = ["rules", "changes", "variants", "basics", "lists"], []
    if (HERE / "results.csv").exists():
        with open(HERE / "results.csv", newline="") as f:
            old = [r for r in csv.DictReader(f) if r["part"] in order and r["part"] != part]
    with open(HERE / "results.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, COLUMNS)
        writer.writeheader()
        writer.writerows(sorted(old + rows, key=lambda r: order.index(r["part"])))


if __name__ == "__main__":
    for name in sys.argv[1:] or ["check", "rules", "changes", "variants", "basics", "lists", "hands"]:
        rows.clear()
        globals()[name]()
        if rows:
            write(name)

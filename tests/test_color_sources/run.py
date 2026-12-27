"""How many dual lands does the deck need, and what do colours and tapped lands cost it?

    python tests/test_color_sources/run.py

A minute and a half. It prints the five parts of the test, and writes cards.csv, results.csv, lands.csv and ramp.csv
here. To run only some of the parts, give their numbers: run.py 1 2
The games are those of lib/optimization.py, with the mana of lib/mana.py. check.py tests both of them.
"""
import csv
import sys
from collections import Counter
from functools import lru_cache
from math import comb
from pathlib import Path

import numpy as np

HERE, ROOT = Path(__file__).parent, Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.cards import load_commander, load_deck
from lib.optimization import B, BOMB_MANA, D, L, O, R, real_deck, rule_policy, simulate, summary

SEVEN = [{"L": 2, "R": 1, "B": 1}, {"L": 3, "Lmax": 4, "R": 1, "Rmax": 1}]
RULE = rule_policy((SEVEN, SEVEN, [{"L": 2, "R": 1}, {"L": 3, "B": 1}], [{"L": 2}, {"L": 1, "R": 1}], {}),
                   n_mulligans=4, priority=(R, L, O, D, B), hold={"L": 3, "R": 1, "B": 1})
OLD_RULE = rule_policy({"L": 2, "R": 1}, 5)  # today's mulligan

# Karsten 2022, 99 cards: sources of a colour for 1, 2, 3 or 4 coloured mana, by total cost
KARSTEN = {(1, 1): 19, (2, 1): 19, (3, 1): 18, (4, 1): 16, (5, 1): 15, (6, 1): 14, (2, 2): 30, (3, 2): 28,
           (4, 2): 26, (5, 2): 23, (6, 2): 22, (7, 2): 20, (3, 3): 36, (4, 3): 33, (5, 3): 30, (6, 3): 28,
           (7, 3): 26, (4, 4): 39, (5, 4): 36}


def save(name, rows):
    with open(HERE / name, "w", newline="") as f:
        writer = csv.DictWriter(f, rows[0])
        writer.writeheader()
        writer.writerows(rows)


# --- 1. Can we reproduce Karsten's table? --------------------------------------------------
def on_curve(cost, pips, sources, lands=41, n=400_000, seed=1):
    """Chance of having `pips` sources on turn `cost`, in the games with `cost` lands or more. One
    free mulligan: 3 to 5 lands in the first hand, 2 to 5 later. The third hand puts a card back."""
    rng = np.random.default_rng(seed)
    make = [sources, lands - sources, 99 - lands]
    hand, waiting = np.zeros((n, 3), dtype=np.int64), np.ones(n, dtype=bool)
    for attempt, least in enumerate((3, 2, 0)):
        new = rng.multivariate_hypergeometric(make, 7, size=int(waiting.sum()))
        in_hand = new[:, 0] + new[:, 1]
        if attempt == 2:                     # puts back a land from 4 on, and a spell otherwise
            out = np.where(in_hand >= 4, np.where(new[:, 1] > 0, 1, 0), np.where(new[:, 2] > 0, 2, 1))
            new[np.arange(len(new)), out] -= 1
        keep = (in_hand >= least) & (in_hand <= 5) | (attempt == 2)
        where = np.flatnonzero(waiting)[keep]
        hand[where] = new[keep]
        waiting[where] = False
    left, draws = np.array(make) - hand, np.full(n, cost)
    s = rng.hypergeometric(left[:, 0], left[:, 1] + left[:, 2], draws)
    other = rng.hypergeometric(left[:, 1], left[:, 2] + 0, draws - s)
    s, total = hand[:, 0] + s, hand[:, 0] + hand[:, 1] + s + other
    return 100 * np.mean(s[total >= cost] >= pips)


def needed(cost, pips, lands):
    """Fewest sources that reach Karsten's target in a deck with that number of lands."""
    low, high = pips, lands
    while low < high:
        middle = (low + high) // 2
        if on_curve(cost, pips, middle, lands) >= 89 + cost:
            high = middle
        else:
            low = middle + 1
    return low


PARTS = sys.argv[1:] or ["1", "2", "3", "4", "5"]
if "1" in PARTS:
    print("1. Karsten's table, for 41 lands: his number of sources, ours, and the chance on curve with his")
    ours = dict(KARSTEN)
    for (cost, pips), k in KARSTEN.items():
        while on_curve(cost, pips, ours[cost, pips], 41) < 89 + cost:
            ours[cost, pips] += 1
        while on_curve(cost, pips, ours[cost, pips] - 1, 41) >= 89 + cost:
            ours[cost, pips] -= 1
        print(f"   cost {cost}, {pips} coloured: {k}, {ours[cost, pips]}, {on_curve(cost, pips, k):.1f}% "
              f"(his target is {89 + cost}%)")
    print(f"   The same in {sum(ours[key] == k for key, k in KARSTEN.items())} of {len(KARSTEN)}")

# --- 2. What each card of the deck asks for ------------------------------------------------
cards = load_deck()[0]
count = Counter()                            # lands by the colours that they make: "G", "U", "GU" or ""
for c in cards:
    if c["simulation_category"] == "Land":
        count[c["mana"]["makes"]] += c["quantity"]
total_lands = sum(count.values())


def colours_ok(green, blue, n):
    """Chance that n lands of the deck, taken at random, can pay that coloured mana."""
    good = 0
    for g in range(n + 1):
        for u in range(n + 1 - g):
            for both in range(n + 1 - g - u):
                if g + both >= green and u + both >= blue and g + u + both >= green + blue:
                    good += comb(count["G"], g) * comb(count["U"], u) * comb(count["GU"], both) * comb(count[""], n - g - u - both)
    return 100 * good / comb(total_lands, n)


if "2" in PARTS:
    # Sources by Karsten's weights: a land that depends on the opponents 3/4, a two-faced card 0.8, and
    # from turn 3 on, creatures that make mana 1/2, and spells that look for a land and auras 3/4
    extra = {"G": 0.8 - 0.25, "U": -0.25}
    late = {"G": 4 * 0.5 + 6 * 0.75, "U": 3 * 0.5 + 4 * 0.75}
    base = {c: count[c] + count["GU"] + extra[c] for c in "GU"}
    print(f"\n2. Lands: green {count['G']}, blue {count['U']}, both {count['GU']}, neither {count['']}. "
          f"Sources by Karsten's weights: green {base['G']:.1f}, or {base['G'] + late['G']:.1f} from turn 3; "
          f"blue {base['U']:.1f}, or {base['U'] + late['U']:.1f}")
    own_table = lru_cache(None)(lambda cost, pips: needed(cost, pips, total_lands + 1))      # with the Florahedron
    rows = []
    for c in cards + [load_commander()]:
        green, blue = (c["mana"].get("cost", "").count(x) for x in "GU")
        cost = {**BOMB_MANA, "Three Steps Ahead": 3}.get(c["name"], int(c["cmc"]))
        if green + blue == 0:
            continue
        gold = green > 0 and blue > 0
        row = {"card": c["name"], "paid mana": cost, "green": green, "blue": blue,
               "colours ok with that many lands (%)": round(colours_ok(green, blue, cost), 1)}
        for colour, pips in (("G", green), ("U", blue)):
            needs = own_table(min(cost, 7 if pips > 1 else 6), pips) + gold if pips else 0
            has = base[colour] + (late[colour] if cost > 2 else 0)
            row[f"{colour} in the table"] = KARSTEN[min(cost, 7 if pips > 1 else 6), pips] + gold if pips else ""
            row[f"{colour} needs"], row[f"{colour} has"] = needs or "", round(has, 1) if pips else ""
            row[f"{colour} short"] = round(max(0, needs - has), 1) if pips else 0
        rows.append(row)
    rows.sort(key=lambda r: r["colours ok with that many lands (%)"])
    save("cards.csv", rows)
    for r in rows:
        if r["G short"] or r["U short"] or r["card"].startswith("Adrix"):
            print("  ", r)
    green, blue = (sum(c["quantity"] for c in cards if x in (c.get("mana_cost") or "") and c["simulation_category"] != "Land")
                   for x in "GU")
    cheap = [sum(c["quantity"] for c in cards if x in (c.get("mana_cost") or "") and c["cmc"] <= 2
                 and c["simulation_category"] != "Land") for x in "GU"]
    print(f"   spells with green {green}, with blue {blue}; with 2 mana or less {cheap}")

# --- 3. The plan with real lands -----------------------------------------------------------
F, I = "Forest", "Island"
DUAL, SLOW_DUAL = "Waterlogged Grove", "Simic Guildgate"      # they make both colours. The second one always enters tapped
to_basic = [("Exotic Orchard", F), ("Vineglimmer Snarl", I), ("Dreamroot Cascade", F), ("Hinterland Harbor", I),
            ("Flooded Grove", F), ("Yavimaya Coast", I), ("Rejuvenating Springs", F), ("Breeding Pool", I), ("Command Tower", F)]
half = lambda k, new=DUAL: [(F, new)] * (k - k // 2) + [(I, new)] * (k // 2)
TAPPED = [("Littjara Mirrorlake", I), ("Mosswort Bridge", F), ("Myriad Landscape", F)]        # the three that always enter tapped
CHOSEN = [("Littjara Mirrorlake", "Willowrush Verge"), ("Mosswort Bridge", DUAL), ("Myriad Landscape", "Barkchannel Pathway"),
          (I, "Misty Rainforest")]
REPORT = [("Planar Genesis", "B"), ("Growth Spiral", "B"), ("Lotus Cobra", "B"), ("Explore", "L")]    # the recommended deck
BEFORE = [("Explore", "B"), ("Growth Spiral", "B"), ("Rampant Growth", "B"), ("Farseek", "L")]        # and before it had colours


def play(swaps=(), rule=RULE, need="", colours=True, tapped=True):
    """Rates of today's deck with those cards changed: [(card that leaves, card that comes in), ...]
    All the versions play the first million games of the report."""
    cut, add = [old for old, _ in swaps], [new for _, new in swaps]
    r = summary(simulate(real_deck(cut, add, True, colours, tapped), rule, 1_000_000, 2027, need))
    return {name: round(r[key], 2) for name, key in (("commander T3", "C3"), ("plan", "T4"), ("plan, cards left", "T4g3"),
                                                     ("plan T5", "T5"), ("second Bomb", "B2"))}


MANA = (("any land pays for anything, none enters tapped", dict(colours=False, tapped=False)),
        ("tapped lands only", dict(colours=False)), ("colours only", dict(tapped=False)), ("both", {}))
scenarios = [
    *[("cost", name, options) for name, options in MANA],
    *[("cost, today's mulligan", name, dict(rule=OLD_RULE, **options)) for name, options in MANA],
    *[("cost, recommended deck", name, dict(swaps=REPORT, **options)) for name, options in MANA],
    ("recommended", "without Explore, Growth Spiral, Rampant Growth and Farseek instead", dict(swaps=BEFORE)),
    ("mulligan", "the hands of 7 also need a land that makes green", dict(need="G")),
    ("mulligan", "the hands of 7 also need lands for both colours", dict(need="GU")),
    *[("duals", f"{9 - k} dual lands ({k} fewer)", dict(swaps=to_basic[:k])) for k in (9, 6, 3)],
    *[("duals", f"{9 + k} dual lands ({k} more, untapped)", dict(swaps=half(k))) for k in (3, 6, 9, 12, 21)],
    *[("tapped", f"{9 + k} dual lands ({k} more, tapped)", dict(swaps=half(k, SLOW_DUAL))) for k in (3, 6)],
    ("tapped", "basics instead of the 3 that always enter tapped", dict(swaps=TAPPED)),
    ("tapped", "a basic instead of Fountainport", dict(swaps=[("Fountainport", I)])),
    ("tapped", "basics instead of those 3, and 15 dual lands", dict(swaps=TAPPED + half(6))),
    *[("basics", f"{11 + k} Forests and {10 - k} Islands", dict(swaps=[(I, F)] * k + [(F, I)] * -k)) for k in (-2, 2, 4, 6)],
]
if "3" in PARTS:
    print("\n3. The plan by turn 4 (%)")
    rows = []
    for group, label, options in scenarios:
        rows.append({"group": group, "deck": label, **play(**options)})
        print("  ", *rows[-1].values(), sep=" | ", flush=True)
    save("results.csv", rows)


# --- 4. Dual lands that exist --------------------------------------------------------------
def compare(name, versions):
    """Rates of each version, and how much they change from the first one."""
    rows = []
    for label, swaps in versions:
        rows.append({"deck": label, **play(swaps)})
        rows[-1] |= {f"{k}, change": round(rows[-1][k] - rows[0][k], 2) for k in ("plan", "plan, cards left")}
        print("  ", *rows[-1].values(), sep=" | ", flush=True)
    save(name, rows)


if "4" in PARTS:
    print("\n4. Real dual lands. The changes are from the first row")
    compare("lands.csv", [
        ("basics instead of the 3 that always enter tapped", TAPPED),
        *[(f"the same, and {new} instead of an Island", TAPPED + [(I, new)]) for new in (
            DUAL, "Misty Rainforest", "Willowrush Verge", "Barkchannel Pathway", "Turbulent Wilderness", "Sodden Verdure",
            "Botanical Sanctum", SLOW_DUAL)],
        ("Verge, Grove and Pathway instead of the 3 that enter tapped", CHOSEN[:3]),
        ("the same, and Misty Rainforest instead of an Island", CHOSEN),
        ("the same four places, with Waterlogged Grove in all of them", [(old, DUAL) for old, _ in CHOSEN]),
    ])

# --- 5. Each ramp piece, with a Bomb of 5 mana in its place --------------------------------
if "5" in PARTS:
    print("\n5. Without one ramp piece, and with a Bomb of 5 mana in its place. The lands are the four of part 4")
    names = [c["name"] for c in cards if c["simulation_category"] in ("Ramp", "RampLand")]
    assert len(names) == 15
    compare("ramp.csv", [("the 15 pieces", CHOSEN)] + [(name, CHOSEN + [(name, "B")]) for name in names])

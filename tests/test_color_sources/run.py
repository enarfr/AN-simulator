"""How many dual lands does the deck need, and what do colours and tapped lands cost it?

    /home/enarf/miniforge3/envs/AN-simulator/bin/python tests/test_color_sources/run.py

Three minutes. It prints the five parts of the test, and writes cards.csv, results.csv, lands.csv and ramp.csv
here. To run only some of the parts, in a minute or less each, give their numbers: run.py 1 2
"""
import csv
import sys
from collections import Counter
from functools import lru_cache
from math import comb
from pathlib import Path

import numpy as np

from colors import ANY, G, LANDS, PIPS, U, build, play_games
from lib.cards import load_deck
from lib.optimization import B, BOMB_MANA, D, L, O, R, rule_policy

HERE = Path(__file__).parent
SEVEN = [{"L": 2, "R": 1, "B": 1}, {"L": 3, "Lmax": 4, "R": 1, "Rmax": 1}]
RULE = rule_policy((SEVEN, SEVEN, [{"L": 2, "R": 1}, {"L": 3, "B": 1}], [{"L": 2}, {"L": 1, "R": 1}], {}),
                   n_mulligans=4, priority=(R, L, O, D, B), hold={"L": 3, "R": 1, "B": 1})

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
count = Counter()
for c in cards:
    if c["name"] in LANDS and c["simulation_category"] == "Land":
        count[LANDS[c["name"]][0]] += c["quantity"]
total_lands = sum(count.values())


def colours_ok(green, blue, n):
    """Chance that n lands of the deck, taken at random, can pay that coloured mana."""
    good = 0
    for g in range(n + 1):
        for u in range(n + 1 - g):
            for both in range(n + 1 - g - u):
                if g + both >= green and u + both >= blue and g + u + both >= green + blue:
                    good += comb(count[G], g) * comb(count[U], u) * comb(count[ANY], both) * comb(count[0], n - g - u - both)
    return 100 * good / comb(total_lands, n)


if "2" in PARTS:
    # Sources by Karsten's weights: a land that depends on the opponents 3/4, a two-faced card 0.8, and
    # from turn 3 on, creatures that make mana 1/2, and spells that look for a land and auras 3/4
    extra = {"G": 0.8 - 0.25, "U": -0.25}
    late = {"G": 4 * 0.5 + 6 * 0.75, "U": 3 * 0.5 + 4 * 0.75}
    base = {"G": count[G] + count[ANY] + extra["G"], "U": count[U] + count[ANY] + extra["U"]}
    print(f"\n2. Lands: green {count[G]}, blue {count[U]}, both {count[ANY]}, neither {count[0]}. "
          f"Sources by Karsten's weights: green {base['G']:.1f}, or {base['G'] + late['G']:.1f} from turn 3; "
          f"blue {base['U']:.1f}, or {base['U'] + late['U']:.1f}")
    own_table = lru_cache(None)(lambda cost, pips: needed(cost, pips, total_lands + 1))      # with the Florahedron
    rows = []
    for c in cards + [{"name": "Adrix and Nev, Twincasters", "mana_cost": "{2}{G}{U}", "cmc": 4, "category": "Commander"}]:
        text = c.get("mana_cost") or (c.get("card_faces") or [{}])[0].get("mana_cost", "")
        green, blue = PIPS.get(c["name"], (text.count("{G}"), text.count("{U}")))
        cost = {**BOMB_MANA, "Three Steps Ahead": 3}.get(c["name"], int(c["cmc"]))
        if green + blue == 0 or c.get("simulation_category") == "Land":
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
    print(f"   spells with green {green}, with blue {blue}; "
          f"with 2 mana or less {[sum(c['quantity'] for c in cards if x in (c.get('mana_cost') or '') and c['cmc'] <= 2 and c['simulation_category'] != 'Land') for x in 'GU']}")

# --- 3. The plan with real lands -----------------------------------------------------------
F, I, DUAL = "Forest", "Island", "untapped dual"
to_basic = [("Exotic Orchard", F, 1), ("Vineglimmer Snarl", I, 1), ("Dreamroot Cascade", F, 1), ("Hinterland Harbor", I, 1),
            ("Flooded Grove", F, 1), ("Yavimaya Coast", I, 1), ("Rejuvenating Springs", F, 1), ("Breeding Pool", I, 1),
            ("Command Tower", F, 1)]
half = lambda k, new=DUAL: [(F, new, k - k // 2), (I, new, k // 2)]
utility = [("Littjara Mirrorlake", I, 1), ("Mosswort Bridge", F, 1), ("Myriad Landscape", F, 1), ("Fountainport", I, 1)]
REC = dict(cut=["Explore", "Growth Spiral", "Rampant Growth", "Farseek"], add="BBBL")
REC2 = dict(cut=["Explore", "Growth Spiral", "Fanatic of Rhonas", "Planar Genesis"], add="BBBL")
scenarios = [
    ("cost", "any land pays for anything, none enters tapped", dict(colours=False, tapped=False), 0),
    ("cost", "tapped lands only", dict(colours=False), 0),
    ("cost", "colours only", dict(tapped=False), 0),
    ("cost", "today's deck, with both", {}, 0),
    ("mulligan", "the hands of 7 also need a land that makes green", {}, G),
    ("mulligan", "the hands of 7 also need lands for both colours", {}, ANY),
    *[("duals", f"{9 - k} dual lands ({k} fewer)", dict(swaps=to_basic[:k]), 0) for k in (9, 6, 3)],
    *[("duals", f"{9 + k} dual lands ({k} more, untapped)", dict(swaps=half(k)), 0) for k in (3, 6, 9, 12, 21)],
    *[("tapped", f"{9 + k} dual lands ({k} more, tapped)", dict(swaps=half(k, "tapped dual")), 0) for k in (3, 6)],
    ("tapped", "basics instead of the 4 lands with abilities", dict(swaps=utility), 0),
    ("tapped", "basics instead of the 3 that always enter tapped", dict(swaps=utility[:3]), 0),
    ("tapped", "a basic instead of Fountainport", dict(swaps=utility[3:]), 0),
    ("tapped", "basics instead of those 3, and 15 dual lands", dict(swaps=utility[:3] + half(6)), 0),
    *[("basics", f"{11 + k} Forests and {10 - k} Islands", dict(swaps=[(I, F, k)] if k > 0 else [(F, I, -k)]), 0) for k in (-2, 2, 4, 6)],
    ("recommended", "any land pays for anything, none enters tapped", dict(colours=False, tapped=False, **REC), 0),
    ("recommended", "without Rampant Growth and Farseek", REC, 0),
    ("recommended", "without Fanatic of Rhonas and Planar Genesis", REC2, 0),
]
if "3" in PARTS:
    print("\n3. The plan by turn 4 (%)")
    rows = []
    for group, label, options, need in scenarios:
        r = play_games(build(**options), RULE, n=300_000, need=need)
        rows.append({"group": group, "deck": label, **{k: round(float(v), 2) for k, v in r.items()}})
        print("  ", *rows[-1].values(), sep=" | ", flush=True)
    save("results.csv", rows)

# --- 4. Dual lands that exist --------------------------------------------------------------
def play(name, scenarios, n=400_000):
    rows = []
    for label, options in scenarios:
        r = play_games(build(**options), RULE, n=n)
        rows.append({"deck": label, **{k: round(float(v), 2) for k, v in r.items()}})
        rows[-1] |= {f"{k}, change": round(rows[-1][k] - rows[0][k], 2) for k in ("plan", "plan, cards left")}
        print("  ", *rows[-1].values(), sep=" | ", flush=True)
    save(name, rows)


TAPPED = utility[:3]                         # basics instead of the three that always enter tapped
CHOSEN = [("Littjara Mirrorlake", "Willowrush Verge", 1), ("Mosswort Bridge", "Waterlogged Grove", 1),
          ("Myriad Landscape", "Barkchannel Pathway", 1), (I, "Misty Rainforest", 1)]
if "4" in PARTS:
    print("\n4. Real dual lands. The changes are from the first row")
    play("lands.csv", [
        ("basics instead of the 3 that always enter tapped", dict(swaps=TAPPED)),
        *[(f"the same, and {new} instead of an Island", dict(swaps=TAPPED + [(I, new, 1)])) for new in (
            DUAL, "Waterlogged Grove", "Misty Rainforest", "Willowrush Verge", "Barkchannel Pathway", "Turbulent Wilderness",
            "Sodden Verdure", "Botanical Sanctum")],
        ("Verge, Grove and Pathway instead of the 3 that enter tapped", dict(swaps=CHOSEN[:3])),
        ("the same, and Misty Rainforest instead of an Island", dict(swaps=CHOSEN)),
        ("the same four places, with ideal dual lands", dict(swaps=[(old, DUAL, k) for old, _, k in CHOSEN])),
    ])

# --- 5. Each ramp piece, with a Bomb of 5 mana in its place --------------------------------
if "5" in PARTS:
    print("\n5. Without one ramp piece, and with a Bomb of 5 mana in its place. The lands are the four of part 4")
    names = [c["name"] for c in cards if c["simulation_category"] == "Ramp" or c["name"] == "Tangled Florahedron"]
    assert len(names) == 15
    play("ramp.csv", [("the 15 pieces", dict(swaps=CHOSEN))] + [(name, dict(swaps=CHOSEN, cut=[name], add="B")) for name in names])

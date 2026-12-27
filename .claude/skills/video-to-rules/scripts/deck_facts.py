#!/usr/bin/env python3
"""Facts of the current deck that the entries of the library use, always counted the same way.

Run it from anywhere: python3 deck_facts.py
It reads data/deck_cards.json, so rebuild that file first if the decklist has changed
(python3 -m lib.cards).
"""
import ast
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
DECK, REPORT = ROOT / "data/decklist.txt", ROOT / "manuals/optimization-report.md"

# Interaction: removal, counterspells and protection. Parallel Lives has the Protection tag in
# Moxfield, but it protects nothing.
NOT_INTERACTION = {"Parallel Lives"}


def version(path):
    """First characters of the hash of a file, for the header of each entry."""
    return hashlib.md5(path.read_bytes()).hexdigest()[:8]


def paid_mana(cards):
    """Mana that some cards need in practice, from lib/optimization.py (read as text, because
    importing it needs numba). An X spell is cast with the X that makes it cost 5 in all."""
    source = (ROOT / "lib/optimization.py").read_text(encoding="utf-8")
    costs = ast.literal_eval(re.search(r"^BOMB_MANA = (\{.*?\})", source, re.M | re.S)[1])
    x_spells = {c["name"]: 5 for c in cards if "{X}" in (c.get("mana_cost") or "")}
    return {**costs, **x_spells, "Three Steps Ahead": 3}


def roles(card):
    """Every function that a card has. Several are possible."""
    tags, found = set(card["tags"]), []
    if "Land" in card["type_line"].split("//")[0] or card["name"] == "Tangled Florahedron":
        found.append("Land")
    found += [t for t in ("Ramp", "Draw", "Bomb") if t in tags]
    if {"Removal", "Protection"} & tags and card["name"] not in NOT_INTERACTION:
        found.append("Interaction")
    return found


def load():
    cards = json.loads((ROOT / "data/deck_cards.json").read_text(encoding="utf-8"))
    paid = paid_mana(cards)
    for card in cards:
        card["roles"], card["paid"] = roles(card), paid.get(card["name"], int(card["cmc"]))
    return [c for c in cards if c["category"] != "Commander"]


def curve(cards):
    count = Counter()
    for c in cards:
        count[min(c["paid"], 6)] += c["quantity"]
    return "/".join(str(count[m]) for m in range(1, 7))


def main():
    cards = load()
    total = lambda chosen: sum(c["quantity"] for c in chosen)
    print(f"deck: {version(DECK)}\nreport: {version(REPORT)}\n")

    print("Function      all  only this one")
    for role in ("Land", "Ramp", "Draw", "Interaction", "Bomb"):
        has = [c for c in cards if role in c["roles"]]
        print(f"{role:12} {total(has):4} {total(c for c in has if c['roles'] == [role]):6}")
    print("Several functions:")
    for c in cards:
        if len(c["roles"]) > 1:
            print(f"  {c['name']}: {', '.join(c['roles'])}")
    print("None of them:", ", ".join(c["name"] for c in cards if not c["roles"]))

    spells = [c for c in cards if "Land" not in c["type_line"].split("//")[0]]
    ramp = [c for c in spells if "Ramp" in c["roles"]]
    draw = [c for c in spells if "Draw" in c["roles"]]
    cantrips = [c for c in spells if c["simulation_category"] in ("Draw", "FreeDraw")]
    print("\nCurve with the mana really paid, 1/2/3/4/5/6 or more")
    for label, out in (("all the spells", []), ("without ramp", ramp),
                       ("without ramp and the 5 cantrips", ramp + cantrips), ("without ramp and draw", ramp + draw)):
        chosen = [c for c in spells if c not in out]
        print(f"  {label} ({total(chosen)}): {curve(chosen)}")
    print(f"  mean mana value of the spells: {sum(c['cmc'] * c['quantity'] for c in spells) / total(spells):.2f}")

    lands = [c for c in cards if c not in spells]
    makes = lambda c, colour: colour in (c.get("produced_mana") or [])
    print(f"\nLands: {total(lands)}, green {total(c for c in lands if makes(c, 'G'))}, "
          f"blue {total(c for c in lands if makes(c, 'U'))}, "
          f"both {total(c for c in lands if makes(c, 'G') and makes(c, 'U'))}")


if __name__ == "__main__":
    main()

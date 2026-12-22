"""
Individual cards of the deck: decklist parsing, Scryfall data and categories.

Run `python -m lib.cards` from the repository root after changing
data/decklist.txt to rebuild data/deck_cards.json.
"""
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
DECKLIST = DATA_DIR / "decklist.txt"
RAW_CACHE = DATA_DIR / "scryfall_raw.json"    # full Scryfall answer (not versioned)
DECK_CARDS = DATA_DIR / "deck_cards.json"     # what the simulator needs (versioned)

COLLECTION_URL = "https://api.scryfall.com/cards/collection"
HEADERS = {
    "User-Agent": "MTGDeckSimulator/1.0",
    "Accept": "application/json",
    "Content-Type": "application/json",
}
BATCH_SIZE = 75      # maximum identifiers per request
BATCH_PAUSE = 0.6    # seconds between requests (limit: 2 per second)

# A card with several of these Moxfield tags takes the first one in this order.
# It reproduces the counts used so far (B=17 and R=15 include the dual cards).
CATEGORY_PRIORITY = ("Bomb", "Ramp", "Draw")

# Numeric codes of lib.simulation
CATEGORY_CODE = {"Other": 0, "Land": 1, "Ramp": 2, "Bomb": 3, "Draw": 4,
                 "RampLand": 5, "FreeDraw": 6}

# Gameplay fields kept from Scryfall (for the card and for each of its faces)
CARD_FIELDS = ("oracle_id", "scryfall_uri", "layout", "mana_cost", "cmc", "type_line",
               "oracle_text", "keywords", "produced_mana", "colors", "color_identity",
               "power", "toughness", "loyalty")
FACE_FIELDS = ("name", "mana_cost", "type_line", "oracle_text", "power", "toughness", "loyalty")

_LINE = re.compile(r"^(\d+)x?\s+(.+?)(?:\s+\([^)]+\)\s+\S+)?(?:\s+\*\w+\*)?$")


def read_decklist(path=DECKLIST):
    """Parse "1 Name #Tag #Other Tag" lines (a set code and number after the
    name, as in Moxfield's text format, are ignored). Returns a list of dicts
    with quantity, name and tags."""
    cards = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        head, *tags = re.split(r"\s+#!?", line)
        match = _LINE.match(head)
        if match is None:
            raise ValueError(f"Cannot read decklist line: {line!r}")
        cards.append({"quantity": int(match[1]), "name": match[2], "tags": tags})
    return cards


def fetch_scryfall(names):
    """Download the full Scryfall data of the given card names. Returns a dict
    name -> card. Raises if Scryfall does not know any of them."""
    names = list(dict.fromkeys(names))
    found = {}
    for start in range(0, len(names), BATCH_SIZE):
        if start:
            time.sleep(BATCH_PAUSE)
        body = json.dumps({"identifiers": [{"name": n} for n in names[start:start + BATCH_SIZE]]})
        request = urllib.request.Request(COLLECTION_URL, body.encode("utf-8"), HEADERS)
        with urllib.request.urlopen(request, timeout=30) as response:
            for card in json.load(response)["data"]:
                found[card["name"]] = card
                found.setdefault(card["name"].split(" // ")[0], card)  # front face name
    missing = [n for n in names if n not in found]
    if missing:
        raise ValueError(f"Not found in Scryfall: {missing}")
    return {n: found[n] for n in names}


def assign_category(tags, type_line):
    """Category of a card: its Moxfield tag, Land for untagged lands, Other if
    none of the four categories applies."""
    for category in CATEGORY_PRIORITY:
        if category in tags:
            return category
    if "Land" in type_line.split(" // ")[0]:
        return "Land"
    return "Other"


def simulation_category(card):
    """Category the current game model can use:
      - RampLand: a Ramp card with a land on its back face (Tangled Florahedron).
      - Draw: draw spells castable on turn 1 (mana value 1).
      - FreeDraw: draw spells payable with life only (Gitaxian Probe).
      - Any other Draw card counts as Other."""
    if card["category"] == "Ramp" and "Land" in card["type_line"].partition(" // ")[2]:
        return "RampLand"
    if card["category"] != "Draw":
        return card["category"]
    is_spell = "Instant" in card["type_line"] or "Sorcery" in card["type_line"]
    # Spree cards have mana value 1 but every mode costs extra mana
    if is_spell and card["cmc"] == 1 and "Spree" not in card["keywords"]:
        return "FreeDraw" if re.fullmatch(r"(\{\w/P\})+", card["mana_cost"]) else "Draw"
    return "Other"


def scry_amounts(card):
    """Scry and surveil amounts of a card the simulator casts as a draw spell
    (0, 0 for any other card, whose scry or surveil is not simulated)."""
    if card["simulation_category"] not in ("Draw", "FreeDraw"):
        return 0, 0
    text = re.sub(r"\([^)]*\)", "", card["oracle_text"]).lower()   # without reminder text
    amounts = []
    for effect in ("scry", "surveil"):
        match = re.search(effect + r" (\d+)", text)
        if match and match.start() > text.find("draw"):
            raise NotImplementedError(f"{card['name']}: {effect} after drawing is not modelled")
        amounts.append(int(match[1]) if match else 0)
    return tuple(amounts)


def build_deck_cards(refresh=False):
    """Combine decklist, Scryfall data and categories, and save the result.
    Scryfall is only queried for a new decklist card or with refresh=True."""
    decklist = read_decklist()
    names = [c["name"] for c in decklist]
    raw = json.loads(RAW_CACHE.read_text(encoding="utf-8")) if RAW_CACHE.exists() and not refresh else {}
    if any(n not in raw for n in names):
        raw = fetch_scryfall(names)
        RAW_CACHE.write_text(json.dumps(raw, ensure_ascii=False), encoding="utf-8")

    cards = []
    for entry in decklist:
        data = raw[entry["name"]]
        card = dict(entry)
        card.update({f: data[f] for f in CARD_FIELDS if f in data})
        if "card_faces" in data:
            card["card_faces"] = [{f: face[f] for f in FACE_FIELDS if f in face}
                                  for face in data["card_faces"]]
        card["category"] = ("Commander" if "Commander" in entry["tags"]
                            else assign_category(entry["tags"], data["type_line"]))
        card["simulation_category"] = simulation_category(card)
        card["scry"], card["surveil"] = scry_amounts(card)
        cards.append(card)
    DECK_CARDS.write_text(json.dumps(cards, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return cards


def load_deck():
    """Load the 99-card library as individual cards.

    Returns
    -------
    cards : list of dict
        The distinct cards. The position in the list is the card's id.
    base_deck : np.ndarray (uint8)
        One card id per physical card, to be passed to the simulator.
    card_types : np.ndarray (uint8)
        Simulator type code of each card id.
    card_scry : np.ndarray (uint8)
        Scry or surveil amount of each card id. Both have the same effect on the
        gameplan, so the simulator does not tell them apart.
    """
    import numpy as np
    cards = [c for c in json.loads(DECK_CARDS.read_text(encoding="utf-8"))
             if c["category"] != "Commander"]
    base_deck = np.repeat(np.arange(len(cards), dtype=np.uint8), [c["quantity"] for c in cards])
    card_types = np.array([CATEGORY_CODE[c["simulation_category"]] for c in cards], dtype=np.uint8)
    card_scry = np.array([c["scry"] + c["surveil"] for c in cards], dtype=np.uint8)
    return cards, base_deck, card_types, card_scry


if __name__ == "__main__":
    from collections import Counter
    # Scryfall asks to cache its data; pass --refresh to download it again
    deck = build_deck_cards(refresh="--refresh" in sys.argv)
    for field in ("category", "simulation_category"):
        count = Counter()
        for c in deck:
            count[c[field]] += c["quantity"]
        print(field, dict(count))
    for c in deck:
        if c["scry"] or c["surveil"]:
            print(f"{c['name']}: scry {c['scry']}, surveil {c['surveil']}")
        tags = [t for t in CATEGORY_PRIORITY if t in c["tags"]]
        if len(tags) > 1:
            print(f"Several categories: {c['name']} {tags} -> {c['category']}")

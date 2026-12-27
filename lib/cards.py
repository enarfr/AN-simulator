"""
Individual cards of the deck: decklist parsing, Scryfall data and categories.

Run `python -m lib.cards` from the repository root after changing
data/decklist.txt or data/candidates.txt to rebuild their JSON files.
"""
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
DECKLIST = DATA_DIR / "decklist.txt"
CANDIDATES = DATA_DIR / "candidates.txt"      # cards outside the deck, to try them in it
RAW_CACHE = DATA_DIR / "scryfall_raw.json"    # full Scryfall answer (not versioned)
DECK_CARDS = DATA_DIR / "deck_cards.json"     # what the simulator needs (versioned)
CANDIDATE_CARDS = DATA_DIR / "candidate_cards.json"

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

# The two colours of the deck, and the basic land type of each one
COLOURS = {"G": "forest", "U": "island"}

# How a land enters, from its text without reminders. The first pattern that is found decides. In a condition
# on the land types, the types are the groups
ENTERS = (
    ("untapped", r"you may pay \d+ life\. if you don't, it enters tapped"),               # the life is always paid
    ("untapped", r"enters tapped unless you have two or more opponents"),                 # a table of four
    ("untapped with 2+ other lands", r"enters tapped unless you control two or more other lands"),
    ("untapped with 2 or fewer other lands", r"enters tapped unless you control two or fewer other lands"),
    ("untapped with 2+ basics", r"enters tapped unless you control two or more basic lands"),
    ("untapped if opponents have 8+ lands", r"enters tapped unless your opponents control eight or more lands"),
    ("untapped with a type in play", r"enters tapped unless you control an? (forest|island)(?: or an? (forest|island))?\."),
    ("untapped with a type in hand", r"you may reveal an? (forest|island)(?: or (forest|island))? card from your hand\. "
                                     r"if you don't, this land enters tapped"),
    ("tapped", r"(?:^|\n)this land enters tapped\."),
)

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
        Also other cards of mana value 1 that give a card with that mana alone (Abundant Growth).
      - FreeDraw: the ones that cost no mana (Gitaxian Probe, paid with life, or Mishra's Bauble).
      - Any other Draw card counts as Other."""
    if card["category"] == "Ramp" and "Land" in card["type_line"].partition(" // ")[2]:
        return "RampLand"
    if card["category"] != "Draw":
        return card["category"]
    is_spell = "Instant" in card["type_line"] or "Sorcery" in card["type_line"]
    # Spree cards have mana value 1 but every mode costs extra mana
    if is_spell and card["cmc"] == 1 and "Spree" not in card["keywords"]:
        return "FreeDraw" if re.fullmatch(r"(\{\w/P\})+", card["mana_cost"]) else "Draw"
    if not is_spell and card.get("mana_cost") and card["cmc"] <= 1 and draw_text(rules_text(card)) is not None:
        return "FreeDraw" if card["cmc"] == 0 else "Draw"
    return "Other"


NUMBERS = {w: n for n, w in enumerate(("one", "two", "three", "four", "five"), 1)}

# What the cards of 0 and 1 mana that draw do, from their text without reminders. The groups of a pattern are how many
# cards it sees and which types of card it can take. The names are the ones of DRAW_RULES in lib/draw.py
DRAW_TEXTS = (
    ("scry", r"(?:scry|surveil) (\d+)(?:\.|, then)\s+draw a card\."),
    ("then scry", r"draw a card\.\s+(?:scry|surveil) (\d+)\."),
    ("creature", r"scry (\d+), then you may reveal the top card of your library\. if a (creature) card is revealed this way, "
                 r"draw a card\."),
    ("any order", r"look at the top (three) cards of your library, then put them back in any order\. you may shuffle\.\s+"
                  r"draw a card\."),
    ("any order, later", r"look at the top (three) cards of target player's library, then put them back in any order\. "
                         r"you may have that player shuffle\.\s+draw a card at the beginning of the next turn's upkeep\."),
    ("put back", r"draw (three) cards, then put two cards from your hand on top of your library in any order\."),
    ("discard", r"draw (two) cards, then discard two cards\."),
    ("take", r"look at the top (two) cards of your library\. put one of them into your hand and the other on the bottom of "
             r"your library\."),
    ("take", r"(?:when [\w ]+ enters, )?look at the top (\w+) cards of your library\. you may reveal an? (.+?) card from among "
             r"them and put it into your hand\. (?:then )?put the rest on the bottom of your library in (?:any|a random) order\."
             r"(?:\nyou may spend mana as though it were mana of any color to cast planeswalker spells\.)?"),
    ("take", r"mill (two) cards\. you may put a (permanent) card from among the milled cards into your hand\. "
             r"you gain \d life\."),
    ("land or nonland", r"choose land or nonland\. reveal cards from the top of your library until you reveal a card of the "
                        r"chosen kind\. put that card into your hand and the rest on the bottom of your library in a random order\."),
    ("later", r"\{t\}, sacrifice this artifact: look at the top card of target player's library\. "
              r"draw a card at the beginning of the next turn's upkeep\."),
    ("later", r"\{t\}, sacrifice this artifact: look at a card at random in target player's hand\. "
              r"you draw a card at the beginning of the next turn's upkeep\."),
    ("fix", r"enchant land\nwhen this aura enters, draw a card\.\nenchanted land has \"\{t\}: add one mana of any color\.\""),
    ("filter", r"when this artifact enters, draw a card\.\n\{1\}, \{t\}: add one mana of any color\."),
    ("filter once", r"\{1\}, \{t\}, sacrifice this artifact: add one mana of any color\.\s+"
                    r"(?:when this artifact is put into a graveyard from the battlefield, )?draw a card\."),
    ("", r"\{t\}, sacrifice this artifact: put up to one target card from your graveyard on the bottom of your library\. "
         r"draw a card\."),
)


def draw_text(text):
    """What a text does with the library: its `rule`, how many `cards` it sees and which types it `takes`. An empty rule
    only draws a card. None if the text is not one of DRAW_TEXTS."""
    for rule, pattern in DRAW_TEXTS:
        found = re.fullmatch(pattern, text)
        if found:
            groups = [g for g in found.groups() if g]
            effect = {"rule": rule, "cards": 0}
            if groups:
                effect["cards"] = int(groups[0]) if groups[0].isdigit() else NUMBERS[groups[0]]
            if len(groups) > 1:
                effect["takes"] = re.findall(r"\w+", re.sub(r"\bor\b", "", groups[1]))
            if rule == "later" and "top card" in text:                 # it can look at the library of the player
                effect["cards"] = 1
            return effect
    return None


def draw_effect(card):
    """What a draw card that the simulator casts does with the library (see `draw_text`). Empty if it only draws a card."""
    if card["simulation_category"] not in ("Draw", "FreeDraw"):
        return {}
    text = rules_text(card)
    effect = draw_text(text)
    if effect is None:
        if not re.search(r"(?:^|\n)draw a card\.$", text) or re.search(r"library|scry|surveil|target (?!player|opponent)", text):
            raise NotImplementedError(f"{card['name']}: this kind of draw spell is not modelled")
        return {}
    return effect if effect["rule"] else {}


def scry_amounts(card):
    """Scry and surveil amounts of a card that does it before drawing (0, 0 for any other card)."""
    if card["simulation_category"] not in ("Draw", "FreeDraw") or draw_effect(card).get("rule") != "scry":
        return 0, 0
    text = rules_text(card)
    return tuple(int(found[1]) if (found := re.search(effect + r" (\d+)", text)) else 0 for effect in ("scry", "surveil"))


def rules_text(card):
    """Text of a card (or of one of its faces) in lower case, without the reminders in brackets."""
    return re.sub(r"\([^)]*\)", "", card.get("oracle_text", "")).lower().strip()


def printed_cost(card):
    """The symbols of the mana cost of a card, or of its front face: ["X", "G", "G"]."""
    return re.findall(r"\{([^}]+)\}", card.get("mana_cost") or card.get("card_faces", [{}])[0].get("mana_cost", ""))


def x_totals(card):
    """All the mana that an X spell costs with X = 1, 2... 5, from its printed cost: 3, 5, 7, 9 and 11 for {X}{X}{G}. It is
    empty for the cards without an X."""
    n = printed_cost(card).count("X")
    return [int(card["cmc"]) + n * x for x in range(1, 6)] if n else []


def coloured_cost(card):
    """Coloured mana needed to cast a card, as letters: "GU" for {2}{G}{U}. Phyrexian mana is paid with
    life, and a symbol of both colours counts as generic, because any coloured source pays for it."""
    letters = ""
    for symbol in printed_cost(card):
        if symbol in COLOURS:
            letters += symbol
        elif not (symbol.isdigit() or symbol in ("X", "S") or symbol.endswith("/P") or set(symbol.split("/")) == set(COLOURS)):
            raise NotImplementedError(f"{card['name']}: the mana symbol {{{symbol}}} is not modelled")
    return letters


def colours_made(card):
    """Colours of the mana that a card makes, among those of the deck ("" if it is only colourless)."""
    return "".join(c for c in COLOURS if c in (card.get("produced_mana") or []))


def land_types(text):
    """Letters of the basic land types named in a text: "GU" for "forest or island"."""
    return "".join(c for c, name in COLOURS.items() if name in text)


def how_it_enters(card, text):
    """How a land enters (one of ENTERS) and the land types that its condition asks for."""
    for how, pattern in ENTERS:
        found = re.search(pattern, text)
        if found:
            return how, land_types(" ".join(g for g in found.groups() if g))
    if "tapped" in text and re.search(r"enters (?:the battlefield )?tapped", text):
        raise NotImplementedError(f"{card['name']}: this way of entering tapped is not modelled")
    return "untapped", ""


def land_mana(card):
    """What a land gives: `makes`, the colours of its mana; `enters`, how it enters (see ENTERS), with the land
    types that the condition `asks` for; its basic land `types`; and `rule` if it does not work like a dual
    land (see lib/mana.py)."""
    faces, text = card.get("card_faces", []), rules_text(card)
    data = {"makes": colours_made(card), "enters": "untapped", "types": land_types(card["type_line"].lower())}
    if faces:                                        # one land on each face: the colour is chosen when it is played
        if not all("Land" in f["type_line"] for f in faces) or any("tapped" in rules_text(f) for f in faces):
            raise NotImplementedError(f"{card['name']}: this land with two faces is not modelled")
        return {**data, "rule": "one of two"}
    data["enters"], asks = how_it_enters(card, text)
    if asks:
        data["asks"] = asks
    if re.search(r"return a land you control|a land you control could produce|untap that land", text):
        raise NotImplementedError(f"{card['name']}: the mana of this land is not modelled")
    search = re.search(r"sacrifice this land: search your library for an? (.+?) card, "
                       r"put it onto the battlefield( tapped)?", text)
    second = re.search(r"\{t\}: add \{(\w)\}\.\n\{t\}: add \{\w\}\. activate only if you control (.+?)\.", text)
    if search:
        data |= {"rule": "search", "finds": found_lands(search[1]), "enters": "tapped" if search[2] else "untapped"}
    elif second:                                     # the second colour needs a land type in play
        data |= {"rule": "second colour", "makes": second[1].upper(), "asks": land_types(second[2])}
    elif re.search(r"\{g/u\}, \{t\}: add", text):
        data["rule"] = "filter"
    elif "that a land an opponent controls could produce" in text:
        data["rule"] = "opponents' colours"
    elif "each land is a forest" in text:
        data |= {"rule": "all lands are forests", "makes": "G"}
    elif not card.get("produced_mana"):
        raise NotImplementedError(f"{card['name']}: this land makes no mana that is modelled")
    return data


def found_lands(text):
    """What a search finds: "basic", or the letters of the land types of the deck among the ones it names."""
    if text == "basic land":
        return "basic"
    if not land_types(text):
        raise NotImplementedError(f"Searching for a {text} card is not modelled")
    return land_types(text)


def ramp_mana(card):
    """What a ramp piece gives, in `rule`: a "source" of mana that stays in play, a "landfall" mana for each land
    that enters, the "search" of a land in the library (`finds`), a land "from hand", or one of the "top four" cards.
    `ready` is whether that mana can be used in the same turn."""
    face = card.get("card_faces", [card])[0]
    text = rules_text(face)
    search = re.search(r"search your library for an? (.+?) card, "
                       r"put (?:it|that card) onto the battlefield( tapped)?", text)
    if search:
        return {"rule": "search", "finds": found_lands(search[1]), "ready": not search[2]}
    if re.search(r"play an additional land this turn|put a land card from your hand onto the battlefield", text):
        return {"rule": "from hand", "ready": True}
    if re.search(r"look at the top four cards of your library\. "
                 r"you may put a land card from among them onto the battlefield tapped", text):
        return {"rule": "top four", "ready": False}
    if "whenever a land you control enters, add one mana of any color" in text:
        return {"rule": "landfall", "makes": colours_made(card), "ready": True}
    taps = r"\{t\}: add |whenever enchanted land is tapped for mana, its controller adds an additional"
    if re.search(taps, text) and "opponent" not in text:
        ready = "Artifact" in face["type_line"] and "Creature" not in face["type_line"]
        return {"rule": "source", "makes": colours_made(card), "ready": ready}
    raise NotImplementedError(f"{card['name']}: this kind of ramp is not modelled")


def mana_data(card):
    """What the simulator needs to know about the colours of a card: `cost`, the coloured mana to cast it, and
    what it gives if it is a land or a ramp piece."""
    kind = card["simulation_category"]
    data = {"cost": coloured_cost(card)}
    if "{S}" in card.get("mana_cost", ""):
        data["snow"] = True
    if kind == "Land":
        return land_mana(card)
    if kind in ("Ramp", "RampLand"):
        data |= ramp_mana(card)
    if kind == "RampLand":
        data["as a land"] = how_it_enters(card, rules_text(card["card_faces"][1]))[0]
    return data


def build_cards(source=DECKLIST, target=DECK_CARDS, refresh=False):
    """Combine a list of cards with their Scryfall data, categories and mana, and save the
    result. Scryfall is only queried for a new card or with refresh=True."""
    decklist = read_decklist(source)
    names = [c["name"] for c in decklist]
    raw = json.loads(RAW_CACHE.read_text(encoding="utf-8")) if RAW_CACHE.exists() else {}
    if refresh or any(n not in raw for n in names):
        raw |= fetch_scryfall([n for n in names if refresh or n not in raw])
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
        card |= {"draw": effect} if (effect := draw_effect(card)) else {}
        if not set(card["color_identity"]) <= set(COLOURS):
            raise ValueError(f"{card['name']} does not fit in the colour identity of the deck")
        card["mana"] = mana_data(card)
        cards.append(card)
    target.write_text(json.dumps(cards, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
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


def load_commander():
    return next(c for c in json.loads(DECK_CARDS.read_text(encoding="utf-8")) if c["category"] == "Commander")


def load_candidates():
    """The cards of data/candidates.txt by name, with the same data as those of the deck."""
    return {c["name"]: c for c in json.loads(CANDIDATE_CARDS.read_text(encoding="utf-8"))}


def describe_land(card):
    """One line with the colours of a land and how it enters."""
    mana = card["mana"]
    colours = {"": "colourless", "G": "green", "U": "blue", "GU": "both"}
    makes = f"finds {mana['finds']}" if mana.get("rule") == "search" else colours[mana["makes"]]
    note = f", {mana['rule']}" if mana.get("rule", "search") != "search" else ""
    return f"{card['quantity']:2} {card['name']:<28} {makes + note:<32} {mana['enters']}"


if __name__ == "__main__":
    from collections import Counter
    # Scryfall asks to cache its data; pass --refresh to download it again
    refresh = "--refresh" in sys.argv
    deck, candidates = build_cards(refresh=refresh), build_cards(CANDIDATES, CANDIDATE_CARDS, refresh)
    for field in ("category", "simulation_category"):
        count = Counter()
        for c in deck:
            count[c[field]] += c["quantity"]
        print(field, dict(count))
    for c in deck:
        if "draw" in c:
            print(f"{c['name']}: {c['draw']['rule']}, {c['draw']['cards']} cards")
        tags = [t for t in CATEGORY_PRIORITY if t in c["tags"]]
        if len(tags) > 1:
            print(f"Several categories: {c['name']} {tags} -> {c['category']}")
    print("\nLands: colours of their mana, and how they enter")
    for c in deck + candidates:
        if c["simulation_category"] == "Land":
            print("  " if c in deck else "  (outside the deck)", describe_land(c))

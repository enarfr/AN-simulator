#!/usr/bin/env python3
"""What the primer of a deck needs to know before it is written, and its check afterwards.

    python3 .claude/skills/deck-primer/scripts/primer.py facts data/revision-2.txt
    python3 .claude/skills/deck-primer/scripts/primer.py check primer.md data/revision-2.txt

facts   the real text of each card by the tags of the list, the rulings and the art of the commander, the Game Changers,
        the combos that Commander Spellbook knows, and the cards that cost more than --over in their cheapest printing
check   the marks of Moxfield, the names of the cards, the counts in the titles of the packages, what is still open, the
        cards that the text never names and the length of each panel. --offline does it without Scryfall

The list has one card per line, as Moxfield exports it: 1 Sol Ring #Ramp. The commander has the tag Commander, or is given
with --commander. The card data comes from the Scryfall API, and the combos from the one of Commander Spellbook. None of them
needs an account, and Commander Spellbook gets the commander and its colours, not the list. check exits with 1 if it finds a problem.
"""
import argparse
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict
from pathlib import Path

API = "https://api.scryfall.com/cards/"
COMBOS = "https://backend.commanderspellbook.com/variants/?"
HEADERS = {"User-Agent": "MTGDeckPrimer/1.0", "Accept": "application/json", "Content-Type": "application/json"}
PAUSE = 0.6                                             # seconds between requests to Scryfall, two per second at most
BASICS = {"plains", "island", "swamp", "mountain", "forest", "wastes"}

LINE = re.compile(r"^(\d+)x?\s+(.+?)(?:\s+\([^)]+\)\s+\S+)?(?:\s+\*\w+\*)?$")
MARK = re.compile(r"^\s*===\s*(\w+)(?:\s*\|\s*\w+)?\s*(?::\s*(.*?))?\s*$")
CARD = re.compile(r"\[\[(?!(?:symbol|youtube|playlist|user):)([^\[\]|]+?)(?:\|[^\[\]]*)?\]\]", re.I)
COUNT = re.compile(r"\((\d+)(?:\s*\+\s*(\d+))?\s*(\*?)\)\s*$")
OPEN = re.compile(r"\[ASK\b[^\]]*\]?|\{\{.*?(?:\}\}|$)|\b(?:TODO|XXX)\b.*")

# Panels where it is normal to name cards that the deck does not play
OUTSIDE = re.compile(r"upgrade|alternat|option|budget|change ?log|exclu|no-combo|adjust|version", re.I)
# Median of words of each panel in the 112 finished primers of Hydrax
USUAL = ((r"intro.*gameplan", 720), (r"^intro", 230), (r"early", 150), (r"mid", 220), (r"late", 110), (r"game ?plan", 450),
         (r"pros", 200), (r"bracket", 50), (r"packages", 500), (r"^ramp", 90), (r"^removal", 120), (r"^card draw", 150),
         (r"individual|card choices", 2900), (r"notable inc", 380), (r"no-combo", 230), (r"^combos", 420), (r"upgrade", 160),
         (r"alternate", 330), (r"budget", 190), (r"change ?log", 380))
# What a text written by a machine has and the primers of Hydrax do not
MACHINE = (r"delv(?:e|es|ing)", r"tapestry", r"testament to", r"in the realm of", r"seamless(?:ly)?", r"powerhouse", r"unleash\w*",
           r"next level", r"plethora", r"elevates?", r"let's dive", r"in conclusion", r"at its core", r"whether you're an?",
           r"not only\b.{3,60}\bbut also", r"(?:it's|isn't|is) not just", r"strikes? a (?:perfect )?balance", r"well-rounded")


def key(name):
    """The name of a card to compare it: front face, lower case, without accents or curly apostrophes."""
    name = unicodedata.normalize("NFKD", name.split("//")[0].replace("’", "'"))
    return "".join(c for c in name if not unicodedata.combining(c)).strip().lower()


def read_list(path, commander=None):
    cards = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if re.match(r"(sideboard|maybeboard|considering)\b", line, re.I):
            break
        if not line or line.startswith(("#", "//")) or line.endswith(":"):
            continue
        head, *tags = re.split(r"\s+#!?", line)
        found = LINE.match(head)
        if found is None:
            sys.exit(f"{path}: cannot read the line {line!r}")
        if commander and key(found[2]) == key(commander):
            tags = ["Commander"]
        cards.append({"quantity": int(found[1]), "name": found[2], "tags": tags})
    return cards


def ask(path, data=None):
    """The answer of Scryfall, or of any other address that is given whole."""
    url = path if path.startswith("https://") else API + path
    time.sleep(PAUSE if "scryfall" in url else 0.2)
    request = urllib.request.Request(url, json.dumps(data).encode() if data else None, HEADERS)
    with urllib.request.urlopen(request, timeout=30) as answer:
        return json.load(answer)


def combos(leaders, colors, in_deck):
    """The combos with only cards of the deck: all the ones that use a commander, and the ones of two cards in its colours."""
    found = {}
    for query in [f'card:"{name}"' for name in leaders] + [f"ci<={colors or 'c'} cards=2 legal:commander"]:
        page = COMBOS + urllib.parse.urlencode({"q": query, "limit": 100})
        while page:
            answer = ask(page)
            for combo in answer["results"]:
                names = [use["card"]["name"] for use in combo["uses"]]
                if all(key(name) in in_deck for name in names):
                    names += [f"({need['template']['name']})" for need in combo["requires"]]
                    found[combo["id"]] = names, [what["feature"]["name"] for what in combo["produces"]]
            page = answer.get("next")
    return sorted(found.values())


def fetch(names):
    """The cards of Scryfall by key, and the names that it does not know."""
    cards, unknown, names = {}, [], sorted(set(names))
    for start in range(0, len(names), 75):
        answer = ask("collection", {"identifiers": [{"name": n.split("//")[0].strip()} for n in names[start:start + 75]]})
        cards.update({key(face["name"]): c for c in answer["data"] for face in [c, *c.get("card_faces", [])]})
        unknown += [x["name"] for x in answer["not_found"]]
    return cards, unknown


def cheapest(names, currency):
    """The price of the cheapest printing of each card."""
    prices = {}
    for start in range(0, len(names), 15):
        query = " or ".join(f'!"{n}"' for n in names[start:start + 15])
        answer = ask("search?" + urllib.parse.urlencode({"q": f"({query}) prefer:{currency}-low"}))
        prices.update({key(c["name"]): float(c["prices"][currency]) for c in answer["data"] if c["prices"].get(currency)})
    return prices


def describe(card):
    """Name, cost, type and text, with both faces."""
    rows = []
    for face in card.get("card_faces") or [card]:
        size = f" {face['power']}/{face['toughness']}" if face.get("power") else ""
        rows.append(f"{face['name']} {face.get('mana_cost', '')}  {face.get('type_line', '')}{size}")
        rows += ["    " + row for row in (face.get("oracle_text") or "").split("\n") if row]
    return "\n  ".join(rows)


def facts(args):
    deck = read_list(args.list, args.commander)
    cards, unknown = fetch(c["name"] for c in deck)
    print(f"{args.list}: {sum(c['quantity'] for c in deck)} cards, with the commander")
    if unknown:
        print("Scryfall does not know:", ", ".join(unknown))

    leaders = [c for c in deck if "Commander" in c["tags"]]
    print("\nCOMMANDER" if leaders else "\nNo card has the tag Commander. Give it with --commander")
    for entry in leaders:
        card = cards[key(entry["name"])]
        print(" ", describe(card))
        for ruling in ask(card["rulings_uri"])["data"]:
            print(f"  Ruling ({ruling['published_at']}): {ruling['comment']}")
        images = card.get("image_uris") or card["card_faces"][0]["image_uris"]
        print(f"  Art by {card.get('artist')}: {images['art_crop'].split('?')[0]}")

    changers = [c["name"] for c in deck if cards.get(key(c["name"]), {}).get("game_changer")]
    print(f"\nGAME CHANGERS ({len(changers)}): {', '.join(changers) or 'none'}")

    names = [c["name"].split("//")[0].strip() for c in leaders]
    colors = "".join(sorted({x for c in leaders for x in cards[key(c["name"])]["color_identity"]})).lower()
    print("\nCOMBOS of Commander Spellbook with cards of the list: with the commander, and of two cards without it")
    try:
        known = combos(names, colors, {key(c["name"]) for c in deck}) if leaders else []
        print("\n".join(f"  {' + '.join(uses)}: {', '.join(gives[:4])}" for uses, gives in known) or "  none")
        print("  It does not look for the ones of three or more cards without the commander")
    except (urllib.error.URLError, TimeoutError) as error:
        print(f"  not checked, because it does not answer ({error})")

    groups, shown = defaultdict(list), {}
    for entry in deck:
        for tag in entry["tags"] or ["Without a tag"]:
            groups[tag].append(entry)
    for tag in sorted(set(groups) - {"Commander"}, key=lambda t: (t == "Without a tag", t)):
        print(f"\n{tag.upper()} ({sum(c['quantity'] for c in groups[tag])})")
        for entry in groups[tag]:
            k = key(entry["name"])
            times = f"{entry['quantity']}x " if entry["quantity"] > 1 else ""
            if k in shown:
                print(f"  {entry['name']} (its text is in {shown[k]})")
            elif k in BASICS or k not in cards:
                print(f"  {times}{entry['name']}")
            else:
                print(f"  {times}{describe(cards[k])}")
                shown[k] = tag

    names = [c["name"].split("//")[0].strip() for c in deck if key(c["name"]) not in BASICS and key(c["name"]) in cards
             and float(cards[key(c["name"])]["prices"].get(args.currency) or 99) > args.over]
    prices = cheapest(names, args.currency) if names else {}
    dear = sorted(((prices[key(n)], n) for n in names if prices.get(key(n), 0) > args.over), reverse=True)
    print(f"\nOVER {args.over:g} {args.currency.upper()} IN THE CHEAPEST PRINTING ({len(dear)}), for the budget panel")
    for price, name in dear:
        print(f"  {price:7.2f}  {name}")


class Panel:
    def __init__(self, title, line, parents):
        self.title, self.line, self.parents, self.rows = title, line, parents, []

    @property
    def text(self):
        return "\n".join(self.rows)

    def titles(self):
        return [p.title for p in self.parents] + [self.title]


def words(text):
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)|\[\[symbol:\w+\]\]", " ", text)
    return len(re.findall(r"[\w$€%][\w'’\-/.,+%]*", re.sub(r"\]\([^)]*\)|[\[\]*_#>|]", " ", text)))


def read_panels(lines, problems):
    """The panels of the text, and the marks that are badly opened or closed."""
    panels, stack, loose = [], [], []                   # stack: (mark, line, panel or None)
    for number, line in enumerate(lines, 1):
        mark = MARK.match(line)
        if mark is None:
            inside = [p for _, _, p in stack if p]
            for panel in inside:
                panel.rows.append(line)
            if not inside:
                loose.append(line)
            continue
        name, title = mark[1].lower(), (mark[2] or "").strip()
        if name in ("accordion", "center", "panel"):
            panel = None
            if name == "panel":
                if not stack or stack[-1][0] != "accordion":
                    problems.append(f"line {number}: a panel has to go straight inside ===accordion")
                if not title:
                    problems.append(f"line {number}: the panel has no title")
                panel = Panel(title, number, [p for _, _, p in stack if p])
                panels.append(panel)
            stack.append((name, number, panel))
        elif name in ("endaccordion", "endcenter", "endpanel"):
            if stack and stack[-1][0] == name[3:]:
                stack.pop()
            else:
                last = f"===={stack[-1][0]} of line {stack[-1][1]}"[1:] if stack else "nothing"
                problems.append(f"line {number}: ==={name}, and what is open is {last}")
        else:
            problems.append(f"line {number}: Moxfield has no mark ==={name}")
    problems.extend(f"line {number}: ==={name} is never closed" for name, number, _ in stack)
    return panels, loose


def check(args):
    source = Path(args.primer).read_text(encoding="utf-8")
    lines, problems, notes = source.splitlines(), [], []
    panels, _ = read_panels(lines, problems)
    deck = read_list(args.list, args.commander)
    in_deck = {key(c["name"]): c for c in deck}

    # Names of cards
    tagged = {key(n): n.strip() for n in CARD.findall(source)}
    for number, line in enumerate(lines, 1):
        if line.count("[[") != line.count("]]"):
            problems.append(f"line {number}: [[ and ]] do not match")
        if re.search(r"</?[a-z][a-z0-9]*[^<>]*>", line, re.I):
            problems.append(f"line {number}: Moxfield removes HTML")
        problems.extend(f"line {number}: still open: {found[0][:90]}" for found in OPEN.finditer(line))
    if not args.offline:
        try:
            names = {k: n for k, n in tagged.items() if not OPEN.search(n)}
            cards, _ = fetch([*names.values()] + [c["name"] for c in deck])
            for name in (n for k, n in names.items() if k not in cards):        # Moxfield also needs the commas
                try:
                    hint = ask("named?" + urllib.parse.urlencode({"fuzzy": name}))["name"]
                except urllib.error.HTTPError:
                    hint = None
                problems.append(f"[[{name}]]: no card has this name" + (f". Is it {hint}?" if hint else ""))
            changers = [c["name"] for c in deck if cards.get(key(c["name"]), {}).get("game_changer")]
            if changers and re.search(r"\bno game[- ]changers\b", source, re.I):
                problems.append(f"the text says that there are no Game Changers, and the list has {', '.join(changers)}")
            notes.append(f"Game Changers in the list: {len(changers)}" + (f" ({', '.join(changers)})" if changers else ""))
        except (urllib.error.URLError, TimeoutError) as error:
            notes.append(f"Scryfall does not answer ({error}), so the names of the cards are not checked")

    # Counts of the packages
    for panel in panels:
        count = COUNT.search(panel.title)
        if count is None:
            continue
        said = int(count[1]) + int(count[2] or 0)
        named = sorted({in_deck[key(n)]["name"] for n in CARD.findall(panel.text) if key(n) in in_deck})
        if len(named) != said:
            message = f"line {panel.line}: {panel.title!r} names {len(named)} cards of the deck: {', '.join(named)}"
            (notes if count[3] else problems).append(message)

    # Cards that are not in the deck, and cards of the deck that nobody names
    strange = defaultdict(set)
    for panel in panels:
        if any(panel in other.parents for other in panels) or any(OUTSIDE.search(t) for t in panel.titles()):
            continue
        for name in CARD.findall(panel.text):
            if key(name) not in in_deck:
                strange[panel.title].add(name.strip())
    notes += [f"{title!r} names cards that are not in the deck: {', '.join(sorted(names))}" for title, names in strange.items()]
    missing = [c["name"] for c in deck if c["tags"] and key(c["name"]) not in tagged]
    if missing:
        notes.append(f"the text never names {len(missing)} cards of the deck that have a tag: {', '.join(missing)}")
    plain = re.sub(r"!\[[^\]]*\]|\[\[.*?\]\]", " ", source).replace("’", "'")
    loose = [c["name"] for c in deck if len(key(c["name"]).split()) > 1 and re.search(rf"\b{re.escape(c['name'].split('//')[0].strip())}\b", plain, re.I)]
    if loose:
        notes.append(f"written at least once without [[ ]]: {', '.join(loose)}")

    # Style
    own = words(source) - sum(words(p.text) for p in panels if not p.parents and re.search("bracket", p.title, re.I))
    bold = len(re.findall(r"\*\*[^*\n]+\*\*", source))
    if own >= 300 and 1000 * bold / own > 12:
        notes.append(f"{1000 * bold / own:.0f} bold texts for every 1,000 words. Hydrax has 4, labels included")
    sounds = sorted({found[0].lower() for pattern in MACHINE for found in re.finditer(rf"\b(?:{pattern})\b", plain, re.I)})
    if sounds:
        notes.append(f"sounds like a machine: {', '.join(sounds)}")
    if source.count("—") > 2:
        notes.append(f"{source.count('—')} long dashes: a comma, a colon or another sentence usually does it")
    if re.search(r"^\s*\|.*\|.*\|\s*$", source, re.M):
        notes.append("there is a table. None of the primers of Hydrax has one: bullets are easier to read on a phone")

    print(f"{args.primer}: {own:,} words without the bracket panel (short 600 to 1,200, standard to 2,900, long from there)\n")
    print(f"{'Panel':56} words  usual")
    for panel in panels:
        usual = next((n for pattern, n in USUAL if re.search(pattern, panel.title, re.I)), "")
        print(f"{'  ' * len(panel.parents) + panel.title[:50]:56} {words(panel.text):5}  {usual:>5}")
    problems.sort(key=lambda text: int(re.match(r"line (\d+)|", text)[1] or 1e9))
    for title, found in (("Problems", problems), ("Notes", notes)):
        print(f"\n{title} ({len(found)})")
        print("\n".join(f"  {text}" for text in found) or "  none")
    return 1 if problems else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parts = parser.add_subparsers(dest="part", required=True)
    for name in ("facts", "check"):
        part = parts.add_parser(name)
        if name == "check":
            part.add_argument("primer")
            part.add_argument("--offline", action="store_true")
        part.add_argument("list")
        part.add_argument("--commander")
        if name == "facts":
            part.add_argument("--over", type=float, default=5)
            part.add_argument("--currency", choices=("usd", "eur"), default="usd")
    args = parser.parse_args()
    sys.exit(facts(args) if args.part == "facts" else check(args))


if __name__ == "__main__":
    main()

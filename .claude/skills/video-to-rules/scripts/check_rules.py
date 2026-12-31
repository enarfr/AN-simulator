#!/usr/bin/env python3
"""Check the rule files of Knowledge_library (videos and authors), its index and the tests.

Usage: python3 check_rules.py [--offline] [file.md ...]
Without files, checks everything. --offline skips the card names.
Exits with 1 if there is any problem. A note is not a problem.
"""
import re
import sys
from pathlib import Path

from deck_facts import DECK, REPORT, ROOT, version

LIBRARY, TESTS = ROOT / "Knowledge_library", ROOT / "tests"
OTHER_FOLDERS = ("run_time", "earlier_versions")          # in tests/, but they are not tests of the deck

FIELDS = {"videos": ("title", "author", "channel", "url", "published", "duration", "read", "deck", "report", "topics"),
          "authors": ("title", "author", "url", "read", "sample", "deck", "report", "topics")}
PARTS = ("When", "Do", "Why", "Basis", "Source")
BASES = ("Calculation, checked", "Calculation, not checked", "Definition", "Judgement")
COUNTED = ("Pattern, counted",)           # only for authors: what their decks repeat, counted here
SECTIONS = ("In short", "Rules", "Checks", "Applied to this project")
MAX_QUOTE_WORDS = 14

RULE = re.compile(r"^### ([A-Z]+-[A-Z]+-\d+): .+$", re.M)
TIME_LINK = re.compile(r"\[(\d+(?::\d\d){1,2})\]\((\S+?)[?&]t=(\d+)s?\)")
QUOTE = re.compile(r'"([^"\n]+)"|“([^”\n]+)”')
LINK = re.compile(r"\]\(([^)\s]+)\)")
SITE = re.compile(r"https://[^/]+/")
MENTION = re.compile(r"\b([A-Z]{2,}-[A-Z]{3,})-(\d+)((?:(?:, | and | or | to )\d+\b)*)")   # RL-CUT-1 and 4 to 10
YOUTUBE = re.compile(r"https://www\.youtube\.com/watch\?v=[\w-]{11}")


def seconds(clock):
    total = 0
    for part in clock.split(":"):
        total = total * 60 + int(part)
    return total


def split_header(text):
    """Return the header as a dict ("cards" is a list) and the body."""
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if match is None:
        return {}, text
    header = {"cards": []}
    for line in match[1].splitlines():
        if line.startswith("- "):
            header["cards"].append(line[2:].strip())
        elif ":" in line:
            key, value = line.split(":", 1)
            if key != "cards":
                header[key.strip()] = value.strip()
    return header, match[2]


def mentioned(text):
    """Rules that a text names, as (rule, sure). "RL-CUT-1 and 4 to 6" names 1, 4, 5 and 6. The
    numbers after the first are not sure, because they can be a quantity ("RL-CUT-3, 38 lands")."""
    for topic, first, rest in MENTION.findall(text):
        yield f"{topic}-{first}", True
        last = int(first)
        for word, number in re.findall(r"(, | and | or | to )(\d+)", rest):
            for n in range(last + 1 if word == " to " else int(number), int(number) + 1):
                yield f"{topic}-{n}", False
            last = int(number)


def broken_links(path, text):
    """Relative links of a Markdown file that lead nowhere."""
    return [f"broken link: {link}" for link in LINK.findall(text)
            if not re.match(r"https?:|#", link) and not (path.parent / link.split("#")[0]).exists()]


def check_file(path, seen_ids):
    """Return the problems of a file and its header."""
    text = path.read_text(encoding="utf-8")
    header, body = split_header(text)
    is_author = path.parent.name == "authors"
    problems = [f"header: missing {f}" for f in FIELDS["authors" if is_author else "videos"] if not header.get(f)]
    problems += [f"missing section: {s}" for s in SECTIONS
                 if not re.search(rf"^## {re.escape(s)}$", body, re.M)]
    if "\n## Rules\n" not in body:
        return problems, header

    for field in ("read",) if is_author else ("published", "read"):
        if not re.fullmatch(r"\d{4}-\d\d-\d\d", header.get(field, "")):
            problems.append(f"header: {field} is not YYYY-MM-DD")
    this_url = header.get("url", "")
    if "youtu" in this_url and not YOUTUBE.fullmatch(this_url):
        problems.append("header: write the url as https://www.youtube.com/watch?v=ID")
    length = seconds(header.get("duration", "0:00"))

    # Every link to a minute must be inside its video and match its label
    for label, url, t in TIME_LINK.findall(body):
        if seconds(label) != int(t):
            problems.append(f"link {label}: goes to second {t}, not {seconds(label)}")
        if url == this_url and int(t) > length:
            problems.append(f"link {label}: after the end of the video")

    rules = body.split("\n## Rules\n", 1)[1].split("\n## ", 1)[0]
    headings = re.findall(r"^### .+$", rules, re.M)
    blocks = list(RULE.finditer(rules))
    if not blocks or len(blocks) != len(headings):
        problems.append("rules: headings must look like '### RL-RAMP-1: Do this'")
    for i, match in enumerate(blocks):
        rule = match[1]
        end = blocks[i + 1].start() if i + 1 < len(blocks) else len(rules)
        parts = dict(re.findall(r"^- \*\*(\w+):\*\* (.+)$", rules[match.end():end], re.M))
        problems += [f"{rule}: missing {p}" for p in PARTS if p not in parts]
        bases = BASES + COUNTED if is_author else BASES
        if "Basis" in parts and not parts["Basis"].startswith(bases):
            problems.append(f"{rule}: Basis must start with one of {bases}")
        source = parts.get("Source", "")
        if is_author:            # links to what the author wrote, in the same site as their page
            site = SITE.match(this_url)
            links = LINK.findall(source)
            if source and not links:
                problems.append(f"{rule}: Source has no link")
            problems += [f"{rule}: Source links to another site ({url})" for url in links
                         if not site or not url.startswith(site[0])]
        else:
            links = TIME_LINK.findall(source)
            if source and not links:
                problems.append(f"{rule}: Source has no link to a minute")
            problems += [f"{rule}: Source links to another video ({url})" for _, url, _ in links if url != this_url]
        if rule in seen_ids:
            problems.append(f"{rule}: also used in {seen_ids[rule]}")
        seen_ids[rule] = path.name

    for quote in QUOTE.findall(body):
        words = quote[0] or quote[1]
        if len(words.split()) > MAX_QUOTE_WORDS:
            problems.append(f"quote too long: {words[:50]}...")
    problems += [f"card in the header but not in the text: {c}" for c in header["cards"] if c not in body]
    return problems + broken_links(path, text), header


def check_index(index, headers, rules):
    """Problems of Knowledge_library/README.md: videos, authors and rules that it leaves out."""
    problems = broken_links(LIBRARY / "README.md", index)
    urls = {}
    for name, header in headers.items():
        url = header.get("url", "")
        if f"/{name}" not in index or url not in index:
            problems.append(f"{name}: the file or its address is missing")
        if url in urls:
            problems.append(f"{name}: same address as {urls[url]}")
        urls[url] = name
    match = re.search(r"^## Rules by topic$(.*?)^## ", index, re.M | re.S)
    listed = {rule for rule, _ in mentioned(match[1] if match else "")}
    problems += [f"{rule}: in no topic of 'Rules by topic'" for rule in rules if rule not in listed]
    problems += [f"{rule}: listed in 'Rules by topic', but it does not exist" for rule in sorted(listed - set(rules))]
    return problems


def check_tests(index):
    """Each test has the number of its step and its place in it, a README.md and a line in the index of the tests."""
    problems = []
    for folder in sorted(p for p in TESTS.glob("*") if p.is_dir() and p.name != "__pycache__"):
        if folder.name not in OTHER_FOLDERS and not re.match(r"\d\.\d_[a-z_]+$", folder.name):
            problems.append(f"tests/{folder.name}: must be called <step>.<place>_<reason>")
        if not (folder / "README.md").exists():
            problems.append(f"tests/{folder.name}: must have a README.md")
        if f"({folder.name}/README.md)" not in index:
            problems.append(f"tests/{folder.name}: it is not in tests/README.md")
    return problems


def check_cards(names):
    sys.path.insert(0, str(ROOT))
    from lib.cards import fetch_scryfall
    try:
        fetch_scryfall(names)
    except ValueError as error:      # names that Scryfall does not know
        return [str(error)]
    except OSError as error:
        return [f"card names not checked, Scryfall did not answer ({error})"]
    return []


def main(args):
    offline = "--offline" in args
    library = [path for folder in FIELDS for path in sorted((LIBRARY / folder).glob("*.md"))]
    chosen = [Path(a).resolve() for a in args if a != "--offline"] or library
    if not chosen:
        print("No rule files found")
        return 1

    seen_ids, problems, headers = {}, {}, {}
    for path in dict.fromkeys(library + chosen):     # all are read, to find repeated ids
        problems[path], headers[path.name] = check_file(path, seen_ids)

    names = sorted({c for path in chosen for c in headers[path.name].get("cards", [])})
    problems["card names"] = check_cards(names) if names and not offline else []
    readmes = [LIBRARY / "README.md", *sorted(TESTS.glob("**/README.md"))]
    texts = {p: p.read_text(encoding="utf-8") for p in [*library, *readmes]}
    if chosen == library:
        problems["the index"] = check_index(texts[readmes[0]], headers, seen_ids)
        problems["tests"] = check_tests(texts[TESTS / "README.md"])
        for path in readmes[1:]:
            problems["tests"] += [f"{path.parent.name}: {p}" for p in broken_links(path, texts[path])]
    for path, text in texts.items():
        unknown = sorted({rule for rule, sure in mentioned(text) if sure and rule not in seen_ids})
        if unknown:
            problems.setdefault(path, []).append(f"names rules that do not exist: {', '.join(unknown)}")

    for path in chosen:
        rules = sum(name == path.name for name in seen_ids.values())
        print(f"{'FAIL' if problems[path] else 'OK  '} {path.name}: {rules} rules, "
              f"{len(headers[path.name].get('cards', []))} cards{' (names not checked)' if offline else ''}")
    for where, found in problems.items():
        if found and (where not in library or where in chosen):
            print(f"\n{where.relative_to(ROOT) if isinstance(where, Path) else where}:")
            print("\n".join(f"  - {p}" for p in found))

    now = {"deck": version(DECK), "report": version(REPORT)}
    for field, current in now.items():
        old = [name for name, h in headers.items() if h.get(field) not in (None, current)]
        if old:
            print(f"\nNote: the {field} is now {current}, and these files were written for another version. "
                  f"Review their last section: {', '.join(old)}")
    last = {}
    for rule in seen_ids:
        topic, number = rule.rsplit("-", 1)
        last[topic] = max(last.get(topic, 0), int(number))
    print("\nNext free identifiers:", ", ".join(f"{t}-{n + 1}" for t, n in sorted(last.items())))
    return int(any(problems[p] for p in problems if p not in library or p in chosen))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

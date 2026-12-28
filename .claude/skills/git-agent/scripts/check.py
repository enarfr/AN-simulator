#!/usr/bin/env python3
"""Check a branch before it is pushed, and before it is merged.

    python3 .claude/skills/git-agent/scripts/check.py          before a push, after git add. Seconds, with plain Python
    python .claude/skills/git-agent/scripts/check.py --all     before a merge, with the packages of environment.yml

1. What the branch and the files of `git add` change in origin/main: private data, files that do not belong in the project
   and files that are too big. It says where the private data is, but does not print it.
2. The whole project: programs, notebooks and JSON files that cannot be read, marks of a conflict, broken links, a card
   list that is not the one of its JSON file, and the checker of the video rules.
3. With --all, the check programs of tests/, if the change can touch the simulator. They run on their own, one by one.

Exits with 1 if there is any problem. A note is not a problem, but the owner has to know it before the merge.
"""
import json
import os
import re
import subprocess
import sys
import time
import warnings
from collections import Counter
from fnmatch import fnmatch
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]

PRIVATE = {
    "a private key": r"-----BEGIN [A-Z ]*PRIVATE KEY",
    "a key or a token": r"\b(gh[opsur]_\w{30}|github_pat_\w{30}|sk-[\w-]{20}|AKIA[0-9A-Z]{16}\b|AIza[\w-]{35}\b|xox[abprs]-\w{10}|hf_\w{30})",
    "a password": r"(?i)(password|passwd|contraseña|secret|(api|auth|access)[_-]?(key|token))\w*[\"']?\s*[:=]\s*[\"'][^\"'\s]{6,}[\"']",
    "an email address": r"(?<![\w.+-])(?!git@|noreply@)[\w.+-]+@(?!example\.|users\.noreply\.)[\w-]+(\.[\w-]+)*\.[a-zA-Z]{2,}\b",
    "a personal folder": r"(?<!\w)(/home|/Users|[A-Z]:\\+Users)[/\\]+\w+",
}
FOREIGN = (".stignore", ".stfolder*", ".stversions*", "*.sync-conflict-*", "*~", "*.bak", "*.tmp", "*.pyc", ".env", "*/.env",
           "*__pycache__*", "*.ipynb_checkpoints*", ".claude/settings.local.json", "data/scryfall_raw.json")
BIG = 10_000_000                     # bytes
MANY = 10                            # deleted files
GAMES = "tests/run_time/games.csv"   # it changes with the rules of the simulator, and with the cards

problems, notes = [], []


def git(*args):
    return subprocess.run(["git", "-c", "core.quotepath=off", *args], cwd=ROOT, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", check=True).stdout


def read(path):
    return (ROOT / path).read_text(encoding="utf-8", errors="replace")


def added_lines(base):
    """The lines that the change adds, as (file, number, line)."""
    path = number = None
    for line in git("diff", "--cached", "--unified=0", "--no-color", "--no-ext-diff", base).split("\n"):
        if line.startswith("diff --git "):
            number = None
        elif line.startswith("@@"):
            number = int(re.match(r"@@ -\S+ \+(\d+)", line)[1])
        elif number is None and line.startswith("+++ "):
            path = line[4:].removeprefix("b/").rstrip("\t")
        elif number is not None and line.startswith("+"):
            yield path, number, line[1:]
            number += 1


def check_change(base):
    """What the change adds and removes. Returns the names of its files, also the ones that they had before."""
    lines = [line.split("\t") for line in git("diff", "--cached", "--name-status", "--find-renames", base).splitlines()]
    count = Counter({"A": "added", "D": "deleted", "R": "renamed"}.get(status[0], "modified") for status, *_ in lines)
    print("Files:", ", ".join(f"{n} {what}" for what, n in count.items()) or "no changes")
    for path in (paths[-1] for status, *paths in lines if status != "D"):
        if any(fnmatch(path, name) for name in FOREIGN):
            problems.append(f"{path}: does not belong in the project")
        if (ROOT / path).is_file() and (ROOT / path).stat().st_size > BIG:
            problems.append(f"{path}: {(ROOT / path).stat().st_size / 1e6:.0f} MB")
    for path, number, line in added_lines(base):
        problems.extend(f"{path}:{number}: it looks like {what}" for what, text in PRIVATE.items() if re.search(text, line))

    names = {path for _, *paths in lines for path in paths}
    if count["deleted"] >= MANY:
        notes.append(f"{count['deleted']} files are deleted, without counting the ones that change their name")
    if GAMES in names:
        notes.append("the games of the simulator change: the results of tests/ and manuals/ could be the ones of the old rules")
    if "data/decklist.txt" in names:
        notes.append("the deck changes: the results of tests/ and manuals/ could be the ones of the old deck")
    return names


def anchors(text):
    """The names that GitHub gives to the headings of a document."""
    count, names = Counter(), set()
    for heading in re.findall(r"^#{1,6} (.+)$", text, re.M):
        plain = re.sub(r"[`*]|<[^>]+>|\[([^\]]*)\]\([^)]*\)", r"\1", heading).lower()
        name = re.sub(r"[^\w\- ]", "", plain).replace(" ", "-")
        names.add(f"{name}-{count[name]}" if count[name] else name)
        count[name] += 1
    return names


def check_links(path, text):
    body = re.sub(r"```.*?```", "", text, flags=re.S)
    for link in re.findall(r"\]\(([^)\s]+)\)", body):
        if re.match(r"\w+:|<", link):
            continue
        file, _, anchor = link.partition("#")
        target = (ROOT / path).parent / file if file else ROOT / path
        if not target.exists():
            problems.append(f"{path}: broken link {link}")
        elif anchor and target.suffix == ".md" and anchor not in anchors(re.sub(r"```.*?```", "", read(target), flags=re.S)):
            problems.append(f"{path}: no heading for the link {link}")


def check_file(path):
    text = read(path)
    if re.search(r"^(<{7}|>{7}) ", text, re.M):
        problems.append(f"{path}: marks of a conflict")
    try:
        if path.endswith(".py"):
            compile(text, path, "exec", dont_inherit=True)
        elif path.endswith((".json", ".ipynb")):
            data = json.loads(text)
            if path.endswith(".ipynb") and any(o["output_type"] == "error" for c in data["cells"] for o in c.get("outputs", [])):
                problems.append(f"{path}: a cell ended with an error")
    except (SyntaxError, ValueError, KeyError, TypeError) as error:
        problems.append(f"{path}: cannot be read ({error})")
    if path.endswith(".md"):
        check_links(path, text)


def check_cards():
    """Do the JSON files have the cards of their lists, and does the deck have 99?"""
    try:
        sys.path.insert(0, str(ROOT))
        from lib.cards import CANDIDATE_CARDS, CANDIDATES, DECK_CARDS, DECKLIST, read_decklist
        for source, target in ((DECKLIST, DECK_CARDS), (CANDIDATES, CANDIDATE_CARDS)):
            built = json.loads(target.read_text(encoding="utf-8"))
            if read_decklist(source) != [{key: card[key] for key in ("quantity", "name", "tags")} for card in built]:
                problems.append(f"data/{target.name} is not the one of data/{source.name}: run python -m lib.cards")
        size = sum(c["quantity"] for c in read_decklist() if "Commander" not in c["tags"])
        if size != 99:
            problems.append(f"data/decklist.txt: {size} cards without the commander, and not 99")
    except Exception as error:                   # the files that it reads can be the ones that are wrong
        problems.append(f"the cards of data/ cannot be read ({error})")


def run(*program):
    """Run a program of the project. If it fails, its last lines are a problem."""
    start = time.time()
    done = subprocess.run([sys.executable, *program], cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                          env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
    print(f"{'right' if done.returncode == 0 else 'WRONG'}   {program[0]} ({time.time() - start:.0f} s)", flush=True)
    if done.returncode:
        problems.append(f"{program[0]}:\n    " + "\n    ".join(done.stdout.strip().splitlines()[-15:]))


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    warnings.simplefilter("ignore")
    changed = check_change(git("merge-base", "origin/main", "HEAD").strip())
    files = [f for f in git("ls-files", "-z").split("\0") if (ROOT / f).is_file()]
    for file in files:
        if not file.endswith((".pdf", ".png")):
            check_file(file)
    check_cards()
    print(f"The project has {len(files)} files")
    run(".claude/skills/video-to-rules/scripts/check_rules.py", "--offline")
    if "--all" in sys.argv:
        if any(re.match(r"(lib|data|tests)/|environment\.yml", f) and not f.endswith((".md", ".pdf", ".png")) for f in changed):
            for program in ["tests/run_time/run.py", *sorted(str(p.relative_to(ROOT)) for p in ROOT.glob("tests/*/check.py"))]:
                run(program)
        else:
            print("The change cannot touch the simulator, so the programs of tests/ are not needed")
    for line in [f"note      {n}" for n in notes] + [f"PROBLEM   {p}" for p in problems] + [f"Problems: {len(problems)}"]:
        print(line)
    sys.exit(bool(problems))

"""How much does the deck draw, and which cards do it?

    python tests/7.5_card_draw/run.py                 # all the versions, with 1,000,000 games each (about 11 minutes on 4 cores)
    python tests/7.5_card_draw/run.py 100000          # fewer games

It writes results.csv, with a line for each version of the deck or of the assumptions, cards.csv, with what each card draws, and groups.csv, with the
games of the deck divided by the draw cards that were cast and by the size of the opening hand. games.py plays the games, and engines.py has what each
card does and the assumptions. check.py repeats some of the numbers in other ways.
"""
import csv
import sys
import time
from pathlib import Path

import numpy as np

import games as g
from games import e, with_cards

HERE = Path(__file__).resolve().parent
N, SEED = 1_000_000, 2027                                # the seed is the one of tests/8.1_deck_changes
DONE, USEFUL4, HAND = g.pieces.DONE, g.pieces.USEFUL4, g.pieces.HAND
ANOTHER_BOMB = 4                                         # mana that is enough for the cheapest Bombs
LATER = e.SOURCES[1:]                                    # all but the five cheap draw cards
SPELLS = range(e.RHYSTIC, e.PORT)                        # the same without the two lands
ONLY_DRAW = e.SOURCES[e.RHYSTIC:e.CURSE]                 # and without the Bombs
IDOL, TOSKI, FROSTFANG, COUNTER = "Idol of Oblivion", "Toski, Bearer of Secrets", "Ohran Frostfang", "Counterspell"
# Cards that do not draw, and that leave their place to another one
PREDATION, CHRYSALIS, BEASTMASTER = "Ezuri's Predation", "Combine Chrysalis", "Somberwald Beastmaster"
# The deck without the five cheap draw cards, and the other cheap ones of tests/4.1_draw_ranking
NO_CHEAP = with_cards(*((name, None) for name in ("Gitaxian Probe", "Ponder", "Portent", "Preordain", "Serum Visions")))
OTHER_CHEAP = ("Abundant Harvest", "Elven Farsight", "Mishra's Bauble", "Urza's Bauble", "Sleight of Hand", "Opt", "Consider", "Commune with Beavers",
               "Careful Study", "Oath of Nissa", "Arcum's Astrolabe", "Adventurous Impulse", "Ancient Stirrings", "Commune with Dinosaurs",
               "Chromatic Star", "Brainstorm", "Seed of Hope", "Commune with Spirits", "Conjurer's Bauble", "Abundant Growth", "Insist",
               "Reach Through Mists", "Commune with Nature")
HARVEST = with_cards((IDOL, "Abundant Harvest"))
AS_84 = "the plan in the games of Test 8.4"              # there, only the five cheap cards draw
FIERCE, DENIAL = (IDOL, "Fierce Guardianship"), ("Fertile Ground", "Arcane Denial")                # what the owner changed after the test

# (part, version, what changes)
VERSIONS = [
    ("deck", "revision 2", {}),
    ("deck", "only the five cheap cards draw", dict(mute=LATER)),
    ("deck", "only the other cards draw, and five that do nothing take the places of the cheap ones", dict(deck=NO_CHEAP)),
    ("deck", "no card draws", dict(deck=NO_CHEAP, mute=LATER)),
    *(("without the draw of a card", name, dict(mute=(name,))) for name in LATER),
    *(("one more draw card", f"like {name}", dict(swap={PREDATION: name})) for name in ONLY_DRAW),
    ("one more draw card", "two more, like Toski and Ohran Frostfang", dict(swap={PREDATION: TOSKI, CHRYSALIS: FROSTFANG})),
    *(("a counterspell for a draw card", name, dict(swap={name: COUNTER})) for name in ONLY_DRAW),
    *(("a cheap draw card for Idol of Oblivion", name, dict(deck=with_cards((IDOL, name)))) for name in OTHER_CHEAP),
    (AS_84, "revision 2", dict(table=e.Table(plain=True))),
    (AS_84, "Abundant Harvest for Idol of Oblivion", dict(table=e.Table(plain=True), deck=HARVEST)),
    ("the changes of 1 January 2027", "Fierce Guardianship for Idol of Oblivion", dict(deck=with_cards(FIERCE))),
    ("the changes of 1 January 2027", "and Arcane Denial for Fertile Ground", dict(deck=with_cards(FIERCE, DENIAL))),
    ("counterspells", "6, one more", dict(swap={PREDATION: COUNTER})),
    ("counterspells", "7, two more", dict(swap={PREDATION: COUNTER, CHRYSALIS: COUNTER})),
    ("counterspells", "8, three more", dict(swap={PREDATION: COUNTER, CHRYSALIS: COUNTER, BEASTMASTER: COUNTER})),
    ("assumptions", "Rhystic Study gives a card every two rounds", dict(table=e.Table(rhystic=0.5))),
    ("assumptions", "Rhystic Study gives two cards in each round", dict(table=e.Table(rhystic=2.0))),
    ("assumptions", "Rhystic Study gives three cards in each round", dict(table=e.Table(rhystic=3.0))),
    ("assumptions", "a quarter of the attackers get through", dict(table=e.Table(connects=0.25))),
    ("assumptions", "three quarters of the attackers get through", dict(table=e.Table(connects=0.75))),
    ("assumptions", "the rivals block six attackers in each turn", dict(table=e.Table(blocked=6))),
    ("assumptions", "each creature and each draw card lasts another round 90% of the times", dict(table=e.Table(lasts=0.9))),
    ("assumptions", "each creature and each draw card lasts another round 80% of the times", dict(table=e.Table(lasts=0.8))),
    ("assumptions", "from turn 5 on, the Bombs go before the draw cards", dict(table=e.Table(stays=-100.0, at_once=-100.0))),
    ("assumptions", "from turn 5 on, the draw cards go before the Bombs", dict(table=e.Table(stays=100.0, at_once=100.0))),
    ("assumptions", "from turn 5 on, the mana of a counterspell in hand is not spent", dict(table=e.Table(hold=True))),
    ("assumptions", "from turn 5 on, the cheap draw cards only look for a counterspell, if there is none in hand", dict(table=e.Table(dig=True))),
    ("assumptions", "the same, with Abundant Harvest for Idol of Oblivion", dict(table=e.Table(dig=True), deck=HARVEST)),
    ("assumptions", "the Bombs give no mana", dict(table=e.Table(mana=False))),
]


def out_of_gas(rows):
    """[game, turn]: the turn ends with mana for another Bomb, and there is no card to cast in hand."""
    return (rows[:, :, e.SPARE] >= ANOTHER_BOMB) & (rows[:, :, e.TO_CAST] == 0)


def measure(out, rows):
    """The numbers of a version: means, medians and percentages of the games."""
    at, percent = (lambda turn: turn - g.FIRST), (lambda which: 100 * which.mean())
    plan, extra, seen, dry = out[:, DONE] <= 4, rows[:, :, e.EXTRA], rows[:, :, e.SEEN], out_of_gas(rows)
    return {
        "extra cards by turn 5": extra[:, at(5)].mean(), "extra cards by turn 6": extra[:, at(6)].mean(),
        "extra cards by turn 7": extra[:, at(7)].mean(), "extra cards by turn 7, median": np.median(extra[:, at(7)]),
        "games without extra cards by turn 6": percent(extra[:, at(6)] <= 0), "games without extra cards by turn 7": percent(extra[:, at(7)] <= 0),
        "games with 3 or more by turn 6": percent(extra[:, at(6)] >= 3), "games with 3 or more by turn 7": percent(extra[:, at(7)] >= 3),
        "out of gas on turn 5": percent(dry[:, at(5)]), "out of gas on turn 6": percent(dry[:, at(6)]),
        "out of gas on turn 7": percent(dry[:, at(7)]), "out of gas on turn 5, 6 or 7": percent(dry[:, at(5):].any(axis=1)),
        "cards seen by turn 6, median": np.median(seen[:, at(6)]), "cards seen by turn 7, median": np.median(seen[:, at(7)]),
        "cards seen by turn 7, mean": seen[:, at(7)].mean(),
        "a counterspell by turn 6": percent(rows[:, at(6), e.COUNTER]), "a counterspell by turn 7": percent(rows[:, at(7), e.COUNTER]),
        "a finisher by turn 6": percent(rows[:, at(6), e.FINISHER]), "a finisher by turn 7": percent(rows[:, at(7), e.FINISHER]),
        "Bombs cast by turn 7": rows[:, at(7), e.CAST].mean(), "creatures on turn 6, median": np.median(rows[:, at(6), e.CREATURES]),
        "plan success": percent(plan), "with cards left": percent(plan & (out[:, USEFUL4] >= 3)),
    }


def each_card(drawn, cast, results):
    """What each card draws. The last two columns are what the deck loses without it."""
    whole, rows = results["deck", "revision 2"], []
    for k, name in enumerate(e.SOURCES):
        row, when = {"card": name, "cards drawn in each game": f"{drawn[:, k].mean():.3f}"}, cast[:, k] <= g.LAST
        if k in SPELLS:
            row |= {"cast by turn 7": f"{100 * when.mean():.2f}", "turn, mean": f"{cast[when, k].mean():.2f}",
                    "cards drawn if it is cast, mean": f"{drawn[when, k].mean():.2f}", "median": f"{np.median(drawn[when, k]):.0f}"}
        if name in LATER:
            less = results["without the draw of a card", name]
            row |= {"extra cards that it adds": f"{whole['extra cards by turn 7'] - less['extra cards by turn 7']:.3f}",
                    "games out of gas that it saves": f"{less['out of gas on turn 5, 6 or 7'] - whole['out of gas on turn 5, 6 or 7']:.2f}"}
        rows.append(row)
    return rows


def groups(out, rows, cast):
    """The games of the deck, by the draw cards that were cast until turn 7 and by the cards of the opening hand."""
    extra, dry = rows[:, -1, e.EXTRA], out_of_gas(rows)[:, 1:].any(axis=1)
    many = np.minimum((cast[:, SPELLS] <= g.LAST).sum(axis=1), 4)
    found = [("draw cards cast by turn 7", f"{k} or more" if k == 4 else k, many == k) for k in range(5)]
    found += [("cards in the opening hand", k, out[:, HAND] == k) for k in (7, 6, 5, 4)]
    return [{"the games with": by, "how many": k, "share of the games": f"{100 * w.mean():.2f}", "extra cards by turn 7": f"{extra[w].mean():.3f}",
             "median": f"{np.median(extra[w]):.0f}", "without extra cards": f"{100 * (extra[w] <= 0).mean():.2f}",
             "out of gas on turn 5, 6 or 7": f"{100 * dry[w].mean():.2f}"} for by, k, w in found]


def write(name, rows):
    with open(HERE / name, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, max(rows, key=len), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main(n=N):
    start, results = time.time(), {}
    for part, name, change in VERSIONS:
        out, rows, drawn, cast = g.play(n, SEED, **change)
        results[part, name] = r = measure(out, rows)
        if part == AS_84:                                # without the new rules, there is nothing else to count
            results[part, name] = {k: r[k] for k in ("plan success", "with cards left")}
        if not change:
            deck = drawn, cast
            write("groups.csv", groups(out, rows, cast))
            print(f"error of the extra cards: {rows[:, -1, e.EXTRA].std() / n ** 0.5:.3f}; of the percentages, up to {50 / n ** 0.5:.2f} points")
        print(f"{part[:30]:30} {name[:68]:68} extra {r['extra cards by turn 7']:5.2f}   out of gas {r['out of gas on turn 5, 6 or 7']:5.1f}   "
              f"counterspell {r['a counterspell by turn 6']:4.1f} {r['a counterspell by turn 7']:4.1f}   plan {r['plan success']:5.2f}   "
              f"{time.time() - start:4.0f} s", flush=True)
    write("results.csv", [{"part": part, "version": name, **{k: f"{x:.3f}" for k, x in r.items()}} for (part, name), r in results.items()])
    write("cards.csv", each_card(*deck, results))
    print(f"done in {time.time() - start:.0f} s")


if __name__ == "__main__":
    main(*(int(x) for x in sys.argv[1:]))

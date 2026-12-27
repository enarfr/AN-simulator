"""
The figures of test-results.md. They are drawn by make_figures.py.

They read the tables that the tests leave in data/ and in tests/, so if a test is repeated they show its new results. Only Figure 3
needs to play: it asks the first simulator why the plan fails, because no test writes it down. It takes a few seconds.
"""
import csv
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(Path(__file__).resolve().parent)]
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

from drawing import (ACCENT, ACCENT_SOFT, BETTER, BLUES, FRAME, GRID, INK, LINE, NEUTRAL, SOFT, TYPE_COLOURS, WORSE, Sheet, figure, plt,
                     save)

TODAY, STUDY, PROPOSAL = "#8c8c8c", "#84b9f3", ACCENT    # the three decks that the document compares


def table(path):
    """The rows of a file of results, each one as a dictionary."""
    with open(ROOT / path, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def row(rows, **wanted):
    """The only row with these values. In the names of the columns, a space is written as an underscore."""
    found = [r for r in rows if all(r[k.replace("_", " ")] == v for k, v in wanted.items())]
    assert len(found) == 1, (wanted, len(found))
    return found[0]


def test7(version):
    """Plan success, with cards left, plan by turn 5 and second Bomb by turn 6 of a version of Test 7."""
    r = row(table("data/test7_report.csv"), version=version)
    return [float(r[k]) for k in ("T4", "T4g3", "T5", "B2")]


def changes():
    """The same four rates for each step of the ten changes, from today's deck on."""
    columns = ("plan success", "with cards left", "plan by turn 5", "second Bomb by turn 6")
    return [[float(r[k]) for k in columns] for r in table("tests/test_deck_changes/results.csv") if r["part"] == "steps"]


def points(ax, y, values, colours, size=70):
    """Several decks on the same line, joined by a thin one."""
    ax.plot([min(values), max(values)], [y, y], color="#d5d9de", linewidth=2, zorder=1)
    for value, colour in zip(values, colours):
        ax.scatter(value, y, s=size, color=colour, edgecolor="white", linewidth=1, zorder=3, clip_on=False)


def no_frame(ax, *sides):
    for side in sides or ("left", "bottom"):
        ax.spines[side].set_visible(False)


@figure("results-01-three-decks")
def three_decks(name):
    decks = [changes()[0], test7("4. Recommended"), changes()[-1]]
    labels = ("Plan success", "Success with\ncards left", "Plan done\nby turn 5", "Second Bomb\nby turn 6")
    fig, ax = plt.subplots(figsize=(7.6, 2.75))
    for k in range(4):
        values = [deck[k] for deck in decks]
        points(ax, -k, values, (TODAY, STUDY, PROPOSAL), 95)
        for value, weight in zip(values, ("normal", "normal", "bold")):
            ax.annotate(f"{value:.1f}", (value, -k), (0, 8), textcoords="offset points", ha="center", size=8.5, weight=weight)
    ax.set(xlim=(40, 95), ylim=(-3.5, 0.6), xlabel="Percentage of games")
    ax.set_yticks([0, -1, -2, -3], labels, color=INK)
    ax.grid(axis="x")
    no_frame(ax)
    handles = [ax.scatter([], [], s=70, color=c, label=s) for c, s in ((TODAY, "Today's deck and hands"), (STUDY, "Test 7's deck and hands"),
                                                                      (PROPOSAL, "The proposal: ten changes"))]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.12, 1.0), ncols=3, handletextpad=0.2, columnspacing=1.6)
    fig.tight_layout(rect=(0, 0, 1, 0.91))
    save(fig, name)


@figure("results-02-the-story")
def the_story(name):
    steps = changes()
    lands = test7("Four untapped lands")
    after = [test7("Today"), test7("1. New deck"), test7("4. Recommended"), lands, steps[-1]]
    rows = [(2, "What stops the plan today?", "Most failures lack a land. Nearly all the others lack a Bomb.", "Tests 2 and 4", after[0],
             "today"),
            (3, "How many cards of each type?", "Fewer ramp pieces, more Bombs, and one more land.",
             "Test 7, land_count, landfall_ramp, ramp_draw_split, mana_curve,\ntemplates, interaction_swaps, overlap_cards", after[1],
             "with new numbers"),
            (4, "Which hands are worth keeping?", "The ones that leave cards to play. A slow hand is better than a small one.",
             "Tests 1, 3, 5 and 7, glue_cards", after[2], "and new hands"),
            (5, "What do colours and tapped lands cost?", "About 8 points. Four better lands win back half of them.", "color_sources",
             after[3], "and four lands"),
            (6, "Which cards come in, and which leave?", "Ten changes. What matters most in a new Bomb is that it costs 4 mana.",
             "Test 6, one_mana_draw, draw_ranking, bomb_ranking,\nexpensive_cards, deck_changes, new_categories", after[4],
             "the proposal"),
            (7, "What is still open?", "Which changes to make, how many ramp pieces, and what protection is worth.", "", None, "")]
    s = Sheet(760, 522)
    s.text(20, 14, "THE QUESTION, THE ANSWER AND ITS TESTS", size=8, color=SOFT, weight="bold")
    s.text(622, 14, "PLAN SUCCESS, AND", size=8, color=SOFT, weight="bold", ha="center")
    s.text(622, 27, "WITH CARDS LEFT", size=8, color=SOFT, weight="bold", ha="center")
    y = 40
    for k, (number, question, answer, tests, rates, note) in enumerate(rows):
        tall = 80 if "\n" in tests else 68 if tests else 52
        s.shape(20, y, 494, tall, ACCENT_SOFT if number == 7 else FRAME, LINE, radius=6, width=0.8)
        s.badge(40, y + 20, number)
        s.text(58, y + 20, question, size=9.5, weight="bold")
        s.text(58, y + 38, answer, size=8.5)
        if tests:
            s.text(58, y + (61 if "\n" in tests else 55), tests, size=7.6, color=SOFT)
        if rates:
            s.shape(538, y + tall / 2 - 22, 168, 44, "#ffffff", PROPOSAL if k == 4 else "#c9d2dc", radius=6, width=1.4 if k == 4 else 0.9)
            s.text(622, y + tall / 2 - 7, f"{rates[0]:.1f}%  ·  {rates[1]:.1f}%", size=10, weight="bold", ha="center")
            s.text(622, y + tall / 2 + 11, note, size=7.8, color=SOFT, ha="center")
            s.arrow((514, y + tall / 2), (538, y + tall / 2))
        if k:
            s.arrow((40, y - 11), (40, y + 1))
        y += tall + 11
    s.save(name)


def why_the_plan_fails():
    """What is missing in the games that fail, in the first simulator: in how many of each hundred games. A run of its own,
    because no test stores it. It prints them for another program."""
    import numpy as np
    from lib.simulation import CARD_TYPE_MAP, play_games
    plan = [np.array(t, dtype=np.uint8) for t in ([1, 4], [1, 2], [1], [1, 3])]
    deck = np.repeat(np.array((1, 2, 3, 4, 0), dtype=np.uint8), (36, 15, 17, 5, 26))      # the order of the notebooks
    won, turn, step, _ = play_games(1_000_000, deck, 2, 1, 0, 0, plan, 5, tuple(CARD_TYPE_MAP[c] for c in "ORDBL"), 2026)
    lost = ~won.astype(bool)
    print(json.dumps({"plan": 100 * float(won.mean()), **{f"{t + 1}, {plan[t][o]}": 100 * float((lost & (turn == t) & (step == o)).mean())
                                                          for t, o in ((0, 0), (1, 0), (1, 1), (2, 0), (3, 0), (3, 1))}}))


@figure("results-03-what-stops-the-plan")
def what_stops_the_plan(name):
    program = subprocess.run([sys.executable, __file__, "why"], stdout=subprocess.PIPE, text=True, check=True,
                             env={**os.environ, "NUMBA_DISABLE_JIT": "0"})
    why = json.loads(program.stdout)
    print("   ", {k: round(v, 2) for k, v in why.items()})
    best = row(table("data/test3_results.csv"), priority="ORDBL")
    allowed = [float(best[f"mull_{k}"]) for k in range(6)]
    fig, (left, right) = plt.subplots(1, 2, figsize=(7.6, 2.7), width_ratios=(1, 1.15))
    left.bar(range(6), allowed, width=0.62, color=[STUDY] * 5 + [ACCENT])
    for k, value in enumerate(allowed):
        left.annotate(f"{value:.1f}", (k, value), (0, 3), textcoords="offset points", ha="center", weight="bold" if k == 5 else "normal")
    left.set(ylim=(0, 72), title="Mulligans help, but only up to a point", xlabel="Maximum number of mulligans", ylabel="Plan success (%)")
    left.set_xticks(range(6))
    left.grid(axis="y")
    no_frame(left, "left")
    missing = [("The plan works", why["plan"], ACCENT), ("The fourth land is missing", why["4, 1"], TYPE_COLOURS["Land"]),
               ("The third land is missing", why["3, 1"], TYPE_COLOURS["Land"]), ("There is no Bomb", why["4, 3"], TYPE_COLOURS["Bomb"]),
               ("Something else, on turns 1 and 2", why["1, 1"] + why["2, 1"] + why["2, 2"], TYPE_COLOURS["Other"])]
    for k, (label, value, colour) in enumerate(missing):
        right.barh(-k, value, height=0.62, color=colour)
        right.annotate(f"{value:.1f}", (value, -k), (4, 0), textcoords="offset points", va="center", weight="bold" if k == 0 else "normal")
    right.set_yticks([-k for k in range(5)], [m[0] for m in missing], color=INK)
    right.set(xlim=(0, 70), title="How the games end", xlabel="Percentage of games, with up to 5 mulligans")
    right.grid(axis="x")
    no_frame(right, "bottom")
    fig.tight_layout(w_pad=2)
    save(fig, name)


@figure("results-04-one-more-card")
def one_more_card(name):
    today = {"L": ("Land", 36), "B": ("Bomb", 17), "D": ("Draw", 5), "R": ("Ramp", 15)}
    rows = table("data/test4_results.csv")
    fig, ax = plt.subplots(figsize=(7.6, 3.1))
    shifts = {"Draw": 5, "Ramp": -6}
    for letter, (kind, now) in today.items():
        line = [(int(r["value"]) - now, float(r["marginal_gain_to_next"])) for r in rows if r["variable"] == letter and
                r["marginal_gain_to_next"] not in ("", "nan")]
        ax.plot(*zip(*line), color=TYPE_COLOURS[kind], marker="o", markersize=4.5, markeredgecolor="white", markeredgewidth=0.7)
        x, y = line[-1]
        ax.annotate(kind, (x, y), (8, shifts.get(kind, 0)), textcoords="offset points", va="center", weight="bold", size=9)
        here = dict(line)[0]
        ax.annotate(f"+{here:.1f}", (0, here), (5, -14 if kind == "Ramp" else 7), textcoords="offset points", weight="bold")
    ax.axvline(0, color=LINE, linewidth=1, linestyle="--", zorder=1)
    ax.annotate("today's deck", (0, 2.95), (5, 0), textcoords="offset points", color=SOFT, va="center")
    ax.set(xlim=(-7.6, 10.4), ylim=(0, 3.1), xlabel="Cards of that type, compared with today's deck", ylabel="Points that one more card adds")
    ax.set_xticks(range(-6, 10, 2), [f"{k:+d}" if k else "0" for k in range(-6, 10, 2)])
    ax.grid(axis="y")
    no_frame(ax, "left")
    fig.tight_layout()
    save(fig, name)


BLUE = LinearSegmentedColormap.from_list("blues", ("#f3f8fe",) + BLUES)


def cells(ax, values, columns, rows, colour, edges=(), size=6.6):
    """A table with coloured cells. `values` is {(column, row): number}, and `edges` the cells that get a frame."""
    for (c, r), value in values.items():
        rgb = colour(value)
        x, y = columns.index(c), rows.index(r)
        ax.add_patch(plt.Rectangle((x - 0.5, y - 0.5), 1, 1, facecolor=rgb, edgecolor="white", linewidth=1))
        dark = 0.299 * rgb[0] + 0.587 * rgb[1] + 0.114 * rgb[2] < 0.55
        ax.text(x, y - 0.03, f"{value:.1f}" if size < 7.5 else f"{value:.0f}", ha="center", va="center", size=size,
                color="white" if dark else INK)
    for (c, r), edge, width in edges:
        ax.add_patch(plt.Rectangle((columns.index(c) - 0.5, rows.index(r) - 0.5), 1, 1, facecolor="none", edgecolor=edge, linewidth=width,
                                   zorder=5))
    ax.set(xlim=(-0.55, len(columns) - 0.45), ylim=(-0.55, len(rows) - 0.45))
    ax.set_xticks(range(len(columns)), columns)
    ax.set_yticks(range(len(rows)), rows)
    no_frame(ax)


@figure("results-05-lands-and-ramp")
def lands_and_ramp(name):
    rows = [r for r in table("data/test7_grid.csv") if r["described as"] == "real decklist"]
    lands, ramp = list(range(32, 44)), list(range(7, 17))
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.35))
    for ax, metric, title in ((axes[0], "T4", "Plan success (%)"), (axes[1], "T4g3", "Success with cards left (%)")):
        values = {tuple(map(int, r["deck"].split("/")[:2])): float(r[metric]) for r in rows}
        low, high = min(values.values()), max(values.values())
        best = max(values, key=values.get)
        cells(ax, values, lands, ramp, lambda v: BLUE((v - low) / (high - low)), [((36, 15), INK, 1.6), ((37, 11), "#f47230", 2)], 6.1)
        ax.set(xlabel="Lands", ylabel="Ramp pieces")
        ax.set_title(title, pad=6)
        print("   ", metric, "best", best, values[best], "today", values[36, 15], "37/11", values[37, 11])
    handles = [plt.Rectangle((0, 0), 1, 1, facecolor="none", edgecolor=c, linewidth=w) for c, w in ((INK, 1.6), ("#f47230", 2))]
    fig.legend(handles, ["Today: 36 lands and 15 ramp pieces", "Test 7: 37 lands and 11 ramp pieces"], loc="lower center", ncols=2,
               handlelength=1.2, handleheight=1.1)
    fig.tight_layout(rect=(0, 0.07, 1, 1), w_pad=1.5)
    save(fig, name)


@figure("results-06-how-games-end")
def how_games_end(name):
    versions = [("Today's deck\nand hands", "Today"), ("1. New numbers\nof cards", "1. New deck"),
                ("2. Put back ramp\nand lands first", "2. Put back ramp first"), ("3. Ask for a Bomb\nwith 7 cards", "3. Ask for a Bomb"),
                ("4. Accept small\nhands without ramp", "4. Recommended")]
    parts = [("success, 3+ cards", "Plan done, with cards left", "#1757ac"), ("success, 0-2 cards", "Plan done, with fewer cards", "#84b9f3"),
             ("no Bomb", "No Bomb in hand", "#f47230"), ("no mana for the Bomb", "No mana for the Bomb", "#f9b98d"),
             ("no commander", "No commander on turn 3", "#b9bec4")]
    rows = table("data/test7_report.csv")
    fig, ax = plt.subplots(figsize=(7.6, 2.9))
    for k, (_label, version) in enumerate(versions):
        r, x = row(rows, version=version), 0
        for column, _name, colour in parts:
            value = float(r[column])
            ax.barh(-k, value, left=x, height=0.66, color=colour, edgecolor="white", linewidth=1.4)
            ax.text(x + value / 2, -k - 0.02, f"{value:.1f}", ha="center", va="center", size=8,
                    color="white" if colour == "#1757ac" else INK, weight="bold" if column.endswith("3+ cards") else "normal")
            x += value
    ax.set_yticks([-k for k in range(5)], [v[0] for v in versions], color=INK)
    ax.set(xlim=(0, 100), xlabel="Percentage of games")
    no_frame(ax)
    fig.legend([plt.Rectangle((0, 0), 1, 1, color=c) for _c, _n, c in parts], [n for _c, n, _co in parts], loc="upper center", ncols=5,
               handlelength=0.9, handleheight=0.9, columnspacing=1.0, handletextpad=0.4, fontsize=7.8)
    fig.tight_layout(rect=(0, 0, 1, 0.92))
    save(fig, name)


@figure("results-07-which-hands")
def which_hands(name):
    rows = table("data/test7_hands.csv")
    again = float(row(rows, bomb="Mulligan")["T4g3 if kept"])
    norm = TwoSlopeNorm(again, 0, 85)
    colours = LinearSegmentedColormap.from_list("diverging", (WORSE, "#f6a9a5", NEUTRAL, "#84b9f3", BETTER))
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.75))
    for ax, bomb, title in ((axes[0], "With a Bomb", "With a Bomb"), (axes[1], "Without a Bomb", "Without a Bomb")):
        these = [r for r in rows if r["bomb"] == bomb and int(r["lands"]) < 7]
        values = {(int(r["lands"]), int(r["ramp"])): float(r["T4g3 if kept"]) for r in these}
        cells(ax, values, list(range(7)), list(range(5)), lambda v: colours(norm(v)), (), 8.5)
        kept = {(int(r["lands"]), int(r["ramp"])) for r in these if r["kept by the rule"] == "1"}
        for x, y in kept:                               # a line around the hands that are kept
            for (dx, dy), (a, b) in {(-1, 0): ((-.5, -.5), (-.5, .5)), (1, 0): ((.5, .5), (-.5, .5)), (0, -1): ((-.5, .5), (-.5, -.5)),
                                     (0, 1): ((-.5, .5), (.5, .5))}.items():
                if (x + dx, y + dy) not in kept:
                    ax.plot([x + a[0], x + a[1]], [y + b[0], y + b[1]], color=INK, linewidth=2, zorder=6, solid_capstyle="projecting")
        ax.set(xlabel="Lands in hand", ylabel="Ramp pieces in hand")
        ax.set_title(title, pad=6)
    print(f"    a mulligan is worth {again:.1f}")
    fig.tight_layout(w_pad=1.5)
    save(fig, name)


@figure("results-08-lands-of-the-deck")
def lands_of_the_deck(name):
    rows = sorted(table("data/test7_lands.csv"), key=lambda r: float(r["plan success"]))
    first = "land, in place of a Forest"
    how = {"tapped": "always enters tapped", "untapped with a type in hand": "may enter tapped", "untapped with 2+ other lands": "may enter tapped",
           "untapped with a type in play": "may enter tapped", "untapped": ""}
    fig, ax = plt.subplots(figsize=(7.6, 3.5))
    for k, r in enumerate(rows):
        value, y = float(r["plan success"]), len(rows) - k
        ax.barh(y, value, height=0.64, color=BETTER if value > 0 else WORSE)
        ax.annotate(f"{value:+.1f}", (value, y), (4 if value >= 0 else -4, 0), textcoords="offset points", va="center",
                    ha="left" if value >= 0 else "right")
        notes = [how[r["enters"]], {"GU": "makes both colours", "-": "colourless", "G": "", "U": ""}[r["makes"]]]
        ax.text(1.68, y, ", ".join(n for n in notes if n), va="center", size=7.6, color=SOFT)
    ax.axvline(0, color=LINE, linewidth=1)
    ax.set_yticks(range(len(rows), 0, -1), [r[first] for r in rows], color=INK)
    ax.set(xlim=(-1.75, 3.2), ylim=(0.4, len(rows) + 0.6), xlabel="Points of plan success, compared with a Forest in the same place")
    ax.xaxis.set_label_coords(0.355, -0.1)
    ax.set_xticks([-1.5, -1, -0.5, 0, 0.5, 1, 1.5], ["−1.5", "−1", "−0.5", "0", "+0.5", "+1", "+1.5"])
    for text in ax.texts:
        text.set_text(text.get_text().replace("-", "−"))
    ax.grid(axis="x")
    no_frame(ax)
    fig.tight_layout()
    save(fig, name)


@figure("results-09-draw-cards")
def draw_cards(name):
    rows = [r for r in table("tests/test_draw_ranking/results.csv") if r["part"] == "3"]
    rows.sort(key=lambda r: -float(r["plan success, if in hand"]))
    deck = {"Ponder", "Preordain", "Opt", "Brainstorm", "Gitaxian Probe"}
    fig, ax = plt.subplots(figsize=(7.6, 5.6))
    for k, r in enumerate(rows):
        plan, left = float(r["plan success, if in hand"]), float(r["with cards left, if in hand"])
        points(ax, -k, (left, plan), (STUDY, ACCENT), 42)
        ax.annotate(f"{plan:.1f}", (plan, -k), (7, 0), textcoords="offset points", va="center", size=8)
    ax.set_yticks([-k for k in range(len(rows))], [r["card"] for r in rows], color=INK)
    for label in ax.get_yticklabels():
        if label.get_text() in deck:
            label.set_weight("bold")
    ax.axvline(0, color=LINE, linewidth=1, zorder=0)
    ax.set_xticks(range(-5, 16, 5), ["−5", "0", "+5", "+10", "+15"])
    ax.set(xlim=(-5, 16), ylim=(-len(rows) + 0.4, 0.7), xlabel="Points that the card adds in the games where it is in hand on turn 1")
    ax.grid(axis="x")
    no_frame(ax)
    handles = [ax.scatter([], [], s=42, color=c, label=s) for c, s in ((STUDY, "Success with cards left"), (ACCENT, "Plan success"))]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.2, 1.0), ncols=2, handletextpad=0.2)
    fig.text(0.975, 0.977, "In bold, the five in today's deck", ha="right", va="center", size=8, color=SOFT)
    fig.tight_layout(rect=(0, 0, 1, 0.965))
    save(fig, name)


@figure("results-10-bombs")
def bombs(name):
    rows = [r for r in table("tests/test_bomb_ranking/results.csv") if r["group"] == "main"][:25]
    fig, ax = plt.subplots(figsize=(7.6, 5.1))
    for k, r in enumerate(rows):
        value, inside = float(r["pressure"]), r["in the deck"] == "yes"
        ax.barh(-k, value, height=0.66, color=TYPE_COLOURS["Bomb"] if inside else "#c4c9cf")
        ax.annotate(f"{value:.1f}", (value, -k), (4, 0), textcoords="offset points", va="center", size=8)
    ax.set_yticks([-k for k in range(len(rows))], [f"{r['card']}  ({r['mana paid']})" for r in rows], color=INK)
    ax.set(xlim=(0, 44), ylim=(-len(rows) + 0.4, 0.7), xlabel="Pressure")
    ax.grid(axis="x")
    no_frame(ax)
    fig.legend([plt.Rectangle((0, 0), 1, 1, color=c) for c in (TYPE_COLOURS["Bomb"], "#c4c9cf")], ["In today's deck", "Not in the deck"],
               loc="lower right", bbox_to_anchor=(0.97, 0.15), handlelength=0.9, handleheight=0.9, frameon=True, facecolor="white", framealpha=1,
               edgecolor="white")
    fig.text(0.965, 0.135, "In brackets, the mana paid", ha="right", va="center", size=8, color=SOFT,
             bbox=dict(facecolor="white", edgecolor="none", pad=2))
    fig.tight_layout()
    save(fig, name)


@figure("results-11-expensive-cards")
def expensive_cards(name):
    rows = {r["what"]: r for r in table("tests/test_expensive_cards/results.csv") if r["deck"] == "today"}
    turns = range(4, 9)
    fig, ax = plt.subplots(figsize=(7.6, 2.9))
    ax.axvspan(5.75, 7.25, color="#f1f4f7", zorder=0)
    ax.text(6.5, 5, "the games are decided here", ha="center", va="center", color=SOFT, size=8)
    for mana, colour in zip((5, 6, 7, 8), BLUES[1:]):
        line = [float(rows[f"{mana} mana or more"][f"turn {t}"]) for t in turns]
        ax.plot(turns, line, color=colour, marker="o", markersize=6, markeredgecolor="white", markeredgewidth=0.8)
        ax.annotate(f"{mana} mana", (8, line[-1]), (9, 0), textcoords="offset points", va="center", weight="bold")
        for t in (6, 7):
            ax.annotate(f"{line[t - 4]:.0f}", (t, line[t - 4]), (0, 6), textcoords="offset points", ha="center", size=8)
    ax.set(xlim=(3.8, 8.6), ylim=(0, 106), xlabel="By turn", ylabel="Games with at least that much mana (%)")
    ax.set_xticks(list(turns))
    ax.set_yticks(range(0, 101, 20))
    ax.grid(axis="y")
    no_frame(ax, "left")
    fig.tight_layout()
    save(fig, name)


@figure("results-12-ten-changes")
def ten_changes(name):
    steps = changes()
    labels = ["Today", "1. Test 7's\nhands", "2. Four lands that\nenter untapped", "3. Two expensive\nthreats become\n4-mana Bombs",
              "4. Two ramp pieces\nbecome a 4-mana\nBomb and a Forest", "5. Two answers\nbecome 4-mana\nBombs"]
    fig, ax = plt.subplots(figsize=(7.6, 3.2))
    for column, colour, text, above in ((0, ACCENT, "Plan success", 9), (1, STUDY, "With cards left", 9)):
        line = [s[column] for s in steps]
        ax.plot(range(6), line, color=colour, marker="o", markersize=8, markeredgecolor="white", markeredgewidth=1)
        for k, value in enumerate(line):
            ax.annotate(f"{value:.1f}", (k, value), (0, above), textcoords="offset points", ha="center",
                        weight="bold" if k in (0, 5) else "normal")
        ax.annotate(text, (5, line[-1]), (11, 0), textcoords="offset points", va="center", weight="bold")
    ax.set(xlim=(-0.35, 6.05), ylim=(40, 81), ylabel="Percentage of games")
    ax.set_xticks(range(6), labels, color=INK, size=7.8)
    ax.grid(axis="y")
    no_frame(ax, "left")
    fig.tight_layout()
    save(fig, name)


if __name__ == "__main__" and "why" in sys.argv:
    why_the_plan_fails()

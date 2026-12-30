"""
The figures of test-results.md. They are drawn by make_figures.py.

They read the tables that the tests leave in their folders of tests/, so if a test is repeated they show its new results.
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(Path(__file__).resolve().parent)]
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

from drawing import (ACCENT, ACCENT_SOFT, BETTER, BLUES, FRAME, INK, LINE, NEUTRAL, SOFT, TYPE_COLOURS, WORSE, Sheet, figure, plt,
                     save)

TESTS = ROOT / "tests"
SECOND = "#84b9f3"                                       # success with cards left, next to plan success in the accent colour
WHY = {"fails: no commander on turn 3": "#8f9bab", "fails: no Bomb": TYPE_COLOURS["Bomb"], "fails: no mana for the Bomb": "#d2b400"}
WHY_TEXT = {"fails: no commander on turn 3": "No commander on turn 3", "fails: no Bomb": "No Bomb in hand",
            "fails: no mana for the Bomb": "No mana for the Bomb"}
STEPS = ("1. Today", "2. The opening\nhand", "3. The lands", "4. Turn 1:\ndraw cards", "5. Turn 2:\nramp", "6. Turn 4:\nBombs",
         "7. Turns 5 to 7:\nanswers", "8. Final deck:\n38 lands")


def table(path):
    """The rows of a file of results, each one as a dictionary."""
    with open(TESTS / path, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def row(rows, **wanted):
    """The only row with these values. In the names of the columns, a space is written as an underscore."""
    found = [r for r in rows if all(r[k.replace("_", " ")] == v for k, v in wanted.items())]
    assert len(found) == 1, (wanted, len(found))
    return found[0]


def steps(part="steps"):
    """The deck after each step, or after each change with part="order", from today's on."""
    return [r for r in table("8.1_deck_changes/results.csv") if r["part"] == part]


def points(ax, y, values, colours, size=70):
    """Several values on the same line, joined by a thin one."""
    ax.plot([min(values), max(values)], [y, y], color="#d5d9de", linewidth=2, zorder=1)
    for value, colour in zip(values, colours):
        ax.scatter(value, y, s=size, color=colour, edgecolor="white", linewidth=1, zorder=3, clip_on=False)


def no_frame(ax, *sides):
    for side in sides or ("left", "bottom"):
        ax.spines[side].set_visible(False)


def two_lines(ax, rows, marked, size=8):
    """Plan success and success with cards left along the versions of a deck. `marked` are the ones that have their value written."""
    for column, colour, text in (("plan success", ACCENT, "Plan success"), ("with cards left", SECOND, "With cards left")):
        line = [float(r[column]) for r in rows]
        ax.plot(range(len(line)), line, color=colour, marker="o", markersize=size, markeredgecolor="white", markeredgewidth=1)
        for k in marked:
            ax.annotate(f"{line[k]:.1f}", (k, line[k]), (0, 8), textcoords="offset points", ha="center",
                        weight="bold" if k in (0, len(line) - 1) else "normal")
        ax.annotate(text, (len(line) - 1, line[-1]), (11, 0), textcoords="offset points", va="center", weight="bold")
    ax.grid(axis="y")
    no_frame(ax, "left")


@figure("results-01-the-steps")
def the_steps(name):
    fig, ax = plt.subplots(figsize=(7.6, 3.1))
    two_lines(ax, steps(), range(8))
    ax.set(xlim=(-0.35, 8.4), ylim=(40, 88), ylabel="Percentage of games")
    ax.set_xticks(range(8), STEPS, color=INK, size=7.2)
    fig.tight_layout()
    save(fig, name)


@figure("results-02-the-tests")
def the_tests(name):
    rows = [("The starting point", "What stops the plan today?", ("1.1  Mulligans, and what is missing", "1.2  One more card of each type"),
             ("2.1  The best numbers of each type",)),
            ("The opening hand", "Which hands are worth keeping?", ("2.1  The hands that leave cards",),
             ("2.2  What goes to the bottom first", "2.3  The same rule for every hand", "2.4  What the bad hands lack")),
            ("The lands", "Which ones, and how many?", ("3.1  Colours and tapped lands", "3.2  How many lands"), ()),
            ("Turn 1: the draw cards", "Which ones are the best?", ("4.1  Ranking of draw cards",),
             ("4.2  Cards that only scry", "4.3  What the five of the deck add")),
            ("Turn 2: the ramp", "Which pieces, and how many?", ("5.1  Ranking of ramp pieces", "5.2  Landfall, and how many pieces"),
             ("5.3  Ramp or draw",)),
            ("Turn 4: the Bombs", "Which ones come in, and what leaves?", ("6.1  Ranking of Bombs", "6.2  Expensive cards"),
             ("6.3  The curve",)),
            ("Turns 5 to 7: the answers", "How many does the deck need?", ("7.1  How many answers",),
             ("7.2  What takes their places", "7.3  Cards with two jobs")),
            ("The final deck", "Which changes add the most?", ("8.1  The 19 changes, in order", "8.2  Spells that are also lands"), ())]
    s = Sheet(760, 566)
    for x, text in ((58, "THE MOMENT, AND ITS QUESTION"), (330, "TESTS THAT DECIDE"), (548, "TESTS THAT SUPPORT")):
        s.text(x, 14, text, size=8, color=SOFT, weight="bold")
    y = 28
    for k, (moment, question, decide, support) in enumerate(rows, 1):
        lines = max(len(decide), len(support), 2)
        tall = 26 + 15 * lines
        s.shape(20, y, 720, tall, ACCENT_SOFT if k == 8 else FRAME, LINE, radius=6, width=0.8)
        s.badge(40, y + tall / 2, k)
        s.text(58, y + tall / 2 - 9, moment, size=9.5, weight="bold")
        s.text(58, y + tall / 2 + 9, question, size=8.5)
        for x, tests, weight in ((330, decide, "bold"), (548, support, "normal")):
            top = y + tall / 2 - 7.5 * (len(tests) - 1)
            for n, test in enumerate(tests):
                s.text(x, top + 15 * n, test, size=8.2, weight=weight, inside=(x, y, 740 - x if x > 500 else 212, tall))
        if k > 1:
            s.arrow((40, y - 9), (40, y + 1))
        y += tall + 9
    s.save(name)


@figure("results-03-what-stops-the-plan")
def what_stops_the_plan(name):
    rows = [r for r in table("1.1_mulligan_count/results.csv") if r["part"] == "mulligans"]
    fig, (left, right) = plt.subplots(1, 2, figsize=(7.6, 2.8), width_ratios=(1, 1.1))
    for column, colour in (("plan success", ACCENT), ("with cards left", SECOND)):
        line = [float(r[column]) for r in rows]
        left.plot(range(6), line, color=colour, marker="o", markersize=7, markeredgecolor="white", markeredgewidth=1)
        for k, value in enumerate(line):                # the first label goes below, because the line goes up from there
            left.annotate(f"{value:.1f}", (k, value), (0, 7 if k else -15), textcoords="offset points", ha="center",
                          weight="bold" if k == 5 else "normal")
    left.set(ylim=(30, 70), xlim=(-0.4, 5.4), xlabel="Maximum number of mulligans")
    left.set_title("Plan success and with cards left (%)", pad=8)
    left.set_xticks(range(6))
    left.annotate("Plan success", (2, 60.7), (6, -13), textcoords="offset points", weight="bold", size=8)
    left.annotate("With cards left", (2, 46.3), (6, -14), textcoords="offset points", weight="bold", size=8)
    left.grid(axis="y")
    no_frame(left, "left")
    today = rows[-1]
    plan, cards = float(today["plan success"]), float(today["with cards left"])
    ends = [("Plan done, with cards left", cards, ACCENT), ("Plan done, with fewer cards", plan - cards, SECOND)]
    ends += [(WHY_TEXT[k], float(today[k]), WHY[k]) for k in WHY]
    for k, (label, value, colour) in enumerate(ends):
        right.barh(-k, value, height=0.62, color=colour)
        right.annotate(f"{value:.1f}", (value, -k), (4, 0), textcoords="offset points", va="center", weight="bold" if k == 0 else "normal")
    right.set_yticks([-k for k in range(5)], [e[0] for e in ends], color=INK)
    right.set(xlim=(0, 54), xlabel="Percentage of games, with up to 5 mulligans")
    right.set_title("How the games end", pad=8)
    right.grid(axis="x")
    no_frame(right, "bottom")
    fig.tight_layout(w_pad=2)
    save(fig, name)


@figure("results-04-one-more-card")
def one_more_card(name):
    kinds = {"Bomb of 4 mana": ("4-mana Bomb", TYPE_COLOURS["Bomb"]), "Bomb of 5 mana": ("5-mana Bomb", "#f9b98d"),
             "land (Forest, Island, Forest...)": ("Land", TYPE_COLOURS["Land"]), "draw card (like Preordain)": ("Draw card", TYPE_COLOURS["Draw"]),
             "ramp piece (like Rampant Growth)": ("Ramp piece", TYPE_COLOURS["Ramp"])}
    rows = table("1.2_one_more_card/results.csv")
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.1))
    for ax, column, title in ((axes[0], "gain in plan success", "Points of plan success"), (axes[1], "gain with cards left", "Points with cards left")):
        for card, (label, colour) in kinds.items():
            line = [float(r[column]) for r in rows if r["card"] == card]
            ax.plot(range(9), line, color=colour, marker="o", markersize=4.5, markeredgecolor="white", markeredgewidth=0.7)
            ax.annotate(label, (8, line[-1]), (8, 0), textcoords="offset points", va="center", weight="bold", size=8)
        ax.axhline(0, color=LINE, linewidth=1, zorder=1)
        ax.set(xlim=(-0.3, 10.6), xlabel="Others that become a card of that type")
        ax.set_title(title, pad=8)
        ax.set_xticks(range(0, 9, 2))
        ax.grid(axis="y")
        no_frame(ax, "left")
    for ax in axes:
        ax.set_yticks(ax.get_yticks(), [f"{t:+.0f}".replace("-", "−") if t else "0" for t in ax.get_yticks()])
    axes[0].set_ylim(0, 14.5)
    axes[1].set_ylim(-7.5, 10)
    fig.tight_layout(w_pad=1.5)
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
    rows = [r for r in table("2.1_deck_optimization/grid.csv") if r["described as"] == "real decklist"]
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
    fig.legend(handles, ["Today: 36 lands and 15 ramp pieces", "The best with cards left: 37 lands and 11 ramp pieces"], loc="lower center",
               ncols=2, handlelength=1.2, handleheight=1.1)
    fig.tight_layout(rect=(0, 0.07, 1, 1), w_pad=1.5)
    save(fig, name)


@figure("results-06-which-hands")
def which_hands(name):
    rows = table("2.1_deck_optimization/hands.csv")
    again = float(row(rows, bomb="Mulligan")["T4g3 if kept"])
    norm = TwoSlopeNorm(again, 0, 85)
    colours = LinearSegmentedColormap.from_list("diverging", (WORSE, "#f6a9a5", NEUTRAL, "#84b9f3", BETTER))
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.75))
    for ax, bomb in zip(axes, ("With a Bomb", "Without a Bomb")):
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
        ax.set_title(bomb, pad=6)
    print(f"    a mulligan is worth {again:.1f}")
    fig.tight_layout(w_pad=1.5)
    save(fig, name)


@figure("results-07-lands-of-the-deck")
def lands_of_the_deck(name):
    rows = sorted(table("2.1_deck_optimization/lands.csv"), key=lambda r: float(r["plan success"]))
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


@figure("results-08-draw-cards")
def draw_cards(name):
    rows = [r for r in table("4.1_draw_ranking/results.csv") if r["part"] == "3"]
    rows.sort(key=lambda r: -float(r["plan success, if in hand"]))
    deck = {"Ponder", "Preordain", "Opt", "Brainstorm", "Gitaxian Probe"}
    fig, ax = plt.subplots(figsize=(7.6, 5.6))
    for k, r in enumerate(rows):
        plan, left = float(r["plan success, if in hand"]), float(r["with cards left, if in hand"])
        points(ax, -k, (left, plan), (SECOND, ACCENT), 42)
        ax.annotate(f"{plan:.1f}", (plan, -k), (7, 0), textcoords="offset points", va="center", size=8)
    names_in_bold(ax, [r["card"] for r in rows], deck)
    ax.axvline(0, color=LINE, linewidth=1, zorder=0)
    ax.set_xticks(range(-5, 16, 5), ["−5", "0", "+5", "+10", "+15"])
    ax.set(xlim=(-5, 16), ylim=(-len(rows) + 0.4, 0.7), xlabel="Points that the card adds in the games where it is in hand on turn 1")
    ax.grid(axis="x")
    no_frame(ax)
    handles = [ax.scatter([], [], s=42, color=c, label=s) for c, s in ((SECOND, "Success with cards left"), (ACCENT, "Plan success"))]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.2, 1.0), ncols=2, handletextpad=0.2)
    fig.text(0.975, 0.977, "In bold, the five in today's deck", ha="right", va="center", size=8, color=SOFT)
    fig.tight_layout(rect=(0, 0, 1, 0.965))
    save(fig, name)


def names_in_bold(ax, names, bold, labels=None):
    """The cards of a ranking, from top to bottom, with the ones that the deck already plays in bold."""
    ax.set_yticks([-k for k in range(len(names))], labels or names, color=INK)
    for name, label in zip(names, ax.get_yticklabels()):
        if name in bold:
            label.set_weight("bold")


@figure("results-09-ramp-pieces")
def ramp_pieces(name):
    deck = {"Sol Ring", "Nature's Lore", "Three Visits", "Farseek", "Fertile Ground", "Rampant Growth", "Sakura-Tribe Elder", "Explore",
            "Planar Genesis", "Growth Spiral", "Fanatic of Rhonas", "Lotus Cobra"}
    rows = [r for r in table("5.1_ramp_ranking/one_and_two.csv") if float(r["impact"]) >= 85 or r["piece"] in deck | {"Sylvan Caryatid"}]
    rows.sort(key=lambda r: -float(r["impact"]))
    edge = 236
    fig, ax = plt.subplots(figsize=(7.6, 5.3))
    for k, r in enumerate(rows):
        mean, calm, wipe = (float(r[c]) for c in ("impact", "impact, no wipe", "impact, wipe after turn 5"))
        ax.text(edge + 16, -k, f"{mean:.0f}", ha="right", va="center", size=8.5, weight="bold" if r["piece"] in deck else "normal")
        if mean > edge:                                 # Sol Ring, far from the others
            ax.annotate("", (edge - 2, -k), (edge - 22, -k), arrowprops=dict(arrowstyle="-|>", color=ACCENT, linewidth=2))
            continue
        ax.plot([wipe, calm], [-k, -k], color="#d5d9de", linewidth=2, zorder=1)
        ax.scatter(calm, -k, s=34, color="white", edgecolor=LINE, linewidth=1.4, zorder=3)
        ax.scatter(wipe, -k, s=34, color=LINE, edgecolor="white", linewidth=0.8, zorder=3)
        ax.scatter(mean, -k, s=62, color=ACCENT, edgecolor="white", linewidth=1, zorder=4)
    names_in_bold(ax, [r["piece"] for r in rows], deck, [f"{r['piece']}  ({r['mana']})" for r in rows])
    ax.axvline(100, color=LINE, linewidth=1, zorder=0)
    ax.text(edge + 16, 1.05, "Mean", ha="right", va="center", size=8, color=SOFT)
    ax.set(xlim=(-20, edge + 16), ylim=(-len(rows) + 0.4, 0.7), xlabel="What the piece adds, if Rampant Growth is 100")
    ax.set_xticks(range(0, 201, 50))
    ax.grid(axis="x")
    no_frame(ax)
    handles = [ax.scatter([], [], s=62, color=ACCENT, label="Mean"), ax.scatter([], [], s=34, color="white", edgecolor=LINE, linewidth=1.4,
               label="No board wipe"), ax.scatter([], [], s=34, color=LINE, label="Board wipe after turn 5")]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.2, 1.0), ncols=3, handletextpad=0.2, columnspacing=1.4)
    fig.tight_layout(rect=(0, 0, 1, 0.96))
    save(fig, name)


@figure("results-10-bombs")
def bombs(name):
    rows = [r for r in table("6.1_bomb_ranking/results.csv") if r["group"] == "main"][:25]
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
    rows = {r["what"]: r for r in table("6.2_expensive_cards/results.csv") if r["deck"] == "today"}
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


@figure("results-12-how-games-end")
def how_games_end(name):
    fig, ax = plt.subplots(figsize=(7.6, 3.9))
    for k, r in enumerate(steps()):
        plan, cards, x = float(r["plan success"]), float(r["with cards left"]), 0
        parts = [(cards, ACCENT), (plan - cards, SECOND)] + [(float(r[c]), colour) for c, colour in WHY.items()]
        for value, colour in parts:
            ax.barh(-k, value, left=x, height=0.68, color=colour, edgecolor="white", linewidth=1.4)
            ax.text(x + value / 2, -k - 0.02, f"{value:.1f}", ha="center", va="center", size=8 if value > 4 else 7 if value > 3 else 6 if value > 2.4 else 5.4,
                    color="white" if colour == ACCENT else INK, weight="bold" if colour == ACCENT else "normal")
            x += value
    ax.set_yticks([-k for k in range(8)], [s.replace("\n", " ") for s in STEPS], color=INK)
    ax.set(xlim=(0, 100), xlabel="Percentage of games")
    no_frame(ax)
    names = ["Plan done, with cards left", "Plan done, with fewer cards"] + [WHY_TEXT[c] for c in WHY]
    fig.legend([plt.Rectangle((0, 0), 1, 1, color=c) for c in (ACCENT, SECOND, *WHY.values())], names, loc="upper center", ncols=5,
               handlelength=0.9, handleheight=0.9, columnspacing=1.0, handletextpad=0.4, fontsize=7.6)
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    save(fig, name)


@figure("results-13-one-by-one")
def one_by_one(name):
    rows = steps("order")                               # today's deck, the new hands and the 19 cards
    fig, ax = plt.subplots(figsize=(7.6, 2.9))
    two_lines(ax, rows, (0, 1, 5, 12, 16, 20), 6)
    ax.axvspan(1.5, 12.5, color="#f1f4f7", zorder=0)
    ax.text(7, 42.5, "the first eleven cards", ha="center", va="center", color=SOFT, size=8)
    ax.set(xlim=(-0.6, 23.6), ylim=(40, 88), ylabel="Percentage of games", xlabel="Cards changed, in the order of the table")
    ax.xaxis.set_label_coords(0.45, -0.17)
    ax.set_xticks(range(21), ["today", "new\nhands", *map(str, range(1, 20))], size=7.8)
    fig.tight_layout()
    save(fig, name)

"""
The figures of revision-2-changes.md. They are drawn by make_figures.py.

They read the parts `revisions` and `decisions` of the table of Test 8.1, so a new change of revision 2 appears in them when that test
is repeated. The next decisions also need a place for their label, in OPTIONS.
"""
from drawing import ACCENT, INK, SOFT, figure, plt, save
from results_figures import SECOND, no_frame, table

PLAN, LEFT = "plan success", "with cards left"
AN_OTHER = "#8f9bab"                                     # an Other leaves, next to the accent colour when none does

# The next decisions: the name of the row, what comes in, what leaves, the side where its label goes, and how far up
OPTIONS = (("Tyranid Invasion instead of an Island", "Tyranid Invasion", "Island", "left", 0),
           ("Disciple of Freyalise instead of an Island", "Disciple of Freyalise", "Island", "right", -1),
           ("Tyranid Invasion instead of Sicarian Infiltrator", "Tyranid Invasion", "Sicarian Infiltrator", "right", 0),
           ("Disciple of Freyalise instead of an Island, and Tyranid Invasion instead of Sicarian Infiltrator",
            "Disciple of Freyalise, Tyranid Invasion", "Island, Sicarian Infiltrator", "right", 5),
           ("Disciple of Freyalise instead of an Island, and Tyranid Invasion instead of a Forest",
            "Disciple of Freyalise, Tyranid Invasion", "Island, Forest", "left", 0),
           ("Tyranid Invasion instead of an Island, and Inscription of Insight instead of Sicarian Infiltrator",
            "Tyranid Invasion, Inscription of Insight", "Island, Sicarian Infiltrator", "right", -1),
           ("Disciple of Freyalise instead of an Island, Tyranid Invasion instead of a Forest, and Inscription of Insight instead of "
            "Sicarian Infiltrator", "Disciple of Freyalise, Tyranid Invasion, Inscription of Insight",
            "Island, Forest, Sicarian Infiltrator", "right", 0),
           ("Forest instead of an Other", "Forest", "an Other", "right", 0),
           ("Disciple of Freyalise instead of an Other", "Disciple of Freyalise", "an Other", "right", 0),
           ("Tyranid Invasion instead of an Other", "Tyranid Invasion", "an Other", "right", 0),
           ("Utopia Sprawl instead of an Other", "Utopia Sprawl", "an Other", "left", 0))
BEST = 3                                                 # the one that the document recommends


def part(name):
    return [r for r in table("8.1_deck_changes/results.csv") if r["part"] == name]


@figure("changes-01-what-each-one-adds")
def what_each_one_adds(name):
    rows = part("revisions")
    fig, ax = plt.subplots(figsize=(7.6, 0.6 + 0.31 * (len(rows) - 1)))
    for k in range(1, len(rows)):
        for shift, column, colour in ((-0.18, PLAN, ACCENT), (0.18, LEFT, SECOND)):
            value = float(rows[k][column]) - float(rows[k - 1][column])
            ax.barh(k + shift, value, 0.32, color=colour)
            text = f"{value:+.1f}".replace("-", "−") if abs(value) >= 0.05 else "0.0"
            ax.annotate(text, (value, k + shift), (-4 if value < -0.05 else 4, 0), textcoords="offset points", va="center",
                        ha="right" if value < -0.05 else "left", size=7.8)
    names = [r["deck"].partition(" -> ") for r in rows[1:]]
    ax.set_yticks(range(1, len(rows)), [f"{k}. {new}, for {old}" if new else f"{k}. The mulligan rule" for k, (old, _, new) in enumerate(names, 1)],
                  color=INK)
    ax.axvline(0, color=SOFT, linewidth=0.8)
    ax.set(ylim=(len(rows) - 0.45, 0.45), xlim=(-1.35, 1.9), xlabel="Points that it adds to each percentage, on the deck with the changes above it")
    ax.grid(axis="x")
    no_frame(ax)
    ax.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=c) for c in (ACCENT, SECOND)], labels=("Plan success", "With cards left"),
              loc="lower right", handlelength=1, handleheight=1)
    fig.tight_layout()
    save(fig, name)


@figure("changes-02-the-next-decisions")
def the_next_decisions(name):
    rows = {r["deck"]: r for r in part("decisions")}
    now = [float(rows["revision 2"][c]) for c in (PLAN, LEFT)]
    fig, ax = plt.subplots(figsize=(7.6, 3.45))
    ax.axvline(now[0], color=SOFT, linewidth=0.8, linestyle=(0, (4, 3)), zorder=1)
    ax.axhline(now[1], color=SOFT, linewidth=0.8, linestyle=(0, (4, 3)), zorder=1)
    ax.scatter(*now, s=80, color=INK, edgecolor="white", linewidth=1, zorder=4)
    ax.annotate("Revision 2", now, (-9, -11), textcoords="offset points", ha="right", weight="bold")
    for k, (row, new, old, side, up) in enumerate(OPTIONS):
        x, y = (float(rows[row][c]) for c in (PLAN, LEFT))
        ax.scatter(x, y, s=80 if k == BEST else 55, color=AN_OTHER if old == "an Other" else ACCENT, edgecolor="white", linewidth=1, zorder=3)
        label = {"textcoords": "offset points", "ha": "left" if side == "right" else "right", "size": 7.4,
                 "bbox": {"facecolor": "white", "edgecolor": "none", "pad": 0.4}}
        ax.annotate(f"+ {new}", (x, y), (9 if side == "right" else -9, up + 1), va="bottom", weight="bold" if k == BEST else "normal", **label)
        ax.annotate(f"− {old}", (x, y), (9 if side == "right" else -9, up - 1), va="top", color=SOFT, **label)
    ax.set(xlim=(83.8, 86.28), ylim=(65.4, 68.92), xlabel="Plan success (% of the games)", ylabel="With cards left (% of the games)")
    ax.grid()
    no_frame(ax)
    ax.legend(handles=[plt.Line2D([], [], marker="o", linestyle="", markersize=7, markeredgecolor="white", color=c) for c in (ACCENT, AN_OTHER)],
              labels=("No Other leaves", "An Other leaves"), loc="lower left", handletextpad=0.2)
    fig.tight_layout()
    save(fig, name)

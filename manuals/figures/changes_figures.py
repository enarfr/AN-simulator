"""
The figures of revision-2-changes.md. They are drawn by make_figures.py.

The first one reads the part `revisions` of the table of Test 8.1, so a new change of revision 2 appears in it when that test is repeated.
The second one reads the part `splits` of Test 8.3.
"""
from drawing import ACCENT, INK, SOFT, figure, plt, save
from results_figures import SECOND, no_frame, table

PLAN, LEFT, COUNTERSPELLS = "plan success", "with cards left", "counterspells that can be paid on turn 5"
BEFORE, NOW, TIE = 11, 12, 0.2                           # Forests before and after Test 8.3, and the points of plan success that are a tie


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


@figure("changes-02-the-basics")
def the_basics(name):
    rows = sorted((r for r in table("8.3_basic_lands/results.csv") if r["part"] == "splits"), key=lambda r: int(r["forests"]))
    forests = [int(r["forests"]) for r in rows]
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.75))
    for ax, column, title, below in zip(axes, (PLAN, COUNTERSPELLS), ("Plan success", "Counterspells that can be paid on turn 5"), (9, -15)):
        line = [float(r[column]) for r in rows]
        ax.plot(forests, line, color=ACCENT, marker="o", markersize=4.5, markeredgecolor="white", markeredgewidth=0.7, zorder=3)
        for k, colour, text, place in ((BEFORE, "white", f"{BEFORE}, before", (-7, below)), (NOW, ACCENT, f"{NOW}, now", (6, 9))):
            ax.scatter(k, line[k], s=62, color=colour, edgecolor=ACCENT, linewidth=1.6, zorder=4)
            ax.annotate(text, (k, line[k]), place, textcoords="offset points", ha="right" if k == BEFORE else "left", size=7.8,
                        weight="bold" if k == NOW else "normal")
        ax.set(title=title, xlabel="Forests among the 20 basics. The others are Islands", xlim=(-0.6, 20.6))
        ax.set_xticks(range(0, 21, 2))
        ax.grid(axis="y")
        no_frame(ax, "left")
    plan = [float(r[PLAN]) for r in rows]
    tied = [k for k in forests if plan[k] > max(plan) - TIE]
    axes[0].axvspan(tied[0] - 0.5, tied[-1] + 0.5, color="#f1f4f7", zorder=0)
    axes[0].text((tied[0] + tied[-1]) / 2, 77.4, f"within {TIE}\npoints of\nthe best", ha="center", va="center", size=7.8, color=SOFT)
    axes[0].set(ylim=(71, 86.8), yticks=(75, 80, 85), ylabel="% of the games")
    axes[1].set(ylim=(86.4, 101.2), yticks=(90, 95, 100), ylabel="% of the counterspells")
    fig.tight_layout(w_pad=2.2)
    save(fig, name)

"""
The style of the figures of manuals/, and the pieces of its diagrams: boxes, arrows and cards.

Everything is drawn with Matplotlib on a white background, so that a figure looks the same on GitHub, with its light and its
dark theme, and in the PDF. A sheet is measured in hundredths of an inch, from its top left corner.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")                                   # no window is opened
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle

HERE = Path(__file__).resolve().parent
DPI = 200
FIGURES = {}                                            # the function that draws each figure, by its name

# Text, lines and backgrounds. The accent is only for the example game and for what a figure wants to stress
INK, SOFT, LINE, GRID = "#191919", "#5c5c5c", "#8a94a0", "#e7e7e7"
STEP, DATA, FRAME, ACCENT, ACCENT_SOFT = "#eef2f6", "#ffffff", "#f8fafc", "#1757ac", "#e3eefb"

# A colour for each type of card, the same one in all the figures, and a soft version of it. The four that are not grey can be
# told apart by everybody. In a diagram, each card also has its type written
TYPE_COLOURS = {"Land": "#257de0", "Ramp": "#00b894", "Bomb": "#f47230", "Draw": "#b0459b", "Other": "#8c8c8c",
                "Commander": "#191919"}
TYPE_SOFT = {"Land": "#e1edfb", "Ramp": "#d9f4ee", "Bomb": "#fde7db", "Draw": "#f3e1ef", "Other": "#ededed",
             "Commander": "#d9d9d9"}
# One hue from light to dark for amounts, and blue against red for what is better or worse than a reference
BLUES = ("#cce3fd", "#84b9f3", "#519ced", "#257de0", "#1757ac", "#0e3d7e")
WORSE, NEUTRAL, BETTER = "#ec4647", "#efefef", "#257de0"

plt.rcParams.update({
    "font.family": ["Noto Sans", "DejaVu Sans"], "font.size": 8.5, "text.color": INK, "axes.labelcolor": SOFT,
    "axes.edgecolor": "#c2c2c2", "axes.linewidth": 0.8, "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlesize": 9.5, "axes.titleweight": "bold", "axes.titlelocation": "left", "axes.titlecolor": INK,
    "axes.axisbelow": True, "grid.color": GRID, "grid.linewidth": 0.8, "xtick.color": SOFT, "ytick.color": SOFT,
    "xtick.major.size": 0, "ytick.major.size": 0, "legend.frameon": False, "legend.fontsize": 8.5, "lines.linewidth": 2,
    "lines.solid_capstyle": "round", "figure.facecolor": "white", "savefig.facecolor": "white"})
MONO = ["DejaVu Sans Mono"]


def figure(name):
    """Give a name to the function that draws a figure. It is also the name of its file."""
    def decorator(function):
        FIGURES[name] = function
        return function
    return decorator


def save(fig, name):
    """Leave the figure in this folder, with few colours so that it weighs little."""
    from PIL import Image
    path = HERE / f"{name}.png"
    fig.savefig(path, dpi=DPI)
    plt.close(fig)
    with Image.open(path) as image:
        small = image.convert("RGB").quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    small.save(path, optimize=True)
    print(f"{path.name}: {small.width} x {small.height}, {path.stat().st_size / 1024:.0f} KB")


class Sheet:
    """A page to draw a diagram on."""

    def __init__(self, width, height):
        self.fig = plt.figure(figsize=(width / 100, height / 100))
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set(xlim=(0, width), ylim=(height, 0))
        self.ax.axis("off")
        self.fitted = []                                # texts, with the box where each one has to fit

    def text(self, x, y, s, size=8.5, color=INK, weight="normal", ha="left", va="center", mono=False, style="normal", inside=None,
             spacing=0.88):
        if va == "center" and "\n" not in s:            # half of a capital letter under the middle: all the names are level
            y, va = y + size / 2, "baseline"
        artist = self.ax.text(x, y, s, size=size, color=color, weight=weight, ha=ha, va=va, style=style, linespacing=spacing,
                              zorder=5, **({"family": MONO} if mono else {}))
        if inside:
            self.fitted.append((artist, inside))
        return artist

    def shape(self, x, y, w, h, fill=STEP, edge="none", radius=6, width=1.0, dashed=False, zorder=2):
        self.ax.add_patch(FancyBboxPatch((x + radius, y + radius), w - 2 * radius, h - 2 * radius,
                                         boxstyle=f"round,pad={radius},rounding_size={radius}", facecolor=fill, edgecolor=edge,
                                         linewidth=width, linestyle="--" if dashed else "-", zorder=zorder))

    def badge(self, x, y, number, color=ACCENT):
        """The number of a step, in a circle."""
        self.ax.add_patch(plt.Circle((x, y), 9, facecolor=color, edgecolor="white", linewidth=1.2, zorder=6))
        self.ax.text(x, y - 0.3, str(number), size=8, color="white", weight="bold", ha="center", va="center", zorder=7)

    def step(self, x, y, w, h, title, body="", code="", number=None, fill=STEP, edge="none", ha="center", size=8.5):
        """A box with a title, some text and the name of the function that does it. The three are centred as a block."""
        self.shape(x, y, w, h, fill, edge)
        parts = [(title, dict(size=size + 0.5, weight="bold"), 14), (body, dict(size=size, color=INK), 13.5),
                 (code, dict(size=size - 1.2, color=SOFT, mono=True), 11.5)]
        parts = [(s, style, line * (s.count("\n") + 1)) for s, style, line in parts if s]
        top = y + (h - sum(tall for _s, _style, tall in parts) - 3 * (len(parts) - 1)) / 2
        for s, style, tall in parts:
            self.text(x + w / 2 if ha == "center" else x + 11, top + tall / 2, s, ha=ha, inside=(x, y, w, h), **style)
            top += tall + 3
        if number is not None:
            self.badge(x + 2, y + 2, number)

    def terminator(self, x, y, w, h, title):
        """The start or the end of a flowchart."""
        self.ax.plot((x + h / 2, x + w - h / 2), (y + h / 2, y + h / 2), color=INK, linewidth=0.72 * h, solid_capstyle="round", zorder=3)
        self.text(x + w / 2, y + h / 2, title, size=8.5, weight="bold", color="white", ha="center", inside=(x, y, w, h))

    def process(self, x, y, w, h, number, title, body="", code="", fill="#ffffff", edge="#b9c4d0"):
        """A step of a flowchart: its number, its title, the function that does it on the right, and what it does below."""
        self.shape(x, y, w, h, fill, edge, radius=5)
        left, lines = x + (30 if number else 12), body.count("\n") + 1 if body else 0
        top = y + h / 2 - 7 * lines
        if number:
            self.badge(x + 15, top if lines < 2 else top + 1, number)
        self.text(left, top, title, size=9, weight="bold", inside=(x, y, w, h))
        if code:
            self.text(x + w - 9, top, code, size=7.2, color=SOFT, mono=True, ha="right", inside=(x, y, w, h))
        if body:
            self.text(left, top + 8 + 7 * lines, body, size=8.2, inside=(x, y, w, h))

    def decision(self, x, y, w, h, title, more="", size=8.5, mono=False):
        """A question of a flowchart: a diamond. Below the question, a condition or the table that answers it."""
        self.ax.add_patch(Polygon([(x, y + h / 2), (x + w / 2, y), (x + w, y + h / 2), (x + w / 2, y + h)], closed=True,
                                  facecolor=ACCENT_SOFT, edgecolor=ACCENT, linewidth=1, zorder=2))
        middle = y + h / 2
        self.text(x + w / 2, middle - (6.5 if more else 0), title, size=size, weight="bold", ha="center", inside=(x + 5, y, w - 10, h))
        if more:
            self.text(x + w / 2, middle + 7.5, more, size=7.2 if mono else size - 0.3, color=SOFT if mono else INK, mono=mono, ha="center",
                      inside=(x + 5, y, w - 10, h))

    def data(self, x, y, w, h, title, body="", size=8.5):
        """A file or a table: a white sheet with a folded corner."""
        fold = 9
        self.ax.add_patch(Polygon([(x, y), (x + w - fold, y), (x + w, y + fold), (x + w, y + h), (x, y + h)], closed=True,
                                  facecolor=DATA, edgecolor=LINE, linewidth=1, zorder=2))
        self.ax.add_patch(Polygon([(x + w - fold, y), (x + w - fold, y + fold), (x + w, y + fold)], closed=True, facecolor=GRID,
                                  edgecolor=LINE, linewidth=1, zorder=3))
        lines = body.count("\n") + 1 if body else 0
        middle = y + h / 2
        self.text(x + w / 2, middle - 7.5 * lines, title, size=size, weight="bold", ha="center", inside=(x, y, w, h))
        if body:
            self.text(x + w / 2, middle + 7.5, body, size=size - 0.5, color=SOFT, ha="center", inside=(x, y, w, h))

    def arrow(self, *points, label="", at=None, ha="center", color=LINE, width=1.4, dashed=False, size=8):
        """A line through some points that ends in an arrow. The label goes at `at`, or in the middle of the first stretch."""
        style = "--" if dashed else "-"
        if len(points) > 2:
            self.ax.plot(*zip(*points[:-1]), color=color, linewidth=width, linestyle=style, zorder=3, solid_capstyle="butt",
                         solid_joinstyle="round")
        self.ax.add_patch(FancyArrowPatch(points[-2], points[-1], arrowstyle="-|>,head_length=4.5,head_width=2.6", shrinkA=0,
                                          shrinkB=0, color=color, linewidth=width, linestyle=style, zorder=3))
        if label:
            x, y = at or ((points[0][0] + points[1][0]) / 2, (points[0][1] + points[1][1]) / 2 - 8)
            self.text(x, y, label, size=size, color=SOFT, ha=ha)

    def width_of(self, s, size, weight="normal"):
        """How much a text takes, in the units of the sheet."""
        artist = self.ax.text(0, 0, s, size=size, weight=weight)
        width = artist.get_window_extent(self.fig.canvas.get_renderer()).width / self.fig.dpi * 100
        artist.remove()
        return width

    def card(self, x, y, w, name, kind, h=19, faded=False, size=7.8, note=""):
        """A card: its name on the soft colour of its type, with a strip of the strong one. A long name goes in two lines."""
        if "\n" not in name and self.width_of(name, size) > w - 14:
            words = name.split()
            name = min((" ".join(words[:k]) + "\n" + " ".join(words[k:]) for k in range(1, len(words))),
                       key=lambda s: max(map(len, s.split("\n"))))
        self.ax.add_patch(Rectangle((x, y), w, h, facecolor=TYPE_SOFT[kind], edgecolor="none", zorder=3, alpha=0.45 if faded else 1))
        self.ax.add_patch(Rectangle((x, y), 4, h, facecolor=TYPE_COLOURS[kind], edgecolor="none", zorder=4, alpha=0.45 if faded else 1))
        self.text(x + 9, y + h / 2, name, size=size, color=SOFT if faded else INK, inside=(x, y, w, h))
        if note:
            self.text(x + w - 5, y + h / 2, note, size=size - 0.6, color=SOFT, ha="right")

    def types(self, x, y, kinds=("Land", "Ramp", "Bomb", "Draw", "Other"), gap=16):
        """What the colour of each card means."""
        for kind in kinds:
            self.ax.add_patch(Rectangle((x, y - 5), 10, 10, facecolor=TYPE_COLOURS[kind], edgecolor="none", zorder=4))
            artist = self.text(x + 15, y, kind, size=8, color=SOFT)
            x += 15 + artist.get_window_extent(self.fig.canvas.get_renderer()).width / self.fig.dpi * 100 + gap

    def save(self, name):
        """Save it, and warn of any text that does not fit in its box."""
        renderer = self.fig.canvas.get_renderer()
        for artist, (x, y, w, h) in self.fitted:
            box = artist.get_window_extent(renderer).transformed(self.ax.transData.inverted())
            left, right, top, bottom = box.x0, box.x1, min(box.y0, box.y1), max(box.y0, box.y1)
            if left < x or right > x + w or top < y - 1 or bottom > y + h + 1:
                print(f"   {name}: {artist.get_text()!r} does not fit ({left - x:.0f}, {x + w - right:.0f}, {top - y:.0f}, "
                      f"{y + h - bottom:.0f})")
        save(self.fig, name)

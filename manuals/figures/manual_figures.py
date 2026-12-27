"""
The figures of simulation-manual.md. They are drawn by make_figures.py.

They follow real games, which example_game.py plays with the functions of the simulator. So the cards, the values of each option
and the payments that they show are always the ones of the program.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
IN_ANOTHER_PROCESS = "compiled numbers" in sys.argv
if IN_ANOTHER_PROCESS:
    sys.argv.append("compiled")                         # for example_game, which otherwise asks for the simulator without compiling
import example_game
from drawing import ACCENT, ACCENT_SOFT, FRAME, INK, LINE, SOFT, STEP, TYPE_COLOURS, Sheet, figure, plt, save

COMMANDER = "Adrix and Nev, Twincasters"
SWAP = dict(cut=["Combine Chrysalis"], add=["Forest"])  # the two decks of Figures 9 and 10


def play(*game, **swap):
    """The story of a game (see `tell` in example_game.py)."""
    if not hasattr(play, "ready"):
        example_game.watch()
        play.ready = True
    return example_game.tell(*game, **swap)


def story():
    """The example game. It is played only once, whatever the number of figures that need it."""
    if not hasattr(story, "told"):
        story.told = play()
    return story.told


def plays(turn, what):
    """The plays of that kind in a turn of the example."""
    return [p for p in story()["turns"][turn - 1]["plays"] if p["what"] == what]


def kind(name):
    return example_game.TYPE.get(name, "Commander")


def results(game):
    """The row of results of a game, by the names of its columns."""
    return dict(zip(example_game.COLUMNS, game["row"]))


def down(s, x, top, bottom, label=""):
    """The arrow to the next step of a flowchart."""
    s.arrow((x, top), (x, bottom), label=label, at=(x + 8, (top + bottom) / 2 - 1), ha="left")


@figure("manual-01-flow")
def the_flow(name):
    """The nine steps of a simulation from top to bottom, with its three loops on the left. On the right, what each step does in the
    example game: each column is one pass of the loop next to it."""
    game = story()
    s = Sheet(760, 862)
    x, w, note = 118, 300, 446
    middle = x + w / 2
    s.text(x, 12, "THE SIMULATION", size=8, color=SOFT, weight="bold")
    s.text(note, 12, "THE EXAMPLE: GAME 311 OF SEED 2026", size=8, color=ACCENT, weight="bold")

    def back(bottom, top, lane, label):
        """A loop: from the left corner of a question up to a step."""
        s.arrow((x, bottom), (lane, bottom), (lane, top), (x, top), color=ACCENT, width=1.6)
        s.text(x - 9, bottom - 9, "no", size=8, color=ACCENT, ha="right")
        s.ax.text(lane - 5, (top + bottom) / 2, label, size=8, color=ACCENT, weight="bold", rotation=90, ha="right", va="center", zorder=5)

    s.terminator(middle - 40, 24, 80, 20, "Start")
    down(s, middle, 44, 58)
    s.process(x, 58, w, 40, 1, "Load the deck", "type, cost, colours and rules of each card", "real_deck()")
    s.text(note, 78, "Today's deck: 99 cards, 80 of them different", size=8.3)
    down(s, middle, 98, 112)
    s.process(x, 112, w, 40, 2, "Encode the mulligan rule", "one entry for each of the 330 kinds of hand", "rule_policy()")
    s.text(note, 132, "2+ lands and 1+ ramp pieces, up to 5 mulligans", size=8.3)

    s.shape(6, 166, 424, 588, FRAME, LINE, radius=8, width=1, zorder=0)
    s.text(18, 179, "ONE GAME", size=8, color=SOFT, weight="bold")
    s.text(420, 179, "repeated 1,000,000 times", size=8, color=SOFT, ha="right")
    down(s, middle, 152, 192)
    s.process(x, 192, w, 40, 3, "Shuffle", "and look at the first seven cards", "shuffle()")
    down(s, middle, 232, 246)
    s.decision(x, 246, w, 58, "Does the hand meet the rule?", "keep[mulligans, hand]", mono=True)
    back(275, 221, 82, "mulligan")
    for k, hand in enumerate(game["hands"]):
        left, kinds = note + 102 * k, [kind(card) for card in hand]
        s.text(left, 200, f"Hand {k + 1}", size=8.3, weight="bold")
        for j, each in enumerate(kinds):
            s.ax.add_patch(plt.Rectangle((left + 12.5 * j, 211), 11, 14, facecolor=TYPE_COLOURS[each], edgecolor="none", zorder=4))
        s.text(left, 267, f"{kinds.count('Land')} lands, {kinds.count('Ramp')} ramp", size=8)
        s.text(left, 282, "yes" if k == 2 else "no", size=8.3, weight="bold", color=ACCENT if k == 2 else SOFT)
    down(s, middle, 304, 322, "yes")
    s.process(x, 322, w, 40, 4, "Keep the hand", "bottom cards, and shuffle the library", "bottom[mulligans, hand]")
    s.text(note, 342, f"{game['back'][0]} goes to the bottom", size=8.3)

    s.shape(38, 376, 384, 248, "#edf2f7", LINE, radius=7, width=0.9, zorder=1)
    s.text(50, 389, "ONE TURN", size=8, color=SOFT, weight="bold")
    s.text(412, 389, "turns 1 to 8", size=8, color=SOFT, ha="right")
    down(s, middle, 362, 402)
    s.process(x, 402, w, 40, 5, "Start the turn", "untap, and draw a card", "start_turn()")
    down(s, middle, 442, 456)
    s.process(x, 456, w, 40, 6, "Play a land", "the one that helps the hand most in three turns", "put_best_land()")
    down(s, middle, 496, 510)
    s.process(x, 510, w, 40, 7, "Cast spells", "while one of them can be paid for", "_next_play(), pay()")
    down(s, middle, 550, 564)
    s.decision(x, 564, w, 50, "Is it turn 8?")
    back(589, 422, 82, "next turn")
    for k, turn in enumerate(game["turns"][:4]):
        left = note + 76 * k
        s.text(left, 389, f"Turn {k + 1}", size=8.3, weight="bold")
        land = [p["land"] for p in turn["plays"] if p["what"] == "land"]
        cast = [p.get("card", "Adrix and Nev") for p in turn["plays"] if p["what"] in ("spell", "commander")]
        for y, card in ((406, turn["draws"][0]), (460, land[0] if land else None), (514, cast[0])):
            if card:
                s.card(left, y, 73, card, kind(card), h=32, size=7)
            else:
                s.text(left + 4, y + 16, "none in hand", size=7.4, color=SOFT)
    row = results(game)
    s.text(note, 589, f"The plan is done on turn {row['DONE']}. Turns 5 to 8 are in Figure 2", size=8.3)

    down(s, middle, 614, 644, "yes")
    s.process(x, 644, w, 40, 8, "Record the game", "one row of 16 integers", "_play()")
    s.text(note, 657, f"DONE = {row['DONE']}: the first Bomb was cast on turn {row['DONE']}", size=8.3)
    s.text(note, 672, f"USEFUL4 = {row['USEFUL4']}: useful cards still in hand on turn 4", size=8.3)
    down(s, middle, 684, 698)
    s.decision(x, 698, w, 50, "Was it the last game?")
    back(723, 207, 27, "next game")
    down(s, middle, 748, 776, "yes")
    s.process(x, 776, w, 40, 9, "Aggregate the games", "rows into percentages", "summary()")
    s.text(note, 789, "Plan success: 63.1%", size=8.3, weight="bold")
    s.text(note, 804, "Success with cards left: 45.5%", size=8.3, weight="bold")
    down(s, middle, 816, 830)
    s.terminator(middle - 40, 830, 80, 20, "End")
    s.types(note, 842, gap=12)
    s.save(name)


def mana_of(turn):
    """The mana that a turn had, and what was left of it."""
    paid = [p for p in turn["plays"] if "left" in p]
    return paid[0]["mana"]["total"], paid[-1]["left"]["total"]


@figure("manual-02-example-game")
def the_example_game(name):
    game = story()
    s = Sheet(760, 416)
    s.text(20, 16, "THE OPENING HAND, after two mulligans and with Avenger of Zendikar on the bottom", size=8, color=SOFT,
           weight="bold")
    for k, card in enumerate(game["kept"]):
        s.card(20 + 121 * k, 30, 117, card, kind(card), h=22, size=7.5)
    s.types(20, 70)
    columns = (20, 62, 208, 342, 576, 644)
    for x, title in zip(columns, ("Turn", "Draws", "Land", "Casts", "Mana spent", "")):
        s.text(x, 100, title, size=8, color=SOFT, weight="bold")
    comments = {2: "one extra mana", 3: "the commander", 4: "Bomb: plan done"}
    for t, turn in enumerate(game["turns"]):
        y = 116 + 36 * t
        if turn["turn"] in (3, 4):
            s.shape(12, y - 5, 738, 33, ACCENT_SOFT, radius=4, zorder=1)
        s.text(27, y + 11, str(turn["turn"]), size=10, weight="bold", ha="center")
        s.card(columns[1], y, 138, turn["draws"][0], kind(turn["draws"][0]), h=23)
        land = next((p for p in turn["plays"] if p["what"] == "land" and not p["from the library"]), None)
        if land:
            s.card(columns[2], y, 126, land["land"], "Land", h=23)
        else:
            s.text(columns[2] + 4, y + 11, "none in hand", size=8, color=SOFT)
        x = columns[3]
        spells = [p for p in turn["plays"] if p["what"] in ("spell", "commander")]
        for p in spells:
            card = p.get("card", COMMANDER)
            w = 226 if len(spells) == 1 else 112
            notes = {"Ponder": "and draws Nissa", "Rampant Growth": "", "Sylvan Offering": "with X = 3"}
            s.card(x, y, w, card, kind(card), h=23, note=notes.get(card, ""))
            x += w + 2
        had, left = mana_of(turn)
        for k in range(had):
            s.ax.add_patch(plt.Circle((columns[4] + 5 + 11 * k, y + 11), 4, facecolor=INK if k < had - left else "white",
                                      edgecolor=INK, linewidth=0.9, zorder=4))
        s.text(columns[5], y + 11, comments.get(turn["turn"], ""), size=8, weight="bold" if turn["turn"] in (3, 4) else "normal",
               color=ACCENT if turn["turn"] in (3, 4) else SOFT)
    s.text(20, 406, "Black dots: mana spent. White dots: mana left over. Rampant Growth finds an Island, which enters tapped.",
           size=8, color=SOFT)
    s.save(name)


@figure("manual-03-random-streams")
def random_streams(name):
    s = Sheet(760, 196)
    s.data(20, 16, 90, 44, "Seed", "2026")
    s.step(150, 16, 190, 44, "One number for the seed", "", "root = _mix(seed * GOLDEN)")
    s.step(380, 16, 190, 44, "One number for the game", "", "game = _mix(root + i)")
    s.data(610, 16, 130, 44, "Game", "i = 311")
    s.arrow((110, 38), (150, 38))
    s.arrow((340, 38), (380, 38))
    s.arrow((610, 38), (570, 38))
    streams = [("Hand 1", "_mix(game + 0)", "no ramp piece", 20, STEP), ("Hand 2", "_mix(game + 1)", "no ramp piece", 142, STEP),
               ("Hand 3", "_mix(game + 2)", "kept", 264, ACCENT_SOFT), ("Hands 4 to 6", "_mix(game + 3...5)", "not needed here", 508, STEP),
               ("The opponents", "_mix(game + 8)", "lands and colours", 630, ACCENT_SOFT)]
    s.ax.plot((475, 475), (60, 86), color=LINE, linewidth=1.4, zorder=3)
    s.ax.plot((75, 685), (86, 86), color=LINE, linewidth=1.4, zorder=3)
    for title, code, body, x, fill in streams:
        s.arrow((x + 55, 86), (x + 55, 108))
        s.step(x, 108, 110, 66, title, body, code, fill=fill, size=8)
    s.step(386, 108, 110, 66, "The library", "40 cards, and any\nlater shuffle", "", fill=ACCENT_SOFT, size=8)
    s.arrow((374, 141), (386, 141))
    s.save(name)


@figure("manual-04-mulligan")
def the_mulligan(name):
    game = story()
    s = Sheet(760, 350)
    s.text(20, 14, "THE RULE: 2+ LANDS AND 1+ RAMP PIECES AMONG THE CARDS THAT STAY", size=8, color=SOFT, weight="bold")
    s.types(480, 14, gap=10)
    verdicts = ("4 lands, 0 ramp: mulligan", "4 lands, 0 ramp: mulligan", "3 lands, 1 ramp: it is kept")
    costs = ("no card to the bottom", "no card to the bottom, because the first mulligan is free", "one card to the bottom, an Other (dashed)")
    for k, hand in enumerate(game["hands"]):
        y, last = 28 + 87 * k, k == 2
        s.text(20, y + 9, f"Hand {k + 1}", size=9, weight="bold")
        s.text(70, y + 9, costs[k], size=8.2, color=SOFT)
        s.text(738, y + 9, verdicts[k], size=8.5, weight="bold", color=ACCENT if last else INK, ha="right")
        for j, card in enumerate(hand):
            s.card(20 + 103.5 * j, y + 21, 99, card, kind(card), h=32)
            if last and card in game["back"]:
                s.shape(20 + 103.5 * j, y + 21, 99, 32, "none", ACCENT, radius=1, width=1.6, dashed=True, zorder=6)
        s.arrow((380, y + 57), (380, y + 83), label="yes" if last else "no", at=(388, y + 67), ha="left", color=ACCENT)
    y = 28 + 87 * 3
    s.text(20, y + 9, "Opening hand: 6 cards. Then the next 40 cards of the library are shuffled", size=9, weight="bold")
    for j, card in enumerate(game["kept"]):
        s.card(20 + 103.5 * j, y + 21, 99, card, kind(card), h=32)
    s.save(name)


@figure("manual-05-a-turn")
def a_turn_inside(name):
    """Steps 5 to 7 of Figure 1, one under another. On the right, the three rounds of turn 5 of the example, next to each question."""
    s = Sheet(760, 608)
    x, w, act, note = 44, 262, 344, 566
    middle, lane = x + w / 2, 542
    s.text(x, 12, "ONE TURN", size=8, color=SOFT, weight="bold")
    s.text(note, 12, "TURN 5 OF GAME 311", size=8, color=ACCENT, weight="bold")

    s.process(x, 26, 478, 40, 5, "Start the turn", "untap, draw a card, and cast Gitaxian Probe if it is in hand", "start_turn(), cast_free()")
    s.text(note, 46, "draws Rampant Growth", size=8.3)
    down(s, middle, 66, 80)
    s.process(x, 80, 478, 40, 6, "Play a land", "the best one in hand (Figure 6)", "put_best_land()")
    s.text(note, 100, "no land in hand", size=8.3)

    s.shape(20, 134, 534, 438, FRAME, LINE, radius=8, width=1, zorder=0)
    s.badge(36, 150, 7)
    s.text(50, 150, "Cast spells", size=9, weight="bold")
    s.text(544, 150, "one in each round", size=8, color=SOFT, ha="right")
    for k in range(3):
        s.text(note + 62 * k, 150, f"Round {k + 1}", size=8.3, weight="bold")
    down(s, middle, 120, 170)
    asks = [("Is there any mana left?", "", "", "", "", ("4 mana", "2 mana", "0 mana")),
            ("Can the commander be cast?", "", "Cast it", "", "pay_commander()", ("in play", "in play", "")),
            ("Can a Bomb be cast?", "commander in play", "Cast it", "the most expensive one first", "dearest()",
             ("cost 5", "cost 5", "")),
            ("Can a ramp piece be cast?", "or an Other, from turn 5 on", "Cast it", "a land that it finds enters play", "_next_play()",
             ("Rampant\nGrowth", "Negate", "")),
            ("Can a draw spell be cast?", "of one mana", "Cast it", "and play a land that it finds", "_draw_spell()", ("", "", ""))]
    top, tall, high = 170, 78, 60
    for k, (question, more, title, body, code, rounds) in enumerate(asks):
        y = top + tall * k
        s.decision(x, y, w, high, question, more, size=8.2)
        if k:
            down(s, middle, y - tall + high, y, "yes" if k == 1 else "no")
        if title:
            s.process(act, y + (high - 40) / 2, 178, 40, None, title, body, code)
            s.arrow((x + w, y + high / 2), (act, y + high / 2), label="yes", at=((x + w + act) / 2 - 2, y + high / 2 - 9))
            s.ax.plot((act + 178, lane), (y + high / 2,) * 2, color=ACCENT, linewidth=1.6, zorder=3)
        for r, word in enumerate(rounds):
            if word:
                s.text(note + 62 * r, y + high / 2, word, size=7.8, weight="bold" if k == 3 else "normal")
    s.arrow((lane, top + 4 * tall + high / 2), (lane, top + high / 2), (x + w, top + high / 2), color=ACCENT, width=1.6)
    s.text((x + w + lane) / 2, top + high / 2 - 9, "next round", size=8, color=ACCENT, weight="bold", ha="center")
    end = top + 4 * tall + high
    down(s, middle, end, end + 36, "no")
    s.arrow((x, top + high / 2), (32, top + high / 2), (32, end + 47), (middle - 56, end + 47))
    s.text(40, top + high / 2 - 9, "no", size=8, color=SOFT, ha="right")
    s.terminator(middle - 56, end + 36, 112, 22, "End of the turn")
    s.save(name)


@figure("manual-06-which-land")
def which_land(name):
    """The three lands of turn 1. The value of each one comes from the simulator, and it has to be the sum that is written."""
    options = {o["land"]: o["value"] for o in plays(1, "land")[0]["options"]}
    ways = {"Island": [("Island", "Ponder", 0.3), ("Forest", "Tangled Florahedron", 3), ("Dreamroot Cascade", COMMANDER, 10)],
            "Forest": [("Forest", None, 0), ("Island", "Tangled Florahedron", 3), ("Dreamroot Cascade", COMMANDER, 10)],
            "Dreamroot Cascade": [("Dreamroot Cascade", None, 0), ("Forest", "Tangled Florahedron", 3), ("Island", COMMANDER, 10)]}
    s = Sheet(760, 340)
    s.text(20, 16, "GAME 311, TURN 1: which of the three lands in hand?", size=8, color=SOFT, weight="bold")
    columns = (20, 218, 416)
    for x, title, weight in zip(columns, ("This turn", "Next turn", "The turn after that"), ("× 1", "× 0.5", "× 0.25")):
        s.text(x, 42, title, size=9, weight="bold")
        s.text(x + 178, 42, weight, size=8, color=SOFT, ha="right")
    s.text(618, 42, "Value of the land", size=9, weight="bold")
    for k, (land, way) in enumerate(ways.items()):
        y, best = 56 + 84 * k, land == "Island"
        if best:
            s.shape(12, y - 3, 736, 78, ACCENT_SOFT, radius=5, zorder=1)
        extra = 0.07 if land == "Dreamroot Cascade" else 0
        worth = extra + sum(value * part for (_l, _s, value), part in zip(way, (1, 0.5, 0.25)))
        assert abs(worth - options[land]) < 1e-9, (land, worth, options[land])
        for x, (played, spell, value) in zip(columns, way):
            tapped = played == "Dreamroot Cascade" and x == columns[0]
            s.card(x, y + 6, 178, played, "Land", h=22, note="tapped" if tapped else "")
            if spell:
                s.card(x, y + 32, 178, spell, kind(spell), h=22, note=f"+{value:g}")
            else:
                s.text(x + 4, y + 43, "no mana this turn" if tapped else "Ponder needs blue mana", size=8, color=SOFT)
        for x in columns[1:]:
            s.arrow((x - 17, y + 30), (x - 3, y + 30))
        s.text(618, y + 20, f"{options[land]:.2f}", size=15, weight="bold", color=ACCENT if best else INK)
        sums = " + ".join(f"{value * part:g}" for (_l, _s, value), part in zip(way, (1, 0.5, 0.25)) if value)
        s.text(618, y + 43, f"{sums}" + (" + 0.07" if extra else ""), size=8, color=SOFT)
        s.text(618, y + 58, "it is played" if best else "", size=8, weight="bold", color=ACCENT)
    s.text(20, 316, "Every row reaches the commander on turn 3. Only the Island pays for Ponder on the way.", size=8, color=SOFT)
    s.text(20, 331, "The 0.07 is 0.05 for a land that enters tapped plus 0.02 for one that makes both colours. It only decides between equal "
           "options.", size=8, color=SOFT)
    s.save(name)


def sources_row(s, x, y, sources, crossed=()):
    """The lands and other sources of mana, with the colours that each one makes."""
    colours = {"G": ("#3f8f4f", "white"), "U": ("#2f6fb5", "white"), "GU": ("#e8e3d3", INK), "": ("#d5d5d5", INK)}
    for k, (source, makes) in enumerate(sources):
        fill, ink = colours[makes]
        used = k in crossed
        s.shape(x + 58 * k, y, 52, 46, fill if not used else "#f0f0f0", radius=5)
        s.text(x + 58 * k + 26, y + 13, {"GU": "G or U", "": "any"}.get(makes, makes), size=9, weight="bold", ha="center",
               color=ink if not used else LINE)
        s.text(x + 58 * k + 26, y + 33, source, size=6.6, ha="center", color=ink if not used else LINE)


@figure("manual-07-paying")
def paying(name):
    """Nissa on turn 7 of the example, and a Bomb that the same mana could not pay for. Both are asked to the simulator."""
    from lib import mana
    pool = plays(7, "land")[0]["mana"]
    assert (pool["one colour"], pool["green among them"], pool["both colours"]) == (4, [1, 1], 2)
    assert mana.total(mana.pay(mana.Pool(0, 4, 1, 1, 2), 5, 2, 0)) == plays(7, "spell")[0]["left"]["total"] == 1
    assert mana.pay(mana.Pool(0, 4, 1, 1, 2), 5, 4, 0).free < 0
    sources = [("Forest", "G"), ("Island", "U"), ("Island", "U"), ("Island", "U"), ("Dreamroot\nCascade", "GU"), ("Fertile\nGround", "GU")]
    s = Sheet(760, 408)
    s.text(20, 16, "GAME 311, TURN 7: six sources of mana, and Nissa costs {3}{G}{G}", size=8, color=SOFT, weight="bold")
    steps = [("The sources", "One green, three blue, and two that make either colour", ()),
             ("1. Coloured mana, from the sources of one colour", "The Forest pays for one of the two green mana", (0,)),
             ("2. The colour that is missing, from the others", "Dreamroot Cascade pays for the other green mana", (0, 4)),
             ("3. The rest, from the sources of one colour first", "The three Islands. Fertile Ground is left, for any other spell",
              (0, 1, 2, 3, 4))]
    for k, (title, body, used) in enumerate(steps):
        y = 32 + 62 * k
        sources_row(s, 20, y, sources, used)
        s.text(392, y + 15, title, size=8.8, weight="bold")
        s.text(392, y + 33, body, size=8.5)
        if k:
            s.arrow((365, y - 26), (376, y - 26), (376, y + 20), (367, y + 20))
    s.shape(20, 292, 720, 100, FRAME, LINE, radius=6, width=1, zorder=0)
    s.text(34, 308, "THE SAME SIX SOURCES, AND INVOKE THE ANCIENTS: {1}{G}{G}{G}{G}", size=8, color=SOFT, weight="bold")
    s.text(34, 330, "It also costs five mana, and there are six. But only three sources can make green, and it needs four. It "
           "cannot be cast.", size=8.5)
    s.text(34, 348, "This is the only reason to reject a spell: no way of using the sources pays for it.", size=8.5)
    s.text(34, 374, "pay() in lib/mana.py", size=7.3, color=SOFT, mono=True)
    s.save(name)


@figure("manual-08-ponder")
def ponder(name):
    from lib import draw
    told = plays(1, "draw")[0]
    orders, shuffle = [v for kinds, v in told["chances"] if kinds[0] != "unknown"], told["chances"][-1][1]
    late, draw.LATER = draw.LATER, 0.0                  # the same game, if a Bomb on turn 5 is worth nothing
    [again] = [p for p in play()["turns"][0]["plays"] if p["what"] == "draw"]
    draw.LATER = late
    in_time = again["chances"][-1][1]
    s = Sheet(760, 304)
    s.text(20, 14, "GAME 311, TURN 1: THE TOP THREE CARDS OF THE LIBRARY", size=8, color=SOFT, weight="bold")
    for k, card in enumerate(told["sees"]):
        s.card(20 + 170 * k, 28, 162, card, kind(card), h=24)
    s.arrow((101, 56), (101, 84))
    s.process(20, 84, 250, 58, None, "Value of each option", f"the chance of casting a Bomb by turn 4,\nplus {late} × the chance of doing it on turn 5",
              "chance()")
    s.arrow((270, 113), (300, 113), (300, 98), (326, 98))
    s.arrow((270, 113), (300, 113), (300, 142), (326, 142))
    for y, value, title, body, best in ((78, max(orders), "Put them back, in any of the six orders", "they are drawn on turns 1 to 3", True),
                                        (122, shuffle, "Shuffle them away",
                                         f"{in_time:.3f} by turn 4, and {(shuffle - in_time) / late:.3f} on turn 5", False)):
        s.shape(326, y, 414, 40, ACCENT_SOFT if best else STEP)
        s.text(338, y + 13, title, size=8.5, weight="bold" if best else "normal")
        s.text(338, y + 28, body, size=8, color=SOFT)
        s.text(728, y + 20, f"{value:.3f}", size=13, weight="bold", ha="right", color=ACCENT if best else INK)
    s.text(20, 188, "THE PLAN IF THEY STAY", size=8, color=SOFT, weight="bold")
    draws = (*told["sees"], None)
    casts = ("Ponder", "Fertile Ground", "Adrix and Nev", "Sylvan Offering")
    for k in range(4):
        x = 20 + 183 * k
        s.text(x, 208, f"Turn {k + 1}", size=8.8, weight="bold")
        s.text(x, 230, "draws", size=7.6, color=SOFT)
        if draws[k]:
            s.card(x + 34, 220, 140, draws[k], kind(draws[k]), h=20, size=7.5)
        else:
            s.text(x + 38, 230, "any card", size=8, color=SOFT)
        s.text(x, 256, "casts", size=7.6, color=SOFT)
        s.card(x + 34, 246, 140, casts[k], kind(casts[k]), h=20, size=7.5)
        s.text(x + 34, 278, f"with {(1, 2, 4, 4)[k]} mana", size=7.8, color=SOFT)
    s.save(name)


@figure("manual-09-same-shuffles")
def same_shuffles(name):
    """A game in which the swap decides the plan, with both decks."""
    old, new = play(105), play(105, **SWAP)
    assert old["kept"] == new["kept"] and [a for a, b in zip(old["library"], new["library"]) if a != b] == SWAP["cut"]
    s = Sheet(760, 304)
    s.text(20, 14, "GAME 105 OF SEED 2026. THE OPENING HAND, WITH BOTH DECKS", size=8, color=SOFT, weight="bold")
    s.types(480, 14, gap=10)
    for k, card in enumerate(old["kept"]):
        s.card(20 + 103.5 * k, 28, 99, card, kind(card), h=32)
    x = [140 + 119 * k for k in range(4)]
    for k in range(4):
        s.text(x[k], 80, f"Turn {k + 1}", size=8.8, weight="bold")
    s.text(622, 80, "Result", size=8.8, weight="bold")
    start = ("Hinterland Harbor,\ntapped", "Forest and\nFertile Ground", "Island and\nthe commander")
    rows = [("Combine\nChrysalis", old, start + ("no land: 4 mana, and\nits three Bombs cost 5",), "The plan fails"),
            ("Forest", new, start + ("Forest: 5 mana,\nand it casts Vivien",), "The plan works")]
    for r, (title, game, does, verdict) in enumerate(rows):
        y = 92 + 104 * r
        s.shape(12, y, 736, 94, ACCENT_SOFT if r else FRAME, "#c9d2dc", radius=6, width=0.9, zorder=0)
        s.text(22, y + 25, title, size=9, weight="bold", spacing=1.0)
        s.text(122, y + 25, "draws", size=7.8, color=SOFT, ha="right")
        s.text(122, y + 66, "plays", size=7.8, color=SOFT, ha="right")
        for k in range(4):
            card = game["turns"][k]["draws"][0]
            s.card(x[k], y + 10, 112, card, kind(card), h=30, size=7.6)
            if k == 0:
                s.shape(x[k], y + 10, 112, 30, "none", ACCENT, radius=1, width=1.7, zorder=6)
            s.text(x[k], y + 66, does[k], size=7.8, spacing=1.05, weight="bold" if k == 3 else "normal")
        s.text(622, y + 25, verdict, size=9.2, weight="bold", color=ACCENT if r else INK)
        s.text(622, y + 66, f"first Bomb on turn {results(game)['DONE']}", size=7.8, color=SOFT)
    s.save(name)


def compiled_numbers():
    """What Figure 10 needs from the compiled simulator: the gain of the swap with a million games, and in twenty measurements with
    the same shuffles for both decks and with separate ones. It runs in another process."""
    import numpy as np
    from lib import optimization as sim
    (today, rule), (new, _), n = example_game.todays_deck(), example_game.todays_deck(**SWAP), 100_000

    def plan(deck, games, seed):
        return np.asarray(sim.simulate(deck, rule, games, seed))[:, sim.DONE] <= 4
    change = plan(new, 1_000_000, example_game.SEED).astype(int) - plan(today, 1_000_000, example_game.SEED)
    before = [plan(today, n, seed).mean() for seed in range(1, 41)]
    after = [plan(new, n, seed).mean() for seed in range(1, 21)]
    print(json.dumps({"gain": 100 * float(change.mean()), "margin": 196 * float(change.std()) / len(change) ** 0.5,
                      "same": [100 * float(b - a) for a, b in zip(before, after)],
                      "separate": [100 * float(b - a) for a, b in zip(before[20:], after)]}))


@figure("manual-10-comparison")
def comparison(name):
    program = subprocess.run([sys.executable, __file__, "compiled numbers"], stdout=subprocess.PIPE, text=True, check=True,
                             env={**os.environ, "NUMBA_DISABLE_JIT": "0"})
    data = json.loads(program.stdout)
    fig, ax = plt.subplots(figsize=(7.6, 2.3))
    ax.axvline(data["gain"], color=ACCENT, linewidth=1.2, linestyle="--", zorder=1)
    ax.annotate(f"+{data['gain']:.2f} ± {data['margin']:.2f}, with a million games", (data["gain"], 1.62), (6, 0), textcoords="offset points",
                color=ACCENT, va="center", size=8)
    for y, key in ((1, "same"), (0, "separate")):
        values = data[key]
        mean = sum(values) / len(values)
        deviation = (sum((v - mean) ** 2 for v in values) / (len(values) - 1)) ** 0.5
        ax.scatter(values, [y] * len(values), s=52, color="#257de0" if y else "#8c8c8c", alpha=0.7, edgecolor="white", linewidth=0.8,
                   zorder=3, clip_on=False)
        ax.annotate(f"mean {mean:.2f}, standard deviation {deviation:.2f}", (2.33, y), va="center", size=8.2)
        print(f"    {key} shuffles: {min(values):.2f} to {max(values):.2f}")
    ax.set(ylim=(-0.5, 1.75), xlim=(1.05, 3.05), xlabel="Gain in plan success (points), in 20 measurements of 100,000 games each")
    ax.set_yticks((1, 0), ["Same shuffles", "Separate shuffles"], color=INK)
    ax.set_xticks([1.2, 1.4, 1.6, 1.8, 2.0, 2.2])
    ax.grid(axis="x")
    ax.spines["left"].set_visible(False)
    fig.tight_layout()
    save(fig, name)


@figure("manual-11-cache")
def the_cache(name):
    s = Sheet(760, 420)
    x, w, act, wide = 20, 320, 440, 300
    middle, side = x + w / 2, act + wide / 2

    def otherwise(y, back, title, body, code):
        """What is done if there is nothing on the disk. It goes back to the line of steps at `back`."""
        s.arrow((x + w, y), (act, y), label="no", at=((x + w + act) / 2 - 2, y - 9))
        s.process(act, y - 20, wide, 40, None, title, body, code)
        s.arrow((side, y + 20), (side, back), (middle + 1, back))

    s.terminator(middle - 40, 10, 80, 20, "Start")
    down(s, middle, 30, 44)
    s.process(x, 44, w, 40, None, "Import the simulator", "compiled with Numba", "import lib.optimization")
    down(s, middle, 84, 98)
    s.decision(x, 98, w, 60, "Is this version compiled?", "files of lib/, libraries and processor")
    otherwise(128, 184, "Compile it, and keep the code", "about 19 seconds", "find_folder()")
    s.arrow((middle, 158), (middle, 200), label="yes", at=(middle + 8, 167), ha="left")
    s.process(x, 200, w, 40, None, "Describe the games", "nothing is played yet", "simulate(deck, rule)")
    down(s, middle, 240, 254)
    s.process(x, 254, w, 40, None, "Ask for the percentages", "", "summary(games)")
    down(s, middle, 294, 308)
    s.decision(x, 308, w, 60, "Are they on the disk?", "deck, rule, seed and games")
    otherwise(338, 390, "Play, and keep the percentages", "0.8 seconds for a million games", "remember()")
    s.arrow((middle, 368), (middle, 398), label="yes", at=(middle + 8, 376), ha="left")
    s.terminator(middle - 60, 398, 120, 20, "Percentages")
    s.save(name)


def first_simulator_fails():
    """Give the cards of the example, in the same order, to the simulator of Tests 1 to 6. It says on which turn and in which
    step of the plan it fails."""
    import numpy as np
    from lib import simulation
    game, (cards, _deck, types, scry) = story(), example_game.load_deck()
    ids = {c["name"]: k for k, c in enumerate(cards)}
    order = np.array([ids[c] for c in game["kept"] + game["library"]], dtype=np.uint8)
    old, simulation.mulligan = simulation.mulligan, lambda *args: (order.copy(), len(game["kept"]), 2)
    plan = [np.array(t, dtype=np.uint8) for t in ([1, 4], [1, 2], [1], [1, 3])]
    won, turn, step, _ = simulation.play_games(1, order, 2, 1, 0, 0, plan, 5, seed=1, card_types=types, card_scry=scry)
    simulation.mulligan = old
    return bool(won[0]), int(turn[0]) + 1, int(step[0]) + 1


@figure("manual-12-first-simulator")
def the_first_simulator(name):
    assert first_simulator_fails() == (False, 4, 1)     # it fails on turn 4, in the first step: the land
    s = Sheet(760, 316)
    s.text(20, 16, "THE SAME CARDS IN THE SAME ORDER, IN THE TWO SIMULATORS", size=8, color=SOFT, weight="bold")
    x = [150 + 152 * k for k in range(4)]
    for k in range(4):
        s.text(x[k], 40, f"Turn {k + 1}", size=9, weight="bold")
    rows = [("The first simulator", "It counts cards by type.\nEach turn needs its land.", "lib/simulation.py",
             (("Island", "Ponder"), ("Forest", "Fertile Ground"), ("Dreamroot Cascade", "Adrix and Nev"), (None, None)),
             ("a land: yes", "land and ramp: yes", "a land: yes", "")),
            ("Today's simulator", "It counts mana: each\ncard has its cost.", "lib/optimization.py",
             (("Island", "Ponder"), ("Forest", "Fertile Ground"), ("Dreamroot Cascade", "Adrix and Nev"), (None, "Sylvan Offering")),
             ("1 mana", "2 mana", "4 mana", "4 mana, and it costs 4"))]
    for r, (title, body, code, turns, notes) in enumerate(rows):
        y = 56 + 112 * r
        s.shape(12, y - 4, 736, 100, FRAME, "#c9d2dc", radius=6, width=0.9, zorder=0)
        s.text(24, y + 14, title, size=8.8, weight="bold")
        s.text(24, y + 40, body, size=7.4, color=SOFT)
        s.text(24, y + 66, code, size=7, color=SOFT, mono=True)
        for k, (land, spell) in enumerate(turns):
            if land:
                s.card(x[k], y + 6, 138, land, "Land", h=22, size=7.6)
            else:
                s.text(x[k] + 4, y + 17, "no land in hand", size=8, color=SOFT)
            if spell:
                s.card(x[k], y + 32, 138, spell, kind(spell), h=22, size=7.6)
            fails = r == 0 and k == 3
            s.text(x[k], y + 72, notes[k], size=8, color=INK if fails or (r and k == 3) else SOFT, weight="bold" if k == 3 else "normal")
        if r == 0:
            s.text(x[3] + 4, y + 43, "A step is missing:", size=8)
            s.text(x[3] + 4, y + 58, "the game is a failure", size=8, weight="bold")
        else:
            s.text(x[3], y + 86, "The plan is complete", size=8, color=ACCENT, weight="bold")
    s.text(20, 296, "In the first simulator the commander is not a step: it is taken for granted when the lands and the ramp piece arrive.",
           size=8, color=SOFT)
    s.save(name)


if __name__ == "__main__" and IN_ANOTHER_PROCESS:
    compiled_numbers()

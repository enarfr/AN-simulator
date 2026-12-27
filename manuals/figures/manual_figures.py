"""
The figures of simulation-manual.md. They are drawn by make_figures.py.

They follow one real game, which example_game.py plays with the functions of the simulator. So the cards, the values of each option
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


@figure("manual-01-map")
def map_of_the_simulator(name):
    s = Sheet(760, 530)
    s.text(20, 14, "BEFORE THE GAMES", size=8, color=SOFT, weight="bold")
    s.data(20, 34, 118, 58, "Decklist", "99 cards and\nthe commander")
    s.step(172, 28, 176, 70, "Read the cards", "types, costs, colours, text", "lib/cards.py, real_deck()", 3)
    s.data(382, 34, 142, 58, "Deck", "99 card numbers and\na table of their data")
    s.data(572, 34, 168, 58, "Mulligan rule", "which hands are kept, and\nwhat goes to the bottom")
    s.arrow((138, 63), (172, 63))
    s.arrow((348, 63), (382, 63))

    s.shape(20, 130, 720, 252, FRAME, LINE, radius=8, width=1, zorder=0)
    s.arrow((453, 92), (453, 108), (110, 108), (110, 152))
    s.arrow((656, 92), (656, 118), (270, 118), (270, 152))
    s.step(36, 152, 146, 68, "Shuffle", "seed and game number\ndecide the order", "shuffle()", 4)
    s.step(200, 152, 140, 68, "Mulligan", "keep the hand,\nor try again", "_open()", 5)
    s.arrow((182, 186), (200, 186))
    s.shape(372, 152, 350, 152, STEP)
    s.badge(374, 154, 6)
    s.text(547, 167, "Play turns 1 to 8", size=9, weight="bold", ha="center")
    s.text(547, 182, "_play()", size=7.3, color=SOFT, ha="center", mono=True)
    s.arrow((340, 186), (372, 186))
    white = dict(fill="#ffffff", edge="#c9d2dc")
    s.step(388, 196, 88, 68, "Draw", "the card of\nthe turn", "", None, **white)
    s.step(498, 196, 100, 68, "Land", "which one,\nand its mana", "lib/mana.py", 7, **white)
    s.step(620, 196, 88, 68, "Spells", "pay and\nresolve", "lib/draw.py", 8, **white)
    s.arrow((476, 230), (498, 230))
    s.arrow((598, 230), (620, 230))
    s.arrow((664, 264), (664, 282), (432, 282), (432, 264), label="next turn", at=(548, 292))
    s.badge(50, 252, 10)
    s.text(65, 252, "ONE GAME, repeated 1,000,000 times", size=8.5, weight="bold")
    s.text(65, 267, "_simulate() in lib/optimization.py", size=7.3, color=SOFT, mono=True)
    s.shape(36, 286, 316, 78, ACCENT_SOFT)
    s.text(48, 300, "The example of this manual: game 311 of seed 2026", size=8, weight="bold", color=ACCENT)
    s.text(48, 330, "It keeps its third hand, casts the commander on\nturn 3 and a Bomb on turn 4, and still has four\nuseful cards left.", size=8, spacing=1)
    s.step(416, 324, 262, 42, "Write one row of results", "16 numbers: when, how many, and what is left", "", 9, size=8, **white)
    s.arrow((547, 304), (547, 324))

    s.text(20, 408, "AFTER THE GAMES", size=8, color=SOFT, weight="bold")
    s.data(20, 426, 150, 58, "Table", "a row for each game")
    s.step(212, 420, 210, 70, "Turn rows into percentages", "count them, and add the margin", "summary()", 11)
    s.data(464, 426, 276, 58, "63.1% of the games", "the commander and a Bomb cast by turn 4,\nwith a margin of 0.1 points")
    s.arrow((547, 366), (547, 398), (145, 398), (145, 426))
    s.arrow((170, 455), (212, 455))
    s.arrow((422, 455), (464, 455))
    s.text(20, 514, "Each box is a step, and its number is the section that explains it. A sheet with a folded corner is data.", size=8,
           color=SOFT)
    s.save(name)


def story():
    """The example game. It is played only once, whatever the number of figures that need it."""
    if not hasattr(story, "told"):
        example_game.watch()
        story.told = example_game.tell()
    return story.told


def kind(name):
    return example_game.TYPE.get(name, "Commander")


def mana_of(turn):
    """The mana that a turn had, and what was left of it."""
    paid = [p for p in turn["plays"] if "left" in p]
    return paid[0]["mana"]["total"], paid[-1]["left"]["total"]


@figure("manual-02-example-game")
def the_example_game(name):
    game = story()
    s = Sheet(760, 416)
    s.text(20, 16, "THE HAND THAT IS KEPT, the third one. Avenger of Zendikar went to the bottom of the library", size=8, color=SOFT,
           weight="bold")
    for k, card in enumerate(game["kept"]):
        s.card(20 + 121 * k, 30, 117, card, kind(card), h=22, size=7.5)
    s.types(20, 70)
    columns = (20, 62, 208, 342, 576, 644)
    for x, title in zip(columns, ("Turn", "Draws", "Land", "Casts", "Mana spent", "")):
        s.text(x, 100, title, size=8, color=SOFT, weight="bold")
    comments = {1: "sets up the plan", 2: "one mana ahead", 3: "the commander", 4: "Bomb: plan done"}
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
            card = p.get("card", "Adrix and Nev, Twincasters")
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
    s.text(20, 406, "A black dot is one mana spent, and a white dot is one mana left over. Rampant Growth brings in an Island, tapped.",
           size=8, color=SOFT)
    s.save(name)


@figure("manual-03-mulligan")
def the_mulligan(name):
    game = story()
    s = Sheet(760, 420)
    s.step(20, 26, 150, 62, "Shuffle and look", "at the first seven cards", "shuffle()")
    s.question(222, 22, 214, 70, "Would the cards that are\nleft meet the rule?", "keep[mulligans, hand]")
    s.step(500, 26, 240, 62, "Keep the hand", "and put back 0, 0, 1, 2, 3 or 4 cards", "bottom[mulligans, hand]")
    s.arrow((170, 57), (222, 57))
    s.arrow((436, 57), (500, 57), label="yes", at=(464, 48))
    s.arrow((329, 92), (329, 116), (95, 116), (95, 88), label="no: a mulligan. The first one is free, and the fifth is the last one",
            at=(212, 127))
    s.text(500, 106, "Afterwards the rest of the library is shuffled:", size=8, color=SOFT)
    s.text(500, 119, "40 cards, more than any game can use.", size=8, color=SOFT)
    verdicts = ("no ramp: a free mulligan", "no ramp again: a second mulligan, which costs a card", "3 lands and 1 ramp piece: kept")
    s.text(20, 160, "GAME 311. The rule asks for 2 or more lands and 1 or more ramp pieces", size=8, color=SOFT, weight="bold")
    s.types(430, 160)
    for k, (hand, verdict) in enumerate(zip(game["hands"], verdicts)):
        y = 180 + 76 * k
        s.badge(29, y + 9, k + 1, ACCENT if k == 2 else LINE)
        s.text(46, y + 9, verdict, size=8.5, weight="bold" if k == 2 else "normal")
        for j, card in enumerate(hand):
            back = k == 2 and card in game["back"]
            s.card(20 + 103.5 * j, y + 24, 99, card, kind(card), h=34, faded=k < 2)
            if back:
                s.shape(20 + 103.5 * j, y + 24, 99, 34, "none", ACCENT, radius=1, width=1.6, dashed=True, zorder=6)
    s.text(20, 408, "In the third hand, one card has to go back. It is Avenger of Zendikar (dashed), the first of the two Others in the hand.",
           size=8, color=SOFT)
    s.save(name)


@figure("manual-04-life-of-a-game")
def the_life_of_a_game(name):
    game = story()
    row = dict(zip(example_game.COLUMNS, game["row"]))
    s = Sheet(760, 300)
    left, wide = 112, 80.5
    x = [left + wide * k for k in range(8)]
    s.step(20, 40, 80, 96, "Before\nturn 1", "shuffle,\nmulligan", "", None, size=8)
    s.text(left, 14, "THE PLAN", size=8, color=ACCENT, weight="bold")
    s.text(x[4], 14, "THE GAME GOES ON: late plans, second Bombs, cards left", size=8, color=SOFT, weight="bold")
    s.shape(left - 4, 26, 4 * wide, 116, ACCENT_SOFT, zorder=1)
    aims = ("a land and\na draw spell", "a land and\na ramp piece", "a land, the\ncommander", "a land and\na Bomb")
    did = ("Island,\nPonder", "Forest,\nFertile Ground", "Dreamroot C.,\ncommander", "Sylvan\nOffering", "Rampant Gr.,\nNegate",
           "Sicarian\nInfiltrator", "Island,\nNissa", "Spell\nSwindle")
    for k in range(8):
        s.step(x[k], 40, wide - 8, 60, f"Turn {k + 1}", aims[k] if k < 4 else "Bombs, ramp\nand Others", size=7.1,
               fill="#ffffff" if k < 4 else STEP, edge="#c9d2dc" if k < 4 else "none")
        s.text(x[k] + (wide - 8) / 2, 121, did[k], size=7.4, color=ACCENT, ha="center")
        s.arrow((x[k] - 8 if k else 100, 70), (x[k], 70))
    s.text(160, 160, "WHAT IS WRITTEN DOWN, AND WHEN", size=8, color=SOFT, weight="bold")
    groups = [(20, 98, 60, "Opening hand", ("HAND", "MULLIGANS", "KEPT")), (126, 100, x[0] + 36, "Turn 1", ("DRAW_SEEN",)),
              (234, 96, None, "The first time", ("DRAW_TURN", "COMMANDER", "DONE")),
              (338, 98, x[3] + 36, "End of turn 4", ("LANDS4", "RAMP4", "USEFUL4", "BOMBS4", "ANSWERS4")),
              (444, 90, None, "Up to turn 6", ("BOMBS6",)), (542, 94, None, "Turns 5 to 8", ("MANA58", "IDLE58")),
              (644, 96, x[7] + 36, "End of turn 8", ("USEFUL8",))]
    for gx, w, line, title, columns in groups:
        s.shape(gx, 176, w, 24 + 17 * 5, "#ffffff", "#c9d2dc", radius=4)
        s.text(gx + 8, 189, title, size=7.8, weight="bold")
        for k, column in enumerate(columns):
            s.text(gx + 8, 206 + 17 * k, column, size=7.2, mono=True, color=SOFT)
            s.text(gx + w - 8, 206 + 17 * k, str(row[column]), size=8.2, weight="bold", color=ACCENT, ha="right")
        if line:
            s.arrow((line, 144 if line > 100 else 136), (line, 176))
    s.save(name)


@figure("manual-05-a-turn")
def a_turn_inside(name):
    s = Sheet(760, 590)
    s.text(20, 14, "START OF THE TURN", size=8, color=SOFT, weight="bold")
    s.step(20, 30, 172, 62, "Untap", "what entered tapped\ncan now be used", "start_turn()", size=8)
    s.step(214, 30, 146, 62, "Draw a card", "and any card that a\ndraw spell still owes", "", size=8)
    s.step(382, 30, 160, 62, "Free draw spells", "Gitaxian Probe: no mana", "cast_free()", size=8)
    s.step(564, 30, 176, 62, "Play a land", "the best one in hand (Figure 6)", "put_best_land()", size=8)
    for a, b in ((192, 214), (360, 382), (542, 564)):
        s.arrow((a, 61), (b, 61))
    s.shape(20, 124, 720, 396, FRAME, LINE, radius=8, width=1, zorder=0)
    s.text(190, 140, "SPELLS, one after another while there is mana", size=8, color=SOFT, weight="bold")
    s.arrow((652, 92), (652, 108), (172, 108), (172, 156))
    rows = [("Is there any mana left?", "total()", None, None, None),
            ("Is the commander still to be cast,\nand can it be paid for?", "pay_commander()", "Cast the commander", "4 mana: {2}{G}{U}",
             ""),
            ("Is it in play, and is there\na Bomb that can be paid for?", "dearest()", "Cast that Bomb", "the most expensive one", ""),
            ("A ramp piece, or an Other\nfrom turn 5 on?", "_next_play()", "Cast it", "a ramp piece may find a land:\nput it into play, and shuffle",
             "cast_ramp()"),
            ("A 1-mana draw spell?", "_draw_spell()", "Cast it", "if it finds a land and none\nhas been played, play it", "cast_spell()")]
    top, tall = 156, 72
    for k, (question, code, title, body, does) in enumerate(rows):
        y = top + tall * k
        s.question(56, y, 232, 56, question, code, size=8)
        if k:
            s.arrow((172, y - tall + 56), (172, y), label="yes" if k == 1 else "no", at=(188, y - 9))
        if title:
            s.step(364, y - 4, 220, 64, title, body, does, size=8, fill="#ffffff", edge="#c9d2dc")
            s.arrow((288, y + 28), (364, y + 28), label="yes", at=(322, y + 20))
            s.ax.plot((584, 650), (y + 28, y + 28), color=LINE, linewidth=1.4, zorder=3)
    s.arrow((650, top + 4 * tall + 28), (650, top + 14), (288, top + 14))
    s.text(660, top + 88, "after each\nspell, ask\nagain from\nthe top", size=8, color=SOFT)
    s.arrow((56, top + 28), (38, top + 28), (38, 530), (172, 530), (172, 544), label="no", at=(46, top + 19))
    s.ax.plot((172, 172), (top + 4 * tall + 56, 530), color=LINE, linewidth=1.4, zorder=3)
    s.text(188, 511, "no", size=8, color=SOFT, ha="center")
    s.step(56, 544, 232, 38, "End of the turn", "on turns 4 and 8, the hand is counted", size=8)
    s.save(name)


def plays(turn, what):
    """The plays of that kind in a turn of the example."""
    return [p for p in story()["turns"][turn - 1]["plays"] if p["what"] == what]


@figure("manual-06-which-land")
def which_land(name):
    """The three lands of turn 1. The value of each one comes from the simulator, and it has to be the sum that is written."""
    options = {o["land"]: o["value"] for o in plays(1, "land")[0]["options"]}
    commander = "Adrix and Nev, Twincasters"
    ways = {"Island": [("Island", "Ponder", 0.3), ("Forest", "Tangled Florahedron", 3), ("Dreamroot Cascade", commander, 10)],
            "Forest": [("Forest", None, 0), ("Island", "Tangled Florahedron", 3), ("Dreamroot Cascade", commander, 10)],
            "Dreamroot Cascade": [("Dreamroot Cascade", None, 0), ("Forest", "Tangled Florahedron", 3), ("Island", commander, 10)]}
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
    told = plays(1, "draw")[0]
    orders, shuffle = [v for kinds, v in told["chances"] if kinds[0] != "unknown"], told["chances"][-1][1]
    s = Sheet(760, 330)
    s.text(20, 16, "GAME 311, TURN 1: Ponder looks at the top three cards of the library", size=8, color=SOFT, weight="bold")
    for k, card in enumerate(told["sees"]):
        s.card(20 + 170 * k, 30, 162, card, kind(card), h=24)
    s.arrow((101, 58), (101, 92))
    s.question(20, 92, 260, 58, "Which option gives the best chance\nof casting a Bomb by turn 4?", "chance()")
    s.arrow((280, 121), (330, 121), (330, 108), (352, 108))
    s.arrow((280, 121), (330, 121), (330, 152), (352, 152))
    for y, value, title, body, best in ((88, max(orders), "Put them back, in any of the six orders", "the three cards come on turns 1 to 3 anyway",
                                         True), (132, shuffle, "Shuffle them away", "the next cards are not known", False)):
        s.shape(352, y, 388, 40, ACCENT_SOFT if best else STEP)
        s.text(364, y + 13, title, size=8.5, weight="bold" if best else "normal")
        s.text(364, y + 28, body, size=8, color=SOFT)
        s.text(728, y + 20, f"{value:.3f}", size=13, weight="bold", ha="right", color=ACCENT if best else INK)
    s.text(20, 196, "WHAT THE PLAYER EXPECTS IF THEY STAY, IN A SIMPLIFIED GAME", size=8, color=SOFT, weight="bold")
    draws = (told["sees"][0], told["sees"][1], told["sees"][2], "the next card")
    casts = ("Ponder", "Fertile Ground", "Adrix and Nev", "Sylvan Offering")
    for k in range(4):
        x = 20 + 183 * k
        s.text(x, 218, f"Turn {k + 1}", size=8.8, weight="bold")
        s.text(x, 236, "draws", size=7.6, color=SOFT)
        if k < 3:
            s.card(x + 34, 226, 140, draws[k], kind(draws[k]), h=20, size=7.5)
        else:
            s.text(x + 38, 236, "any card", size=8, color=SOFT)
        s.text(x, 262, "casts", size=7.6, color=SOFT)
        s.card(x + 34, 252, 140, casts[k], kind(casts[k]), h=20, size=7.5)
        s.text(x + 34, 284, f"with {(1, 2, 4, 4)[k]} mana", size=7.8, color=SOFT)
    s.text(20, 314, "All the orders are worth the same, so the cards stay as they were, and Ponder draws the first one: Nissa.", size=8,
           color=SOFT)
    s.save(name)


def compiled_numbers():
    """What needs the compiled simulator, for Figure 10: how the percentage of today's deck settles down, and the gain of one
    more land measured twenty times, with the same shuffles for both decks and with others. It runs in another process."""
    import numpy as np
    from lib import optimization as sim
    (deck, rule), n = example_game.todays_deck(), 100_000
    more = sim.real_deck(["Combine Chrysalis"], "L", real_costs=True)

    def plan(cards, games, seed):
        return np.asarray(sim.simulate(cards, rule, games, seed))[:, sim.DONE] <= 4
    today = plan(deck, 1_000_000, example_game.SEED)
    points = np.unique(np.geomspace(50, len(today), 160).astype(int))
    before = [plan(deck, n, seed) for seed in range(1, 41)]
    after = [plan(more, n, seed) for seed in range(1, 21)]
    print(json.dumps({"games": points.tolist(), "rate": (100 * np.cumsum(today)[points - 1] / points).tolist(),
                      "same": [100 * float(b.mean() - a.mean()) for a, b in zip(before, after)],
                      "other": [100 * float(b.mean() - a.mean()) for a, b in zip(before[20:], after)]}))


@figure("manual-09-random-numbers")
def random_numbers(name):
    s = Sheet(760, 384)
    games, block = 1_000_000, 4096
    blocks = -(-games // block)
    s.text(20, 16, f"ONE MILLION GAMES: {blocks} blocks of {block:,}, shared among the threads of the processor", size=8, color=SOFT,
           weight="bold")
    across, threads, cell = 49, 16, 14.7
    for k in range(blocks):
        x, y = 20 + cell * (k % across), 30 + 15 * (k // across)
        thread = k * threads // blocks
        fill = ACCENT if k == 0 else ("#b9cbe0" if thread % 2 else "#d9e3ee")
        s.ax.add_patch(plt.Rectangle((x, y), cell - 1.8, 13, facecolor=fill, edgecolor="none", zorder=2))
    s.text(20, 118, "Each change of tone is another thread (here there are 16). The dark block has games 0 to 4,095.", size=8, color=SOFT)
    s.arrow((26, 44), (12, 44), (12, 150), (20, 150))
    s.step(20, 132, 150, 40, "Game 311", "in the first block", "", None, fill=ACCENT_SOFT)
    s.data(214, 132, 150, 40, "Seed 2026, game 311")
    s.step(408, 132, 170, 40, "A number for this game", "", "_mix(), in lib/mana.py")
    s.arrow((170, 152), (214, 152))
    s.arrow((364, 152), (408, 152))
    s.text(20, 204, "FROM THAT NUMBER, A SEPARATE SERIES FOR EACH THING", size=8, color=SOFT, weight="bold")
    s.arrow((493, 172), (493, 190), (493, 218))
    streams = [("First hand", "no ramp"), ("Second hand", "no ramp"), ("Third hand", "kept"), ("The library", "continues from\nthe third hand"),
               ("The opponents", "their colours\nand lands")]
    s.ax.plot((86, 674), (218, 218), color=LINE, linewidth=1.4, zorder=3)
    for k, (title, body) in enumerate(streams):
        x = 20 + 147 * k
        if k == 3:
            s.arrow((x - 15, 262), (x, 262))
        else:
            s.arrow((x + 66, 218), (x + 66, 234))
        s.step(x, 234, 132, 58, title, body, "", None, fill=ACCENT_SOFT if k in (2, 3) else STEP)
    s.text(20, 318, "WHY IT IS DONE THIS WAY", size=8, color=SOFT, weight="bold")
    s.text(20, 336, "• It does not matter which thread plays the game, or in which order: it always gets the same cards.", size=8.5)
    s.text(20, 353, "• Another deck or another rule sees the same shuffles in game 311, so two options can be compared game by game.", size=8.5)
    s.text(20, 370, "• A rule that takes one more mulligan does not move the cards of the other hands.", size=8.5)
    s.save(name)


@figure("manual-10-how-sure")
def how_sure(name):
    program = subprocess.run([sys.executable, __file__, "compiled numbers"], stdout=subprocess.PIPE, text=True, check=True,
                             env={**os.environ, "NUMBA_DISABLE_JIT": "0"})
    data = json.loads(program.stdout)
    fig, (left, right) = plt.subplots(1, 2, figsize=(7.6, 2.9), width_ratios=(1.15, 1))
    games, rate = data["games"], data["rate"]
    margin = [196 * (p / 100 * (1 - p / 100) / n) ** 0.5 for n, p in zip(games, rate)]
    left.fill_between(games, [p - m for p, m in zip(rate, margin)], [p + m for p, m in zip(rate, margin)], color="#cce3fd", linewidth=0)
    left.plot(games, rate, color="#257de0")
    left.set(xscale="log", xlim=(50, 1_000_000), ylim=(45, 80), title="The percentage settles down", xlabel="Games played",
             ylabel="Plan success (%)")
    left.set_xticks([100, 1000, 10_000, 100_000, 1_000_000], ["100", "1,000", "10,000", "100,000", "1 million"])
    left.minorticks_off()
    left.grid(axis="y")
    left.annotate("63.1 ± 0.1", (1_000_000, rate[-1]), (-4, 10), textcoords="offset points", ha="right", weight="bold")
    left.annotate("The band is the 95% margin", (130, 72.6), color=SOFT)
    for y, key, title in ((1, "same", "Both decks see\nthe same shuffles"), (0, "other", "Each deck has\nits own shuffles")):
        right.scatter(data[key], [y] * len(data[key]), s=46, color="#257de0" if y else "#8c8c8c", alpha=0.75, edgecolor="white",
                      linewidth=0.8, zorder=3, clip_on=False)
    right.set(yticks=(1, 0), ylim=(-0.6, 1.6), xlim=(0.8, 2.8), title="One more land, measured 20 times",
              xlabel="Gain (points), with 100,000 games")
    right.set_yticklabels(["Both decks see\nthe same shuffles", "Each deck has\nits own shuffles"], color=INK)
    right.grid(axis="x")
    right.spines["left"].set_visible(False)
    fig.tight_layout(w_pad=2.5)
    print("   same shuffles:", f"{min(data['same']):.2f} to {max(data['same']):.2f}", " others:",
          f"{min(data['other']):.2f} to {max(data['other']):.2f}")
    save(fig, name)


@figure("manual-11-kept-on-disk")
def kept_on_disk(name):
    s = Sheet(760, 362)
    for x, title in ((20, "WHEN A PROGRAM STARTS"), (392, "WHEN A PERCENTAGE IS ASKED FOR")):
        s.text(x, 16, title, size=8, color=SOFT, weight="bold")
    columns = [(20, "A program imports the simulator", "from lib.optimization import ...",
                "Is this version of the code\nalready compiled?", "find_folder()", "Load it", "about 1 second", "Compile it, and keep it",
                "about 19 seconds, only once", "The simulator is ready", ""),
               (392, "A deck and a rule", "games = simulate(deck, rule)", "Are the percentages of\nthese games on the disk?", "recall()",
                "Read them", "no game is played", "Play, and keep them", "0.8 seconds for a million", "The percentages",
                "summary(games)")]
    for x, title, code, question, asks, yes, yes_note, no, no_note, end, end_code in columns:
        s.step(x, 32, 348, 44, title, "", code)
        s.arrow((x + 174, 76), (x + 174, 102))
        s.question(x + 54, 102, 240, 60, question, asks)
        for side, label, name_, note in ((x, "yes", yes, yes_note), (x + 180, "no", no, no_note)):
            s.arrow((x + (54 if label == "yes" else 294), 132), (side + (24 if label == "yes" else 144), 132),
                    (side + (24 if label == "yes" else 144), 196), label=label, at=(side + (12 if label == "yes" else 156), 164))
            s.step(side, 196, 168, 48, name_, note, "", None, fill="#ffffff", edge="#c9d2dc")
            s.arrow((side + 84, 244), (side + 84, 274))
        s.step(x, 274, 348, 40, end, "", end_code, None, fill=ACCENT_SOFT)
    s.text(20, 340, "Both are kept in the folder ~/.cache/an-simulator, with another one inside for each version of lib/, the "
           "libraries and the processor.\nIt can be deleted at any time: the simulator makes it again.", size=8, color=SOFT)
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

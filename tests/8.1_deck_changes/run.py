"""What does each change add to the same deck, one step after another?

    python tests/8.1_deck_changes/run.py                  # all the parts
    python tests/8.1_deck_changes/run.py steps order      # only some of them: the rows of the others stay in the table

It writes results.csv here, after each part. The deck starts as it is today, and each step of the study changes it for the next one.
The last one is revision 2 as the owner decided it on 30 December 2026 (FINAL). What has changed in it since then is in SINCE, and only the
last two parts play it. All the versions play the same 2 million games, those of tests/5.1_ramp_ranking/pieces.py: they are the ones of
lib/optimization.py, but they also know the spells with a land on the other face, and more ramp pieces. The parts:

    check       the changes give the list of data/revision-2.txt, and the first steps play the same games as lib/optimization.py
    steps       the deck after each step
    options     what else could be done in each step
    lands       the deck after step 6 with more lands, and other ways to have them
    changes     each change alone in today's deck, and what revision 2 loses without it
    order       the changes one after another, from the one that adds most to the one that adds least
    final       revision 2 with something different
    types       revision 2 with one card more or one fewer of each type
    revisions   from revision 1 to revision 2 as it is now, one change after another
    decisions   the next decisions for revision 2

The last two are the numbers of manuals/revision-2-changes.md.
"""
import csv
import sys
from collections import Counter
from math import comb
from pathlib import Path

import numpy as np

HERE, ROOT = Path(__file__).parent, Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "tests" / "5.1_ramp_ranking"), str(ROOT)]
import pieces
from lib import optimization as simulator
from lib.cards import read_decklist
from lib.mana import bits
from lib.optimization import B, D, L, O, R, real_deck, rule_policy, simulate
from pieces import BOMBS4, BOMBS6, COMMANDER, DONE, HAND, LANDS4, PIECES, SIMULATOR, USEFUL4, make_deck, spell_land

N, SEED = 2_000_000, 2027                                # the same games as tests/2.1_deck_optimization

# --- The mulligan ---
OLD_RULE = rule_policy({"L": 2, "R": 1}, 5)              # today's: 2 lands and 1 ramp piece in every hand, and Others go back first
SEVEN, SIX = [{"L": 2, "R": 1, "B": 1}, {"L": 3, "Lmax": 4, "R": 1, "Rmax": 1}], [{"L": 2, "R": 1}, {"L": 3, "B": 1}]
FIVE, RAMP_TOO = [{"L": 2}, {"L": 1, "R": 1}], {"L": 2, "R": 1}
back = {"priority": (R, L, O, D, B), "hold": {"L": 3, "R": 1, "B": 1}}          # what the new rule puts back
NEW_RULE = rule_policy((SEVEN, SEVEN, RAMP_TOO, FIVE, {}), 4, **back)            # the one of revision 2 until tests/8.4_mulligan_rule
FOUND_RULE = rule_policy((SEVEN, SEVEN, SIX, FIVE, {}), 4, **back)               # the one of Test 2.1: 6 cards can also be three lands and a Bomb
PUT_BACK = rule_policy(RAMP_TOO, 5, **back)              # today's hands, but with the new order to put cards back
ASK_BOMB = rule_policy((SEVEN, SEVEN, RAMP_TOO, RAMP_TOO, RAMP_TOO, {}), 5, **back)              # and the new hands of 7

# --- The cards: what comes in for each one that leaves. The owner has decided both lists, and the pairs only keep 99 cards in every step ---
LANDS = {"Littjara Mirrorlake": "Willowrush Verge", "Mosswort Bridge": "Waterlogged Grove", "Myriad Landscape": "Barkchannel Pathway"}
DRAW = {"Brainstorm": "Portent", "Opt": "Serum Visions"}
RAMP = {"Explore": "Wild Growth", "Lotus Cobra": "Birds of Paradise", "Growth Spiral": "The Earth King",
        "Planar Genesis": "Irenicus's Vile Duplication"}
BOMBS = {"Gruff Triplets": "Biowaste Blob", "Rampaging Baloths": "Multiversal Recruitment", "Avenger of Zendikar": "Applied Geometry",
         "Hornet Queen": "Springleaf Parade", "Deep Forest Hermit": "Garruk, Curse Breaker"}
ANSWERS = {"Rapid Hybridization": "Sink into Stupor", "Kenrith's Transformation": "Bridgeworks Battle"}
LAST_LAND = {"Up the Beanstalk": "Misty Rainforest"}
FINAL = LANDS | DRAW | RAMP | BOMBS | ANSWERS | LAST_LAND
# What has changed in revision 2 since 30 December, in order. They are pairs, because the same card can leave more than once
SINCE = [("Island", "Overlord of the Hauntwoods"),       # the owner, on 31 December
         ("Island", "Forest"),                           # tests/8.3_basic_lands: 12 Forests and 8 Islands
         ("Fertile Ground", "Arcane Denial"),            # the owner, on 1 January 2027, with the ranking of tests/7.4_counterspell_ranking
         ("Idol of Oblivion", "Fierce Guardianship")]    # the same day
REVISION_2 = [*FINAL.items(), *SINCE]                    # the list of data/revision-2.txt
DECEMBER_31 = [*FINAL.items(), *SINCE[:2]]               # the list of that day: tests/7.4_counterspell_ranking, 8.3_basic_lands and 8.4_mulligan_rule
# The proposal of this study before the owner decided, with 18 changes. Three of the Others that left were not chosen: here, the first three of OTHERS
OTHERS = ["Combine Chrysalis", "Idol of Oblivion", "Rhystic Study", "Toski, Bearer of Secrets"]          # to the simulator, all of them are the same card
OLD_RAMP = {"Explore": "Wild Growth", "Growth Spiral": "Utopia Sprawl", "Planar Genesis": "Search for Tomorrow", "Lotus Cobra": "Birds of Paradise",
            "Ilysian Caryatid": "Irenicus's Vile Duplication", "Fanatic of Rhonas": "The Earth King"}
REVISION_1 = LANDS | {"Island": "Misty Rainforest"} | DRAW | OLD_RAMP | {
    "Gruff Triplets": "Biowaste Blob", "Kenrith's Transformation": "Multiversal Recruitment", "Rapid Hybridization": "Tyranid Invasion"} | dict(
    zip(OTHERS, ("Applied Geometry", "Sink into Stupor", "Bridgeworks Battle")))
# What is not in data/candidates.txt. All that the simulator needs of a Bomb is its cost, and of the two spells with a land on the other
# face, the colour of the land and the cost of the spell
GENERIC = {"Tyranid Invasion": ("B", 4, "G"), "Inscription of Insight": ("B", 4, "U"), "Sink into Stupor": spell_land("U", 3),
           "Bridgeworks Battle": spell_land("G", 3), "Disciple of Freyalise": spell_land("G", 6)}
MORE_BOMBS = [("B", 4, "U"), ("B", 4, "G")]              # any other Bombs of 4 mana
AT_FIVE = {"Irenicus's Vile Duplication": ("B", 5, "U"), "The Earth King": ("B", 5, "G"), "Applied Geometry": ("B", 5, "GU"),
           "Biowaste Blob": ("B", 5, "GG"), "Multiversal Recruitment": ("B", 5, "U")}
at_five = lambda changes: {old: AT_FIVE.get(new, new) for old, new in changes.items()}
without = lambda changes, *names: {old: new for old, new in changes.items() if old not in names}

COLUMNS = ("part", "step", "deck", "plan success", "with cards left", "commander on turn 3", "plan by turn 5", "second Bomb by turn 6",
           "fails: no commander on turn 3", "fails: no Bomb", "fails: no mana for the Bomb", "3 or more spare lands on turn 4",
           "cards in the opening hand")
rows, played = [], {}
pairs = lambda changes: list(changes.items()) if isinstance(changes, dict) else list(changes)


def deck_with(changes):
    """Today's deck after some changes, for the games of pieces.py. They are a dictionary, or pairs of the card that leaves and the one that
    comes in."""
    ramp = [(old, new) for old, new in pairs(changes) if new in PIECES]
    rest = [(old, GENERIC.get(new, new)) for old, new in pairs(changes) if new not in PIECES]
    leave = [old for old, _ in rest]
    if not ramp:                                         # make_deck needs a piece: this one stays as it is
        stays = next(name for name in ("Rampant Growth", "Farseek") if name not in leave)
        ramp = [(stays, stays)]
    (old, new), *more = ramp
    return make_deck(new, cut=old, more=more, swaps=(leave, [new for _, new in rest]))


def play(changes, rule=NEW_RULE, need=""):
    """The games of today's deck after some changes. `need` is a colour that the lands of a hand of 7 must make."""
    return pieces._games(N, *deck_with(changes), *rule, SEED, SIMULATOR, bits(need))


def rates(done, commander, useful, second, lands, bombs, hand):
    """The columns of the table, from those of the games."""
    plan, on_time = done <= 4, commander <= 3
    values = (plan, plan & (useful >= 3), on_time, done <= 5, second >= 2, ~plan & ~on_time, ~plan & on_time & (bombs == 0),
              ~plan & on_time & (bombs > 0), lands >= 3)
    return [100 * float(np.mean(v)) for v in values] + [float(np.mean(hand))]


def add(part, step, deck, values):
    rows.append(dict(zip(COLUMNS, (part, step, deck, *(round(v, 4) for v in values)))))       # with fewer decimals, they would be rounded twice
    print(f"{part:8}{step:3} {deck[:96]:96}", *(f"{v:6.2f}" for v in values), flush=True)
    return values


def test(part, step, deck, changes, rule=NEW_RULE, need=""):
    key = repr((sorted(pairs(changes), key=repr), rule[0].tobytes(), rule[1].tobytes(), need))
    if key not in played:
        g = play(changes, rule, need)
        played[key] = rates(*(g[:, c] for c in (DONE, COMMANDER, USEFUL4, BOMBS6, LANDS4, BOMBS4, HAND)))
    return add(part, step, deck, played[key])


def ideal(part, step, deck, changes, **mana):
    """The same with an easier mana: colours=False, any mana pays for anything; tapped=False, no land enters tapped."""
    g = np.asarray(simulate(real_deck(list(changes), [GENERIC.get(new, new) for new in changes.values()], True, **mana), NEW_RULE, N, SEED))
    s = simulator
    add(part, step, deck, rates(*(g[:, c] for c in (s.DONE, s.COMMANDER, s.USEFUL4, s.BOMBS6, s.LANDS4, s.BOMBS4, s.HAND))))


STEPS = [("today's deck", {}), ("the new mulligan", {}), ("three lands that enter untapped", LANDS), ("two draw cards", DRAW),
         ("four ramp pieces become two of one mana and two Bombs", RAMP), ("five expensive or weak cards become Bombs", BOMBS),
         ("two answers become spells with a land", ANSWERS), ("the last land: revision 2", LAST_LAND)]


def until(step):
    """The changes of all the steps until that one, the first being 1."""
    return {old: new for _, changes in STEPS[:step] for old, new in changes.items()}


def check():
    names = lambda *path: Counter({c["name"]: c["quantity"] for c in read_decklist(*path)})
    changed, listed = names() - Counter(old for old, _ in REVISION_2) + Counter(new for _, new in REVISION_2), names(ROOT / "data" / "revision-2.txt")
    assert changed == listed, (changed - listed, listed - changed)
    print(f"today's deck with the {len(FINAL)} changes of 30 December and the {len(SINCE)} since then is the list of revision 2", flush=True)
    s = simulator
    for step in range(1, 5):
        rule, changes = OLD_RULE if step == 1 else NEW_RULE, until(step)
        a = play(changes, rule)
        b = np.asarray(simulate(real_deck(list(changes), list(changes.values()), real_costs=True), rule, N, SEED))
        late = lambda turn: np.where(turn > 6, 99, turn)                       # the games of pieces.py end on turn 6
        same = [(a[:, x] == (late(b[:, y]) if y in (s.DONE, s.COMMANDER) else b[:, y])).all() for x, y in (
            (DONE, s.DONE), (COMMANDER, s.COMMANDER), (USEFUL4, s.USEFUL4), (BOMBS6, s.BOMBS6), (LANDS4, s.LANDS4), (BOMBS4, s.BOMBS4),
            (HAND, s.HAND))]
        assert all(same), (step, same)
        print(f"step {step}: the same {N:,} games as lib/optimization.py", flush=True)


def steps():
    for k, (name, _) in enumerate(STEPS, 1):
        test("steps", k, name, until(k), OLD_RULE if k == 1 else NEW_RULE)


def options():
    part = "options"
    test(part, 2, "today's hands, with the new order to put cards back", {}, PUT_BACK)
    test(part, 2, "and the new hands of 7 cards", {}, ASK_BOMB)
    test(part, 2, "and the new hands of 5 cards or fewer: the whole rule", {})
    test(part, 2, "the rule of Test 2.1, that also keeps 6 cards with three lands and a Bomb", {}, FOUND_RULE)
    test(part, 2, "the whole rule, and 7 cards also need a land that makes green", {}, need="G")
    for old, new in LANDS.items():
        test(part, 3, f"only {old} -> {new}", {old: new})
    test(part, 3, "the three -> two Forests and an Island",
         {"Littjara Mirrorlake": "Forest", "Mosswort Bridge": "Island", "Myriad Landscape": "Forest"})
    test(part, 3, "the three, and Misty Rainforest instead of an Island", LANDS | {"Island": "Misty Rainforest"})
    test(part, 3, "the three, and Misty Rainforest instead of an Other", LANDS | LAST_LAND)
    test(part, 3, "the three, and a Forest instead of an Other", LANDS | {OTHERS[0]: "Forest"})
    test(part, 3, "the three, and two Forests instead of two Others", LANDS | dict.fromkeys(OTHERS[:2], "Forest"))
    for name, changes in (("before the change", {}), ("after it", LANDS)):
        ideal(part, 3, f"{name}, if any land paid for anything", changes, colours=False)
        ideal(part, 3, f"{name}, if any land paid for anything and none entered tapped", changes, colours=False, tapped=False)
    now = until(3)
    test(part, 4, "only Brainstorm -> Portent", now | {"Brainstorm": "Portent"})
    test(part, 4, "only Opt -> Serum Visions", now | {"Opt": "Serum Visions"})
    test(part, 4, "the two, and Gitaxian Probe -> Abundant Harvest", now | DRAW | {"Gitaxian Probe": "Abundant Harvest"})
    test(part, 4, "the two, and Abundant Harvest instead of an Other", now | DRAW | {OTHERS[0]: "Abundant Harvest"})
    test(part, 4, "the five draw cards -> cards that do nothing", now | dict.fromkeys(["Brainstorm", "Opt", "Ponder", "Preordain", "Gitaxian Probe"], "O"))
    now = until(4)
    test(part, 5, "only the two pieces of 1 mana: Growth Spiral and Planar Genesis stay", now | without(RAMP, "Growth Spiral", "Planar Genesis"))
    test(part, 5, "15 pieces: Into the North and Edge of Autumn instead of the two Bombs", now | RAMP | {
        "Planar Genesis": "Into the North", "Growth Spiral": "Edge of Autumn"})
    test(part, 5, "14 pieces: Into the North instead of one Bomb", now | RAMP | {"Growth Spiral": "Into the North"})
    test(part, 5, "12 pieces: another Bomb instead of Fanatic of Rhonas", now | RAMP | {"Fanatic of Rhonas": MORE_BOMBS[0]})
    test(part, 5, "11 pieces: and another one instead of Ilysian Caryatid", now | RAMP | {
        "Fanatic of Rhonas": MORE_BOMBS[0], "Ilysian Caryatid": MORE_BOMBS[1]})
    test(part, 5, "revision 1: Utopia Sprawl and Search for Tomorrow, instead of Fanatic of Rhonas and Ilysian Caryatid", now | OLD_RAMP)
    test(part, 5, "13 pieces, none of 1 mana except Sol Ring", now | RAMP | {"Explore": "Into the North", "Lotus Cobra": "Edge of Autumn"})
    test(part, 5, "Birds of Paradise is Into the North", now | RAMP | {"Lotus Cobra": "Into the North"})
    test(part, 5, "Wild Growth is Into the North", now | RAMP | {"Explore": "Into the North"})
    test(part, 5, "Fertile Ground is Into the North", now | RAMP | {"Fertile Ground": "Into the North"})
    test(part, 5, "Tangled Florahedron leaves: a Forest, and Into the North instead of a Bomb", now | RAMP | {
        "Tangled Florahedron": "Forest", "Growth Spiral": "Into the North"})
    test(part, 5, "a Forest instead of one Bomb", now | RAMP | {"Growth Spiral": "Forest"})
    test(part, 5, "the two Bombs cost 5", now | at_five(RAMP))
    now = until(5)
    for old, new in BOMBS.items():
        test(part, 6, f"only {old} -> {new}", now | {old: new})
    test(part, 6, "the three new Bombs of 4 mana cost 5", now | at_five(BOMBS))
    test(part, 6, "the five, and Sicarian Infiltrator becomes a Bomb of 4", now | BOMBS | {"Sicarian Infiltrator": MORE_BOMBS[0]})
    test(part, 6, "the five, and another Other becomes a Bomb of 4", now | BOMBS | {OTHERS[0]: "Tyranid Invasion"})
    now = until(6)
    for old, new in ANSWERS.items():
        test(part, 7, f"only {old} -> {new}", now | {old: new})
    test(part, 7, "two Bombs of 4 instead of the two spells with a land", now | dict(zip(ANSWERS, MORE_BOMBS)))
    test(part, 7, "two Bombs of 5 instead of the two spells with a land", now | dict(zip(ANSWERS, [("B", 5, "U"), ("B", 5, "G")])))
    test(part, 7, "two Forests instead of the two spells with a land", now | dict.fromkeys(ANSWERS, "Forest"))
    test(part, 7, "a Forest and a ramp piece (Into the North) instead of the two spells with a land", now | dict(zip(ANSWERS, ("Forest", "Into the North"))))


def lands():
    """How many lands, from the 36 of the deck after step 6. Tangled Florahedron counts as one, and so does each spell with a land."""
    part, now, places = "lands", until(6), [*ANSWERS, *LAST_LAND, *OTHERS]
    test(part, 8, "36 lands: the deck after step 6", now)
    for k, how in enumerate(("a Forest instead of an Other", "two Forests instead of two Others", "three", "four", "five", "six"), 1):
        test(part, 8, f"{36 + k} lands: {how}", now | dict.fromkeys(places[:k], "Forest"))
    test(part, 8, "38 lands: two Forests instead of two Bombs", now | {"Growth Spiral": "Forest", "Planar Genesis": "Forest"})
    test(part, 8, "38 lands: Sink into Stupor and Bridgeworks Battle, the deck after step 7", until(7))
    test(part, 8, "39 lands: the two, and a Forest instead of an Other", until(7) | dict.fromkeys(LAST_LAND, "Forest"))
    test(part, 8, "39 lands: the two, and Misty Rainforest: revision 2", FINAL)
    test(part, 8, "40 lands: revision 2, and a Forest instead of an Other", FINAL | {OTHERS[0]: "Forest"})
    test(part, 8, "41 lands: revision 2, and two Forests instead of two Others", FINAL | dict.fromkeys(OTHERS[:2], "Forest"))


def changes():
    """The mulligan and the seventeen cards: what each one adds to today's deck, and what revision 2 loses without it."""
    today, final = test("changes", 0, "today", {}, OLD_RULE), test("changes", 0, "revision 2", FINAL)
    gain = {}
    for old, new in [("mulligan", "")] + list(FINAL.items()):
        name = f"{old} -> {new}" if new else "the new mulligan"
        first = test("changes", 0, f"only {name}", {old: new} if new else {}, OLD_RULE if new else NEW_RULE)
        last = test("changes", 0, f"without {name}", without(FINAL, old), NEW_RULE if new else OLD_RULE)
        gain[old] = [first[0] - today[0], first[1] - today[1], final[0] - last[0], final[1] - last[1]]
    print("\nPoints of plan success and with cards left: as the first change, as the last one, and the mean of the four")
    for old, values in sorted(gain.items(), key=lambda x: -sum(x[1])):
        print(f"  {old + ' -> ' + FINAL.get(old, ''):58}", *(f"{v:+6.2f}" for v in values), f"{sum(values) / 4:+7.2f}", flush=True)


# From the one that adds most to the one that adds least, in the mean of `changes`. The mulligan goes first, because it is free
ORDER = ["Planar Genesis", "Growth Spiral", "Lotus Cobra", "Kenrith's Transformation", "Rampaging Baloths", "Avenger of Zendikar", "Hornet Queen",
         "Gruff Triplets", "Myriad Landscape", "Explore", "Rapid Hybridization", "Littjara Mirrorlake", "Up the Beanstalk", "Mosswort Bridge", "Opt",
         "Brainstorm", "Deep Forest Hermit"]
assert sorted(ORDER) == sorted(FINAL)


def order():
    done = {}
    test("order", 0, "today", {}, OLD_RULE)
    test("order", 0, "the new mulligan", {})
    for k, old in enumerate(ORDER, 1):
        done[old] = FINAL[old]
        test("order", k, f"{old} -> {FINAL[old]}", done)


def final():
    part = "final"
    test(part, 8, "revision 2", FINAL)
    test(part, 8, "revision 1, with its 18 changes", REVISION_1)
    test(part, 8, "the five new Bombs of 4 mana cost 5", at_five(FINAL))
    test(part, 8, "38 lands: Misty Rainforest does not come in, and Up the Beanstalk stays", without(FINAL, "Up the Beanstalk"))
    test(part, 8, "38 lands: an Other instead of an Island", FINAL | {"Island": "O"})
    test(part, 8, "38 lands: Tyranid Invasion, or another Bomb of 4, instead of an Island", FINAL | {"Island": "Tyranid Invasion"})
    test(part, 8, "37 lands: two Bombs of 4 instead of an Island and a Forest", FINAL | {"Island": "Tyranid Invasion", "Forest": MORE_BOMBS[0]})
    test(part, 8, "40 lands: a Forest instead of a Bomb", FINAL | {"Growth Spiral": "Forest"})
    test(part, 8, "a Forest instead of an Island", FINAL | {"Island": "Forest"})
    test(part, 8, "two Forests instead of the two spells with a land", FINAL | dict.fromkeys(ANSWERS, "Forest"))
    test(part, 8, "37 lands: the two answers stay, and the two spells with a land do not come in", without(FINAL, *ANSWERS))
    test(part, 8, "15 ramp pieces: Into the North and Edge of Autumn instead of two Bombs", FINAL | {
        "Planar Genesis": "Into the North", "Growth Spiral": "Edge of Autumn"})
    test(part, 8, "14 ramp pieces: Into the North instead of a Bomb", FINAL | {"Growth Spiral": "Into the North"})
    test(part, 8, "12 ramp pieces: another Bomb instead of Fanatic of Rhonas", FINAL | {"Fanatic of Rhonas": MORE_BOMBS[0]})
    test(part, 8, "11 ramp pieces: and another one instead of Ilysian Caryatid", FINAL | {
        "Fanatic of Rhonas": MORE_BOMBS[0], "Ilysian Caryatid": MORE_BOMBS[1]})
    test(part, 8, "Utopia Sprawl and Search for Tomorrow, instead of Fanatic of Rhonas and Ilysian Caryatid", FINAL | {
        "Fanatic of Rhonas": "Utopia Sprawl", "Ilysian Caryatid": "Search for Tomorrow"})
    test(part, 8, "Utopia Sprawl instead of an Other", FINAL | {OTHERS[0]: "Utopia Sprawl"})
    test(part, 8, "Utopia Sprawl instead of Fertile Ground", FINAL | {"Fertile Ground": "Utopia Sprawl"})
    test(part, 8, "Utopia Sprawl instead of an Island", FINAL | {"Island": "Utopia Sprawl"})
    test(part, 8, "Utopia Sprawl instead of a Bomb", FINAL | {"Growth Spiral": "Utopia Sprawl"})
    test(part, 8, "Shared Roots instead of Twitching Doll", FINAL | {"Twitching Doll": "Shared Roots"})
    test(part, 8, "Brainstorm stays, instead of Portent", without(FINAL, "Brainstorm"))
    test(part, 8, "Opt stays, instead of Serum Visions", without(FINAL, "Opt"))
    test(part, 8, "Brainstorm and Opt stay", without(FINAL, "Brainstorm", "Opt"))
    test(part, 8, "Sicarian Infiltrator becomes a Bomb of 4", FINAL | {"Sicarian Infiltrator": MORE_BOMBS[0]})
    test(part, 8, "Garruk, Curse Breaker becomes a Bomb of 4", FINAL | {"Deep Forest Hermit": MORE_BOMBS[1]})
    test(part, 8, "two answers more become Bombs of 4", FINAL | {"Beast Within": MORE_BOMBS[0], "Negate": MORE_BOMBS[1]})
    test(part, 8, "with today's mulligan", FINAL, OLD_RULE)
    test(part, 8, "with the rule of Test 2.1, that also keeps 6 cards with three lands and a Bomb", FINAL, FOUND_RULE)
    test(part, 8, "7 cards also need a land that makes green", FINAL, need="G")
    print("\nAn answer in hand by turn 5 (12 cards), by the number of answers:",
          {k: round(100 * (1 - comb(99 - k, 12) / comb(99, 12)), 1) for k in (17, 16, 15, 14, 13, 12, 11)})


def types():
    """What one card more of each type is worth in revision 2, in the place of an Other, and one fewer, with an Other in its place."""
    part, other = "types", OTHERS[0]
    test(part, 8, "revision 2", FINAL)
    test(part, 8, "40 lands: one Forest more", FINAL | {other: "Forest"})
    test(part, 8, "38 lands: one Forest fewer", FINAL | {"Forest": "O"})
    test(part, 8, "14 ramp pieces: Into the North too", FINAL | {other: "Into the North"})
    test(part, 8, "12 ramp pieces: Fanatic of Rhonas leaves", FINAL | {"Fanatic of Rhonas": "O"})
    test(part, 8, "23 Bombs: Tyranid Invasion, or another one of 4 mana", FINAL | {other: "Tyranid Invasion"})
    test(part, 8, "21 Bombs: The Earth King does not come in", FINAL | {"Growth Spiral": "O"})
    test(part, 8, "6 draw cards: Abundant Harvest too", FINAL | {other: "Abundant Harvest"})
    test(part, 8, "4 draw cards: Serum Visions does not come in", FINAL | {"Opt": "O"})


def revisions():
    """From the last deck of revision 1 to revision 2 as it is now, one change after another."""
    part = "revisions"
    test(part, 0, "revision 1", REVISION_1, FOUND_RULE)
    test(part, 1, "the owner's mulligan rule", REVISION_1)
    # The same cards as revision 1, in the places of revision 2. The three Others that it left open are the ones that the owner has chosen
    now = without(FINAL, "Hornet Queen", "Deep Forest Hermit") | {
        "Fanatic of Rhonas": "Utopia Sprawl", "Ilysian Caryatid": "Search for Tomorrow", "Island": "Tyranid Invasion"}
    for k, (old, new, place) in enumerate((
            ("Utopia Sprawl", "Fanatic of Rhonas", "Fanatic of Rhonas"), ("Search for Tomorrow", "Ilysian Caryatid", "Ilysian Caryatid"),
            ("Hornet Queen", "Springleaf Parade", "Hornet Queen"), ("Deep Forest Hermit", "Garruk, Curse Breaker", "Deep Forest Hermit"),
            ("Tyranid Invasion", "Island", "Island")), 2):
        now = without(now, place) | ({} if new == place else {place: new})             # the card of today's deck stays, or another comes in
        test(part, k, f"{old} -> {new}", now)
    assert now == FINAL, "the changes do not give revision 2 as it was on 30 December"
    for k, (old, new) in enumerate(SINCE, 7):
        test(part, k, f"{old} -> {new}", REVISION_2[:len(FINAL) + k - 6])


def decisions():
    """What revision 2, as it is now, gains or loses with each of the next decisions, and with two that the owner has answered with no change."""
    part, other = "decisions", OTHERS[0]
    test(part, 8, "revision 2", REVISION_2)
    for new in ("Tyranid Invasion", "Shared Roots", "Utopia Sprawl", "Abundant Harvest"):
        test(part, 8, f"{new} instead of an Other", [*REVISION_2, (other, new)])
    # Crashing Drawbridge, which the owner is considering, is an Other. In the place of another one, nothing changes
    for new, what in (("The Earth King", "a Bomb"), ("Serum Visions", "a draw card")):
        test(part, 8, f"an Other instead of {what}", [(old, "O" if comes == new else comes) for old, comes in REVISION_2])
    test(part, 8, "an Other instead of a ramp piece", [*REVISION_2, ("Fanatic of Rhonas", "O")])
    for old, new, what in (("Island", "Disciple of Freyalise", "an Island"), ("Sicarian Infiltrator", "Tyranid Invasion", "Sicarian Infiltrator")):
        test(part, 8, f"{new} instead of {what}", [*REVISION_2, (old, new)])


def write(part):
    """The table with the new rows of this part. It is written after each one, so a run that is stopped keeps the parts that it has finished."""
    table, old = HERE / "results.csv", []
    if table.exists():
        with open(table, newline="") as f:
            old = [r for r in csv.DictReader(f) if r["part"] != part]
    places = ["steps", "options", "lands", "changes", "order", "final", "types", "revisions", "decisions"]
    with open(table, "w", newline="") as f:
        writer = csv.DictWriter(f, COLUMNS)
        writer.writeheader()
        writer.writerows(sorted(old + rows, key=lambda r: places.index(r["part"])))


if __name__ == "__main__":
    for name in sys.argv[1:] or ["check", "steps", "options", "lands", "changes", "order", "final", "types", "revisions", "decisions"]:
        rows.clear()
        globals()[name]()
        if rows:
            write(name)

"""
One game of the simulator, step by step. It prints the example that simulation-manual.md follows from the start to the end.

With the environment activated, from the root of the repository:

    python manuals/figures/example_game.py              # the game of the manual: number 311 of seed 2026
    python manuals/figures/example_game.py 42           # another game of the same seed
    python manuals/figures/example_game.py 42 7         # the same number, with seed 7

It takes a few seconds. No rule is written again here: the functions of lib/ are replaced by others that call them and write
down what they did, so the game is the one of the simulator. That can only be done without compiling. For that reason, at the
end the compiled simulator plays the same game, and its row of results has to be the same.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

COMPILED = "compiled" in sys.argv
if not COMPILED:
    os.environ["NUMBA_DISABLE_JIT"] = "1"               # before Numba is loaded
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import numpy as np
from lib import draw, mana, optimization as sim
from lib.cards import load_deck
from lib.optimization import real_deck, rule_policy

GAME, SEED = 311, 2026
CARDS = load_deck()[0]                                  # the position of a card in this list is its number
NAMES = [c["name"] for c in CARDS]
TYPES = {"RampLand": "Ramp", "FreeDraw": "Draw"}        # the other types already have the name that the player uses
TYPE = {c["name"]: TYPES.get(c["simulation_category"], c["simulation_category"]) for c in CARDS}
COLUMNS = ("DONE HAND LANDS4 RAMP4 USEFUL4 BOMBS6 MANA58 IDLE58 USEFUL8 COMMANDER MULLIGANS ANSWERS4 BOMBS4 KEPT DRAW_SEEN "
           "DRAW_TURN").split()
MAKES = ("colourless", "green", "blue", "green or blue")
# Kinds of card for the choices of a draw spell (lib/draw.py), and -1 for a card that is not known
KINDS = ("colourless land", "green land", "blue land", "land of both colours", "ramp", "Bomb of 4 or less", "X spell",
         "Bomb of 5", "another card", "ramp that finds a land", "Sol Ring", "unknown")

log = []                                                # what happens, in order
now = {"values": None}                                  # what a function is doing meanwhile


def todays_deck(cut=(), add=()):
    """The deck and the mulligan rule of the example: two lands and a ramp piece, and up to five mulligans."""
    return real_deck(cut, add, real_costs=True), rule_policy({"L": 2, "R": 1}, 5)


def names(cards, start=0, stop=None):
    return [NAMES[c] for c in cards[start:stop]]


def mana_left(pool):
    """The mana that is left to spend, by the colours that it can be."""
    return {"total": int(mana.total(pool)), "colourless": int(pool.free), "one colour": int(pool.single),
            "green among them": [int(pool.low), int(pool.high)], "both colours": int(pool.either)}


def watch():
    """Make the functions of the simulator write in `log` what they do."""
    def after(module, name):
        def decorator(note):
            old = getattr(module, name)

            def new(*args):
                result = old(*args)
                note(result, *args)
                return result
            setattr(module, name, new)
        return decorator

    def before(module, name, prepare):
        old = getattr(module, name)

        def new(*args):
            prepare(*args)
            return old(*args)
        setattr(module, name, new)

    # --- Mulligan ---
    @after(sim, "shuffle")
    def _(result, deck, start, stop, state):
        if start == 0:
            log.append({"what": "hand", "cards": names(deck, 0, 7)})

    # --- Hand of each moment: these functions see it, or leave it changed ---
    @after(sim, "count_type")
    def _(result, hand, size, *rest):
        log.append({"what": "in hand", "cards": names(hand, 0, size)})

    @after(sim, "leave")
    def _(size, hand, *rest):
        log.append({"what": "in hand", "cards": names(hand, 0, size)})

    @after(sim, "start_turn")
    def _(result, board):
        log.append({"what": "turn"})

    # --- Lands: the value of each option, and the one that enters ---
    def note_options(n, hand, size, deck, pos, cards, board, pool, untouched, commander, memory):
        now["options"] = [{"land": NAMES[o[mana.CARD]], "makes": MAKES[o[mana.COLOUR]], "from the library": bool(o[mana.SEARCHED])}
                          for o in memory.options[:n]]
        now["looks"], now["values"] = 0, []

    before(mana, "best_land", note_options)

    def note_look(*args):
        now["looks"] += 1

    before(mana, "look_ahead", note_look)

    @after(mana, "look_ahead")
    def _(value, *args):
        now["looks"] -= 1
        if now["looks"] == 0 and now["values"] is not None:      # the first look of each land, not the ones inside it
            now["values"].append(float(value))

    @after(mana, "best_land")
    def _(best, n, hand, size, deck, pos, cards, board, pool, untouched, commander, memory):
        first_turn = mana.count(board.rest, mana.TURN) == 1
        for option, line, value in zip(now["options"], memory.options, now["values"] or [None] * n):
            option["enters tapped"] = bool(line[mana.FORCED])
            if value is not None:
                snarl = first_turn and option["land"] == "Vineglimmer Snarl"
                option["value"] = value + ((mana.SNARL_FIRST if snarl else mana.TAPPED_FIRST) * option["enters tapped"]
                                           + mana.DUAL_FIRST * (line[mana.COLOUR] == mana.EITHER))
        now["best"], now["values"] = int(best), None

    @after(sim, "put_best_land")
    def _(result, n, hand, *rest):
        log.append({"what": "land", "options": now["options"], "chosen": now["best"], "mana": mana_left(result[3]),
                    **now["options"][now["best"]]})
        log.append({"what": "in hand", "cards": names(hand, 0, result[0])})

    # --- Spells ---
    @after(sim, "pay_card")
    def _(result, pool, cards, c, turn):
        log.append({"what": "spell", "card": NAMES[c], "cost": int(mana.price(pool, cards, c, turn)), "mana": mana_left(pool),
                    "left": mana_left(result)})

    @after(sim, "pay_commander")
    def _(result, pool, cards):
        if result.free >= 0:
            log.append({"what": "commander", "mana": mana_left(pool), "left": mana_left(result)})

    @after(sim, "cast_ramp")
    def _(result, c, hand, *rest):
        log.append({"what": "in hand", "cards": names(hand, 0, result[0])})

    old_draw_spell = sim._draw_spell

    def draw_spell(*args):                              # it asks what could be paid, but it does not pay
        n = len(log)
        result = old_draw_spell(*args)
        del log[n:]
        return result
    sim._draw_spell = draw_spell

    # --- Draw spells: what the player sees, and what each option is worth ---
    def note_chance(*args):
        now["depth"] = now.get("depth", 0) + 1

    before(draw, "chance", note_chance)

    @after(draw, "chance")
    def _(value, n, spot, first, second, third, *rest):
        now["depth"] -= 1
        if now["depth"] == 0 and "chances" in now:
            now["chances"].append(([KINDS[k] for k in (first, second, third)], float(value)))

    old_cast_spell = sim.cast_spell

    def cast_spell(j, hand, size, deck, pos, known, cards, *rest):
        c = hand[j]
        sees, now["chances"] = names(deck, pos, pos + max(int(cards.scry[c]), 1)), []
        result = old_cast_spell(j, hand, size, deck, pos, known, cards, *rest)
        log.append({"what": "draw", "card": NAMES[c], "sees": sees, "chances": now.pop("chances"),
                    "next": names(deck, result[1], result[1] + 3), "known": max(int(result[2] - result[1]), 0)})
        log.append({"what": "in hand", "cards": names(hand, 0, result[0])})
        return result
    sim.cast_spell = cast_spell

    @after(sim, "cast_free")
    def _(result, hand, size, deck, pos, *rest):
        if result[1] > pos:
            log.append({"what": "free", "card": "Gitaxian Probe", "draws": names(deck, pos, result[1])})
        log.append({"what": "in hand", "cards": names(hand, 0, result[0])})

    @after(sim, "shuffle_library")
    def _(result, deck, *rest):
        log.append({"what": "shuffle"})


def turns_of(plays, hand):
    """The list of plays, split by turns. Each turn has the cards that it draws, the plays and the hand at its end. `hand` is
    the one before turn 1."""
    turns = []
    for play in plays:
        if play["what"] == "turn":
            turns.append({"turn": len(turns) + 1, "plays": []})
        elif play["what"] != "in hand":
            turns[-1]["plays"].append(play)
        else:
            if "draws" not in turns[-1]:                # the first look at the hand is after drawing the card of the turn
                turns[-1]["draws"] = play["cards"][len(hand):]
            hand = turns[-1]["hand"] = play["cards"]
    return turns


def tell(game=GAME, seed=SEED, cut=(), add=()):
    """Play a game and return its story: the hands that were seen, the cards that went to the bottom, the library, a list of
    turns and the row of results. The lines that follow are the ones of `_simulate` in lib/optimization.py for one game.
    `cut` and `add` are cards to swap, by their names, as in `real_deck`."""
    np.seterr(over="ignore")                            # the random numbers overflow on purpose
    (base_deck, cards), (keep, bottom) = todays_deck(cut, add)
    NAMES[len(CARDS):] = add                            # the new cards go after the ones of the deck
    deck, hand = np.empty_like(base_deck), np.empty(48, dtype=base_deck.dtype)
    row = np.zeros(sim.COLUMNS, dtype=np.int16)
    log.clear()
    stream = sim._mix(sim._mix(np.uint64(seed) * sim.GOLDEN) + np.uint64(game)) & ~np.uint64(15)
    size, mulligans, seen, state = sim._open(deck, base_deck, cards, keep, bottom, sim.HAND_INDEX, 0, stream, hand)
    hands = [e["cards"] for e in log if e["what"] == "hand"]
    kept, back = names(hand, 0, size), list(hands[-1])
    for name in kept:
        back.remove(name)
    row[sim.HAND], row[sim.MULLIGANS], row[sim.KEPT] = size, mulligans, seen
    state = sim.shuffle(deck, 7, 7 + sim.LIBRARY, state)
    library, board = names(deck, 7, 7 + sim.LIBRARY), sim._new_board(stream)
    log.clear()
    sim._play(sim.HORIZON, deck, hand, size, cards, sim._PLAN, sim.PRIORITY, board, state, sim.new_memory(cards),
              sim.new_notes(cards), row)
    return {"game": game, "seed": seed, "hands": hands, "kept": kept, "back": back, "library": library,
            "turns": turns_of(log, kept), "row": row.tolist()}


def compiled_row(game=GAME, seed=SEED):
    """The row of the same game in the compiled simulator, which has to run in another process."""
    program = subprocess.run([sys.executable, __file__, str(game), str(seed), "compiled"], stdout=subprocess.PIPE, text=True,
                             check=True, env={**os.environ, "NUMBA_DISABLE_JIT": "0"})
    return json.loads(program.stdout)


def listed(cards):
    return "; ".join(cards)                             # some names have commas


def describe(play):
    """The lines of text of a play."""
    what = play["what"]
    if what == "land":
        origin = " from the library" if play["from the library"] else ""
        yield f"land: {play['land']}{origin}, {'tapped' if play['enters tapped'] else 'untapped'}"
        if len(play["options"]) > 1:
            for i, o in enumerate(play["options"]):
                yield (f"      {'->' if i == play['chosen'] else '  '} {o['value']:6.2f}  {o['land']}, {o['makes']}"
                       + (", tapped" if o["enters tapped"] else ""))
    elif what in ("spell", "commander"):
        card, cost = (play["card"], play["cost"]) if what == "spell" else ("Adrix and Nev, Twincasters", mana.COMMANDER_MANA)
        kind = TYPE[card].lower() if what == "spell" else "commander"
        yield f"casts {card} ({kind.replace('bomb', 'Bomb')}) for {cost}: {play['left']['total']} mana left"
    elif what == "draw":
        yield f"{play['card']} sees {listed(play['sees'])}"
        for kinds, value in play["chances"]:
            yield f"         {value:6.3f}  next: {', '.join(k for k in kinds if k != 'unknown') or 'unknown cards'}"
    elif what == "free":
        yield f"casts {play['card']} for no mana, and draws {listed(play['draws'])}"
    elif what == "shuffle":
        yield "the library is shuffled"


def show(story):
    print(f"Game {story['game']} of seed {story['seed']}: today's deck, and a hand is kept with 2 lands and 1 ramp piece\n")
    for k, hand in enumerate(story["hands"], 1):
        types = [TYPE[name] for name in hand]
        print(f"Hand {k}: {listed(hand)}\n        {types.count('Land')} lands, {types.count('Ramp')} ramp")
    print(f"Kept:   {listed(story['kept'])}")
    print(f"Bottom: {listed(story['back']) or 'nothing'}")
    print(f"Next in the library: {listed(story['library'][:8])}...")
    for turn in story["turns"]:
        print(f"\nTurn {turn['turn']}, draws {listed(turn['draws'])}")
        for play in turn["plays"]:
            for line in describe(play):
                print(f"   {line}")
        print(f"   hand: {listed(turn['hand']) or 'empty'}")
    print("\nRow of results: " + ", ".join(f"{name} {value}" for name, value in zip(COLUMNS, story["row"])))


if __name__ == "__main__":
    numbers = [int(a) for a in sys.argv[1:] if a.isdigit()]
    game, seed = numbers + [GAME, SEED][len(numbers):]
    if COMPILED:
        print(json.dumps(np.asarray(sim.simulate(*todays_deck(), n_sim=game + 1, seed=seed))[game].tolist()))
        sys.exit()
    watch()
    story = tell(game, seed)
    show(story)
    same = compiled_row(game, seed) == story["row"]
    print("The compiled simulator gives", "the same row" if same else "ANOTHER ROW")
    sys.exit(not same)

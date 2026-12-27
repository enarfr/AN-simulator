"""Which Bombs leave the most on the table, with Adrix and Nev, Twincasters in play?

    python tests/test_bomb_ranking/run.py

About a minute, with the standard library only. It scores each card by its "pressure" (see README.md), chooses
the value of each effect so that the order agrees with the owner's opinions (OWNER), and writes results.csv here.
cards.csv has the cost and price of each card, from Scryfall. The mana is perfect: a card is cast on the first
turn with enough mana in the plan. To use a real mana base, change `cast_turn`.
"""
import csv
import random
from functools import lru_cache
from math import comb
from pathlib import Path
from statistics import median

HERE = Path(__file__).parent
DATA = HERE.parents[1] / "data"
DECK = {line.split(" ", 1)[1].split(" #")[0].strip() for line in (DATA / "decklist.txt").read_text(encoding="utf-8").splitlines()
        if line and not line.startswith("# ")}
HAND, LANDS = 4.7, 4.4                       # cards in hand and lands in play after the Bomb of turn 4 (simulated)
NONLAND = 62 / 99                            # cards of the deck that are not lands
CREATURES = 20 / 99                          # cards of the deck that are creatures, without the commander
BOMBS, MAX_POWER = 17, 10

# What the owner of the deck thinks of each card (24 to 27 December 2026): 3 very good, 2 good, 1 fine, 0 bad. It is
# 0.5 if the owner only said that this deck does not use it: it is worse than the good ones, and we do not know more
OWNER = {
    "Quantum Misalignment": 3, "Awaken the Woods": 3, "Springleaf Parade": 3, "Esika's Chariot": 3,
    "Tendershoot Dryad": 3, "Garruk, Curse Breaker": 3, "Octomancer": 3,
    "The Notary Hobbits": 2, "Invoke the Ancients": 2, "Access Denied": 2, "Spell Swindle": 2, "Pest Infestation": 2,
    "Sylvan Offering": 2, "Irenicus's Vile Duplication": 2, "Multiversal Recruitment": 2, "Deep Forest Hermit": 2,
    "The Theorist, Jace Beleren": 3, "Overlord of the Hauntwoods": 2,
    "Urza, Lord High Artificer": 1, "Autumn Willow, Harmony": 1, "Freyalise, Llanowar's Fury": 1,
    "Brightcap Badger // Fungus Frolic": 0, "Path of Annihilation": 0, "Garruk Wildspeaker": 0,
    "Nissa, Ascended Animist": 2, "Intrude on the Mind": 0, "Shark Typhoon": 0, "Whirler Rogue": 0,
    "Vivien, Monsters' Advocate": 3, "Applied Geometry": 2, "Wrenn and Seven": 1, "Into the Fae Court": 0,
    "Ember Island Production": 2, "Tyranid Invasion": 1, "Mystic Genesis": 1,
    "Scion of Calamity": 2, "Wan Shi Tong, All-Knowing": 0,
    "Karn, Scion of Urza": 0.5, "Mu Yanling, Wind Rider": 0.5, "Wizards of Thay": 0.5,
    "Precursor Golem": 0, "Selvala's Charge": 0, "Spontaneous Generation": 0,
    "Biowaste Blob": 2, "Inscription of Insight": 2, "Bestial Incursion": 1, "Shadowbeast Sighting": 0.5,
    "Garruk, Unleashed": 1, "Kasmina, Enigmatic Mentor": 1, "Talrand's Invocation": 0, "Phyrexian Processor": 0,
    "Bristlebud Farmer": 0, "Hermes, Overseer of Elpis": 0.5, "Talrand, Sky Summoner": 0.5, "The Unbeatable Squirrel Girl": 0.5,
    "The Earth King": 2, "Oko, the Ringleader": 1,
}
# The cards that the owner does not want as Bombs. They are not in the main list, but their opinions still count. Council
# of Reeds and Chittering Dispatcher have no value in OWNER: the opinion is about what they are for in the deck
RULED_OUT = {name for name, value in OWNER.items() if value == 0} | {
    "Karn, Scion of Urza", "Mu Yanling, Wind Rider", "Wizards of Thay", "Hermes, Overseer of Elpis", "Talrand, Sky Summoner",
    "The Unbeatable Squirrel Girl", "Garruk, Unleashed", "Kasmina, Enigmatic Mentor", "Council of Reeds", "Chittering Dispatcher"}
# Made for artifacts, vehicles, libraries, birds, squirrels or many cheap spells, and this deck does not use them. Urza,
# and Wrenn and Seven, are not here: what they do with artifacts and graveyards already counts nothing
OFF_THEME = {"Wan Shi Tong, All-Knowing", "Karn, Scion of Urza", "Mu Yanling, Wind Rider", "Tezzeret, Artifice Master",
             "Whirler Rogue", "Ich-Tekik, Salvage Splicer", "Hermes, Overseer of Elpis", "Talrand, Sky Summoner",
             "Murmuring Mystic", "Tolabow, Loch Rascal", "The Unbeatable Squirrel Girl"}
COMPARABLE = {"Deep Forest Hermit", "Tyranid Invasion"}      # the owner finds these two similar
# Value of each effect: the limits between which it can be chosen
LIMITS = dict(
    commander=(0.7, 0.95),                   # chance of having the commander in play
    survives=(0.7, 0.95),                    # chance that a permanent lasts one more round
    body=(0.5, 1.5),                         # a creature, whatever its power
    blocker=(2, 4),                          # size of the creatures that block: small attackers do not get through
    flying=(1, 1.5),                         # a point of power that flies
    mana=(1.5, 3), colourless=(0.5, 0.9),    # a mana of any colour, and what is left of it if it is colourless
    enough_mana=(1, 5),                      # mana on each turn that starts to pay for another Bomb: less is worth little
    useful_mana=(8, 14),                     # extra mana that the cards in hand can use in the whole game
    threat=(2, 8),                           # value of the tokens that starts to be a threat: with less, drawing is not enough
    card=(2, 4), counter=(4, 8), mv=(3.5, 4.5),  # a card, countering a commander, and the cost of that commander
    job=(1, 4),                              # another useful way to play the card
    crowd=(0, 1.5),                          # each creature beyond the 6 that a rival can block: it gets through
    win_more=(0.3, 0.7),                     # chance of a good creature to copy: without it the card does nothing
    engine=(1, 2),                           # what a card still gives after the first round: it rebuilds the table
    fleeting=(0.4, 1),                       # a copy that is exiled after its attack: it does not block or stay
    off_theme=(0.3, 0.9),                    # what is left of a card made for a theme that the deck does not have
    unsafe=(0.5, 0.8),                       # what is left if it depends on luck, or if one removal takes everything
    winning_table=(80, 120),                 # nothing counts above it: the three rivals have 120 life
)


@lru_cache
def attacks_left(turn):
    """Share of the attacks left for a creature that attacks from `turn`: half of the games end on turn 6 and
    half on turn 7. It is 1 for a creature made on turn 4, which attacks from turn 5."""
    return (0.5 * max(0, 7 - turn) + 0.5 * max(0, 8 - turn)) / 2.5


def cast_turn(mana):
    """Turn of a card with perfect mana: the plan has 5 mana on turn 4, and one more on each turn."""
    return max(4, mana - 1)


@lru_cache
def next_bomb(turn):
    """Chance of a second Bomb by `turn`, for a hand that already had one (7 cards and one per turn)."""
    n = 7 + turn
    p = [comb(BOMBS, k) * comb(99 - BOMBS, n - k) / comb(99, n) for k in (0, 1)]
    return (1 - p[0] - p[1]) / (1 - p[0])


SECOND = next_bomb(5)
LATER = SECOND * attacks_left(6) + (next_bomb(6) - SECOND) * attacks_left(7)      # weight of the next Bomb


def deck_cards(v):
    """All the cards as {name: [mana paid, hit with the commander, hit without, growth, what it needs]}. The growth
    is a list of (rounds that the card has to survive, turns until the first attack, with, without)."""
    body, block, spell, job = v["body"], v["blocker"], v["card"], v["job"]

    def c(power, toughness=None):
        """A creature without evasion: the bigger it is next to a typical blocker, the more of its power counts."""
        size = (power + (power if toughness is None else toughness)) / 2
        return body + min(power, MAX_POWER) * size ** 2 / (size ** 2 + block ** 2) if size else body

    def t(power, toughness=None):
        """Trample: when it is blocked, what exceeds the blocker gets through."""
        size = (power + (power if toughness is None else toughness)) / 2
        through = size ** 2 / (size ** 2 + block ** 2)
        return body + min(power, MAX_POWER) * through + (1 - through) * max(0, min(power, MAX_POWER) - block)

    f = lambda power: body + min(power, MAX_POWER) * v["flying"]                 # flying, or nobody can block it

    def mana(each_turn, colour=True, turns=3):
        """Extra mana on turn 5, and on turns 6 and 7 if it lasts. The hand cannot use more than `useful_mana`."""
        left, total = v["useful_mana"], 0
        for turn in range(5, 5 + turns):
            now = min(each_turn, left)
            left, total = left - now, total + now * attacks_left(turn) * (v["engine"] if turn > 5 else 1)
        return total * v["mana"] * (1 if colour else v["colourless"])

    once = lambda n, colour=True: mana(n, colour, turns=1)                       # Treasures and the like
    mass = lambda n: n ** 2 / (n ** 2 + v["enough_mana"] ** 2)                   # a little mana does not pay for a Bomb
    dorks = lambda n: n * body + max(n * (c(1) - body), mana(n) * mass(n))       # 1/1 that make mana
    dork, spawn, clue, food, bounce = dorks(1), max(body, once(1, False)), 1, 0.5, spell / 2
    car = lambda value, crew: value - crew / 4                                   # vehicle: the crew does not attack
    draw = lambda n, tokens: n * spell * tokens ** 2 / (tokens ** 2 + v["threat"] ** 2)      # n cards, only once
    counter, unsafe, win_more = v["counter"], v["unsafe"], v["win_more"]
    out = {}

    def add(name, cost, tokens=0.0, rest=0.0, growth=(), needs="", hit=None, jobs=0, safe=1.0, wide=0):
        """`tokens` is doubled by the commander, and `rest` is not. `growth` has (rounds, attack, tokens, rest).
        `wide` is the number of tokens, for the cards that make three or more: many cannot all be blocked.
        `jobs` are other useful ways to play the card. A card of 3 or 4 leaves mana for something else on turn 4."""
        both = hit or (2 * tokens + rest, tokens + rest)
        both = [x + v["crowd"] * max(0, n * wide - 6) for x, n in zip(both, (2, 1))]
        more = jobs * job + once(max(0, 5 - cost))
        out[name] = [cost, *(safe * x + more for x in both), [(k, a, 2 * n + r, n + r) for k, a, n, r in growth], needs]

    pair = lambda both, alone: (both - alone, 2 * alone - both)                   # for what the commander does not just double
    each_turn = lambda n, r=0.0: [(1, 2, n, r), (2, 3, n, r)]                    # the same again on turns 5 and 6

    lands = [(1, 2, once(1), 0), (1, 3, once(1), 0), (2, 3, once(1), 0)]          # a land in each attack, and it stays

    # Counterspells, aimed at the commander of a rival
    needs, mv = "a spell to counter", v["mv"]
    add("Access Denied", 5, mv * f(1), counter, wide=mv, needs=needs)
    add("Spell Swindle", 5, hit=[once(n * mv) + counter for n in (2, 1)], needs=needs)
    add("Mystic Genesis", 5, c(mv), counter, needs=needs)
    add("Summoner's Bane", 4, c(2), counter, needs=needs)
    add("Geist Snatch", 4, f(1), counter, needs=needs)
    add("Glen Elendra's Answer", 4, f(1), counter, needs=needs)
    add("Confirm Suspicions", 5, 3 * clue, counter, needs=needs)

    # Spells that make creatures
    add("Tyranid Invasion", 4, 3 * t(3), wide=3, needs="three opponents")
    add("Selvala's Charge", 5, 4 * NONLAND * c(3), wide=4 * NONLAND, safe=unsafe, needs="luck, and the rivals draw")
    add("Spontaneous Generation", 4, HAND * c(1), wide=HAND, needs="cards in hand (4.7 on average)")
    add("Invoke the Ancients", 5, 2 * t(4, 5), jobs=1)
    add("Fated Intervention", 5, 2 * c(3))
    add("Aether Mutation", 5, mv * c(1), bounce, needs="a creature to return", wide=mv)
    add("Bestial Menace", 5, c(1) + c(2) + c(3), wide=3)
    add("Talrand's Invocation", 4, 2 * f(2))
    add("Curious Herd", 4, 2 * c(3), safe=unsafe, needs="a rival with 2 artifacts")
    add("Fugitive of the Judoon", 5, c(1) + c(4), growth=[(1, 2, clue, 0)])
    add("Fertile Imagination", 4, 2 * 0.35 * 5 * c(1), wide=3.5, safe=unsafe, needs="cards of the type that you name")
    add("Trumpeting Herd", 4, c(3), growth=[(0, 2, c(3), 0)])
    add("Bestial Incursion", 4, t(4), jobs=1)
    add("Spore Swarm", 4, 3 * c(1), wide=3)
    add("Hunting Triad", 4, 3 * c(1), wide=3, jobs=1)
    add("Rootcast Apprenticeship", 4, 3 * c(1), wide=3, jobs=1)
    add("Scatter the Seeds", 5, 3 * c(1), wide=3)
    add("A Killer Among Us", 5, 3 * c(1), wide=3)
    add("Baloth Cage Trap", 5, c(4))
    add("Muse's Encouragement", 5, f(3), 1)
    add("Beacon of Creation", 4, 2.2 * c(1), needs="Forests (2.2 on average)")
    add("Fungal Sprouting", 4, 2 * c(1), needs="a creature with power")
    add("Acorn Harvest", 4, 2 * c(1), jobs=1)
    add("Glistening Dawn", 4, 2 * max(0, c(LANDS) - once(2)), needs="2 more mana for each token")
    add("Tangled Skyline", 5, max(0, c(5) - once(2)), needs="2 more mana for each token")
    add("Inscription of Insight", 4, c(HAND), jobs=1, needs="cards in hand (4.7 on average)")
    # It copies a land: two 6/6 to attack, or to block and keep the mana. Copying something better is "win more"
    add("Applied Geometry", 4, c(6), jobs=1 + win_more)
    add("Saproling Burst", 5, 3 * (0.4 * c(3) + 0.4 * c(2) + 0.2 * c(1)), safe=unsafe, needs="to stay in play: the tokens die with it")
    add("Eldrazi Confluence", 4, 3 * max(c(1), spawn), wide=3, jobs=1, needs="two colourless mana")
    # Spells that draw
    add("Intrude on the Mind", 5, hit=[min(draw(2, n * f(3)) + n * f(3), draw(3, n * f(2)) + n * f(2)) for n in (2, 1)],
        safe=unsafe, needs="a rival, who chooses the pile")
    add("Into the Fae Court", 5, hit=[n * f(1) + draw(3, n * f(1)) for n in (2, 1)])
    add("Unfathomable Truths", 5, hit=[n * spawn + draw(3, n * spawn) for n in (2, 1)])
    add("Glimmerburst", 4, hit=[n * c(1) + draw(2, n * c(1)) for n in (2, 1)])
    add("Make It So", 4, hit=[n * c(1) + draw(2, n * c(1)) for n in (2, 1)])
    add("Pirate's Prize", 4, hit=[once(n) + draw(2, once(n)) for n in (2, 1)])

    # Spells with X or an extra cost, with 5 mana. What a rival gets is politics, not a loss
    add("Sylvan Offering", 5, c(4) + 4 * c(1), wide=5, jobs=1)
    add("Pest Infestation", 5, 4 * c(1), 2 * spell, wide=4, needs="2 artifacts or enchantments to destroy")
    add("Awaken the Woods", 5, hit=(dorks(6), dorks(3)), jobs=1)
    add("Springleaf Parade", 5, hit=(dorks(6), dorks(3)), jobs=1)
    add("Stolen by the Fae", 5, 3 * f(1), bounce, wide=3, safe=unsafe, needs="a creature with a cost of 3")
    add("Occult Epiphany", 5, 2.8 * f(1), 1, safe=unsafe, needs="to discard 3 types of card")
    add("Shark Typhoon", 5, hit=[n * f(3) + draw(1, n * f(3)) for n in (2, 1)])
    add("Multiple Choice", 5, hit=[n * c(4) + draw(1, n * c(4)) + bounce for n in (2, 1)])
    add("Clown Car", 5, 2.5 * c(1), car(c(3.5), 2), safe=unsafe, needs="luck: half of the dice")
    add("Mutagen Man, Living Ooze", 5, hit=(t(8, 9), t(5, 6)))
    add("Gelatinous Genesis", 5, 2 * c(2))
    add("Kozilek's Command", 5, hit=[n * spawn + draw(1, n * spawn) for n in (6, 3)], jobs=1, needs="two colourless mana")
    add("Dance of the Tumbleweeds", 5, c(LANDS), jobs=1)
    add("Wild Hypothesis", 5, c(4), 1)
    add("Wurmcalling", 5, c(4), jobs=1)
    add("Slime Molding", 5, c(4))
    add("The Goose Mother", 5, 2 * food, f(5), growth=[(1, 1, 0, spell * 0.6), (2, 2, 0, spell * 0.3)])
    add("Sicarian Infiltrator", 5, hit=[n * c(1, 2) + draw(n, n * c(1, 2)) for n in (3, 2)])
    add("Doppelgang", 5, c(4) + 1, safe=win_more, needs="a good creature on the table")

    # Creatures and other permanents that bring tokens
    add("Deep Forest Hermit", 5, 4 * c(2), c(1), wide=4, growth=[(0, 3, -4 * (c(2) - c(1)), -c(1))])       # it leaves on turn 7
    add("Precursor Golem", 5, 2 * c(3), c(3), safe=unsafe, needs="no removal: a spell on one Golem hits them all")
    add("Deranged Hermit", 5, 4 * c(2), c(1) - once(5), wide=4, needs="5 more mana on turn 5")
    # Octomancer also copies the tokens of the rivals: one creature token in each four of their turns
    add("Octomancer", 5, c(8), c(3), jobs=1, growth=[(1, 1, 0.75 * c(2), 0), (1, 2, SECOND * c(3), 0), (2, 2, 0.75 * c(2), 0), (2, 3, SECOND * c(3), 0)])
    add("The Notary Hobbits", 5, hit=[n * body + mana(n * n, False) * mass(n * n) for n in (5, 3)], needs="something to spend the mana on")
    add("Crested Herdcaller", 5, t(3), t(3))
    add("Lictor", 4, 0.9 * t(3), c(3), needs="a creature that entered under a rival's control")
    add("Master of Waves", 4, hit=(4 * c(2, 1) + c(2, 1), c(2, 1) + c(2, 1)), needs="blue permanents")
    add("Raised by Wolves", 5, hit=(4 * c(2) + c(6) - c(2), 2 * c(2) + c(4) - c(2)), safe=unsafe, needs="a creature to enchant")
    add("Path of Annihilation", 4, hit=[max(n * body + mana(n) * mass(n), (once(n) + once(n, False)) * mass(2 * n))
                                             for n in (4, 2)])       # each Spawn can make two mana once, but then it dies
    add("Autumn Willow, Harmony", 5, hit=[n * body + mana(2 * n) * mass(2 * n) + c(3) for n in (2, 1)])
    add("Brightcap Badger // Fungus Frolic", 4, hit=(dorks(2) + c(3, 4), dork + c(3, 4)), growth=each_turn(dork))
    add("Summon: Fat Chocobo", 5, c(2), c(4), growth=[(1, 1, t(3) - c(2), 2 * (t(4) - c(4))), (0, 3, 0, -c(4))])
    add("Overlord of the Hauntwoods", 5, mana(1), c(6, 5), jobs=1, growth=lands)
    add("The Earth King", 4, c(4), c(2), growth=lands)
    # The Chariot copies the best token: a Cat, or a 4/4 if there is a second Bomb. It also survives a board wipe
    best = SECOND * c(4) + (1 - SECOND) * c(2)
    add("Esika's Chariot", 4, 2 * c(2), car(c(4), 4), jobs=1, growth=[(1, 2, best, 0), (2, 3, c(4), 0)])
    add("Wan Shi Tong, All-Knowing", 5, 2 * f(1), f(4), jobs=1, needs="a card to put into a library")
    add("Manifestation Sage", 4, c(HAND), c(2), needs="cards in hand (4.7 on average)")
    add("Whirler Rogue", 4, 2 * f(1), c(2))
    add("Wing Splicer", 4, f(3), c(1))
    add("Biogenic Ooze", 5, c(3), c(3), jobs=1, growth=[(1, 2, 1, 1), (2, 3, 1, 1)])
    add("Holo-Engineer", 4, c(3), c(3), growth=[(1, 1, 2 * SECOND * 0.6, 0)])
    add("Mysterio, Master of Illusion", 4, c(3), c(3))
    add("Mu Yanling, Wind Rider", 4, car(f(3), 1), c(2, 4), growth=[(1, 2, 0, spell), (2, 3, 0, spell)])
    add("Enchanted Carriage", 5, 2 * c(1), car(c(4), 2))
    add("Turtle Blimp", 5, c(2), car(f(3), 2))
    add("Eyeless Watcher", 4, 2 * max(c(1), spawn), c(1))
    add("Kozilek's Predator", 4, 2 * spawn, c(3))
    add("Prosperous Pirates", 5, hit=(once(4) + c(3, 4), once(2) + c(3, 4)))
    add("Bristlebud Farmer", 4, 2 * food, t(5), growth=[(1, 2, 0, spell * 0.8), (2, 3, 0, spell * 0.8)])
    add("Experimental Aviator", 5, 2 * f(1), body)
    add("Robotics Mastery", 5, 2 * f(1), c(4) - c(2))
    add("Jyoti, Moag Ancient", 4, body + max(c(3) - body, mana(1) * mass(1)), c(2, 4))
    add("Wolfbriar Elemental", 5, c(2), c(4))
    add("Vital Splicer", 4, c(3), c(1))
    add("Ich-Tekik, Salvage Splicer", 5, c(3), c(1))
    add("Turntimber Ranger", 5, c(2), c(3))
    add("Rural Recruit", 4, c(3, 1), c(1))
    add("Cultivator of Blades", 5, 2 * c(1), c(1), jobs=1)
    add("Cynette, Jelly Drover", 4, f(2), c(2))
    add("Ethereal Investigator", 4, 3 * clue, f(2))
    add("Infestation Expert // Infested Werewolf", 5, c(1), c(3, 4), growth=each_turn(c(1)))
    add("The Unbeatable Squirrel Girl", 4, c(1), c(4), jobs=1, growth=each_turn(c(1)))
    add("Urza, Lord High Artificer", 4, hit=[n * body + (mana(n) + once(n)) * mass(n) + c(1, 4) for n in (2, 1)], jobs=1)
    add("Paradox Zone", 5, c(2), growth=[(1, 2, c(4), 0), (2, 3, c(8), 0)])
    add("Consuming Blob", 5, c(2, 3), c(2, 3), growth=each_turn(c(2.5)))
    add("Feywild Caretaker", 5, f(1), c(3, 4) + 1, growth=[(1, 2, f(1), 2), (2, 3, f(1), 1)], needs="to keep the initiative")
    add("Kimoyo Beads", 4, 2 * c(1), growth=[(1, 2, 0, spell)])
    add("Gargoyle Flock", 4, f(1), f(2), growth=each_turn(0.6 * f(1)))
    add("Thranduil, Sindarin Liege // Silvan Rally", 4, c(2), c(2, 3), growth=each_turn(1.3 * c(2)), needs="to keep the land of the turn")
    add("Scute Swarm", 3, c(1), c(1), growth=[(1, 2, 1.3 * c(1), 0), (2, 3, 4 * c(1), 0)], needs="to keep the land of the turn")

    # Tokens in the turns of the rivals: they can attack on turn 5 like those of turn 4
    saproling = c(3)
    add("Tendershoot Dryad", 5, 0, c(2), growth=[(1, 1, 3 * saproling, 0), (1, 2, saproling, 0), (2, 2, 3 * saproling, 0), (2, 3, 4 * saproling, 0)])
    add("Verdant Embrace", 5, 0, c(5) - c(2), growth=[(2, 1, 3 * c(1), 0), (2, 2, c(1), 0), (4, 2, 3 * c(1), 0), (4, 3, 4 * c(1), 0)],
        safe=unsafe, needs="a creature to enchant")        # an Aura goes away with its creature: each round counts as two
    add("Arasta of the Endless Web", 4, 0, c(3, 5), growth=[(1, 1, 1.5 * c(1, 2), 0), (2, 2, 1.5 * c(1, 2), 0)], needs="instants and sorceries of the rivals")
    add("Faerie Artisans", 4, 0, f(2), growth=[(1, 1, c(3), 0)], needs="creatures of the rivals")

    # Planeswalkers: the best ability on each turn. The rivals can also attack them, so each round counts as two
    walkers = set(out)
    add("Nissa, Ascended Animist", 5, c(4), jobs=2, growth=[(1, 2, c(5), 0), (2, 3, c(6), 0)], needs="4 life")
    # Vivien also casts the creatures from the top of the library, on turns 5 and 6
    add("Vivien, Monsters' Advocate", 5, t(3), jobs=2, growth=each_turn(t(3)) + [(1, 1, 0, CREATURES * spell), (2, 2, 0, CREATURES * spell)])
    # Garruk draws for each creature of 4 power: 5 of the 17 Bombs of the deck bring them
    beast = draw(1, 2 * t(4))                                                     # the card that comes with each Beast
    add("Garruk, Curse Breaker", 5, t(4) + beast, jobs=1, growth=[(1, 1, 0, once(2)), (1, 2, SECOND * 5 / 17 * spell, 0), (2, 3, t(4) + beast, 0)])
    add("Wrenn and Seven", 5, c(5), growth=[(1, 1, c(6) - c(5), 0), (2, 2, c(7) - c(6), 0)])
    add("Garruk, Primal Hunter", 5, c(3), jobs=1, growth=each_turn(c(3)))
    add("Garruk Wildspeaker", 4, c(3), jobs=1, growth=each_turn(c(3)))
    add("Oko, the Ringleader", 4, c(3), jobs=1, growth=each_turn(c(3)))
    add("Garruk, Unleashed", 4, c(3), jobs=1, growth=[(1, 2, c(3), 0)])
    add("Karn, Scion of Urza", 4, hit=(2 * c(2), c(1)), jobs=1)
    out["Karn, Scion of Urza"][3].append((1, 2, 4 * c(4) - 2 * c(2), 2 * c(2) - c(1)))
    add("The Theorist, Jace Beleren", 4, c(1), jobs=1, growth=[(1, 1, 0, 3 * spell), (1, 2, c(1), 0), (2, 2, 0, 3 * spell), (2, 3, c(1), 0), (3, 3, 0, 3 * spell)])
    add("Freyalise, Llanowar's Fury", 5, hit=(dorks(2), dork), jobs=2, growth=each_turn(dork))
    add("Way of the Wildspeaker", 5, t(4), growth=[(1, 2, 0, spell)])
    add("Teferi, Temporal Pilgrim", 5, c(2), growth=[(1, 1, c(3) - c(2), 0), (1, 2, c(4) - c(3), spell), (2, 2, c(5) - c(4), 0), (2, 3, 1, spell)])
    add("Tezzeret, Artifice Master", 5, f(1), jobs=1, growth=each_turn(f(1)))
    add("Kasmina, Enigmatic Mentor", 4, c(2), 1, jobs=1, growth=[(1, 2, c(2), 1)])
    for name in set(out) - walkers:
        out[name][3] = [(2 * k, a, both, alone) for k, a, both, alone in out[name][3]]

    # More cards of 4 mana, from the wider search of 27 December. A flashback is another use
    add("Shadowbeast Sighting", 4, c(4), jobs=1)
    add("Retrieve the Esper", 4, c(3), jobs=1)
    add("Elephant Ambush", 4, c(3), jobs=1)
    add("Phantom Interference", 4, f(2), jobs=1)                                  # the other use is a small counterspell
    add("Roost of Drakes", 4, f(2))
    add("Predator's Howl", 4, c(2))
    add("Serpentine Curve", 4, c(2), needs="instants and sorceries in the graveyard (1 on average)")
    add("Spore Burst", 4, 2 * c(1))
    add("Saproling Symbiosis", 4, 1.4 * c(1), needs="creatures")
    add("Carrion Call", 4, 2 * c(1))
    add("Aquatic Incursion", 4, 2 * c(1))
    add("Patagia Viper", 4, 2 * c(1), f(2))
    add("Osgood, Operation Double", 4, c(2), c(2))
    add("Canoptek Scarab Swarm", 4, f(1), f(1), safe=unsafe, needs="lands or artifacts in a graveyard")
    add("Class-4 Tactical Cube", 4, 2 * c(1), growth=[(2, 2, 2 * (c(2) - c(1)), f(4))])
    add("Tempt with Reflections", 4, 1.5 * (c(4) + 1), safe=win_more, needs="a good creature on the table")
    add("Rally the Galadhrim", 4, 1.5 * (c(4) + 1), safe=win_more, needs="a good creature on the table")

    # Copies of the best creature on the table, a 4/4 with some ability
    for name in ("Rite of Replication", "Relm's Sketching", "Flash Photography", "See Double"):
        add(name, 4, c(4) + 1, safe=win_more, needs="a good creature on the table")
    # Copies of the commander that are not legendary: each one doubles the tokens of the next Bomb of the deck again
    typical = median(card[1] - card[2] for name, card in out.items() if name in DECK and card[1] > card[2])
    extra = lambda copies: min(v["winning_table"], typical * 2 ** (copies + 1)) - 2 * typical
    needs = "the commander, and another Bomb"
    for name, cost, copy, jobs in (("Irenicus's Vile Duplication", 4, f(2), 0), ("Multiversal Recruitment", 4, c(2), 1),
                                   ("Ember Island Production", 5, c(4), 1)):
        add(name, cost, hit=(2 * copy, c(1)), jobs=jobs, needs=needs)
        out[name][3].append((1, 1, extra(2) * LATER, 0))
    add("Quantum Misalignment", 5, hit=(2 * c(2), c(1)), needs=needs)
    out["Quantum Misalignment"][3].extend([(1, 2, 8 * c(2), c(1)), (1, 1, extra(10) * LATER, 0)])

    # First token in the upkeep of turn 5: it cannot attack until turn 6. With the commander there are 3, 9 and 27 Blobs
    # of that same size on turns 5, 6 and 7, and those of the turn before attack: one 3/3, three 9/9 and nine 27/27.
    # Each upkeep needs both a Blob and the commander, so each round counts as two that have to survive
    add("Biowaste Blob", 4, hit=(c(1), c(1)))
    out["Biowaste Blob"][3].extend([(2, 1, c(3) - c(1), 0), (4, 2, 3 * c(9) - c(3), 0), (6, 3, 9 * c(27) - 3 * c(9), 0)])

    # Cards of 4 mana that work from turn 5. The numbers of spells come from dealing 40,000 hands of the deck and casting
    # the cheapest ones first: on turns 4, 5 and 6 there are 0.25, 1.2 and 0.8 instants and sorceries, and 0.33, 1.76
    # and 1.59 spells that are not creatures. On 19% and 11% of turns 5 and 6 a second card is drawn
    casts = lambda n, counts: [(0, 1, counts[0] * n, 0), (1, 2, counts[1] * n, 0), (2, 3, counts[2] * n, 0)]
    spells, all_spells, second_draw = (0.25, 1.22, 0.8), (0.33, 1.76, 1.59), (0, 0.19, 0.11)
    add("Talrand, Sky Summoner", 4, 0, c(2), growth=casts(f(2), spells), needs="instants and sorceries in hand")
    add("Murmuring Mystic", 4, 0, c(1, 5), growth=casts(f(1), spells), needs="instants and sorceries in hand")
    add("Tolabow, Loch Rascal", 4, 0, c(3, 2), growth=casts(c(1), spells), needs="instants and sorceries in hand")
    add("Hermes, Overseer of Elpis", 4, 0, c(2, 4), growth=casts(f(1), all_spells), needs="spells that are not creatures")
    # It counters our own spells: one 1/1 for each mana. Only those that are not Bombs count
    add("Grandmother Goby", 4, 0, c(2), growth=casts(unsafe * c(1), (0.31, 3.91, 3.27)), needs="spells to lose, and it also counters our Bombs")
    add("Homunculus Horde", 4, 0, c(2), growth=casts(c(2), second_draw), needs="to draw two cards in a turn")
    add("Alandra, Sky Dreamer", 4, 0, c(2, 4), growth=casts(f(2), second_draw), needs="to draw two cards in a turn")
    add("Data, Professor of Humanities", 4, 0, c(3, 4), growth=casts(2 * f(1), second_draw), needs="to draw two cards in a turn")
    add("Radagast, Wizard of Wilds", 4, 0, c(3, 5), growth=casts(f(2), (0, 0.87, 0.94)), needs="spells of 5 mana or more")
    add("Bramble Sovereign", 4, 0, c(4), growth=casts(c(3), (0, 0.39, 0.68)), needs="creatures, and 2 more mana for each one")
    add("Master of the Wild Hunt", 4, 0, c(3), jobs=1, growth=each_turn(c(2)))
    add("Wolfcaller's Howl", 4, growth=each_turn(1.7 * c(2)), needs="rivals with 4 cards in hand (1.7 on average, a guess)")
    add("From Beyond", 4, growth=each_turn(max(c(1), spawn)))
    add("Seed the Land", 4, growth=each_turn(1.3 * c(1)), needs="lands, and the rivals also get Snakes")
    treasures = pair(once(3) * mass(3), once(1.5) * mass(1.5))
    add("Tempting Contract", 4, growth=[(1, 1, *treasures), (2, 2, *treasures)], needs="rivals who accept (1.5 on average, a guess)")
    # What has to be paid again on turn 5, for creatures that attack on turn 6, does not count: that mana is for another Bomb
    add("Phyrexian Processor", 4, needs="life, and 4 mana on each turn")
    add("Moonsilver Spear", 4, needs="4 mana to equip, and an attack")

    # First token when they attack on turn 5. Myriad: one copy for each other rival, only for that attack, so of the
    # share of attacks (1, 0.6 and 0.2 from turns 5, 6 and 7) each one has 0.4, 0.4 and 0.2
    def myriad(attacker, turn=4):
        """`attacker` is the value of the creature, and `turn` when it is cast. The copies do not leave a body."""
        copies = 2 * (attacker - body) * v["fleeting"]
        return [(k, k, copies * share, 0) for k, share in enumerate((0.4, 2 / 3, 1)[turn - 4:], 1)]

    add("Scion of Calamity", 5, 0, c(5), jobs=1, growth=myriad(c(5)))
    hits = (c(3) - body) / 3                                                      # share of the 3/3 that get through, and draw
    add("Broodbirth Viper", 5, 0, c(3), growth=myriad(c(3)) + [(1, 2, 2 * hits * spell, hits * spell), (2, 3, 2 * hits * spell, hits * spell)])
    # Each Wizard makes instants and sorceries cost 1 less: 5 less in the attack with the commander, and 3 without. With
    # the instants and sorceries of the deck, that saves 3.1 mana in an attack (2.3 without), dealing 40,000 hands
    add("Wizards of Thay", 4, 0, c(3), growth=myriad(c(3)) + [(1, 1, once(0.8), once(1.5)), (2, 2, once(0.8), once(1.5))], needs="instants and sorceries in hand")
    # Each Dispatcher that leaves makes a Spawn: 8 in each attack with the commander, and 2 without. Each Spawn is one
    # colourless mana after the combat, until the hand cannot use more. The others stay as creatures
    more = max(0, min(8, v["useful_mana"] - 8))
    add("Chittering Dispatcher", 3, 0, c(2, 3), growth=myriad(c(2, 3)) + [(1, 1, *pair(once(8, False), once(2, False))),
        (2, 2, *pair(once(more, False) + (8 - more) * body, once(2, False)))])
    # Two myriads: 9 attack with the commander, and 5 without. Each one that gets through leaves a +1/+1 counter
    hits = (c(2) - body) / 2
    add("Scurry of Squirrels", 3, 0, c(2), growth=2 * myriad(c(2)) + [(1, 2, *pair(9 * hits, 5 * hits)), (2, 3, *pair(9 * hits, 5 * hits))])
    add("Polygoyf", 3, 0, t(3, 4), growth=myriad(t(3.5, 4.5)), needs="3 or 4 types of card in the graveyards")
    add("Caller of the Pack", 7, 0, t(8, 6), growth=myriad(t(8, 6), 6))
    add("Cybermen Squadron", 7, 0, c(5), growth=myriad(c(5), 6))
    # If we cast another spell first (not a creature), each Council makes one more before the combat, and they stay. With
    # the spells of the deck there are 2.75, 8.0 and 22.5 of them after turns 4, 5 and 6 with the commander, and 1.87, 3.7
    # and 7.0 without, dealing 40,000 hands. The other use: the copies of the commander do not die by the legend rule
    add("Council of Reeds", 3, 0.87 * c(2), c(2), jobs=1, growth=[(1, 2, *pair(5.3 * c(2), 1.8 * c(2))), (2, 3, *pair(14.5 * c(2), 3.3 * c(2)))],
        needs="another spell on each turn")
    # Blade of Selves: 2 mana and 4 to equip, on turn 5. It needs a creature of turn 4 that does something when it
    # enters. With 10 more cards seen, there is one of these 4 in 35% of the games. The best one is chosen
    seen, luck = 10 / 98, 1
    blade = [0, 0]
    for both, alone in ((min(v["winning_table"], 32 * c(2) + 26 * v["crowd"]), 8 * c(2) + 2 * v["crowd"]),     # Deep Forest Hermit
                        (7 * spell, 6 * spell),                                    # Ohran Frostfang: each hit draws for each copy
                        (4 * v["mana"] * v["engine"] * 4 / 3, 2 * v["mana"] * v["engine"] * 4 / 3),     # Sakura-Tribe Elder: lands
                        (4 * spell, 2 * spell)):                                   # Sicarian Infiltrator
        blade = [x + luck * seen * y for x, y in zip(blade, (both, alone))]
        luck *= 1 - seen
    add("Blade of Selves", 6, hit=blade, growth=[(1, 2, *pair(*blade))], needs="a creature that does something when it enters")
    # Auton Soldier: another commander on turn 5. When it attacks there are 10, and each token made in that combat is
    # 512 or more. 3 instants of the deck make one: with 12 more cards seen, there is one in 33% of the games
    instant = 1 - comb(95, 12) / comb(98, 12)
    add("Auton Soldier", 6, hit=(c(2), win_more * (c(4) + 1)), needs="the commander, and an instant that makes a token")
    out["Auton Soldier"][3].extend([(1, 0, extra(1) * next_bomb(6) * attacks_left(7), 0), (1, 1, 8 * (c(2) - body) * v["fleeting"] * 2 / 3, 0),
                                    (1, 2, instant * v["winning_table"], 0)])
    add("Elder Gargaroth", 5, 0, t(6), jobs=1, growth=each_turn(c(3)))
    add("Giant Space Amoeba", 5, 0, f(3), growth=[(1, 2, f(3), 0), (2, 3, 4 * f(3), -2 * f(3))])     # 1, 3 and 9 of them attack

    # 6 mana or more
    add("Old One Eye", 6, t(5), t(6) + t(2) - c(2), jobs=1)
    add("Will of the Temur", 6, hit=(2 * f(4) + draw(4.5, 2 * f(4)), 4.5 * spell))
    add("Gruff Triplets", 6, 2 * t(3), t(3))
    add("Elemental Spectacle", 6, 2 * c(5))
    add("Thunderhawk Gunship", 6, 2 * c(2), car(f(6), 2), growth=[(1, 1, 2 * (f(2) - c(2)), 0)])
    add("Titania's Command", 6, 2 * c(4), 3 * (c(4) - c(2)), jobs=1)
    add("Body of Research", 6, c(80))
    add("Tovolar's Huntmaster // Tovolar's Packleader", 6, 2 * c(2), c(6))
    add("Sublime Epiphany", 6, c(3), counter + spell + bounce, needs="a spell to counter")
    add("Wolverine Riders", 6, 0, c(4), growth=[(1, 1, 3 * c(1), 0), (1, 2, c(1), 0), (2, 2, 3 * c(1), 0)])
    add("Brood Monitor", 6, 3 * max(c(1), spawn), c(3))
    add("Bonny Pall, Clearcutter", 6, hit=(2 * c(6), 2 * c(6)), growth=[(1, 1, 0, spell)])
    add("Rampaging Baloths", 6, 0, t(6), growth=[(1, 2, 1.3 * c(4), 0)])
    add("Echocasting Symposium", 6, c(4), safe=win_more, growth=each_turn(c(4)), needs="a creature worth copying")
    add("Hornet Queen", 7, 4 * f(1), f(2), wide=4)
    add("Avenger of Zendikar", 7, 7 * body, c(5), wide=7, growth=[(0, 1, 7 * (c(1) - body), 0)])
    add("Koma, Cosmos Serpent", 7, 0, c(6), growth=[(1, 1, 3 * c(3), 0)])
    add("Verdant Kraken", 7, 0, c(6), growth=[(1, 1, 3 * c(3), 0)])
    for name in OFF_THEME:
        cost, both, alone, growth, needs = out[name]
        k = v["off_theme"]
        out[name] = [cost, k * both, k * alone, [(r, a, k * x, k * y) for r, a, x, y in growth], needs]
    return out


def pressure(card, v):
    cost, hit, alone, growth, _ = card
    turn, q = cast_turn(cost), v["commander"]
    total = (q * hit + (1 - q) * alone) * attacks_left(turn + 1)
    return total + sum((q * a + (1 - q) * b) * v["survives"] ** k * attacks_left(turn + first)
                       * (v["engine"] if first > 1 and a > 0 else 1) for k, first, a, b in growth)


LATE = {"Elder Gargaroth", "Talrand, Sky Summoner", "Murmuring Mystic", "Tolabow, Loch Rascal", "Hermes, Overseer of Elpis",
        "Grandmother Goby", "Homunculus Horde", "Alandra, Sky Dreamer", "Data, Professor of Humanities", "Radagast, Wizard of Wilds",
        "Bramble Sovereign", "Master of the Wild Hunt", "Wolfcaller's Howl", "From Beyond", "Seed the Land", "Tempting Contract",
        "Phyrexian Processor", "Moonsilver Spear"}
# The owner accepted Scion of Calamity and Biowaste Blob as Bombs, so they are in the main list
MYRIAD = {"Chittering Dispatcher", "Scurry of Squirrels", "Polygoyf", "Wizards of Thay", "Broodbirth Viper",
          "Blade of Selves", "Auton Soldier", "Caller of the Pack", "Cybermen Squadron",
          "Council of Reeds", "Giant Space Amoeba"}          # these two do not have myriad, but they copy themselves too
GROUPS = ["main", "myriad and similar", "first token on turn 5", "6 or more mana", "ruled out"]
group = lambda name, cost: GROUPS[4 if name in RULED_OUT else 1 if name in MYRIAD else 3 if cost >= 6 else 2 if name in LATE else 0]
PAIRS = [(a, b) for a in OWNER for b in OWNER if OWNER[a] - OWNER[b] >= 1 and {a, b} != COMPARABLE]      # the first is better


def agreement(value, pairs=PAIRS):
    """Share of the pairs of cards that the metric puts in the same order as the owner."""
    return sum(value[a] > value[b] for a, b in pairs) / len(pairs)


def calibrate(n=12_000, keep=0.02, seed=2026):
    """Random values within LIMITS. Returns those that agree best with the owner, and the median of each value.
    `right` has one bit for each pair, which is 1 if the order is the same: counting bits is much faster."""
    rng = random.Random(seed)
    tries = []
    for _ in range(n):
        v = {k: rng.uniform(*limits) for k, limits in LIMITS.items()}
        cards = deck_cards(v)
        value = {name: pressure(cards[name], v) for name in OWNER}
        right = sum(1 << i for i, (a, b) in enumerate(PAIRS) if value[a] > value[b])
        tries.append((right, v, value))
    best = sorted(tries, key=lambda x: -x[0].bit_count())[:round(n * keep)]
    return tries, best, {k: round(median(v[k] for _, v, _ in best), 2) for k in LIMITS}


def without_one(tries, keep=0.02):
    """Agreement on the pairs of each card when the values are chosen without its opinion."""
    hits = total = 0
    for name in OWNER:
        own = [p for p in PAIRS if name in p]
        rest = sum(1 << i for i, p in enumerate(PAIRS) if name not in p)
        best = sorted(tries, key=lambda x: -(x[0] & rest).bit_count())[:round(len(tries) * keep)]
        middle = {n: median(value[n] for _, _, value in best) for n in OWNER}
        hits, total = hits + agreement(middle, own) * len(own), total + len(own)
    return hits / total


def main():
    tries, best, base = calibrate()
    cards = deck_cards(base)
    value = {name: pressure(card, base) for name, card in cards.items()}
    top = sorted((n for n in cards if group(n, cards[n][0]) == "main"), key=value.get, reverse=True)
    print("values:", base)
    print(f"agreement with the owner in {len(PAIRS)} pairs: {100 * agreement(value):.0f}% | middle of the limits: "
          f"{100 * median(right.bit_count() for right, _, _ in tries) / len(PAIRS):.0f}% | choosing without each card: {100 * without_one(tries):.0f}%")
    ranks = {n: [] for n in top}
    for _, v, _ in best:
        other = {n: pressure(card, v) for n, card in deck_cards(v).items()}
        for i, n in enumerate(sorted(top, key=other.get, reverse=True), 1):
            ranks[n].append(i)
        for n in MYRIAD | RULED_OUT:                                                          # the place that they would have
            ranks.setdefault(n, []).append(1 + sum(other[m] > other[n] for m in top))
    facts = {r["name"]: r for r in csv.DictReader(open(HERE / "cards.csv", encoding="utf-8"))}
    rows = []
    for name, (cost, hit, alone, _, needs) in cards.items():
        r = sorted(ranks.get(name, []))
        rows.append({"group": group(name, cost), "rank": top.index(name) + 1 if name in top else "", "card": name,
                     "mana cost": facts[name]["mana_cost"], "mana paid": cost, "pressure": round(value[name], 1),
                     "hit with the commander": round(hit, 1), "hit without": round(alone, 1),
                     "rank in the best variants": f"{r[len(r) // 20]}-{r[-len(r) // 20]}" if r else "",
                     "owner": OWNER.get(name, ""), "in the deck": "yes" if name in DECK else "",
                     "needs": needs, "eur": facts[name]["eur"]})
    rows.sort(key=lambda r: (GROUPS.index(r["group"]), -value[r["card"]]))
    with open(HERE / "results.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, rows[0])
        writer.writeheader()
        writer.writerows(rows)
    print("pairs in the other order:", "; ".join(f"{b} over {a}" for a, b in PAIRS if value[a] <= value[b]))
    print(f"median pressure of the main list: {median(value[n] for n in top):.1f}")
    for r in rows[:45] + [r for r in rows if r["group"] != "main"]:
        print(" | ".join(str(x) for x in list(r.values())[1:]))


if __name__ == "__main__":
    main()

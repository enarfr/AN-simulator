"""The counterspells, as the ranking reads them. `C(name, *modes, ...)` is a card, and `M(...)` one way of casting it.

M(pay, hits, need, tax, keeps, loss, gives)
    pay        a cost of games.COSTS, "free", or "convoke"
    hits       the spells that it can stop: a name of rivals.HITS
    need       what has to be there: a name of Games.true, in score.py
    tax        what the rival can pay to save the spell: a number, or "power" for the greatest power among our creatures
    keeps      if the spell can come back, what is left of the answer: "hand", "library", "delay", or "next turn" for Pact of Negation
    loss       what it costs besides the mana, in cards: a number, or "commander" for the commander itself
    gives      cards that a rival draws
C(name, ..., gain, wizard, treasures, alt)
    gain       what we get when it stops a spell, in cards
    wizard     what we also get then if the commander is in play, because it is a Wizard and doubles the tokens
    treasures  1 if the rival gets two Treasures
    alt        its other uses when there is nothing to stop: what each one is worth, in cards, and its cost
"""
from typing import NamedTuple


class M(NamedTuple):
    pay: str
    hits: str = "any"
    need: str = ""
    tax: object = 0
    keeps: str = ""
    loss: object = 0.0
    gives: int = 0


class Card(NamedTuple):
    name: str
    modes: tuple
    gain: float = 0.0
    wizard: float = 0.0
    treasures: int = 0
    alt: tuple = ()


CARDS = []


def C(name, *modes, **more):
    CARDS.append(Card(name, modes, **more))


SMALL = 0.25                                    # scry 1, surveil 1, or exiling the spell
ABILITY = 0.4                                   # it can also stop an ability
TOKEN = 0.4                                     # a small creature
BODY = 0.6                                      # a 2/2 or a 3/2 with flash
MANA = 2.0                                      # the mana of the spell that is countered, on our next turn

# --- Free, or nearly ---
C("Fierce Guardianship", M("free", "noncreature", "commander"), M("2U", "noncreature"))
C("Force of Will", M("3UU"), M("free", need="blue card", loss=1))
C("Force of Negation", M("1UU", "noncreature"), M("free", "noncreature, in the turn of a rival", "blue card", loss=1), gain=SMALL)
C("Flare of Denial", M("1UU"), M("free", need="commander", loss="commander"))
C("Pact of Negation", M("free", need="five next turn", keeps="next turn"))
C("Mindbreak Trap", M("2UU", "anything"), gain=SMALL)
C("Foil", M("2UU"), M("free", need="Island in hand", loss=1.6))
C("Daze", M("1U", tax=1), M("free", need="Island", tax=1, loss=0.5))
C("Subtlety", M("2UU", "creature or planeswalker, countered or not"), M("free", "creature or planeswalker, countered or not", "blue card", loss=1), gain=BODY,
  alt=((1, "2UU"),))

# --- One mana ---
C("An Offer You Can't Refuse", M("U", "noncreature"), treasures=1)
C("Swan Song", M("U", "enchantment, instant or sorcery"))
C("Strix Serenade", M("U", "artifact, creature or planeswalker"))
C("Spell Pierce", M("U", "noncreature", tax=2))
C("Stubborn Denial", M("U", "noncreature", "power 4"), M("U", "noncreature", tax=1))
C("Miscast", M("U", "instant or sorcery", tax=3))
C("Flusterstorm", M("U", "instant or sorcery", tax=2))
C("Dispel", M("U", "instant"))
C("Envelop", M("U", "sorcery"))
C("Invasive Surgery", M("U", "sorcery"))
C("Louisoix's Sacrifice", M("2U", "noncreature"), M("U", "noncreature", "commander", loss="commander"), gain=ABILITY)
C("Abjure", M("U", need="blue token", loss=1), M("U", need="commander", loss="commander"))
C("Wash Away", M("U", "from the command zone"), M("1UU"))
C("Siren Stormtamer", M("U", "removal"), alt=((0.3, "U"),))
C("Spell Snare", M("U", "mana value 2"))
C("Mental Misstep", M("free", "mana value 1"))
C("Turn Aside", M("U", "removal"))
C("Spectral Denial", M("1U", need="power 4", tax=2), M("2U", tax=2), M("1U", tax=1))
C("Three Steps Ahead", M("1UU"), M("3UU", loss=-1), M("4UU", loss=-2), alt=((2, "3U"), (1, "2U")))

# --- Two mana ---
C("Counterspell", M("UU"))
C("Mana Drain", M("UU"), gain=MANA)
C("Arcane Denial", M("1U", gives=2), gain=1)
C("Negate", M("1U", "noncreature"))
C("Mana Leak", M("1U", tax=3))
C("Delay", M("1U", keeps="delay"))
C("Memory Lapse", M("1U", keeps="library"))
C("Remand", M("1U", keeps="hand"), gain=1)
C("Unified Will", M("1U", need="more creatures"))
C("Wild Unraveling", M("1UU"), M("UU", need="another creature", loss=TOKEN))
C("Ice Out", M("1UU"), M("UU", need="a token", loss=TOKEN))
C("Familiar's Ruse", M("UU", need="another creature", loss=TOKEN))
C("Deprive", M("UU", loss=0.5))
C("Disruption Protocol", M("1UU"))
C("Countersculpt", M("1UU"), gain=SMALL, wizard=SMALL)
C("Long River's Pull", M("UU", "creature"), M("UU", gives=1))
C("Muddle the Mixture", M("UU", "instant or sorcery"), alt=((1, "1UU"),))
C("Spider-Sense", M("1U", "instant or sorcery"), M("U", "instant or sorcery", "tapped creature", loss=0.6), gain=SMALL)
C("Disdainful Stroke", M("1U", "mana value 4 or more"))
C("Tale's End", M("1U", "legendary"), gain=ABILITY, alt=((ABILITY, "2"),))
C("Decisive Denial", M("GU", "noncreature", tax=3), alt=((0.8, "GU"),))
C("Quandrix Charm", M("GU", tax=2), alt=((0.5, "GU"),))
C("Repulsive Mutation", M("GU", need="a creature", tax="power"), alt=((0.3, "GU"),))
C("Spell Rupture", M("1U", need="a creature", tax="power"))
C("Make Disappear", M("1U", need="another creature", tax=4, loss=TOKEN), M("1U", tax=2))
C("Essence Scatter", M("1U", "creature"))
C("Get Out", M("UU", "creature or enchantment"), alt=((0.2, "UU"),))
C("Test of Talents", M("1U", "instant or sorcery"))
C("Lose Focus", M("1UU", tax=4), M("1U", tax=2))
C("Lofty Denial", M("1U", tax=1))
C("Unsubstantiate", M("1U", "anything", keeps="hand"), alt=((0.4, "1U"),))
C("Highly Illogical", M("1U", "mana value 2 or less"), M("2UU"))
C("Dispersal Shield", M("1U", "mana value 4 or less", "commander"))
C("Condescend", M("4U", tax=4), M("3U", tax=3), M("2U", tax=2), M("1U", tax=1), gain=0.5)
C("Syncopate", M("4U", tax=4), M("3U", tax=3), M("2U", tax=2), M("1U", tax=1))
C("Miscalculation", M("1U", tax=2), alt=((0.6, "2"),))
C("Defabricate", M("1U", "artifact or enchantment"), gain=SMALL, alt=((ABILITY, "2"),))
C("Phantom Interference", M("1U", tax=2), alt=((0.8, "3U"),))

# --- Three mana ---
C("Wizard's Retort", M("UU", need="commander"), M("1UU"))
C("Mana Sculpt", M("1UU"), wizard=0.9 * MANA)
C("Reverse the Polarity", M("1UU"), alt=((1.5, "1UU"),))
C("Unwind", M("2U", "noncreature"), gain=0.6)
C("Saw It Coming", M("1U", need="foretold"), M("1UU"))
C("Disallow", M("1UU"), gain=ABILITY)
C("Voidslime", M("GUU"), gain=ABILITY)
C("Neutralize", M("1UU"), alt=((0.6, "2"),))
C("Refute", M("1UU"), gain=0.5)
C("Archmage's Charm", M("UUU"), alt=((1.5, "UUU"),))
C("Supreme Will", M("2U", tax=3), alt=((0.8, "2U"),))
C("Confounding Riddle", M("2U", tax=4), alt=((0.8, "2U"),))
C("Confusticate and Bebother", M("2U", tax=4), alt=((1, "2U"),))
C("Bane's Contingency", M("1UU"), gain=0.15)
C("Amazing Acrobatics", M("1UU"), gain=SMALL, alt=((0.4, "1UU"),))
C("Urza's Rebuff", M("1UU"), alt=((0.4, "1UU"),))
C("Vex", M("2U", gives=1))
C("Swallowed by Leviathan", M("2U", tax=5), gain=0.5)
C("Twist Reality", M("1UU"), alt=((0.8, "1UU"),))
C("You Find the Villains' Lair", M("1UU"), alt=((0.5, "1UU"),))
C("Unravel", M("1UU"), gain=SMALL)
C("Dream Fracture", M("1UU", gives=1), gain=1)
C("Saruman's Trickery", M("1UU"), gain=TOKEN)
C("Dissolve", M("1UU"), gain=SMALL)
C("Sinister Sabotage", M("1UU"), gain=SMALL)
C("Dissipate", M("1UU"), gain=SMALL)
C("Reject Imperfection", M("1UU"))
C("Didn't Say Please", M("1UU"))
C("Forbid", M("1UU"), gain=0.3)
C("Flip the Switch", M("2U", tax=4), gain=TOKEN, wizard=TOKEN / 2)
C("Launch Mishap", M("2U", "creature or planeswalker"), gain=TOKEN, wizard=TOKEN)
C("Hornswoggle", M("2U", "creature"), gain=TOKEN, wizard=TOKEN)
C("Exclude", M("2U", "creature"), gain=1)
C("Sage's Dousing", M("2U", tax=3), wizard=1)
C("Whirlwind Denial", M("2U", tax=4), gain=ABILITY)
C("Fear of Impostors", M("1UU"), gain=BODY, alt=((BODY, "1UU"),))
C("Ooze Spill", M("1UU"), gain=SMALL, wizard=SMALL)
C("Quandrix Command", M("1GU", "artifact or enchantment"), gain=0.4, alt=((0.8, "1GU"),))
C("Glen Elendra Guardian", M("3UU", "noncreature", gives=1), gain=BODY, alt=((BODY, "2U"),))

# --- Four mana or more ---
C("Rewind", M("2UU"), gain=0.8)
C("Mystic Snake", M("1GUU"), gain=BODY, alt=((BODY, "1GUU"),))
C("Frilled Mystic", M("GGUU"), gain=BODY, alt=((BODY, "GGUU"),))
C("Plasm Capture", M("GGUU"), gain=1.1 * MANA)
C("Cryptic Command", M("1UUU"), gain=1, alt=((1.6, "1UUU"),))
C("Insidious Will", M("2UU"), alt=((0.6, "2UU"),))
C("Dismiss", M("2UU"), gain=1)
C("Spellgyre", M("2UU"), alt=((2, "2UU"),))
C("Glen Elendra Archmage", M("U", "noncreature", "cast before"), gain=1, alt=((BODY, "3U"),))
C("Summary Dismissal", M("2UU", "anything"), gain=ABILITY)
C("Katara's Reversal", M("2UU"), gain=ABILITY + SMALL)
C("Venser, Shaper Savant", M("2UU", "anything", keeps="hand"), gain=BODY, alt=((1.2, "2UU"),))
C("Press the Enemy", M("2UU", "anything", keeps="hand"), gain=0.8, alt=((0.8, "2UU"),))
C("Summoner's Bane", M("2UU", "creature"), gain=TOKEN, wizard=TOKEN)
C("Geist Snatch", M("2UU", "creature"), gain=TOKEN, wizard=TOKEN)
C("Glen Elendra's Answer", M("2UU", "anything"), gain=TOKEN, wizard=TOKEN)
C("Smirking Spelljacker", M("4U", "anything"), gain=1.5, alt=((0.8, "4U"),))
C("Dismissive Denial", M("2UU"), alt=((0.8, "2"),))
C("Mystic Confluence", M("3UU", tax=3), gain=2, alt=((3, "3UU"),))
C("Confirm Suspicions", M("3UU"), gain=1.2, wizard=1.2)
C("Desertion", M("3UU"), gain=1)
C("Traumatic Visions", M("3UU"), alt=((0.8, "2"),))
C("Sublime Epiphany", M("4UU"), gain=2.5, wizard=1, alt=((3, "4UU"),))
C("Artistic Refusal", M("convoke"), gain=1.2, alt=((1.2, "convoke"),))
C("Draining Whelk", M("4UU"), gain=1.5, alt=((0.5, "4UU"),))

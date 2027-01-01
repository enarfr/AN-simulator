"""The mulligan rule of revision 2 of the deck, that the owner chose on 31 December 2026.

The rule asks for three mana cards. They are lands and ramp pieces, with at least one of each. If there is only one land, one of the ramp pieces
has to cost one mana: Sol Ring, Birds of Paradise or Wild Growth.

    7 cards, twice    three mana cards, a land that makes green, and a Bomb or a draw card
    6 cards           three mana cards
    5 cards           three mana cards, or two of them, a land at least, with a Bomb and a draw card
    4 cards           any hand

To put cards on the bottom, up to three lands, a ramp piece and a Bomb are set aside. With 4 cards they are only two lands. With a single land, a
second ramp piece is set aside too, and with none, a third one. The rest go back in this order: ramp pieces, lands, Others, Bombs and draw cards. The
most expensive ramp pieces and Bombs go first. An X spell that can be cast for 4 mana is cheaper than a Bomb of 5.

The tables of the rule are not enough, because they only count cards. The land that makes green is an argument of the games, and the cheapest cards
stay only if the mulligan sees the deck through `cheapest_stay`:

    base, opening, *rest = deck_with(DECEMBER_31)                      # tests/8.1_deck_changes/run.py
    games = pieces._games(n, base, cheapest_stay(opening), *rest, *RULE, seed, SIMULATOR, bits(NEED))
"""
from lib.optimization import B, D, L, O, R, rule_policy

THREE_MANA = [{"L": 2, "R": 1}, {"L": 1, "R": 2, "cheap": True}]
SEVEN = [mana | {other: 1} for mana in THREE_MANA for other in "BD"]
FIVE = THREE_MANA + [{"L": 2, "B": 1, "D": 1}, {"L": 1, "R": 1, "B": 1, "D": 1}]
ORDER = R, L, O, B, D
ASIDE = {"L": 3, "R": 1, "B": 1, "M": 3}                 # M: lands and ramp pieces together
NEED = "G"                                               # what the lands of a hand of 7 have to make


def policy(first=SEVEN, second=SEVEN, six=THREE_MANA, five=FIVE, order=ORDER, aside=ASIDE, four_lands=2):
    """The tables of the rule, or of the same rule with something different. `four_lands` are the lands that are set aside with 4 cards."""
    return rule_policy((first, second, six, five, {}), 4, order, (aside,) * 4 + (aside | {"L": four_lands},))


RULE = policy()

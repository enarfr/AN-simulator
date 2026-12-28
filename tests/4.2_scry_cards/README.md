# Test 4.2. Are the cards that only scry good enough?

*Step 4, the draw cards of turn 1. It supports the step. The whole study is in [Tests and results](../../manuals/test-results.md#42-are-the-cards-that-only-scry-good-enough), and all the tests are in [their index](../README.md).*

**Question.** Some cards of one mana scry or surveil, but do not draw. They also choose the next cards. Are they as good as the draw cards?

**Test.** A search on Scryfall found 47 cards in these colours that cost one mana or less and scry or surveil. The ones that need more mana, an attack, other cards of ours or something from an opponent were left out. The rest are of a few kinds, by how many cards they see and by their colour, and one card of each kind plays here. Each one takes the place of an Other in today's deck, and then the place of Brainstorm, always in the same 2 million games. The mulligan is today's.

The first four also draw, and they are here to compare. The cards that only scry play like the draw spells of the deck: the player keeps on top what gives the best chance of casting a Bomb by turn 4, and puts the rest away. There is only one difference: nothing comes to the hand.

These cards do the same as one of the table:

- *Eye of Jace:* Glistener Seer, which is blue.
- *Mystic Speculation:* Otherworldly Gaze.
- *Candy Trail:* Giant's Boulder and Iron Suitcase.
- *Wild Hypothesis:* Rubblebelt Maverick.
- *Faerie Seer:* Overwhelmed Apprentice, Witching Well and Yuriko, Hope from the Shadows.
- *Sentinel Totem:* Inquisitive Puppet and Ransom Note.
- *Wall of Runes:* Federation Probe and Silver Raven.

**Result.** The points that each card adds:

| Card | Colour | It sees | It draws | In place of an Other: plan success | With cards left | In place of Brainstorm: plan success | With cards left |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| Portent | Blue | 3 | Yes | +0.87 | +0.37 | +0.33 | +0.13 |
| Serum Visions | Blue | 2 | Yes | +0.82 | +0.45 | +0.27 | +0.20 |
| Elven Farsight | Green | 3 | A creature | +0.69 | +0.11 | +0.14 | −0.12 |
| Consider | Blue | 1 | Yes | +0.65 | +0.18 | +0.10 | −0.06 |
| Eye of Jace | None | 3 | No | +0.69 | −0.11 | +0.13 | −0.35 |
| Mystic Speculation | Blue | 3 | No | +0.57 | −0.13 | +0.02 | −0.36 |
| Candy Trail | None | 2 | No | +0.50 | −0.35 | −0.06 | −0.59 |
| Wild Hypothesis | Green | 2 | No | +0.43 | −0.35 | −0.13 | −0.60 |
| Faerie Seer | Blue | 2 | No | +0.42 | −0.31 | −0.14 | −0.57 |
| Sentinel Totem | None | 1 | No | +0.26 | −0.62 | −0.31 | −0.87 |
| Wall of Runes | Blue | 1 | No | +0.23 | −0.54 | −0.34 | −0.80 |
| *Forest* |  |  |  | +1.81 | +0.51 | +1.23 | +0.27 |

*Plan success* is the commander and a Bomb in play by turn 4. *With cards left* also asks for three or more useful cards in hand. The margin is about ± 0.03 points.

**Conclusion**

- **All the cards that only scry lose success with cards left.** They help the plan, but the hand has one card fewer.
- **In place of Brainstorm, only Eye of Jace helps the plan,** by 0.13 points, and it takes away 0.35 with cards left. Mystic Speculation gives the same plan as Brainstorm.
- **The more cards it sees, the better.** With three, a card that only scries helps the plan about as much as Consider. With one, it adds little more than a third of that.
- **None of them comes in.** Portent and Serum Visions are better in every column.

**Limits.** Eye of Jace surveils one card in every upkeep. Here it sees the three cards of the plan's turns at once. What it does after turn 4 is not measured, and neither are the other abilities of these cards.

This is the old Test 6, repeated with today's simulator. Its notebook is in [earlier_versions](../earlier_versions/README.md), with the list of the 47 cards and the reason why each one was left out.

Run it with `python tests/4.2_scry_cards/run.py` (20 seconds).

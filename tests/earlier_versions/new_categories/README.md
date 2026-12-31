# Which new categories of cards help the plan?

*A pilot from 26 December 2026. [Test 8.2](../../8.2_new_categories/README.md) repeats the spell-lands with today's simulator and the deck that step 6 of the study leaves. The rest is only here, and the numbers cannot be compared with those of the other tests, because the simulator has changed.*

**Question.** The simulator knows lands, ramp, Bombs and draw spells. Is there another category that makes the plan work more often?

**Test.** `model.py` has the games of `colors.py`, the first program with colours and tapped lands, and four new kinds of card. Without them it gives the same rates as the original. Four cards take the places of four Others, with the mulligan of the [report](../../../manuals/optimization-report.md), in 400,000 games. *Plan* is the commander and a Bomb in play by turn 4. *With cards left* also asks for 3 or more useful cards in hand. The error is about 0.1 points.

- **Spell-land:** a spell with a land on its other face. It is played as a land only when no real land does the same, and in hand it counts as a useful card. In the mulligan it counts as a land until there are three.
- **Landcycler:** pays 1 or 2 mana to look for a Forest or an Island, Breeding Pool first.
- **Tutor:** with spare mana, looks for a Bomb, or for ramp on turn 1 if there is none. Those of 1 mana are Worldly, Sylvan, Mystical and Personal Tutor, with what each one can find.
- **Shield:** saves the commander if its mana is left when an opponent removes it.

The *ten changes* were the proposal of those days. The four lands were already the ones of [revision 2](../../8.1_deck_changes/README.md) of the deck. The other six cards that left were Fertile Ground, Ilysian Caryatid, Koma, Cosmos Serpent, Gruff Triplets, Kenrith's Transformation and Rapid Hybridization, and a Forest and five Bombs of 4 mana came in.

**Result**

| Four Others become | Plan, today's deck | With cards left | Plan, with ten changes | With cards left |
| --- | ---: | ---: | ---: | ---: |
| *Nothing changes* | 63.4 | 48.0 | 75.4 | 58.2 |
| **Spell-lands that can enter untapped** | **69.5** | **53.4** | **80.0** | **61.9** |
| Landcyclers of 1 mana | 66.1 | 50.4 | 78.4 | 60.6 |
| Spell-lands that always enter tapped | 64.1 | 48.7 | 76.6 | 58.7 |
| Tutors of 1 mana | 64.2 | 48.1 | 76.3 | 58.4 |
| Tutors of 3 mana | 63.5 | 48.0 | 75.5 | 58.2 |
| Landcyclers of 2 mana | 59.3 | 45.3 | 69.8 | 54.0 |
| *Basics* | 69.8 | 48.7 | 80.2 | 56.8 |
| *Bombs of 4 mana* | 70.7 | 53.5 | 78.9 | 60.5 |
| *Ramp of 2 mana* | 66.8 | 46.2 | 80.1 | 56.7 |
| *Cantrips* | 64.5 | 47.2 | 76.7 | 57.1 |

In place of four basics, the untapped spell-lands give 63.2 and 51.4 in today's deck: the same plan, and 3.4 points more with cards left.

With the ten changes, each untapped spell-land in place of an Other adds between 1.0 and 1.3 points of plan success, up to the six that were tried (81.9 and 63.3).

If each round an opponent tries to remove the commander with this probability (deck with the ten changes, plan success):

| Four Others become | 15% | 30% |
| --- | ---: | ---: |
| *Nothing changes* | 64.1 | 52.8 |
| Shields that cost 0 | 67.1 | 58.8 |
| Shields that cost 1 | 64.2 | 52.9 |
| Shields that cost 2 | 64.1 | 52.8 |
| Untapped spell-lands | 68.0 | 56.0 |

**The spell-lands that the owner likes.** Sink into Stupor, Bridgeworks Battle, Disciple of Freyalise, Sea Gate Restoration and Turntimber Symbiosis enter untapped for 3 life. Each one takes the place of an Other. In today's deck, Barkchannel Pathway also takes the place of Myriad Landscape; the ten changes already have it.

| Spell-lands | Plan, today's deck with the Pathway | With cards left | Plan, ten changes | With cards left |
| --- | ---: | ---: | ---: | ---: |
| None | 65.3 | 49.5 | 75.4 | 58.2 |
| Sink into Stupor and Bridgeworks Battle | 68.4 | 52.3 | 77.9 | 60.2 |
| The same, and Disciple of Freyalise | 70.0 | 53.7 | 79.1 | 61.2 |
| The same, and Sea Gate Restoration | 71.2 | 54.8 | 80.1 | 61.9 |
| Turntimber Symbiosis instead of Sea Gate Restoration | 71.4 | 55.0 | 80.1 | 62.0 |
| All five | 72.6 | 56.0 | 81.1 | 62.8 |

In place of an Island and not of Myriad Landscape, the Pathway gives +0.5.

**The faces of 7 mana** (`late_faces.py`, 1 million games without colours, only those that hold the card and can pay for it):

| Turn 6 | Today's deck | Ten changes |
| --- | ---: | ---: |
| There are 7 mana | 38% | 37% |
| Turntimber Symbiosis sees a creature Bomb | 38.1% | 42.9% |
| It sees a creature Bomb or a late threat | 62.9% | 59.5% |
| The same, or Toski or Ohran Frostfang | 69.0% | 66.1% |
| Cards that Sea Gate Restoration draws | 3.3 | 3.3 |

Taking any 7 cards of 99 gives 36.4%, 60.7% and 66.8% in today's deck. On turn 8 Sea Gate Restoration draws 2.4, because the hand is emptier.

**Conclusion**

- **Untapped spell-lands are the best new category.** They help the plan like four more lands, without spending the hand.
- **Protection only helps the plan if it is free,** because turns 3 and 4 use all the mana.
- **Tutors do not fit in the first turns.** The mana is already spent, and the mulligan leaves few hands without a Bomb.

**Limits.** The model does not know what the Others that leave were worth, nor how good the spell face is, nor the 3 life that each untapped spell-land costs. The mulligan is not optimised again for the new cards, which is unfair to the landcyclers of 2 mana above all. A free shield is taken to stop any removal, and the removal rates are examples, not measurements.

These programs use functions that the simulator no longer has, so they only work with the one of commit `70732dd`:

```bash
git worktree add ../old-simulator 70732dd
cp -r tests/earlier_versions/new_categories ../old-simulator/tests/
cd ../old-simulator
python tests/new_categories/run.py              # or only some parts, from 1 to 5: two minutes each
python tests/new_categories/late_faces.py       # one minute
```

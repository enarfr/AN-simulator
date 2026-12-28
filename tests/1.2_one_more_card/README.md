# Test 1.2. What does one more card of each type add?

*Step 1, the starting point. It decides what to look for. The whole study is in [Tests and results](../../manuals/test-results.md#12-what-would-one-more-card-of-each-type-add), and all the tests are in [their index](../README.md).*

**Question.** Which type of card would help today's deck most, and does it keep helping when there are more of them?

**Test.** From one to eight Others leave today's deck, and cards of a single type take their places. The rest of the deck and the mulligan are today's. There are 2 million games for each row, always the same ones, so the margin of each gain is about ± 0.03 points for one card, and ± 0.08 for eight.

**Result.** The points of *plan success*, the commander and a Bomb in play by turn 4:

| Others that become... | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4-mana Bombs | +2.4 | +4.6 | +6.5 | +8.2 | +9.7 | +11.0 | +12.2 | +13.2 |
| Lands (Forest and Island) | +1.8 | +3.3 | +4.9 | +6.2 | +7.7 | +8.9 | +10.3 | +11.3 |
| 5-mana Bombs | +1.4 | +2.7 | +3.8 | +4.8 | +5.7 | +6.5 | +7.2 | +7.8 |
| Draw cards, like Preordain | +0.9 | +1.7 | +2.5 | +3.2 | +3.9 | +4.5 | +5.1 | +5.6 |
| Ramp pieces, like Rampant Growth | +0.7 | +1.3 | +1.8 | +2.3 | +2.7 | +3.1 | +3.4 | +3.7 |

The points *with cards left*, which also asks for three or more useful cards in hand:

| Others that become... | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4-mana Bombs | +1.7 | +3.2 | +4.4 | +5.5 | +6.5 | +7.3 | +8.0 | +8.6 |
| Lands (Forest and Island) | +0.5 | +0.6 | +0.8 | +0.5 | +0.3 | −0.2 | −0.8 | −1.7 |
| 5-mana Bombs | +0.8 | +1.4 | +2.0 | +2.5 | +2.9 | +3.2 | +3.5 | +3.8 |
| Draw cards, like Preordain | +0.5 | +0.9 | +1.2 | +1.6 | +1.9 | +2.2 | +2.5 | +2.7 |
| Ramp pieces, like Rampant Growth | −0.3 | −0.7 | −1.4 | −2.1 | −3.1 | −4.1 | −5.3 | −6.6 |

And the next turns:

| Eight Others become... | Commander on turn 3 | Plan by turn 5 | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: |
| *Nothing changes* | 84.1 | 82.3 | 58.7 |
| 4-mana Bombs | 84.0 | 91.0 | 81.2 |
| Lands (Forest and Island) | 91.7 | 87.8 | 66.4 |
| 5-mana Bombs | 84.0 | 89.1 | 78.6 |
| Draw cards, like Preordain | 86.6 | 89.5 | 71.8 |
| Ramp pieces, like Rampant Growth | 86.8 | 87.0 | 65.0 |

**Conclusion**

- **A 4-mana Bomb is the best card to add,** for both percentages. With the commander on turn 3, it can be cast on turn 4 even if the fourth land does not come. One that costs five gives half as much.
- **Lands help the plan almost as much, but they empty the hand.** After three more, success with cards left starts to fall.
- **More ramp hardly helps.** The first piece adds 0.7 points of plan success, and success with cards left falls from the first one on.
- **A draw card gives about half as much as a land for the plan,** but it does not empty the hand.

**Limits.** The simulator does not know what the Others that leave are worth. The new cards are generic: real lands, ramp pieces and Bombs are chosen in the steps that follow.

This is the old Test 4, repeated with today's simulator. The old one did not know about colours, lands that enter tapped or the text of the draw spells, and it only measured the plan. Its notebook is in [earlier_versions](../earlier_versions/README.md).

Run it with `python tests/1.2_one_more_card/run.py` (seven minutes).

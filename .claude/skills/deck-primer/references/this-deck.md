# The facts of this deck

For the primer of the deck of this repository, [Adrix and Nev, Twincasters](https://moxfield.com/decks/YOujHfMqzkqnsIXzll97FQ). For another deck, skip this page.

- [The primer that there is already](#the-primer-that-there-is-already)
- [Where each fact is](#where-each-fact-is)
- [What the numbers can say](#what-the-numbers-can-say)
- [What the owner has already answered](#what-the-owner-has-already-answered)
- [What only the owner knows](#what-only-the-owner-knows)

## The primer that there is already

The owner started one: [*[Primer] Adrix&Nev: Fractal Simulation*](https://moxfield.com/decks/YOujHfMqzkqnsIXzll97FQ/primer). It is in English, and it was written for the list of April 2026, with 36 lands, 15 ramp pieces and 17 Bombs. So the numbers and several cards are old, and the voice is not: it is warm, full of references, and it has jokes that come back and stories of real games. Nobody else can write that part.

So read it first, and start from it. Keep its name, its jokes and its stories, unless the owner wants others. What changes is the order, the arguments and the facts:

| In the draft | In the new primer |
| --- | --- |
| Prologue | Why the owner plays this deck goes into the introduction. What the reader will find goes out, because the menu says it |
| Deck summary and power level | The theme goes to the introduction, and *Is this deck for you?* to Pros, Cons & Power Level |
| How to play: the gameplan, and turn by turn | Early, Mid and Late Game, with the mulligan in Early Game |
| Individual card selection | The packages, with the jokes that still have their card. What nobody sees by reading the card goes to Notable Includes. It stays as a panel only if the owner wants the long primer |
| Simulation code and results | A short panel of its own, near the end. No primer of Hydrax has anything like it, and it is what makes this one different |
| Alternate options | Upgrades, and Notable Excludes |

When the owner is signed in, that page opens the editor, with the text as it was written. Read it there and leave without pressing *Save Primer*. If the browser is not at hand, ask the owner to paste the text.

## Where each fact is

| To know... | Read |
| --- | --- |
| The list as it is now, with the tags of the owner | `data/revision-2.txt`. The file `data/decklist.txt` is the deck before the revisions |
| What the deck wants to do on each turn until turn 4 | [The plan and the types of card](../../../../manuals/test-results.md#the-plan-and-the-types-of-card). The numbers of cards in that table are the ones before the revisions |
| The last changes, and the two percentages of the list with them | The first entries of [the changelog](../../../../CHANGELOG.md) |
| Why each card came in or left | [From revision 1 to revision 2](../../../../manuals/revision-2-changes.md), and [section 8 of the tests](../../../../manuals/test-results.md#8-revision-2) |
| What the owner thinks of the cards and of the way to play | [The owner's answers](../../../../Knowledge_library/README.md#the-owners-answers). Several of them are a Notable Include already |
| Which hands to keep | [Test 8.4](../../../../tests/8.4_mulligan_rule/README.md). The manuals still have the rule before it |
| How much each Bomb puts on the table with the commander in play | [Test 6.1](../../../../tests/6.1_bomb_ranking/README.md) |
| Which ramp is better, and why | [Test 5.1](../../../../tests/5.1_ramp_ranking/README.md) and [Test 5.4](../../../../tests/5.4_ramp_second_function/README.md) |
| What each counterspell stops, and when it can be paid | [Test 7.4](../../../../tests/7.4_counterspell_ranking/README.md) |
| What draws, and how often the deck runs out of gas | [Test 7.5](../../../../tests/7.5_card_draw/README.md) |
| How Hydrax builds their decks | [Their page in the library](../../../../Knowledge_library/authors/hydrax.md) |

In a thread of the owner's project, its memory has more of their reasons, card by card.

The ruling that the whole deck depends on is the one of 18 June 2021, and `primer.py facts` prints it: the tokens that Adrix and Nev add are like the first ones in everything that the effect says, counters and *tapped and attacking* included.

## What the numbers can say

They are what this primer has and the others do not. Most primers say *I keep hands with ramp*, and this one can say what that is worth. But one number proves one sentence, and ten numbers are a report.

- **Say it as it would be said at the table:** *in six games out of seven*, and not *86.0%*. The decimals stay in the repository.
- **Say once what it is:** millions of games played by a program, without opponents, to see how often the commander is there on turn 3 and a Bomb on turn 4. That is the plan working, and not a game won. The simulator knows nothing about winning.
- **Choose the ones that change a decision of the reader:** how many lands and ramp pieces, which hand goes back, how soon a counterspell comes.
- **Check that each one is of the list as it is now.** Many tests were made with an earlier one, and they say which. If a number has no version for this list, leave it out, or run the test again if the owner wants it.
- *Bomb* is the word of the owner for the big token makers. Explain it the first time.

## What the owner has already answered

On 1 January 2027. Do not ask again, and do not argue the opposite:

- Games are decided on turn 6 or 7.
- There are no mana rocks but Sol Ring, because ramp is there to bring lands. It costs two mana at most.
- Access Denied and Spell Swindle are Bombs and not counterspells. So there are seven counterspells, and their first job is to stop the board wipes.
- Creatures are beaten in combat or with numbers. The removal is for the rest.
- What is hard for this deck is to attack with haste. Concordant Crossroads gives it, and Crashing Drawbridge is being considered.
- It is a Bracket 3 deck with the three Game Changers that the bracket allows: Rhystic Study, Cyclonic Rift and Fierce Guardianship.

## What only the owner knows

If they want to order the primer with one message, these are the questions that are worth asking, and the answer to use in the meantime:

| Question | In the meantime |
| --- | --- |
| Does the name *Fractal Simulation* stay, and is it in English again? | Yes to both |
| Short, standard or long? Does the card by card stay? | Standard, without the card by card |
| A game to remember, a disaster, a card that stays only for love | The stories of the draft, and an `[ASK: ...]` where one is missing |
| How does the table react to this deck? What beats it? | What the tests and the owner's answers say, without a story |
| Is there any combo on purpose? | The panel stays out. On 1 January 2027, `primer.py facts` finds none with the commander, and none of two cards |
| From what price is a card expensive, and in euros or dollars? | 5 USD, as in Hydrax's primers |

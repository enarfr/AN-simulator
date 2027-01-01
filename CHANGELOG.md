# Changelog

## A skill to write the primer of the deck (2027-01-01)

The owner asked for a skill that writes the primer of the deck in the style of [Hydrax](https://moxfield.com/users/Hydrax). It comes from their
guide for writing primers and from the 118 decks of their profile, all of them read.

- **[`/deck-primer`](.claude/skills/deck-primer/SKILL.md)** writes the whole primer, one panel or an update, and checks it before it goes to
  Moxfield.
- **The style** is in two pages. [One](.claude/skills/deck-primer/references/structure.md) has the panels: what each one is for, how it goes and how
  long it is, counted in 112 finished primers. [The other](.claude/skills/deck-primer/references/voice.md) has the way of arguing a card or a
  play, the voice and the jokes. Every example is new, and nothing of Hydrax's is copied.
- **A program,** `primer.py`, prints the real text of the cards of a list, with the rulings of the commander, the Game Changers, the known combos
  and the expensive cards. It also checks a primer: the marks of Moxfield, the names, the count of each package, and what is still open.
- **For this deck,** [a page](.claude/skills/deck-primer/references/this-deck.md) says where each fact is, what the owner has already answered, and
  what to do with the primer that they started in April 2026.
- **[An example](.claude/skills/deck-primer/assets/example/primer.md):** the primer of a deck of Krenko, Mob Boss that nobody plays.
- **The primer of the deck is not written yet.** The skill waits for the owner's order.

## Two more counterspells in revision 2 (2027-01-01)

The owner has made two more changes in revision 2. Arcane Denial comes in for Fertile Ground, and Fierce Guardianship for Idol of
Oblivion. The deck has seven counterspells now, and 12 ramp pieces.

| | Plan success | With cards left | A counterspell by turn 6 | By turn 7 |
|---|---|---|---|---|
| Revision 2, 31 December | 87.0 | 67.1 | 54 | 65 |
| **Revision 2, now** | **86.0** | **66.9** | **65** | **75** |

- **What they cost** is a point of the plan, and all of it comes from the ramp piece. This is with the mulligan rule that the owner chose
  on 31 December. With the one of the manuals, the plan goes from 84.5 to 83.3, and with cards left from 67.0 to 66.7.
- **[From revision 1 to revision 2](manuals/revision-2-changes.md)** has the two changes and their reasons, and its PDF too. The question
  of the hands of seven without green is answered there, because the new mulligan rule sends them back.
- **The basics are an open question again.** Test 8.4 has played them with the new list. The owner's rule would choose 9 Forests and 11
  Islands, and there are 12 and 8.
- **Fierce Guardianship is the third Game Changer,** with Rhystic Study and Cyclonic Rift, and bracket 3 allows three.
- **Tests 7.4, 8.3 and 8.4** keep the list of 31 December, the one that they were made with. Test 8.1 always has the last one.
- **Still with the rule before:** the manuals and their PDFs.

## How much the deck draws (2027-01-01)

[Test 7.5](tests/7.5_card_draw/README.md) measures what the deck draws until turn 7, as the owner asked. Until now the cards that draw after
turn 1, such as Rhystic Study or Toski, did nothing in the simulator.

- **Three measures.** Extra cards are the ones drawn besides the one of each turn, less the card that is spent to draw. The games out of
  gas have mana left on turn 5, 6 or 7 and no card to cast. The cards seen say how often a counterspell or a finisher comes.
- **The deck draws three extra cards by turn 7,** and none in one game of three. It runs out of gas in 23.1% of the games, and would do
  it in 41.1% with only the five draw cards of 0 and 1 mana.
- **Garruk, Curse Breaker, Toski, Sicarian Infiltrator and Ohran Frostfang** add the most. Rhystic Study adds no cards by turn 7, because
  it comes after the plan. The owner keeps it, because the simulator does not have what it costs the rivals.
- **Other lists.** One more card like Toski adds 0.3 cards. In the place of Idol of Oblivion, a counterspell costs 0.1 extra cards, and one
  comes in 6 more games of every 100 by turn 6. A sixth draw card of 0 or 1 mana there does not bring more counterspells, but the best
  one, Abundant Harvest, adds 0.56 points to the plan.
- **The owner has changed two cards after it:** Fierce Guardianship for Idol of Oblivion, and Arcane Denial for Fertile Ground. With them,
  a counterspell comes by turn 6 in 65% of the games, and before in 54%. The plan goes from 87.0% to 86.0%.
- **The rivals are assumptions,** and the test repeats the numbers with others. The simulator and the manuals do not change.

## A ranking of counterspells (2026-12-31)

[Test 7.4](tests/7.4_counterspell_ranking/README.md) looks for the 20 best counterspells for revision 2, as the owner asked. No card
changes. Access Denied and Spell Swindle are not in it, because for the owner they are Bombs.

- **How they are compared.** The score is how much of what matters a card stops in the rounds after turns 4, 5 and 6, with the mana that
  the commander and the Bombs leave. 130 cards were scored, out of 440 that Scryfall gives. Board wipes weigh the most.
- **The best ones** are Mana Drain, Force of Will, Fierce Guardianship, Flare of Denial and Artistic Refusal. The last two are much
  better here than in other decks, because the commander and the tokens pay for them.
- **The five of the deck:** An Offer You Can't Refuse is 10th, Counterspell 11th, Three Steps Ahead 13th, Negate 25th and Mana Leak 70th.
- **The weights are assumptions,** so the ranking is repeated 4,000 times with others. The first three stay among the best eight, and
  from the 14th to the 30th there is little between them.
- **The programs** play the games of Test 5.1 and only look at the mana, and `check.py` repeats the numbers in two other ways. The
  simulator, the deck and the manuals do not change.

## A new mulligan rule for the final list (2026-12-31)

The owner has chosen another mulligan rule for revision 2 as it is now. No card changes, and the plan works in 2.4 more games of
every 100.

| | Plan success | With cards left | Commander on turn 3 | Plan by turn 5 | Cards in the opening hand |
|---|---|---|---|---|---|
| The rule before | 84.5 | 67.0 | 88.9 | 94.6 | 6.52 |
| **The new rule** | **87.0** | **67.1** | **90.8** | **95.5** | **6.49** |

- **Which hands stay.** The rule asks for three mana cards, lands and ramp pieces together, with at least one of each. With a single
  land, one of the ramp pieces has to cost one mana. A hand of seven also needs a land that makes green, and a Bomb or a draw card.
  Five cards can do with two mana cards, if there are a Bomb and a draw card. Four cards always stay.
- **What goes to the bottom.** Draw cards are now the last ones to go. The cheapest ramp piece and the cheapest Bomb stay, a second
  ramp piece stays if there is only one land, and with four cards, two lands are enough.
- **Test 8.4**, new, plays the two rules with four shuffles, and the new one without each of its changes, with other basics and with
  two earlier lists. The change that adds most is to send back the hands of five cards without ramp.
- **The basics stay as they are,** 12 Forests and 8 Islands. With the new rule, the plan is almost the same from 10 to 13 Forests.
- **`rule_policy`** can ask for a ramp piece of one mana, set aside lands and ramp pieces together, and set aside different cards
  after each mulligan. With `cheapest_stay`, the most expensive ramp pieces and Bombs of a hand go to the bottom first. The rules
  that there were play the same games as before, one by one.
- **Still with the rule before:** the manuals, their PDFs and the other tests.

## How Hydrax builds decks (2026-12-31)

The [knowledge library](Knowledge_library/README.md) has a fifth author, and the first one who is studied by their decks and not by
videos. Hydrax has 118 public decks in Moxfield, each with a primer. A guide and 37 of them gave 33 rules, in
[one file](Knowledge_library/authors/hydrax.md).

- **The patterns are counted:** lands, ramp, curve, protection, board wipes, tutors and Game Changers in 35 decks, and the 27 cards
  that are in nine or more.
- **What stays and what changes:** all of them have from 36 to 38 lands, and share a short list of cheap cards. The ramp grows with
  the cost of the commander, and about 30 cards are for what the commander asks for.
- **Compared with the other four authors** in a new table. The index has two new topics: tutors, and how strong the deck is and what
  it costs.
- **Why not all the decks:** the terms of Moxfield do not allow automatic tools, so they were read one page at a time. The lists are
  not stored here.
- **Only the rules.** They are not applied to the deck, as with the last three authors. The simulator, the deck and the tests do not
  change.
- **The skill `video-to-rules`** also says how to study an author by their decks, and its checker reads the new folder.

## Two videos by 3/3 Elk (2026-12-31)

The [knowledge library](Knowledge_library/README.md) has a fourth author, with two videos and 16 rules: one on removal, and one
on what a deck gives up with each card.

- **What is new:** the cost of the answers by the mana that the curve leaves free, a few stax pieces for decks that cannot answer at
  instant speed, and which protection fits each deck. Protection is a new topic in the index.
- **On what to give up:** count all the places that a card asks for, fit the helpers into the turns that the plan leaves free, and
  choose what the deck will lose to.
- **Only the rules.** They are not applied to the deck, as with the last two authors. The simulator, the deck and the tests do not
  change.

## Four videos by MTGSpencer (2026-12-31)

The [knowledge library](Knowledge_library/README.md) has a third author. The four videos give 25 rules, and each one links to the
minute where it is said.

- **Only the rules.** They are not applied to the deck, as with those of Salubrious Snail, so there are no new tests.
- **New topics** in the index: the first hand and the mulligan, and your place in the turn order.
- **Compared with the other two authors** in a new table. The main difference is the number of lands: 41 or 42, not 38.
- **What did not match** is in the `Checks` of each file: an example with 35 lands, what one more card is worth when you look for an
  answer, and the turn that decides a game in bracket 3, which changed on 14 December 2026.
- The simulator, the deck and the tests do not change.

## Twelve videos by Salubrious Snail (2026-12-31)

The [knowledge library](Knowledge_library/README.md) has a second author. The twelve videos give 78 rules, and each one links to the
minute where it is said.

- **Only the rules.** The owner asked not to apply them to the deck yet, so there are no new tests and nothing is compared with it.
- **New topics** in the index: the commander and what it gives to the deck, how the deck wins, coming back from a board wipe, stax,
  how to play against each opponent, and what you enjoy of the deck.
- **The two authors, compared.** A new table takes eleven questions and says how their rules fit together. They agree on about
  38 lands, but both start from the work of Frank Karsten, so it is not twice the evidence.
- **The numbers of the videos** were calculated again where it was possible. What did not match is in the `Checks` of each file.
- **The skill `video-to-rules`** also works in the user's Chrome. It can read the parts that a transcript leaves out, it puts back
  the settings of the player, and it gives what is said around each minute, to check a finished file.
- The simulator, the deck and the tests do not change.

## Two changes in revision 2: Overlord of the Hauntwoods, and the basics (2026-12-31)

Revision 2 has two new cards since 30 December, and both take the place of an Island. They are changes 7 and 8 of
[From revision 1 to revision 2](manuals/revision-2-changes.md).

| | Lands | Forests / Islands | Bombs | Plan success / with cards left |
|---|---|---|---|---|
| Revision 2, 30 December | 39 | 11 / 10 | 22 | 84.8 / 66.1 |
| With Overlord of the Hauntwoods | 38 | 11 / 9 | 23 | 84.4 / 66.8 |
| **With one more Forest** | **38** | **12 / 8** | **23** | **84.5 / 67.0** |

- **Overlord of the Hauntwoods** is a decision of the owner. The plan loses 0.4 points, and success with cards left gains 0.7.
- **Test 8.3**, new, plays the deck with the 21 ways of splitting its 20 basics, and pays every spell with its real cost, colours included.
  13 Forests give the highest plan, and 12 are 0.06 points below and can pay for more counterspells. The 11 that there were are 0.20 below, on the
  very limit of what the owner takes as a tie.
- **The mulligan can give more than the basics.** If a hand of seven cards also needs a land that makes green, the plan gains 0.4 points. Then
  10 Forests and 10 Islands would be the best split. It is the first of the three questions that are open.
- **The owner's answers** to five of the six questions of 30 December are in the same document: no more spell-lands for now, Sicarian
  Infiltrator stays, and the Others are for the owner to evaluate.
- **Test 8.1** plays the two changes in its part `revisions`, and the open questions in `decisions`. The rows of the other parts do not change.
  Its decks can now lose the same card more than once.
- **`pieces.py`** counts the blue mana of turn 5. The games do not change.
- **Data**: `data/revision-2.txt` is the list as it is now, and `data/candidates.txt` has Overlord of the Hauntwoods.
- *Tests and results* still describes the list of 30 December, and it says so.

## From revision 1 to revision 2 (2026-12-31)

A new document, [From revision 1 to revision 2](manuals/revision-2-changes.md), has only what is different between the last deck of
revision 1 and revision 2, and the next decisions. It is the one that is updated each time that revision 2 changes.

- **The changes, one after another.** The mulligan rule adds 1.6 points of plan success, and the five cards that are different 1.7.
  Springleaf Parade is the card that adds most: 0.9, and 0.6 with cards left.
- **The next decisions** come from section 9 of *Tests and results*, which keeps only the questions for new tests. They have new
  numbers for several decisions together. With Disciple of Freyalise in the place of an Island, and Tyranid Invasion in the place of
  Sicarian Infiltrator, revision 2 would go from 84.8 and 66.1 to 85.2 and 68.0.
- **Test 8.1** has two more parts, `revisions` and `decisions`. The rows of the other parts do not change.
- **Figures**: the two of the new document are in `manuals/figures/changes_figures.py`. `make_pdf.py` makes four PDFs.
- The simulator, the deck and the other tests do not change.

## Revision 2 of the deck (2026-12-31)

The owner has decided the list, card by card: 17 cards leave today's deck and 17 come in. *Tests and results* is now about that
list, with the reason for each card. What it said before is **revision 1**, in [revisions/](revisions/README.md).

### Results

| | Lands | Ramp | Bombs | Draw | Others | Plan success / with cards left |
|---|---|---|---|---|---|---|
| Today | 36 | 15 | 17 | 5 | 27 | 63.1 / 45.6 |
| Leave / come in | 3 / 6 | 4 / 2 | 2 / 7 | 2 / 2 | 6 / 2 | |
| **Revision 2** | **39** | **13** | **22** | **5** | **23** | **84.8 / 66.1** |
| Revision 1, with the same mulligan rule | 38 | 13 | 23 | 5 | 23 | 83.1 / 65.9 |

- **Ilysian Caryatid and Fanatic of Rhonas stay.** With Utopia Sprawl and Search for Tomorrow in their places, as in revision 1,
  revision 2 loses 0.8 points of plan success, and 0.7 with cards left.
- **Springleaf Parade** in the place of Hornet Queen gives 1.0 points of plan success, and 0.7 with cards left.
- **Five of the nine expensive cards stay.** On turn 6, 29% of the games have one stuck in hand, instead of 44%.
- **The deck has 39 lands,** and two of them are also answers. With a Bomb of four mana in the place of an Island, plan success
  loses 0.1 points, and success with cards left gains 1.0. It is the first of the questions that are still open.

### Tests

- **8.1** plays the steps with the cards of revision 2 and with the owner's mulligan rule, which always asks for a ramp piece with
  six cards. It saves its table after each part.
- **8.2** adds the spells that are also lands to the deck of step 6, and one more to revision 2.
- **5.4** measures each ramp piece in revision 2, in the place of Fanatic of Rhonas.
- **6.2** compares today's nine expensive cards with the five of revision 2. Garruk, Curse Breaker counts as a finisher too.
- The other tests do not change.

### Data

- **`data/revision-2.txt`** is the new list. `data/decklist.txt` still has today's deck, because the tests start from it.
- **`data/candidates.txt`** has the cards that come in.

## Revisions of the deck (2026-12-30)

Each revision of the deck now keeps its documents apart, in [revisions/](revisions/README.md). What the project has today, the
decklist and the 18 proposed changes, is **revision 1**. Its folder has the three documents, with their PDFs and figures, and the
decklist. The documents in `manuals/` go on with revision 2.

- **The copies do not change any more.** Their links to the tests go to the commit of that day, so they still show the results
  of revision 1 when the tests are repeated with another list.
- The simulator, the tests and the deck do not change.

## The proposed deck, type by type (2026-12-30)

The last section of *Tests and results* is no longer a closed list of changes. It has how many cards of each type the deck
should have, how many leave and how many come in, and the ranking of each type, so that the owner can decide the changes one
by one. The decklist does not change.

### What the owner has decided

- **The new mulligan rule** will be used.
- **38 lands**, two more than today's, are the suggestion for the upgrade.
- **Koma, Cosmos Serpent stays**, because it finishes games. In its place, another Other leaves for Applied Geometry.
- **Twitching Doll stays**, because it is ramp that also makes tokens. Shared Roots does not come in.

### Results

| | Lands | Ramp | Bombs | Draw | Others |
|---|---|---|---|---|---|
| Today | 36 | 15 | 17 | 5 | 27 |
| Leave / come in | 4 / 6 | 6 / 4 | 0 / 6 | 2 / 2 | 6 / 2 |
| **Proposed** | **38** | **13** | **23** | **5** | **23** |

- **The proposed deck** changes 18 cards. With the new hands, plan success and success with cards left go from
  63.1 / 45.6 to 81.5 / 65.9. If six cards are only kept with a ramp piece, it gets 83.1 / 65.9.
- **The number of lands**, in the deck that step 7 leaves, with Forests in place of Others:

  | Lands | Plan success / with cards left | 3 or more spare lands on turn 4 |
  |---|---|---|
  | 36 (today) | 79.7 / 63.6 | 3.1 |
  | 37 | 80.9 / 63.6 | 3.6 |
  | **38** | 82.1 / 63.4 | 4.2 |
  | 39 | 83.2 / 63.0 | 4.9 |
  | 40 | 84.2 / 62.4 | 5.6 |

  The two new ones are a suggestion: Sink into Stupor and Bridgeworks Battle, two spells that are also lands.
- **Search for Tomorrow and Utopia Sprawl** are the weakest of the four new ramp pieces. With two land searchers of two mana
  in their places, such as Shared Roots and Into the North, the proposed deck gains 0.8 points of plan success, and 0.8 with cards left.
- **Brainstorm**: the owner's conclusion is that its value is to find an answer at instant speed, in the middle or at the end
  of the game. The simulator does not measure it, and the report says so. If it stays instead of Portent, the proposed deck
  loses 0.3 points of plan success. If Opt and Planar Genesis, the other two instants that look for a card, stay too, it
  loses 1.0, and 0.8 with cards left.

### Tests

- **5.4** is new: ramp that also makes creatures or tokens. Twitching Doll is as good for the plan as Shared Roots, and it
  leaves more creatures.
- **Utopia Sprawl** could make green or blue in each turn, and the real card only makes the colour that was chosen when it
  entered. Now it makes blue. In the ranking of 5.1 it goes from 144 to 131, and it is still the fourth. In the deck
  of each step, the percentages change by less than 0.1 points. 5.1, 8.1 and 8.2 were run again.
- **3.2** decides now the number of lands. It used to say 38 or 39 for another deck, and the study stayed at 36 without a
  clear reason.
- **6.2** counts Koma, Cosmos Serpent as a finisher. One of the four is ready by turn 7 in 23.8% of the games, instead of
  18.7% with three.
- **8.1** has one step more, and two new parts. `lands` looks at how many, which ones and in whose places, and `types` at what
  one more card of each type is worth. Its README has the 18 changes in order, with their prices, and the 99 cards.

### Documentation

- **Tests and results**: the summary, section 8, the new section 5.4, what is still open, and figures 1, 2, 9 and 12. The
  figure with the changes one by one is no longer there.
- **A correction in 2.4**: ramp is the glue of this deck for the plan, but not to have cards left, where eight copies of
  Preordain give more than eight ramp pieces (55.3 and 50.1). And the test does not say if ramp that does something else is
  better: that was only a deduction.
- **Knowledge library**: the owner's new answers, and the numbers that depend on them.
- **Optimization report**: it no longer repeats the numbers of the proposed deck. They are in *Tests and results*.

## Git agent (2026-12-28)

The skill [git-agent](.claude/skills/git-agent/SKILL.md) takes a change to `main`, once each time that the owner calls it
with `/git-agent`. It looks at the owner's computer and at GitHub. Finished work goes to a branch, with its commits and a
pull request, and nothing is merged until the owner has read what is in it and says yes. After the merge, the owner's
computer is brought up to date.

- **Checks before each push and each merge**: `.claude/skills/git-agent/scripts/check.py` looks for private data, files
  that do not belong in the project, programs and notebooks with errors, broken links, and a deck that is not the one of
  its JSON file. With `--all`, it also runs the check programs of `tests/` if the change can touch the simulator.
- The simulator, the tests and the deck do not change.

## All the tests in the order of a game (2026-12-28)

The tests are now one study with eight steps: the starting point, the opening hand, the lands, turns 1,
2 and 4, turns 5 to 7, and the final deck. Each step starts with the deck that the one before has left.
The decklist does not change: the final deck is a proposal.

### Results

Plan success, and with cards left, after each step, in the same 2 million games:

| Step | Before | After |
|---|---|---|
| 2. The new mulligan rule | 63.1 / 45.6 | 64.3 / 49.2 |
| 3. Four lands that enter untapped | 64.3 / 49.2 | 68.8 / 53.0 |
| 4. Two draw cards | 68.8 / 53.0 | 69.4 / 53.5 |
| 5. Seven ramp pieces become five better ones and two Bombs | 69.4 / 53.5 | 75.0 / 59.9 |
| 6. Two expensive cards become Bombs of 4 mana | 75.0 / 59.9 | 77.7 / 62.1 |
| 7. Two answers become Bombs of 4 mana | 77.7 / 62.1 | 79.7 / 63.6 |

- **The final deck** has 36 lands, 13 ramp pieces, 23 Bombs, 5 draw cards and 23 Others. 17 cards change.
  It takes the place of the ten changes of 24 December (75.0 / 58.9), which did not know the rankings of
  ramp and Bombs.
- **The order of the changes**: the new mulligan rule and nine of the 17 cards give 89% of the gain in
  plan success. Those nine cost 32 €, and the 17 cost 74 €.
- **What could come next**: with four spells that are also lands, the final deck would reach 83.2 / 67.9.

### Tests

- **Names**: each folder of `tests/` has the number of its step and its place in it, such as
  `3.1_color_sources`. [Their index](tests/README.md) has the old name of each one.
- **Repeated with today's simulator**: Tests 1 to 6, which are now 1.1, 1.2, 2.2, 2.3 and 4.2, and the
  one of new categories, now 8.2. The first versions are in `tests/earlier_versions/`.
- **Test 7** is now 2.1, and its notebook and its results are together in `tests/2.1_deck_optimization/`.
- **One program for all the steps**: `tests/8.1_deck_changes/run.py`. It has the changes of each step,
  other options, what each card adds on its own, and the changes one after another.
- **Any ramp piece in any deck**: the games of the ramp ranking are now in `tests/5.1_ramp_ranking/pieces.py`,
  apart from its three programs. With the setting `SIMULATOR`, they are the ones of `lib/optimization.py`,
  one by one. It also plays the spells that are lands on the other face.

### Simulator

- A new rule for draw cards, `only scry`: they choose the next cards, but do not draw. Only
  `tests/4.2_scry_cards` uses it, and no other game changes.

### Documentation

- **Tests and results** is written again, with a section for each step, 13 figures, and the deck after
  each step. The speed of the simulator is now only in the simulation manual.
- The end of the optimization report, the knowledge library and the skill `video-to-rules` follow the
  final deck and the new names.

### Changes that affect existing code

- The paths `tests/test_<name>/` and `data/test<number>_*` do not exist any more.
- `test_deck_changes` had ten changes in five steps, and `tests/8.1_deck_changes` has 17 cards in seven.

## Late game program: draw cards that wait a turn (2026-12-27)

`tests/5.2_landfall_ramp/late_game.py` lost the card that Portent, Mishra's Bauble, Urza's Bauble and
Chromatic Star leave for the next turn. With the recommended mulligan and Portent instead of
Brainstorm, it gave 64.0% of plan success, and the simulator 64.7%. Now its first four turns are the
ones of the simulator, game by game, with the 23 draw cards of `data/candidates.txt`, and `run.py`
checks it with two of those four. No published result changes, because the deck plays none of them.

## Ranking of ramp pieces of 1 and 2 mana (2026-12-27)

New test, [tests/5.1_ramp_ranking](tests/5.1_ramp_ranking/README.md), with what the owner asks of ramp: 2 mana or
less, and lands from the library if possible. `lib/` does not change, nor does the decklist.

- **Ranking**: 33 cards, with and without a board wipe that destroys the ramp creatures. After Sol
  Ring, the best ones are Wild Growth, Utopia Sprawl, Search for Tomorrow, Nature's Lore and Three
  Visits. Explore, Growth Spiral and Planar Genesis give half of what Rampant Growth
  gives, or less.
- **Order on turn 1**: with ramp and a draw card of 1 mana in hand, ramp goes first. The two do not
  compete.
- **Proportion**: with 15 pieces, Sol Ring, four of 1 mana and ten of 2 take the plan from 63.1% to
  68.3%. The owner will change the deck later.

## X spells do not wait for a fifth mana (2026-12-27)

### Simulator

- **X spells** are cast for 4 whenever there are exactly 4 mana to spend, on any turn. Until now
  that was only so on turn 4, and on later turns they waited. With 5 mana or more they are still
  cast for 5, and Pest Infestation always costs 5.
- **Mana spent on turns 5 to 8** (`mana58`): an X spell counts for the mana that it was cast with.
- **Checks**: `tests/3.1_color_sources/check.py` follows the new rule. In 26,000 games it finds no
  illegal play, and no spell left in hand that could be cast. The previous simulator, with only five
  lines changed to follow the same rule, plays the same 1,080,000 games, one by one. Only `mana58`
  differs.

### Results

The notebook of Test 7 and the tests that use the simulator were run again. By turn 4 no rate
changes by more than 0.1 points. The table has the plan completed by turn 5 and a second Bomb cast
by turn 6:

| Version | Before | Now |
|---|---|---|
| Today's deck and mulligan | 81.3 / 57.8 | 82.3 / 58.7 |
| Recommended deck and mulligan | 86.6 / 70.5 | 87.8 / 71.6 |
| The ten changes of `tests/test_deck_changes` | 90.8 / 78.5 | 91.4 / 79.5 |

- These are again the rates from before the three decisions of the owner, so all that those took
  from turns 5 and 6 was the wait.
- No recommendation changes: the numbers of cards, the mulligan and the cards to take out are the
  same.
- The numbers are new in the three documents of `manuals/`, in their figures and in the knowledge
  library.

### Changes that affect existing code

- `price`, `pay_card` and `dearest` of `lib/mana.py` do not need the turn any more, and `SHORT_TURN`
  is gone.
- In `lib/draw.py`, the X spells are again Bombs that 4 mana can cast. `X_SPELL` and the field
  `late` of `Notes` are gone.

## The Earth King and Oko in the ranking of Bombs (2026-12-27)

- **`6.1_bomb_ranking`**: the owner's opinions on The Earth King (good) and Oko, the Ringleader (fine)
  are in the metric. The best 25 are the same cards, and these two stay 25th and 26th.

## X spells, Vineglimmer Snarl and blue mana (2026-12-27)

### Simulator

`lib/optimization.py` follows three decisions of the owner about how the deck is played:

- **X spells** are cast for 5 mana in all. On turn 4, with exactly 4 mana to spend, they are cast
  for 4. With 4 mana on a later turn they wait, and until now they did not. Pest Infestation always
  costs 5, because its X counts twice and it cannot cost 4.
- **Vineglimmer Snarl** shows no card and enters tapped on turn 1, if there is no draw spell of 1
  mana and no Sol Ring in hand. In any other case it enters untapped, if there is a Forest or an
  Island to show.
- **Blue mana** is left for a counterspell whenever it can be. The generic part of a cost is paid
  with colorless mana, then green, then blue, and at the end with the sources that make both. No
  spell of the same turn is lost because of it.
- **Checks**: `tests/3.1_color_sources/check.py` follows the three rules in 6,000 games, and finds
  no illegal play and no payment that could have left more blue mana. Without the three rules, 1.5
  million games are the same as before, one by one. A million games take 3% longer.

### Results

The notebook of Test 7 and the tests that use the simulator were run again. The table has the same
two rates as in the entries below, and then the plan completed by turn 5 and a second Bomb cast by
turn 6:

| Version | Before | Now | Turns 5 and 6, before | Turns 5 and 6, now |
|---|---|---|---|---|
| Today's deck and mulligan | 63.1 / 45.5 | 63.1 / 45.6 | 82.3 / 58.7 | 81.3 / 57.8 |
| Recommended deck and mulligan | 66.4 / 52.7 | 66.4 / 52.8 | 87.8 / 71.6 | 86.6 / 70.5 |
| The ten changes of `tests/test_deck_changes` | 74.9 / 58.8 | 75.0 / 58.9 | 91.4 / 79.5 | 90.8 / 78.5 |

- No recommendation changes: the numbers of cards, the mulligan and the cards to take out are the
  same.
- Turns 5 and 6 fall by about a point because of the X spells that wait with 4 mana. Vineglimmer
  Snarl hardly matters, and the order of the mana changes no rate, because the simulator has no
  opponents.
- X spells count as 5 in the curve, so the deck has 25 cards of 5 mana or more, not 22
  (`6.3_mana_curve`). Karsten's formula asks then for 36.5 lands in today's deck and 38.2 in the
  recommended one (`3.2_land_count`).

### Documentation

- The rules and the numbers are new in the three documents of `manuals/`, in their figures and in
  the knowledge library.
- `manuals/make_pdf.py` also makes the PDF of the optimization report.

### Changes that affect existing code

- `BOMB_MANA` only has Sicarian Infiltrator and Nissa. The new `bomb_cost` gives the mana of any
  Bomb, and says if it can also be cast for 4. It takes the X from the printed cost, with
  `printed_cost` and `x_totals` of `lib/cards.py`.
- `Cards` has one more field, `short`: the cards that can be cast for 4 on turn 4.
- `pay_card` and `dearest` of `lib/mana.py` need the turn, because the cost of a card depends on it
  (`price`). `untapped` says which sources are left after paying.
- In `lib/draw.py`, the X spells are a kind of card of their own, `X_SPELL`, and `Notes` has one
  more field, `late`, with the kinds after turn 4.
- `tests/5.2_landfall_ramp/late_game.py` and `tests/4.3_one_mana_draw/independent.py` follow the
  same rules.

## Manuals for technical Commander players (2026-12-27)

Neither the simulator nor the results change.

- **Both manuals** are written for Commander players with a technical background. What they already
  know is no longer explained, and the glossary is gone.
- **Simulation manual**: Figure 1 is now a flowchart of nine steps, read from top to bottom, and the
  sections follow the same steps. The other figures are redrawn. There are new explanations of why
  only 40 cards of the library are shuffled, and of why two decks are compared with the same
  shuffles: the gain of a swap is measured with a margin four times as small.
- **Tests and results**: shorter, with the same tests and numbers, and with the new ranking of Bombs.
- **PDFs**: `manuals/make_pdf.py` makes them from the Markdown, with Chrome or Chromium.

## Biowaste Blob in the ranking of Bombs (2026-12-27)

- **`6.1_bomb_ranking`**: Biowaste Blob is now in the main list, 10th of 140. Each of its upkeeps
  needs a Blob and the commander, so its growth counts less than before. Council of Reeds and
  Chittering Dispatcher stay out, because the owner has ruled them out as Bombs.
- **The best 20 Bombs of 4 mana**: a wider search adds 34 cards to the ranking, and `four_mana.py`
  measures what a Bomb of 4 mana gives in place of one of 5: about 1 point of plan success.
- The owner's comments on 11 of those cards are in the metric. The cards that the owner has ruled out
  have their own group in `results.csv`, so the main list has only the ones that are wanted or that
  have no comment yet.

## Documentation in two documents (2026-12-27)

Neither the simulator nor the results change.

- **Simulation manual** (`manuals/simulation-manual.md`): rewritten. It explains the code and the
  simulation with one real game, from the decklist to the percentage, and 12 figures. The results of
  the tests are no longer in it.
- **Tests and results** (`manuals/test-results.md`): new. All the tests as one story, from today's
  deck to the proposed one. It has a one-page summary, an index of the tests, and a table that says
  which percentages can be compared. The pilot of new categories is there too.
- **Figures**: in `manuals/figures/`, with the programs that draw them. `make_figures.py` draws them
  all, and `example_game.py` plays the manual's game and prints each decision.
- All the tests were run again before writing, and they give the stored results.
- **README**: a table says which document to read, and `conda activate` is now among the steps.
- **Texts of the tests**: the commands are now `python tests/...`, for any computer with the
  environment active. Four sentences that did not match the code or the data are corrected, in the
  READMEs of `3.1_color_sources`, `6.1_bomb_ranking` and `5.3_ramp_draw_split`, and in the
  Test 1 notebook.

## Faster simulator (2026-12-27)

### Simulator

- **The same games in a quarter of the time.** A million games of the recommended deck take 0.8
  seconds instead of 3.1. The whole notebook of Test 7 takes 14 minutes instead of 44, and less
  than 5 if it is run again. No game changes, and they still have 8 turns.
- **Mana base**: the board is three whole numbers (`Board` in `lib/mana.py`), so the options for a
  land are tried without tables or copies.
- **Draw spells**: the chances of each spot of the game are calculated only once (`Notes` in
  `lib/draw.py`).
- **Memory**: no game reserves memory. The parts of a game are compiled with `in_game`, of the new
  `lib/compiled.py`, and Numba refuses to compile the ones that do it.
- **What is kept on disk**: the compiled code and the rates of `summary`, in
  `~/.cache/an-simulator`. A program starts in 0.9 seconds instead of 24. Any change of `lib/`, of
  the libraries or of the processor starts from zero. If the cards change, only the games are played
  again.

### Results

The notebook of Test 7 and the ten tests that use the simulator were run again, with the code of
before and with the new one. Both give the same results.

- The published figures change by hundredths because of the two changes of the entry below,
  Brainstorm and the order of casting. The reports did not have them yet.
- Today's deck goes from 63.0 to 63.1 in plan success, and the recommended one stays at 66.4. The
  figure that moves most, 0.18 points, is the success of a first hand that is never kept.
- The recommendation is the same: 37 lands, 11 ramp pieces, 20 Bombs and 5 draw spells, with the
  same mulligan.

### Changes that affect existing code

- `simulate` returns a `Games`. It is used like the table of before, but the games are only
  played when something needs them. `summary` does not if it finds the rates on the disk.
- `HORIZON` is still 8. The tests that play fewer turns set it as before, and now it reaches the
  compiled code as an argument, so what is kept on disk is right for them too.
- To change a rule of `lib/mana.py` or `lib/draw.py` from a program gives an error: the change has
  to be in the file.
- The board is not a table that is changed in place: `start_turn`, `put_land`, `cast_ramp` and the
  rest of the functions of `lib/mana.py` and `lib/draw.py` return the new one. The five programs of
  `tests/` that used them have been adapted.
- `tests/run_time` measures the time, compares the games and checks what is kept on disk.

## Ranking of the draw cards of 0 and 1 mana (2026-12-26)

### Simulator

- **28 draw cards** with their real text and the real mana: the five of the deck, three of Test 6
  and 20 more. `lib/draw.py` has ten new rules: draw and then scry, draw if it is a creature,
  draw on the next turn, order three cards and draw on the next turn, draw and discard, take one
  of the next cards, take the next land or nonland, and three ways of fixing the mana.
  `lib/cards.py` reads them from the text.
- **Mana of any color**: `lib/mana.py` knows the filters of Chromatic Star and Arcum's Astrolabe,
  the land that Abundant Growth improves, and the snow mana.
- **Choices**: the first source of blue counts too, besides the first one of green, because now
  there are draw cards that are not blue.
- **Order of casting**: the mana of turn 1 pays for one draw card. With several in hand, the best
  one goes first (`BEST_FIRST` in `lib/draw.py`). Until now, it was the one that sees most cards.
  Gitaxian Probe waits for turn 2 if the land of turn 1 pays for another draw card.

### Results

New test, `tests/4.1_draw_ranking`, with its own check of the text and the choices.

- Ponder is the best card to have in hand on turn 1: it adds 13.9 points of plan success in
  today's deck. Portent, Preordain, Serum Visions and Abundant Harvest follow it.
- Next to another draw card, the best one is Gitaxian Probe, because it costs no mana.
- Portent and Serum Visions instead of Brainstorm and Opt add 0.5 points of plan success.

### Changes that affect existing code

- Brainstorm puts back the land that makes fewer colors when two are worth the same for the
  plan. It changes 0.3% of the games and adds 0.03 points to today's deck.
- The new order of casting changes 1.8% of the games of today's deck, and adds 0.02 points of plan
  success. The other reports have not been calculated again with these two changes.
- `Cards` has one more field, `first`: the place of each draw card in the order of casting.
- The results of a game have two more columns, `DRAW_SEEN` and `DRAW_TURN`.
- `lib/optimization.py` uses `cast_free` of `lib/draw.py` instead of `cast_draw`, and
  `_draw_spell` also needs the board. The tests that used them have been adapted, and
  `tests/5.2_landfall_ramp/late_game.py` and `tests/4.3_one_mana_draw/independent.py` follow
  the same order of casting.

## Real text of the draw spells (2026-12-26)

### Simulator

- **Draw spells**: `lib/optimization.py` resolves Opt, Preordain, Ponder and Brainstorm as their
  text says. Until now, Ponder and Brainstorm only drew a card. The rules are in the new
  `lib/draw.py`, and `lib/cards.py` reads from the text of each card which one it follows.
- **Choices**: the player takes the option with the best chance of casting a Bomb by turn 4 and,
  between equal ones, the one that is more likely to leave 3 useful cards in hand. What is known
  of the top of the library is lost when a card looks for a land.
- **Two independent checks** in `tests/4.3_one_mana_draw`: `check.py` repeats every spell and
  every choice, and `independent.py` plays the plan with a program written apart.

### Fixes

- In `lib/optimization.py`, the scry of Opt and Preordain sent away a Bomb that it saw from turn 4
  on. It changes 3% of the games, almost all of them after turn 4.

### Results

All the versions of Test 7 and of the deck tests were calculated again. Percentage of games
with the commander and a Bomb in play by turn 4, and the same with 3 or more useful cards left:

| Version | Before | Now |
|---|---|---|
| Today's deck and mulligan | 62.3 / 44.0 | 63.0 / 45.5 |
| Recommended deck and mulligan | 65.6 / 51.2 | 66.4 / 52.7 |
| The ten changes of `tests/test_deck_changes` | 74.2 / 56.9 | 74.9 / 58.8 |

- The recommendation of Test 7 does not change: 37 lands, 11 ramp pieces and 20 Bombs, the same
  mulligan, and the same four cards to take out.
- The five cheap draw spells add 4.4 points of plan success to today's deck and 1.8 of success
  with cards left. With the old rules they were 3.6 and 0.4.
- With another number of draw spells, two are the best for the plan (Ponder and Preordain), with
  0.9 points more in both rates. The five stay, because the simulator does not measure what they
  find later in the game.
- Tests 1 to 6 do not change. They use `lib/simulation.py`, where Ponder and Brainstorm still
  count as "draw a card".

### Changes that affect existing code

- `real_deck(..., real_costs=True)` uses the text of the draw spells. `texts=False` turns it off
  and gives the previous results, except in the games that the fix changes.
- `data/deck_cards.json` has a new field in the draw spells, `draw`, and `Cards` a new array with
  the same name. A draw spell with a text that is not modelled raises an error.
- `_shuffle` of `lib/optimization.py` is now `shuffle` in `lib/draw.py`.
- `tests/2.1_deck_optimization/no_draw.csv` compares now from 0 to 5 draw spells.

## Real mana base (2026-12-24)

### Simulator

- **Colors**: the simulator knows the colored cost of every card and the colors that every
  land makes, read from the Scryfall text (`lib/cards.py`). A spell is cast only if the lands
  and the ramp in play can pay for its amount and for its colors (`lib/mana.py`).
- **Lands that enter tapped** give no mana until the next turn. Each land enters always
  tapped, always untapped, or depending on the others, which is checked in every game.
- **Ramp pieces with their own rules**: what each one brings, in which colors, and whether it
  can be used at once.
- **Real cards from outside the deck** can be tried by name. They are listed in
  `data/candidates.txt`, and `python -m lib.cards` prepares them.
- **An independent check**: `tests/3.1_color_sources/check.py` repeats games and payments
  with a second program and its own table of cards.

### Results

All the versions of Test 7 and of the deck tests were calculated again. Percentage of games
with the commander and a Bomb in play by turn 4, and the same with 3 or more useful cards left:

| Version | Before | Now |
|---|---|---|
| Today's deck and mulligan | 70.3 / 50.1 | 62.3 / 44.0 |
| Recommended deck and mulligan | 71.9 / 56.4 | 65.6 / 51.2 |

- The best numbers of cards (37 lands, 11 ramp pieces, 20 Bombs) do not change, and the mulligan
  stays, although asking for a land that makes green with 7 cards now helps a little. The ramp
  pieces to take out do change: Planar Genesis, Growth Spiral, Lotus Cobra and Explore.
- The three lands that always enter tapped cost about 3 points of plan success between them.
- The ten changes proposed in `tests/test_deck_changes` reach 74.2 / 56.9. That test already
  counted colors, with a program of its own, and gave 75.3 / 58.1.

### Changes that affect existing code

- `real_deck(..., real_costs=True)` counts colors and tapped lands. `colours=False` and
  `tapped=False` turn them off, and give the previous results game by game.
- `real_deck` accepts card names and generic cards with a cost and colors, such as
  `("B", 4, "GU")`, besides card types.
- `simulate` has a new argument, `need`: the colors that the lands of a hand of 7 must make.
- `build_deck_cards()` is now `build_cards(source, target, refresh)`.

## Individual cards and tests (2026-12-22)

### Simulator

- **Individual cards**: besides decks of card types, the simulator accepts the real
  decklist (`data/decklist.txt`), with Scryfall data and categories (`lib/cards.py`).
- **Cards with their own rules**: Tangled Florahedron (ramp piece or tapped turn-1
  land) and Gitaxian Probe (free on any turn).
- **Scry and surveil** of Opt and Preordain are resolved before drawing.
- **Reproducible runs**: optional `seed`, independent of the number of threads.
- **Per-game results**: new `play_games`; `simulate_games` aggregates its output.

### Fixes

- Opening-hand requirements above 7 cards raise an error instead of returning an
  uninitialized deck.
- `LRBD_grid_search` skips decks with more than N cards instead of crashing.
- The failure report takes its labels from the gameplan instead of a fixed list.
- The notebook describes the plan that is actually simulated (land drop on turns 1-4).

### Changes that affect existing code

- `print_simulation_report` needs a new argument, `gameplan`.
- The default bottoming priority is now O > R > D > B > L.
- Draw operations in the gameplan are optional on every turn, not only turn 1.

### Tests

Each notebook runs on its own, with 1,000,000 games per point and a common seed. Tests 1-5
use the type deck L36 R15 B17 D5; Test 6 uses the real decklist. "Success" means
completing the gameplan, not winning the game.

| Notebook | Question | Result |
|---|---|---|
| Test 1 | Which cards to bottom first? | O > R > D > B > L (tied with R > O > D > B > L): 58.23% with 2 mulligans |
| Test 2 | How many mulligans? | 42.32% with none, 53.19% with 1, 60.87% with 5. The fifth adds only 0.01 points |
| Test 3 | Does the best priority depend on the number of mulligans? | No, the same one is best from 2 to 5 mulligans |
| Test 4 | What does one more card of each type add? | Land +2.01, Bomb +1.38, Draw +0.53, Ramp +0.50 points, in place of an Other card |
| Test 5 | Which hands to keep? | 2 lands + 1 ramp + 1 bomb: 58.66% weighted by hand size, against 58.51% for 2 lands + 1 ramp. The ranking depends on the chosen weights |
| Test 6 | Which 1-mana scry or surveil card helps most? | Checking turn-1 mana: Eye of Jace +1.20, Elven Farsight +1.07, Serum Visions +1.00 points. One more land adds +2.08 |

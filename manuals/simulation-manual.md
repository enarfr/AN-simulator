# AN-simulator: Simulation Manual

*How a decklist becomes a percentage, told through one game, from the first shuffle to the last result. Updated on 27 December 2026.*

This manual explains how the simulator in this repository works: how it reads a deck, how it plays a game by itself, and how a million games become a percentage. You do not need to know the code, or to have used a simulation before. Every term is explained the first time that it appears, and again in the [glossary](#appendix-a-glossary).

What the simulator has found, such as how many lands to play or which hands to keep, is in another document: [Tests and results](test-results.md). Each of the two can be read without the other.

**How it is organised.** Sections 1 and 2 give the question and a map of the whole journey. Sections 3 to 11 follow that map, one step in each section, and the same game is the example in all of them. Sections 12 to 17 complete the picture: a second way of calculating, the speed, the older simulator, the checks, how to use it all, and what is left out.

| | |
| --- | --- |
| **The idea** | [1. The question](#1-the-question) · [2. The map, and the example game](#2-the-map-and-the-example-game) |
| **One game** | [3. From the decklist to the data](#3-from-the-decklist-to-the-data-of-each-card) · [4. Shuffling](#4-shuffling) · [5. The mulligan](#5-the-mulligan) · [6. A game, and a look inside a turn](#6-a-game-and-a-look-inside-a-turn) · [7. The land and its mana](#7-the-land-and-its-mana) · [8. The spells](#8-the-spells) · [9. What is written down](#9-what-is-written-down-about-each-game) |
| **A million games** | [10. From one game to a million](#10-from-one-game-to-a-million) · [11. From rows to percentages](#11-from-rows-to-percentages) |
| **Around it** | [12. The exact calculation](#12-the-exact-calculation) · [13. Speed, and what is kept on the disk](#13-speed-and-what-is-kept-on-the-disk) · [14. The first simulator](#14-the-first-simulator) · [15. How it is checked](#15-how-it-is-checked) · [16. How to use it](#16-how-to-use-it) · [17. What it leaves out](#17-what-it-leaves-out) |
| **Reference** | [A. Glossary](#appendix-a-glossary) · [B. Percentages](#appendix-b-the-percentages) · [C. Files](#appendix-c-files) |

## 1. The question

### 1.1 How often does the deck follow its plan?

In Commander, one of the formats of Magic: The Gathering, a deck has 99 cards and a *commander*: a card that waits outside the deck and can be cast in every game. The 99 cards are shuffled, so every game is different. Sometimes the right cards come on time, and sometimes they do not.

The simulator answers one question: **how often does the deck manage to follow its plan?** The answer is useful because it can be compared. If one card is swapped for another, or if the player keeps other kinds of hands, does the plan work more often, or less often?

### 1.2 The deck and its plan

This deck's commander is *Adrix and Nev, Twincasters*. It costs four mana, {2}{G}{U}: two of any kind, one green and one blue. While it is in play, every effect that would make tokens under its player's control makes twice as many. So the deck wants two things, in this order: the commander in play, and then a card that makes many tokens. That is the **plan**:

| Turn | What the plan needs | Why |
| :---: | --- | --- |
| 1 | A land, and a draw spell if there is one | The draw spell looks for what is missing |
| 2 | A land and a ramp piece | One more mana puts the deck a turn ahead |
| 3 | A land, and the **commander** | Three lands and the ramp piece pay for its four mana |
| 4 | A land, and a **Bomb** | The commander doubles what it makes |

Each card has a *type*, which says what it does for the plan:

| Type | Cards today | What it does | For example |
| --- | ---: | --- | --- |
| **Land** | 35 | Gives one mana every turn. Only one can be played each turn | Forest, Dreamroot Cascade |
| **Ramp** | 15 | Gives extra mana, on top of the lands | Fertile Ground, Rampant Growth |
| **Bomb** | 17 | One of the main threats. Most of them make tokens | Hornet Queen, Sylvan Offering |
| **Draw** | 5 | Costs one mana or none, and finds other cards | Ponder, Gitaxian Probe |
| **Other** | 27 | Everything else: answers, protection, and threats that are too slow for the plan | Negate, Craterhoof Behemoth |

Two more terms appear all the time. A **useful card** is one that is neither a land nor a ramp piece: a Bomb, a draw spell or an Other. These are the cards that are still worth something when there is already enough mana. And **today's deck** is the list in `data/decklist.txt` on 27 December 2026.

### 1.3 What counts as a success

The simulator gives many percentages. These are the two main ones:

- **Plan success.** The commander is in play, and a Bomb has been cast by the end of turn 4.
- **Success with cards left.** The same, and there are still three or more useful cards in hand at the end of turn 4. A deck full of lands and ramp would reach its Bomb easily, and then it would have nothing else to do. This percentage catches that.

Neither of them says how many games the deck wins. There are no opponents in the simulation: nobody counters a spell, blocks or attacks. They say how often the deck gets into position when nobody is in the way. [Section 17](#17-what-it-leaves-out) comes back to this.

### 1.4 Why the games are played instead of calculated

The 99 cards can be in so many orders that the number has 156 digits. There are formulas for simple questions, such as how many hands have three lands. But the plan is a chain of decisions: whether to keep the hand, which land to play first, what to do with the cards that Ponder shows. Each decision depends on what came before.

So the simulator does what a very patient player would do. It shuffles, plays, writes down what happened, and starts again. After a million games, it counts how many times the plan worked. Estimating how likely something is by trying it at random many times is called the **Monte Carlo method**. It is what we do when we toss a coin a thousand times to see whether it is fair.

There is also an exact calculation, but only for a simplified deck. [Section 12](#12-the-exact-calculation) explains it.

## 2. The map, and the example game

### 2.1 The map

Figure 1 is the map of this manual, and it is read from top to bottom:

- **Before the games.** The program reads the decklist and finds out what each card does (3). The result is a deck that a program can use: 99 numbers, and a table with the data of the cards. Besides the deck, there is a *mulligan rule*, which says which hands are kept. That is the player's decision, so it comes from outside.
- **One game.** The large box in the middle is a game. The deck is shuffled (4), and the hand is kept or swapped for another one (5). Then the turns are played, from 1 to 8 (6). On each turn the player draws a card, plays a land (7) and spends the mana on spells (8). At the end, the game leaves a row of 16 numbers that say what happened (9). All this is repeated a million times (10).
- **After the games.** The rows are counted and become percentages (11). With today's deck, the plan works in 63.1% of the games.

![The journey from the decklist to the percentage, in three blocks: before the games, one game that is repeated a million times, and after the games](figures/manual-01-map.png)

*Figure 1. The whole journey. The number of each step is the number of the section that explains it.*

Sections 3 to 11 each start with a note like this one, so that you always know where you are:

> **Where we are:** the step in Figure 1. **In:** what goes into it. **Out:** what comes out of it. **Code:** the functions that do it, and their files.

The code is in the folder `lib/`. The main file is `lib/optimization.py`, and its function `_simulate` is the large box on the map. [Appendix C](#appendix-c-files) lists all the files.

### 2.2 The example: game 311

To see each step with real cards, this manual follows one game: **game 311 of seed 2026**, played with today's deck. The seed is a number that fixes the luck of the games, so anybody who asks for this game gets the same cards ([section 4](#4-shuffling)). A hand is kept if it has at least two lands and one ramp piece, which is today's rule. Figure 2 shows the whole game.

The first two hands have no ramp piece, so they go back. The third one is kept, and one of its seven cards goes to the bottom of the library, which is the pile that the player draws from.

On turn 1, an Island pays for Ponder, which looks for the pieces of the plan. On turn 2, Fertile Ground gives one more mana. That is why the player has four mana on turn 3 with only three lands, and the commander comes on time. On turn 4 there is no land to play, but the same four mana pay for Sylvan Offering, a Bomb whose cost can be chosen. **The plan is done on turn 4.** There are still four useful cards in hand, so this game is a success in both percentages. The simulator keeps playing until turn 8, to see what the deck can still do.

![Game 311: the hand that is kept, and what is drawn, played and cast in each of the eight turns](figures/manual-02-example-game.png)

*Figure 2. The example game, turn by turn. The colour of each card is its type.*

This game was not chosen because it is typical, but because nearly everything happens in it: two mulligans, a choice with Ponder, a land that may enter tapped, a spell with a cost to choose, a card that looks for a land, and a payment in which the colours matter. You can play it again, or any other one, with the same program that the figures use:

```bash
python manuals/figures/example_game.py          # game 311 of seed 2026
python manuals/figures/example_game.py 1403     # another game of the same seed
```

[Section 16](#16-how-to-use-it) explains how to prepare the environment. The program prints every option that the player had, and what each one was worth. The numbers in the next sections are the ones that it prints.

## 3. From the decklist to the data of each card

> **Where we are:** step 3 in Figure 1. **In:** the list of cards, `data/decklist.txt`. **Out:** 99 numbers, and a table with what the simulator knows about each card. **Code:** `lib/cards.py`, and `real_deck` in `lib/optimization.py`.

### 3.1 From names to texts

The decklist is a text file with a card on each line. After the name come the labels that the card has on Moxfield, the website where the deck is published:

```text
1 Ponder #Draw
1 Sylvan Offering #Bomb
1 Dreamroot Cascade
11 Forest
```

A name is not enough to play. The simulator has to know what the card costs and what it does. The command `python -m lib.cards` asks Scryfall, a public database of Magic cards, for the cards that it does not know yet, and saves the result in `data/deck_cards.json`. It only has to be run when the list changes. The games read that file, and never use the network.

### 3.2 From texts to data

First, each card gets its **type**. The labels decide: if a card has several, Bomb counts first, then Ramp, and then Draw. Without any of them, a land is a Land and any other card is an Other. Three cases are special:

- The type Draw is only for the cards that can be cast on turn 1, because those are the ones that help the plan. Rhystic Study costs three mana, so it is an Other, although its label is Draw.
- Gitaxian Probe costs no mana. It can be cast on any turn without giving up anything else, so the simulator treats it separately, as a *free* draw spell.
- Tangled Florahedron is a creature that makes mana, with a land on its other side. The simulator can use it as a ramp piece or as a land.

Then the program looks in the card's text for sentences that it knows, and takes a few facts from them:

| Card | What the card does, in short | What the simulator writes down |
| --- | --- | --- |
| Dreamroot Cascade | Makes green or blue mana. Enters tapped unless there are two other lands | makes `GU`, enters `untapped with 2+ other lands` |
| Fertile Ground | A land gives one more mana, of any colour | a `source` that makes `GU`, from the next turn on |
| Rampant Growth | Puts a basic land from the library into play, tapped | a `search` that finds a `basic` |
| Ponder | Looks at three cards, orders them or shuffles, and draws one | the rule `any order`, with 3 cards |

If a land, a ramp piece or a draw spell gives mana or cards in a way that the program does not know, it stops with an error. It is better to stop than to play a card wrongly without saying so.

### 3.3 What each card costs

A card costs what is printed on it, with its colours. A few cards can be cast for different amounts, and the simulator needs to know which amount is worth paying:

| Card | Mana | What it pays for |
| --- | :---: | --- |
| Sylvan Offering, Multiple Choice | 4 | X = 3 |
| Awaken the Woods | 4 | X = 2 |
| Pest Infestation | 5 | X = 2 |
| Sicarian Infiltrator | 5 | Its *squad* once. For less, it makes no tokens |
| Nissa, Ascended Animist | 5 | Part of its cost is paid with life |
| Three Steps Ahead | 3 | The cheapest of its options |

### 3.4 From data to numbers

`real_deck(real_costs=True)` turns all this into numbers, because that is what a fast program can handle ([section 13](#13-speed-and-what-is-kept-on-the-disk)). It returns two things. The first is the deck: 99 numbers, and each one says which card is in that place. The second, called `Cards`, is a table with the data of each card: its type, its cost, the colours that it needs and makes, how it enters, and what it does with the library. From here on there are no names. When this manual says *Ponder*, the program sees a card of the type Draw that costs one blue mana and follows rule number 1, `any order`.

The same function can also swap cards, to see what happens. `real_deck(["Combine Chrysalis"], "L", real_costs=True)` takes one card out, and puts a land in the same place in the list. [Section 11](#11-from-rows-to-percentages) explains why the place matters.

## 4. Shuffling

> **Where we are:** step 4 in Figure 1. **In:** the 99 numbers of the deck, the seed, and the number of the game. **Out:** the seven cards of a hand, and later the order of the library. **Code:** `shuffle` in `lib/draw.py`, and `_mix` and `_below` in `lib/mana.py`.

### 4.1 Luck that can be repeated

A computer has no luck. It has recipes that turn one number into another that looks like it came by chance, and the same start always gives the same numbers. For a simulation this is an advantage: a game can be played again, and two people get the same results. The number at the start is called the **seed**. All the examples in this manual use the seed 2026.

This simulator's recipe is the function `_mix`. It multiplies a 64-bit number and stirs its digits, so that two starting numbers that are next to each other give results with nothing in common. (The recipe is known as SplitMix64.) From the seed and the number of the game, `_mix` makes one number for that game. For game 311 it is 16,377,439,295,765,485,888, and everything that is left to chance in the game comes from it.

### 4.2 From a random number to a card

Shuffling means choosing a card for the first place from the 99, another one for the second place from the 98 that are left, and so on. This is known as the Fisher-Yates method, and it gives every order the same chance. This is how the first hand of game 311 comes out:

| Place in the hand | Cards left | Random number, from 0 | Card |
| :---: | :---: | :---: | --- |
| 1 | 99 | 35 | Cyclonic Rift |
| 2 | 98 | 90 | Island |
| 3 | 97 | 92 | Myriad Landscape |
| 4 | 96 | 86 | Island |
| 5 | 95 | 23 | Season of Weaving |
| 6 | 94 | 56 | Ezuri's Predation |
| 7 | 93 | 70 | Forest |

The random number is a position among the cards that are left, counting from 0. Only the cards that the game can need are shuffled: seven for the hand and, when it is kept, the next 40 of the library. The rest would never be seen.

### 4.3 Separate numbers for separate things

Every hand of the mulligan starts from a random number of its own, and so do the opponents' colours and lands ([section 7](#7-the-land-and-its-mana)). The library continues from the hand that is kept. In this way, a change in one part of the game does not disturb the luck of the others. [Section 10](#10-from-one-game-to-a-million) shows this in a figure, and section 11 explains what it is good for.

## 5. The mulligan

> **Where we are:** step 5 in Figure 1. **In:** seven cards, and the mulligan rule. **Out:** the hand that is kept, and the library. **Code:** `rule_policy` and `_open`, in `lib/optimization.py`.

### 5.1 The rules of Magic, and the rule of the player

A player who does not like the opening hand can shuffle it back and see another seven cards. That is a **mulligan**. It has a price: for each one, the player puts one card from the hand on the bottom of the library. In a game with several opponents the first mulligan is free, so the hands have 7, 7, 6, 5, 4 and 3 cards.

Magic does not say which hands are good enough. That is the player's **mulligan rule**, and here it is part of the question. Today's rule is "at least two lands and one ramp piece, with up to five mulligans". In the code:

```python
keep = rule_policy({"L": 2, "R": 1}, 5)
```

The letters are the types: `L`, `R`, `B`, `D` and `O`. A rule can also ask for different things for each number of cards ([section 16](#16-how-to-use-it)).

### 5.2 How the simulator follows the rule

If only the types of the cards count, there are 330 different hands of seven. So the whole rule can be written down before the games start, in two tables. Each one has a row for each number of mulligans and a column for each hand:

- `keep` says whether that hand is kept.
- `bottom` says how many cards of each type go to the bottom.

During a game, deciding is just looking up the right place in the tables. Figure 3 shows the steps, with the three hands of the example.

![The mulligan as a loop: shuffle and look at seven cards, ask whether the ones that are left meet the rule, and keep the hand or try again. Below, the three hands of game 311](figures/manual-03-mulligan.png)

*Figure 3. The mulligan, and the three hands of game 311.*

1. **Shuffle and look** at the first seven cards.
2. **Would the cards that are left meet the rule?** The question is not about the seven cards, but about the ones that stay after paying for the mulligans. If the answer is no, there is another mulligan. The last hand is kept, whatever it has.
3. **Keep the hand, and put cards back.** The cards that the rule asks for are the last ones to go. The rest go in this order: Others, ramp pieces, draw spells, Bombs and lands.

In game 311, the first two hands have four lands and no ramp piece, so the answer is no. The third one has three lands, a ramp piece, a draw spell and two Others. It is the second mulligan, so one card has to go, and Others go first. There are two, Avenger of Zendikar and Negate, and the simulator takes the first one that it finds: Avenger of Zendikar. It does not know that one is better than the other. To the simulator, both are Others.

Two things are decided card by card:

- **Tangled Florahedron** counts as a ramp piece if there is no other one, and as a land if there is. If the hand is not good enough that way, the simulator tries the other way.
- **If a land has to go**, it is the one that will be missed the least. The hand keeps both colours first, then the lands that make both of them, and then the ones that do not enter tapped.

After this, the next 40 cards of the library are shuffled, and the game can start. The cards on the bottom do not come back.

## 6. A game, and a look inside a turn

> **Where we are:** step 6 in Figure 1. **In:** the hand, the library, and nothing in play. **Out:** the game, played turn by turn. **Code:** `_play` in `lib/optimization.py`.

### 6.1 The life of a game

![The eight turns of a game in a row, with what each one is for and what game 311 did in it. Below, the numbers that are written down and when](figures/manual-04-life-of-a-game.png)

*Figure 4. The life of a game. In blue, what happens in game 311.*

Figure 4 shows the eight turns in a row. The first four are the plan from section 1, and under each turn is what game 311 did on it. The boxes below are the numbers that are written down, and the moment when each one is known. [Section 9](#9-what-is-written-down-about-each-game) goes through them.

Two design decisions matter for understanding the results:

- **A late plan goes on.** If the third land does not come, the commander is cast later, and so is the Bomb. What is written down is *on which turn* each thing happened. So the same games also say how often the plan is done by turn 5.
- **The game does not end with the plan.** From turn 5 to turn 8, the player keeps casting Bombs and Others. This reveals the decks that reach their Bomb and then run out of cards, or of mana for the second one.

### 6.2 A turn

Every turn follows Figure 5, from the top left corner.

**The start of the turn.** What entered *tapped* on the last turn, and so gave no mana, can now be used. The player draws the card for the turn. A few draw spells give their card one turn later, and it would also come now. Then the free draw spells are cast, and a land is played. Section 7 explains how the land is chosen.

**The spells.** While there is mana left, the player goes down the same list of questions:

1. Is the commander still to be cast, and can it be paid for?
2. If it is in play, is there a Bomb that can be paid for? If there are several, the most expensive one goes first.
3. Is there a ramp piece? And, from turn 5 on, is there an Other?
4. Is there a one-mana draw spell?

At the first *yes*, that spell is cast and paid for, and the questions start again from the top. When all the answers are *no*, or there is no mana left, the turn is over. The order comes from the plan: first the plan itself, then what helps on the next turn, and then a draw spell with the mana that is left.

![The steps of a turn: untap, draw, free draw spells and land. Then a loop of questions about which spell to cast, until there is no mana or nothing to cast](figures/manual-05-a-turn.png)

*Figure 5. Inside a turn. The questions are always asked in the same order.*

**An example: turn 5 of game 311.** The player has four mana, draws Rampant Growth, and has no land to play. The commander is already in play. The two Bombs in hand, Sicarian Infiltrator and Nissa, cost five, so they have to wait. The next answer is yes: Rampant Growth is a ramp piece. It costs two mana, and it puts an Island into play, tapped. The questions start again with two mana left. There is still no Bomb for two mana, but Negate, an Other, costs exactly two. It is cast, there is no mana left, and the turn is over.

The list has four exceptions, which come from how a careful player would play:

- **Ramp or an Other?** The ramp piece goes first only while the next turn would have less than five mana, which is what most Bombs cost. In the example, after Rampant Growth there will be five. That is why Negate is cast instead of Tangled Florahedron.
- **More than five mana left.** If the commander came on an earlier turn, a draw spell is cast before ramp and Others, because it may find a Bomb that can still be paid for.
- **Gitaxian Probe on turn 1.** If the land of turn 1 pays for another draw spell, that one is cast, and Probe waits for turn 2, because it is free. Casting Probe first would be slightly better, because the other spell would then choose with one more card in hand. It hardly matters: the two come together in about one of every hundred games.
- **Tangled Florahedron on turn 1.** It is the land of the turn if there is no other land. It is also the land if there is another ramp piece in hand, unless there are four or more lands and a draw spell to cast.

If a draw spell finds a land and none has been played that turn, the land is played too.

## 7. The land and its mana

> **Where we are:** step 7 in Figure 1. **In:** the hand, and what is in play. **Out:** one more land in play, and the mana of the turn. **Code:** `best_land`, `look_ahead`, `enters_tapped` and `pay`, in `lib/mana.py`.

### 7.1 Which land to play

With several lands in hand, it matters which one is played: one makes green mana, another makes blue, another enters tapped. The simulator tries them all. For each one, it imagines this turn and the next two with the cards in hand, and adds up the value of everything that could be cast:

| What could be cast | Value |
| --- | ---: |
| The commander | 10 |
| The first Bomb of a turn | 10 |
| The first ramp piece of a turn | 3 |
| Each other Bomb or ramp piece of that turn | 1 |
| A draw spell | 0.3 |

What happens on the next turn is worth half, and what happens on the turn after that, a quarter, because things may change before then. The land with the highest total is played.

Figure 6 shows turn 1 of game 311, with one row for each land in hand. All three rows can cast a ramp piece on turn 2, which adds 0.5 × 3 = 1.5, and the commander on turn 3, which adds 0.25 × 10 = 2.5. The difference is in the first column. Ponder needs blue mana, so only the Island pays for it, and that adds 0.3. The Island wins with 0.3 + 1.5 + 2.5 = **4.30**.

The last row has 0.07 more than the second one. It is a small bonus: 0.05 for a land that enters tapped and 0.02 for one that makes both colours. It never changes what can be cast. It only decides between lands that allow the same plays, because a tapped land is best played when its mana is not needed.

![The three lands that could be played on turn 1 of game 311, with what each one would allow in three turns, and the value of each land](figures/manual-06-which-land.png)

*Figure 6. Choosing the first land of game 311.*

On turn 2 the choice is clearer. A Forest pays for Fertile Ground right away, and leaves the commander for turn 3 and a Bomb for turn 4: 3 + 5 + 2.5 = 10.50. Dreamroot Cascade would enter tapped, and gets 4.07.

The simulated player does not cheat. It only counts on the cards in its hand. If it has no land for one of the next turns, it assumes that one will come, but one that makes no coloured mana.

### 7.2 Lands that enter tapped

A land that enters tapped gives no mana until the next turn. In today's deck there are three that always do, and five that depend on something:

| Lands | How they enter |
| --- | --- |
| Littjara Mirrorlake, Mosswort Bridge, Myriad Landscape | Always tapped |
| Dreamroot Cascade | Untapped with two or more other lands in play |
| Hinterland Harbor | Untapped with a Forest or an Island in play |
| Vineglimmer Snarl | Untapped with a Forest or an Island in hand, to show it |
| Rejuvenating Springs | Untapped with two or more opponents. The simulator assumes a table of four players, so always |
| Breeding Pool | Untapped if the player pays 2 life. The simulator always pays |
| The other 27 | Always untapped |

That is why Dreamroot Cascade waits until turn 3 in game 311. With two other lands in play it enters untapped, and its mana helps to pay for the commander.

### 7.3 Paying with colours

A spell asks for an amount of mana, and for some of it in a colour. The *sources* of mana, which are the lands and most of the ramp pieces, come in three kinds: the ones that make one colour, the ones that can make either of the two, and the ones that make colourless mana. The function `pay` spends them in the order that leaves the most options for the next spell.

![Paying for Nissa with six sources, in three steps, and a second spell that the same six sources cannot pay for](figures/manual-07-paying.png)

*Figure 7. How Nissa is paid for on turn 7 of game 311, and a Bomb that the same mana could not pay for.*

In Figure 7 there are six sources, and Nissa costs three mana of any kind and two green:

1. **The coloured mana comes first, from the sources of one colour.** The Forest pays for one of the two green mana.
2. **What is missing comes from the sources of both colours.** Dreamroot Cascade pays for the other green.
3. **The rest can be paid with anything**, so the most limited sources go first: the colourless ones, then the ones that make one colour, and at the end the ones that make both. The three Islands pay for it.

Fertile Ground is left, and it could still pay for a spell of either colour.

In the third step, it is sometimes not clear which source should pay. If a Forest and two Islands are left and one of them has to go, the best one depends on the next spell. So the simulator does not decide yet: it only writes down that there may be one green source left, or none. Thanks to this, **a spell is rejected only if there is no way at all to pay for it.** The box at the bottom of Figure 7 has an example. Invoke the Ancients costs five mana, and there are six sources. But it needs four green, and only three of the sources can make it.

### 7.4 Lands with rules of their own

Some lands do more than give one mana of their colours, and the simulator follows what they say. Flooded Grove turns one coloured mana into two, in any combination of green and blue. Yavimaya, Cradle of Growth makes every land a Forest too. Fountainport and Myriad Landscape make colourless mana. The lands' other abilities, such as making tokens or looking for more lands, are not used.

Exotic Orchard makes the colours that the opponents' lands can make, and nobody knows them before the game. The simulator assumes that each colour is in half of the decks. With three opponents, that gives each colour in 7 of every 8 games. It is decided by chance before turn 1, for each game.

## 8. The spells

> **Where we are:** step 8 in Figure 1. **In:** the hand, and the mana of the turn. **Out:** the spells that are cast, and what they change. **Code:** `_next_play` in `lib/optimization.py`, `choose_ramp` and `cast_ramp` in `lib/mana.py`, and `cast_spell` in `lib/draw.py`.

Section 6 explained the order in which the spells are cast. This section explains what each type does.

### 8.1 Ramp pieces

The ramp pieces of this deck give mana in five ways:

| Way | What it does | Cards |
| --- | --- | --- |
| Source | Stays in play and gives one more mana, from the next turn on. Sol Ring gives two, and on the same turn | Fertile Ground, Fanatic of Rhonas, Ilysian Caryatid, Twitching Doll, Tangled Florahedron, Sol Ring |
| Search | Puts a land from the library into play, and the library is shuffled | Rampant Growth, Farseek, Nature's Lore, Three Visits, Sakura-Tribe Elder |
| From hand | Draws a card, and one more land can be played from the hand | Explore, Growth Spiral |
| Landfall | Gives one mana each time a land enters | Lotus Cobra |
| Top four | Looks at four cards. A land goes into play, tapped. If there is none, a Bomb or the first card goes to the hand | Planar Genesis |

If there are several in hand, the one that gives the most mana goes first. Explore and Growth Spiral go after the others, because they give no mana without another land in hand, and Tangled Florahedron goes last. Between equal ones, the simulator looks ahead in the same way as in [section 7](#7-the-land-and-its-mana), and casts the one that lets the rest of the hand do the most.

A card that looks for a land chooses it in the same way, among all the ones in the library that its text allows. On turn 5 of game 311, Rampant Growth can bring in an Island or a Forest. Both are worth the same, 10.55, so the first one is taken.

### 8.2 The commander and the Bombs

The commander is cast as soon as its four mana are available, with one green and one blue. From that moment on, Bombs can be cast, even on the same turn. The simulator never casts a Bomb before the commander, because without it the Bomb makes half as many tokens.

The first Bomb completes the plan, on whatever turn it comes. What the Bomb does after that is not simulated. To the simulator, it is a cost to pay and one card fewer in hand.

### 8.3 The Others

From turn 5 on, with the commander in play, the mana that is left goes to Others, the most expensive one first. The simulator does not know what they do, and it casts a counterspell as if there were always something to counter. This only shows whether the deck uses its mana, and how fast its hand runs out. Before turn 5, Others stay in hand and count as useful cards.

### 8.4 The draw spells

Draw spells are the only cards that need a real decision when they are cast. There are five in the deck:

| Card | What it does |
| --- | --- |
| Ponder | Looks at three cards, and puts them back in any order or shuffles. Then draws one |
| Preordain | Looks at two cards, and leaves each one on top or puts it on the bottom. Then draws one |
| Opt | The same, with one card |
| Brainstorm | Draws three cards, and puts back two from the hand |
| Gitaxian Probe | Draws a card, for no mana |

The player takes the option with **the best chance of casting a Bomb by turn 4**. The function `chance` calculates it, going through every card that may come next. To make this possible, it uses a simplified game: all the lands enter untapped, and the only thing that matters about colours is having one source of each. A Bomb that comes one turn late counts too, but only 0.3 instead of 1. If two options are equal, the one that is more likely to leave three useful cards in hand is taken.

![Ponder shows three cards in game 311. Putting them back is worth 1.000, and shuffling them away 0.907. Below, what the player expects to do on each turn if they stay](figures/manual-08-ponder.png)

*Figure 8. The choice with Ponder on turn 1 of game 311.*

In game 311, Ponder shows Nissa, Fertile Ground and Sylvan Offering (Figure 8). If they stay on top, all three come on turns 1 to 3. The rest of the hand is known, so the player can already see the whole plan: Fertile Ground on turn 2, the commander on turn 3 and Sylvan Offering on turn 4. The chance is 1, in any of the six orders.

If they are shuffled away, the plan is still possible, with Tangled Florahedron as the ramp piece and Sicarian Infiltrator as the Bomb. But this Bomb costs five mana, so one more land or ramp piece would have to come. The plan would be done by turn 4 with a chance of 0.876, and one turn later with a chance of 0.102. That is worth 0.876 + 0.3 × 0.102 = 0.907. So the cards stay as they were, and Ponder draws the first one: Nissa. The rest of the game goes as the player expected.

There are three more details:

- **With several draw spells in hand**, the one that helps the most on turn 1 goes first. In this deck the order is Ponder, Preordain, Opt and Brainstorm, and it comes from a test ([test_draw_ranking](../tests/test_draw_ranking/README.md)).
- **What is known about the library is lost when it is shuffled.** If a ramp piece looks for a land, the cards that a draw spell had left on top are no longer there.
- **Other draw cards can be tried.** The simulator knows the text of 23 more cards that cost zero or one mana and are not in the deck.

## 9. What is written down about each game

> **Where we are:** step 9 in Figure 1. **In:** the game, while it is played. **Out:** a row of 16 numbers. **Code:** the part of `_play` called `Records`, in `lib/optimization.py`.

When a game ends, its cards are forgotten. What is left is a row of 16 numbers, which were written down at the moments that Figure 4 shows. This is the row of game 311:

| Number | Game 311 | What it says |
| --- | ---: | --- |
| `HAND` | 6 | Cards in the hand that is kept |
| `MULLIGANS` | 2 | Mulligans taken |
| `KEPT` | 76 | Which of the 330 kinds of hand it was: two Others, three lands, a ramp piece and a draw spell |
| `DRAW_SEEN` | 1 | Draw spells in hand on turn 1 |
| `DRAW_TURN` | 1 | Turn of the first draw spell that is cast |
| `COMMANDER` | 3 | Turn of the commander |
| `DONE` | **4** | Turn of the first Bomb, which completes the plan |
| `LANDS4` | 0 | Lands left in hand at the end of turn 4 |
| `RAMP4` | 1 | Ramp pieces left in hand at that moment: Tangled Florahedron |
| `USEFUL4` | **4** | Useful cards at that moment: Negate, Sicarian Infiltrator, Nissa and Three Steps Ahead |
| `BOMBS4` | 2 | How many of those are Bombs |
| `ANSWERS4` | 2 | How many of those are cheap answers: protection or removal for three mana or less |
| `BOMBS6` | 2 | Bombs cast by turn 6: Sylvan Offering and Sicarian Infiltrator |
| `MANA58` | 17 | Mana spent on Bombs and Others on turns 5 to 8: 2 + 5 + 5 + 5 |
| `IDLE58` | 0 | How many of those four turns had no Bomb and no Other |
| `USEFUL8` | 2 | Useful cards at the end of turn 8: Three Steps Ahead and Mana Leak |

If something never happens, its turn is 99. The two numbers in bold decide whether the game is a success. `DONE` is 4, so the plan was done in time. `USEFUL4` is 4, which is three or more, so it was also done with cards left.

## 10. From one game to a million

> **Where we are:** step 10 in Figure 1. **In:** the deck, the mulligan rule, the seed and how many games to play. **Out:** a table with one row for each game. **Code:** `simulate` and `_simulate`, in `lib/optimization.py`.

One game says very little. Game 311 went well. Game 0 of the same seed keeps a hand with the same types of cards, but it does not cast its first Bomb until turn 7. So steps 4 to 9 are repeated a million times. The upper half of Figure 9 shows how.

**The work is shared.** A processor can do several things at once. Each of them is called a *thread*, and the computer used for this project has 16. The million games are split into 245 blocks of 4,096, the last one smaller, and each thread plays about 15 blocks. The threads do not have to talk to each other, because no game depends on another one.

![A million games in 245 blocks shared among 16 threads. Below, how the random numbers of game 311 come from the seed and from its number, with separate ones for each hand, the library and the opponents](figures/manual-09-random-numbers.png)

*Figure 9. How the games are shared, and where the random numbers of each one come from.*

**Each game has its own luck.** The random numbers of a game come from the seed and from its number, not from the game before. The lower half of Figure 9 follows game 311. Its number gives a separate series of random numbers for each hand of the mulligan and for the opponents' colours and lands. The library continues with the series of the hand that is kept. This has three good consequences:

- The result is the same with one thread or with 16, and in whatever order the games are played.
- In game 311, another deck sees the same shuffle. If a Forest has taken the place of Combine Chrysalis, all the other cards come in the same order, and the Forest comes when Combine Chrysalis would have come.
- A rule that takes one more mulligan does not move the cards of the other hands.

The first one lets anybody repeat the results. The other two make it possible to compare decks and rules, which is what section 11 is about.

In the code, `games = simulate(deck, keep)` gives the table of a million games with the seed 2026. `games[311]` is the row in section 9.

## 11. From rows to percentages

> **Where we are:** step 11 in Figure 1, the last one. **In:** the table with a row for each game. **Out:** the percentages, and how sure they are. **Code:** `METRICS` and `summary`, in `lib/optimization.py`.

### 11.1 Counting

The percentages come from counting rows. In the million games of today's deck there are 631,042 rows with `DONE` at 4 or less. So plan success is **63.1%**. In 454,876 of them, `USEFUL4` is also 3 or more, so success with cards left is **45.5%**. The function `summary` calculates these two percentages and 13 more, all in the same way. [Appendix B](#appendix-b-the-percentages) has the list.

### 11.2 How sure is a percentage?

Another million games, with another seed, would not give exactly 631,042 successes. Luck still plays a part, although a smaller one the more games there are. The left side of Figure 10 shows this.

![On the left, plan success as more games are played, from 100 to a million, with its margin getting narrower. On the right, twenty measurements of the same card swap, which are close together if both decks see the same shuffles and spread out if they do not](figures/manual-10-how-sure.png)

*Figure 10. More games give a smaller margin (left), and the same shuffles give a much better comparison (right).*

The **margin** says how far the true value may be. With *p* as the percentage and *N* as the number of games, it is 1.96 × √(*p* × (100 − *p*) / *N*). In 95 of every 100 cases, the true value is within that margin.

| Games | Plan success | Margin |
| ---: | ---: | ---: |
| 100 | 59.0 | ± 9.6 |
| 1,000 | 61.6 | ± 3.0 |
| 10,000 | 62.7 | ± 0.9 |
| 100,000 | 63.0 | ± 0.3 |
| 1,000,000 | 63.1 | ± 0.1 |

Halving the margin takes four times as many games. That is why a million is a good number: with fewer games, the effect of one card would be lost in the noise, and more games would hardly add anything.

### 11.3 Is one deck better than another?

This is the question that matters, and there is a better way to answer it than comparing two percentages. For example, what does a Forest add in place of Combine Chrysalis? Both decks play the same million games, with the same shuffles, and the games are compared one by one:

| In the same game... | Games |
| --- | ---: |
| The plan works with both decks | 625,220 |
| It works with neither of them | 345,026 |
| It works only with the Forest | 23,932 |
| It works only with Combine Chrysalis | 5,822 |

In 97% of the games the change makes no difference: a hand that was good is still good. Only the other 3% count, and the gain is (23,932 − 5,822) / 1,000,000 = **1.81 points**. Its margin is only ± 0.03, four times smaller than if each deck had its own shuffles.

The right side of Figure 10 shows what this means. The same change was measured 20 times, with 100,000 games each time. If both decks see the same shuffles, all the results are between 1.7 and 1.9 points. If each deck has its own shuffles, they go from 1.1 to 2.1. The technical name of this idea is *common random numbers*.

Two things make this possible: each game has its own luck (section 10), and the new card takes the place of the old one in the list (section 3).

The margin is only about the luck of the games. It does not say whether the simulator plays as a person would, or whether something important is missing. Section 15 is about the first question, and section 17 about the second one.

This is the end of the journey in Figure 1: from a decklist, through a million games like number 311, to a percentage that can be trusted and compared. The next sections are about everything around it.

## 12. The exact calculation

If a deck is simple enough, luck is not needed at all. Suppose that only the type of each card counts: a land is any land, and all the Bombs are the same. Then the chance of every possible game can be calculated, and the result has no margin. This second calculator is in `lib/optimization.py` too, in the class `Exact`.

**How it goes through all the games.** On each turn, the card that is drawn can only be one of five types, and the chance of each one is known: the cards of that type that are left, divided by all the cards that are left. The function `plan_outcomes` follows all the branches, turn by turn, and adds up the chances of the ones that complete the plan. It does this for each of the 330 hands, and for each way of putting cards back.

**How it finds the best mulligan.** Once it is known what each hand is worth, the best rule can be calculated by starting from the end. This is called *backward induction*:

1. The last hand has to be kept, so what it is worth on average is known.
2. On the mulligan before it, each hand is compared with that average. If it is worth more, it is better to keep it. If not, it is better to try again. This gives a new average, which is higher.
3. The same is done with the mulligan before that one, and so on, back to the first hand.

**An example.** The simplified version of today's deck has 36 lands, 15 ramp pieces, 17 Bombs, 5 draw spells and 26 Others. (Here Tangled Florahedron counts as a land and as a ramp piece, so there is one fewer Other.) The first hand of game 311 had four lands and three Others. If it is kept, the plan works in 14.8% of the games. If it is sent back, and the best choices are made from then on, it works in 63.3%. So the mulligan is right. The third hand is worth 56.5%, and one more mulligan is worth only 47.9%, so it is kept. The best rule and today's rule agree on these three hands.

**What it is for.** It compares thousands of decks and rules without noise, and it finds the best mulligan rule for each one. That is how Test 7 started ([Tests and results](test-results.md)). It also checks the simulator: for this simplified deck, the exact plan success is 60.90%, and a million games give 60.84%, which is within the margin.

**What it cannot do.** It does not know costs, colours or texts, and it stops at turn 4. With 99 different cards there would be too many branches. For that, the games have to be played.

## 13. Speed, and what is kept on the disk

Python, the project's language, is comfortable to write but slow to run. A library called **Numba** solves this: before the simulator's functions are used, it translates them into the language of the processor. This is called *compiling*. It takes about 19 seconds, and after that, a million games take 0.8 seconds.

### 13.1 What makes a game fast

- **Everything in play is stored in three whole numbers** (`Board`, in `lib/mana.py`). A few of their digits are the lands that make green, others the ones that make blue, others the ones that entered tapped, and so on. So imagining a land in play is just an addition. This matters because choosing a land means trying many boards on every turn.
- **Nothing is calculated twice.** For each draw spell, `chance` evaluates hundreds of situations, and most of them come up again in other games. Their values are kept in a table (`Notes`, in `lib/draw.py`).
- **No memory is reserved during a game.** Reserving it would take longer than the calculations. Everything that runs inside a game is compiled with `in_game`, from `lib/compiled.py`, and Numba refuses to compile a function that reserves memory.
- **All the threads of the processor work at the same time** (section 10).

The simulator has worked this way since 27 December 2026. The games are the same as before, one by one, and these are the times on a computer with 16 threads (a Ryzen 7 3800X), from [test_run_time](../tests/test_run_time/README.md):

| | Before | Now |
| --- | ---: | ---: |
| A million games | 3.1 s | **0.8 s** |
| Starting a program | 24 s | **0.9 s** |
| Starting it after a change in the code | 24 s | 19 s |
| Test 7's notebook | 44 min | 14 min |
| The same notebook, the second time | 44 min | 4.4 min |

### 13.2 What is kept on the disk

Two things are useful for the next program: the compiled code and the percentages. Both are kept in the folder `~/.cache/an-simulator`, outside the project. `lib/compiled.py` takes care of this.

![Two decisions. When a program starts, the compiled code is loaded if this version of the code is on the disk. When a percentage is asked for, it is read if those games have been played before](figures/manual-11-kept-on-disk.png)

*Figure 11. What is kept on the disk, and when it is used.*

**When a program starts** (left side of Figure 11), the function `find_folder` makes a name from the files in `lib/`, the versions of the libraries and the kind of processor. If there is a folder with that name, the compiled code is already there, and it is loaded in about a second. If there is not, the code is compiled and kept. So changed code can never run the old version: its name is different.

**When a percentage is asked for** (right side), something similar happens with the games. Their name comes from the deck, the mulligan rule, the seed and how many games there are. If `summary` finds that name on the disk, it reads the percentages, and no game is played. If it does not, the games are played, and their percentages are kept. This is why `simulate` does not play the games right away: it waits until something needs them.

The folder can be deleted at any time, and the simulator makes it again. Anything that no program has used for 30 days is deleted automatically. The environment variable `AN_SIMULATOR_CACHE` changes its place.

## 14. The first simulator

Before today's simulator there was a simpler one, `lib/simulation.py`. It is still in the project, because Tests 1 to 6 use it, and so does most of the notebook `main-simulator.ipynb`. To read those tests well, it is important to know what it counts, and what it does not.

The first simulator does not know what mana is. It counts cards of each type, and goes through the plan asking whether the next card is there. Is there a land on turn 1? A land and a ramp piece on turn 2? A land on turn 3? A land and a Bomb on turn 4? At the first *no*, the game is a failure and ends. Figure 12 shows what this means for the cards in game 311.

Until turn 3, both do the same. On turn 4, there is no land in hand. For the first simulator, a step of the plan is missing, so the game is a failure. Today's simulator looks at the mana: the player has four, and Sylvan Offering costs four. The plan is complete.

![The same cards in the same order. In the first simulator, game 311 fails on turn 4 because there is no land in hand. In today's simulator, the same turn has four mana and casts Sylvan Offering](figures/manual-12-first-simulator.png)

*Figure 12. Game 311 in the two simulators.*

| | The first simulator | Today's simulator |
| --- | --- | --- |
| What it knows about a card | Its type | Its type, cost, colours and text |
| What pays for the spells | One land each turn, and one ramp piece | The mana of what is in play |
| When a step of the plan is missing | The game is a failure, and ends | The plan goes on, one turn later |
| Turns | 4 | 8 |
| Draw spells | They draw a card. Opt and Preordain look at the next ones first | They follow their text |
| Random numbers | A series for each block of games | A series for each game |

So the two **give different percentages for the same deck, and these must not be compared**. For the simplified version of today's deck the first one says 60.9%, and today's simulator says 63.1% for the real one. The numbers are close by chance: some Bombs cost less than five mana, which helps, and the colours and the lands that enter tapped do the opposite. [Tests and results](test-results.md) says which simulator each test used.

The first simulator also has something that today's does not: for each failure, it says on which turn and with which card the plan broke. `print_simulation_report`, in `lib/analysis.py`, prints it.

Test 6 needed cards that look at the library in other ways, and the colour of the mana on turn 1. So it has its own version of the first simulator, in `lib/scry_study.py`.

## 15. How it is checked

A simulator with an error also gives percentages, and they look as good as the right ones. So the project has programs that look for errors. The most important ones do not trust the simulator: they are written separately, with their own way of reading the cards and of making decisions, and then the two are compared.

All these programs run in a minute or two, with the environment active: for example, `python tests/test_color_sources/check.py`. It is a good idea to run them after a change in `lib/`.

A check that never finds anything may be a bad check. So some rules were broken on purpose, one at a time, to see whether `test_color_sources/check.py` would notice. With a tapped land that gives its mana right away, it finds 174 illegal plays in 200 games. With a Dreamroot Cascade that asks for one land instead of two, it finds 5. With a commander that needs no blue mana, it finds 3.

This is the whole list:

| Question | How it is checked | Result |
| --- | --- | --- |
| Does every play follow the rules of Magic? | `tests/test_color_sources/check.py` repeats 4,500 games with its own table of cards, and looks at every land and every payment | No illegal play, and no spell left in hand that could be paid for |
| Is it right about what can be paid for? | The same program tries more than a million payments against every way of using the sources | It agrees in all of them |
| Do the draw spells do what their text says, and is the choice the best one? | `tests/test_one_mana_draw/check.py` looks at every draw spell in about 100,000 games, and values each option in another way | No wrong text, and no wrong choice |
| And the other draw cards that can be tried? | `tests/test_draw_ranking/check.py` does the same with 28 cards | No wrong text, and no wrong choice |
| Does another simulator give the same percentages? | `tests/test_one_mana_draw/independent.py` plays the plan with a program written separately, without colours | 71.2% and 71.1%, the same within the margin |
| Does it agree with the exact calculation? | Both calculate the same simplified deck (section 12) | 60.84% and 60.90%, within the margin |
| Are the games still the same after a change that should not affect them? | `tests/test_run_time/run.py` compares 1,080,000 games of 18 decks with the ones that are stored | All of them are the same |
| Is an old result ever used after a change? | `tests/test_run_time/check.py` changes a rule in each file, and the cost of a card | The percentages are always the new ones |
| Is the example of this manual a real game? | `manuals/figures/example_game.py` compares its game with the one that the fast simulator plays | The same row |

## 16. How to use it

### 16.1 Preparing the environment

The project needs Python and a few libraries. With conda, they are installed once, from the main folder of the repository:

```bash
conda env create -f environment.yml
conda activate AN-simulator
```

All the commands in this manual are run with that environment active, and from the main folder of the repository.

### 16.2 The percentages of a deck

These lines play a million games with today's deck, and take less than a second. The first time, they take 19 more, to compile the simulator:

```python
from lib.optimization import real_deck, rule_policy, simulate, summary

deck = real_deck(real_costs=True)              # today's deck, with its costs, colours and texts
keep = rule_policy({"L": 2, "R": 1}, 5)        # 2+ lands and 1+ ramp, up to 5 mulligans
games = simulate(deck, keep)                   # a million games, with the seed 2026

print(summary(games, ("T4", "T4g3")))          # {'T4': 63.1042, 'T4g3': 45.4876}
print(games[311])                              # the row of game 311
```

`T4` is plan success, and `T4g3` is success with cards left. `summary(games)` on its own gives all the percentages in [appendix B](#appendix-b-the-percentages).

### 16.3 Changing cards

`real_deck` takes the cards that leave the deck and the ones that come in, always in equal numbers. The new ones can be real cards, given by name, or generic ones, given by type:

```python
real_deck(["Mosswort Bridge"], ["Waterlogged Grove"], real_costs=True)    # one land for another
real_deck(["Combine Chrysalis"], "L", real_costs=True)                    # a basic land for an Other
real_deck(["Negate"], [("B", 4, "G")], real_costs=True)                   # any green 4-mana Bomb
```

A real card that is not in the deck has to be in `data/candidates.txt` first. After adding a line there, or after a change in `data/decklist.txt`, this command reads the cards again:

```bash
python -m lib.cards
```

It asks Scryfall only for the new cards, and prints how it has understood each land. This is worth reading.

### 16.4 Comparing two decks

As section 11 explains, the best way is to compare them game by game:

```python
import numpy as np
from lib.optimization import DONE

new = real_deck(["Combine Chrysalis"], "L", real_costs=True)
before, after = (np.asarray(simulate(d, keep))[:, DONE] <= 4 for d in (deck, new))
change = 100.0 * (after.astype(int) - before)
margin = 1.96 * change.std() / np.sqrt(len(change))
print(f"{change.mean():+.2f} points, with a margin of {margin:.2f}")
# +1.81 points, with a margin of 0.03
```

### 16.5 Another mulligan rule

A rule can ask for different things depending on how many mulligans there have been. This one has four levels: seven cards twice, then six, then five, and then any hand:

```python
from lib.optimization import B, D, L, O, R

seven = [{"L": 2, "R": 1, "B": 1}, {"L": 3, "Lmax": 4, "R": 1, "Rmax": 1}]    # one of the two
six = [{"L": 2, "R": 1}, {"L": 3, "B": 1}]
five = [{"L": 2}, {"L": 1, "R": 1}]
rule = rule_policy((seven, seven, six, five, {}), n_mulligans=4,
                   priority=(R, L, O, D, B),                   # what goes to the bottom first
                   hold={"L": 3, "R": 1, "B": 1})              # what stays in hand, if it can

print(summary(simulate(deck, rule), ("T4", "T4g3")))           # {'T4': 64.2881, 'T4g3': 49.0804}
```

`Lmax` and `Rmax` are the most lands and ramp pieces that a hand can have, and a list means "this or that". This is the rule that Test 7 recommends.

### 16.6 Changing a rule of the simulator

| What you want to change | Where to look |
| --- | --- |
| How much mana a Bomb needs | `BOMB_MANA`, in `lib/optimization.py` |
| How a text is understood | `ENTERS`, `DRAW_TEXTS`, `land_mana` and `ramp_mana`, in `lib/cards.py`. Then `python -m lib.cards` |
| What each thing is worth when a land is chosen | The constants at the start of `lib/mana.py` |
| What a draw spell does | `lib/draw.py` |
| The order of the spells in a turn | `_play` and `_next_play`, in `lib/optimization.py` |
| How many turns are played | `HORIZON`, in `lib/optimization.py` |
| What is written down, or how it becomes a percentage | The names of the columns, `_play` and `METRICS`, in `lib/optimization.py` |

After a change in a file in `lib/`, nothing else is needed. The next program compiles the new code and plays the games again. The rules in `lib/mana.py` and `lib/draw.py` cannot be changed from another program, with something like `mana.COMMANDER_MANA = 3`. The compiled code would not see the change, so `simulate` stops with an error.

Then it is time for the checks in [section 15](#15-how-it-is-checked). If the change was meant to change the games, `python tests/test_run_time/run.py save` stores the new ones as the reference.

### 16.7 The notebooks and the tests

`main-simulator.ipynb` is an introduction to the first simulator, and its last cell uses today's. It is opened with `jupyter lab`. The notebooks `test1` to `test7` and the folders in `tests/` are the studies of the deck. Each folder has a `run.py`, which repeats the study, and a `README.md` with its results. [Tests and results](test-results.md) puts them all in order.

## 17. What it leaves out

A simulator is useful because it is simpler than the real thing. These are its simplifications, and what they mean for the results:

- **There are no opponents.** Nobody counters a Bomb, destroys the commander, attacks or blocks. The percentages say how often the deck gets into position alone at the table. In a real game, it will be less often.
- **No card is worth more than another of its type.** To the simulator, two Bombs with the same cost are the same, even if one of them wins games and the other does not. It cannot say which Bomb is better, or what an answer or a protection spell is worth. That is why no test takes out Others only because a percentage says so.
- **Only mana and card draw are simulated.** The tokens are not counted. A Bomb that also draws cards or makes mana is only a Bomb. Draw spells that cost two mana or more are Others.
- **The player follows fixed rules.** It plays the plan as fast as it can. It never keeps mana for an answer, and it does not change its plan if the hand suggests another one.
- **The cards on the bottom do not come back.** The ones that go there in the mulligan are out of the game, even if the library is shuffled later. It hardly matters, because they are one to four cards out of 99.
- **The table is always the same.** There are four players, and each colour is in half of the decks. Life is never a problem, so Breeding Pool always enters untapped, and part of Nissa's cost is paid with life.

For all these reasons, the simulator is good at comparing, not at predicting. If a change adds two points, the deck completes its plan more often with it. How many games it will win is another question, which only real games can answer.

## Appendix A. Glossary

- **Answer.** A card that protects something, or removes an opponent's card. A *cheap* one costs three mana or less.
- **Block.** A group of 4,096 games that one thread plays.
- **Bomb.** One of the deck's main threats. The plan needs one by turn 4.
- **Chance.** How likely something is, from 0 to 1.
- **Commander.** The card that leads the deck, *Adrix and Nev, Twincasters*. It is always available.
- **Compile.** To translate a program into the language of the processor, so that it runs fast.
- **Draw spell.** A card that costs one mana or none and finds other cards. The ones that cost more count as Others.
- **Exact calculation.** The project's second calculator. It goes through all the possible games of a simplified deck.
- **First simulator.** The one in `lib/simulation.py`, which counts cards, not mana.
- **Library.** The pile of cards that the player draws from.
- **Margin.** How far the true value may be from a percentage, because of the luck of the games.
- **Monte Carlo.** Estimating how likely something is by trying it at random many times.
- **Mulligan.** Sending the opening hand back and taking another one, with one card fewer from the second time on. The *mulligan rule* says when to do it.
- **Numba.** The library that compiles the simulator.
- **Other.** A card that is not a Land, a Ramp piece, a Bomb or a Draw spell.
- **Plan.** The commander on turn 3 and a Bomb on turn 4.
- **Plan success.** The percentage of games in which the commander is in play and a Bomb has been cast by the end of turn 4.
- **Point.** The unit of the difference between two percentages: from 63% to 65% is two points.
- **Ramp piece.** A card that gives extra mana, on top of the lands.
- **Row.** The 16 numbers that a game leaves.
- **Seed.** The number that fixes the luck of the games.
- **Simplified deck.** A deck that is only a number of cards of each type.
- **Source.** Something in play that makes mana.
- **Success with cards left.** Plan success with three or more useful cards in hand at the end of turn 4.
- **Tapped.** A card that is turned sideways, because its mana has been used or because it entered play that way. It gives no more mana until the next turn.
- **Thread.** Each of the things that a processor can do at the same time.
- **Token.** A creature, or something else, that is not a card, and that a card's effect puts into play.
- **Useful card.** A card that is neither a land nor a ramp piece.

## Appendix B. The percentages

This is everything that `summary` gives. The columns are the ones in [section 9](#9-what-is-written-down-about-each-game), and the values are the ones for today's deck in the example of section 16.2.

| Name | What it is | How it is counted | Today |
| --- | --- | --- | ---: |
| `T4` | **Plan success** | `DONE` ≤ 4 | 63.1% |
| `T4g3` | **Success with cards left** | and `USEFUL4` ≥ 3 | 45.5% |
| `T4g2`, `T4g4` | The same, with 2 or 4 useful cards | and `USEFUL4` ≥ 2, or ≥ 4 | 57.1%, 27.4% |
| `answer` | Plan success with a cheap answer in hand | and `ANSWERS4` ≥ 1 | 37.5% |
| `T5` | Plan done by turn 5 | `DONE` ≤ 5 | 82.3% |
| `B2` | Second Bomb cast by turn 6 | `BOMBS6` ≥ 2 | 58.8% |
| `C3` | Commander cast by turn 3 | `COMMANDER` ≤ 3 | 84.1% |
| `flood` | Three or more lands left in hand on turn 4 | `LANDS4` ≥ 3 | 4.2% |
| `spare` | One or more ramp pieces left in hand on turn 4 | `RAMP4` ≥ 1 | 42.2% |
| `hand` | Cards in the opening hand | mean of `HAND` | 6.6 |
| `mana58` | Mana spent on Bombs and Others, turns 5 to 8 | mean of `MANA58` | 17.6 |
| `idle` | How many of those turns had no Bomb and no Other | mean of `IDLE58` | 0.54 |
| `empty8` | No useful card left at the end of turn 8 | `USEFUL8` = 0 | 50.6% |
| `mulls` | Mulligans | mean of `MULLIGANS` | 0.87 |

## Appendix C. Files

| File | What it does | Section |
| --- | --- | :---: |
| `data/decklist.txt`, `data/deck_cards.json` | Today's deck, as a list and with the data of its cards | 3 |
| `data/candidates.txt`, `data/candidate_cards.json` | Cards outside the deck, to try them in it | 3, 16 |
| `lib/cards.py` | Reads the lists and the texts of the cards | 3 |
| `lib/optimization.py` | Today's simulator: the deck in numbers, the mulligan, the game, the percentages and the exact calculation | 3 to 12 |
| `lib/mana.py` | Lands, ramp pieces and payments, and the random numbers | 4, 7, 8 |
| `lib/draw.py` | Draw spells and shuffling | 4, 8 |
| `lib/compiled.py` | How the code is compiled, and what is kept on the disk | 13 |
| `lib/simulation.py` | The first simulator | 14 |
| `lib/analysis.py` | Reports, searches and plots for the first simulator | 14 |
| `lib/scry_study.py` | The version of the first simulator for Test 6 | 14 |
| `tests/test_run_time/` | How fast the simulator is, and whether its games are still the same | 13, 15 |
| `tests/*/check.py`, `tests/test_one_mana_draw/independent.py` | The programs that look for errors | 15 |
| `tests/test_mana_curve/goldfish.py`, `tests/test_landfall_ramp/late_game.py` | Two other models that some tests need. [Tests and results](test-results.md) explains them | |
| `main-simulator.ipynb`, `test1` to `test7` | The introduction and the main studies | 16 |
| `manuals/figures/` | The figures, and the programs that draw them | 2 |

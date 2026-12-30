# AN-simulator: Simulation Manual

> **Revision 1 of the deck.** This is a copy from 30 December 2026, and it does not change any more. The document in use is [manuals/simulation-manual.md](../../manuals/simulation-manual.md).

*How the simulator turns the decklist into the probability of completing the deck's plan. Updated on 27 December 2026.*

This manual explains the simulator in this repository: how it loads the decklist, how it plays a game, and how a million games become a percentage. It is written for Commander players with a technical background. The results are in another document, [Tests and results](test-results.md), and each of the two can be read without the other.

The manual follows the program in the order in which it runs. *What it measures* defines the plan and the two main metrics. *The simulation, step by step* shows the whole flow in one figure, and sections 1 to 9 explain its nine steps, always with the same game as the example. Section 10 explains how two decks are compared, and sections 11 to 16 cover the rest: the exact calculator, performance, the first simulator, validation, usage and limitations.

| | |
| --- | --- |
| **Overview** | [What it measures](#what-it-measures) · [The simulation, step by step](#the-simulation-step-by-step) |
| **Before the games** | [1. Load the deck](#1-load-the-deck) · [2. Encode the mulligan rule](#2-encode-the-mulligan-rule) |
| **One game** | [3. Shuffle](#3-shuffle) · [4. Keep the hand](#4-keep-the-hand) · [5. Start the turn](#5-start-the-turn) · [6. Play a land](#6-play-a-land) · [7. Cast spells](#7-cast-spells) · [8. Record the game](#8-record-the-game) |
| **After the games** | [9. Aggregate the games](#9-aggregate-the-games) · [10. Compare two decks](#10-compare-two-decks) |
| **The rest** | [11. The exact calculator](#11-the-exact-calculator) · [12. Performance and cache](#12-performance-and-cache) · [13. The first simulator](#13-the-first-simulator) · [14. Validation](#14-validation) · [15. Usage](#15-usage) · [16. Limitations](#16-limitations) |
| **Reference** | [A. Metrics](#appendix-a-metrics) · [B. Files](#appendix-b-files) |

## What it measures

The commander, *Adrix and Nev, Twincasters*, costs {2}{G}{U} and doubles the tokens that are created under its controller's control. The plan is to cast it on turn 3, and a card that makes many tokens on turn 4:

| Turn | What the plan needs |
| :---: | --- |
| 1 | A land, and a one-mana draw spell if there is one |
| 2 | A land and a ramp piece |
| 3 | A land and the **commander**, paid for with three lands and the ramp piece |
| 4 | A land and a **Bomb**, whose tokens the commander doubles |

Each card has one type, which says what it does for the plan:

| Type | Cards | What it is | Examples |
| --- | ---: | --- | --- |
| **Land** | 35 | The lands | Forest, Dreamroot Cascade |
| **Ramp** | 15 | Mana on top of the land drops | Fertile Ground, Rampant Growth |
| **Bomb** | 17 | The main threats. Most of them make tokens | Hornet Queen, Sylvan Offering |
| **Draw** | 5 | Card draw and selection for one mana or none | Ponder, Gitaxian Probe |
| **Other** | 27 | The rest: interaction, protection, and threats that are too slow for the plan | Negate, Craterhoof Behemoth |

A **useful card** is a Bomb, a Draw or an Other: a card that is still worth something in hand when there is enough mana. **Today's deck** is `data/decklist.txt` on 27 December 2026.

The two main metrics are:

- **Plan success** (`T4`). The commander is in play, and a Bomb has been cast by the end of turn 4.
- **Success with cards left** (`T4g3`). The same, with three or more useful cards still in hand at the end of turn 4. It penalises the decks that reach their first Bomb with nothing else to cast, such as those with too many lands.

Both are goldfish percentages. There are no opponents, so they measure how often the deck assembles its plan, not how often it wins ([section 16](#16-limitations)).

The simulator estimates them by Monte Carlo: it plays a million games and counts. There is no closed formula for the real deck, because each decision depends on the ones before it: whether to keep the hand, which land to play, what to leave on top with Ponder. For a simplified deck there is an exact calculation ([section 11](#11-the-exact-calculator)).

## The simulation, step by step

The program has nine steps, and the section with the same number explains each one.

**Before the games**

1. **Load the deck.** `real_deck()` turns the decklist into 99 card indices, and a table with the type, cost, colours and rules of each card.
2. **Encode the mulligan rule.** `rule_policy()` evaluates the rule for the 330 possible hands, and leaves the answers in two tables.

**One game**, repeated a million times

3. **Shuffle**, and look at seven cards. If the hand does not meet the rule, there is a mulligan, and this step is repeated.
4. **Keep the hand.** The cards that the mulligans cost go to the bottom, and the library is shuffled.
5. **Start the turn.** Untap, and draw a card.
6. **Play a land:** the one that allows the hand to do the most in this turn and the next two.
7. **Cast spells**, in a fixed order of priority, while one of them can be paid for. Then the next turn starts at step 5. After turn 8, the game ends.
8. **Record the game** as a row of 16 integers, such as the turn of the first Bomb.

**After the games**

9. **Aggregate the games.** Each metric is the average of a condition over the rows. Today's deck has a plan success of 63.1%, and 45.6% with cards left.

Steps 3 to 8 are the function `_simulate` in `lib/optimization.py`, which is compiled.

Figure 1 shows the nine steps in order, from top to bottom. The three blue loops are what repeats: new hands until one is kept, turns until the eighth, and games until the last one. The column on the right shows what each step does in the example game.

![Flowchart with nine steps from top to bottom: load the deck, encode the mulligan rule, shuffle, keep the hand, start the turn, play a land, cast spells, record the game and aggregate the games. Three loops go back for a mulligan, for the next turn and for the next game](figures/manual-01-flow.png)

*Figure 1. The simulation, in nine steps. On the right, the same steps in game 311.*

### The example: game 311

The example is **game 311 of seed 2026**, with today's deck and today's mulligan rule: keep any hand with at least two lands and one ramp piece, with up to five mulligans. Figure 2 shows the whole game.

![Game 311: the opening hand, and what is drawn, played and cast in each of the eight turns](figures/manual-02-example-game.png)

*Figure 2. The example game, turn by turn. The colour of each card is its type.*

- **Mulligans.** The first two hands have no ramp piece. The third one is kept, and one of its cards goes to the bottom.
- **Turn 1.** An Island pays for Ponder, which leaves its three cards on top.
- **Turn 2.** Fertile Ground adds one mana from the next turn on.
- **Turn 3.** With three lands and Fertile Ground there are four mana, and the commander comes on time.
- **Turn 4.** There is no land to play, but four mana pay for Sylvan Offering with X = 3. It is a Bomb, so **the plan is done**, and there are still four useful cards in hand. The game is a success in both metrics.
- **Turns 5 to 8.** The game goes on, to measure what the deck can still do.

This game uses most of the rules: two mulligans, a decision with Ponder, a land that may enter tapped, an X spell, a search, and a payment in which the colours matter. A program in the repository traces this game, or any other one. It prints every option with its value, and the numbers in the next sections come from it:

```bash
python manuals/figures/example_game.py          # game 311 of seed 2026
python manuals/figures/example_game.py 1403     # another game of the same seed
```

## 1. Load the deck

> **Input:** `data/decklist.txt`. **Output:** 99 card indices, and a table with the data of each card. **Code:** `lib/cards.py`, and `real_deck` in `lib/optimization.py`.

### 1.1 From the decklist to the data of each card

The command `python -m lib.cards` downloads the cards of the decklist from Scryfall and saves their costs, types and oracle texts in `data/deck_cards.json`. It is only needed when the list changes. The games read that file, and never use the network.

**The type** comes from the tags that the decklist has on Moxfield, such as `1 Ponder #Draw`. If a card has several, Bomb goes before Ramp, and Ramp before Draw. A card without any of the three is a Land or an Other. There are three special cases:

- The type Draw is only for the cards that can be cast on turn 1. The ones that cost more, such as Rhystic Study, are Others.
- Gitaxian Probe is a *free* draw spell. It can be cast on any turn without giving up anything else, so it has its own rules.
- Tangled Florahedron can be used as a ramp piece, or as a land that enters tapped.

**The rules** come from the oracle text. The program looks for the patterns that it knows, and keeps a few fields:

| Card | What the simulator keeps |
| --- | --- |
| Dreamroot Cascade | A land that makes green or blue, and enters `untapped with 2+ other lands` |
| Fertile Ground | A `source` of one extra mana each turn, green or blue. The enchanted land still makes its own, so a Forest pays for {G}{G} or for {G}{U} |
| Rampant Growth | A `search` that finds a `basic` land, which enters tapped |
| Ponder | A draw spell with the rule `any order`, for 3 cards |

If the text of a land, a ramp piece or a draw spell does not match any pattern, the program stops with an error. So a card is never simplified silently.

### 1.2 Costs

Each card costs what is printed on it, with its colours. For the cards that can be cast for different amounts, the total is fixed:

| Card | Mana | What it pays for |
| --- | :---: | --- |
| Sylvan Offering, Multiple Choice | 5 or 4 | X = 4, or X = 3 |
| Awaken the Woods | 5 or 4 | X = 3, or X = 2 |
| Pest Infestation | 5 | X = 2 |
| Sicarian Infiltrator | 5 | Its *squad* cost once. Without it, there are no tokens |
| Nissa, Ascended Animist | 5 | {3}{G}{G}, with the two Phyrexian mana paid with 4 life |
| Three Steps Ahead | 3 | One mode: the counterspell, or the draw |

**An X spell costs five mana, or four if there are exactly four to spend.** On turn 4, that happens when the land drop is missed but there is a ramp piece. The spell does not wait for a fifth mana, on that turn or on a later one, because a Bomb now is worth more than a bigger X. Pest Infestation has {X} twice, so it can only cost an odd amount, and it is always cast for five.

Three Steps Ahead is modal. Besides those two modes, it can copy an artifact or a creature other than the commander, which is legendary. It counts as an Other: it can be protection, card draw or one more threat, but it is not part of the plan.

### 1.3 The arrays

`real_deck(real_costs=True)` returns what the compiled code works with:

- **The deck,** an array with the index of each of the 99 cards.
- **`Cards`,** a tuple of arrays with the data of each index: its type, its cost, the colours that it needs and makes, how it enters, what it can find, and the rule that it follows if it is a draw spell.

From here on, there are no names. Ponder is an index of the type Draw that costs one blue mana and follows the rule `any order`.

The same function builds a modified deck. `real_deck(["Combine Chrysalis"], ["Forest"], real_costs=True)` swaps one card for another, and **the new card takes the position of the old one in the array.** The rest of the deck does not move, and that is one of the two conditions for comparing decks precisely ([section 10](#10-compare-two-decks)).

## 2. Encode the mulligan rule

> **Input:** the mulligan rule. **Output:** two tables, `keep` and `bottom`. **Code:** `rule_policy` in `lib/optimization.py`.

The simulator uses the **London mulligan, with the first one free**, as in any game of Commander with several opponents. Each new hand has seven cards. When one is kept, one card from it goes to the bottom of the library for each mulligan after the first. So the opening hands have 7, 7, 6, 5, 4 and 3 cards.

Which hands to keep is a parameter of the simulation. Today's rule asks for at least two lands (`L`) and one ramp piece (`R`), with up to five mulligans:

```python
keep = rule_policy({"L": 2, "R": 1}, 5)
```

If only the five types count, there are 330 different hands of seven cards. The rule is evaluated for all of them before the games start, and the result is two tables. Each one has a row for each number of mulligans taken, and a column for each of the 330 hands:

- **`keep[mulligans, hand]`** says whether the hand is kept. The rule is applied to the cards that stay after paying for the mulligans, not to the seven that are seen. The last hand is always kept.
- **`bottom[mulligans, hand]`** says how many cards of each type go to the bottom. The cards that the rule asks for are the last ones to go. The rest go in this order: Others, ramp pieces, draw spells, Bombs and lands.

During a game, each mulligan decision is a lookup in these tables. A rule can also ask for different things depending on the size of the hand, and [section 15](#15-usage) has an example.

## 3. Shuffle

> **Input:** the 99 indices, the seed, and the number of the game. **Output:** the order of the cards. **Code:** `shuffle` in `lib/draw.py`, and `_mix` and `_below` in `lib/mana.py`.

### 3.1 A partial Fisher–Yates

For each position, `shuffle` takes a random card from the ones that are left, and swaps it into place. It only goes as far as a game can reach: seven positions for each hand and, when a hand is kept, the next **40 positions of the library**.

**Stopping at 40 does not change the result.** Each of those positions takes its card from the whole library, not only from the top 40, so the order is the same as in a full shuffle that is cut there. And 40 is more than enough. In its eight turns, a game uses 11 cards of the library on average, counting draws, draw spells and searches, and never more than 24 in ten million games of today's deck. The cards that search for a land still look at the whole library, including the part that is not shuffled.

### 3.2 A random stream for each part of the game

The random numbers come from SplitMix64, whose mixing function is `_mix`. There is no single generator for the whole simulation. Each game derives its own number from the seed and from its position, and each hand of that game derives another one (Figure 3).

![From the seed and the number of the game comes one number for the game. From it come a separate stream for each hand of the mulligan, and another one for the opponents. The library continues with the stream of the hand that is kept](figures/manual-03-random-streams.png)

*Figure 3. The random streams of game 311.*

In game 311 the third hand is kept, so the library continues with its stream. The stream `_mix(game + 8)` decides what depends on the opponents: the colours that Exotic Orchard can make, and how many lands they have on turn 3, which matters for lands such as Turbulent Wilderness.

This design has three consequences:

- **The games are independent.** The result is the same with one thread or with sixteen, and any game can be played again on its own.
- **Two decks see the same shuffles.** If a Forest takes the position of Combine Chrysalis, all the other cards of game 311 come in the same order, and the Forest comes when Combine Chrysalis would have come. It is the second condition for comparing decks precisely ([section 10](#10-compare-two-decks)).
- **Two mulligan rules see the same hands.** If one of them takes one more mulligan, the hands before and after it do not change.

## 4. Keep the hand

> **Input:** seven cards, and the tables `keep` and `bottom`. **Output:** the opening hand, and the library. **Code:** `_open` in `lib/optimization.py`.

![The three hands of game 311, one below the other. The first two have four lands and no ramp piece, and there is a mulligan. The third one has three lands and a ramp piece, so it is kept, and Avenger of Zendikar goes to the bottom](figures/manual-04-mulligan.png)

*Figure 4. The mulligans of game 311, from top to bottom.*

For each hand (Figure 4):

1. **Count the cards of each type.** The counts say which of the 330 hands it is.
2. **Look it up in `keep`,** in the row of the mulligans taken so far. If the answer is no, step 3 is repeated with the stream of the next hand.
3. **If it is kept, look it up in `bottom`,** which says how many cards of each type go to the bottom. Then the next 40 cards of the library are shuffled.

In game 311, the third hand has three lands, a ramp piece, a draw spell and two Others. It comes after two mulligans, so it costs one card, and Others go first. The tables only know types, so they do not say which of the two Others should go. The first one in the hand goes, so Avenger of Zendikar goes and Negate stays.

Two decisions also depend on the card itself:

- **Tangled Florahedron** counts as a ramp piece if there is no other one in the hand, and as a land if there is. If the hand is not kept in that way, the other way is tried.
- **When a land goes to the bottom,** it is the one that is missed least. The hand keeps both colours first, then the lands that make both, and then the ones that enter untapped.

The cards on the bottom are out of the game, even if the library is shuffled later.

## 5. Start the turn

> **Input:** the hand, the library, and what is in play. **Output:** the sources that can be used this turn, and one more card in hand. **Code:** `_play` in `lib/optimization.py`, `start_turn` in `lib/mana.py`, and `cast_free` in `lib/draw.py`.

At the start of a turn, what entered tapped on the last one can be used, and a card is drawn, also on turn 1. Then Gitaxian Probe is cast if it is in hand, because it costs 2 life and no mana.

There are two exceptions on turn 1:

- **Gitaxian Probe waits for turn 2** if the land of turn 1 pays for another draw spell. Casting Probe first would be slightly better, because the other spell would then choose with one more card in hand. The two are together on turn 1 in about one game out of a hundred.
- **Tangled Florahedron is the land of turn 1** if there is no other land. It is also the land if there is another ramp piece in hand, unless there are four or more lands and a draw spell to cast.

Every game lasts eight turns:

- **A late plan goes on.** If the commander or the Bomb cannot be cast on time, they are cast on the first turn that allows it. The game records on which turn each one came, so the same games also give the plan by turn 5.
- **The plan does not end the game.** On turns 5 to 8, the deck keeps casting Bombs and Others. This reveals the decks that run out of cards, or of mana, after their first Bomb.

Figure 5 shows a whole turn: steps 5, 6 and 7, with step 7 in detail. On the right is turn 5 of game 311. The next two sections explain the other two steps.

![Flowchart of a turn. Start the turn, play a land, and then a loop of questions about which spell to cast: the commander, a Bomb, a ramp piece or an Other, and a draw spell. When there is no mana, or nothing can be cast, the turn ends](figures/manual-05-a-turn.png)

*Figure 5. A turn. On the right, the three rounds of step 7 in turn 5 of game 311.*

## 6. Play a land

> **Input:** the hand, and what is in play. **Output:** one more land in play, and the mana of the turn. **Code:** `best_land`, `look_ahead` and `enters_tapped`, in `lib/mana.py`.

### 6.1 The value of a land

The simulator tries each different land in hand. With each one, `look_ahead` plays this turn and the next two with the cards in hand, in every possible order of the other lands, and adds up the value of what can be cast:

> value = v(this turn) + 0.5 × v(next turn) + 0.25 × v(the turn after that)

| What can be cast in a turn | Value |
| --- | ---: |
| The commander | 10 |
| The first Bomb | 10 |
| The first ramp piece | 3 |
| Each other Bomb or ramp piece | 1 |
| A draw spell | 0.3 |

The land with the highest value is played. Between lands that allow the same plays, a small bonus decides: 0.05 for entering tapped, because it is best done when the mana is not needed, and 0.02 for making both colours.

Only the cards in hand count. If there is no land in hand for one of the next turns, `look_ahead` assumes that one will come, but one that makes no coloured mana.

![The three lands that could be played on turn 1 of game 311, with what each one allows in three turns, and the value of each land](figures/manual-06-which-land.png)

*Figure 6. The value of each land on turn 1 of game 311.*

In Figure 6, the three lands allow a ramp piece on turn 2 (0.5 × 3 = 1.5) and the commander on turn 3 (0.25 × 10 = 2.5). Only the Island also pays for Ponder on turn 1, which adds 0.3, so it is the one that is played.

On turn 2, a Forest is worth 10.50: it pays for Fertile Ground this turn (3), for the commander on the next one (0.5 × 10) and for a Bomb on the one after (0.25 × 10). Dreamroot Cascade would enter tapped, and it is worth 4.07.

### 6.2 Lands that may enter tapped

| Lands | How they enter |
| --- | --- |
| Littjara Mirrorlake, Mosswort Bridge, Myriad Landscape | Always tapped |
| Dreamroot Cascade | Untapped with two or more other lands in play |
| Hinterland Harbor | Untapped with a Forest or an Island in play |
| Vineglimmer Snarl | Untapped with a Forest or an Island in hand to reveal. Tapped on turn 1 if there is nothing to cast for one mana |
| Rejuvenating Springs | Always untapped, because there are three opponents |
| Breeding Pool | Always untapped: the 2 life are always paid |
| The other 27 | Always untapped |

That is why Dreamroot Cascade waits until turn 3 in game 311: with two other lands in play, it enters untapped and helps to pay for the commander.

**On turn 1, Vineglimmer Snarl only reveals a card if there is a one-mana spell to cast:** a draw spell or Sol Ring. Otherwise its mana would not be used, so it enters tapped, and the opponents do not see the hand. On any other turn it needs to enter untapped, and it reveals a Forest or an Island whenever there is one. When it enters tapped on turn 1 and several lands allow the same plays, the ones that always enter tapped go before it, because Vineglimmer Snarl can still enter untapped later.

### 6.3 Lands with their own rules

- **Flooded Grove** turns one coloured mana into two, in any combination of green and blue.
- **Yavimaya, Cradle of Growth** makes every land a Forest too, so all of them can make green.
- **Exotic Orchard** makes the colours of the opponents' lands. The simulator assumes that each colour is in half of the decks, so with three opponents each one is available in 7 out of 8 games. It is decided at random before turn 1.
- **Fountainport** and **Myriad Landscape** make colourless mana.

The other abilities of the lands, such as making tokens or searching for more lands, are not used.

## 7. Cast spells

> **Input:** the hand, and the mana of the turn. **Output:** the spells that are cast, and what they change. **Code:** `_next_play` in `lib/optimization.py`, `pay`, `choose_ramp` and `cast_ramp` in `lib/mana.py`, and `cast_spell` and `chance` in `lib/draw.py`.

### 7.1 The order of the spells

While there is mana left, the simulator goes down the questions of Figure 5 and casts the first spell that can be paid for. Then it starts again from the top:

1. **The commander.**
2. **A Bomb,** if the commander is in play. If several can be paid for, the most expensive one goes first. Between two that cost the same, an X spell goes last, because it can be bigger later.
3. **A ramp piece.** From turn 5 on, with the commander in play, also an **Other**, the most expensive one first.
4. **A one-mana draw spell.** If it finds a land and none has been played this turn, the land is played.

**Turn 5 of game 311** has three rounds. There are four mana, and Rampant Growth has just been drawn. In the first round, the commander is already in play and the two Bombs in hand cost five, so Rampant Growth is cast, and it puts an Island into play, tapped. In the second one there are two mana left, and Negate is cast. In the third one there is no mana, and the turn ends.

Two rules refine the order:

- **Ramp goes before Others only while it is needed.** If the sources already give five mana for the next turn, which pays for almost any Bomb, the Other goes first. That is why the second round casts Negate, and Tangled Florahedron waits.
- **With more than five mana left, the draw spell goes before ramp and Others,** if the commander was cast on an earlier turn. The spell may find a Bomb that can still be cast.

### 7.2 Paying for a spell

The sources in play make one colour, either of the two, or colourless mana. The function `pay` spends them in the order that leaves the most options for the next spell (Figure 7):

1. **The coloured mana, from the sources of one colour.** The Forest pays for one of the two green mana of Nissa.
2. **The colour that is missing, from the sources of both colours.** Dreamroot Cascade pays for the other one.
3. **The generic mana, leaving blue for the end:** first the colourless sources, then the green ones, then the blue ones, and at last the ones of both colours. The counterspells are blue, so blue is what should stay untapped. Here there is no green source left, and the three Islands pay for it.

![Paying for Nissa with six sources, in three steps, and a second spell that the same six sources cannot pay for](figures/manual-07-paying.png)

*Figure 7. How Nissa is paid for on turn 7 of game 311, and a Bomb that the same sources cannot pay for.*

Fertile Ground is left, and it can still pay for a green or a blue spell.

In the third step, the best choice can depend on the next spell. If a Forest and two Islands are left, and one of them has to pay, the Forest should do it, unless another spell of the same turn needs green. So `pay` does not choose yet. It keeps an interval: there may be one green source left, or none. The next payment only has to fit in that interval, so **a spell is rejected only if no way of tapping the sources pays for it.** What is still open at the end of the turn is decided in favour of blue. In the box of Figure 7, Invoke the Ancients costs five mana and there are six sources, but only three of them make green, and it needs four.

### 7.3 Ramp pieces

| Rule | What it does | Cards |
| --- | --- | --- |
| `source` | One more mana each turn, from the next one on. Sol Ring gives two, on the same turn | Fertile Ground, Fanatic of Rhonas, Ilysian Caryatid, Twitching Doll, Tangled Florahedron, Sol Ring |
| `search` | A land from the library enters play, and the library is shuffled | Rampant Growth, Farseek, Nature's Lore, Three Visits, Sakura-Tribe Elder |
| `from hand` | Draw a card, and play one more land from the hand | Explore, Growth Spiral |
| `landfall` | One mana, green or blue, each time a land enters | Lotus Cobra |
| `top four` | Look at four cards, and put a land into play tapped. If there is none, a Bomb or the first card goes to the hand | Planar Genesis |

The piece that adds the most mana goes first. Explore and Growth Spiral go after the others, because they need another land in hand, and Tangled Florahedron goes last. If several are equal, `look_ahead` chooses the one that lets the rest of the hand do the most.

The land of a search is chosen in the same way, among all the lands in the library that the card can find. In turn 5 of game 311, an Island and a Forest are worth the same, 10.55, and the first one is taken.

### 7.4 The commander and the Bombs

The commander is cast as soon as there are four mana, with one green and one blue. Bombs are only cast after it, even on the same turn, because without the commander they make half as many tokens. The first Bomb completes the plan.

What a Bomb does when it resolves is not simulated. To the simulator, it is a cost, and one card fewer in hand.

### 7.5 The Others

From turn 5 on, the mana that is left goes to Others. The simulator does not know what they do, and it casts a counterspell as if there were always a target. This measures whether the deck uses its mana, and how fast its hand runs out. Until turn 4, the Others stay in hand, and count as useful cards.

### 7.6 The draw spells

| Card | What it does |
| --- | --- |
| Ponder | Look at three cards, and put them back in any order or shuffle. Draw one |
| Preordain | Scry 2, and draw one |
| Opt | Scry 1, and draw one |
| Brainstorm | Draw three, and put back two from the hand |
| Gitaxian Probe | Draw one, for 2 life |

Each spell chooses the option with **the best chance of casting a Bomb by turn 4.** The function `chance` calculates it as an expected value over the next cards of the library, in a simplified game: every land enters untapped, and the only thing that counts about colours is having one source of each. A Bomb by turn 4 is worth 1, and one that comes a turn late, 0.3. If two options are equal, the one that is more likely to leave three useful cards in hand is taken.

![Ponder shows three cards in game 311. Putting them back is worth 1.000, and shuffling them away 0.907. Below, what is expected on each turn if they stay](figures/manual-08-ponder.png)

*Figure 8. The decision with Ponder on turn 1 of game 311.*

In game 311, Ponder shows Nissa, Fertile Ground and Sylvan Offering (Figure 8). If they stay on top, they are drawn by turn 3, and the cards in hand are enough for the plan: Fertile Ground on turn 2, the commander on turn 3 and Sylvan Offering on turn 4. The value is 1, in any of the six orders. After a shuffle, the plan would have to work with Tangled Florahedron as the ramp piece and Sicarian Infiltrator as the Bomb. It would be done by turn 4 with a probability of 0.876, and on turn 5 with 0.102, so its value is 0.876 + 0.3 × 0.102 = 0.907. The three cards stay, and Ponder draws Nissa.

Three more details:

- **With several draw spells in hand**, the one that adds the most on turn 1 goes first: Ponder, Preordain, Opt and Brainstorm, in this deck. The order comes from a test ([4.1_draw_ranking](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/4.1_draw_ranking/README.md)).
- **A shuffle makes the simulator forget the top of the library.** If a ramp piece searches for a land, the cards that a draw spell had left on top are no longer there.
- **Another 23 draw cards can be tried** without writing any code. They cost zero or one mana and are not in the deck, but their texts are already known. Cards that only scry, without drawing, need a few lines: `tests/4.2_scry_cards/run.py` has them.

## 8. Record the game

> **Input:** the game, while it is played. **Output:** a row of 16 integers. **Code:** the end of `_play`, in `lib/optimization.py`.

Each game leaves one row. This is the one of game 311:

| Column | Game 311 | What it is |
| --- | ---: | --- |
| `HAND` | 6 | Cards in the opening hand |
| `MULLIGANS` | 2 | Mulligans taken |
| `KEPT` | 76 | Which of the 330 hands was kept |
| `DRAW_SEEN` | 1 | Draw spells in hand on turn 1 |
| `DRAW_TURN` | 1 | Turn of the first draw spell |
| `COMMANDER` | 3 | Turn of the commander |
| `DONE` | **4** | Turn of the first Bomb, which completes the plan |
| `LANDS4` | 0 | Lands in hand at the end of turn 4 |
| `RAMP4` | 1 | Ramp pieces in hand at the end of turn 4: Tangled Florahedron |
| `USEFUL4` | **4** | Useful cards in hand at the end of turn 4: Negate, Sicarian Infiltrator, Nissa and Three Steps Ahead |
| `BOMBS4` | 2 | How many of them are Bombs |
| `ANSWERS4` | 2 | How many of them are cheap answers: protection or removal for three mana or less |
| `BOMBS6` | 2 | Bombs cast by turn 6 |
| `MANA58` | 17 | Mana spent on Bombs and Others on turns 5 to 8 |
| `IDLE58` | 0 | How many of those four turns had no Bomb and no Other |
| `USEFUL8` | 2 | Useful cards in hand at the end of turn 8 |

If something never happens, its turn is 99. `DONE` and `USEFUL4` decide the two main metrics. Here `DONE` is not greater than 4 and `USEFUL4` is not less than 3, so the game counts in both.

## 9. Aggregate the games

> **Input:** a row for each game. **Output:** the percentages, with their margins. **Code:** `METRICS` and `summary`, in `lib/optimization.py`.

Each metric is the average of a condition over all the rows. In a million games of today's deck, 631,307 rows have `DONE` ≤ 4, so plan success is **63.1%**. In 455,906 of them `USEFUL4` ≥ 3 as well, so success with cards left is **45.6%**. `summary` calculates these two and another 13, which are in [appendix A](#appendix-a-metrics).

The margin at 95% confidence of a percentage *p* with *N* games is

> margin = 1.96 × √(p × (100 − p) / N)

| Games | Plan success | Margin |
| ---: | ---: | ---: |
| 100 | 59.0 | ± 9.6 |
| 1,000 | 61.7 | ± 3.0 |
| 10,000 | 62.7 | ± 0.9 |
| 100,000 | 63.0 | ± 0.3 |
| 1,000,000 | 63.1 | ± 0.1 |

One card changes plan success by between 0.5 and 2 points, so 10,000 games are not enough to see its effect, and a million are.

The margin only covers the randomness of the shuffles. It says nothing about the simplifications of the model, which are in [section 16](#16-limitations).

## 10. Compare two decks

Most of the tests ask what a swap adds. For example: what is the gain of playing a Forest in place of Combine Chrysalis?

### 10.1 The same shuffles for both decks

Both decks play the same million games, and the results are compared game by game. Two properties make this possible. The new card takes the position of the old one (section 1.3), and the random streams only depend on the seed and on the number of the game (section 3.2). So in each game, both decks see the same hands and the same library, with the Forest exactly where Combine Chrysalis would be. This technique is known as *common random numbers*.

Figure 9 shows a game in which the swap decides the plan. The opening hand is the same, and so are the draws, except for the first one. Both decks play the same cards until turn 3. On turn 4, today's deck has no land to play, and its three Bombs cost one mana more than it has. The other deck plays the Forest and casts Vivien.

![Game 105 with the two decks. The opening hand and the draws are the same, but the first draw is Combine Chrysalis in one and a Forest in the other. On turn 4, only the deck with the Forest has five mana for a Bomb](figures/manual-09-same-shuffles.png)

*Figure 9. The same shuffle with the two decks. Only the card in the blue frame changes.*

These are the million games, compared one by one:

| The plan is completed... | Games |
| --- | ---: |
| With both decks | 625,483 |
| With neither of them | 344,779 |
| Only with the Forest | 23,914 |
| Only with Combine Chrysalis | 5,824 |

In 97% of the games, the swap does not change the outcome. The gain comes from the other 3%: (23,914 − 5,824) / 1,000,000 = **+1.81 points**.

### 10.2 Precision

The margin of a gain comes from the differences between the two decks, game by game: +1, 0 or −1. With the same shuffles it is **± 0.03 points**. If each deck had its own shuffles, the variances of the two percentages would add up, and it would be ± 0.13. That is four times as wide, and to make up for it, each deck would have to play 16 times as many games.

Figure 10 shows it with the same swap, measured 20 times in each way, with 100,000 games each time.

![Twenty measurements of the same gain in each way. With the same shuffles they are between 1.68 and 1.87 points, and with separate shuffles between 1.13 and 2.08](figures/manual-10-comparison.png)

*Figure 10. The gain of the same swap, measured 20 times with the same shuffles for both decks and 20 times with separate ones.*

Both ways estimate the same gain, and neither has a bias: with enough games they reach the same value, which is +1.81 with 20 million. What changes is how far each measurement falls from it. With the same shuffles, the standard deviation is 0.05 instead of 0.22. So each measurement, and also the average of several, is usually closer to the real gain. In Figure 10, the averages are 1.79 and 1.74. **That is why every comparison in this project uses the same shuffles.**

The same applies to two mulligan rules, because the hands of each game do not depend on the rule.

## 11. The exact calculator

If only the type of each card counts, the probability of completing the plan can be calculated without simulation, and the result has no margin. This is what the class `Exact` does, in `lib/optimization.py`.

**The probability of each hand.** `plan_outcomes` follows every possible draw, turn by turn. On each turn there are only five branches, one for each type, and the probability of each one is the number of cards of that type that are left divided by the size of the library. The probabilities of the branches that complete the plan are added up. It is done for each of the 330 hands, and for each way of putting cards on the bottom.

**The best mulligan rule** comes from backward induction:

1. The last hand has to be kept, so its average value is known.
2. In the hand before it, each of the 330 hands is kept only if it is worth more than that average. This gives a new average.
3. The same is done for each hand before that one, until the first.

**An example.** Today's deck in this form has 36 lands, 15 ramp pieces, 17 Bombs, 5 draw spells and 26 Others. Tangled Florahedron counts as a land and as a ramp piece, so there is one fewer Other. The first hand of game 311, with four lands and three Others, completes the plan in 14.8% of the games if it is kept, and in 63.3% after a mulligan with the best decisions from then on. The third hand, once it has six cards, completes it in 56.5%, and another mulligan in 47.9%. So the best rule sends back the first and keeps the third, as today's rule does.

**What it is for.** It evaluates thousands of decks and rules without noise, and it finds the best mulligan rule for each one. Test 2.1, the search for the best numbers of cards and the best mulligan, starts from it. It is also a check of the simulator: for this simplified deck, the exact plan success is 60.90%, and a million games give 60.84%.

**What it cannot do.** It ignores costs, colours and texts, and it stops at turn 4. With real cards, the number of branches is too large, and the games have to be simulated.

## 12. Performance and cache

The simulator is written in Python and compiled with Numba. These are its times on a computer with 16 threads (Ryzen 7 3800X), from [run_time](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/run_time/README.md):

| | Time |
| --- | ---: |
| A million games | 0.8 s |
| Importing the simulator | 0.9 s |
| Importing it after a change in `lib/`, which compiles it again | 19 s |
| The notebook of Test 2.1, the first time | 14 min |
| The same notebook, with its percentages in the cache | 4.4 min |

Four design decisions determine the time of a game:

- **The board is three 64-bit integers** (`Board`, in `lib/mana.py`), with a count of 5 bits for each kind of source. Adding a land is an addition, and `look_ahead` tries many boards on every turn.
- **The values of `chance` are memoised** (`Notes`, in `lib/draw.py`), because most situations come up again in other games.
- **A game does not allocate memory.** Its functions are compiled with `in_game`, from `lib/compiled.py`, and Numba rejects any that does.
- **The games run in parallel,** in blocks of 4,096. They are independent, so the threads do not have to wait for each other.

The compiled code and the percentages are kept on the disk, in `~/.cache/an-simulator`. Figure 11 shows when each one is used.

![Flowchart: import the simulator, compile it if this version is not on the disk, describe the games, ask for the percentages, and play the games only if their percentages are not on the disk](figures/manual-11-cache.png)

*Figure 11. When the code is compiled, and when the games are played.*

- **The compiled code** is identified by a hash of the files in `lib/`, the versions of the libraries and the processor. After any change in `lib/`, the hash is different, and the code is compiled again. An old version can never run by mistake.
- **The percentages** are identified by the deck, the mulligan rule, the seed and the number of games. `simulate` does not play anything: it returns an object that plays the games when their rows are needed. If `summary` finds the percentages on the disk, no game is played.

The folder can be deleted at any time, and what has not been used for 30 days is deleted automatically. The environment variable `AN_SIMULATOR_CACHE` changes its place.

## 13. The first simulator

The first versions of some tests, which are in `tests/earlier_versions/`, and most of `main-simulator.ipynb` use an earlier and simpler simulator, `lib/simulation.py`. Its percentages cannot be compared with today's, because it answers a simpler question.

The first simulator counts cards, not mana. It goes through the plan asking for one land each turn, a ramp piece on turn 2 and a Bomb on turn 4. If one of them is missing, the game is a failure and ends. Figure 12 shows the difference with the cards of game 311. Until turn 3, both simulators do the same. On turn 4 there is no land in hand, so the first simulator counts a failure. Today's simulator has four mana, casts Sylvan Offering and completes the plan.

![The same cards in the same order. In the first simulator, the game fails on turn 4 because there is no land in hand. In today's simulator, the same turn has four mana and casts Sylvan Offering](figures/manual-12-first-simulator.png)

*Figure 12. The cards of game 311 in the two simulators.*

| | The first simulator | Today's simulator |
| --- | --- | --- |
| What it knows about a card | Its type | Its type, cost, colours and text |
| What pays for the spells | One land each turn, and one ramp piece | The mana of what is in play |
| If a step of the plan is missing | The game is a failure, and ends | The plan goes on, one turn later |
| Turns | 4 | 8 |
| Draw spells | They draw a card. Opt and Preordain scry first | They follow their text |
| Random numbers | One stream for each block of games | One stream for each game |

For the simplified version of today's deck, the first simulator gives a plan success of 60.9%. Today's simulator gives 63.1% for the real one. They are close because two effects cancel out: some Bombs cost less than five mana, which helps, and colours and tapped lands do the opposite.

The first simulator also says why each game fails: on which turn, and with which card missing. `print_simulation_report`, in `lib/analysis.py`, prints it. `tests/earlier_versions/test6-scry-cards.ipynb` has its own version, `lib/scry_study.py`, with more ways of looking at the library and with the colour of the mana of turn 1.

## 14. Validation

The main checks do not use the simulator's own code. They read the cards and make the decisions with a separate implementation, and then compare the results. Each one takes a minute or two, for example `python tests/3.1_color_sources/check.py`, and they should be run after any change in `lib/`.

| Question | Check | Result |
| --- | --- | --- |
| Is every play legal? | `tests/3.1_color_sources/check.py` replays 6,000 games with its own table of cards, and looks at every land and every payment | No illegal play, and no spell left in hand that could be paid for |
| Is it right about what can be paid for? | The same program compares `pay` with every way of tapping the sources, in about a million payments | They always agree, and none leaves more blue mana |
| Do the draw spells follow their text, and is the best option chosen? | `tests/4.3_one_mana_draw/check.py` values each option in another way, in more than 80,000 games | No wrong text, and no wrong choice |
| And the other draw cards that can be tried? | `tests/4.1_draw_ranking/check.py` does the same with 28 cards | No wrong text, and no wrong choice |
| Does an independent simulator give the same percentages? | `tests/4.3_one_mana_draw/independent.py` plays the plan without colours | 71.2% in both, and 66.0% without the five draw cards |
| Does it agree with the exact calculator? | Both calculate the same simplified deck (section 11) | 60.84% and 60.90%, within the margin |
| Are the games still the same after a change that should not affect them? | `tests/run_time/run.py` compares 1,080,000 games of 18 decks with the stored ones | All of them are the same |
| Can an old result be used after a change? | `tests/run_time/check.py` changes a rule in each file, and the cost of a card | The percentages are always the new ones |
| Is the example of this manual a real game? | `manuals/figures/example_game.py` compares its game with the one of the compiled simulator | The same row |

To verify that the first check can find errors, some rules were broken on purpose, one at a time, and 1,200 games were replayed. If tapped lands give mana at once, it finds 3,746 illegal plays. If X spells are cast for four even with more mana, it finds 2,014. If Vineglimmer Snarl always reveals a card, 77. If the commander needs no blue mana, 66. And if Dreamroot Cascade asks for one other land instead of two, 35.

## 15. Usage

### 15.1 Environment

The environment is created once with conda, and all the commands are run from the main folder of the repository with it active:

```bash
conda env create -f environment.yml
conda activate AN-simulator
```

### 15.2 The percentages of a deck

```python
from lib.optimization import real_deck, rule_policy, simulate, summary

deck = real_deck(real_costs=True)              # today's deck, with its costs, colours and texts
keep = rule_policy({"L": 2, "R": 1}, 5)        # 2+ lands and 1+ ramp, up to 5 mulligans
games = simulate(deck, keep)                   # a million games, with the seed 2026

print(summary(games, ("T4", "T4g3")))          # {'T4': 63.1307, 'T4g3': 45.5906}
print(games[311])                              # the row of game 311
```

Without the second argument, `summary` returns all the metrics in [appendix A](#appendix-a-metrics).

### 15.3 Changing cards

`real_deck` takes the cards that leave and the ones that come in, in equal numbers. The new ones can be real cards, given by name, or generic ones, given by type:

```python
real_deck(["Mosswort Bridge"], ["Waterlogged Grove"], real_costs=True)    # one land for another
real_deck(["Combine Chrysalis"], "L", real_costs=True)                    # a basic land for an Other
real_deck(["Negate"], [("B", 4, "G")], real_costs=True)                   # any green 4-mana Bomb
```

A real card that is not in the deck has to be in `data/candidates.txt`. After a change in that file or in `data/decklist.txt`, `python -m lib.cards` downloads the new cards and prints how it has read each land.

### 15.4 Comparing two decks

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

Both calls to `simulate` use the default seed, so both decks see the same shuffles ([section 10](#10-compare-two-decks)).

### 15.5 Another mulligan rule

A rule can be a tuple with one condition for each number of mulligans taken. This is the one that Test 2.1 recommends:

```python
from lib.optimization import B, D, L, O, R

seven = [{"L": 2, "R": 1, "B": 1}, {"L": 3, "Lmax": 4, "R": 1, "Rmax": 1}]    # one of the two
six = [{"L": 2, "R": 1}, {"L": 3, "B": 1}]
five = [{"L": 2}, {"L": 1, "R": 1}]
rule = rule_policy((seven, seven, six, five, {}), n_mulligans=4,
                   priority=(R, L, O, D, B),                   # what goes to the bottom first
                   hold={"L": 3, "R": 1, "B": 1})              # what stays in hand, if it can

print(summary(simulate(deck, rule), ("T4", "T4g3")))           # {'T4': 64.3159, 'T4g3': 49.198}
```

`Lmax` and `Rmax` are the most lands and ramp pieces that the hand can have. A list means that any of its conditions is enough, and `{}` accepts any hand.

### 15.6 Changing a rule of the simulator

A rule has to be changed in its file. The next program that uses the simulator compiles the new code and plays the games again. Something like `mana.COMMANDER_MANA = 3` in another program would not reach the compiled code, so `simulate` stops with an error.

After the change, run the checks in [section 14](#14-validation). If the games are meant to change, `python tests/run_time/run.py save` stores the new ones as the reference.

| What to change | Where |
| --- | --- |
| How much mana a Bomb needs | `BOMB_MANA` and `bomb_cost`, in `lib/optimization.py` |
| When an X spell is cast for four | `price`, in `lib/mana.py` |
| How a text is read | `ENTERS`, `DRAW_TEXTS`, `land_mana` and `ramp_mana`, in `lib/cards.py`. Then `python -m lib.cards` |
| The values of `look_ahead` | The constants at the start of `lib/mana.py` |
| What a draw spell does | `lib/draw.py` |
| The order of the spells in a turn | `_play` and `_next_play`, in `lib/optimization.py` |
| The number of turns | `HORIZON`, in `lib/optimization.py` |
| The columns and the metrics | `_play` and `METRICS`, in `lib/optimization.py` |

### 15.7 Notebooks and tests

The notebooks are opened with `jupyter lab`. `main-simulator.ipynb` is an introduction to the first simulator, and its last cell uses today's. The folders in `tests/` are the studies of the deck, numbered by the step of the deck that they belong to: [their index](https://github.com/enarfr/AN-simulator/blob/f34ae0a0ff37da50eacd70dfcce4912fe46332da/tests/README.md) has the list. Each folder has the program that repeats the study, a `run.py` or a notebook, and a `README.md` with its results. [Tests and results](test-results.md) tells what all of them say together.

## 16. Limitations

- **There are no opponents.** Nobody counters a Bomb, removes the commander, attacks or blocks. In a real game, the plan will work less often.
- **Two cards of the same type and cost are equal.** The simulator does not know which Bomb is better, or what an answer is worth. That is why no test takes out Others only because a percentage goes up.
- **Only mana and card draw are simulated.** Tokens are not counted. A Bomb that also draws cards or makes mana is only a Bomb, and the draw spells that cost two or more mana are Others.
- **The player follows fixed rules.** It always plays the plan as fast as it can. It does not hold mana for an answer, and it does not change the plan because of its hand.
- **Fertile Ground gives its extra mana from the next turn on.** In a real game, it can be used at once if the enchanted land is untapped.
- **The cards on the bottom do not come back,** even after a shuffle. They are one to four of the 99.
- **The table is always the same:** four players, with each colour in half of the decks. Life is not counted, so Breeding Pool, Gitaxian Probe and Nissa are always paid with life.

For these reasons, the simulator is useful to compare two decks, not to predict results. If a swap adds two points, the deck completes its plan more often. Whether it wins more games is a question for real games.

## Appendix A. Metrics

Everything that `summary` returns, with the columns of [section 8](#8-record-the-game). The values are the ones of today's deck, in the example of section 15.2.

| Name | What it is | How it is calculated | Today |
| --- | --- | --- | ---: |
| `T4` | **Plan success** | `DONE` ≤ 4 | 63.1% |
| `T4g3` | **Success with cards left** | and `USEFUL4` ≥ 3 | 45.6% |
| `T4g2`, `T4g4` | The same, with 2 or 4 useful cards | and `USEFUL4` ≥ 2, or ≥ 4 | 57.2%, 27.5% |
| `answer` | Plan success with a cheap answer in hand | and `ANSWERS4` ≥ 1 | 37.5% |
| `T5` | Plan done by turn 5 | `DONE` ≤ 5 | 82.3% |
| `B2` | Second Bomb cast by turn 6 | `BOMBS6` ≥ 2 | 58.8% |
| `C3` | Commander cast by turn 3 | `COMMANDER` ≤ 3 | 84.1% |
| `flood` | Three or more lands in hand at the end of turn 4 | `LANDS4` ≥ 3 | 4.2% |
| `spare` | One or more ramp pieces in hand at the end of turn 4 | `RAMP4` ≥ 1 | 42.4% |
| `hand` | Cards in the opening hand | mean of `HAND` | 6.6 |
| `mana58` | Mana spent on Bombs and Others on turns 5 to 8 | mean of `MANA58` | 17.8 |
| `idle` | How many of those turns had no Bomb and no Other | mean of `IDLE58` | 0.53 |
| `empty8` | No useful card in hand at the end of turn 8 | `USEFUL8` = 0 | 49.8% |
| `mulls` | Mulligans taken | mean of `MULLIGANS` | 0.87 |

## Appendix B. Files

| File | What it has | Section |
| --- | --- | :---: |
| `data/decklist.txt`, `data/deck_cards.json` | The deck, and the data of its cards | 1 |
| `data/candidates.txt`, `data/candidate_cards.json` | Cards outside the deck, to try them in it | 1, 15 |
| `lib/cards.py` | Reads the lists and the texts of the cards | 1 |
| `lib/optimization.py` | Today's simulator, and the exact calculator | 1 to 11 |
| `lib/mana.py` | Lands, ramp, payments, random numbers | 3, 6, 7 |
| `lib/draw.py` | Draw spells and shuffling | 3, 7 |
| `lib/compiled.py` | Compilation and cache | 12 |
| `lib/simulation.py` | The first simulator | 13 |
| `lib/analysis.py` | Its reports, searches and plots | 13 |
| `lib/scry_study.py` | Its version for the cards that scry or surveil | 13 |
| `tests/run_time/` | The times, and a check of the games | 12, 14 |
| `tests/*/check.py`, `tests/4.3_one_mana_draw/independent.py` | The checks | 14 |
| `tests/5.2_landfall_ramp/late_game.py`, `tests/5.1_ramp_ranking/pieces.py` | The games of today's simulator with landfall, and with any ramp piece of one or two mana. [Tests and results](test-results.md) explains them | |
| `tests/6.3_mana_curve/goldfish.py` | Another model, for the curve | |
| `main-simulator.ipynb` | An introduction to the first simulator | 15 |
| `manuals/figures/make_figures.py` | Draws the figures of the documents | |
| `manuals/make_pdf.py` | Makes their PDFs | |

---
name: deck-primer
description: Writes the primer of a Commander deck for Moxfield, or one panel of it, in the style of the author Hydrax, and checks it before it is pasted. It knows how their primers are built (which panels, in which order and how long), how they argue each card and each play, and how their humour works. It takes the facts from the list, the tests and the decisions of this repository, and asks the owner for what only the pilot knows. Use it whenever the user wants to write, continue, rewrite, shorten, translate, review or update a primer, a deck guide or the description of a deck, or one part of it ("escribe el primer del mazo", "hazme la introducción del primer", "redacta la sección de combos", "pásalo al estilo de Hydrax", "pon al día el primer con la última lista"), even if they do not name Hydrax. Not for the manuals, the tests and the library of this repository, which have a style of their own.
argument-hint: "[the whole primer, one panel, an update or a review]"
---

# Deck primer

Write the primer of a Commander deck the way [Hydrax](https://moxfield.com/users/Hydrax) writes theirs. This skill comes from [their guide for writing primers](https://moxfield.com/decks/K_ad6tE5jECaJ3-_UAKAaw/primer) and from the 118 decks of their profile, read one by one on 1 January 2027. It has what they do and why it works. The structure, the way of arguing and the kind of humour are the model, and every sentence is new.

The reader has just found the deck, has five minutes, and wants to know if they would enjoy it. If they stay, they want to play it well on the same night.

## What makes it sound like Hydrax

1. **The pilot comes first.** Everything ends in something to do at the table: which hand to keep, when to cast it, what to hold back. A fact that changes no decision goes out.
2. **Each choice has its *because*.** It starts from the words of the card, says what that is worth in this deck, in numbers if it can, and admits the catch.
3. **A friend is talking, about a deck that they love.** *We* play it, *you* decide for your table, and *I* is the opinion of the owner. It is spoken language with jokes in it. It says why the deck is fun, and it never sells anything.
4. **One theme holds it together.** The name of the deck, the packages, the interactions, the captions and the last line are parts of the same joke.
5. **What has nothing to say is left out.** Half of the finished primers have fewer than 2,100 words of their own. A panel is there because this deck needs it, and not because there is a list of panels.

## Which steps

| The user wants | Steps |
| --- | --- |
| The whole primer | All of them |
| One panel, or a few | 1 for what those panels need, then 5 to 7. If there is a primer already, its theme and its voice decide |
| Their own text in this style | Look for the argument behind each of their paragraphs, and then 4 to 7. Their facts, their stories and their jokes stay |
| A primer up to date with a new list | [Bring it up to date](#bring-it-up-to-date) |
| A review | 6, and say what you would change, without changing it |

The primer goes in English unless the user says otherwise: the names of the cards are in English, and most readers of Moxfield too. Talk to the user in their own language.

## 1. Gather the facts

An error in the text of a card costs more trust than ten good arguments give, so nothing here comes from memory.

- **The deck of this repository:** [references/this-deck.md](references/this-deck.md) says where each fact is, what the owner has already answered, and what to do with the primer that they started.
- **The cards:** the program prints the real text of each one, by the tags of the list, with the rulings and the art of the commander, the Game Changers, the known combos and the expensive cards. It needs the list as Moxfield exports it, and half a minute.

  ```bash
  python3 .claude/skills/deck-primer/scripts/primer.py facts data/revision-2.txt
  ```

- **The rulings** that the text will use, each with its source: the ones of Scryfall, the rules, or the announcement.
- **The numbers:** only if a test of the repository has them, if [odds.py](../video-to-rules/scripts/odds.py) calculates them, or if the owner says them.
- **The combos:** the brackets ask about them, so the primer cannot say that there are none without looking. The program asks Commander Spellbook for the ones with the commander, and for the ones of two cards in its colours, and compares them with the list here. It does not send the list. In the texts, look for anything that untaps, copies itself or pays for itself. The deck of the example has one that nobody had planned.

## 2. Ask what only the pilot knows

One message, with six questions at most, and with each one the answer that you will use if nobody replies. These are usually the ones that are worth it:

- Why this commander, and is there a name or a joke already?
- How long, and in which language?
- Which game do they always tell? Which one went terribly wrong?
- What does the table think of this deck, and what beats it?
- Which card stays only for love, and which popular one was tried and did nothing?
- Is there any combo on purpose? From what price is a card expensive?

Do not wait for the answers: go on with the rest, and write `[ASK: the question]` in the place of what is missing. The checker finds them all. Never fill one in. The primer has the name of a real person on it, and their friends will read it.

## 3. Choose the theme and the size

**The theme** comes from the commander: a word of its text, its lore, what it does to the table. Offer three names, as `[Primer] <name> - <Commander> EDH`, and say which one you would take. A good theme gives names to two packages, one interaction and the last caption without any effort. If you have to push, try another one.

**The size** is the owner's choice. If they do not say, standard:

| Size | Words | In Hydrax's profile | What it has |
| --- | --- | ---: | --- |
| Short | 600 to 1,200 | 15 | Introduction & Gameplan, pros and cons, bracket, packages, and one or two notable interactions |
| Standard | Up to 2,900 | 67 | Early, Mid and Late Game as panels, themed packages, notable includes, and combos, upgrades or budget if the deck needs them |
| Long | More | 30 | The same, and the cards one by one, or the rulings of a difficult mechanic |

## 4. Make the outline

Before the first paragraph, one line for each panel with its argument, which is what the reader will know after reading it. [references/structure.md](references/structure.md) has the job of each panel, how it goes, its usual order and length, and when to leave it out.

> - **Early Game:** Krenko by turn 3, because his tap symbol costs us a whole turn
> - **Card Draw (6*):** it is this low because he is the card advantage
> - **Read the Contract:** why Strionic Resonator does nothing here, and Rings of Brighthearth does

If a line would be true for any other deck, the panel is not ready. If two lines say the same, one panel is enough. With the whole primer, show the outline to the user if they are there, because it is cheap to change now.

## 5. Write

1. Read [references/voice.md](references/voice.md): the paragraph, the moves, and what does not sound like this. Then [the example](assets/example/primer.md): a whole primer of standard size, made with these steps for a deck that nobody plays. [Its list](assets/example/list.txt) is beside it.
2. Copy [the skeleton](assets/skeleton.md) and take out the panels that are not in the outline. [references/moxfield.md](references/moxfield.md) has the marks of Moxfield.
3. Write the packages first, because their counts say what the deck really is. Then the gameplan, the notable interactions, and the pros and cons. The introduction goes last, when you know what it introduces.
4. Write each argument without jokes. When it holds on its own, add them.
5. Tag every card with `[[ ]]`, each time. The reader will not know half of them.

## 6. Check

```bash
python3 .claude/skills/deck-primer/scripts/primer.py check primer.md data/revision-2.txt
```

It finds the marks that are not closed, the names that no card has, the counts that do not match the cards below them, what is still open, and the cards that nobody mentions. It also says how long each panel is beside the usual length. The problems have to be solved. The notes have to be read, because some of them will be on purpose.

Then read it three times, each time as somebody else:

- **Somebody with two minutes** reads the titles, the bold words and the first sentence of each panel. Do they know what the deck does, how it wins and why it is fun?
- **Somebody who knows the rules** compares each sentence about a card with its text, each number with its source, and each step of a combo with the one before.
- **Somebody who does not believe you** asks *why not this other card?* and *is it really that good?* Whatever could be said of any other deck goes out.

Read it aloud too. Where you run out of breath, there are two sentences. And look for anything of Hydrax's that has come along: a sentence, a joke, a name.

## 7. Deliver

One Markdown file, ready to paste. Tell the user in a few lines:

- What is still open, with each `[ASK]`.
- What you have chosen and they can change: the name, the size, what stays out.
- Which numbers will be old with the next change of the list.
- How to put it in Moxfield. The last part of `moxfield.md` has the steps. It is their account, so do not save or publish anything there unless they have asked for it.

The text is theirs, and it goes into the repository only if they want. Suggest a line of thanks at the end, with `[[user:Hydrax]]`.

## Bring it up to date

1. Get the text as it is now in Moxfield, because the owner may have changed it there.
2. Run `check` with the new list. It names the cards that have left, the ones that nobody mentions and the counts that are wrong.
3. For each change, look at its package, and then at every place where the text leans on that card: the gameplan, a combo, a pro. A card that leaves can take an argument with it.
4. Check the numbers, and the rules of the brackets, which change several times a year.
5. Add the entry of the change log, with the reason of the owner.

Leave the rest as it is. What the owner has touched is their voice, and that is better than any style.

## What stays out

- **Anything that Hydrax wrote.** Their sentences, their jokes, the names of their decks, and the three panels about the bracket system that are the same in all their primers. The rules of Moxfield do not allow copying either. To say what those panels say, link the announcement.
- **Their name on this text.** The owner signs it. The thanks at the end are only thanks.
- **Experience that nobody has told you,** and percentages of games won, if nobody has counted them.
- **The other players as victims.** The jokes are about the cards, the deck and its pilot.

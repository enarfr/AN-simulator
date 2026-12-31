# Studying an author by their decks

For a deck builder who publishes lists and primers, for example in Moxfield. The result is one file about the author, `Knowledge_library/authors/<author>.md`, and not one for each deck. It was done with Hydrax on 31 December 2026, and [that entry](../../../../Knowledge_library/authors/hydrax.md) is the example. This page takes the place of steps 2 and 3 of the skill. The other steps hold, with the changes of the last section.

## 1. Read what the site allows

Read its terms before anything else. The [terms of Moxfield](https://moxfield.com/help/terms) do not allow automatic tools, or collecting its data to make a compilation. So:

- Read a sample, one page at a time, in the user's browser. Do not use the API, or a script that goes through the whole list.
- Do not store the lists or the primers in the repository. Keep counts and notes in your own words, with a link to each deck.
- Tell the user how many decks you read, of how many, and why not all.

The browser has the user's own account: do not vote, comment, follow or copy decks.

## 2. Choose the sample

With Hydrax it was 37 of 118. Take the author's favourites and the decks with the most votes, and add others until every bracket, colour and cost of commander is there. The same deck in two versions, normal and cheap, says a lot about what the author will not give up. Read also what they have written about building in general.

It is not a sample at random, so say in `Checks` how it was chosen and what has less weight.

## 3. Read each deck

- **The primer first, and whole.** Look for the reasons: why a card is in, why another is out, what to do in the first turns, what changes in a stronger or cheaper version, and the log of changes.
- **Then the list.** Take the size of each group as the author gives it. Count the lands, the costs and the rest in the same way in all the decks.
- **In Chrome,** `document.body.innerText` gives the text of the page. Long texts are cut, so ask for them in pieces. If there is a `[BLOCKED: ...]` in the place of a text, leave it: do not change the text to get it through.

## 4. From the counts to the rules

- **One table for all the decks,** with the usual number (the median), the lowest and the highest. Say of how many decks: a green card can only be in the green ones.
- **A rule needs a decision.** The decks give the pattern, and the primers give the reason. If the author does not give one, `Why` says that it is your reading.
- **`Basis` has one more value here,** `Pattern, counted`, with the number of decks. It says how often the author does something, not that it is the best choice.
- **Look at how the author counts** before writing that they disagree with another one. If a card is counted in every job that it does, all the numbers are higher.
- **Check** the text of the cards that you cite in Scryfall, and the numbers of the primers with `scripts/odds.py`.
- **Look at the dates.** Decks and brackets change, and the page shows only the last version.

## 5. What changes in the file and in the index

- The header has `title`, `author`, `url` (the page of the author), `read`, `sample` (how many decks of how many), `deck`, `report`, `topics` and `cards`.
- `Source` links to the primers, without a minute.
- The table of numbers goes before the rules, and the list of the decks that were read goes after them.
- In the index, the author has a row in "Authors, by their decks", and not in "Videos".

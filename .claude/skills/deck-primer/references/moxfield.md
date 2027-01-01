# The marks of Moxfield

A primer is Markdown with some marks that only Moxfield has. They come from [its help](https://moxfield.com/help/help-articles/writing-primers), read on 1 January 2027, and from how Hydrax uses them. [The skeleton](../assets/skeleton.md) has the usual panels with these marks in place.

## Panels

```
===accordion
===panel: Packages
## Packages

The text of the panel.

===endpanel
===endaccordion
```

- Each mark goes alone in its line. What is opened first is closed last. A mark without its pair breaks the page from there on, so write the two at once.
- One accordion for each panel. To put a panel inside another one, write the four lines inside it, as in the skeleton.
- The titles make the menu of the page, in the order of the panels.
- `===accordion|autocollapse` shows the panel closed. Hydrax leaves them all open.

## Text

| To get | Write |
| --- | --- |
| Headings | `## Title`, with an empty line before and after. The first level is too big for a panel |
| Bold, italics, crossed out | `**text**`, `_text_`, `~~text~~` |
| Hidden until it is clicked | `\|\|text\|\|` |
| A list | `* ` or `1. `. With an empty line between the items it is easier to read. Inside another one, four spaces and no tabs |
| Centred | `===center` and `===endcenter`, each alone in its line |
| A link, an image | `[text](https://...)`, `![text](https://...)` |
| A video | `[[youtube:ID]]`, with the letters that go after `youtu.be/` |
| A profile of Moxfield | `[[user:Hydrax]]` |

HTML does not work. Tables do, but they are hard to read on a phone.

## Cards and symbols

- `[[Sol Ring]]` shows the card when the reader hovers over it. The capital letters do not matter, but the punctuation does. Tag them all, also in the lists.
- `[[Roaming Throne|LCI:258]]` shows one printing: the set and its number.
- `[[symbol:g]]` is a symbol of mana. Some have strange names, so if one does not work, the editor has a button with all of them.

## Images

- `primer.py facts` gives the art of the commander. The one of another card is in its page of Scryfall, as `art_crop`.
- [Scryfall asks](https://scryfall.com/docs/api) for the name of the artist wherever a piece of art is used alone. The text of the image is a good place: `![Adrix and Nev, Twincasters. Art by Andrew Mar](https://...)`.
- The caption goes below, in italics, with both inside the centred part.

## Putting it in the deck

The user does this part: in the page of the deck, *Primer*, paste the text, look at *Preview*, and save. *+ Primer Badge* makes the deck appear as one with a primer. What to look at before saving: that each panel opens and closes, and that no card has lost its link.

If the user asks you to do it in their browser, the address of the primer of their own deck opens the editor with the real text. Copy what there is to a file before you change anything, and save only when they have said yes to the preview.

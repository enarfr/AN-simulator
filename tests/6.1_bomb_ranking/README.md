# Test 6.1. Which are the best Bombs for this deck?

*Step 6, the Bombs of turn 4. It decides which Bombs come in. The whole study is in [Tests and results](../../manuals/test-results.md#61-which-are-the-best-bombs), and all the tests are in [their index](../README.md).*

**Question.** Which green and blue cards of 4 or 5 mana leave the most on the table when they are cast on turn 4, with Adrix and Nev, Twincasters in play? The owner wants tokens at once, and accepts more expensive cards only if they are well worth it.

**Test.** Scryfall gives 719 cards in these colours that could make tokens, including those with X or an extra cost. A program sorted them by the moment when they make the first one, and 154 were scored from their text. Two more searches added 17: nine that had been left out, and the cards with myriad, or similar, that the owner asked for. On 27 December another search looked only at the cards of 4 mana: 244 had not been scored, and after reading them all 34 more were. Each card gets a number, its *pressure*:

> pressure = hit on arrival + what it still gives on the next turns, each part multiplied by the share of attacks that it still has

Half of the games end on turn 6 and half on turn 7, so what is ready to attack on turn 5 counts 1, on turn 6 it counts 0.6 and on turn 7 it counts 0.2. The mana is perfect for now: 3, 4 and 5 mana are cast on turn 4, 6 on turn 5 and 7 on turn 6.

A first version put the cards in the order of the owner in only 60% of the pairs. The owner has commented on 59 cards since then, in eight rounds. This is the ninth version. What the comments changed:

| What the owner said | What the metric does now |
| --- | --- |
| Small creatures without abilities are easy to block. A 4/5 matters more than a 3/3, and flying matters most | The power on the ground counts more the bigger the creature is next to a typical blocker: 38% for a 2/2, 58% for a 3/3 and 91% for an 8/8. Trample adds what exceeds the blocker. Flying power counts whole, and 11% more |
| Awaken the Woods is great because it makes a lot of coloured mana | Mana that lasts counts on every turn, up to the 11 extra mana that the hand can use. Colourless mana counts 69% |
| Copies that are not legendary are for the commander, and the next Bomb explodes | They multiply the tokens of the next Bomb, up to a table that wins the game |
| Tendershoot Dryad is not immediate, but new tokens could not attack anyway | The tokens made in the turns of the rivals count as immediate |
| Octomancer copies in each end step, and Esika's Chariot copies the best token | Both count those copies |
| Giving creatures to a rival is politics. Giving cards is not wanted | Creatures given away no longer take points. Cards do |
| Garruk, Curse Breaker, Nissa, Ascended Animist or Pest Infestation do several things | Each other useful way to play a card adds 3.6 points |
| Precursor Golem dies to one removal, and Selvala's Charge depends on luck | They keep 65% of their hit |
| Esika's Chariot is very good for its cost | A card of 3 or 4 leaves mana for something else on turn 4 |
| Two Saprolings in each turn, like those of Brightcap Badger, are few | A little mana on each turn is worth little: 2 extra mana keep 28% of their value, 4 keep 60% and 6 keep 77% |
| Untapping lands with Garruk Wildspeaker, the graveyard of Wrenn and Seven or the artifacts of Urza give little in this deck | They do not count as other uses |
| Cards that need a strong threat already on the table are "win more", and they are dead after a board wipe | The cards that copy a good creature keep 50% of their hit. No opinion fixes this number: it is the middle of our limits |
| The plan is to make so many creatures that they cannot all be blocked | Each token that arrives beyond the sixth adds 0.5 points |
| Intrude on the Mind gives two small Thopters, and the rest goes to a graveyard that the deck does not use | The rival chooses the worst pile for us, and it keeps 65% |
| Shark Typhoon is slow as an enchantment | Only its cycling counts |
| Into the Fae Court draws three cards, but two 1/1 put no pressure | The cards that are drawn only once count more the bigger the threat that comes with them. With its two 1/1 they count 42% |
| Applied Geometry can make two 6/6 that are lands: they block, and keep the mana for a counterspell | That is another use. Copying something better counts only 50%, because it is "win more" |
| Vivien casts creatures from the top, chooses the ability of the Beasts and finds creatures | The choice and the search are two other uses. Casting from the top counts one card in five, because the deck has 20 creatures in 99 cards |
| Wan Shi Tong needs ways to put cards into libraries, Karn needs artifacts and Mu Yanling needs Vehicles. The deck hardly has them | A card made for a theme that the deck does not have keeps 53% of its pressure |
| Scion of Calamity can be a Bomb, although its copies are exiled after the combat | It is in the main list. A copy that is exiled counts 65% of its attack, because it does not stay or block |
| Biowaste Blob is a Bomb, but it needs at least two turns to be a threat | It is in the main list. Each upkeep needs a Blob and the commander, so each round counts as two permanents that have to survive |
| Council of Reeds has little impact: it is one of the Others, not a Bomb. The cost and the effect of Chittering Dispatcher do not fit | They stay out of the main list, and they do not change the metric |
| Wizards of Thay needs many instants and sorceries | It counts the mana that it saves with those of this deck: 31 of the 64 cards that are not lands. It is 3.1 mana in each attack, because most of them are cheap |
| Phyrexian Processor is a trap: it does nothing at once, and on turn 5 it asks for 4 more mana for creatures without haste | What has to be paid again on turn 5 for creatures that attack on turn 6 does not count: that mana is for another Bomb |
| Hermes is for a deck of birds, Talrand, Sky Summoner for one of many spells, and The Unbeatable Squirrel Girl for one of squirrels | They count as made for another theme. So do Murmuring Mystic and Tolabow, Loch Rascal |
| Bristlebud Farmer makes Food, not creatures. Talrand's Invocation has little impact. Garruk, Unleashed wants the rivals to have more creatures. Kasmina protects from removal of one target, but the rivals prefer to wipe the board | They stay out of the main list |
| Inscription of Insight has several modes and draws. Bestial Incursion is not bad, for its flashback, and Shadowbeast Sighting is the same but worse | They stay in the main list |
| The Earth King is a Bomb. It looks at the power of the creatures and not at their number, but it brings two lands | It stays in the main list, as a good card. Its lands already counted |
| Oko, the Ringleader is a Bomb too, neither good nor bad: this deck does not commit crimes, and the last ability is easy to reach only if Oko makes no Elks | It stays in the main list, as a fine card. The last ability does not count |

There is also a pattern that nobody said. The nine cards that the owner calls very good still give something after the first round, and only a few of the good ones do. So **what arrives after the first round, be it tokens, cards or mana, counts 56% more.** It makes sense: an engine rebuilds the table after a board wipe.

The value of each effect is not chosen by hand. The program tries 12,000 combinations between reasonable limits and keeps the 2% that agree best with the owner. The result agrees in **94%** of the 1,098 pairs of cards that the owner values differently. When the opinion on a card is hidden, it still guesses 92% of its pairs. This is a little optimistic, because the rules were written after reading the comments.

**Result**

The best 25 of 140, without the cards that the owner has ruled out. "Rank in the best variants" is where the card falls in 90% of the combinations kept:

| Rank | Card | Mana paid | Pressure | Hit on arrival | Rank in the best variants | Eighth ranking | The owner says | In the deck | Price |
| ---: | --- | ---: | ---: | ---: | :---: | ---: | --- | :---: | ---: |
| 1 | Quantum Misalignment | 5 | 39.4 | 3.5 | 1-2 | 1 | very good | yes | 3.70 € |
| 2 | Tendershoot Dryad | 5 | 33.2 | 1.7 | 1-3 | 2 | very good | yes | 1.71 € |
| 3 | Octomancer | 5 | 28.5 | 22.8 | 2-4 | 3 | very good | yes | 0.76 € |
| 4 | The Theorist, Jace Beleren | 4 | 23.1 | 7.6 | 4-17 | 4 | very good |  | 38.56 € |
| 5 | Awaken the Woods | 5 | 22.4 | 25.0 | 4-14 | 5 | very good | yes | 12.27 € |
| 6 | Springleaf Parade | 5 | 22.4 | 25.0 | 5-15 | 6 | very good |  | 9.48 € |
| 7 | Nissa, Ascended Animist | 5 | 22.1 | 14.8 | 5-15 | 7 | good | yes | 2.40 € |
| 8 | Garruk, Curse Breaker | 5 | 21.5 | 17.2 | 6-15 | 9 | very good |  | 3.01 € |
| 9 | Access Denied | 5 | 21.4 | 23.2 | 4-16 | 8 | good | yes | 1.89 € |
| 10 | Biowaste Blob | 4 | 21.3 | 2.9 | 3-28 | 10 | good |  | 0.48 € |
| 11 | Overlord of the Hauntwoods | 5 | 21.1 | 17.6 | 4-18 | 12 | good |  | 8.36 € |
| 12 | Esika's Chariot | 4 | 20.8 | 15.2 | 6-17 | 11 | very good | yes | 0.97 € |
| 13 | Sylvan Offering | 5 | 20.1 | 22.2 | 5-18 | 13 | good | yes | 0.28 € |
| 14 | Ember Island Production | 5 | 19.8 | 11.2 | 6-18 | 14 | good |  | 0.19 € |
| 15 | Invoke the Ancients | 5 | 19.3 | 21.1 | 11-20 | 15 | good | yes | 0.18 € |
| 16 | Spell Swindle | 5 | 18.7 | 20.1 | 6-23 | 17 | good | yes | 1.30 € |
| 17 | Multiversal Recruitment | 4 | 18.3 | 8.9 | 10-21 | 16 | good |  | 10.50 € |
| 18 | The Notary Hobbits | 5 | 18.2 | 18.9 | 4-26 | 18 | good |  | 0.29 € |
| 19 | Applied Geometry | 4 | 18.1 | 19.3 | 12-24 | 19 | good |  | 0.18 € |
| 20 | Scion of Calamity | 5 | 17.9 | 8.5 | 10-27 | 21 | good |  | 2.41 € |
| 21 | Vivien, Monsters' Advocate | 5 | 17.8 | 13.0 | 16-24 | 20 | very good | yes | 2.73 € |
| 22 | Tyranid Invasion | 4 | 17.6 | 19.4 | 14-25 | 22 | fine |  | 0.34 € |
| 23 | Irenicus's Vile Duplication | 4 | 17.1 | 8.2 | 15-24 | 23 | good |  | 9.30 € |
| 24 | Pest Infestation | 5 | 15.6 | 16.7 | 19-30 | 24 | good | yes | 0.85 € |
| 25 | The Earth King | 4 | 14.7 | 11.2 | 23-31 | 25 | good |  | 1.35 € |

Bombs of the deck that are lower: Deep Forest Hermit (30), Garruk, Primal Hunter (33), Multiple Choice (57), Scute Swarm (59), Sicarian Infiltrator (110).

Other cards that the owner commented on: Oko, the Ringleader (26), Inscription of Insight (28), Bestial Incursion (31), Freyalise, Llanowar's Fury (32), Autumn Willow, Harmony (34), Mystic Genesis (35), Shadowbeast Sighting (38), Wrenn and Seven (42), Urza, Lord High Artificer (48).

**The cards that the owner has ruled out**

They are not in the list, but their opinions still count for the values. "It would be" is their place in the list above:

| Card | Mana paid | Pressure | It would be |
| --- | ---: | ---: | ---: |
| Council of Reeds | 3 | 23.1 | 4 |
| Chittering Dispatcher | 3 | 20.4 | 13 |
| Wizards of Thay | 4 | 16.9 | 24 |
| Garruk Wildspeaker | 4 | 14.5 | 26 |
| Garruk, Unleashed | 4 | 13.7 | 28 |
| Path of Annihilation | 4 | 13.5 | 29 |
| Talrand's Invocation | 4 | 13.3 | 31 |
| Spontaneous Generation | 4 | 12.6 | 35 |
| Kasmina, Enigmatic Mentor | 4 | 12.4 | 37 |
| Bristlebud Farmer | 4 | 11.9 | 41 |
| Brightcap Badger // Fungus Frolic | 4 | 10.9 | 55 |
| Shark Typhoon | 5 | 10.1 | 67 |
| Wan Shi Tong, All-Knowing | 5 | 8.8 | 83 |
| Precursor Golem | 5 | 8.2 | 92 |
| Karn, Scion of Urza | 4 | 8.1 | 94 |
| Selvala's Charge | 5 | 8.0 | 95 |
| Mu Yanling, Wind Rider | 4 | 7.8 | 96 |
| Into the Fae Court | 5 | 7.5 | 99 |
| Intrude on the Mind | 5 | 7.5 | 99 |
| The Unbeatable Squirrel Girl | 4 | 7.1 | 103 |
| Hermes, Overseer of Elpis | 4 | 6.3 | 114 |
| Talrand, Sky Summoner | 4 | 6.2 | 119 |
| Whirler Rogue | 4 | 5.9 | 122 |
| Phyrexian Processor | 4 | 1.8 | 141 |

**The best 20 of 4 mana**

The owner also wants Bombs of 4 mana. These are the best ones. "In the whole list" is the place among all the Bombs:

| Rank | Card | Cost | Pressure | In the whole list | First token | In the deck | Price |
| ---: | --- | --- | ---: | ---: | --- | :---: | ---: |
| 1 | The Theorist, Jace Beleren | {2}{U}{U} | 23.1 | 4 | at once |  | 38.56 € |
| 2 | Biowaste Blob | {2}{G}{G} | 21.3 | 10 | turn 5 |  | 0.48 € |
| 3 | Esika's Chariot | {3}{G} | 20.8 | 12 | at once | yes | 0.97 € |
| 4 | Multiversal Recruitment | {3}{U} | 18.3 | 17 | at once |  | 10.50 € |
| 5 | Applied Geometry | {2}{G}{U} | 18.1 | 19 | at once |  | 0.18 € |
| 6 | Tyranid Invasion | {3}{G} | 17.6 | 22 | at once |  | 0.34 € |
| 7 | Irenicus's Vile Duplication | {3}{U} | 17.1 | 23 | at once |  | 9.30 € |
| 8 | The Earth King | {3}{G} | 14.7 | 25 | at once |  | 1.35 € |
| 9 | Oko, the Ringleader | {2}{G}{U} | 14.5 | 26 | at once |  | 0.54 € |
| 10 | Inscription of Insight | {3}{U} | 13.7 | 28 | at once |  | 0.22 € |
| 11 | Bestial Incursion | {3}{G} | 13.0 | 31 | at once |  | 0.05 € |
| 12 | Shadowbeast Sighting | {3}{G} | 12.3 | 38 | at once |  | 0.02 € |
| 13 | Eldrazi Confluence | {2}{C}{C} | 12.1 | 40 | at once |  | 15.09 € |
| 14 | Manifestation Sage | {G/U}{G/U}{G/U}{G/U} | 11.9 | 41 | at once |  | 0.17 € |
| 15 | Geist Snatch | {2}{U}{U} | 11.4 | 43 | at once |  | 0.06 € |
| 16 | Glen Elendra's Answer | {2}{U}{U} | 11.4 | 44 | at once |  | 1.15 € |
| 17 | Hunting Triad | {3}{G} | 11.4 | 45 | at once |  | 0.25 € |
| 18 | Rootcast Apprenticeship | {3}{G} | 11.4 | 46 | at once |  | 0.95 € |
| 19 | Trumpeting Herd | {2}{G}{G} | 11.3 | 47 | at once |  | 0.03 € |
| 20 | Urza, Lord High Artificer | {2}{U}{U} | 11.3 | 48 | at once |  | 18.96 € |

The pressure says what a card does when it is cast, but not how often it can be cast. The simulator measures that: today's deck and mulligan, with the real mana base, and Sicarian Infiltrator (5 mana, the Bomb of the deck with the lowest pressure) out for a Bomb of 4. The games are 2 million, the same for each row:

| Deck | Plan success | With cards left | Plan by turn 5 | Second Bomb by turn 6 |
| --- | ---: | ---: | ---: | ---: |
| Today | 63.09 | 45.57 | 82.31 | 58.73 |
| Sicarian Infiltrator becomes a Bomb of {3}{G} | 64.11 | 46.51 | 82.72 | 59.14 |
| Sicarian Infiltrator becomes a Bomb of {3}{U} | 64.11 | 46.51 | 82.72 | 59.14 |
| Sicarian Infiltrator becomes a Bomb of {4} | 64.11 | 46.51 | 82.72 | 59.14 |
| Sicarian Infiltrator becomes a Bomb of {2}{G}{U} | 64.11 | 46.51 | 82.72 | 59.14 |
| Sicarian Infiltrator becomes a Bomb of {2}{G}{G} | 64.06 | 46.46 | 82.67 | 59.08 |
| Sicarian Infiltrator becomes a Bomb of {2}{U}{U} | 63.88 | 46.32 | 82.6 | 58.95 |

- **Each Bomb of 5 that becomes one of 4 adds about 1 point,** and the colours hardly matter: with two blue mana it adds 0.8.
- **Awaken the Woods, Springleaf Parade and Sylvan Offering can also be cast for 4.** The owner does it when there is no more mana. With X=2 the first two have a pressure of 17.1, and with X=3 the third one has 17.1, the same as the 7th of 4 mana.
- **The first seven are clearly the best.** The 7th has 17.1 and the 8th 14.7. The owner has commented on the first 12, and on none of the others except Urza.
- With the real mana base (see the last of the next steps) even the 20th, with 10.3, is above four Bombs of 5 of the deck: Garruk, Primal Hunter (9.8), Invoke the Ancients (9.7), Multiple Choice (8.3) and Sicarian Infiltrator (5.2).

**Cards with myriad, and two that are similar**

When a creature with myriad attacks, it makes a copy that attacks each of the other two rivals. With the commander there are two for each one, so four. They are exiled after the combat, so the question is what stays. Ten legal cards in these colours have myriad or give it. Two others copy themselves without exiling the copies. "It would be" is their place in the list above:

| Card | Mana paid | Pressure | It would be | In the best variants | What it does with the commander | What stays | Price |
| --- | ---: | ---: | ---: | :---: | --- | --- | ---: |
| Council of Reeds | 3 | 23.1 | 4 | 4-13 | Not myriad. If another spell that is not a creature was cast before the combat, each Council makes two more | All of them: 3 on turn 4, 8 on turn 5 and 23 on turn 6, on average. The copies of the commander do not die by the legend rule | 0.62 € |
| Chittering Dispatcher | 3 | 20.4 | 13 | 4-21 | 4 copies, 2/3 | 8 Spawns: 8 colourless mana after the combat, or creatures to block | 0.54 € |
| Giant Space Amoeba | 5 | 15.7 | 24 | 13-39 | Not myriad. Each one makes 2 copies that fly, 3/3, if the rival has a creature | All of them: 3 on turn 5 and 9 on turn 6 | 0.26 € |
| Wizards of Thay | 4 | 16.9 | 24 | 14-27 | 4 copies, 3/3. During the combat, instants and sorceries cost 5 less | What was cast with the 3.1 mana saved, on average | 1.20 € |
| Broodbirth Viper | 5 | 16.3 | 24 | 13-50 | 4 copies, 3/3 | A card for each one that hits: 2 or 3 | 0.43 € |
| Polygoyf | 3 | 13.3 | 31 | 24-61 | 4 copies with trample, as big as the types of card in all the graveyards | Nothing | 0.51 € |
| Scurry of Squirrels | 3 | 12.2 | 39 | 27-75 | 8 copies, 2/2, because it has myriad twice | A +1/+1 counter for each one that hits: 3 or 4 | 1.29 € |
| Auton Soldier | 6 | 10.5 | 61 | 35-98 | It enters as a copy of the commander that is not legendary, and makes 8 more when it attacks | The Soldier, and the tokens made in that combat: with 10 commanders, each one is 1,024 | 11.48 € |
| Blade of Selves | 2 + 4 | 8.8 | 83 | 64-106 | 4 copies of the creature that carries it | What they do when they enter: see below | 3.47 € |
| Caller of the Pack | 7 | 4.8 | 133 | 114-139 | 4 copies with trample, 8/6, on turn 7 | Nothing | 0.63 € |
| Cybermen Squadron | 7 | 2.6 | 140 | 137-141 | 4 copies, 5/5, on turn 7 | Nothing | 19.97 € |

Scion of Calamity also has myriad. It is in the main list, because the owner accepted it.

Blade of Selves has the most synergy with the deck, and it is the only one with landfall. This is what one attack leaves with the commander: 32 Squirrels with Deep Forest Hermit, 32 Insects that fly with Hornet Queen, 56 Plants with Avenger of Zendikar and 7 lands, 24 creatures with Somberwald Beastmaster, 4 lands with Sakura-Tribe Elder (its copies can be sacrificed) and 4 cards with Sicarian Infiltrator. But it costs 6 mana in all, and only in 35% of the games there is one of the cheap ones (Hermit, Elder, Infiltrator or Ohran Frostfang) by turn 4.

**Another card with the first token on turn 5**

It is apart until the owner decides:

| Card | Mana paid | Pressure | It would be | What it does with the commander | Price |
| --- | ---: | ---: | ---: | --- | ---: |
| Elder Gargaroth | 5 | 15.3 | 25 | A 6/6 with vigilance, reach and trample. Each attack or block brings two 3/3 | 3.58 € |

**Cards of 6 or more mana**

Those of the deck, and those above the median of the main list, 9.9:

| Card | Mana paid | Pressure | Hit on arrival | In the deck | Price |
| --- | ---: | ---: | ---: | :---: | ---: |
| Will of the Temur | 6 | 13.1 | 23.5 |  | 1.68 € |
| Titania's Command | 6 | 14.2 | 25.2 |  | 0.74 € |
| Old One Eye | 6 | 12.0 | 21.1 |  | 2.27 € |
| Body of Research | 6 | 11.8 | 21.9 |  | 1.17 € |
| Thunderhawk Gunship | 6 | 10.8 | 14.1 |  | 12.20 € |
| Elemental Spectacle | 6 | 10.7 | 19.8 |  | 0.14 € |
| Gruff Triplets | 6 | 8.1 | 14.6 | yes | 0.55 € |
| Rampaging Baloths | 6 | 6.4 | 6.6 | yes | 0.31 € |
| Avenger of Zendikar | 7 | 4.5 | 22.8 | yes | 0.68 € |
| Hornet Queen | 7 | 3.8 | 20.9 | yes | 0.30 € |
| Koma, Cosmos Serpent | 7 | 3.8 | 6.1 | yes | 5.05 € |

**Conclusion**

- **Quantum Misalignment, Tendershoot Dryad and Octomancer are the best three in almost all the variants,** and the deck has them.
- **Biowaste Blob is 10th, but it is the least certain of the top.** It goes from 3rd to 28th in the best variants, because everything depends on how long the Blob and the commander last. Without the change for its slow start it would be 4th.
- **The deck has 12 of the best 25.** The best four that it does not have are The Theorist, Jace Beleren, Springleaf Parade, Garruk, Curse Breaker and Biowaste Blob. [Revision 2](../8.1_deck_changes/README.md) takes seven of the other 13, and then it has 19.
- **With myriad, Chittering Dispatcher has the most pressure,** because it leaves tokens, but the owner has ruled it out. Cast on turn 4, it leaves 2 mana for a counterspell. After the attack of turn 5 there are 14 mana: 6 of that turn and 8 Spawns.
- **Council of Reeds has more pressure than all of them, but the owner sees it as one of the Others.** It does not have myriad, but it does not need to attack, its copies stay, and in 87% of the games it makes tokens on turn 4.
- **Blade of Selves and Auton Soldier win games, but they are not Bombs of turn 4.** The first one needs the right creature, and the second one attacks on turn 6.
- **The best 25 are the same as before,** with small changes in the order. The two cards of the last comments stay where they were, 25th and 26th.

**Where it still disagrees with the owner.** Vivien, Monsters' Advocate is 21st, and the owner finds her very good. Deep Forest Hermit is 30th and Pest Infestation 24th, both low for what the owner said. On 30 December 2026 the owner took Deep Forest Hermit out of the deck, because of its low impact. Among the cards ruled out, Garruk Wildspeaker, Path of Annihilation and Talrand's Invocation would be between the 26th and the 31st, higher than the owner would put them. In these cases the opinion of the owner weighs more.

**Limits**

- From the 12th place on, the cards are close: 6.1 points separate the 12th from the 25th.
- How much an exiled copy counts is almost a guess: the best variants go from 44% to 95%. If it counted whole, Scion of Calamity would be 5th, and with 40% it would be 26th.
- The mana left on turn 4 helps the cards of 3 mana. Without it, Council of Reeds would be 13th and Chittering Dispatcher 20th.
- The other uses of the cards that the owner has not commented on are a judgement of ours. The best 25 do not change without them, but Council of Reeds would be 15th.
- Myriad needs three rivals. With two it makes half of the copies, and with one it makes none.
- Landfall, board wipes and the synergy between two cards are not counted, except for Blade of Selves.
- The counterspells expect a commander of about 4 mana.

**Next steps**

1. The owner decides whether another card with myriad or similar enters the main list, and Elder Gargaroth.
2. When the mana base is decided, `cast_turn` in `run.py` has to change. With the lands and ramp of 24 December, a cost of 4 keeps 0.91 of its value, one of 5 keeps 0.77, one of 5 with four green mana keeps 0.50, one of 6 keeps 0.41 and one of 7 keeps 0.19. The cards of 4 mana will go up: with those numbers, Esika's Chariot would go from the 12th place to the 6th, and Biowaste Blob from the 10th to the 5th.

Run it with `python tests/6.1_bomb_ranking/run.py` (about ten seconds). `results.csv` has the 205 cards, and `cards.csv` their costs and prices, from Scryfall on 24, 25 and 27 December 2026. `python tests/6.1_bomb_ranking/four_mana.py` measures the Bombs of 4 mana in the simulator, and writes `four_mana.csv`.

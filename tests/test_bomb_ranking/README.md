# Which are the best Bombs for this deck?

**Question.** Which green and blue cards of 4 or 5 mana leave the most on the table when they are cast on turn 4, with Adrix and Nev, Twincasters in play? The owner wants tokens at once, and accepts more expensive cards only if they are well worth it.

**Test.** Scryfall gives 719 cards in these colours that could make tokens, including those with X or an extra cost. A program sorted them by the moment when they make the first one, and 154 were scored from their text. Two more searches added 17: nine that had been left out, and the cards with myriad, or similar, that the owner asked for. Each card gets a number, its *pressure*:

> pressure = hit on arrival + what it still gives on the next turns, each part multiplied by the share of attacks that it still has

Half of the games end on turn 6 and half on turn 7, so what is ready to attack on turn 5 counts 1, on turn 6 it counts 0.6 and on turn 7 it counts 0.2. The mana is perfect for now: 3, 4 and 5 mana are cast on turn 4, 6 on turn 5 and 7 on turn 6.

A first version put the cards in the order of the owner in only 60% of the pairs. The owner has commented on 43 cards since then, in five rounds. This is the sixth version. What the comments changed:

| What the owner said | What the metric does now |
| --- | --- |
| Small creatures without abilities are easy to block. A 4/5 matters more than a 3/3, and flying matters most | The power on the ground counts more the bigger the creature is next to a typical blocker: 36% for a 2/2, 56% for a 3/3 and 90% for an 8/8. Trample adds what exceeds the blocker. Flying power counts whole, and 18% more |
| Awaken the Woods is great because it makes a lot of coloured mana | Mana that lasts counts on every turn, up to the 12 extra mana that the hand can use. Colourless mana counts 68% |
| Copies that are not legendary are for the commander, and the next Bomb explodes | They multiply the tokens of the next Bomb, up to a table that wins the game |
| Tendershoot Dryad is not immediate, but new tokens could not attack anyway | The tokens made in the turns of the rivals count as immediate |
| Octomancer copies in each end step, and Esika's Chariot copies the best token | Both count those copies |
| Giving creatures to a rival is politics. Giving cards is not wanted | Creatures given away no longer take points. Cards do |
| Garruk, Curse Breaker, Nissa, Ascended Animist or Pest Infestation do several things | Each other useful way to play a card adds 3.5 points |
| Precursor Golem dies to one removal, and Selvala's Charge depends on luck | They keep 65% of their hit |
| Esika's Chariot is very good for its cost | A card of 3 or 4 leaves mana for something else on turn 4 |
| Two Saprolings in each turn, like those of Brightcap Badger, are few | A little mana on each turn is worth little: 2 extra mana keep 33% of their value, 4 keep 66% and 6 keep 82% |
| Untapping lands with Garruk Wildspeaker, the graveyard of Wrenn and Seven or the artifacts of Urza give little in this deck | They do not count as other uses |
| Cards that need a strong threat already on the table are "win more", and they are dead after a board wipe | The cards that copy a good creature keep 50% of their hit. No opinion fixes this number: it is the middle of our limits |
| The plan is to make so many creatures that they cannot all be blocked | Each token that arrives beyond the sixth adds 0.5 points |
| Intrude on the Mind gives two small Thopters, and the rest goes to a graveyard that the deck does not use | The rival chooses the worst pile for us, and it keeps 65% |
| Shark Typhoon is slow as an enchantment | Only its cycling counts |
| Into the Fae Court draws three cards, but two 1/1 put no pressure | The cards that are drawn only once count more the bigger the threat that comes with them. With its two 1/1 they count 49% |
| Applied Geometry can make two 6/6 that are lands: they block, and keep the mana for a counterspell | That is another use. Copying something better counts only 50%, because it is "win more" |
| Vivien casts creatures from the top, chooses the ability of the Beasts and finds creatures | The choice and the search are two other uses. Casting from the top counts one card in five, because the deck has 20 creatures in 99 cards |
| Wan Shi Tong needs ways to put cards into libraries, Karn needs artifacts and Mu Yanling needs Vehicles. The deck hardly has them | A card made for a theme that the deck does not have keeps 53% of its pressure |
| Scion of Calamity can be a Bomb, although its copies are exiled after the combat | It is in the main list. A copy that is exiled counts 64% of its attack, because it does not stay or block |
| Wizards of Thay needs many instants and sorceries | It counts the mana that it saves with those of this deck: 31 of the 64 cards that are not lands. It is 3.1 mana in each attack, because most of them are cheap |

There is also a pattern that nobody said. The nine cards that the owner calls very good still give something after the first round, and only a few of the good ones do. So **what arrives after the first round, be it tokens, cards or mana, counts 60% more.** It makes sense: an engine rebuilds the table after a board wipe.

The value of each effect is not chosen by hand. The program tries 12,000 combinations between reasonable limits and keeps the 2% that agree best with the owner. The result agrees in **95%** of the 651 pairs of cards that the owner values differently; the fifth version agreed in 91% of them. When the opinion on a card is hidden, it still guesses 93% of its pairs. This is a little optimistic, because the rules were written after reading the comments.

**Result**

The best 25 of 140. "Rank in the best variants" is where the card falls in 90% of the combinations kept:

| Rank | Card | Mana paid | Pressure | Hit on arrival | Rank in the best variants | Fifth ranking | The owner says | In the deck | Price |
| ---: | --- | ---: | ---: | ---: | :---: | ---: | --- | :---: | ---: |
| 1 | Quantum Misalignment | 5 | 40.5 | 3.6 | 1-2 | 1 | very good | yes | 3.70 € |
| 2 | Tendershoot Dryad | 5 | 34.8 | 1.8 | 1-3 | 2 | very good | yes | 1.71 € |
| 3 | Octomancer | 5 | 28.8 | 22.7 | 2-4 | 3 | very good | yes | 0.76 € |
| 4 | The Theorist, Jace Beleren | 4 | 25.2 | 7.6 | 3-14 | 4 | very good |  | 38.56 € |
| 5 | Awaken the Woods | 5 | 23.5 | 26.2 | 4-12 | 5 | very good | yes | 12.27 € |
| 6 | Springleaf Parade | 5 | 23.5 | 26.2 | 5-13 | 6 | very good |  | 9.48 € |
| 7 | Nissa, Ascended Animist | 5 | 22.6 | 14.6 | 5-15 | 7 | good | yes | 2.40 € |
| 8 | Garruk, Curse Breaker | 5 | 22.2 | 17.5 | 5-15 | 8 | very good |  | 3.01 € |
| 9 | Access Denied | 5 | 22.1 | 24.0 | 4-13 | 10 | good | yes | 1.89 € |
| 10 | Esika's Chariot | 4 | 21.1 | 15.2 | 6-17 | 11 | very good | yes | 0.97 € |
| 11 | Overlord of the Hauntwoods | 5 | 20.9 | 17.4 | 6-17 | 9 | good |  | 8.36 € |
| 12 | Sylvan Offering | 5 | 20.4 | 22.5 | 7-17 | 12 | good | yes | 0.28 € |
| 13 | Ember Island Production | 5 | 20.4 | 11.1 | 7-17 | 13 | good |  | 0.19 € |
| 14 | Invoke the Ancients | 5 | 19.2 | 20.9 | 11-19 | 14 | good | yes | 0.18 € |
| 15 | Multiversal Recruitment | 4 | 18.8 | 8.8 | 12-21 | 18 | good |  | 10.50 € |
| 16 | The Notary Hobbits | 5 | 18.4 | 19.0 | 6-28 | 16 | good |  | 0.29 € |
| 17 | Spell Swindle | 5 | 18.1 | 19.4 | 8-24 | 15 | good | yes | 1.30 € |
| 18 | Scion of Calamity | 5 | 18.0 | 8.4 | 10-28 | apart | good |  | 2.41 € |
| 19 | Irenicus's Vile Duplication | 4 | 18.0 | 8.6 | 13-23 | 21 | good |  | 9.30 € |
| 20 | Vivien, Monsters' Advocate | 5 | 18.0 | 12.7 | 15-24 | 17 | very good | yes | 2.73 € |
| 21 | Applied Geometry | 4 | 17.9 | 19.1 | 13-23 | 19 | good |  | 0.18 € |
| 22 | Tyranid Invasion | 4 | 17.3 | 19.1 | 15-29 | 20 | fine |  | 0.34 € |
| 23 | Pest Infestation | 5 | 16.3 | 17.5 | 17-31 | 24 | good | yes | 0.85 € |
| 24 | The Earth King | 4 | 14.7 | 11.2 | 23-35 | 26 |  |  | 1.35 € |
| 25 | Garruk Wildspeaker | 4 | 14.7 | 10.7 | 23-37 | 27 | bad |  | 2.46 € |

Bombs of the deck that are lower: Deep Forest Hermit (33), Garruk, Primal Hunter (39), Scute Swarm (59), Multiple Choice (63), Sicarian Infiltrator (108).

Other cards that the owner commented on: Path of Annihilation (27), Autumn Willow, Harmony (34), Freyalise, Llanowar's Fury (36), Spontaneous Generation (38), Mystic Genesis (43), Urza, Lord High Artificer (48), Brightcap Badger // Fungus Frolic (49), Wrenn and Seven (51), Shark Typhoon (64), Wan Shi Tong, All-Knowing (85), Into the Fae Court (93), Intrude on the Mind (95), Karn, Scion of Urza (96), Mu Yanling, Wind Rider (97), Precursor Golem (98), Selvala's Charge (103), Whirler Rogue (124).

**Cards with myriad, and two that are similar**

When a creature with myriad attacks, it makes a copy that attacks each of the other two rivals. With the commander there are two for each one, so four. They are exiled after the combat, so the question is what stays. Ten legal cards in these colours have myriad or give it. Two others copy themselves without exiling the copies. "It would be" is their place in the list above:

| Card | Mana paid | Pressure | It would be | In the best variants | What it does with the commander | What stays | Price |
| --- | ---: | ---: | ---: | :---: | --- | --- | ---: |
| Council of Reeds | 3 | 23.8 | 5 | 4-14 | Not myriad. If another spell that is not a creature was cast before the combat, each Council makes two more | All of them: 3 on turn 4, 8 on turn 5 and 23 on turn 6, on average. The copies of the commander do not die by the legend rule | 0.62 € |
| Chittering Dispatcher | 3 | 20.6 | 12 | 5-21 | 4 copies, 2/3 | 8 Spawns: 8 colourless mana after the combat, or creatures to block | 0.54 € |
| Giant Space Amoeba | 5 | 17.5 | 22 | 9-39 | Not myriad. Each one makes 2 copies that fly, 3/3, if the rival has a creature | All of them: 3 on turn 5 and 9 on turn 6 | 0.26 € |
| Wizards of Thay | 4 | 17.0 | 23 | 15-29 | 4 copies, 3/3. During the combat, instants and sorceries cost 5 less | What was cast with the 3.1 mana saved, on average | 1.20 € |
| Broodbirth Viper | 5 | 16.9 | 23 | 12-58 | 4 copies, 3/3 | A card for each one that hits: 2 or 3 | 0.43 € |
| Polygoyf | 3 | 13.2 | 38 | 23-71 | 4 copies with trample, as big as the types of card in all the graveyards | Nothing | 0.51 € |
| Scurry of Squirrels | 3 | 12.1 | 45 | 28-85 | 8 copies, 2/2, because it has myriad twice | A +1/+1 counter for each one that hits: 3 or 4 | 1.29 € |
| Auton Soldier | 6 | 10.9 | 64 | 37-99 | It enters as a copy of the commander that is not legendary, and makes 8 more when it attacks | The Soldier, and the tokens made in that combat: with 10 commanders, each one is 1,024 | 11.48 € |
| Blade of Selves | 2 + 4 | 9.0 | 87 | 62-110 | 4 copies of the creature that carries it | What they do when they enter: see below | 3.47 € |
| Caller of the Pack | 7 | 4.9 | 136 | 118-139 | 4 copies with trample, 8/6, on turn 7 | Nothing | 0.63 € |
| Cybermen Squadron | 7 | 2.6 | 140 | 137-141 | 4 copies, 5/5, on turn 7 | Nothing | 19.97 € |

Scion of Calamity also has myriad. It is in the main list, because the owner accepted it.

Blade of Selves has the most synergy with the deck, and it is the only one with landfall. This is what one attack leaves with the commander: 32 Squirrels with Deep Forest Hermit, 32 Insects that fly with Hornet Queen, 56 Plants with Avenger of Zendikar and 7 lands, 24 creatures with Somberwald Beastmaster, 4 lands with Sakura-Tribe Elder (its copies can be sacrificed) and 4 cards with Sicarian Infiltrator. But it costs 6 mana in all, and only in 35% of the games there is one of the cheap ones (Hermit, Elder, Infiltrator or Ohran Frostfang) by turn 4.

**Other cards with the first token on turn 5**

They are apart until the owner decides:

| Card | Mana paid | Pressure | It would be | What it does with the commander | Price |
| --- | ---: | ---: | ---: | --- | ---: |
| Biowaste Blob | 4 | 31.4 | 3 | One on turn 4, 3 on turn 5, 9 on turn 6 and 27 on turn 7. The size of all of them is their number. It needs the commander in each upkeep | 0.48 € |
| Elder Gargaroth | 5 | 15.5 | 24 | A 6/6 with vigilance, reach and trample. Each attack or block brings two 3/3 | 3.58 € |

**Cards of 6 or more mana**

Those of the deck, and those above the median of the main list, 10.6:

| Card | Mana paid | Pressure | Hit on arrival | In the deck | Price |
| --- | ---: | ---: | ---: | :---: | ---: |
| Will of the Temur | 6 | 14.1 | 25.3 |  | 1.68 € |
| Titania's Command | 6 | 14.1 | 25.0 |  | 0.74 € |
| Old One Eye | 6 | 12.0 | 21.0 |  | 2.27 € |
| Body of Research | 6 | 11.9 | 22.1 |  | 1.17 € |
| Thunderhawk Gunship | 6 | 11.5 | 14.7 |  | 12.20 € |
| Elemental Spectacle | 6 | 10.7 | 19.8 |  | 0.14 € |
| Gruff Triplets | 6 | 8.0 | 14.4 | yes | 0.55 € |
| Rampaging Baloths | 6 | 6.5 | 6.6 | yes | 0.31 € |
| Avenger of Zendikar | 7 | 4.6 | 23.7 | yes | 0.68 € |
| Hornet Queen | 7 | 4.1 | 22.2 | yes | 0.30 € |
| Koma, Cosmos Serpent | 7 | 3.8 | 6.1 | yes | 5.05 € |

**Conclusion**

- **Quantum Misalignment, Tendershoot Dryad and Octomancer are the best three in almost all the variants,** and the deck has them.
- **The deck has 12 of the best 25.** The best four that it does not have are The Theorist, Jace Beleren, Springleaf Parade, Garruk, Curse Breaker and Overlord of the Hauntwoods.
- **With myriad, the best one is Chittering Dispatcher,** because it leaves tokens. Cast on turn 4, it leaves 2 mana for a counterspell. After the attack of turn 5 there are 14 mana: 6 of that turn and 8 Spawns.
- **Council of Reeds is better than all of them.** It does not have myriad, but it does not need to attack, its copies stay, and in 87% of the games it makes tokens on turn 4.
- **Blade of Selves and Auton Soldier win games, but they are not Bombs of turn 4.** The first one needs the right creature, and the second one attacks on turn 6.
- **Wan Shi Tong, Karn and Mu Yanling leave the best 25.** Scion of Calamity, The Earth King and Garruk Wildspeaker enter. The owner does not want the last one.

**Where it still disagrees with the owner.** Vivien, Monsters' Advocate is 20th, and the owner finds her very good. Deep Forest Hermit is 33rd and Pest Infestation 23rd, both low for what the owner says. Garruk Wildspeaker (25) and Path of Annihilation (27) are higher than the owner would put them. In these cases the opinion of the owner weighs more.

**Limits**

- From the 12th place on, the cards are close: 5.7 points separate the 12th from the 25th.
- How much an exiled copy counts is almost a guess: the best variants go from 45% to 89%. If it counted whole, Scion of Calamity would be 7th, and with 40% it would be 27th.
- The mana left on turn 4 helps the cards of 3 mana. Without it, Council of Reeds would be 14th and Chittering Dispatcher 23rd.
- The other uses of the cards that the owner has not commented on are a judgement of ours. The best 25 do not change without them, but Council of Reeds would be 14th.
- Myriad needs three rivals. With two it makes half of the copies, and with one it makes none.
- Landfall, board wipes and the synergy between two cards are not counted, except for Blade of Selves.
- The counterspells expect a commander of about 4 mana.

**Next steps**

1. The owner decides which of the cards with myriad or similar enter the main list, and Biowaste Blob. Council of Reeds and Chittering Dispatcher cost 3, and the owner asked for 4 or 5.
2. When the mana base is decided, `cast_turn` in `run.py` has to change. With the lands and ramp of 24 December, a cost of 4 keeps 0.91 of its value, one of 5 keeps 0.77, one of 5 with four green mana keeps 0.50, one of 6 keeps 0.41 and one of 7 keeps 0.19. The cards of 4 mana will go up: with those numbers, Esika's Chariot would go from the 10th place to the 5th.

Run it with `python tests/test_bomb_ranking/run.py` (about ten seconds). `results.csv` has the 171 cards, and `cards.csv` their costs and prices, from Scryfall on 24 and 25 December 2026.

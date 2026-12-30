# Revision 1 of the deck

*Saved on 30 December 2026. Nothing in this folder changes any more. The documents in use are the ones in [`manuals/`](../../manuals).*

Revision 1 is the decklist of that day and the 18 changes that the study proposed for it:

|  | Lands | Ramp | Bombs | Draw | Others | Plan success | With cards left |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| The decklist, with its mulligan rule | 36 | 15 | 17 | 5 | 27 | 63.1 | 45.6 |
| **The proposed deck, with the new rule** | **38** | **13** | **23** | **5** | **23** | **81.5** | **65.9** |

*A card with two types counts in both, so the numbers of a row add up to more than 99. If six cards are only kept with a ramp piece, the proposed deck gets 83.1 and 65.9.*

## What is here

| To know... | Read |
| --- | --- |
| Which cards could change, which hands to keep and why, in the order of a game | [Tests and results](test-results.md) ([PDF](test-results.pdf)) |
| How the simulator works | [Simulation manual](simulation-manual.md) ([PDF](simulation-manual.pdf)) |
| How the recommended numbers and mulligan were found, in full detail | [Optimization report](optimization-report.md) ([PDF](optimization-report.pdf)) |
| The cards of the deck, before the changes | [Decklist](decklist.txt) |

The tests and the simulator are not copied here. Git keeps them as they were in [commit f34ae0a](https://github.com/enarfr/AN-simulator/tree/f34ae0a0ff37da50eacd70dfcce4912fe46332da), and the links of these documents go there. This puts that version of the whole project in a folder next to this one, to run it again:

```bash
git worktree add --detach ../AN-simulator-revision-1 f34ae0a
```

## The 18 changes

| Type | Comes in | Leaves |
| --- | --- | --- |
| Land | Barkchannel Pathway | Myriad Landscape |
| Land | Misty Rainforest | Island |
| Land | Waterlogged Grove | Mosswort Bridge |
| Land | Willowrush Verge | Littjara Mirrorlake |
| Land and Other | Bridgeworks Battle | *An Other* |
| Land and Other | Sink into Stupor | *An Other* |
| Ramp | Birds of Paradise | Lotus Cobra |
| Ramp | Search for Tomorrow | Planar Genesis |
| Ramp | Utopia Sprawl | Growth Spiral |
| Ramp | Wild Growth | Explore |
| Bomb | Applied Geometry | *An Other* |
| Bomb | Biowaste Blob | Gruff Triplets |
| Bomb | Irenicus's Vile Duplication | Ilysian Caryatid |
| Bomb | Multiversal Recruitment | Kenrith's Transformation |
| Bomb | The Earth King | Fanatic of Rhonas |
| Bomb | Tyranid Invasion | Rapid Hybridization |
| Draw | Portent | Brainstorm |
| Draw | Serum Visions | Opt |

The owner had decided the new mulligan rule, the 38 lands, and that Koma, Cosmos Serpent and Twitching Doll stay. The rest was a proposal, and the three Others without a name had not been chosen.

"""Do glue cards repair the hands of this deck? What its bad hands lack, and what 8 places can give.

    python tests/test_glue_cards/run.py

10 seconds. It writes results.csv here.
"""
import csv
import sys
from collections import Counter
from pathlib import Path

HERE, ROOT = Path(__file__).parent, Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.optimization import B, D, HAND_INDEX, HANDS, L, O, R, counts, hand_weights, real_deck, rule_policy, simulate, summary

SEVEN = [{"L": 2, "R": 1, "B": 1}, {"L": 3, "Lmax": 4, "R": 1, "Rmax": 1}]
RULE = rule_policy((SEVEN, SEVEN, [{"L": 2, "R": 1}, {"L": 3, "B": 1}], [{"L": 2}, {"L": 1, "R": 1}], {}),
                   n_mulligans=4, priority=(R, L, O, D, B), hold={"L": 3, "R": 1, "B": 1})
rows = []


# --- 1. The question of the video, asked to every hand: which card would have saved it? --------
def index(h):
    return HAND_INDEX[h[O], h[L], h[R], h[B]]


keep = RULE[0][0]                            # first hand of 7 cards
names = {L: "a land", R: "a ramp piece", B: "a Bomb"}
for label, deck in (("today's deck", counts(36, 15, 17, 5)), ("recommended deck", counts(37, 11, 20, 5))):
    weights, saved, bad = hand_weights(deck), Counter(), 0
    for i, h in enumerate(HANDS):
        if keep[i]:
            continue
        bad += weights[i]
        fixes = set()
        for out in (O, D, L, R, B):          # change one card, the least useful first
            if h[out] == 0:
                continue
            for new in names:
                other = h.copy()
                other[out] -= 1
                other[new] += 1
                if keep[index(other)]:
                    fixes.add(names[new])
            if fixes:
                break
        saved[" or ".join(sorted(fixes)) or "none, it needs two changes"] += weights[i]
    print(f"\n1. {label}: {100 * bad:.1f}% of the first hands are not a keep. What would have saved them:")
    for what, p in saved.most_common():
        print(f"   {100 * p / bad:5.1f}%  {what}")
        rows.append({"part": "what the bad hands lack", "deck": label, "change": what, "share of the bad hands (%)": round(100 * p / bad, 1)})

# --- 2. The same 8 places, used in other ways --------------------------------------------------
CUT, ADD = ["Planar Genesis", "Growth Spiral", "Lotus Cobra", "Explore"], "BBBL"
EIGHT = ["Ezuri's Predation", "Craterhoof Behemoth", "Somberwald Beastmaster", "Avenger of Zendikar", "Koma, Cosmos Serpent",
         "Rampaging Baloths", "Gruff Triplets", "Season of Weaving"]
print("\n2. Recommended deck. Its 8 most expensive Others become...")
print("   change | plan | with cards left | second Bomb | first hand kept | cards in the hand kept | spent turns 5-8 | nothing useful T8")
# "D" costs 1 and only draws a card. Preordain also chooses it: scry 2
for label, add in (("nothing changes", ""), ("8 cheap draw spells", "D" * 8), ("8 copies of Preordain", ["Preordain"] * 8), ("8 Bombs of 5 mana", "B" * 8), ("8 ramp pieces", "R" * 8),
                   ("4 cheap draw spells and 4 Bombs", "DDDDBBBB"), ("2 lands, 2 ramp pieces and 4 Bombs", "LLRRBBBB")):
    games = simulate(real_deck(CUT + EIGHT[:len(add)], [*ADD, *add], real_costs=True), RULE, n_sim=1_000_000)
    s = summary(games, ("T4", "T4g3", "B2", "hand", "mana58", "empty8"))
    first = 100 * (games[:, 10] == 0).mean()                 # column of the mulligans taken
    rows.append({"part": "eight places", "deck": "recommended deck", "change": label, "plan success": round(s["T4"], 1),
                 "with cards left": round(s["T4g3"], 1), "second Bomb": round(s["B2"], 1), "first hand kept": round(first, 1),
                 "cards in the hand kept": round(s["hand"], 2), "mana spent on turns 5 to 8": round(s["mana58"], 1),
                 "no useful card on turn 8": round(s["empty8"], 1)})
    print("  ", *list(rows[-1].values())[2:], sep=" | ", flush=True)

with open(HERE / "results.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, list(dict.fromkeys(k for r in rows for k in r)))
    writer.writeheader()
    writer.writerows(rows)

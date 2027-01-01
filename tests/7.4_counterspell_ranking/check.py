"""Repeats the numbers of the ranking in other ways.

    python tests/7.4_counterspell_ranking/check.py               # the three checks (about 3 minutes on 4 cores)
    python tests/7.4_counterspell_ranking/check.py same look     # only some of them

    same     the games are the ones of tests/5.1_ramp_ranking/pieces.py, one by one: looking at them does not change them
    look     what can be paid, against the same question answered with the mana of two spells added up
    values   the value of 17 cards, one play of a rival at a time and with the text of each card written again, in plain Python
"""
import random
import sys
import time

import numpy as np

import games as g
import rivals
import score
from cards import CARDS
from lib import mana as m
from lib.mana import NEEDS_BLUE, NEEDS_GREEN, SHORT_MANA, Pool

SEED = 2027                              # the one of run.py


def same(n=100_000):
    base, opening, cards, extra, ramp = g.deck_with(g.DECEMBER_31)
    theirs = g.pieces._games(n, base, g.cheapest_stay(opening), cards, extra, ramp, *g.RULE, SEED, g.pieces.SIMULATOR._replace(turns=g.LAST), g.bits(g.NEED))
    ours, _ = g.play(n, SEED, held=False)
    assert np.array_equal(theirs, ours)
    print(f"same: the {n:,} games are those of pieces.py")


def look(n=20_000):
    base, opening, cards, extra, ramp = g.deck_with(g.DECEMBER_31)
    names, game, rng = g.names_of(cards), g.engine(), random.Random(5)
    ids = sorted(set(base.tolist()))
    bombs, blues = [c for c in ids if cards.types[c] == g.pieces.B], [c for c in ids if names[c] in g.BLUE_CARDS]
    whether = lambda chosen: np.array([int(name in chosen) for name in names])
    nothing = np.zeros((len(names), 2), dtype=np.int64)
    seen = game.Seen(np.array(list(g.COSTS.values())), whether(g.BLUE_CARDS), nothing, nothing, whether({"Island", "Breeding Pool"}), whether(()))

    def can(sources, *spells):
        """There is a way of paying for all of them when there are enough sources in all, of each colour, and of the two together."""
        free, green, blue, both = sources
        mana, needs_green, needs_blue = (sum(s[k] for s in spells) for k in range(3))
        return (mana <= sum(sources) and needs_green <= green + both and needs_blue <= blue + both and needs_green + needs_blue <= green + blue + both)

    def slow(sources, hand, there):
        cost_of = lambda c: (SHORT_MANA if cards.short[c] and sum(sources) == SHORT_MANA else int(cards.cost[c]),
                             int(cards.mana[c, NEEDS_GREEN]), int(cards.mana[c, NEEDS_BLUE]))
        plays = [(c, cost_of(c)) for c in hand if cards.types[c] == g.pieces.B] if there else [(None, (m.COMMANDER_MANA, *map(int, cards.commander[:2])))]
        plays = [(c, cost) for c, cost in plays if can(sources, cost)]
        blue = [sum(names[c] in g.BLUE_CARDS for c in hand) - (names[c] in g.BLUE_CARDS if c is not None else 0) for c, _ in plays]
        alone = sum(1 << k for k, cost in enumerate(g.COSTS.values()) if can(sources, cost))
        left = sum(1 << k for k, cost in enumerate(g.COSTS.values()) if any(can(sources, play, cost) for _, play in plays))
        return alone, left, (2 if there else 1) if plays else 0, max(blue) if plays else sum(names[c] in g.BLUE_CARDS for c in hand)

    after = 0
    for _ in range(n):
        free, green, blue, both = sources = [rng.choice((0, 0, 1, 2)), rng.randint(0, 4), rng.randint(0, 3), rng.randint(0, 2)]
        hand = [rng.choice(bombs) for _ in range(rng.randint(0, 2))] + [rng.choice(blues) for _ in range(rng.randint(0, 2))] + [rng.choice(ids)]
        rng.shuffle(hand)
        there, out = rng.random() < 0.6, np.zeros(len(g.LOOKS), dtype=np.int32)
        game._look(np.array(hand + [0] * (48 - len(hand)), dtype=base.dtype), len(hand), cards, seen, Pool(free, green + blue, green, green, both), there, 0, out)
        got, right = tuple(int(out[k]) for k in (g.ALONE, g.LEFT, g.PLAY, g.BLUES)), slow(sources, hand, there)
        assert got == right, (sources, [names[c] for c in hand], there, got, right)
        after += got[1] > 0
    print(f"look: {n:,} hands, {after:,} of them with mana left after the main play, and none is different")


class State:
    """One game after one of our turns, for `play_card`."""

    def __init__(self, game, t, alive):
        self.game, self.t, self.alive = game, t, alive

    def at(self, what, t):
        return int(self.game[t - g.FIRST][what])

    def can(self, cost, t=None):
        """'yes' besides the main play, 'instead' of it, or ''."""
        t, k = t or self.t, list(g.COSTS).index(cost)
        alone, left = self.at(g.ALONE, t) >> k & 1, self.at(g.LEFT, t) >> k & 1
        if self.at(g.PLAY, t) == 0:
            return "yes" if alone else ""
        return "yes" if left else "instead" if alone else ""

    def worth(self, cost):
        """What it is worth to have that cost ready."""
        how = self.can(cost)
        if how != "instead":
            return 1.0 if how else 0.0
        mana = g.COSTS[cost][0]
        free = 1 - mana / max(self.at(g.MANA, self.t), mana)
        return 0.3 + 0.4 * free if self.at(g.CAST, self.t - 1) else 0.35 * free

    def commander(self, instead=False):
        return self.alive and self.at(g.THERE, self.t - instead) > 0

    def others(self, instead=False):
        return self.at(g.CREATURES, self.t - instead) - (self.at(g.THERE, self.t - instead) > 0)

    def creatures(self, instead=False):
        return self.others(instead) + self.commander(instead)

    def power(self, instead=False):
        power = self.at(g.POWER, self.t - instead)
        return power if self.alive or power > 2 else min(1, self.creatures(instead))


# The central values, written again
CARD, THEIRS, TREASURES, KEPT, ALIVE = 0.15, 0.5, 0.5, 0.8, 0.85
SHARE = {"wipe": 0.60, "win": 0.20, "commander": 0.08, "stop": 0.12}


def values(n=100_000, seed=11):
    _, looks = g.play(n, SEED)
    rng, crowd = random.Random(seed), np.random.default_rng(seed)
    rows = [{k: rivals.PLAYS[k][i].item() for k in rivals.PLAYS} for i in range(len(rivals.PLAYS["class"]))]
    mana = {t: rivals.mana_for(t).tolist() for t in rivals.TURNS}
    drawn, weights = [], []
    for kind, share in SHARE.items():
        mine = []
        for r in rows:
            if rivals.KINDS[r["class"]] == kind:
                paid = 6 if r["x"] else r["mana paid"]
                for t in rivals.TURNS:
                    mine.append((r, t, paid, r["part"] * r["share"] * r["edhrec_rank"] ** -0.6 * sum(p for k, p in enumerate(mana[t]) if k >= paid)))
        whole = sum(w for *_, w in mine)
        drawn += [(r, t, paid, kind) for r, t, paid, _ in mine]
        weights += [share * w / whole for *_, w in mine]

    def pays(r, t, paid, tax):
        """Whether the rival pays the tax."""
        if r["x"] or not tax:
            return False
        has = rng.choices(range(len(mana[t])), [p if k >= paid else 0 for k, p in enumerate(mana[t])])[0]
        return has - paid >= tax and rng.random() < KEPT * (0.5 if r["our turn"] else 1)

    def play_card(name, s, r, t, paid, kind):
        """What the card is worth against this play: 1 is to stop it, and nothing else."""
        if r["cannot be countered"]:
            return 0.0
        creature = r["creature"] > 0
        if name == "Counterspell":
            return s.worth("UU")
        if name == "Mana Drain":
            return s.worth("UU") * (1 + 2 * CARD)
        if name == "Arcane Denial":
            return s.worth("1U") * (1 + CARD * (1 - 2 * THEIRS))
        if name == "Negate":
            return 0 if creature else s.worth("1U")
        if name == "Swan Song":
            return s.worth("U") if r["instant"] or r["sorcery"] or r["enchantment"] else 0
        if name == "An Offer You Can't Refuse":
            return 0 if creature else s.worth("U") * (1 - CARD * TREASURES)
        if name == "Mana Leak":
            ready = s.worth("1U")
            return ready if ready and not pays(r, t, paid, 3) else 0
        if name == "Force of Will":
            return max(s.worth("3UU"), 1 - CARD if s.at(g.BLUES, t) > 0 else 0)
        if name == "Force of Negation":
            return 0 if creature else max(s.worth("1UU") * (1 + 0.25 * CARD), 1 - 0.75 * CARD if not r["our turn"] and s.at(g.BLUES, t) > 0 else 0)
        if name == "Fierce Guardianship":
            return 0 if creature else 1 if s.commander() else s.worth("2U")
        if name == "Flare of Denial":
            return max(s.worth("1UU"), 1 - 2 * CARD if s.commander() else 0)
        if name == "Wizard's Retort":
            how = s.can("UU")
            return max(s.worth("1UU"), s.worth("UU") if how and s.commander(how == "instead") else 0)
        if name == "Long River's Pull":
            return s.worth("UU") * (1 if creature else 1 - THEIRS * CARD)
        if name == "Wash Away":
            return max(s.worth("1UU"), s.worth("U") if kind == "commander" else 0)
        if name == "Pact of Negation":
            return 0.75 if s.at(g.ALONE, t + 1) >> list(g.COSTS).index("3UU") & 1 else 0
        if name == "Unified Will":
            how = s.can("1U")
            theirs = crowd.poisson(crowd.gamma(2.0, (1.5 if kind == "wipe" else 3.0) / 2.0))
            return s.worth("1U") if how and s.creatures(how == "instead") > theirs else 0
        if name == "Artistic Refusal":
            best = 0
            for instead in (False, True):
                turn = t - instead
                there = s.commander(instead)
                old = s.at(g.CREATURES, turn - 1) - (s.at(g.THERE, turn - 1) > 0) if turn > g.FIRST else 0
                generic = min(4, max(0, 4 - max(0, max(0, s.others(instead) - old) + old // 2 - 1)))
                cost = (str(generic) if generic else "") + ("U" if there else "UU")
                how = s.can(cost)
                if how == "yes" and not instead:
                    best = 1
                elif how and instead:
                    mana_paid = g.COSTS[cost][0]
                    free = 1 - mana_paid / max(s.at(g.MANA, t), mana_paid)
                    best = max(best, 0.3 + 0.4 * free if s.at(g.CAST, t - 1) else 0.35 * free)
            return best * (1 + 1.2 * CARD)
        raise KeyError(name)

    names = ("Mana Drain", "Force of Will", "Fierce Guardianship", "Flare of Denial", "Artistic Refusal", "Arcane Denial", "Force of Negation", "Swan Song",
             "Pact of Negation", "An Offer You Can't Refuse", "Counterspell", "Wizard's Retort", "Long River's Pull", "Negate", "Unified Will", "Wash Away", "Mana Leak")
    total, squares = np.zeros(len(names)), np.zeros(len(names))
    for k in rng.choices(range(len(drawn)), weights, k=n):
        r, t, paid, kind = drawn[k]
        state = State(looks[rng.randrange(len(looks))], t, rng.random() < ALIVE)
        v = np.array([play_card(name, state, r, t, paid, kind) for name in names])
        total, squares = total + v, squares + v * v
    mean = total / n
    error = np.sqrt((squares / n - mean ** 2) / n)
    chosen = [CARDS[score.NAMES.index(name)]._replace(alt=()) for name in names]       # the other uses are left out here
    kept, score.CARDS = score.CARDS, chosen
    right = [score.value(card, cases, score.CENTRE, score.MIDDLE) for card, cases in zip(chosen, score.measure_all(looks))]
    score.CARDS = kept
    for name, a, b, e in zip(names, right, mean, error):
        print(f"   {name:27} score.py {a:.4f}   one by one {b:.4f} +- {e:.4f}   {(b - a) / e:+.1f} errors")
    assert all(abs(b - a) < 4 * e for a, b, e in zip(right, mean, error))
    print(f"values: the {len(names)} cards agree in {n:,} plays")


if __name__ == "__main__":
    for part in sys.argv[1:] or ("same", "look", "values"):
        start = time.time()
        {"same": same, "look": look, "values": values}[part]()
        print(f"   {time.time() - start:.0f} s")

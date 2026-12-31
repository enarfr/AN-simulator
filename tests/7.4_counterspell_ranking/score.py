"""The score of a counterspell: how much of what matters it stops, in the round after our turns 4, 5 and 6. 100 is Counterspell.

    a counterspell that is paid besides the main play of the turn (the commander, or a Bomb) stops the spell, and that is worth 1
    if it can only be paid instead of the main play, it is worth less: see `least`, `most`, `soon_least` and `soon_most`
    what else the card gives, or costs, is counted in cards, and a card is worth `card`

The numbers of PARAMETERS are assumptions. Each one has limits, and `variants` repeats the ranking with other values between them.
"""
import numpy as np

import games as g
from cards import CARDS
from rivals import AS_MANY, CAN, HITS, KINDS, LIMIT, PLAYS, TAX, TURNS

AFTER, INSTEAD, TOO_SOON = range(3)                      # paid besides the main play, or instead of it: with a Bomb in play already, or without any
POPULARITY = (0.3, 0.6, 0.9)                             # a play weighs rank ** -x, with one of these. The central ranking has the second one
MIDDLE = 1

# The central value of each assumption, and its limits
PARAMETERS = dict(
    wipe=(60, 45, 75), win=(20, 10, 30), commander=(8, 0, 16), stop=(12, 4, 20),         # the weight of each class of plays
    least=(0.3, 0.15, 0.45), most=(0.7, 0.55, 0.85),             # instead of the second Bomb: with no mana left for anything else, and with all of it
    soon_least=(0.0, 0.0, 0.1), soon_most=(0.35, 0.2, 0.5),      # instead of the commander or the first Bomb, the same
    alive=(0.85, 0.7, 0.95),                                     # the commander is still in play
    card=(0.15, 0.08, 0.25),                                     # a card, next to stopping an important play
    theirs=(0.5, 0.25, 0.9), treasures=(0.5, 0.25, 1.0),         # a card, and two Treasures, for a rival: in cards of ours
    kept=(0.8, 0.6, 1.0),                                        # the part of their free mana that the rivals keep for a tax
    hand=(0.4, 0.25, 0.55), library=(0.6, 0.45, 0.75), delay=(0.8, 0.65, 0.95),          # what is left of the answer if the spell comes back
    next_turn=(0.75, 0.6, 0.9),                                  # Pact of Negation: the next turn is for paying it
    lost=(2.0, 1.0, 3.0),                                        # the commander, in cards: it costs 6 mana to have it back
    helpers=(1.0, 0.0, 2.0),                                     # convoke: the place in HELPERS
    turn4=(1, 0.5, 1.5), turn5=(1, 0.5, 1.5), turn6=(1, 0.5, 1.5),                       # the weight of each turn
    gains=(1, 0.5, 1.5), uses=(1, 0.5, 1.5),                     # what cards.py says that a card gives, and its other uses
)
CENTRE = {k: v[0] for k, v in PARAMETERS.items()}
# The creatures that help with convoke, few, some or many: the share of the old ones that did not attack, and how many the rivals have killed
HELPERS = ((0.0, 2), (0.5, 1), (1.0, 0))


class Games:
    """What there is in each game after our turns 3 to 7, with the commander alive or not."""

    def __init__(self, looks, alive):
        turns = range(g.FIRST, g.LAST + 1)
        self.n, self.look, self.helpers = len(looks), lambda what, t: looks[:, t - g.FIRST, what], HELPERS[1]
        look = self.look
        self.play, self.bomb = {t: look(g.PLAY, t) > 0 for t in turns}, {t: look(g.CAST, t) > 0 for t in turns}
        self.there = {t: (look(g.THERE, t) > 0) & alive for t in turns}
        self.others = {t: look(g.CREATURES, t) - (look(g.THERE, t) > 0) for t in turns}
        self.creatures = {t: self.others[t] + self.there[t] for t in turns}
        self.power = {t: look(g.POWER, t) if alive else np.where(look(g.POWER, t) > 2, look(g.POWER, t), np.minimum(self.creatures[t], 1)) for t in turns}

    def can(self, cost, t):
        return self.look(g.ALONE, t) >> list(g.COSTS).index(cost) & 1 > 0

    def paid(self, cost, t):
        """Whether it is paid besides the main play of the turn, whether it can only be paid instead of it, and the part of the mana that is then left."""
        mana = g.COSTS[cost][0]
        besides = np.where(self.play[t], self.look(g.LEFT, t) >> list(g.COSTS).index(cost) & 1 > 0, self.can(cost, t))
        return besides, self.can(cost, t) & ~besides, 1 - mana / np.maximum(self.look(g.MANA, t), mana)

    def true(self, need, t, after):
        """Whether what a mode needs is there: at the end of the turn or, if its main play is given up, at the end of the one before."""
        s = t if after else t - 1
        return {
            "": lambda: np.ones(self.n, bool), "commander": lambda: self.there[s], "blue card": lambda: self.look(g.BLUES, t) > 0,
            "Island": lambda: self.look(g.ISLAND, t) > 0, "Island in hand": lambda: self.look(g.ISLANDS, t) > 0,
            "a creature": lambda: self.creatures[s] >= 1, "more creatures": lambda: self.creatures[s] >= 1, "another creature": lambda: self.others[s] >= 1,
            "tapped creature": lambda: self.others[t - 1] >= 1, "a token": lambda: self.bomb[s] & (self.others[s] >= 1),
            "blue token": lambda: self.look(g.TOKENS, s) > 0, "power 4": lambda: self.power[s] >= 4,
            "foretold": lambda: np.any([self.paid("2", u)[0] for u in range(g.FIRST, t)], axis=0),
            "cast before": lambda: np.any([self.paid("3U", u)[0] for u in range(g.FIRST, t)], axis=0),
            "five next turn": lambda: self.can("3UU", t + 1)}[need]()

    def convoke(self, t):
        """{4}{U}{U} with convoke: the commander pays for a blue mana, and each other creature that helps for one of the rest."""
        (untapped, dead), out = self.helpers, []
        for after in (True, False):
            s = t if after else t - 1
            old = self.others[s - 1] if s > g.FIRST else np.zeros(self.n, int)
            help_ = np.clip(np.maximum(self.others[s] - old, 0) + (old * untapped).astype(int) - dead, 0, 4)
            ok, free = np.zeros(self.n, bool), np.zeros(self.n)
            for there, costs in ((True, "4U 3U 2U 1U U"), (False, "4UU 3UU 2UU 1UU UU")):
                for k, cost in enumerate(costs.split()):
                    here = (self.there[s] == there) & (help_ == k)
                    besides, instead, left = self.paid(cost, t)
                    ok |= here & (besides if after else besides | instead)
                    free = np.where(here, left, free)
            out.append((ok, free))
        return out[0][0], out[1][0] & ~out[0][0], out[1][1]

    def ways(self, mode, t):
        """The same as `paid`, for a mode of a card."""
        if mode.pay == "convoke":
            return self.convoke(t)
        if mode.pay == "free":
            return self.true(mode.need, t, True), np.zeros(self.n, bool), np.zeros(self.n)
        besides, instead, free = self.paid(mode.pay, t)
        if mode.need == "cast before":               # or it took the place of a Bomb in an earlier turn, and that also gives up a play
            ready = self.true(mode.need, t, True)
            earlier = np.any([self.can("3U", u) for u in range(4, t)], axis=0) if t > 4 else np.zeros(self.n, bool)
            return besides & ready, besides & ~ready & earlier, np.zeros(self.n)
        return besides & self.true(mode.need, t, True), instead & self.true(mode.need, t, False), free


def given_up(free, bomb):
    """What a counterspell is worth, with the central values, if the main play of the turn is given up for it."""
    p = CENTRE
    return np.where(bomb, p["least"] + (p["most"] - p["least"]) * free, p["soon_least"] + (p["soon_most"] - p["soon_least"]) * free)


ROUGH = {0: 1.0, 1: 0.35, 2: 0.5, 3: 0.65, 4: 0.8, 5: 0.9, "power": 0.7}         # what a tax stops: only to choose the mode


def chosen(card, games):
    """Which mode is used in each game, against each group of plays that the same modes can stop. It gives the group and an array
    [turn, mode, status, bucket, 2]: the share of the games, and the same times the mana that is left. The bucket is what a tax or a comparison
    looks at: our creatures, or the greatest power among them."""
    can_stop = sum(HITS[m.hits].astype(int) << i for i, m in enumerate(card.modes))
    ways = {(i, t): games.ways(m, t) for i, m in enumerate(card.modes) for t in TURNS}
    for group in np.unique(can_stop[can_stop > 0]):
        out = np.zeros((len(TURNS), len(card.modes), 3, LIMIT, 2))
        for k, t in enumerate(TURNS):
            best, value, bomb = np.full(games.n, -1), np.full(games.n, -9.0), games.bomb[t - 1]
            for i, m in enumerate(card.modes):
                if group >> i & 1:
                    loss = CENTRE["lost"] if m.loss == "commander" else m.loss
                    worth = (CENTRE[m.keeps.replace(" ", "_")] if m.keeps else 1.0) * ROUGH[m.tax] - CENTRE["card"] * (loss + CENTRE["theirs"] * m.gives)
                    besides, instead, free = ways[i, t]
                    for ok, here, status in ((besides, worth, AFTER), (instead, worth * given_up(free, bomb), np.where(bomb, INSTEAD, TOO_SOON))):
                        better = ok & (here > value)
                        value, best = np.where(better, here, value), np.where(better, i * 3 + status, best)
            for i, m in enumerate(card.modes):
                for status in range(3):
                    mine, turn = best == i * 3 + status, t if status == AFTER else t - 1
                    seen = games.power[turn] if m.tax == "power" else games.creatures[turn] if m.need == "more creatures" else np.zeros(games.n, int)
                    bucket = np.clip(seen[mine], 0, LIMIT - 1)
                    out[k, i, status, :, 0] = np.bincount(bucket, minlength=LIMIT) / games.n
                    out[k, i, status, :, 1] = np.bincount(bucket, ways[i, t][2][mine], minlength=LIMIT) / games.n
        yield can_stop == group, out


# The weight of each play, [class, play, turn], for each exponent of the popularity
WEIGHT = [(PLAYS["part"] * PLAYS["share"] * PLAYS["edhrec_rank"] ** -x)[None, :, None] * CAN[None] * (PLAYS["class"] == np.arange(len(KINDS))[:, None])[:, :, None]
          for x in POPULARITY]
TOTAL = [w.sum(axis=1) for w in WEIGHT]


def measure(card, games):
    """For each exponent, class, turn, mode and status: what the card reaches, and the part of it that a rival can save. And how often its other
    uses are paid, by turn and status."""
    reach, saved = np.zeros((2, len(POPULARITY), len(KINDS), len(TURNS), len(card.modes), 3, 2))
    for group, share in chosen(card, games):
        for e, weight in enumerate(WEIGHT):
            w = weight[:, group]
            reach[e] += np.einsum("cpt,tmsbz->ctmsz", w, share)
            for i, m in enumerate(card.modes):
                if m.tax == "power":
                    saved[e, :, :, i] += np.einsum("cpt,ptb,tsbz->ctsz", w, TAX[group], share[:, i])
                elif m.need == "more creatures":
                    saved[e, :, :, i] += np.einsum("cpt,cb,tsbz->ctsz", w, AS_MANY, share[:, i])
                elif m.tax:
                    saved[e, :, :, i] += np.einsum("cpt,pt,tsbz->ctsz", w, TAX[group][:, :, m.tax], share[:, i])
    other = np.zeros((len(TURNS), 3, 2))
    for k, t in enumerate(TURNS):
        bomb, best, found = games.bomb[t - 1], np.zeros(games.n), []
        for cards, cost in card.alt:
            besides, instead, free = games.convoke(t) if cost == "convoke" else games.paid(cost, t)
            here = cards * np.where(besides, 1, instead * given_up(free, bomb))
            found.append((here, cards, besides, instead, free))
            best = np.maximum(best, here)
        for here, cards, besides, instead, free in found:
            mine = (here == best) & (here > 0)
            best = np.where(mine, -1, best)                  # each game has one use
            for status, ok in ((AFTER, besides), (INSTEAD, instead & bomb), (TOO_SOON, instead & ~bomb)):
                other[k, status] += cards * (ok & mine).mean(), cards * (ok * free * mine).mean()
    return reach, saved, other


def measure_all(looks):
    """For each card, what `measure` gives with the commander alive and without it. The cards with convoke have it for each one of HELPERS."""
    alive, dead = Games(looks, True), Games(looks, False)
    out = []
    for card in CARDS:
        cases = []
        for helpers in HELPERS if card.modes[0].pay == "convoke" else HELPERS[1:2]:
            alive.helpers = dead.helpers = helpers
            cases.append((measure(card, alive), measure(card, dead)))
        out.append(cases)
    return out


def value(card, cases, p, exponent, stops_only=False):
    """The value of a card with those assumptions. With `stops_only`, only the share of the plays that it stops."""
    if len(cases) > 1:                                       # between two of HELPERS
        k = min(int(p["helpers"]), len(cases) - 2)
        low, high = (value(card, [cases[k + i]], p, exponent, stops_only) for i in (0, 1))
        return low + (high - low) * (p["helpers"] - k)
    turn = np.array([p["turn4"], p["turn5"], p["turn6"]])
    kinds = np.array([p[k] for k in KINDS]) / sum(p[k] for k in KINDS)
    scale = kinds / (TOTAL[exponent] * turn).sum(axis=1)
    status = np.array([[1, 0], [p["least"], p["most"] - p["least"]], [p["soon_least"], p["soon_most"] - p["soon_least"]]])
    out = 0.0
    for (reach, saved, other), chance, there in zip(cases[0], (p["alive"], 1 - p["alive"]), (True, False)):
        total = stopped = 0.0
        for i, m in enumerate(card.modes):
            kept = 1.0 if m.need == "more creatures" else p["kept"]
            by_class = np.einsum("ctsz,t,sz,c->c", reach[exponent][:, :, i] - kept * saved[exponent][:, :, i], turn, status, scale)
            keeps = np.full(len(KINDS), p[m.keeps.replace(" ", "_")] if m.keeps else 1.0)
            if m.keeps == "library":
                keeps[KINDS.index("commander")] = 1          # it goes to the command zone instead, so it is countered
            gain = p["gains"] * (card.gain + card.wizard * there) - (p["lost"] if m.loss == "commander" else m.loss) - p["theirs"] * m.gives
            total += (by_class * (keeps + p["card"] * (gain - p["treasures"] * card.treasures))).sum()
            stopped += (by_class * keeps).sum()
        if card.alt:
            total += p["card"] * p["uses"] * (1 - stopped) * np.einsum("tsz,t,sz->", other, turn, status) / turn.sum()
        out += chance * (stopped if stops_only else total)
    return out


NAMES = [card.name for card in CARDS]
BASE = NAMES.index("Counterspell")


def scores(cases, p=CENTRE, exponent=MIDDLE):
    """The score of every card: 100 is Counterspell."""
    v = np.array([value(card, c, p, exponent) for card, c in zip(CARDS, cases)])
    return 100 * v / v[BASE]


def order(score):
    """The rank of each card, from 1."""
    rank = np.empty(len(score), int)
    rank[np.argsort(-score, kind="stable")] = np.arange(1, len(score) + 1)
    return rank


def variants(cases, n):
    """The rank of every card with other values of the assumptions, between their limits."""
    rng = np.random.default_rng(7)
    return np.array([order(scores(cases, {k: rng.uniform(low, high) for k, (_, low, high) in PARAMETERS.items()}, rng.integers(len(POPULARITY)))) for _ in range(n)])


def only(kind):
    """The assumptions with all the weight on one class of plays."""
    return {**CENTRE, **{k: float(k == kind) for k in KINDS}}

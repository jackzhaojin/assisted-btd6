"""The game itself: a road, twenty waves, five kinds of towers, one purse. Everything follows from the seed, so two players with the
same seed meet exactly the same game. Nothing moves while a player thinks."""

from __future__ import annotations

import math
import random
from dataclasses import dataclass, field

W, H = 14, 9
WAVES, LIVES, CASH = 20, 20, 160
STEP = 0.1  # seconds of a tick
SELL = 0.6


@dataclass(frozen=True)
class Kind:
    cost: int
    damage: float = 0
    rate: float = 0  # shots a second
    reach: float = 0  # cells
    splash: float = 0
    magic: bool = False  # ignores armour and hits ghosts
    slow: float = 1.0  # speed of what is in reach
    income: int = 0  # cash after every wave


KINDS = {
    "archer": Kind(60, damage=4.5, rate=2.0, reach=2.5),
    "cannon": Kind(110, damage=14, rate=0.6, reach=2.2, splash=1.0),
    "mage": Kind(140, damage=8, rate=0.85, reach=2.5, magic=True),
    "frost": Kind(80, reach=1.9, slow=0.55),
    "mill": Kind(120, income=34),
}
GROWTH = (1.0, 1.9, 3.4)  # damage and income at level 1, 2, 3
PRICE = (1.0, 0.9, 1.8)  # price of each level, as a share of the base cost
REACH = (0.0, 0.25, 0.5)


@dataclass(frozen=True)
class Foe:
    hp: float
    speed: float  # cells a second
    bounty: int
    toll: int  # lives when it gets through
    armour: float = 0  # taken off every hit that is not magic; at least 1 always gets through
    ghost: bool = False


FOES = {
    "grunt": Foe(12, 1.0, 3, 1),
    "wolf": Foe(8, 2.1, 3, 1),
    "knight": Foe(34, 0.8, 8, 2, armour=3),
    "ghost": Foe(26, 1.1, 8, 2, ghost=True),
    "ogre": Foe(260, 0.55, 45, 8, armour=2),
}


@dataclass
class Tower:
    name: str
    kind: str
    x: int
    y: int
    level: int = 1
    paid: int = 0
    wait: float = 0.0
    dealt: float = 0.0
    earned: int = 0


@dataclass
class Walker:
    kind: str
    hp: float
    at: float  # cells along the road
    born: float
    chilled: bool = False


class Refused(ValueError):
    """An order that cannot be carried out, and why."""


@dataclass
class World:
    seed: int
    cash: int = CASH
    lives: int = LIVES
    wave: int = 0  # waves that are over
    towers: list[Tower] = field(default_factory=list)
    leaked: dict[str, int] = field(default_factory=dict)  # in the last wave
    lost: list[int] = field(default_factory=list)  # lives by wave

    def __post_init__(self):
        dice = random.Random(self.seed)
        self.road = _road(dice)
        self.cells = set(self.road)
        self.coming = [_wave(dice, n) for n in range(1, WAVES + 1)]
        self._count: dict[str, int] = {}

    # -- orders ---------------------------------------------------------------

    def price(self, kind: str, level: int = 1) -> int:
        return round(KINDS[kind].cost * PRICE[level - 1] / 5) * 5

    def get(self, name: str) -> Tower:
        t = next((t for t in self.towers if t.name == name), None)
        if t is None:
            raise Refused(f"there is no tower called {name}")
        return t

    def _pay(self, sum_: int, what: str) -> None:
        if self.cash < sum_:
            raise Refused(f"{what} costs ${sum_}, you have ${self.cash}")
        self.cash -= sum_

    def build(self, kind: str, x: int, y: int) -> Tower:
        if kind not in KINDS:
            raise Refused(f"there is no kind of tower called {kind}")
        if not (0 <= x < W and 0 <= y < H):
            raise Refused(f"({x},{y}) is off the map")
        if (x, y) in self.cells:
            raise Refused(f"({x},{y}) is road")
        if any((t.x, t.y) == (x, y) for t in self.towers):
            raise Refused(f"({x},{y}) is taken")
        self._pay(self.price(kind), f"a {kind}")
        self._count[kind] = self._count.get(kind, 0) + 1
        t = Tower(f"{kind}{self._count[kind]}", kind, x, y, paid=self.price(kind))
        self.towers.append(t)
        return t

    def up(self, name: str) -> Tower:
        t = self.get(name)
        if t.level == 3:
            raise Refused(f"{name} is at level 3, the highest")
        self._pay(self.price(t.kind, t.level + 1), f"level {t.level + 1} of {name}")
        t.level += 1
        t.paid += self.price(t.kind, t.level)
        return t

    def sell(self, name: str) -> int:
        t = self.get(name)
        back = round(t.paid * SELL)
        self.towers.remove(t)
        self.cash += back
        return back

    # -- a wave -----------------------------------------------------------------

    @property
    def over(self) -> bool:
        return self.lives <= 0 or self.wave >= WAVES

    def next(self) -> None:
        """Play the next wave to its end."""
        if self.over:
            raise Refused("the game is over")
        walkers = [Walker(kind, FOES[kind].hp * (1 + 0.055 * self.wave), 0.0, born) for kind, born in self.coming[self.wave]]
        now, before, self.leaked = 0.0, self.lives, {}
        for t in self.towers:
            t.wait = 0.0
        while walkers:
            now += STEP
            out = [w for w in walkers if w.born <= now]
            for w in out:
                w.chilled = False
                x, y = self.where(w.at)
                slow = min((KINDS[t.kind].slow for t in self.towers if KINDS[t.kind].slow < 1 and math.dist((x, y), (t.x, t.y)) <= self.reach(t)), default=1.0)
                w.chilled = slow < 1
                w.at += FOES[w.kind].speed * slow * STEP
            for w in [w for w in out if w.at >= len(self.road) - 1]:
                walkers.remove(w)
                out.remove(w)
                self.lives -= FOES[w.kind].toll
                self.leaked[w.kind] = self.leaked.get(w.kind, 0) + 1
            for t in self.towers:
                self._shoot(t, out)
            for w in [w for w in out if w.hp <= 0]:
                walkers.remove(w)
                self.cash += FOES[w.kind].bounty
        self.lives = max(0, self.lives)
        self.lost.append(before - self.lives)
        self.wave += 1
        self.cash += 20 + 2 * self.wave
        for t in self.towers:
            pay = round(KINDS[t.kind].income * GROWTH[t.level - 1])
            t.earned += pay
            self.cash += pay

    def reach(self, t: Tower) -> float:
        return KINDS[t.kind].reach + REACH[t.level - 1]

    def where(self, at: float) -> tuple[float, float]:
        i = min(int(at), len(self.road) - 2)
        (x0, y0), (x1, y1), k = self.road[i], self.road[i + 1], min(at - i, 1.0)
        return x0 + (x1 - x0) * k, y0 + (y1 - y0) * k

    def _shoot(self, t: Tower, out: list[Walker]) -> None:
        k = KINDS[t.kind]
        if not k.damage:
            return
        t.wait -= STEP
        if t.wait > 0:
            return
        seen = [w for w in out if w.hp > 0 and (k.magic or not FOES[w.kind].ghost) and math.dist(self.where(w.at), (t.x, t.y)) <= self.reach(t)]
        if not seen:
            t.wait = 0.0
            return
        first = max(seen, key=lambda w: w.at)  # the one that is farthest along the road
        spot = self.where(first.at)
        hit = [w for w in out if w.hp > 0 and (k.magic or not FOES[w.kind].ghost) and math.dist(self.where(w.at), spot) <= k.splash] if k.splash else [first]
        for w in hit:
            harm = min(w.hp, max(1.0, k.damage * GROWTH[t.level - 1] - (0 if k.magic else FOES[w.kind].armour)))
            w.hp -= harm
            t.dealt += harm
        t.wait = 1 / k.rate

    def share(self) -> float:
        """How much of the game was done: the waves survived, and a tenth for the lives that are left."""
        survived = self.wave if self.lives > 0 else self.wave - 1
        return round(0.9 * survived / WAVES + (0.1 * self.lives / LIVES if survived == WAVES else 0), 4)


def _road(dice: random.Random) -> list[tuple[int, int]]:
    """From the left edge to the right one, with bends; it never touches itself."""
    while True:
        x, y = 0, dice.randrange(1, H - 1)
        road = [(x, y)]
        while x < W - 1:
            for _ in range(dice.choice((2, 2, 3))):
                if x < W - 1:
                    x += 1
                    road.append((x, y))
            if x >= W - 2:
                continue
            goal = dice.choice([v for v in range(1, H - 1) if abs(v - y) >= 3] or [y])
            while y != goal:
                y += 1 if goal > y else -1
                road.append((x, y))
        if 26 <= len(road) <= 34 and len(set(road)) == len(road):
            return road


def _wave(dice: random.Random, n: int) -> list[tuple[str, float]]:
    """(kind, second it enters) for wave n. What a wave is made of changes with the seed; how hard it is does not much."""
    budget = 5.0 + 2.6 * n + 0.28 * n * n
    weight = {"grunt": 1.0, "wolf": 1.0, "knight": 3.2, "ghost": 2.8, "ogre": 15.0}
    may = ["grunt"] + (["wolf"] if n >= 2 else []) + (["knight"] if n >= 5 else []) + (["ghost"] if n >= 7 else [])
    parts: list[str] = []
    if n % 5 == 0 and n >= 10:
        parts += ["ogre"] * (n // 5 - 1)
        budget -= 12 * (n // 5 - 1)
    main = dice.choice(may if n != 7 else ["ghost"])  # wave 7 always shows the first ghosts
    while budget > 0:
        kind = main if dice.random() < 0.6 else dice.choice(may)
        parts.append(kind)
        budget -= weight[kind]
    dice.shuffle(parts)
    gap = max(0.28, 0.9 - 0.03 * n)
    return [(k, round(i * gap, 2)) for i, k in enumerate(parts)]

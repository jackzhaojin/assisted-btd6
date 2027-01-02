"""The game is fair, can be won, and tells good play from bad."""

import math
import random

import pytest

from tinytowers.pack import TinyTowers
from tinytowers.world import KINDS, WAVES, H, Refused, W, World


def best(w, kind):
    reach = KINDS[kind].reach or 1
    cover = lambda c: sum(math.dist(w.where(i / 4), c) <= reach for i in range(len(w.road) * 4))
    free = [(x, y) for x in range(W) for y in range(H) if (x, y) not in w.cells and not any((t.x, t.y) == (x, y) for t in w.towers)]
    return (min if kind == "mill" else max)(free, key=cover)


def play(seed, plan):
    """Buy what the plan says, in its order, as soon as there is cash. `+` raises the tower that has done most."""
    w, todo = World(seed), list(plan)
    while not w.over:
        while todo:
            try:
                if todo[0] == "+":
                    able = [t for t in w.towers if t.level < 3 and KINDS[t.kind].damage]
                    if able:
                        w.up(max(able, key=lambda t: (t.level == 2, t.dealt)).name)
                else:
                    w.build(todo[0], *best(w, todo[0]))
            except Refused:
                break
            todo.pop(0)
        w.next()
    return w


def test_the_game_can_be_won_and_rewards_a_plan():
    good = ["archer", "mage", "mage", "mage", "mage", "mage", "frost", "mill", "mage", "+", "+", "+", "+", "archer", "+", "cannon", "mage", "+", "+", "cannon", "+", "cannon", "mill", "mage", "mill", *["+"] * 9]
    won = play(3, good)
    assert won.lives > 0 and won.wave == WAVES and won.share() > 0.95
    dice = random.Random(1)
    naive, lucky = play(3, ["archer"] * 60).share(), play(3, [dice.choice(list(KINDS)) for _ in range(40)]).share()
    assert play(3, []).share() < 0.1 < naive < 0.5 and lucky < 0.9


@pytest.mark.parametrize("seed", range(1, 30))
def test_every_seed_is_a_proper_game(seed):
    a, b = World(seed), World(seed)
    assert a.road == b.road and a.coming == b.coming and a.road[0][0] == 0 and a.road[-1][0] == W - 1
    assert all(abs(x1 - x0) + abs(y1 - y0) == 1 for (x0, y0), (x1, y1) in zip(a.road, a.road[1:]))
    assert {k for k, _ in a.coming[6]} >= {"ghost"} and len(a.coming) == WAVES


def test_what_the_player_reads_is_true():
    g = TinyTowers(1)
    for kind, k in KINDS.items():
        assert f"- {kind} (${g.w.price(kind)}/" in g.rules
    assert "$160" in g.rules and "before" not in g.look().text
    assert g.do("Build archer 4 3") == "built archer1, $100 left" and "archer1 (4,3) level 1" in g.look().text
    assert g.do("next") == "wave 1 played" and "Wave 1 is over" in g.look().text

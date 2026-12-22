"""Snug placement on simulated boards: the search must end touching two things, stay near where the
player pointed, never pick an illegal spot, and stay within its probe budget."""

from __future__ import annotations

import math
import random

import pytest

from assisted_btd6.engine.snug import UNIT, Disc, ground_distance, pockets, to_ground, tuck, unit_from_contact

SMALL, MEDIUM, BIG = 24.0, 28.0, 44.0


class Board:
    """Truth the search cannot see: real tower sizes, walls as half planes and a curvy track."""

    def __init__(self, discs=(), walls=(), track=None):
        self.discs, self.walls, self.track = list(discs), list(walls), track

    def gap(self, x, y, r):
        """Distance to each surface, smallest first."""
        g = [math.hypot(x - d.x, y - d.y) - d.r - r for d in self.discs]
        g += [(x - wx) * nx + (y - wy) * ny - r for wx, wy, nx, ny in self.walls]
        if self.track:
            g.append(min(math.hypot(x - tx, y - ty) for tx, ty in self.track) - 30 - r)
        return sorted(g)

    def valid(self, r):
        return lambda x, y: min(self.gap(x, y, r), default=1) >= 0


def check(board, spot, r, target, reach=40.0, contacts=2, slack=2.5):
    g = board.gap(spot.x, spot.y, r)
    assert g[0] >= -0.01, f"illegal spot, overlaps by {-g[0]:.1f}"
    assert math.hypot(spot.x - target[0], spot.y - target[1]) <= reach + 4
    touching = sum(v <= slack for v in g)
    assert touching >= contacts, f"touches {touching}, gaps {[round(v, 1) for v in g[:3]]}"


def test_pocket_between_two_towers():
    b = Board([Disc(400, 400, MEDIUM), Disc(460, 400, MEDIUM)])
    s = tuck(b.valid(MEDIUM), (430, 470), (430, 455), MEDIUM, b.discs)
    check(b, s, MEDIUM, (430, 455))
    assert s.contacts == 2 and s.touching == [0, 1] and s.probes <= 20


@pytest.mark.parametrize("scale", [0.88, 0.95, 1.05, 1.12])
def test_pocket_survives_a_wrong_size_guess(scale):
    real = [Disc(400, 400, MEDIUM), Disc(462, 408, SMALL)]
    guess = [Disc(d.x, d.y, d.r * scale) for d in real]
    b = Board(real)
    s = tuck(b.valid(MEDIUM), (430, 480), (430, 460), MEDIUM * scale, guess)
    check(b, s, MEDIUM, (430, 460))


def test_corner_of_a_wall_and_a_tower():
    b = Board([Disc(300, 400, MEDIUM)], walls=[(0, 372, 0, 1)])  # everything above y=372 is wall
    s = tuck(b.valid(SMALL), (365, 420), (360, 412), SMALL, b.discs)
    check(b, s, SMALL, (360, 412))
    assert s.contacts == 2


def test_corner_of_two_walls_nobody_told_it_about():
    b = Board(walls=[(200, 0, 1, 0), (0, 300, 0, 1)])
    s = tuck(b.valid(MEDIUM), (250, 350), (245, 345), MEDIUM)
    check(b, s, MEDIUM, (245, 345))


def test_one_wall_only_gives_one_contact():
    b = Board(walls=[(200, 0, 1, 0)])
    s = tuck(b.valid(MEDIUM), (250, 350), (250, 350), MEDIUM)
    check(b, s, MEDIUM, (250, 350), contacts=1)
    assert s.contacts == 1


def test_open_ground_stays_where_it_was_asked():
    s = tuck(Board().valid(MEDIUM), (250, 350), (250, 350), MEDIUM)
    assert (s.x, s.y, s.contacts) == (250, 350, 0)


def test_against_a_curved_track():
    track = [(300 + 200 * math.cos(t / 40), 500 + 200 * math.sin(t / 40)) for t in range(0, 252)]
    b = Board([Disc(300, 382, MEDIUM)], track=track)
    s = tuck(b.valid(SMALL), (352, 395), (350, 392), SMALL, b.discs)
    check(b, s, SMALL, (350, 392), contacts=2, slack=3.0)


def test_budget_is_respected_and_the_answer_is_still_legal():
    b = Board([Disc(300, 400, MEDIUM)], walls=[(0, 372, 0, 1)])
    s = tuck(b.valid(SMALL), (365, 420), (360, 412), SMALL, b.discs, budget=7)
    assert s.probes <= 7 and b.valid(SMALL)(s.x, s.y)


def test_a_taken_pocket_is_not_offered():
    a, b2 = Disc(400, 400, MEDIUM), Disc(456, 400, MEDIUM)
    taken = Disc(428, 400 + math.sqrt(3) * 28, MEDIUM)
    assert all(y < 400 for _, y, _, _ in pockets((428, 440), MEDIUM, [a, b2, taken], 200) if abs(_ - 428) < 1)


def test_building_a_cluster_makes_a_honeycomb():
    """Ten equal towers, each pointed at roughly, 12 px off like Claude's eye: every tower from the
    third on ends touching two others."""
    rng = random.Random(4)
    b = Board([Disc(500, 450, MEDIUM)])
    for _ in range(9):
        cx = sum(d.x for d in b.discs) / len(b.discs)
        cy = sum(d.y for d in b.discs) / len(b.discs)
        opts = pockets((cx, cy), MEDIUM, b.discs, 400) or [(cx + 56, cy, 0, 0)]
        t = (opts[0][0] + rng.uniform(-12, 12), opts[0][1] + rng.uniform(-12, 12))
        ok = b.valid(MEDIUM)
        start = min(((t[0] + dx, t[1] + dy) for dx in range(-60, 61, 4) for dy in range(-60, 61, 4) if ok(t[0] + dx, t[1] + dy)),
                    key=lambda p: math.hypot(p[0] - t[0], p[1] - t[1]))
        s = tuck(ok, start, t, MEDIUM, b.discs)
        check(b, s, MEDIUM, t, contacts=min(2, len(b.discs)))
        b.discs.append(Disc(s.x, s.y, MEDIUM))


def test_random_boards_never_illegal_and_finds_what_is_there():
    """Against brute force: where a two-contact spot exists within reach, the search finds it at least
    nine times in ten, and whatever it answers is legal and within budget."""
    rng, there, found = random.Random(11), 0, 0
    for _ in range(120):
        discs = []
        while len(discs) < 5:
            d = Disc(rng.uniform(300, 520), rng.uniform(300, 520), rng.choice([SMALL, MEDIUM, 32.0, BIG]))
            if all(math.hypot(d.x - o.x, d.y - o.y) >= d.r + o.r for o in discs):
                discs.append(d)
        b = Board(discs, walls=[(0, 270, 0, 1), (262, 0, 1, 0)])
        r = rng.choice([SMALL, MEDIUM, 32.0])
        t = (rng.uniform(290, 530), rng.uniform(300, 530))
        ok = b.valid(r)
        legal = [(t[0] + dx, t[1] + dy) for dx in range(-40, 41, 4) for dy in range(-40, 41, 4) if ok(t[0] + dx, t[1] + dy)]
        if not legal:
            continue
        s = tuck(ok, min(legal, key=lambda p: math.hypot(p[0] - t[0], p[1] - t[1])), t, r, discs)
        g = b.gap(s.x, s.y, r)
        assert g[0] >= -0.01 and s.probes <= 60
        near = ((t[0] + dx, t[1] + dy) for dx in range(-40, 41) for dy in range(-40, 41) if dx * dx + dy * dy <= 1600)
        exists = any(h[0] >= 0 and h[1] <= 1.5 for h in (b.gap(*q, r) for q in near))
        there += exists
        found += exists and g[1] <= 3.0
    assert there > 40 and found / there >= 0.9


def test_unit_from_contact_rejects_nonsense():
    assert unit_from_contact(7, 7, 56) == pytest.approx(4.0)
    assert unit_from_contact(7, 7, 20) is None


# -- the whole placement, with the game's tilted camera ------------------------------------------------


class FakeHolder:
    """Stands in for a held tower: answers probes from a board whose footprints are round on the
    ground, so ellipses on the screen, and lands the tower where it is clicked."""

    board: Board
    radius = 0.0
    last = None

    def __init__(self, eng, tower):
        self.tower, self.probes, self.calm = tower, [], True
        FakeHolder.last = self

    def arm(self, x, y):
        return None

    def probe(self, x, y, settle=None):
        from assisted_btd6.engine.placement import Probe

        ok = self.board.valid(self.radius)(*to_ground(x, y))
        self.probes.append(Probe(x, y, 0.0, white=900 if ok else 0, red=0 if ok else 900))
        return self.probes[-1]

    def drop(self):
        self.dropped = True

    def commit(self, x, y):
        from assisted_btd6.engine.actions import Result

        return Result("verified", "Placed.", {"at": [round(x), round(y)]})


def test_placement_allows_for_the_tilted_camera(monkeypatch):
    """Two towers one above the other on the screen touch at a shorter distance than side by side."""
    from assisted_btd6.engine import placement

    monkeypatch.setattr(placement, "Holder", FakeHolder)
    r6, r7 = 6 * UNIT, 7 * UNIT
    screen = [Disc(937, 338, r6), Disc(983, 321, r6)]
    FakeHolder.board, FakeHolder.radius = Board([Disc(*to_ground(d.x, d.y), d.r) for d in screen]), r7
    res = placement.place_snug(None, "druid", 985, 375, screen)
    x, y = res.evidence["placed"]
    assert res.evidence["contacts"] == 2 and res.evidence["touching"] == [[937, 338], [983, 321]]
    assert res.evidence["probes"] <= 20
    for d in screen:
        assert 0 <= ground_distance(x, y, d.x, d.y) - d.r - r7 + 0.8 <= 3.0
    # What the real game answered for the same three towers on 2026-12-22 was (979, 368).
    assert math.hypot(x - 979, y - 368) <= 3.0

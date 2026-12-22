"""Find the spot where a tower touches two things (towers, a wall, the track edge) near where the
player pointed. Pure geometry plus a yes/no question, `valid(x, y)`, which in the game is the
held ghost's outline, so the whole search can be tested on simulated boards.

Why two: a circle that touches two neighbours leaves no gap a third tower could have used, and
equal circles placed that way form a honeycomb, the densest packing there is. Range matters more
than packing, so the search never strays further than `reach` from the point the player asked for.
"""

from __future__ import annotations

import math
from collections.abc import Callable
from dataclasses import dataclass, field

# The camera looks down at a tilt, so a round footprint (and a range circle) is an ellipse on screen.
# Measured on Tree Stump, 2026-12-22, v58.2: Dart, Glue and Druid pressed against each other gave
# 4.17 px per unit across and 3.63 px up and down; the Dart's range circle has the same shape. All the
# geometry here is done on the ground, where circles are circles: ground y = screen y / TILT.
UNIT = 4.17  # screen pixels per unit across; corrected by contacts seen in play
TILT = 0.87


def to_ground(x: float, y: float) -> tuple[float, float]:
    return x, y / TILT


def to_screen(x: float, y: float) -> tuple[float, float]:
    return x, y * TILT


def ground_distance(x0: float, y0: float, x1: float, y1: float) -> float:
    """How far apart two screen points are on the ground, in pixels across."""
    return math.hypot(x1 - x0, (y1 - y0) / TILT)


# Footprint radius in units (memory/semantic/towers.json). The Ace, Heli and Farm are rectangles and
# are left out: they are placed at the nearest legal spot instead.
UNITS = {"dart": 6, "tack": 6, "ice": 6, "glue": 6, "sniper": 6, "ninja": 6, "alchemist": 6,
         "boomerang": 7, "bomb": 7, "sub": 7, "dartling": 7, "wizard": 7, "druid": 7, "engineer": 7, "beast": 7,
         "hero": 7,  # Benjamin stands exactly as far from a road as a Druid (2026-12-22); others not measured
         "buccaneer": 8, "spike": 8, "mortar": 11, "super": 11, "village": 11}


@dataclass(frozen=True)
class Disc:
    """A tower already on the board: where it stands and its footprint radius (pixels across)."""

    x: float
    y: float
    r: float


@dataclass
class Spot:
    x: float
    y: float
    contacts: int  # surfaces proven to block a further step: 0, 1 or 2
    how: str
    probes: int = 0
    touching: list[int] = field(default_factory=list)  # indexes of the discs it rests against


class OutOfProbes(RuntimeError):
    pass


class Feeler:
    """Asks the game whether a spot is legal, once per whole pixel, within a budget."""

    def __init__(self, valid: Callable[[float, float], bool], budget: int):
        self._valid, self.budget, self.count = valid, budget, 0
        self.seen: dict[tuple[int, int], bool] = {}

    def ok(self, x: float, y: float) -> bool:
        k = (round(x), round(y))
        if k not in self.seen:
            if self.count >= self.budget:
                raise OutOfProbes
            self.count += 1
            self.seen[k] = bool(self._valid(float(k[0]), float(k[1])))
        return self.seen[k]

    def slide(self, x: float, y: float, ux: float, uy: float, far: float, coarse: float = 8.0) -> tuple[float, float] | None:
        """From a legal (x, y), the last legal point before something blocks the way along (ux, uy),
        to one pixel. None if nothing blocks within `far`."""
        lo, d = 0.0, 0.0
        while d < far:
            d = min(far, d + coarse)
            if not self.ok(x + ux * d, y + uy * d):
                hi = d
                while hi - lo > 1.0:
                    mid = (lo + hi) / 2
                    if self.ok(x + ux * mid, y + uy * mid):
                        lo = mid
                    else:
                        hi = mid
                return x + ux * lo, y + uy * lo
            lo = d
        return None


def pockets(target: tuple[float, float], r: float, discs: list[Disc], reach: float) -> list[tuple[float, float, int, int]]:
    """Centres where a circle of radius r touches two of the discs, nearest to the target first.
    Points inside another disc are left out: that pocket is already taken."""
    out = []
    for i, a in enumerate(discs):
        for j in range(i + 1, len(discs)):
            b = discs[j]
            ra, rb, d = a.r + r, b.r + r, math.hypot(b.x - a.x, b.y - a.y)
            if d < 1e-6 or d > ra + rb or d < abs(ra - rb):
                continue
            k = (ra * ra - rb * rb + d * d) / (2 * d)
            h = math.sqrt(max(0.0, ra * ra - k * k))
            mx, my = a.x + (b.x - a.x) * k / d, a.y + (b.y - a.y) * k / d
            for s in (1, -1):
                x, y = mx - s * h * (b.y - a.y) / d, my + s * h * (b.x - a.x) / d
                clear = all(math.hypot(x - c.x, y - c.y) >= c.r + r - 1.0 for n, c in enumerate(discs) if n not in (i, j))
                if clear and math.hypot(x - target[0], y - target[1]) <= reach:
                    out.append((x, y, i, j))
    return sorted(out, key=lambda p: math.hypot(p[0] - target[0], p[1] - target[1]))


def _unit(dx: float, dy: float) -> tuple[float, float]:
    n = math.hypot(dx, dy) or 1.0
    return dx / n, dy / n


def _settle(f: Feeler, x: float, y: float, cost: Callable[[float, float], float], steps: int = 6) -> tuple[float, float]:
    """The last pixel or two: step to any legal neighbour that is deeper in the pocket, until none is."""
    x, y = round(x), round(y)
    if not f.ok(x, y):
        return x, y
    around = [(dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if dx or dy]
    for _ in range(steps):
        here = cost(x, y)
        better = sorted((c, x + dx, y + dy) for dx, dy in around if (c := cost(x + dx, y + dy)) < here - 0.05)
        go = next(((a, b) for _, a, b in better if f.ok(a, b)), None)
        if go is None:
            break
        x, y = go
    return x, y


def _press(f: Feeler, x: float, y: float, a: Disc, b: Disc, far: float = 18.0) -> tuple[float, float] | None:
    """From a legal point near the pocket between a and b, press against both in turn, so an error in
    the assumed sizes still ends in contact. None if one of them never blocks."""
    for _ in range(4):
        x0, y0 = x, y
        for d in (a, b):
            p = f.slide(x, y, *_unit(d.x - x, d.y - y), far=far, coarse=4.0)
            if p is None:
                return None
            x, y = p
        if math.hypot(x - x0, y - y0) < 1.0:
            break
    return _settle(f, x, y, lambda u, v: math.hypot(a.x - u, a.y - v) + math.hypot(b.x - u, b.y - v))


RAYS = 6


def _feel_around(f: Feeler, x: float, y: float, reach: float, toward: tuple[float, float] | None) -> tuple[tuple[float, float, float, float] | None, list[tuple[float, float, float]]]:
    """Cast a few rays from a legal point. Returns the nearest contact as (x, y, direction x, y) and
    every blocked ray as (direction x, y, distance), which hints at where a corner is."""
    base = math.atan2(toward[1] - y, toward[0] - x) if toward is not None else 0.0
    hits, best = [], None
    for i in range(RAYS):
        # Straight ahead first, then alternating either side of it.
        t = base + math.ceil(i / 2) * (1 if i % 2 else -1) * 2 * math.pi / RAYS
        ux, uy = math.cos(t), math.sin(t)
        limit = min(reach, best[2] + 14 if best else reach)
        d = 0.0
        while d < limit:
            d = min(limit, d + 14.0)
            if not f.ok(x + ux * d, y + uy * d):
                hits.append((ux, uy, d))
                if best is None or d < best[2]:
                    best = (ux, uy, d)
                break
    if best is None:
        return None, hits
    p = f.slide(x, y, best[0], best[1], far=best[2], coarse=14.0)
    return ((p[0], p[1], best[0], best[1]) if p is not None else None), hits


def _roll(f: Feeler, x: float, y: float, nx: float, ny: float, side: int, far: float, step: float = 10.0) -> tuple[float, float] | None:
    """Roll along the surface in one direction, staying pressed to it, until something else blocks
    the way. None if the surface ends or nothing blocks within `far`. The surface's direction is
    corrected after every step, so a rough first guess and curved edges are fine."""
    gone = 0.0
    while gone < far:
        tx, ty = -ny * side, nx * side
        lift = next((k for k in (2.0, 7.0) if f.ok(x + tx * step - nx * k, y + ty * step - ny * k)), None)
        if lift is None:
            # Blocked even a little off the surface: a second thing, or the same one met at a
            # steeper angle than believed (a round tower). Close up to it, then tell them apart: in a
            # real corner the way past, sideways between the two directions, is blocked as well.
            end = f.slide(x - nx, y - ny, tx, ty, far=step, coarse=step) or (x, y)
            end = f.slide(*end, nx, ny, far=3.0, coarse=1.0) or end
            ex, ey = _unit(tx - nx, ty - ny)
            if not f.ok(end[0] + ex * 5, end[1] + ey * 5):
                return _settle(f, *end, lambda u, v: -(u * (nx + tx) + v * (ny + ty)))
            nx, ny = _unit(nx + tx, ny + ty)
            gone += max(4.0, math.hypot(end[0] - x, end[1] - y))
            x, y = end
            continue
        p = f.slide(x + tx * step - nx * lift, y + ty * step - ny * lift, nx, ny, far=lift + 9.0, coarse=6.0)
        if p is None:
            return None  # the surface curved away or ended
        dx, dy = _unit(p[0] - x, p[1] - y)
        a, b = -dy, dx  # square to the step just taken, kept pointing into the surface
        nx, ny = (a, b) if a * nx + b * ny > 0 else (-a, -b)
        x, y = p
        gone += step
    return None


def tuck(valid: Callable[[float, float], bool], start: tuple[float, float], target: tuple[float, float], r: float,
         discs: list[Disc] = (), reach: float = 40.0, budget: int = 60) -> Spot:
    """The best snug spot near `target`, starting from a legal point `start`. Tries, in order: the
    computed pockets between towers already placed, then the nearest surface and rolling along it
    until a second thing blocks. Falls back to one contact, then to `start` itself. Always legal."""
    f = Feeler(valid, budget)
    discs = list(discs)
    best = Spot(start[0], start[1], 0, "nothing to touch nearby")

    def near_enough(x: float, y: float) -> bool:
        return math.hypot(x - target[0], y - target[1]) <= reach + 2

    try:
        for x, y, i, j in pockets(target, r, discs, reach)[:4]:
            a, b = discs[i], discs[j]
            ox, oy = _unit(2 * x - a.x - b.x, 2 * y - a.y - b.y)
            out = next((e for e in (1.0, 5.0, 10.0, 15.0) if f.ok(x + ox * e, y + oy * e)), None)
            if out is None:
                continue
            p = _press(f, x + ox * out, y + oy * out, a, b)
            if p is not None and near_enough(*p):
                return Spot(round(p[0]), round(p[1]), 2, "between two towers", f.count, [i, j])
        nearest = min(discs, key=lambda d: math.hypot(d.x - start[0], d.y - start[1]) - d.r, default=None)
        toward = None
        if nearest is not None and math.hypot(nearest.x - start[0], nearest.y - start[1]) - nearest.r - r < reach:
            toward = (nearest.x, nearest.y)
        c, hits = _feel_around(f, *start, reach, toward)
        if c is None:
            best.probes = f.count
            return best
        x, y, nx, ny = c
        if near_enough(x, y):
            best = Spot(round(x), round(y), 1, "against one surface")

        def promise(side: int) -> float:
            """How near a second surface seems on this side: smaller is better."""
            tx, ty = -ny * side, nx * side
            d = [h[2] for h in hits if h[0] * tx + h[1] * ty > 0.3]
            d += [math.hypot(k.x - x, k.y - y) - k.r - r for k in discs if (k.x - x) * tx + (k.y - y) * ty > k.r]
            return min(d, default=1e9)

        for side in sorted((1, -1), key=promise):
            if promise(side) >= 1e9:
                break  # nothing was felt or is known on this side: rolling there is a blind search
            q = _roll(f, x, y, nx, ny, side, far=reach)
            if q is not None and near_enough(*q):
                best = Spot(round(q[0]), round(q[1]), 2, "in a corner of two surfaces")
                break
    except OutOfProbes:
        best.how += " (ran out of probes)"
    best.probes = f.count
    if not f.seen.get((round(best.x), round(best.y)), (best.x, best.y) == start):
        # Rounding can land on the wrong side of an edge; step back to a pixel known to be legal.
        legal = [k for k, v in f.seen.items() if v] or [(round(start[0]), round(start[1]))]
        k = min(legal, key=lambda k: math.hypot(k[0] - best.x, k[1] - best.y))
        best.x, best.y = float(k[0]), float(k[1])
    best.touching = [i for i, d in enumerate(discs) if abs(math.hypot(d.x - best.x, d.y - best.y) - d.r - r) <= 3.0]
    return best


def unit_from_contact(new_units: float, disc_units: float, distance: float) -> float | None:
    """Game points per footprint unit, from two towers seen touching. None if it is not believable."""
    u = distance / (new_units + disc_units)
    return u if 2.5 <= u <= 6.0 else None

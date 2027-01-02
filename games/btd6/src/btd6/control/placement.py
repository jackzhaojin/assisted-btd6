"""Deterministic placement: hold a tower, move its ghost point by point, and read the game's own
answer (the range circle turns red on a spot it will not take) before committing.

The agent says which tower and roughly where (next to this bend, by this entrance). This module
finds the exact pixel: the valid spot nearest to what the agent asked for, or the valid spot near
it whose range covers the most track. It never picks the tower or the area itself.
"""

from __future__ import annotations

import math
import time
from dataclasses import dataclass

import numpy as np

from . import perceive
from .actions import pick_up, HEROES, TOWERS, Result, _cancel_hold, _cash, _ingame, header, released
from assisted_gaming.engines.mac.capture import Frame
from assisted_gaming.engines.mac.core import Engine
from .snug import UNIT, UNITS, Disc, Spot, ground_distance, to_ground, to_screen, tuck
from assisted_gaming.engines.mac.pause import pause

PLAY = (10, 42, 1222, 860)
HERO_CARD = (1288, 212)  # first shop card when the list is scrolled to the top  # the map area on the 1440x900 layout (shop column and borders excluded)
VALID_MAX = 0.06  # ring shift at or below this: the game shows a normal circle
INVALID_MIN = 0.10  # at or above this: the circle is red
# White and red pixels in a tower's own picture that pass for outline: white from a refused spot, red from a
# legal one (Middle of the Road, 2026-12-22). Towers not listed show under 250 white and 10 red.
OWN_COLOURS = {"ninja": (100, 833), "ice": (1260, 0), "spike": (660, 0), "boomerang": (217, 400)}


def _gr_br(frame: Frame, gx: float, gy: float, r0: float, r1: float) -> tuple[float, float]:
    x0, x1 = int(max(0, gx - r1)), int(min(frame.image.width, gx + r1 + 1))
    y0, y1 = int(max(0, gy - r1)), int(min(frame.image.height, gy + r1 + 1))
    a = frame.rgb[y0:y1, x0:x1].astype(float)
    yy, xx = np.mgrid[y0:y1, x0:x1]
    d = np.hypot(xx - gx, yy - gy)
    px = a[(d > r0) & (d < r1)]
    r = max(1.0, px[:, 0].mean())
    return px[:, 1].mean() / r, px[:, 2].mean() / r


def redness(base: Frame, now: Frame, gx: float, gy: float, r0: float = 40, r1: float = 95) -> float:
    """How much redder the ground around (gx, gy) is now than in `base` (no ghost). Positive and
    large means the game is showing a red, invalid circle there."""
    g0, b0 = _gr_br(base, gx, gy, r0, r1)
    g1, b1 = _gr_br(now, gx, gy, r0, r1)
    return max(g0 - g1, b0 - b1)


def _white(rgb: np.ndarray) -> np.ndarray:
    return (rgb > 238).all(axis=2)


def ghost_mark(base: Frame, now: Frame, gx: float, gy: float) -> np.ndarray:
    """The white outline of a ghost on a legal spot, as (dx, dy) pixels from the pointer."""
    y0, x0 = max(0, int(gy) - 60), max(0, int(gx) - 50)
    box = (slice(y0, int(gy) + 45), slice(x0, int(gx) + 50))
    ys, xs = np.nonzero(_white(now.rgb[box]) & ~_white(base.rgb[box]))
    return np.stack([xs + x0 - round(gx), ys + y0 - round(gy)], axis=1)


def find_ghost(base: Frame, now: Frame, mark: np.ndarray, near: tuple[float, float], reach: int = 60) -> tuple[int, int, float] | None:
    """Where the ghost with this outline stands within `reach` of `near`: (x, y, share of the outline
    found there), or None. Used after the game itself moved the tower (Tower Placement Snapping)."""
    if len(mark) < 100:
        return None
    h, w = now.rgb.shape[:2]
    pad = 70
    x0, y0 = round(near[0]) - reach - pad, round(near[1]) - reach - pad
    size = 2 * (reach + pad) + 1
    lit = np.zeros((size, size), bool)
    cx0, cy0, cx1, cy1 = max(0, x0), max(0, y0), min(w, x0 + size), min(h, y0 + size)
    lit[cy0 - y0:cy1 - y0, cx0 - x0:cx1 - x0] = _white(now.rgb[cy0:cy1, cx0:cx1]) & ~_white(base.rgb[cy0:cy1, cx0:cx1])
    keep = mark[(np.abs(mark) < pad).all(axis=1)]
    off = np.arange(-reach, reach + 1)
    score = np.zeros((len(off), len(off)), int)
    for dx, dy in keep:
        score += lit[reach + pad + dy - reach:reach + pad + dy + reach + 1, reach + pad + dx - reach:reach + pad + dx + reach + 1]
    j, i = np.unravel_index(int(score.argmax()), score.shape)
    share = score[j, i] / len(keep)
    return (round(near[0]) + int(off[i]), round(near[1]) + int(off[j]), float(share)) if share >= 0.6 else None


def outline(base: Frame, now: Frame, gx: float, gy: float, again: Frame | None = None) -> tuple[int, int]:
    """Red and white pixels the held ghost added around (gx, gy). The game outlines a ghost in
    white on a spot it accepts and in red on one it refuses. Measured 2026-11-03 on two maps
    (autumn In The Loop, stone and water Spa Pits): valid ghosts add 0 red and about 800 white
    pixels; refused ones add 870-1180 red and under 260 white. More reliable than the circle's
    colour, which a grey valid circle over teal water also shifts.

    Mid-round, red and white bloons pass through the box. With `again` (a second frame a moment
    later) only pixels that are red or white in both frames count: the outline stays put while
    bloons move."""
    y0, x0 = max(0, int(gy) - 60), max(0, int(gx) - 50)
    y1, x1 = int(gy) + 45, int(gx) + 50

    def masks(arr: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        box = arr[y0:y1, x0:x1].astype(int)
        red = (box[:, :, 0] > 190) & (box[:, :, 1] < 80) & (box[:, :, 2] < 80)
        white = (box[:, :, 0] > 238) & (box[:, :, 1] > 238) & (box[:, :, 2] > 238)
        return red, white

    r0, w0 = masks(base.rgb)
    r1, w1 = masks(now.rgb)
    if again is not None:
        r2, w2 = masks(again.rgb)
        r1, w1 = r1 & r2, w1 & w2
    return int((r1 & ~r0).sum()), int((w1 & ~w0).sum())


@dataclass
class Probe:
    x: float
    y: float
    shift: float
    red: int = 0
    white: int = 0
    own: tuple[int, int] = (0, 0)  # white and red pixels that belong to the tower itself

    @property
    def verdict(self) -> str:
        # A legal ghost adds about 800 white outline pixels, a refused one about 900 red, on top of the
        # tower's own colours. Take those off and compare. Capping each colour instead refused the
        # red-suited Ninja everywhere in the first live game (2026-12-22).
        white, red = max(0, self.white - self.own[0]), max(0, self.red - self.own[1])
        if self.own == (0, 0) and min(white, red) > 500:  # a colourful tower nobody has measured
            return "valid" if self.shift <= (VALID_MAX + INVALID_MIN) / 2 else "invalid"
        if white + red > 300:
            return "valid" if white > red else "invalid"
        # Outline unclear (ghost hidden by an effect, odd lighting): fall back to the circle.
        return "valid" if self.shift <= VALID_MAX else "invalid"

    @property
    def valid(self) -> bool:
        return self.verdict == "valid"


class Holder:
    """A tower held in hand, with a baseline frame to compare the ground against."""

    def __init__(self, eng: Engine, tower: str):
        self.eng, self.tower = eng, tower.lower()
        if self.tower not in TOWERS and self.tower != "hero":
            raise ValueError(f"Unknown tower '{tower}'. Known: hero, {', '.join(sorted(TOWERS))}.")
        f = eng.look()
        _ingame(f)
        if perceive.red_x(f):
            _cancel_hold(eng)
            f = eng.look()
        self.base = f
        self.cash = _cash(f)
        self.armed = False
        self.probes: list[Probe] = []
        # Between rounds nothing on the map moves, so one frame settles a probe: 24 of 24 agreed with the
        # two-frame reading at 20, 35 and 50 ms (2026-12-22), at 60 to 90 ms a probe instead of 174.
        self.calm = perceive.play_state(f) == "idle"
        self.mark: np.ndarray | None = None  # the held ghost's own outline, from the last legal probe

    def _arm_hero(self) -> str | None:
        """Pick the hero up from its card (the hero hotkey only selects a placed hero). The shop
        header names a card only after it is clicked, so click, read, and drop it if wrong."""
        self.eng.click(*HERO_CARD, planned=self.base.game)
        pause(0.2)
        head = header(self.eng.look())
        name = next((h for h in HEROES if h in head), None)
        if name is None:
            _cancel_hold(self.eng)
        return name

    def arm(self, gx: float, gy: float) -> Result | None:
        if self.tower == "hero":
            word = self._arm_hero()
            if word is None:
                return Result("failed", "The first shop card is not a hero (list scrolled, or the hero is already placed).")
        else:
            word = TOWERS[self.tower][1]
            pick_up(self.eng, self.tower, self.base.game)
        self.eng.hover(gx + 14, gy + 10)
        pause(0.04)
        self.eng.hover(gx, gy)
        pause(0.12)
        f = self.eng.look()
        head = header(f)
        # Under load (fast forward, busy rounds) the ghost and its red X can take a few frames to
        # show; deciding too early led to an Escape just as the ghost arrived, which paused the game.
        for _ in range(5):
            if perceive.red_x(f) and word in head:
                break
            pause(0.12)
            f = self.eng.look()
            head = header(f)
        if not perceive.red_x(f) or word not in head:
            _cancel_hold(self.eng)
            return Result("failed", f"The {self.tower} did not arm (shop shows '{head}'): not enough cash, or locked.", {"cash": self.cash})
        self.armed = True
        return None

    def probe(self, gx: float, gy: float, settle: float | None = None) -> Probe:
        self.eng.nudge(gx, gy)
        pause(settle if settle is not None else 0.03 if self.calm else 0.05)
        now = self.eng.look(fast=True)
        again = None
        if not self.calm:
            pause(0.06)
            again = self.eng.look(fast=True)
        red, white = outline(self.base, now, gx, gy, again)
        own = OWN_COLOURS.get(self.tower, (0, 0))
        if min(white - own[0], red - own[1]) > 500:
            # Both outlines at once is a frame caught in mid-change (one reading in about 200): look again.
            pause(0.05)
            red, white = outline(self.base, self.eng.look(fast=True), gx, gy)
        p = Probe(gx, gy, redness(self.base, now, gx, gy), red, white, own)
        if p.valid and self.mark is None:
            self.mark = ghost_mark(self.base, now, gx, gy)
        self.probes.append(p)
        return p

    def drop(self) -> None:
        _cancel_hold(self.eng)
        self.armed = False

    def commit(self, gx: float, gy: float) -> Result:
        """Click the tower down. With Tower Placement Snapping on, a click on a spot the game refuses
        moves the held tower back to the last legal spot and keeps it in hand; a second click, without
        moving, places it there (seen 2026-12-22, v58.2). So a pixel's miss is finished, not dropped."""
        f0 = self.base
        self.eng.click(gx, gy)
        f2, let_go = released(self.eng, self.cash)
        at, snapped = (gx, gy), False
        if not let_go:
            found = find_ghost(f0, f2, self.mark, (gx, gy)) if self.mark is not None else None
            if found is not None:
                at, snapped = (float(found[0]), float(found[1])), True
                self.eng.click(gx, gy)
                f2, let_go = released(self.eng, self.cash)
        if not let_go:
            _cancel_hold(self.eng)
            return Result("refused", f"The game kept the {self.tower} in hand after the click at ({gx:.0f}, {gy:.0f}). Dropped it.")
        cash2 = _cash(f2)
        spent = (self.cash - cash2) if self.cash is not None and cash2 is not None else None
        x, y = at
        sprite = perceive.changed(f0, f2, (int(x - 18), int(y - 22), int(x + 18), int(y + 14)))
        ev = {"cash_before": self.cash, "cash_after": cash2, "sprite_change": round(sprite, 1), "at": [round(x), round(y)], "snapped": snapped}
        if (spent is not None and spent > 0) or sprite > 12:
            # Mid-round, pop income lands during the action, so the cash change is not the price.
            cash = f"cash {self.cash} -> {cash2}" if spent is not None else "cash unread"
            return Result("verified", f"Placed {self.tower} at ({x:.0f}, {y:.0f}); {cash}.", ev)
        return Result("unknown", f"The {self.tower} left the cursor but neither cash nor the spot confirm it.", ev)


def ring(cx: float, cy: float, r: float, step: float) -> list[tuple[float, float]]:
    if r == 0:
        return [(cx, cy)]
    n = max(6, int(2 * math.pi * r / step))
    return [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n)) for i in range(n)]


def in_play(x: float, y: float, margin: float = 12) -> bool:
    x0, y0, x1, y1 = PLAY
    return x0 + margin <= x <= x1 - margin and y0 + margin <= y <= y1 - margin


def _nearest_legal(h: Holder, gx: float, gy: float, max_r: float, dirs: int = 12) -> Probe | None:
    """The legal spot nearest to (gx, gy) for the held tower: the point itself, then rings of `dirs`
    directions at growing radius until some direction is legal, then bisecting each legal direction
    back toward the asked point."""
    units = [(math.cos(2 * math.pi * i / dirs), math.sin(2 * math.pi * i / dirs)) for i in range(dirs)]
    if in_play(gx, gy) and h.probe(gx, gy).valid:
        return h.probes[-1]
    prev = 0.0
    for r in (16, 32, 56, max_r):
        if r > max_r:
            break
        good = []
        for ux, uy in units:
            x, y = gx + ux * r, gy + uy * r
            if in_play(x, y) and h.probe(x, y).valid:
                good.append((ux, uy))
        if good:
            cands = []
            for ux, uy in good:
                lo, hi = prev, r  # lo refused (or the asked point), hi legal
                for _ in range(3):
                    mid = (lo + hi) / 2
                    x, y = gx + ux * mid, gy + uy * mid
                    if in_play(x, y) and h.probe(x, y).valid:
                        hi = mid
                    else:
                        lo = mid
                cands.append((hi, gx + ux * hi, gy + uy * hi))
            _, bx, by = min(cands)
            return Probe(bx, by, 0.0)
        prev = r
    return None


def _clamp(x: float, y: float) -> tuple[float, float]:
    return min(max(x, PLAY[0] + 12), PLAY[2] - 12), min(max(y, PLAY[1] + 12), PLAY[3] - 12)


def _nowhere(h: Holder, gx: float, gy: float, max_r: float) -> Result:
    h.drop()
    return Result("refused", f"No valid spot for {h.tower} within {max_r:.0f} px of ({gx:.0f}, {gy:.0f}) ({len(h.probes)} probes). Dropped it. Try a larger max_r, another point, or `validity` to see where it fits.",
                  {"probes": len(h.probes), "last_probes": [[round(p.x), round(p.y), p.red, p.white, round(p.shift, 3)] for p in h.probes[-6:]]})


def place_near(eng: Engine, tower: str, gx: float, gy: float, max_r: float = 96, dirs: int = 12) -> Result:
    """Place `tower` at the valid spot nearest to (gx, gy), as close to it (and to the track) as the
    game allows. Reports how far it moved from the requested point."""
    h = Holder(eng, tower)
    fail = h.arm(*_clamp(gx, gy))
    if fail:
        return fail
    best = _nearest_legal(h, gx, gy, max_r, dirs)
    if best is not None:
        # Confirm with a slower look before committing; step 4 px further out if it wavers.
        q = h.probe(best.x, best.y, settle=0.15)
        if not q.valid:
            dx, dy = best.x - gx, best.y - gy
            n = math.hypot(dx, dy) or 1.0
            q = h.probe(best.x + 4 * dx / n, best.y + 4 * dy / n, settle=0.15)
        best = q if q.valid else None
    if best is None:
        return _nowhere(h, gx, gy, max_r)
    res = h.commit(best.x, best.y)
    res.evidence.update({
        "asked": [round(gx), round(gy)], "placed": res.evidence.get("at") or [round(best.x), round(best.y)],
        "moved_px": round(math.hypot(best.x - gx, best.y - gy), 1), "probes": len(h.probes),
    })
    return res


def peek(eng: Engine, tower: str, gx: float, gy: float, max_r: float = 96) -> tuple[Result, Frame | None]:
    """Hold `tower` at the legal spot nearest (gx, gy), take a picture and put it back: nothing is bought.
    The picture shows its reach and, for towers that need sight, the red the game draws where a wall is
    in the way (Jack, 2026-12-22: look before dropping a Sniper)."""
    h = Holder(eng, tower)
    fail = h.arm(*_clamp(gx, gy))
    if fail:
        return fail, None
    best = _nearest_legal(h, gx, gy, max_r)
    if best is None:
        return _nowhere(h, gx, gy, max_r), None
    eng.nudge(best.x, best.y)
    pause(0.25)
    f = eng.look()
    h.drop()
    return Result("verified", f"held at ({best.x:.0f},{best.y:.0f}), not bought", {"at": [round(best.x), round(best.y)]}), f


def place_snug(eng: Engine, tower: str, gx: float, gy: float, others: list[Disc] = (), unit: float = UNIT,
               reach: float = 40, max_r: float = 96, budget: int | None = None) -> Result:
    """Place `tower` near (gx, gy) touching two things if it can: towers already there (`others`), a
    wall, the track edge. Never further than about `reach` from the legal spot nearest the asked
    point, because range matters more than packing. Rectangular towers go to the nearest spot. The
    search is shorter while a round runs, when each probe takes longer and time matters."""
    t = tower.lower()
    if t not in UNITS:
        return place_near(eng, tower, gx, gy, max_r=max_r)
    h = Holder(eng, tower)
    fail = h.arm(*_clamp(gx, gy))
    if fail:
        return fail
    start = _nearest_legal(h, gx, gy, max_r)
    if start is None:
        return _nowhere(h, gx, gy, max_r)
    # From here to the click, everything is in ground coordinates, where footprints are round.
    r = UNITS[t] * unit
    near = [Disc(*to_ground(d.x, d.y), d.r) for d in others if ground_distance(d.x, d.y, start.x, start.y) < d.r + r + 2 * reach]
    begin = to_ground(start.x, start.y)
    # The asked point may itself be on the track; stay near where the tower can really stand.
    target = to_ground(gx, gy) if ground_distance(start.x, start.y, gx, gy) <= reach / 2 else begin

    def legal(x: float, y: float) -> bool:
        sx, sy = to_screen(x, y)
        return in_play(sx, sy) and h.probe(sx, sy).valid

    spot = tuck(legal, begin, target, r, near, reach=reach, budget=budget or (45 if h.calm else 24))
    spot.x, spot.y = to_screen(spot.x, spot.y)
    q = h.probe(spot.x, spot.y, settle=0.12)
    if not q.valid:  # one doubtful look near an edge: fall back to the plain legal spot
        spot = Spot(start.x, start.y, 0, "the snug spot wavered; used the nearest legal one", spot.probes)
        q = h.probe(spot.x, spot.y, settle=0.12)
        if not q.valid:
            return _nowhere(h, gx, gy, max_r)
    res = h.commit(spot.x, spot.y)
    res.note += f" It sits {spot.how}." if spot.contacts else ""
    res.evidence.update({
        "asked": [round(gx), round(gy)], "placed": res.evidence.get("at") or [round(spot.x), round(spot.y)], "contacts": spot.contacts, "how": spot.how,
        "touching": [[round(v) for v in to_screen(near[i].x, near[i].y)] for i in spot.touching],
        "moved_px": round(math.hypot(spot.x - gx, spot.y - gy), 1), "probes": len(h.probes),
    })
    return res


def validity_map(eng: Engine, tower: str, box: tuple[float, float, float, float], step: float = 20) -> list[Probe]:
    """Probe a grid inside `box` with a held tower and return every probe (valid or not). About
    0.2 s per point; use it to see where a tower fits on a restricted map, ideally between rounds."""
    h = Holder(eng, tower)
    x0, y0, x1, y1 = box
    xs = list(np.arange(x0, x1 + 1, step))
    ys = list(np.arange(y0, y1 + 1, step))
    fail = h.arm(float(xs[0]), float(ys[0]))
    if fail:
        raise RuntimeError(fail.note)
    try:
        for j, y in enumerate(ys):
            for x in (xs if j % 2 == 0 else xs[::-1]):
                if in_play(x, y):
                    h.probe(float(x), float(y))
    finally:
        h.drop()
    return h.probes


def stones(rgb: np.ndarray, min_area: int = 6000) -> list[tuple[np.ndarray, np.ndarray]]:
    """The pixels (xs, ys) of each stone platform on the map (Sanctuary's moving pillars), largest first: khaki
    stone, where red at least matches green and blue is low, unlike the green vines and the dark floor. A flood
    fill on an 8x downsampled mask."""
    a = rgb.astype(np.int16)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = (r >= g - 5) & (r > 90) & (b < r - 35) & (g > 70)
    x0, y0, x1, y1 = PLAY
    keep = np.zeros_like(m)
    keep[y0:y1, x0:x1] = True
    small = (m & keep)[::8, ::8]
    seen = np.zeros_like(small)
    out = []
    for sy, sx in zip(*np.nonzero(small)):
        if seen[sy, sx]:
            continue
        stack, cells = [(sy, sx)], []
        seen[sy, sx] = True
        while stack:
            y, x = stack.pop()
            cells.append((y, x))
            for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if 0 <= ny < small.shape[0] and 0 <= nx < small.shape[1] and small[ny, nx] and not seen[ny, nx]:
                    seen[ny, nx] = True
                    stack.append((ny, nx))
        if len(cells) * 64 >= min_area:
            ys, xs = np.array(cells).T
            out.append((xs * 8 + 4, ys * 8 + 4))
    return sorted(out, key=lambda c: -len(c[0]))


def platforms(frame: Frame, min_area: int = 6000) -> list[tuple[float, float, int]]:
    """The stone platforms as (centre x, centre y, area), largest first."""
    return [(float(xs.mean()), float(ys.mean()), len(xs) * 64) for xs, ys in stones(frame.rgb, min_area)]


def _nearest(plats: list[tuple[float, float, int]], gx: float, gy: float) -> tuple[float, float, int] | None:
    return min(plats, key=lambda p: math.hypot(p[0] - gx, p[1] - gy), default=None)


def place_on_platform(eng: Engine, tower: str, gx: float, gy: float, dx: float = 0.0, dy: float = -20.0,
                      reach: float = 220, tries: int = 3) -> Result:
    """Place `tower` on the moving platform nearest (gx, gy), at (dx, dy) from its centre (the
    default sits on the top surface, above the centre of top plus side). Measures the platform's
    speed from two frames, holds the tower, and clicks where the platform will be. The game's
    answer decides: if the tower stays in hand it is dropped and the whole step is retried."""
    for attempt in range(1, tries + 1):
        f1 = eng.look(fast=True)
        p1 = _nearest(platforms(f1), gx, gy)
        if p1 is None or math.hypot(p1[0] - gx, p1[1] - gy) > reach:
            return Result("failed", f"No stone platform within {reach:.0f} px of ({gx:.0f}, {gy:.0f}).")
        pause(0.25)
        f2 = eng.look(fast=True)
        p2 = _nearest(platforms(f2), p1[0], p1[1])
        if p2 is None:
            continue
        dt = max(0.05, f2.t - f1.t)
        vx, vy = (p2[0] - p1[0]) / dt, (p2[1] - p1[1]) / dt
        h = Holder(eng, tower)
        fail = h.arm(p2[0] + dx, p2[1] + dy)
        if fail:
            return fail
        lead = time.monotonic() - f2.t + 0.12  # time from the second frame to the click
        tx, ty = p2[0] + vx * lead + dx, p2[1] + vy * lead + dy
        if not in_play(tx, ty):
            h.drop()
            continue
        res = h.commit(tx, ty)
        res.evidence.update({"attempt": attempt, "platform": [round(p2[0]), round(p2[1])],
                             "speed_px_s": [round(vx), round(vy)], "placed": [round(tx), round(ty)]})
        if res.status != "refused":
            return res
        gx, gy = p2[0] + vx * lead, p2[1] + vy * lead
    return Result("refused", f"The {tower} would not go onto the platform near ({gx:.0f}, {gy:.0f}) after {tries} tries.")

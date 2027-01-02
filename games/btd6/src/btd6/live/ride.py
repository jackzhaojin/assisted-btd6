"""Towers that ride on moving ground: Sanctuary's five stone pillars.

The board remembers where each tower was put. On Sanctuary the pillars step to a new place in the first half second of
every round, carrying their towers, and stand still until the next round starts. An order to upgrade a tower where it was
put would click the empty floor. So every sight finds out where each pillar stands and moves its towers along.

Measured 2026-12-25 (v58.2, Easy): each pillar has a few fixed places and walks back and forth between them, one step a
round. The same walk explains the picture of round 38 of 2026-11-08. The places below are the steps from where a pillar
stands before round 1; which one it is at now is read off the picture, by comparing it with the bare pillar.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import numpy as np
from PIL import Image

MOVING = {"sanctuary"}  # maps whose ground moves
SCALE = 3  # the comparison runs on a picture a third of the size: 2 ms for all five pillars
SURE = 0.55  # a pillar in plain sight scores 0.7 to 1.0 at its place, and under 0.45 at the others


@dataclass(frozen=True)
class Pillar:
    name: str
    top: tuple[int, int, int, int]  # where its flat top is before round 1
    face: tuple[int, int, int, int]  # and its front
    places: tuple[tuple[int, int], ...]  # steps from there, in walking order
    phase: int  # where in its walk (there and back) it stands before round 1

    def at(self, started: int) -> tuple[int, int]:
        """Its place while round `started` runs and until the next one starts; 0 is before round 1."""
        turn = 2 * (len(self.places) - 1)
        i = (self.phase + started) % turn
        return self.places[i if i < len(self.places) else turn - i]


PILLARS = (
    Pillar("upper left", (165, 335, 355, 470), (165, 440, 355, 560), ((-168, -267), (-141, -150), (-105, -60), (0, 0), (144, 30)), 5),
    Pillar("upper right", (872, 335, 1062, 470), (872, 440, 1062, 560), ((-144, 30), (0, 0), (108, -57), (141, -147), (168, -267)), 7),
    Pillar("lower left", (192, 668, 350, 770), (192, 760, 350, 850), ((57, -24), (0, 0), (-96, 42), (-159, 69)), 5),
    Pillar("lower middle", (478, 728, 634, 810), (478, 790, 634, 862), ((0, 0), (123, 0)), 0),
    Pillar("lower right", (828, 645, 984, 745), (828, 740, 984, 840), ((0, 0), (63, 24), (159, 60), (219, 84)), 0),
)


def _small(image) -> np.ndarray:
    return np.asarray(image.convert("L").resize((1440 // SCALE, 900 // SCALE), Image.BOX)).astype(np.float32)


def _match(ref: np.ndarray, now: np.ndarray, box: tuple[int, int, int, int], step: tuple[int, int]) -> float:
    """How well the bare pillar's `box`, moved by `step`, matches the picture: 1.0 is the same."""
    x0, y0, x1, y1 = (v // SCALE for v in box)
    best = -1.0
    for ey in (-1, 0, 1):
        for ex in (-1, 0, 1):
            dx, dy = step[0] // SCALE + ex, step[1] // SCALE + ey
            a, b = max(15, y0 + dy), min(286, y1 + dy)  # the map, without the wooden frame and the shop
            c, d = max(4, x0 + dx), min(406, x1 + dx)
            if (b - a) * (d - c) < 0.4 * (y1 - y0) * (x1 - x0):
                return -1.0
            u, v = ref[a - dy:b - dy, c - dx:d - dx], now[a:b, c:d]
            u, v = u - u.mean(), v - v.mean()
            best = max(best, float((u * v).sum() / np.sqrt((u * u).sum() * (v * v).sum() + 1)))
    return best


class Riders:
    def __init__(self):
        self.ref = np.asarray(Image.open(Path(__file__).with_name("sanctuary.png"))).astype(np.float32)  # bare pillars before round 1
        self.step: dict[str, tuple[int, int]] = {}  # pillar -> where it stands now, as a step from its first place
        self.on: dict[str, tuple[str, float, float]] = {}  # tower -> its pillar, and where the tower would be before round 1

    def see(self, image, towers: list, started: int) -> None:
        """`started` is the number of the last round that was started. What the picture shows counts; where a pillar cannot
        be made out (behind the lives counter, or mid-step), its walk says where it is."""
        now = _small(image)
        for p in PILLARS:
            # Towers hide a top and the screen's edge can hide either half, so each place is judged by its better half.
            scores = [max(_match(self.ref, now, p.top, s), _match(self.ref, now, p.face, s)) for s in p.places]
            i = int(np.argmax(scores))
            self.step[p.name] = p.places[i] if scores[i] >= SURE else p.at(started)
        self.on = {n: v for n, v in self.on.items() if any(t.name == n for t in towers)}
        for t in towers:
            if t.name not in self.on:
                self._board(t)
            if t.name in self.on:
                name, x, y = self.on[t.name]
                dx, dy = self.step[name]
                t.x, t.y = x + dx, y + dy

    def ahead(self, started: int) -> str:
        """Where the pillars step to when the next round starts, for the player: the middle of each flat top."""
        out = []
        for p in PILLARS:
            x, y = (p.top[0] + p.top[2]) / 2, (p.top[1] + p.top[3]) / 2
            (a, b), (c, d) = self.step.get(p.name, p.at(started)), p.at(started + 1)
            out.append(f"{p.name} ({x + a:.0f},{y + b:.0f}) to ({x + c:.0f},{y + d:.0f})")
        return "Pillars now, and where they step with their towers when the next round starts: " + "; ".join(out)

    def _board(self, t) -> None:
        """A tower seen for the first time: which pillar is it on?"""
        for p in PILLARS:
            if p.name not in self.step:
                continue
            dx, dy = self.step[p.name]
            x0, y0, x1, y1 = p.top
            if x0 - 15 <= t.x - dx <= x1 + 15 and y0 - 25 <= t.y - dy <= y1 + 25:
                self.on[t.name] = (p.name, t.x - dx, t.y - dy)
                return

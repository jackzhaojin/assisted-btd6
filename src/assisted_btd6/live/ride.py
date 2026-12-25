"""Towers that ride on moving ground (Sanctuary's stone pillars).

The board remembers where each tower was put; there the ground then carries it away, and an order to upgrade it would click
the empty floor. So every sight finds the pillars again and moves the towers standing on them along.
"""

from __future__ import annotations

import math

import numpy as np

from ..engine.placement import stones

MOVING = {"sanctuary"}  # maps whose ground moves
FOLLOW = 110  # px a pillar can move between two sights; they stand more than 200 apart
NEAR = 150  # px from a pillar's anchor within which a tower stands on it


def anchors(image) -> list[tuple[float, float]]:
    """One point per pillar: the middle of its width and near its top edge. Not the centre of what shows, because
    the map's lower edge cuts the front pillars off and what shows changes as they move."""
    out = []
    for xs, ys in stones(np.asarray(image.convert("RGB"))):
        out.append((float(np.percentile(xs, 2) + np.percentile(xs, 98)) / 2, float(np.percentile(ys, 3))))
    return out


class Riders:
    def __init__(self):
        self.pillars: list[tuple[float, float]] = []
        self.on: dict[str, tuple[int, float, float]] = {}  # tower -> pillar, offset from its anchor

    def see(self, image, towers: list) -> None:
        now = anchors(image)
        if not now:
            return
        for i, p in enumerate(self.pillars):
            q = min(now, key=lambda q: math.dist(p, q))
            if math.dist(p, q) <= FOLLOW:
                self.pillars[i] = q
        self.pillars += [q for q in now if all(math.dist(p, q) > FOLLOW for p in self.pillars)]
        self.on = {n: v for n, v in self.on.items() if any(t.name == n for t in towers)}
        fresh = set()
        for t in towers:
            if t.name in self.on:
                i, dx, dy = self.on[t.name]
                t.x, t.y = self.pillars[i][0] + dx, self.pillars[i][1] + dy
            else:
                i = min(range(len(self.pillars)), key=lambda i: math.dist(self.pillars[i], (t.x, t.y)))
                if math.dist(self.pillars[i], (t.x, t.y)) <= NEAR:
                    fresh.add(i)
                    self.on[t.name] = (i, t.x - self.pillars[i][0], t.y - self.pillars[i][1])
        self._settle(fresh, towers)

    def _settle(self, fresh: set[int], towers: list) -> None:
        """A new tower hides some of its pillar's edge, which nudges the anchor. The others there did not move, so
        measure their offsets again from where they stand."""
        for t in towers:
            i = self.on.get(t.name, (None,))[0]
            if i in fresh:
                self.on[t.name] = (i, t.x - self.pillars[i][0], t.y - self.pillars[i][1])

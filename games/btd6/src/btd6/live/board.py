"""What stands where. The engine knows exactly where it put each tower; Claude points about 10 px off
when it reads a tower's place from a picture. So towers are named here and orders use the names."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

from ..control.snug import UNIT, UNITS, Disc

MULTIPLIER = {"easy": 0.85, "medium": 1.0, "hard": 1.08, "impoppable": 1.2}


@dataclass
class Tower:
    name: str
    kind: str
    x: float
    y: float
    tiers: list[int] = field(default_factory=lambda: [0, 0, 0])
    since: int | None = None
    level: int = 0  # of the hero, where his levels are bought
    next_price: int = 0
    read: int = 0  # the round his panel was last looked at: he levels by himself too, so an old price is wrong

    @property
    def code(self) -> str:
        return "-".join(map(str, self.tiers))


class Prices:
    """Upgrade prices from towers.json at this difficulty, less what this account's Monkey Knowledge takes off.
    Close, not exact: some discounts depend on what else is on the map, and the price in the game wins."""

    def __init__(self, towers_json: Path, difficulty: str, account_json: Path | None = None, top: int = 5):
        self.top = top
        self.k = MULTIPLIER.get(difficulty.lower(), 1.0)
        own = json.loads(account_json.read_text()) if account_json and account_json.exists() else {}
        self.off = {name: v["off"] for name, v in own.items() if name != "_meta"}
        rows = json.loads(towers_json.read_text()) if towers_json.exists() else []
        self.rows = {r.get("key"): r for r in rows if r.get("key") != "_meta"}

    def _at(self, medium: float) -> int:
        return int(medium * self.k / 5 + 0.5 + 1e-9) * 5  # halves go up, as in the game: $250 is $215 on Easy

    def paid(self, t: Tower) -> int:
        """What the tower has cost so far, by the list."""
        ups = {(u["path"], u["tier"]): u for u in self.rows.get(t.kind, {}).get("key_upgrades", [])}
        have = [ups.get((p + 1, n)) for p in range(3) for n in range(1, t.tiers[p] + 1)]
        return (self.base(t.kind) or 0) + sum(self._at(u["cost_medium"]) - self.off.get(u["name"], 0) for u in have if u and u.get("cost_medium"))

    def sells(self, t: Tower) -> int:
        """70% of that, and 80% for a farm with Banana Salvage (x-x-2 and up)."""
        return round(self.paid(t) * (0.8 if t.kind == "farm" and t.tiers[2] >= 2 else 0.7))

    def base(self, kind: str) -> int | None:
        c = self.rows.get(kind, {}).get("base_cost_medium")
        return self._at(c) if c else None

    def next(self, t: Tower) -> dict[int, tuple[str, int]]:
        """For each path that can still go up: (upgrade name, price)."""
        ups = {(u["path"], u["tier"]): u for u in self.rows.get(t.kind, {}).get("key_upgrades", [])}
        out = {}
        for p in (1, 2, 3):
            want = list(t.tiers)
            want[p - 1] += 1
            u = ups.get((p, want[p - 1]))
            if u and u.get("cost_medium") and allowed(want, self.top):
                out[p] = (u["name"], self._at(u["cost_medium"]) - self.off.get(u["name"], 0))
        return out


def income(kind: str, tiers: list[int]) -> tuple[int, str]:
    """What an income tower pays in a round, and how. Numbers: towers-support.md (Banana Farm) and combos-and-theory.md (Merchantman)."""
    a, b, c = tiers
    if kind == "buccaneer" and c >= 3:
        return 220 if c == 3 else 520 if c == 4 else 820, "by itself"  # $20 of it from Trade Agreements, which this account has
    if kind != "farm":
        return 0, ""
    more = 1.25 if b >= 2 else 1
    if a >= 4:
        return round(5 * (300 if a == 4 else 1200) * more), "if collected"
    if c >= 3:
        return round((16 + 2 * min(a, 2)) * (20 if c == 3 else 70) * more) + (4000 if c == 5 else 0), "by itself"
    if b >= 3:
        return (225, 275, 325)[min(a, 2)], "into its bank" + (", which empties itself when full" if c >= 2 else "")
    return round((4, 6, 8, 16)[a] * 20 * more), "if collected"


def allowed(tiers: list[int], top: int = 5) -> bool:
    """The crosspath rule: one path up to 5 (or to the highest tier this game allows), a second up to 2, the third at 0."""
    s = sorted(tiers, reverse=True)
    return s[0] <= top and s[1] <= 2 and s[2] == 0


class Board:
    def __init__(self, prices: Prices | None = None, unit: float = UNIT):
        self.towers: list[Tower] = []
        self.prices, self.unit = prices, unit
        self._count: dict[str, int] = {}

    def add(self, kind: str, x: float, y: float, round_no: int | None = None) -> Tower:
        self._count[kind] = self._count.get(kind, 0) + 1
        name = "hero" if kind == "hero" else f"{kind}{self._count[kind]}"
        t = Tower(name, kind, x, y, since=round_no)
        self.towers.append(t)
        return t

    def get(self, name: str) -> Tower | None:
        hit = next((t for t in self.towers if t.name == name), None)
        if hit is None and name and not name[-1].isdigit():
            same = [t for t in self.towers if t.kind == name]
            hit = same[0] if len(same) == 1 else None  # "druid" is clear when there is one druid
        return hit

    def remove(self, name: str) -> None:
        self.towers = [t for t in self.towers if t.name != name]

    def discs(self) -> list[Disc]:
        return [Disc(t.x, t.y, UNITS.get(t.kind, 9) * self.unit) for t in self.towers]

    def text(self) -> str:
        if not self.towers:
            return "no towers yet"
        rows = []
        for t in self.towers:
            row = f"{t.name} ({t.x:.0f},{t.y:.0f})"
            if t.kind != "hero":
                nxt = self.prices.next(t) if self.prices else {}
                row += f" {t.code}" + "".join(f", {p}: {n} ${c:,}" for p, (n, c) in nxt.items())
                pays, how = income(t.kind, t.tiers)
                if pays:
                    row += f" [pays ${pays:,} a round {how}" + (f"; sells for about ${self.prices.sells(t):,}]" if self.prices else "]")
            elif t.level:
                row += f" level {t.level}" + (f", level {t.level + 1}: ${t.next_price:,}" if t.next_price else "")
            rows.append(row)
        return "\n".join(rows)

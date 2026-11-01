"""Shared shapes: what the HUD says, what the agent did, and what is on the board."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any

SCREENS = ["between_rounds", "playing", "victory", "defeat", "popup", "menu", "unknown"]


@dataclass
class Hud:
    screen: str = "unknown"
    round: int | None = None
    max_round: int | None = None
    cash: int | None = None
    lives: int | None = None

    @classmethod
    def from_dict(cls, d: dict[str, Any] | None) -> Hud:
        d = d or {}
        screen = d.get("screen") if d.get("screen") in SCREENS else "unknown"
        return cls(
            screen=screen,
            round=_int(d.get("round")),
            max_round=_int(d.get("max_round")),
            cash=_int(d.get("cash")),
            lives=_int(d.get("lives")),
        )

    def line(self) -> str:
        r = f"round {self.round}" + (f"/{self.max_round}" if self.max_round else "") if self.round else "round ?"
        cash = f"${self.cash:,}" if self.cash is not None else "$?"
        lives = f"{self.lives} lives" if self.lives is not None else "? lives"
        return f"{r}, {cash}, {lives} ({self.screen})"


def _int(v: Any) -> int | None:
    try:
        return None if v is None else int(v)
    except (TypeError, ValueError):
        return None


@dataclass
class Action:
    """One thing done with the hands. Cells, not pixels, so it means the same on any screen."""

    op: str  # place | upgrade | sell | target | click | key
    cell: str | None = None
    tower: str | None = None
    path: int | None = None
    times: int = 1
    dx: float = 0.0
    dy: float = 0.0
    key: str | None = None

    def signature(self) -> str:
        if self.op == "place":
            nudge = f"{self.dx:+.1f},{self.dy:+.1f}" if (self.dx or self.dy) else ""
            return f"place {self.tower}@{self.cell}{nudge}"
        if self.op == "upgrade":
            return f"upgrade {self.cell} path{self.path}x{self.times}"
        if self.op == "sell":
            return f"sell {self.cell}"
        if self.op == "target":
            return f"target {self.cell}x{self.times}"
        if self.op == "click":
            return f"click {self.cell}"
        if self.op == "sweep":
            return f"hover {self.cell}"
        return f"key {self.key}"

    def to_dict(self) -> dict[str, Any]:
        return {k: v for k, v in asdict(self).items() if v not in (None, 0, 0.0) or k in ("op",)}

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> Action:
        return cls(
            op=d["op"],
            cell=d.get("cell"),
            tower=d.get("tower"),
            path=d.get("path"),
            times=int(d.get("times", 1) or 1),
            dx=float(d.get("dx", 0.0) or 0.0),
            dy=float(d.get("dy", 0.0) or 0.0),
            key=d.get("key"),
        )

    @property
    def shapes_board(self) -> bool:
        return self.op in ("place", "upgrade", "sell", "target")


@dataclass
class Tower:
    tower: str
    upgrades: list[int] = field(default_factory=lambda: [0, 0, 0])
    targeting: int = 0


class Board:
    """What the agent believes is on the map, built from its own successful actions."""

    def __init__(self) -> None:
        self.towers: dict[str, Tower] = {}

    def apply(self, action: Action) -> None:
        if action.op == "place" and action.cell and action.tower:
            self.towers[action.cell] = Tower(action.tower)
        elif action.op == "upgrade" and action.cell in self.towers and action.path:
            t = self.towers[action.cell]
            t.upgrades[action.path - 1] = min(5, t.upgrades[action.path - 1] + action.times)
        elif action.op == "sell" and action.cell:
            self.towers.pop(action.cell, None)
        elif action.op == "target" and action.cell in self.towers:
            self.towers[action.cell].targeting += action.times

    def signature(self) -> str:
        return "|".join(
            f"{t.tower}@{cell}:{'-'.join(map(str, t.upgrades))}"
            for cell, t in sorted(self.towers.items())
        )

    def describe(self) -> list[str]:
        if not self.towers:
            return ["(nothing placed yet)"]
        return [
            f"{t.tower} at {cell}, upgrades {'-'.join(map(str, t.upgrades))}"
            + (f", targeting changed {t.targeting}x" if t.targeting else "")
            for cell, t in sorted(self.towers.items())
        ]

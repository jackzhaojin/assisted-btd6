"""A game that is an object in this process: it can draw itself and it takes taps and keys. No window, no mouse, no waiting."""

from __future__ import annotations

from typing import Any, Protocol

from .contract import Blocked, Engine, Frame, Surface, build


class Canvas(Protocol):
    def draw(self) -> Any: ...  # a PIL picture of the surface's size
    def tap(self, x: float, y: float) -> None: ...
    def key(self, name: str) -> None: ...


class SimEyes:
    def __init__(self, target: str, canvas: Canvas):
        self.target, self.canvas = target, canvas

    def look(self, fast: bool = False) -> Frame:
        picture = self.canvas.draw()
        return Frame(self.target, picture, picture, source="sim")


class SimHands:
    def __init__(self, target: str, canvas: Canvas):
        self.target, self.canvas = target, canvas

    def _can(self, verb: str):
        act = getattr(self.canvas, verb, None)
        if act is None:
            raise Blocked(f"This game has no use for '{verb}'.", "cannot")
        return act

    def hover(self, x: float, y: float, planned: Any = None) -> None:
        self._can("hover")(x, y)

    nudge = hover

    def tap(self, x: float, y: float, times: int = 1, gap: float = 0.1, planned: Any = None) -> None:
        for _ in range(times):
            self._can("tap")(x, y)

    def drag(self, start: tuple[float, float], end: tuple[float, float], planned: Any = None) -> None:
        self._can("drag")(start, end)

    def scroll(self, x: float, y: float, notches: int, planned: Any = None) -> None:
        self._can("scroll")(x, y, notches)

    def key(self, name: str, planned: Any = None) -> None:
        self._can("key")(name)

    def front(self) -> str:
        return "already"

    def rest(self, seconds: float) -> None:
        pass  # nothing happens here unless somebody acts

    def health(self) -> str | None:
        return None


def open_sim(surface: Surface, canvas: Canvas) -> Engine:
    target = f"sim:{surface.name}"
    return build(surface, SimEyes(target, canvas), SimHands(target, canvas))

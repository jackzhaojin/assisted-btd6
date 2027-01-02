"""What an engine is: a pair of eyes and a pair of hands for one game, with a gate between whoever plays and the hands.

    eyes   take a picture of the game                         (a window, an emulator's screen, a web page, a program's own canvas)
    hands  press, drag, type                                  (the real mouse, adb, browser events, a method call)
    gate   decides before every press whether it may happen   (the same for all, and nobody can go around it)

Eyes and hands can be changed one by one as long as both belong to the same target. `build` puts them together and is the only way
to get an Engine; a game and a player never see raw hands."""

from __future__ import annotations

import time
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any, Protocol

from .. import paths


class Blocked(RuntimeError):
    """Input was withheld. `reason` says why in words a player can act on; `code` is one word for a program."""

    def __init__(self, reason: str, code: str):
        super().__init__(reason)
        self.reason = reason
        self.code = code


@dataclass
class Frame:
    """One look at the game. `image` has one pixel for every point of the surface; `hires` is the same picture as sharp as the
    engine can make it. `game` says where the game was at that moment; hand it back as `planned`, and a press is withheld when
    the game has moved since."""

    game: Any
    image: Any
    hires: Any
    t: float = field(default_factory=time.monotonic)
    source: str = ""

    @property
    def rgb(self):
        import numpy as np

        return np.asarray(self.image)

    def age(self) -> float:
        return time.monotonic() - self.t

    def crop(self, x0: float, y0: float, x1: float, y1: float, hires: bool = False):
        if not hires:
            return self.image.crop((round(x0), round(y0), round(x1), round(y1)))
        k = self.hires.width / self.image.width
        return self.hires.crop((round(x0 * k), round(y0 * k), round(x1 * k), round(y1 * k)))


@dataclass(frozen=True)
class Surface:
    """All an engine knows about a game, and the game brings it."""

    name: str
    size: tuple[int, int]  # the frame every point is given in, whatever size the window or screen really has
    keys: frozenset[str] = frozenset()  # the only keys that are ever pressed
    deliberate: frozenset[str] = frozenset()  # keys that go out only with key(..., deliberately=True)
    forbidden: Callable[[Frame, float, float], str | None] = lambda frame, x, y: None  # why a press here may cost something, or None
    app: Any = None  # how this kind of engine finds the game: an application, a package, an address


class Eyes(Protocol):
    target: str  # "mac:<app>", "adb:<device>", "page:<n>", "sim:<name>"

    def look(self, fast: bool = False) -> Frame: ...


class Hands(Protocol):
    """Raw. Points are in the surface's frame. `planned` is the `game` of the picture an action was decided on."""

    target: str

    def hover(self, x: float, y: float, planned: Any = None) -> None: ...
    def nudge(self, x: float, y: float) -> None: ...
    def tap(self, x: float, y: float, times: int = 1, gap: float = 0.1, planned: Any = None) -> None: ...
    def drag(self, start: tuple[float, float], end: tuple[float, float], planned: Any = None) -> None: ...
    def scroll(self, x: float, y: float, notches: int, planned: Any = None) -> None: ...
    def key(self, name: str, planned: Any = None) -> None: ...
    def front(self) -> str: ...
    def rest(self, seconds: float) -> None: ...
    def health(self) -> str | None: ...


FRESH = 2.0  # seconds a picture may be old when a press is judged by it


class Engine:
    """What a player and a game get. Made by `build`."""

    def __init__(self, surface: Surface, eyes: Eyes, hands: Hands):
        self.surface, self._eyes, self.hands = surface, eyes, hands
        self.seen: Frame | None = None

    # -- eyes ---------------------------------------------------------------

    def look(self, fast: bool = False) -> Frame:
        frame = self._eyes.look(fast)
        if frame.image.size != self.surface.size:
            raise Blocked(f"The picture is {frame.image.size} and {self.surface.name} is played on {self.surface.size}.", "shape")
        self.seen = frame
        return frame

    def health(self) -> str | None:
        """None when all is well, else what is wrong."""
        return self.hands.health()

    # -- the gate, the same for every engine ----------------------------------

    def _open(self) -> None:
        if paths.STOP_FILE.exists():
            raise Blocked(f"Stopped by {paths.STOP_FILE.name} file. Delete it to let the engine act again.", "stopped")

    def _may(self, x: float, y: float) -> None:
        self._open()
        w, h = self.surface.size
        if not (0 <= x <= w and 0 <= y <= h):
            raise Blocked(f"({x:.0f}, {y:.0f}) is outside the game area {self.surface.size}.", "outside")
        frame = self.seen if self.seen is not None and self.seen.age() < FRESH else self.look()
        why = self.surface.forbidden(frame, x, y)
        if why:
            raise Blocked(f"'{why}' is on screen at or near that spot; the engine will not click there.", "forbidden")

    # -- hands ----------------------------------------------------------------

    def hover(self, x: float, y: float, planned: Any = None) -> None:
        self._open()
        self.hands.hover(x, y, planned)

    def nudge(self, x: float, y: float) -> None:
        """A short move for trying spots: no glide."""
        self._open()
        self.hands.nudge(x, y)

    def click(self, x: float, y: float, planned: Any = None) -> None:
        self._may(x, y)
        self.hands.tap(x, y, planned=planned)

    def presses(self, x: float, y: float, times: int, gap: float = 0.1, planned: Any = None) -> None:
        """The same button several times in a row, about as fast as a person taps."""
        self._may(x, y)
        self.hands.tap(x, y, times, gap, planned)

    def drag(self, start: tuple[float, float], end: tuple[float, float], planned: Any = None) -> None:
        self._may(*start)
        self._may(*end)
        self.hands.drag(start, end, planned)

    def wheel(self, x: float, y: float, notches: int, planned: Any = None) -> None:
        """Scroll what is under (x, y). Nothing is pressed."""
        self._open()
        self.hands.scroll(x, y, notches, planned)

    def key(self, name: str, planned: Any = None, deliberately: bool = False) -> None:
        self._open()
        if name not in self.surface.keys and not (deliberately and name in self.surface.deliberate):
            raise Blocked(f"The engine does not press '{name}'.", "key")
        self.hands.key(name, planned)

    def type_code(self, text: str, planned: Any = None) -> None:
        """Letters and digits into a text field. Only for a screen the caller has just recognised as one with a field: in a game
        the same keys are hotkeys."""
        if not text.isalnum() or not text.isascii():
            raise Blocked("Only letters and digits can be typed.", "key")
        for ch in text.lower():
            self._open()
            self.hands.key(ch, planned)
            self.hands.rest(0.06)

    def front(self) -> str:
        """Make sure the game gets what the hands do, and say how."""
        self._open()
        return self.hands.front()

    def wait(self, seconds: float) -> None:
        self.hands.rest(seconds)

    def close(self) -> None:
        """Give back what the engine opened for itself. A game that was already running keeps running."""
        end = getattr(self.hands, "close", None)
        if end is not None:
            end()


def build(surface: Surface, eyes: Eyes, hands: Hands) -> Engine:
    if eyes.target != hands.target:
        raise ValueError(f"These eyes watch {eyes.target} and these hands hold {hands.target}: they would play a game they do not see")
    return Engine(surface, eyes, hands)

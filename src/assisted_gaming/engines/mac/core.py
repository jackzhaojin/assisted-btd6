"""A game in a window on this Mac: window capture for eyes, the real mouse and keyboard for hands.

These hands share the pointer and the focus with whoever sits at the computer. So on top of the gate every engine has, each
event is preceded by the Mac's own one (gate.py), and it runs again after the cursor arrives, right before the button goes down."""

from __future__ import annotations

import math

from ..contract import Blocked, Engine, Frame, Surface, build
from . import capture, focus, geometry
from .gate import Gate
from .geometry import Game
from .inputs import MARKER, Mouse, Timing
from ...pause import pause
from .presence import KeyGuard, Watcher, save_state


class Window:
    """The game's window as last seen. Eyes and hands of one engine share it."""

    def __init__(self, app: geometry.MacApp):
        self.target = f"mac:{app.bundle}"
        self.game: Game = geometry.find_game(app)

    def refind(self) -> None:
        """Pick the game up again if it was relaunched (new pid or window id)."""
        try:
            self.game = geometry.refresh(self.game)
        except geometry.GameNotFound:
            self.game = geometry.find_game(self.game.app)


class MacEyes:
    def __init__(self, window: Window):
        self.window, self.target = window, window.target

    def look(self, fast: bool = False) -> Frame:
        frame = capture.grab(self.window.game, fast)
        self.window.game = frame.game
        return frame


class MacHands:
    def __init__(self, window: Window, gate: Gate | None = None, timing: Timing | None = None):
        self.window, self.target = window, window.target
        self.gate = gate or Gate()
        if self.gate.watcher is None:
            self.gate.watcher = Watcher(MARKER)
        self.mouse = Mouse(timing)
        self.guard = KeyGuard(MARKER, lambda: self.window.game.pid)

    def remember(self) -> None:
        """Note when the engine last moved the cursor, so the next process does not mistake
        the system idle timer (reset by the engine's own moves) for a person."""
        if self.mouse.last_wall:
            save_state(self.mouse.last_wall)

    def front(self) -> str:
        self.gate.unlocked()
        how = focus.ensure_front(self.window.game, self.gate, self.mouse, guard=self.guard)
        self.window.game = geometry.refresh(self.window.game)
        return how

    def rest(self, seconds: float) -> None:
        pause(seconds)

    def health(self) -> str | None:
        try:
            self.window.refind()
        except geometry.GameNotFound as e:
            return str(e)
        return None

    def _arrive(self, planned: Game | None, gx: float, gy: float) -> tuple[Game, float, float]:
        game = self.gate.all(planned or self.window.game, [(gx, gy)])
        x, y = game.to_global(gx, gy)
        self.mouse.path(x, y)
        pause(self.mouse.t.settle)
        cx, cy = self.mouse.cursor()
        if math.hypot(cx - x, cy - y) > 1.5:
            raise Blocked("The cursor is not where the engine put it; a person moved it. Stopping.", "person")
        game = self.gate.all(game, [(gx, gy)])
        return game, x, y

    def nudge(self, x: float, y: float) -> None:
        """One move event, same gate, no glide."""
        game = self.gate.all(self.window.game, [(x, y)])
        at = game.to_global(x, y)
        self.mouse.move(*at)
        self.window.game = game

    def hover(self, x: float, y: float, planned: Game | None = None) -> None:
        self.window.game, _, _ = self._arrive(planned, x, y)

    def tap(self, x: float, y: float, times: int = 1, gap: float = 0.1, planned: Game | None = None) -> None:
        """The gate looks before each press."""
        game, gx, gy = self._arrive(planned, x, y)
        for i in range(times):
            if i:
                pause(max(0.0, gap - self.mouse.t.click_hold))
                game = self.gate.all(game, [(x, y)])
            self.mouse.down(gx, gy)
            pause(self.mouse.t.click_hold)
            self.mouse.up(gx, gy)
        self.window.game = game

    def scroll(self, x: float, y: float, notches: int, planned: Game | None = None) -> None:
        game, _, _ = self._arrive(planned, x, y)
        self.mouse.wheel(notches)
        self.window.game = game

    def drag(self, start: tuple[float, float], end: tuple[float, float], planned: Game | None = None) -> None:
        game, x0, y0 = self._arrive(planned, *start)
        self.gate.point(game, *end)
        self.mouse.down(x0, y0)
        pause(0.08)
        try:
            self.mouse.path(*game.to_global(*end), dragging=True, max_step=12.0)
            pause(self.mouse.t.settle)
            self.gate.place(game)
        finally:
            self.mouse.up(*(self.mouse.last or (x0, y0)))
        self.window.game = game

    def key(self, name: str, planned: Game | None = None) -> None:
        game = self.gate.all(planned or self.window.game, keys=True)
        self.mouse.key(name)
        self.window.game = game


def open_window(surface: Surface, gate: Gate | None = None, timing: Timing | None = None) -> Engine:
    """An engine for a game in a window. `surface.app` is its MacApp."""
    window = Window(surface.app)
    return build(surface, MacEyes(window), MacHands(window, gate, timing))

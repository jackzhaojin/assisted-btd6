"""Gated low-level verbs: look, hover, click, drag, key. Every input event is preceded by the
gate, and the gate runs again after the cursor arrives, right before the button goes down."""

from __future__ import annotations

import math

from . import capture, focus, geometry
from .capture import Frame
from .gate import Blocked, Gate
from .geometry import Game
from .inputs import MARKER, Hands, Timing
from .presence import KeyGuard, Watcher, save_state
from .pause import pause

# Keys the engine will press. Shift is never set (Shift+number fires Powers, which cost
# account currency), and Space is absent: starting rounds goes through its own verb.
ALLOWED_KEYS = set("qwertyuzxcvbnmasdfghjkli") | {",", ".", "/", "tab", "backspace", "esc", "pageup", "pagedown"} | set("1234567890")


class Engine:
    def __init__(self, gate: Gate | None = None, timing: Timing | None = None):
        self.gate = gate or Gate()
        if self.gate.watcher is None:
            self.gate.watcher = Watcher(MARKER)
        self.hands = Hands(timing)
        self.game: Game = geometry.find_game()
        self.guard = KeyGuard(MARKER, lambda: self.game.pid)

    def refind(self) -> None:
        """Pick the game up again if it was relaunched (new pid or window id)."""
        try:
            self.game = geometry.refresh(self.game)
        except geometry.GameNotFound:
            self.game = geometry.find_game()

    def remember(self) -> None:
        """Note when the engine last moved the cursor, so the next process does not mistake
        the system idle timer (reset by the engine's own moves) for a person."""
        if self.hands.last_wall:
            save_state(self.hands.last_wall)

    # -- eyes ---------------------------------------------------------------

    def look(self, fast: bool = False) -> Frame:
        frame = capture.grab(self.game, fast)
        self.game = frame.game
        return frame

    # -- focus --------------------------------------------------------------

    def front(self) -> str:
        how = focus.ensure_front(self.gate, self.hands, guard=self.guard)
        self.game = geometry.refresh(self.game)
        return how

    # -- hands --------------------------------------------------------------

    def _arrive(self, planned: Game, gx: float, gy: float, dragging: bool = False) -> tuple[Game, float, float]:
        game = self.gate.all(planned, [(gx, gy)])
        x, y = game.to_global(gx, gy)
        self.hands.path(x, y, dragging=dragging)
        pause(self.hands.t.settle)
        cx, cy = self.hands.cursor()
        if math.hypot(cx - x, cy - y) > 1.5:
            raise Blocked("The cursor is not where the engine put it; a person moved it. Stopping.", "person")
        game = self.gate.all(game, [(gx, gy)])
        return game, x, y

    def nudge(self, gx: float, gy: float) -> Game:
        """A short ghost move for placement probes: one move event, same gate, no glide."""
        game = self.gate.all(self.game, [(gx, gy)])
        x, y = game.to_global(gx, gy)
        self.hands._mouse(self.hands.Q.kCGEventMouseMoved, x, y)
        self.hands.last = (x, y)
        self.game = game
        return game

    def hover(self, gx: float, gy: float, planned: Game | None = None) -> Game:
        game, _, _ = self._arrive(planned or self.game, gx, gy)
        self.game = game
        return game

    def click(self, gx: float, gy: float, planned: Game | None = None) -> Game:
        game, x, y = self._arrive(planned or self.game, gx, gy)
        self.hands.down(x, y)
        pause(self.hands.t.click_hold)
        self.hands.up(x, y)
        self.game = game
        return game

    def wheel(self, gx: float, gy: float, notches: int, planned: Game | None = None) -> Game:
        """Scroll a list under (gx, gy), for example the shop. Nothing is pressed."""
        game, _, _ = self._arrive(planned or self.game, gx, gy)
        self.hands.wheel(notches)
        self.game = game
        return game

    def presses(self, gx: float, gy: float, times: int, gap: float = 0.1, planned: Game | None = None) -> Game:
        """The same button several times in a row, about as fast as a person taps. The gate looks before each press."""
        game, x, y = self._arrive(planned or self.game, gx, gy)
        for i in range(times):
            if i:
                pause(max(0.0, gap - self.hands.t.click_hold))
                game = self.gate.all(game, [(gx, gy)])
            self.hands.down(x, y)
            pause(self.hands.t.click_hold)
            self.hands.up(x, y)
        self.game = game
        return game

    def drag(self, start: tuple[float, float], end: tuple[float, float], planned: Game | None = None) -> Game:
        game, x0, y0 = self._arrive(planned or self.game, *start)
        self.gate.point(game, *end)
        self.hands.down(x0, y0)
        pause(0.08)
        try:
            x1, y1 = game.to_global(*end)
            self.hands.path(x1, y1, dragging=True, max_step=12.0)
            pause(self.hands.t.settle)
            self.gate.place(game)
        finally:
            x1, y1 = self.hands.last or (x0, y0)
            self.hands.up(x1, y1)
        self.game = game
        return game

    def key(self, name: str, planned: Game | None = None) -> Game:
        if name not in ALLOWED_KEYS:
            raise Blocked(f"The engine does not press '{name}'.", "key")
        game = self.gate.all(planned or self.game, keys=True)
        self.hands.key(name)
        self.game = game
        return game

    def type_code(self, text: str, planned: Game | None = None) -> Game:
        """Letters and digits into a text field. Only for a screen the caller has just recognised as one with a field:
        in a game the same keys are hotkeys."""
        if not text.isalnum() or not text.isascii():
            raise Blocked("Only letters and digits can be typed.", "key")
        game = planned or self.game
        for ch in text.lower():
            game = self.gate.all(game, keys=True)
            self.hands.key(ch)
            pause(0.06)
        self.game = game
        return game

    def space(self, planned: Game | None = None) -> Game:
        """Play / fast forward. Separate from key() so it is never sent by accident."""
        game = self.gate.all(planned or self.game, keys=True)
        self.hands.key("space")
        self.game = game
        return game

    def wait(self, seconds: float) -> None:
        pause(seconds)

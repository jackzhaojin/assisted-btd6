"""Checks run immediately before every input event. Any failure stops the input (fail closed).

These are the checks whose absence caused the misclicks of 2026-11-01 and 2026-11-02: input
sent after the window or the monitors moved, clicks that landed on the menu bar, the desktop
or another app, input while a person was using the mouse, and keys typed into the wrong app.
"""

from __future__ import annotations

from dataclasses import dataclass

from . import geometry, presence
from .geometry import Game

IDLE_NEEDED = 1.5  # seconds a person must have left the input alone before the engine acts
STOP_FILE = __import__("pathlib").Path(__file__).resolve().parents[3] / ".btd6-engine" / "STOP"
MODIFIERS = 0x00020000 | 0x00040000 | 0x00080000 | 0x00100000 | 0x00010000  # shift ctrl alt cmd capslock
EDGE = 3.0  # points kept clear of the content edge


class Blocked(RuntimeError):
    """Input was withheld. `reason` says why in words the agent can act on."""

    def __init__(self, reason: str, code: str):
        super().__init__(reason)
        self.reason = reason
        self.code = code


@dataclass
class Gate:
    idle_needed: float = IDLE_NEEDED
    watcher: presence.Watcher | None = None

    def frontmost_pid(self) -> int | None:
        import CoreFoundation as CF
        from AppKit import NSWorkspace

        # Let AppKit apply pending activation changes, or frontmostApplication can be stale. No waiting: a 5 ms
        # wait took 100 ms once macOS held this process's timers back (see pause.py).
        for _ in range(20):
            if CF.CFRunLoopRunInMode(CF.kCFRunLoopDefaultMode, 0, True) != CF.kCFRunLoopRunHandledSource:
                break
        ws = NSWorkspace.sharedWorkspace()
        front, bar = ws.frontmostApplication(), ws.menuBarOwningApplication()
        if front is None or bar is None or front.processIdentifier() != bar.processIdentifier():
            return None
        return int(front.processIdentifier())

    def person_idle(self) -> float:
        if self.watcher is not None and self.watcher.alive:
            return self.watcher.person_idle()
        return presence.idle_seconds()

    def stopped(self) -> None:
        if STOP_FILE.exists():
            raise Blocked(f"Stopped by {STOP_FILE.name} file. Delete it to let the engine act again.", "stopped")

    def modifiers(self) -> None:
        """A key the engine presses while a person holds Shift becomes Shift+key: Shift+number
        fires Powers (account currency). So no key goes out while any modifier is held."""
        import Quartz

        flags = Quartz.CGEventSourceFlagsState(Quartz.kCGEventSourceStateHIDSystemState)
        if flags & MODIFIERS:
            raise Blocked("A modifier key (Shift, Ctrl, Alt, Cmd or Caps Lock) is held; no keys are sent until it is released.", "modifier")

    def person(self) -> None:
        idle = self.person_idle()
        if idle < self.idle_needed:
            seen = self.watcher.last_seen if self.watcher is not None else None
            who = "" if not seen else (" (a mouse or keyboard)" if seen[1] == 0 else f" (another program, pid {seen[1]})")
            raise Blocked(f"Input came from outside the engine{who} {idle:.1f}s ago; the engine waits.", "person")

    def place(self, planned: Game) -> Game:
        """The window and displays must be exactly where they were when the action was planned."""
        try:
            now = geometry.refresh(planned)
        except geometry.GameNotFound as e:
            raise Blocked(str(e), "no_game") from e
        if not now.same_place(planned):
            raise Blocked("The game window or the monitors moved since the last look. Look again before acting.", "moved")
        return now

    def focus(self, game: Game) -> None:
        if self.frontmost_pid() != game.pid:
            raise Blocked("The game is not the frontmost app, so keys and clicks would go elsewhere.", "focus")

    def point(self, game: Game, gx: float, gy: float) -> tuple[float, float]:
        """A game point that is safe to click: inside the content area, on a live display, and
        with the game window (not the menu bar, an overlay or another app) on top there."""
        if not game.content.inset(EDGE).contains(*game.to_global(gx, gy)):
            raise Blocked(f"({gx:.0f}, {gy:.0f}) is outside the game area {game.size}.", "outside")
        x, y = game.to_global(gx, gy)
        if game.layout.display_at(x, y) is None:
            raise Blocked("That point is not on any active display.", "offscreen")
        top = geometry.window_at(x, y)
        if top is None or int(top.get("kCGWindowNumber", -1)) != game.wid:
            owner = (top or {}).get("kCGWindowOwnerName", "nothing")
            raise Blocked(f"{owner} is on top of the game at ({gx:.0f}, {gy:.0f}); the click would land there.", "covered")
        owner_pid = geometry.ax_owner(x, y)
        if owner_pid is not None and owner_pid != game.pid:
            raise Blocked(f"Another app (pid {owner_pid}) owns the spot ({gx:.0f}, {gy:.0f}); the click would land there.", "covered")
        return x, y

    def all(self, planned: Game, points: list[tuple[float, float]] = (), keys: bool = False) -> Game:
        self.stopped()
        self.person()
        if keys:
            self.modifiers()
        game = self.place(planned)
        self.focus(game)
        for gx, gy in points:
            self.point(game, gx, gy)
        return game

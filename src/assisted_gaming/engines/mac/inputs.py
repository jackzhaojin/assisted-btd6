"""Mouse and keyboard as real HID-level events, shaped the way a Unity game reads them.

Every event comes from one private event source stamped with MARKER, so the engine can tell its
own input from a person's (a person's events carry no source pid and no marker). A private
source also leaves the system idle timer alone, which is how `presence` knows when Jack last
touched the mouse or keyboard. Presses are held for a few frames: Unity can miss a press and
release that arrive within one frame.
"""

from __future__ import annotations

import math
import time
from dataclasses import dataclass

from ...pause import pause

MARKER = 0x62746436  # any fixed number: it only has to be ours

KEYCODES = {
    "a": 0, "s": 1, "d": 2, "f": 3, "h": 4, "g": 5, "z": 6, "x": 7, "c": 8, "v": 9, "b": 11, "q": 12,
    "w": 13, "e": 14, "r": 15, "y": 16, "t": 17, "1": 18, "2": 19, "3": 20, "4": 21, "6": 22, "5": 23,
    "9": 25, "7": 26, "8": 28, "0": 29, "o": 31, "u": 32, "i": 34, "p": 35, "l": 37, "j": 38, "k": 40,
    ",": 43, "/": 44, "n": 45, "m": 46, ".": 47, "`": 50, "tab": 48, "space": 49, "backspace": 51,
    "esc": 53, "return": 36, "pageup": 116, "pagedown": 121, "left": 123, "right": 124, "down": 125, "up": 126,
}


@dataclass
class Timing:
    key_hold: float = 0.05
    click_hold: float = 0.05
    step: float = 0.008  # between movement events
    settle: float = 0.05  # after arriving, before pressing


class Mouse:
    """The mouse and the keyboard, raw. Only core.MacHands uses it, and passes every event through the gate first."""

    def __init__(self, timing: Timing | None = None):
        import Quartz
        from Foundation import NSProcessInfo

        # Once a process posts a keyboard event, macOS treats it like an app that may nap: its
        # timers then fire about 100 ms late (sleep(0.05) took 140 ms, captures 3x slower;
        # measured 2026-11-03). Declaring latency-critical user activity first prevents it.
        self._activity = NSProcessInfo.processInfo().beginActivityWithOptions_reason_(
            0x00FFFFFF | 0xFF00000000, "assisted-gaming: real-time game control")  # UserInitiated | LatencyCritical
        self.Q = Quartz
        self.t = timing or Timing()
        src = Quartz.CGEventSourceCreate(Quartz.kCGEventSourceStatePrivate)
        Quartz.CGEventSourceSetUserData(src, MARKER)
        Quartz.CGEventSourceSetLocalEventsSuppressionInterval(src, 0.0)
        for st in (Quartz.kCGEventSuppressionStateSuppressionInterval, Quartz.kCGEventSuppressionStateRemoteMouseDrag):
            Quartz.CGEventSourceSetLocalEventsFilterDuringSuppressionState(src, Quartz.kCGEventFilterMaskPermitAllEvents, st)
        self.src = src
        self.last: tuple[float, float] | None = None  # where the engine last put the cursor
        self.last_wall: float | None = None  # wall-clock time of the engine's last event

    def cursor(self) -> tuple[float, float]:
        p = self.Q.CGEventGetLocation(self.Q.CGEventCreate(None))
        return p.x, p.y

    def _post(self, ev) -> None:
        self.Q.CGEventSetFlags(ev, 0)
        self.Q.CGEventPost(self.Q.kCGHIDEventTap, ev)
        self.last_wall = time.time()

    def _mouse(self, kind, x: float, y: float, clicks: int = 1) -> None:
        Q = self.Q
        ev = Q.CGEventCreateMouseEvent(self.src, kind, (x, y), Q.kCGMouseButtonLeft)
        if kind in (Q.kCGEventLeftMouseDown, Q.kCGEventLeftMouseUp):
            Q.CGEventSetIntegerValueField(ev, Q.kCGMouseEventClickState, clicks)
        self._post(ev)

    def path(self, x: float, y: float, dragging: bool = False, max_step: float = 40.0) -> None:
        """Glide to (x, y) in small moves so the game sees hover and drag motion."""
        Q = self.Q
        sx, sy = self.last if self.last else self.cursor()
        dist = math.hypot(x - sx, y - sy)
        n = max(2, min(30, math.ceil(dist / max_step)))
        kind = Q.kCGEventLeftMouseDragged if dragging else Q.kCGEventMouseMoved
        for i in range(1, n + 1):
            k = i / n
            k = k * k * (3 - 2 * k)  # ease in and out
            self._mouse(kind, sx + (x - sx) * k, sy + (y - sy) * k)
            pause(self.t.step)
        self.last = (x, y)

    def move(self, x: float, y: float) -> None:
        """One step, no glide."""
        self._mouse(self.Q.kCGEventMouseMoved, x, y)
        self.last = (x, y)

    def wheel(self, notches: int) -> None:
        """Turn the scroll wheel where the cursor is; below zero shows what is further down."""
        Q = self.Q
        for _ in range(abs(notches)):
            self._post(Q.CGEventCreateScrollWheelEvent(self.src, Q.kCGScrollEventUnitLine, 1, 1 if notches > 0 else -1))
            pause(0.03)

    def down(self, x: float, y: float) -> None:
        self._mouse(self.Q.kCGEventLeftMouseDown, x, y)

    def up(self, x: float, y: float) -> None:
        self._mouse(self.Q.kCGEventLeftMouseUp, x, y)

    def key(self, name: str, hold: float | None = None) -> None:
        code = KEYCODES[name]
        Q = self.Q
        down = Q.CGEventCreateKeyboardEvent(self.src, code, True)
        up = Q.CGEventCreateKeyboardEvent(self.src, code, False)
        self._post(down)
        pause(self.t.key_hold if hold is None else hold)
        self._post(up)

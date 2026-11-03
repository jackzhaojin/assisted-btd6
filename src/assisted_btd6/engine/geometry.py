"""Where the game is, read fresh from the window server every time.

CG global space: points, origin at the top-left of the main display, y down. Window bounds,
display bounds and CGEvent positions all use it, so no flips are needed here (only AppKit's
NSScreen is bottom-left, and this module never uses it).
"""

from __future__ import annotations

import subprocess
from dataclasses import dataclass
from functools import lru_cache

BUNDLE_ID = "com.ninjakiwi.bloonstd6plus"
WINDOW_TITLE = "BloonsTD6+"
# Game points: a fixed 1440x900 frame for the game area, whatever size the window really is
# (windowed at the 1440 setting it is exactly this; fullscreen on the laptop it is 1800x1130).
# Every measured position in the engine is in this frame; inputs are scaled at send time.
REF_W, REF_H = 1440, 900


@dataclass(frozen=True)
class Box:
    x: float
    y: float
    w: float
    h: float

    def contains(self, px: float, py: float) -> bool:
        return self.x <= px < self.x + self.w and self.y <= py < self.y + self.h

    def inset(self, d: float) -> Box:
        return Box(self.x + d, self.y + d, self.w - 2 * d, self.h - 2 * d)


@dataclass(frozen=True)
class Display:
    id: int
    bounds: Box
    scale: float
    main: bool


@dataclass(frozen=True)
class Layout:
    """A snapshot of the display arrangement. Equal snapshots mean nothing moved."""

    displays: tuple[Display, ...]

    def signature(self) -> tuple:
        return tuple((d.id, d.bounds, d.scale, d.main) for d in self.displays)

    def display_at(self, x: float, y: float) -> Display | None:
        return next((d for d in self.displays if d.bounds.contains(x, y)), None)


@dataclass(frozen=True)
class Game:
    """The game window at one instant: ids, the whole window, and its content area."""

    pid: int
    wid: int
    window: Box
    content: Box
    layout: Layout

    @property
    def title_bar(self) -> float:
        return self.content.y - self.window.y

    @property
    def size(self) -> tuple[int, int]:
        """The game-point frame (always 1440x900)."""
        return REF_W, REF_H

    @property
    def real_size(self) -> tuple[int, int]:
        """The game area's actual size in screen points."""
        return round(self.content.w), round(self.content.h)

    def to_global(self, gx: float, gy: float) -> tuple[float, float]:
        """Game point to CG global point, scaled to the game area's real size."""
        return self.content.x + gx * self.content.w / REF_W, self.content.y + gy * self.content.h / REF_H

    def to_game(self, x: float, y: float) -> tuple[float, float]:
        return (x - self.content.x) * REF_W / self.content.w, (y - self.content.y) * REF_H / self.content.h

    def same_place(self, other: Game) -> bool:
        return (
            self.wid == other.wid
            and self.content == other.content
            and self.layout.signature() == other.layout.signature()
        )

    def scale(self) -> float:
        d = self.layout.display_at(self.content.x + self.content.w / 2, self.content.y + self.content.h / 2)
        return d.scale if d else 1.0


class GameNotFound(RuntimeError):
    pass


def read_layout() -> Layout:
    import Quartz

    err, ids, n = Quartz.CGGetActiveDisplayList(32, None, None)
    out = []
    for d in ids[:n]:
        b = Quartz.CGDisplayBounds(d)
        mode = Quartz.CGDisplayCopyDisplayMode(d)
        scale = Quartz.CGDisplayModeGetPixelWidth(mode) / max(1, Quartz.CGDisplayModeGetWidth(mode)) if mode else 1.0
        out.append(Display(int(d), Box(b.origin.x, b.origin.y, b.size.width, b.size.height), scale, bool(Quartz.CGDisplayIsMain(d))))
    return Layout(tuple(out))


def game_pid() -> int | None:
    from AppKit import NSRunningApplication

    apps = NSRunningApplication.runningApplicationsWithBundleIdentifier_(BUNDLE_ID)
    return int(apps[0].processIdentifier()) if apps and len(apps) else None


def _window_infos(pid: int) -> list[dict]:
    import Quartz

    opts = Quartz.kCGWindowListOptionOnScreenOnly | Quartz.kCGWindowListExcludeDesktopElements
    return [
        w
        for w in Quartz.CGWindowListCopyWindowInfo(opts, Quartz.kCGNullWindowID) or []
        if int(w.get("kCGWindowOwnerPID", -1)) == pid and int(w.get("kCGWindowLayer", 0)) == 0
    ]


def _box(w: dict) -> Box:
    b = w["kCGWindowBounds"]
    return Box(float(b["X"]), float(b["Y"]), float(b["Width"]), float(b["Height"]))


@lru_cache(maxsize=1)
def content_aspect() -> float | None:
    """The game's own render resolution (width / height) from its preferences, if stored."""
    try:
        out = subprocess.run(["defaults", "read", BUNDLE_ID], capture_output=True, text=True, timeout=3).stdout
    except Exception:
        return None
    vals = {}
    for line in out.splitlines():
        line = line.strip().rstrip(";")
        for key in ("Screenmanager Resolution Width", "Screenmanager Resolution Height"):
            if line.startswith(f'"{key}"'):
                try:
                    vals[key] = float(line.split("=")[-1])
                except ValueError:
                    pass
    w, h = vals.get("Screenmanager Resolution Width"), vals.get("Screenmanager Resolution Height")
    return w / h if w and h else None


def content_box(window: Box, layout: Layout) -> Box:
    """The window minus its title bar. Fullscreen windows (covering a display, or filling it
    under the menu bar, where the title bar is a separate strip that slides in) have none: the
    window's own shape already matches the game's aspect."""
    for d in layout.displays:
        if d.bounds == window:
            return window
    for aspect in filter(None, (content_aspect(), 16 / 10)):
        if abs(window.h - window.w / aspect) < 12:
            return window
    for aspect in filter(None, (content_aspect(), 16 / 10, 16 / 9)):
        bar = window.h - window.w / aspect
        if 16 <= bar <= 60:
            return Box(window.x, window.y + bar, window.w, window.h - bar)
    return Box(window.x, window.y + 32, window.w, window.h - 32)


def find_game() -> Game:
    """Locate the game by bundle id, then its titled layer-0 window. Never by title alone:
    an editor window called assisted-btd6 must never match."""
    pid = game_pid()
    if pid is None:
        raise GameNotFound("BloonsTD6+ is not running.")
    infos = _window_infos(pid)
    titled = [w for w in infos if w.get("kCGWindowName") == WINDOW_TITLE]
    pool = titled or [w for w in infos if _box(w).h > 300]
    if not pool:
        raise GameNotFound("BloonsTD6+ is running but has no visible window (minimized, hidden, or on another Space).")
    w = max(pool, key=lambda i: _box(i).w * _box(i).h)
    layout = read_layout()
    window = _box(w)
    return Game(pid, int(w["kCGWindowNumber"]), window, content_box(window, layout), layout)


def refresh(game: Game) -> Game:
    """Re-read the same window. Raises if it is gone."""
    import Quartz

    infos = Quartz.CGWindowListCopyWindowInfo(Quartz.kCGWindowListOptionIncludingWindow, game.wid) or []
    if not infos or not infos[0].get("kCGWindowIsOnscreen", False):
        return find_game()
    layout = read_layout()
    window = _box(infos[0])
    return Game(game.pid, game.wid, window, content_box(window, layout), layout)


def window_at(x: float, y: float) -> dict | None:
    """The frontmost on-screen window containing a global point, any layer (menu bar, Control
    Center, overlays included). Transparent full-screen overlays count: they eat clicks."""
    import Quartz

    displays = {d.bounds for d in read_layout().displays}
    for w in Quartz.CGWindowListCopyWindowInfo(Quartz.kCGWindowListOptionOnScreenOnly, Quartz.kCGNullWindowID) or []:
        if w.get("kCGWindowAlpha", 1.0) == 0:
            continue
        # The Dock keeps an invisible window over each whole display that clicks pass through
        # (except over the Dock itself, which the accessibility check catches).
        if w.get("kCGWindowOwnerName") == "Dock" and w.get("kCGWindowName") == "Dock" and _box(w) in displays:
            continue
        if _box(w).contains(x, y):
            return w
    return None


_system_wide = None


def ax_owner(x: float, y: float) -> int | None:
    """The pid owning the accessibility element at a global point (what a click would hit)."""
    global _system_wide
    import HIServices

    if _system_wide is None:
        _system_wide = HIServices.AXUIElementCreateSystemWide()
    err, el = HIServices.AXUIElementCopyElementAtPosition(_system_wide, x, y, None)
    if err or el is None:
        return None
    err, pid = HIServices.AXUIElementGetPid(el, None)
    return None if err else int(pid)

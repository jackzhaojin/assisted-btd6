"""Where the game is, read fresh from the window server every time.

CG global space: points, origin at the top-left of the main display, y down. Window bounds,
display bounds and CGEvent positions all use it, so no flips are needed here (only AppKit's
NSScreen is bottom-left, and this module never uses it).
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class MacApp:
    """How a game is found on a Mac. `frame` is the fixed size every point of the game is given in, whatever size the window
    really is; inputs are scaled when they are sent."""

    bundle: str  # the application's bundle id
    title: str  # the title of its game window
    frame: tuple[int, int] = (1440, 900)

    @property
    def aspect(self) -> float:
        return self.frame[0] / self.frame[1]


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
    app: MacApp

    @property
    def title_bar(self) -> float:
        return self.content.y - self.window.y

    @property
    def size(self) -> tuple[int, int]:
        """The frame of game points, always the same."""
        return self.app.frame

    @property
    def real_size(self) -> tuple[int, int]:
        """The game area's actual size in screen points."""
        return round(self.content.w), round(self.content.h)

    def to_global(self, gx: float, gy: float) -> tuple[float, float]:
        """Game point to CG global point, scaled to the game area's real size."""
        return self.content.x + gx * self.content.w / self.size[0], self.content.y + gy * self.content.h / self.size[1]

    def to_game(self, x: float, y: float) -> tuple[float, float]:
        return (x - self.content.x) * self.size[0] / self.content.w, (y - self.content.y) * self.size[1] / self.content.h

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


class ScreenLocked(GameNotFound):
    """Behind the lock screen nothing can be seen or pressed, and only a person opens it."""

    def __init__(self):
        super().__init__("The Mac's screen is locked. Only a person can unlock it, with their password or Touch ID.")


def screen_locked() -> bool:
    """macOS's own word for it (0.1 ms). A game opened behind the lock has no window an engine can use (2027-01-02)."""
    import Quartz

    return bool((Quartz.CGSessionCopyCurrentDictionary() or {}).get("CGSSessionScreenIsLocked", False))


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


def game_pid(app: MacApp) -> int | None:
    from AppKit import NSRunningApplication

    apps = NSRunningApplication.runningApplicationsWithBundleIdentifier_(app.bundle)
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


TITLE_BAR = 32.0  # points, macOS 26


def content_box(window: Box, layout: Layout, aspect: float = 16 / 10) -> Box:
    """The window minus its title bar. Fullscreen windows (covering a display, or filling it
    under the menu bar, where the title bar is a separate strip that slides in) have none: the
    window's own shape already matches the game's aspect.

    Worked out from the shape alone. Reading the game's preferences for its resolution made macOS
    ask "allow access to data from other apps" for every engine process (2026-12-25)."""
    for d in layout.displays:
        if d.bounds == window:
            return window
    if abs(window.h - window.w / aspect) < 12:
        return window
    if abs(window.w / (window.h - TITLE_BAR) - aspect) < 0.015:
        return Box(window.x, window.y + TITLE_BAR, window.w, window.h - TITLE_BAR)
    for shape in (aspect, 16 / 9):
        bar = window.h - window.w / shape
        if 16 <= bar <= 60:
            return Box(window.x, window.y + bar, window.w, window.h - bar)
    return Box(window.x, window.y + TITLE_BAR, window.w, window.h - TITLE_BAR)


def find_game(app: MacApp) -> Game:
    """Locate the game by bundle id, then its titled layer-0 window. Never by title alone:
    an editor window that happens to name the game must never match."""
    if screen_locked():
        raise ScreenLocked
    pid = game_pid(app)
    if pid is None:
        raise GameNotFound(f"{app.title} is not running.")
    infos = _window_infos(pid)
    titled = [w for w in infos if w.get("kCGWindowName") == app.title]
    pool = titled or [w for w in infos if _box(w).h > 300]
    if not pool:
        raise GameNotFound(f"{app.title} is running but has no visible window (minimized, hidden, or on another Space).")
    w = max(pool, key=lambda i: _box(i).w * _box(i).h)
    layout = read_layout()
    window = _box(w)
    return Game(pid, int(w["kCGWindowNumber"]), window, content_box(window, layout, app.aspect), layout, app)


def refresh(game: Game) -> Game:
    """Re-read the same window. Raises if it is gone."""
    import Quartz

    infos = Quartz.CGWindowListCopyWindowInfo(Quartz.kCGWindowListOptionIncludingWindow, game.wid) or []
    if not infos or not infos[0].get("kCGWindowIsOnscreen", False):
        return find_game(game.app)
    layout = read_layout()
    window = _box(infos[0])
    return Game(game.pid, game.wid, window, content_box(window, layout, game.app.aspect), layout, game.app)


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

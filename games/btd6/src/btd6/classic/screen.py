"""Find the BTD6 window, bring it forward, and capture it.

Rects are in input space, the coordinates pyautogui clicks in: points on macOS, physical
pixels on Windows (the process is made DPI aware so capture and clicks agree).
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass
from pathlib import Path

from PIL import Image


@dataclass(frozen=True)
class Rect:
    left: float
    top: float
    width: float
    height: float

    def point(self, x: float, y: float) -> tuple[float, float]:
        """Normalized (0..1) game position to input coordinates."""
        return self.left + x * self.width, self.top + y * self.height

    def as_tuple(self) -> tuple[float, float, float, float]:
        return self.left, self.top, self.width, self.height


@dataclass(frozen=True)
class GameWindow:
    rect: Rect
    owner: str
    handle: int | None = None
    pid: int | None = None


class FocusError(RuntimeError):
    """Input was withheld because the game could not be verified as foreground."""


def init_dpi() -> None:
    """On Windows, opt into per-monitor DPI so window rects, mss and pyautogui share pixels."""
    if sys.platform == "win32":
        import ctypes

        try:
            ctypes.windll.shcore.SetProcessDpiAwareness(2)
        except Exception:
            try:
                ctypes.windll.user32.SetProcessDPIAware()
            except Exception:
                pass


def find_window(titles: list[str]) -> GameWindow | None:
    if sys.platform == "darwin":
        return _find_mac(titles)
    if sys.platform == "win32":
        return _find_win(titles)
    return None


def _find_mac(titles: list[str]) -> GameWindow | None:
    import Quartz

    options = Quartz.kCGWindowListOptionOnScreenOnly | Quartz.kCGWindowListExcludeDesktopElements
    best: GameWindow | None = None
    for info in Quartz.CGWindowListCopyWindowInfo(options, Quartz.kCGNullWindowID) or []:
        if info.get("kCGWindowLayer", 0) != 0:
            continue
        owner = str(info.get("kCGWindowOwnerName") or "")
        name = str(info.get("kCGWindowName") or "")
        if not any(t.lower() in owner.lower() or t.lower() in name.lower() for t in titles):
            continue
        b = info["kCGWindowBounds"]
        rect = _strip_title_bar(Rect(b["X"], b["Y"], b["Width"], b["Height"]))
        if best is None or rect.width * rect.height > best.rect.width * best.rect.height:
            best = GameWindow(rect=rect, owner=owner, pid=int(info["kCGWindowOwnerPID"]))
    return best


def _strip_title_bar(r: Rect) -> Rect:
    # A windowed game on macOS reports its title bar as part of the window. BTD6 draws
    # 16:9 or wider, so extra height above that is the title bar.
    extra = r.height - r.width * 9 / 16
    if 4 < extra < 60:
        return Rect(r.left, r.top + extra, r.width, r.height - extra)
    return r


def _find_win(titles: list[str]) -> GameWindow | None:
    import ctypes
    from ctypes import wintypes

    user32 = ctypes.windll.user32
    found: list[tuple[int, str]] = []

    @ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
    def visit(hwnd, _lparam):
        if user32.IsWindowVisible(hwnd):
            length = user32.GetWindowTextLengthW(hwnd)
            buf = ctypes.create_unicode_buffer(length + 1)
            user32.GetWindowTextW(hwnd, buf, length + 1)
            if any(t.lower() in buf.value.lower() for t in titles):
                found.append((hwnd, buf.value))
        return True

    user32.EnumWindows(visit, 0)
    for hwnd, title in found:
        rc = wintypes.RECT()
        user32.GetClientRect(hwnd, ctypes.byref(rc))
        pt = wintypes.POINT(0, 0)
        user32.ClientToScreen(hwnd, ctypes.byref(pt))
        if rc.right - rc.left > 200:
            return GameWindow(Rect(pt.x, pt.y, rc.right - rc.left, rc.bottom - rc.top), title, int(hwnd))
    return None


def focus(window: GameWindow | None) -> None:
    """Bring the identified game to the front and verify it before sending input."""
    if window is None:
        raise FocusError("BTD6 window is not identified; refusing to send input.")
    if sys.platform == "darwin":
        from AppKit import NSApplicationActivateIgnoringOtherApps, NSRunningApplication, NSWorkspace

        if not window.pid:
            raise FocusError("BTD6 process is not identified; refusing to send input.")
        app = NSRunningApplication.runningApplicationWithProcessIdentifier_(window.pid)
        if app is None:
            raise FocusError("BTD6 process is no longer running; refusing to send input.")
        app.activateWithOptions_(NSApplicationActivateIgnoringOtherApps)
        deadline = time.monotonic() + 1.0
        while time.monotonic() < deadline:
            front = NSWorkspace.sharedWorkspace().frontmostApplication()
            if front is not None and front.processIdentifier() == window.pid:
                return
            time.sleep(0.05)
        raise FocusError("Could not bring BTD6 to the foreground; refusing to send input.")
    elif sys.platform == "win32" and window.handle:
        import ctypes

        user32 = ctypes.windll.user32
        if user32.GetForegroundWindow() == window.handle:
            return
        # Windows refuses SetForegroundWindow from a background process unless it just
        # had input; a tap of Alt counts.
        user32.keybd_event(0x12, 0, 0, 0)
        user32.keybd_event(0x12, 0, 2, 0)
        user32.ShowWindow(window.handle, 9)  # SW_RESTORE
        user32.SetForegroundWindow(window.handle)
        if user32.GetForegroundWindow() != window.handle:
            raise FocusError("Could not bring BTD6 to the foreground; refusing to send input.")
    else:
        raise FocusError("Cannot verify the BTD6 foreground window on this platform.")


class Screen:
    """Grabs the game area as an RGB image at native resolution."""

    def __init__(self, rect: Rect):
        self.rect = rect
        self._mss = None

    def grab(self) -> Image.Image:
        r = self.rect
        if sys.platform == "darwin":
            return _grab_mac(r)
        import mss

        if self._mss is None:
            self._mss = mss.MSS() if hasattr(mss, "MSS") else mss.mss()
        box = {"left": round(r.left), "top": round(r.top), "width": round(r.width), "height": round(r.height)}
        shot = self._mss.grab(box)
        return Image.frombytes("RGB", shot.size, shot.bgra, "raw", "BGRX")


def _grab_mac(r: Rect) -> Image.Image:
    # screencapture works on every macOS version that mss has trouble with; the
    # terminal running btd6 needs Screen Recording permission either way.
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "shot.png"
        region = f"{round(r.left)},{round(r.top)},{round(r.width)},{round(r.height)}"
        done = subprocess.run(["screencapture", "-x", "-R", region, str(path)], capture_output=True, timeout=10)
        if done.returncode != 0 or not path.exists():
            raise RuntimeError(
                "Screen capture failed. Give the terminal running btd6 Screen Recording permission "
                "(System Settings > Privacy & Security > Screen Recording). "
                + done.stderr.decode(errors="ignore").strip()
            )
        img = Image.open(path)
        img.load()
        return img.convert("RGB")


def can_capture() -> bool | None:
    """Best-effort permission check. None means the platform cannot say."""
    if sys.platform == "darwin":
        import Quartz

        return bool(Quartz.CGPreflightScreenCaptureAccess())
    return None

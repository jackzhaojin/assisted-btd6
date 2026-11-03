"""Window-only capture: just the game's pixels, even when other windows cover it.

CGWindowListCreateImage is obsoleted in the macOS 15 SDK but still works at runtime on 26.5
(12-20 ms per frame). ScreenCaptureKit is the replacement when it stops working.
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
from PIL import Image

from .geometry import Game, refresh


@dataclass
class Frame:
    """One look at the game. `image` is the content area at 1 px per game point; `hires` is
    the same area at the display's full pixel density (2x on Retina), for zooms and fine checks."""

    game: Game
    image: Image.Image
    hires: Image.Image
    t: float = field(default_factory=time.monotonic)
    source: str = "cg"  # which capture path produced it: cg (fast) or screencapture (fallback)

    @property
    def rgb(self) -> np.ndarray:
        return np.asarray(self.image)

    def age(self) -> float:
        return time.monotonic() - self.t

    def crop(self, x0: float, y0: float, x1: float, y1: float, hires: bool = False) -> Image.Image:
        if not hires:
            return self.image.crop((round(x0), round(y0), round(x1), round(y1)))
        k = self.hires.width / self.image.width
        return self.hires.crop((round(x0 * k), round(y0 * k), round(x1 * k), round(y1 * k)))


class CaptureFailed(RuntimeError):
    pass


class CaptureBusy(CaptureFailed):
    """Another engine process owns capture. On this Mac two processes capturing at once stall
    each other (legacy and ScreenCaptureKit alike, measured 2026-11-03), so only one may."""


LOCK = Path(__file__).resolve().parents[3] / "data" / "engine" / "capture.lock"
_lock_fd = None


def own_capture() -> None:
    """Take the machine-wide capture lock for this process (once), or raise CaptureBusy."""
    global _lock_fd
    if _lock_fd is not None:
        return
    import fcntl
    import os

    LOCK.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(LOCK, os.O_RDWR | os.O_CREAT, 0o644)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        os.close(fd)
        raise CaptureBusy("Another engine process (usually `btd6e serve`) owns capture. Send commands through it.")
    os.ftruncate(fd, 0)
    os.write(fd, str(os.getpid()).encode())
    _lock_fd = fd


class _SCK:
    """ScreenCaptureKit window capture (the supported API). Completion handlers arrive through
    the run loop, so the calling thread spins it while waiting; blocking instead deadlocks."""

    def __init__(self):
        self.filters: dict[int, object] = {}
        self.broken = False

    def _spin(self, box: dict, key: str, timeout: float) -> bool:
        from Foundation import NSDate, NSRunLoop

        end = time.monotonic() + timeout
        while key not in box and time.monotonic() < end:
            NSRunLoop.currentRunLoop().runUntilDate_(NSDate.dateWithTimeIntervalSinceNow_(0.005))
        return key in box

    def _filter(self, wid: int):
        if wid in self.filters:
            return self.filters[wid]
        import ScreenCaptureKit as SCK

        box: dict = {}
        SCK.SCShareableContent.getShareableContentExcludingDesktopWindows_onScreenWindowsOnly_completionHandler_(
            True, True, lambda content, err: box.__setitem__("c", content))
        if not self._spin(box, "c", 2.0) or box["c"] is None:
            return None
        win = next((w for w in box["c"].windows() if w.windowID() == wid), None)
        if win is None:
            return None
        self.filters = {wid: SCK.SCContentFilter.alloc().initWithDesktopIndependentWindow_(win)}
        return self.filters[wid]

    def image(self, wid: int, w_px: int, h_px: int, timeout: float = 1.5):
        if self.broken:
            return None
        import ScreenCaptureKit as SCK

        filt = self._filter(wid)
        if filt is None:
            return None
        cfg = SCK.SCStreamConfiguration.alloc().init()
        cfg.setWidth_(w_px)
        cfg.setHeight_(h_px)
        cfg.setShowsCursor_(False)
        box: dict = {}
        SCK.SCScreenshotManager.captureImageWithFilter_configuration_completionHandler_(
            filt, cfg, lambda img, err: box.__setitem__("i", img))
        if not self._spin(box, "i", timeout):
            self.broken = True  # stalled: another process is capturing, or the API misbehaves
            return None
        if box["i"] is None:
            self.filters.pop(wid, None)  # the window may have changed; look it up next time
        return box["i"]


_sck = _SCK()


_cg_broken = False  # set once the legacy call hangs in this process; then use screencapture


def _cgimage(wid: int, fast: bool = False, timeout: float = 1.5):
    """The legacy window capture (12-25 ms when it works). On macOS 26.5 it has been seen to
    hang in freshly started processes while working in long-lived ones, so it runs with a
    timeout and the caller falls back to screencapture."""
    global _cg_broken
    if _cg_broken:
        return None
    import threading

    import Quartz

    res = Quartz.kCGWindowImageNominalResolution if fast else Quartz.kCGWindowImageBestResolution
    opts = Quartz.kCGWindowImageBoundsIgnoreFraming | res
    box: list = [None]

    def call():
        for _ in range(3):  # the first call in a new process occasionally returns nothing
            box[0] = Quartz.CGWindowListCreateImage(Quartz.CGRectNull, Quartz.kCGWindowListOptionIncludingWindow, wid, opts)
            if box[0] is not None:
                return
            time.sleep(0.05)

    th = threading.Thread(target=call, daemon=True)
    th.start()
    th.join(timeout)
    if th.is_alive():
        _cg_broken = True
        return None
    return box[0]


def _screencapture(wid: int) -> Image.Image:
    """Fallback: the system screencapture tool, window only (-l), no shadow (-o), silent (-x)."""
    import subprocess
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        path = f"{tmp}/w.png"
        done = subprocess.run(["screencapture", "-x", "-o", "-l", str(wid), path], capture_output=True, timeout=10)
        if done.returncode != 0:
            raise CaptureFailed("No image from the window server or screencapture (Screen Recording permission, or the window is gone).")
        img = Image.open(path)
        img.load()
        return img.convert("RGB")


def _to_pil(cg) -> Image.Image:
    import Quartz

    w, h = Quartz.CGImageGetWidth(cg), Quartz.CGImageGetHeight(cg)
    bpr = Quartz.CGImageGetBytesPerRow(cg)
    data = Quartz.CGDataProviderCopyData(Quartz.CGImageGetDataProvider(cg))
    # Window images are BGRA (premultiplied; the game is opaque). PIL's raw decoder swaps the
    # channels in C; ScreenCaptureKit pads the buffer, so only h rows of bpr bytes are read.
    return Image.frombuffer("RGB", (w, h), bytes(data)[: h * bpr], "raw", "BGRX", bpr, 1)


def grab(game: Game, fast: bool = False) -> Frame:
    """Capture the game's content area. Geometry is re-read so the crop matches this instant.
    `fast` skips the Retina-resolution image (for probes that only need 1 px per point)."""
    own_capture()
    g = refresh(game)
    # Ask ScreenCaptureKit for the game area at the engine's own scale (2x the 1440x900 game-point
    # frame, or 1x for probes), whatever the window's real size: perception then costs the same
    # windowed or fullscreen (a native fullscreen capture is 3600x2260 and took 400 ms).
    # The legacy call is fastest here (18-25 ms; ScreenCaptureKit 40-110 ms); its one failure, two
    # processes capturing at once, is ruled out by the capture lock. ScreenCaptureKit is kept as
    # the next path, ready for when Apple removes the legacy call.
    cg = _cgimage(g.wid, fast)
    source = "cg"
    if cg is None:
        k_want = (2.0 if not fast else 1.0) * g.size[0] / g.content.w
        cg = _sck.image(g.wid, round(g.window.w * k_want), round(g.window.h * k_want))
        source = "sck"
    full = _to_pil(cg) if cg is not None else _screencapture(g.wid)
    if cg is None:
        source = "screencapture"
    k = full.width / g.window.w  # pixels per point for this capture
    top = round(g.title_bar * k)
    hires = full.crop((0, top, full.width, top + round(g.content.h * k)))
    image = hires if hires.size == g.size else hires.resize(g.size, Image.BILINEAR)
    return Frame(g, image, hires, source=source)

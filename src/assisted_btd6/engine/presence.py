"""Is a person using the mouse or keyboard? The engine yields to them.

Two signals:
- `idle_seconds()`: the HID system's idle time. Any real cursor motion resets it, including the
  engine's own moves, so on its own it only says "someone touched input recently".
- `Watcher`: a listen-only event tap on the session. Events a person makes with a real device
  carry no source pid (field 41 == 0); the engine's events carry its pid and MARKER (measured
  2026-11-03 on macOS 26.5). This is the signal the gate trusts.
"""

from __future__ import annotations

import ctypes
import ctypes.util
import os
import threading
import time

_iokit = None
_cf = None


def _libs():
    global _iokit, _cf
    if _iokit is None:
        _iokit = ctypes.cdll.LoadLibrary(ctypes.util.find_library("IOKit"))
        _cf = ctypes.cdll.LoadLibrary(ctypes.util.find_library("CoreFoundation"))
        _iokit.IOServiceMatching.restype = ctypes.c_void_p
        _iokit.IOServiceMatching.argtypes = [ctypes.c_char_p]
        _iokit.IOServiceGetMatchingService.restype = ctypes.c_uint
        _iokit.IOServiceGetMatchingService.argtypes = [ctypes.c_uint, ctypes.c_void_p]
        _iokit.IORegistryEntryCreateCFProperty.restype = ctypes.c_void_p
        _iokit.IORegistryEntryCreateCFProperty.argtypes = [ctypes.c_uint, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_uint]
        _iokit.IOObjectRelease.argtypes = [ctypes.c_uint]
        _cf.CFStringCreateWithCString.restype = ctypes.c_void_p
        _cf.CFStringCreateWithCString.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_uint]
        _cf.CFNumberGetValue.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p]
        _cf.CFRelease.argtypes = [ctypes.c_void_p]
    return _iokit, _cf


def idle_seconds() -> float:
    """Seconds since anything (a person or a posted event that moved the cursor) used input."""
    iokit, cf = _libs()
    service = iokit.IOServiceGetMatchingService(0, iokit.IOServiceMatching(b"IOHIDSystem"))
    if not service:
        return 0.0
    key = cf.CFStringCreateWithCString(None, b"HIDIdleTime", 0x08000100)
    prop = iokit.IORegistryEntryCreateCFProperty(service, key, None, 0)
    iokit.IOObjectRelease(service)
    cf.CFRelease(key)
    if not prop:
        return 0.0
    value = ctypes.c_int64(0)
    cf.CFNumberGetValue(prop, 4, ctypes.byref(value))  # kCFNumberSInt64Type
    cf.CFRelease(prop)
    return value.value / 1e9


STATE = __import__("pathlib").Path(__file__).resolve().parents[3] / ".btd6-engine" / "presence.json"


def save_state(last_engine_wall: float) -> None:
    import json

    STATE.parent.mkdir(exist_ok=True)
    STATE.write_text(json.dumps({"last_engine": last_engine_wall}))


def _last_engine() -> float | None:
    import json

    try:
        return float(json.loads(STATE.read_text())["last_engine"])
    except Exception:
        return None


def initial_person_idle() -> float:
    """Best guess, before the tap has seen anything, of how long ago a person used input. The
    HID idle timer counts the engine's own cursor moves too, so if the last HID activity lines
    up with the engine's last recorded event, it was the engine."""
    idle = idle_seconds()
    last = _last_engine()
    if last is not None:
        since_engine = time.time() - last
        if since_engine <= idle + 0.5:
            return 3600.0  # the most recent input was the engine's own
    return idle


def _preload_quartz() -> None:
    """Resolve every Quartz name the tap threads use, once, in the calling thread. pyobjc's lazy
    loader is not thread safe: two threads resolving the same name at once raised KeyError and
    killed a tap thread (seen 2026-11-03)."""
    import Quartz as Q

    for name in ("CGEventGetIntegerValueField", "kCGEventSourceUnixProcessID", "kCGEventSourceUserData",
                 "CGEventTapEnable", "kCGEventTapDisabledByTimeout", "kCGEventTapDisabledByUserInput",
                 "CGEventTapCreate", "kCGSessionEventTap", "kCGTailAppendEventTap", "kCGHeadInsertEventTap",
                 "kCGEventTapOptionListenOnly", "kCGEventTapOptionDefault", "CGEventMaskBit",
                 "CFMachPortCreateRunLoopSource", "CFRunLoopAddSource", "CFRunLoopGetCurrent",
                 "kCFRunLoopDefaultMode", "CFRunLoopRunInMode", "kCGEventMouseMoved", "kCGEventLeftMouseDown",
                 "kCGEventLeftMouseUp", "kCGEventLeftMouseDragged", "kCGEventRightMouseDown",
                 "kCGEventRightMouseUp", "kCGEventScrollWheel", "kCGEventKeyDown", "kCGEventKeyUp",
                 "kCGEventFlagsChanged", "kCGEventOtherMouseDown"):
        getattr(Q, name)
    from AppKit import NSWorkspace  # noqa: F401  (the key guard asks it from its thread)


class Watcher:
    """Watches every input event in the session and remembers when a person last made one."""

    def __init__(self, marker: int):
        _preload_quartz()
        self.marker = marker
        self._own = os.getpid()
        self.last_person = time.monotonic() - initial_person_idle()
        self.person_events = 0
        self.last_seen: tuple[int, int] | None = None  # (event type, source pid) of the last person event
        self._alive = False
        self._tap = None
        self._ready = threading.Event()
        self._thread = threading.Thread(target=self._run, daemon=True, name="presence-tap")
        self._thread.start()
        self._ready.wait(2.0)

    @property
    def alive(self) -> bool:
        """True only while the tap thread really runs; if it died the gate falls back to the
        HID idle timer, which errs toward waiting."""
        return self._alive and self._thread.is_alive()

    def _run(self) -> None:
        import Quartz as Q

        kinds = [
            Q.kCGEventMouseMoved, Q.kCGEventLeftMouseDown, Q.kCGEventLeftMouseUp, Q.kCGEventLeftMouseDragged,
            Q.kCGEventRightMouseDown, Q.kCGEventRightMouseUp, Q.kCGEventScrollWheel, Q.kCGEventKeyDown,
            Q.kCGEventKeyUp, Q.kCGEventFlagsChanged, Q.kCGEventOtherMouseDown,
        ]
        mask = 0
        for k in kinds:
            mask |= Q.CGEventMaskBit(k)

        def cb(proxy, etype, event, refcon):
            if etype in (Q.kCGEventTapDisabledByTimeout, Q.kCGEventTapDisabledByUserInput):
                Q.CGEventTapEnable(self._tap, True)
                return event
            try:
                pid = Q.CGEventGetIntegerValueField(event, Q.kCGEventSourceUnixProcessID)
                data = Q.CGEventGetIntegerValueField(event, Q.kCGEventSourceUserData)
            except Exception:
                pid, data = 0, 0  # unreadable: treat it as a person's, which errs toward waiting
            if data != self.marker and pid != self._own:
                # pid 0 is a real device; any other pid is another program driving the input
                # (for example the computer-use tool). Either way the engine stands back.
                self.last_person = time.monotonic()
                self.person_events += 1
                self.last_seen = (int(etype), int(pid))
            return event

        self._cb = cb  # keep a reference for the C callback
        self._tap = Q.CGEventTapCreate(Q.kCGSessionEventTap, Q.kCGTailAppendEventTap, Q.kCGEventTapOptionListenOnly, mask, cb, None)
        if self._tap is None:
            self._ready.set()
            return
        src = Q.CFMachPortCreateRunLoopSource(None, self._tap, 0)
        Q.CFRunLoopAddSource(Q.CFRunLoopGetCurrent(), src, Q.kCFRunLoopDefaultMode)
        Q.CGEventTapEnable(self._tap, True)
        self._alive = True
        self._ready.set()
        while True:
            Q.CFRunLoopRunInMode(Q.kCFRunLoopDefaultMode, 0.25, False)

    def person_idle(self) -> float:
        return time.monotonic() - self.last_person


class KeyGuard:
    """After the engine brings the game forward on its own, a person's key presses would land in
    the game (Jack typing in chat: Return confirms prompts, Backspace sells, Shift+number fires
    Powers). While armed, this active tap drops keyboard events that did not come from the engine
    whenever the game is frontmost, and hands the focus back to the app the person was using.
    It disarms when the person clicks inside the game (they chose to play) or is disarmed by the
    engine. It never records which keys were pressed."""

    def __init__(self, marker: int, game_pid_fn):
        _preload_quartz()
        self.marker = marker
        self.game_pid_fn = game_pid_fn  # returns the current game pid
        self._own = os.getpid()
        self.armed = False
        self.give_back_to: str | None = None  # bundle id of the app to return focus to
        self.dropped = 0
        self.alive = False
        self._front_pid: int | None = None
        self._front_checked = 0.0
        self._handing_back = False
        self._ready = threading.Event()
        threading.Thread(target=self._run, daemon=True, name="key-guard").start()
        self._ready.wait(2.0)

    def arm(self, give_back_to: str | None) -> None:
        self.give_back_to = give_back_to
        self.armed = True

    def disarm(self) -> None:
        self.armed = False

    def _front(self) -> int | None:
        now = time.monotonic()
        if now - self._front_checked > 0.1:
            from AppKit import NSWorkspace

            app = NSWorkspace.sharedWorkspace().frontmostApplication()
            self._front_pid = int(app.processIdentifier()) if app is not None else None
            self._front_checked = now
        return self._front_pid

    def _hand_back(self) -> None:
        if self._handing_back or not self.give_back_to:
            return
        self._handing_back = True

        def go():
            import subprocess

            try:
                subprocess.run(["open", "-b", self.give_back_to], capture_output=True, timeout=5)
            finally:
                self._handing_back = False

        threading.Thread(target=go, daemon=True).start()

    def _run(self) -> None:
        import Quartz as Q

        mask = 0
        for k in (Q.kCGEventKeyDown, Q.kCGEventKeyUp, Q.kCGEventFlagsChanged, Q.kCGEventLeftMouseDown):
            mask |= Q.CGEventMaskBit(k)

        def cb(proxy, etype, event, refcon):
            if etype in (Q.kCGEventTapDisabledByTimeout, Q.kCGEventTapDisabledByUserInput):
                Q.CGEventTapEnable(self._tap, True)
                return event
            if not self.armed:
                return event
            try:
                pid = Q.CGEventGetIntegerValueField(event, Q.kCGEventSourceUnixProcessID)
                data = Q.CGEventGetIntegerValueField(event, Q.kCGEventSourceUserData)
            except Exception:
                return event  # never swallow input because of an internal error
            if data == self.marker or pid == self._own:
                return event  # the engine's own input
            if self._front() != self.game_pid_fn():
                return event  # keys are not going to the game
            if etype == Q.kCGEventLeftMouseDown:
                self.armed = False  # the person clicked into the game: they are playing now
                return event
            if etype == Q.kCGEventFlagsChanged:
                return event  # modifier state must stay consistent; Powers need a digit too
            self.dropped += 1
            if etype == Q.kCGEventKeyDown:
                self._hand_back()
            return None

        self._cb = cb
        self._tap = Q.CGEventTapCreate(Q.kCGSessionEventTap, Q.kCGHeadInsertEventTap, Q.kCGEventTapOptionDefault, mask, cb, None)
        if self._tap is None:
            self._ready.set()
            return
        src = Q.CFMachPortCreateRunLoopSource(None, self._tap, 0)
        Q.CFRunLoopAddSource(Q.CFRunLoopGetCurrent(), src, Q.kCFRunLoopDefaultMode)
        Q.CGEventTapEnable(self._tap, True)
        self.alive = True
        self._ready.set()
        while True:
            Q.CFRunLoopRunInMode(Q.kCFRunLoopDefaultMode, 0.25, False)

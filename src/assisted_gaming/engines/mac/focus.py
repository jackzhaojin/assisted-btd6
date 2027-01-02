"""Bringing the game to the front, and proving it.

On macOS 14 and later an app cannot force itself or another app to the front from the
background; activation is a request. So activation is an action with a check, not an
assumption. Methods are tried in order of how little they disturb a person, and only while
nobody is using the input.
"""

from __future__ import annotations

import subprocess
import time

from . import geometry
from ..contract import Blocked
from .gate import Gate
from ...pause import pause

ACTIVATE_QUIET = 5.0  # seconds with no human input before the engine may take the focus


def _wait_front(gate: Gate, pid: int, timeout: float) -> bool:
    end = time.monotonic() + timeout
    while time.monotonic() < end:
        if gate.frontmost_pid() == pid:
            return True
        pause(0.05)
    return gate.frontmost_pid() == pid


def frontmost_bundle() -> str | None:
    from AppKit import NSWorkspace

    app = NSWorkspace.sharedWorkspace().frontmostApplication()
    return str(app.bundleIdentifier()) if app is not None and app.bundleIdentifier() else None


def ensure_front(game: geometry.Game, gate: Gate | None = None, hands=None, allow_click: bool = True, guard=None) -> str:
    """Make the game frontmost. Returns the method that worked; raises Blocked if none did.
    When the engine takes the focus itself, `guard` (a KeyGuard) is armed so a person's typing
    meant for the app they were in cannot land in the game."""
    gate = gate or Gate()
    game = geometry.find_game(game.app)
    if gate.frontmost_pid() == game.pid:
        return "already"
    previous = frontmost_bundle()
    if guard is not None and guard.alive:
        guard.arm(previous)
    # Taking focus is the riskiest step: if Jack is typing in chat, his next keys would go into
    # the game (Return confirms popups, Backspace sells). So it needs a longer quiet spell.
    if gate.person_idle() < ACTIVATE_QUIET:
        raise Blocked(f"A person used the computer in the last {ACTIVATE_QUIET:.0f}s; not taking the focus from them.", "person")
    # LaunchServices open: the same path as clicking the app in the Dock.
    subprocess.run(["open", "-b", game.app.bundle], capture_output=True, timeout=5)
    if _wait_front(gate, game.pid, 1.5):
        return "open"
    subprocess.run(["osascript", "-e", f'tell application id "{game.app.bundle}" to activate'], capture_output=True, timeout=5)
    if _wait_front(gate, game.pid, 1.5):
        return "osascript"
    if allow_click and hands is not None:
        # A click on the window's title bar activates it the way a person would.
        game = geometry.refresh(game)
        x, y = game.window.x + game.window.w / 2, game.window.y + game.title_bar / 2
        top = geometry.window_at(x, y)
        if top is not None and int(top.get("kCGWindowNumber", -1)) == game.wid and gate.person_idle() >= ACTIVATE_QUIET:
            hands.path(x, y)
            pause(0.05)
            hands.down(x, y)
            pause(0.05)
            hands.up(x, y)
            if _wait_front(gate, game.pid, 1.5):
                return "title_click"
    raise Blocked("Could not bring the game to the front. Click the game window once, or switch to it.", "focus")

"""What an engine has to know about Bloons TD 6, and how to open one for it."""

from __future__ import annotations

from assisted_gaming.engines import Engine, Frame, Surface

from . import perceive

SIZE = (1440, 900)  # every place in our notes is a pixel of this picture, whatever size the window has


def costly(frame: Frame, x: float, y: float) -> str | None:
    """The word on screen that makes a press at this spot a purchase, a competition or a spent Power, or None. The engine asks
    before every press. The undimmed green UPGRADES button shows only in a running game, where the actions look for such words
    themselves before they begin; reading the whole screen again would cost 84 ms a press. (Checked 2027-01-02: the button is on
    1,862 of 1,863 pictures of running games and on none of 98 menu, defeat and victory screens.)"""
    return None if perceive.upgrades_button(frame) else perceive.refused_at(frame, x, y)


def app():
    from assisted_gaming.engines.mac.geometry import MacApp

    return MacApp("com.ninjakiwi.bloonstd6plus", "BloonsTD6+", SIZE)


def surface() -> Surface:
    return Surface(
        name="Bloons TD 6", size=SIZE,
        # Shift is never set (Shift+number fires Powers, which cost account currency).
        keys=frozenset("qwertyuzxcvbnmasdfghjkli1234567890,./") | {"tab", "backspace", "esc", "pageup", "pagedown"},
        deliberate=frozenset({"space"}),  # starts a round or changes its speed
        forbidden=costly, app=app())


def open_engine() -> Engine:
    """The engine this game is played with on this machine."""
    from assisted_gaming.engines.mac.core import open_window

    return open_window(surface())

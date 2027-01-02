"""Mouse and keyboard. pyautogui's fail-safe is on: fling the mouse into a screen corner to stop."""

from __future__ import annotations

from collections.abc import Callable
from typing import Protocol


class Controls(Protocol):
    def click(self, x: float, y: float) -> None: ...
    def move(self, x: float, y: float) -> None: ...
    def key(self, name: str) -> None: ...


class PyAutoGuiControls:
    def __init__(self, ensure_focus: Callable[[], None], pause: float = 0.05):
        import pyautogui

        pyautogui.FAILSAFE = True
        pyautogui.PAUSE = pause
        self._g = pyautogui
        self._ensure_focus = ensure_focus

    def click(self, x: float, y: float) -> None:
        self._ensure_focus()
        self._g.moveTo(x, y, duration=0.08)
        self._ensure_focus()
        self._g.click()

    def move(self, x: float, y: float) -> None:
        self._ensure_focus()
        self._g.moveTo(x, y, duration=0.05)

    def key(self, name: str) -> None:
        self._ensure_focus()
        self._g.press(name)


class RecordingControls:
    """Remembers what it was asked to do instead of doing it. For tests and --dry-run."""

    def __init__(self) -> None:
        self.log: list[tuple] = []

    def click(self, x: float, y: float) -> None:
        self.log.append(("click", round(x, 1), round(y, 1)))

    def move(self, x: float, y: float) -> None:
        self.log.append(("move", round(x, 1), round(y, 1)))

    def key(self, name: str) -> None:
        self.log.append(("key", name))

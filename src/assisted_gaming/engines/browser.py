"""A game on a web page, in a browser of its own. Its mouse and keys go to the page and not to the desktop, so a person can use
the computer meanwhile. `surface.app` is the address. Needs the extra `browser` (Playwright) and Google Chrome or its Chromium.

The browser starts with an empty profile: none of the person's logins, cookies or history are in it."""

from __future__ import annotations

import io
import time
from typing import Any

from .contract import Blocked, Engine, Frame, Surface, build

NAMES = {"esc": "Escape", "space": " ", "return": "Enter", "tab": "Tab", "backspace": "Backspace", "left": "ArrowLeft", "right": "ArrowRight",
         "up": "ArrowUp", "down": "ArrowDown", "pageup": "PageUp", "pagedown": "PageDown"}


class Page:
    """One page. Eyes and hands of one engine share it."""

    def __init__(self, url: str, size: tuple[int, int], show: bool = False):
        from playwright.sync_api import Error, sync_playwright

        self.target = f"page:{url}"
        self._play = sync_playwright().start()
        try:
            self._browser = self._play.chromium.launch(channel="chrome", headless=not show)
        except Error:
            self._browser = self._play.chromium.launch(headless=not show)
        self.size = size
        self.page = self._browser.new_page(viewport={"width": size[0], "height": size[1]}, device_scale_factor=1)
        self.page.goto(url)

    def close(self) -> None:
        self._browser.close()
        self._play.stop()


class PageEyes:
    def __init__(self, page: Page):
        self.at, self.target = page, page.target

    def look(self, fast: bool = False) -> Frame:
        from PIL import Image

        picture = Image.open(io.BytesIO(self.at.page.screenshot(type="png"))).convert("RGB")
        return Frame(self.at.page.url, picture, picture, source="browser")


class PageHands:
    def __init__(self, page: Page):
        self.at, self.target = page, page.target

    def _here(self, planned: Any) -> None:
        if planned is not None and planned != self.at.page.url:
            raise Blocked("The page is another one than at the last look. Look again before acting.", "moved")

    def hover(self, x: float, y: float, planned: Any = None) -> None:
        self._here(planned)
        self.at.page.mouse.move(x, y)

    def nudge(self, x: float, y: float) -> None:
        self.at.page.mouse.move(x, y)

    def tap(self, x: float, y: float, times: int = 1, gap: float = 0.1, planned: Any = None) -> None:
        for i in range(times):
            self._here(planned)
            if i:
                self.rest(gap)
            self.at.page.mouse.click(x, y)

    def drag(self, start: tuple[float, float], end: tuple[float, float], planned: Any = None) -> None:
        self._here(planned)
        mouse = self.at.page.mouse
        mouse.move(*start)
        mouse.down()
        try:
            mouse.move(*end, steps=12)
        finally:
            mouse.up()

    def scroll(self, x: float, y: float, notches: int, planned: Any = None) -> None:
        self.hover(x, y, planned)
        self.at.page.mouse.wheel(0, -40 * notches)

    def key(self, name: str, planned: Any = None) -> None:
        self._here(planned)
        self.at.page.keyboard.press(NAMES.get(name, name))

    def front(self) -> str:
        return "already"  # the page has its own mouse and keys; no window has to be in front

    def rest(self, seconds: float) -> None:
        time.sleep(seconds)

    def health(self) -> str | None:
        return "The page is closed." if self.at.page.is_closed() else None

    def close(self) -> None:
        self.at.close()


def open_page(surface: Surface, show: bool = False) -> Engine:
    page = Page(surface.app, surface.size, show)
    return build(surface, PageEyes(page), PageHands(page))

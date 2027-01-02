"""The agent's body in the game. Every action is checked with a before/after look, the way a
player glances to see whether the monkey actually landed."""

from __future__ import annotations

import time
from collections import deque
from dataclasses import dataclass, field
from pathlib import Path

from PIL import Image

from . import screen as screen_mod
from assisted_gaming import pictures as vision
from ..config import Settings
from .controls import Controls
from .grid import Grid
from .models import Action

# Keys the agent may press directly (dismissing popups, abilities). Space is left out on
# purpose: rounds start only when the harness decides the agent is ready.
FREE_KEYS = {"esc", "enter", "tab", "1", "2", "3", "4", "5", "6", "7", "8", "9", "0"}


@dataclass
class ActionResult:
    ok: bool
    note: str
    action: Action
    view: Image.Image | None = None


@dataclass
class RoundWatch:
    started: bool
    ended: bool
    seconds: float
    how: str  # idle | still | timeout | not_started
    frames: list[Image.Image] = field(default_factory=list)


class Btd6:
    def __init__(self, settings: Settings, screen, controls: Controls, window: screen_mod.GameWindow | None = None):
        self.s = settings
        self.screen = screen
        self.controls = controls
        self.window = window
        rect = screen.rect
        self.aspect = rect.width / rect.height
        self.grid = Grid.for_size(rect.width, rect.height, settings.game.grid_rows)
        self.idle_template: Image.Image | None = None
        tpl = settings.game.idle_template
        if tpl and (settings.root / tpl).exists():
            self.idle_template = Image.open(settings.root / tpl).convert("RGB")
        self.last_frame: Image.Image | None = None

    # -- eyes ---------------------------------------------------------------

    def frame(self) -> Image.Image:
        self.last_frame = self.screen.grab()
        return self.last_frame

    def view(self, img: Image.Image | None = None, grid: bool = True) -> Image.Image:
        small = vision.shrink(img or self.frame(), self.s.agent.view_width)
        return self.grid.overlay(small) if grid else small

    def zoom(self, cell: str, radius_cells: int = 3) -> Image.Image:
        """A closer look around a cell, with the grid, for picking an exact spot."""
        img = self.frame()
        col, row = self.grid.parse(cell)
        c0, c1 = max(0, col - radius_cells), min(self.grid.cols, col + radius_cells + 1)
        r0, r1 = max(0, row - radius_cells), min(self.grid.rows, row + radius_cells + 1)
        sub = Grid(cols=c1 - c0, rows=r1 - r0)
        region = (c0 / self.grid.cols, r0 / self.grid.rows, c1 / self.grid.cols, r1 / self.grid.rows)
        piece = vision.crop(img, region)
        piece = piece.resize((piece.width * 2, piece.height * 2), Image.LANCZOS) if piece.width < 600 else piece
        # Relabel with the real cell names so the agent can read them straight off.
        labeled = _offset_overlay(sub, piece, c0, r0)
        return labeled

    def is_idle(self, img: Image.Image | None = None) -> bool | None:
        """Is the play button showing (between rounds)? None when not calibrated."""
        if self.idle_template is None:
            return None
        btn = vision.crop(img or self.frame(), self.s.game.play_button)
        return vision.difference(btn, self.idle_template) < self.s.game.idle_threshold

    # -- hands --------------------------------------------------------------

    def focus(self) -> None:
        # Fake controls do not operate a desktop; real controls verify focus before input.
        if self.window is not None:
            screen_mod.focus(self.window)

    def _pt(self, x: float, y: float) -> tuple[float, float]:
        return self.screen.rect.point(x, y)

    def _pause(self, k: float = 1.0) -> None:
        time.sleep(self.s.game.action_delay * k)

    def _rest_point(self, near: tuple[float, float] | None = None) -> tuple[float, float]:
        nx, ny = self.s.game.neutral_point
        if near and abs(near[0] - nx) < 0.12 and abs(near[1] - ny) < 0.15:
            return 1 - nx, ny
        return nx, ny

    def _rest(self, near: tuple[float, float] | None = None) -> tuple[float, float]:
        p = self._rest_point(near)
        self.controls.move(*self._pt(*p))
        return p

    def place(self, tower: str, cell: str, dx: float = 0.0, dy: float = 0.0) -> ActionResult:
        action = Action("place", cell=cell, tower=tower, dx=dx, dy=dy)
        key = self.s.keys.towers.get(tower)
        if not key:
            return ActionResult(False, f"No hotkey for '{tower}'. Known: {', '.join(sorted(self.s.keys.towers))}", action)
        x, y = self.grid.center(cell, dx, dy)
        before = self.frame()
        self.focus()
        self.controls.key(key)
        self._pause()
        self.controls.click(*self._pt(x, y))
        self._pause(1.5)
        rest = self._rest((x, y))
        self._pause(1.5)
        after = self.frame()
        thr = self.s.game.change_threshold
        landed = vision.region_change(before, after, vision.around(x, y, 0.02, self.aspect)) > thr
        holding = vision.region_change(before, after, vision.around(*rest, 0.025, self.aspect)) > thr
        if holding:
            # The tower followed the cursor, so the game refused the spot. Drop it.
            self.controls.key(self.s.keys.cancel)
            self._pause()
            return ActionResult(False, f"The game would not take a {tower} at {cell} (on the track, blocked, or wrong terrain). Let go of it.", action, self.view())
        if not landed:
            return ActionResult(False, f"Nothing appeared at {cell}. Likely not enough cash, or the {tower} hotkey '{key}' is wrong.", action, self.view(after))
        return ActionResult(True, f"Placed {tower} at {cell}.", action, self.view(after))

    def _select(self, cell: str) -> tuple[bool, Image.Image, tuple[float, float]]:
        x, y = self.grid.center(cell)
        before = self.frame()
        self.focus()
        self.controls.click(*self._pt(x, y))
        self._pause(2)
        opened = self.frame()
        change = max(
            vision.region_change(before, opened, self.s.game.left_panel),
            vision.region_change(before, opened, self.s.game.right_panel),
        )
        return change > self.s.game.change_threshold, opened, (x, y)

    def upgrade(self, cell: str, path: int, times: int = 1) -> ActionResult:
        action = Action("upgrade", cell=cell, path=path, times=times)
        if path not in (1, 2, 3):
            return ActionResult(False, "Path must be 1 (top), 2 (middle) or 3 (bottom).", action)
        selected, opened, at = self._select(cell)
        if not selected:
            self._rest(at)
            return ActionResult(False, f"No upgrade panel opened, so there is probably no tower at {cell}.", action, self.view(opened))
        for _ in range(times):
            self.controls.key(self.s.keys.upgrade[path - 1])
            self._pause(1.5)
        after = self.frame()
        bought = max(
            vision.changed_fraction(opened, after, self.s.game.left_panel),
            vision.changed_fraction(opened, after, self.s.game.right_panel),
        ) > 0.008
        view = self.view(after)
        self.controls.key(self.s.keys.cancel)
        self._pause()
        self._rest(at)
        if not bought:
            return ActionResult(False, f"The panel did not change, so the path {path} upgrade on {cell} was not bought (cash, or path locked).", action, view)
        return ActionResult(True, f"Upgraded {cell} path {path} x{times}. Check the panel in this view.", action, view)

    def sell(self, cell: str) -> ActionResult:
        action = Action("sell", cell=cell)
        selected, opened, at = self._select(cell)
        if not selected:
            self._rest(at)
            return ActionResult(False, f"No tower selected at {cell}.", action, self.view(opened))
        self.controls.key(self.s.keys.sell)
        self._pause(2)
        self._rest(at)
        return ActionResult(True, f"Sold the tower at {cell}.", action, self.view())

    def target(self, cell: str, times: int = 1) -> ActionResult:
        action = Action("target", cell=cell, times=times)
        selected, opened, at = self._select(cell)
        if not selected:
            self._rest(at)
            return ActionResult(False, f"No tower selected at {cell}.", action, self.view(opened))
        for _ in range(times):
            self.controls.key(self.s.keys.targeting)
            self._pause()
        view = self.view()
        self.controls.key(self.s.keys.cancel)
        self._pause()
        self._rest(at)
        return ActionResult(True, f"Cycled targeting on {cell} {times}x. Read the targeting label in this view.", action, view)

    def click(self, cell: str, dx: float = 0.0, dy: float = 0.0) -> ActionResult:
        action = Action("click", cell=cell, dx=dx, dy=dy)
        x, y = self.grid.center(cell, dx, dy)
        self.focus()
        self.controls.click(*self._pt(x, y))
        self._pause(3)
        self._rest((x, y))
        return ActionResult(True, f"Clicked {cell}.", action, self.view())

    def sweep(self, cells: list[str]) -> ActionResult:
        """Pass the cursor over cells. Supply Drop crates and farm bananas are collected by
        moving the mouse over them, and they vanish if left too long."""
        action = Action("sweep", cell=",".join(cells))
        points = [self.grid.center(c) for c in cells]
        self.focus()
        for p in points:
            self.controls.move(*self._pt(*p))
            self._pause()
        self._rest(points[-1] if points else None)
        return ActionResult(True, f"Moved the cursor over {', '.join(cells)}.", action, self.view())

    def press(self, key: str) -> ActionResult:
        action = Action("key", key=key)
        if key not in FREE_KEYS:
            return ActionResult(False, f"'{key}' is not allowed. Allowed: {', '.join(sorted(FREE_KEYS))}", action)
        self.focus()
        self.controls.key(key)
        self._pause(3)
        return ActionResult(True, f"Pressed {key}.", action, self.view())

    def replay(self, action: Action) -> ActionResult:
        if action.op == "place":
            return self.place(action.tower or "", action.cell or "", action.dx, action.dy)
        if action.op == "upgrade":
            return self.upgrade(action.cell or "", action.path or 0, action.times)
        if action.op == "sell":
            return self.sell(action.cell or "")
        if action.op == "target":
            return self.target(action.cell or "", action.times)
        if action.op == "click":
            return self.click(action.cell or "", action.dx, action.dy)
        if action.op == "sweep":
            return self.sweep((action.cell or "").split(","))
        return self.press(action.key or "")

    # -- rounds -------------------------------------------------------------

    def start_round(self) -> None:
        self.focus()
        self.controls.key(self.s.keys.play)

    def wait_round(self) -> RoundWatch:
        """Block until the round is over, keeping the last few mid-round frames."""
        t = self.s.timing
        start = time.monotonic()
        if self.idle_template is not None:
            while self.is_idle(self.frame()):
                if time.monotonic() - start > t.start_timeout:
                    return RoundWatch(False, False, time.monotonic() - start, "not_started")
                time.sleep(t.poll_seconds)
        else:
            time.sleep(2.0)
        began = time.monotonic()
        frames: deque[Image.Image] = deque(maxlen=max(1, t.mid_round_shots))
        next_keep = began + t.mid_round_every
        prev: Image.Image | None = None
        still_since: float | None = None
        while True:
            time.sleep(t.poll_seconds)
            img = self.frame()
            now = time.monotonic()
            if now >= next_keep:
                frames.append(img)
                next_keep = now + t.mid_round_every
            idle = self.is_idle(img)
            if idle:
                return RoundWatch(True, True, now - began, "idle", list(frames))
            moving = prev is None or vision.difference(prev, img) > 1.5
            still_since = None if moving else (still_since or now)
            if still_since and now - still_since >= t.stall_seconds:
                # Nothing moving: the round ended (uncalibrated) or a dialog is up.
                return RoundWatch(True, True, now - began, "still", list(frames))
            if now - began > t.round_timeout:
                return RoundWatch(True, False, now - began, "timeout", list(frames))
            prev = img


def _offset_overlay(sub: Grid, img: Image.Image, c0: int, r0: int) -> Image.Image:
    from PIL import ImageDraw

    from .grid import ROWS, _font

    base = img.convert("RGBA")
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    cw, ch = base.width / sub.cols, base.height / sub.rows
    font = _font(max(10, int(min(cw, ch) * 0.22)))
    for c in range(sub.cols):
        for r in range(sub.rows):
            x, y = c * cw, r * ch
            draw.rectangle([x, y, x + cw, y + ch], outline=(255, 255, 255, 70))
            text = f"{ROWS[r0 + r]}{c0 + c + 1}"
            box = draw.textbbox((x + 3, y + 2), text, font=font)
            draw.rectangle(box, fill=(0, 0, 0, 100))
            draw.text((x + 3, y + 2), text, fill=(255, 255, 255, 210), font=font)
    return Image.alpha_composite(base, layer).convert("RGB")


def save_png(img: Image.Image, path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path)
    return path

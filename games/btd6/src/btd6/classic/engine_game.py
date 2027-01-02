"""The autonomous harness (`btd6 play`) on the engine: the same interface as game.Btd6 (grid
cells, ActionResult), with every input going through the engine's gate and every action
verified by it. The harness, its tools and FakeWorld tests are unchanged; only the body is new.
"""

from __future__ import annotations

import time

from PIL import Image

from assisted_gaming import pictures as vision
from ..config import Settings
from .game import FREE_KEYS, ActionResult, Btd6, RoundWatch
from .grid import Grid
from .models import Action, Hud
from ..control import actions, perceive, placement
from ..control.surface import open_engine
from assisted_gaming.engines import Blocked, Engine


class EngineGame(Btd6):
    def __init__(self, settings: Settings, engine: Engine | None = None):
        # Btd6.__init__ wants a screen and controls; the engine is both, so set up by hand.
        self.s = settings
        self.eng = engine or open_engine()
        w, h = self.eng.surface.size
        self.aspect = w / h
        self.grid = Grid.for_size(w, h, settings.game.grid_rows)
        self.idle_template = None
        self.last_frame: Image.Image | None = None
        self.window = None
        self._frame = None

    # -- eyes ---------------------------------------------------------------

    def frame(self) -> Image.Image:
        self._frame = self.eng.look()
        self.last_frame = self._frame.image
        return self.last_frame

    def is_idle(self, img: Image.Image | None = None) -> bool | None:
        f = self.eng.look()
        if perceive.screen(f) != "ingame":
            return None
        return perceive.play_state(f) == "idle"

    # -- hands --------------------------------------------------------------

    def _pt(self, x: float, y: float) -> tuple[float, float]:
        w, h = self.eng.surface.size
        return x * w, y * h

    def _cell(self, cell: str, dx: float = 0.0, dy: float = 0.0) -> tuple[float, float]:
        return self._pt(*self.grid.center(cell, dx, dy))

    def _result(self, action: Action, res: actions.Result) -> ActionResult:
        view = self.view(self.frame())
        return ActionResult(res.ok, res.note, action, view)

    def _guarded(self, action: Action, fn) -> ActionResult:
        try:
            return self._result(action, fn())
        except Blocked as b:
            return ActionResult(False, f"Blocked: {b.reason}", action, None)

    def focus(self) -> None:
        pass  # the engine's gate checks focus before every event

    def place(self, tower: str, cell: str, dx: float = 0.0, dy: float = 0.0) -> ActionResult:
        action = Action("place", cell=cell, tower=tower, dx=dx, dy=dy)
        x, y = self._cell(cell, dx, dy)
        # Within about one cell of the asked one: the nearest pixel the game accepts.
        w, _ = self.eng.surface.size
        r = max(24.0, w / self.grid.cols)
        return self._guarded(action, lambda: placement.place_near(self.eng, tower, x, y, max_r=r))

    def upgrade(self, cell: str, path: int, times: int = 1) -> ActionResult:
        action = Action("upgrade", cell=cell, path=path, times=times)
        x, y = self._cell(cell)
        return self._guarded(action, lambda: actions.upgrade(self.eng, x, y, path, times))

    def sell(self, cell: str) -> ActionResult:
        action = Action("sell", cell=cell)
        x, y = self._cell(cell)
        return self._guarded(action, lambda: actions.sell(self.eng, x, y))

    def target(self, cell: str, times: int = 1) -> ActionResult:
        action = Action("target", cell=cell, times=times)
        x, y = self._cell(cell)

        def run() -> actions.Result:
            f, p = actions.select(self.eng, x, y)
            if p is None:
                return actions.Result("failed", f"No tower selected at {cell}.")
            for _ in range(times):
                self.eng.key("tab")
                time.sleep(0.2)
            actions._close_panel(self.eng)
            return actions.Result("verified", f"Cycled targeting on {p['name']} {times}x. Read the label in this view.")

        return self._guarded(action, run)

    def click(self, cell: str, dx: float = 0.0, dy: float = 0.0) -> ActionResult:
        action = Action("click", cell=cell, dx=dx, dy=dy)
        x, y = self._cell(cell, dx, dy)

        def run() -> actions.Result:
            f = self.eng.look()
            bad = perceive.forbidden_at(f, x, y) or perceive.danger(f)
            if bad:
                return actions.Result("refused", f"'{bad}' is on screen at or near {cell}; the engine will not click there.")
            self.eng.click(x, y, planned=f.game)
            time.sleep(0.5)
            return actions.Result("verified", f"Clicked {cell}.")

        return self._guarded(action, run)

    def sweep(self, cells: list[str]) -> ActionResult:
        action = Action("sweep", cell=",".join(cells))

        def run() -> actions.Result:
            for c in cells:
                self.eng.hover(*self._cell(c))
                time.sleep(self.s.game.action_delay)
            return actions.Result("verified", f"Moved the cursor over {', '.join(cells)}.")

        return self._guarded(action, run)

    def press(self, key: str) -> ActionResult:
        action = Action("key", key=key)
        if key not in FREE_KEYS or key == "enter":
            return ActionResult(False, f"'{key}' is not allowed. Allowed: {', '.join(sorted(FREE_KEYS - {'enter'}))}", action)

        def run() -> actions.Result:
            f = self.eng.look()
            if key == "esc" and not perceive.red_x(f) and actions.panel(f) is None:
                return actions.Result("refused", "Escape with nothing held or selected opens the pause menu; not pressed.")
            self.eng.key(key, planned=f.game)
            time.sleep(0.5)
            return actions.Result("verified", f"Pressed {key}.")

        return self._guarded(action, run)

    # -- rounds -------------------------------------------------------------

    def start_round(self) -> None:
        f = self.eng.look()
        if perceive.screen(f) == "ingame" and perceive.play_state(f) == "idle":
            self.eng.key("space", planned=f.game, deliberately=True)

    def wait_round(self) -> RoundWatch:
        t = self.s.timing
        start = time.monotonic()
        frames: list[Image.Image] = []
        next_keep = start + t.mid_round_every
        while time.monotonic() - start < t.round_timeout:
            f = self.eng.look(fast=True)
            scr = perceive.screen(f)
            if scr != "ingame":
                f = self.eng.look()  # one misread frame must not end the round
                scr = perceive.screen(f)
            if scr != "ingame":
                return RoundWatch(True, True, time.monotonic() - start, scr, frames[-t.mid_round_shots:])
            if perceive.play_state(f) == "idle":
                return RoundWatch(True, True, time.monotonic() - start, "idle", frames[-t.mid_round_shots:])
            if time.monotonic() >= next_keep:
                frames.append(vision.shrink(f.image, self.s.agent.view_width))
                next_keep = time.monotonic() + t.mid_round_every
            time.sleep(t.poll_seconds)
        return RoundWatch(True, False, time.monotonic() - start, "timeout", frames[-t.mid_round_shots:])


class EngineHudReader:
    """The harness's HUD glance without a model call: the engine's local perception (OCR of the HUD
    strip, the Play button, screen classes). Replaces the per-round Haiku call on the Mac."""

    def __init__(self, game: EngineGame):
        self.game = game

    async def read(self, frame: Image.Image) -> Hud:
        f = self.game._frame if self.game._frame is not None and self.game._frame.image is frame else self.game.eng.look()
        scr = perceive.screen(f)
        if scr == "ingame":
            h = perceive.hud(f)
            state = "between_rounds" if perceive.play_state(f) == "idle" else "playing"
            return Hud(screen=state, round=h.round, max_round=h.rounds, cash=h.cash, lives=h.lives)
        mapped = {"victory": "victory", "defeat": "defeat", "home": "menu", "maps": "menu", "difficulty": "menu",
                  "mode": "menu", "title": "menu"}.get(scr, "popup" if scr in ("confirm", "levelup", "paused") else "unknown")
        return Hud(screen=mapped)

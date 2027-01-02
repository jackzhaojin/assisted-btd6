"""The engine as the live player uses it: a quick sight of the game, and orders carried out one at a
time through the gate. Everything here runs on the main thread."""

from __future__ import annotations

import time
from dataclasses import dataclass

from PIL import Image

from ..control import actions, coop, perceive, placement
from ..control.actions import Result
from assisted_gaming.engines import Blocked, Engine
from ..control.perceive import Hud
from ..control.snug import UNIT, Disc
from ..control.surface import open_engine
from assisted_gaming.pause import pause

YIELD = {"person", "focus", "modifier"}  # blocks that pass once the person is done


@dataclass
class Sight:
    screen: str
    play: str  # idle, normal, fast, unknown
    hud: Hud
    image: Image.Image | None = None
    t: float = 0.0


class EngineHands:
    give_to: str | None = None  # whose send button to press when there are several partners: a part of the name on it; None: all get the same

    def __init__(self, engine: Engine | None = None, patience: float = 90.0):
        self.eng = engine or open_engine()
        self.given: dict[int, int] = {}  # what each partner has got from `pour`, by their row in the panel
        self.patience = patience  # seconds to wait for a person to finish before giving an order up

    def sight(self) -> Sight:
        f = self.eng.look()
        # The green UPGRADES button only shows undimmed in a live game; reading the whole screen's
        # text is needed only when it is gone.
        scr = "ingame" if perceive.upgrades_button(f) else perceive.screen(f)
        if scr == "other" and perceive.insta_reveal(f):
            scr = "reward"  # round 100 gives an Insta Monkey, shown before the victory screen (2026-12-25)
        if scr == "ingame" and perceive.notice(f):
            scr = "notice"
        if scr == "other" and perceive.upgrade_tree(f):
            scr = "upgrades"  # an order for an upgrade that is still locked opens this page (2026-12-29)
        if scr != "ingame":
            return Sight(scr, "unknown", Hud(), f.image, f.t)
        return Sight(scr, perceive.play_state(f), perceive.hud(f), f.image, f.t)

    def shield(self, image: Image.Image) -> int | None:
        """The bonus lives that take the first leaks."""
        return perceive.shield(image)

    cover = 20.0  # seconds to wait for a window on top of the game to go away

    def _through(self, act) -> Result:
        """Carry an action out. When a person is using the computer, wait for them to finish, bring the
        game back to the front and try once more. Any other block is reported, never worked around."""
        began = time.monotonic()
        end = began + self.patience
        while True:
            try:
                return act()
            except Blocked as b:
                # A notification or another system window slides over the game and leaves again by itself; that stopped a co-op
                # game in rounds 77, 79 and 100. Nothing is clicked meanwhile.
                if b.code == "covered" and time.monotonic() < began + self.cover:
                    pause(1.0)
                    continue
                if b.code not in YIELD or time.monotonic() > end:
                    return Result("blocked", b.reason, {"code": b.code})
                pause(1.0)
                try:
                    self.eng.front()
                except Blocked:
                    pass  # still in use; ask again in a second

    def place(self, tower: str, x: float, y: float, others: list[Disc], unit: float = UNIT) -> Result:
        return self._through(lambda: placement.place_snug(self.eng, tower, x, y, others, unit=unit))

    def peek(self, tower: str, x: float, y: float) -> tuple[Result, Image.Image | None]:
        shots: list[Image.Image] = []

        def go() -> Result:
            r, f = placement.peek(self.eng, tower, x, y)
            if f is not None:
                shots.append(f.image)
            return r
        r = self._through(go)
        return r, shots[-1] if shots else None

    def upgrade(self, x: float, y: float, path: int, times: int, top: int = 5) -> Result:
        return self._through(lambda: actions.upgrade(self.eng, x, y, path, times, top))

    def level(self, x: float, y: float, times: int) -> Result:
        return self._through(lambda: actions.level(self.eng, x, y, times))

    def aim(self, tx: float, ty: float, x: float, y: float) -> Result:
        return self._through(lambda: actions.aim(self.eng, tx, ty, x, y))

    def clear(self, x: float, y: float) -> Result:
        return self._through(lambda: actions.clear(self.eng, x, y))

    def sell(self, x: float, y: float) -> Result:
        return self._through(lambda: actions.sell(self.eng, x, y))

    def tower_at(self, x: float, y: float) -> str | None:
        """The name on the panel that opens at a spot, or None. Settles a placement nobody could confirm."""
        def look() -> Result:
            _, p = actions.select(self.eng, x, y)
            if p is not None:
                actions._close_panel(self.eng)
            return Result("verified" if p else "failed", p["name"] if p else "")
        r = self._through(look)
        return r.note if r.ok else None

    def ability(self, n: int) -> Result:
        def press() -> Result:
            self.eng.key(str(n % 10))  # the tenth is on 0 (Jack, 2027-01-01)
            return Result("verified", f"fired ability {n}")
        return self._through(press)

    def rest(self, x: float, y: float) -> Result:
        """Leave the mouse here. Nothing is clicked."""
        def go() -> Result:
            self.eng.hover(x, y)
            return Result("verified", "")
        return self._through(go)

    def send(self, times: int, keep: int) -> Result:
        """Give the co-op partner cash, then close the panel, which covers a corner of the map."""
        def go() -> Result:
            try:
                return coop.send_cash(self.eng, times, self.give_to, keep)
            finally:
                coop.close_panel(self.eng)
        return self._through(go)

    def pour(self, keep: int) -> Result:
        """Tap the partner's send button; the panel stays open for the next time."""
        return self._through(lambda: coop.pour(self.eng, keep, self.give_to, self.given))

    def shut_panel(self) -> Result:
        return self._through(lambda: Result("verified" if coop.close_panel(self.eng) else "failed", "co-op panel closed"))

    def say(self, name: str) -> Result:
        """Show the co-op partner an emoji."""
        def go() -> Result:
            try:
                return coop.say(self.eng, name)
            finally:
                coop.close_panel(self.eng)
        return self._through(go)

    def start(self) -> Result:
        def go() -> Result:
            f = self.eng.look()
            if perceive.play_state(f) == "idle":
                self.eng.key("space", planned=f.game, deliberately=True)
                pause(0.5)
                f = self.eng.look()
            state = perceive.play_state(f)
            if state == "idle":
                return Result("failed", "pressed Space but the round did not start")
            if state == "normal":
                self.eng.key("space", planned=f.game, deliberately=True)
                pause(0.3)
            return Result("verified", "round started")
        return self._through(go)

    def dismiss(self) -> Result:
        """Click past an account level-up card. It covers the victory screen after a win that levels the
        account up (2026-12-22), and nothing on it can be bought."""
        def go() -> Result:
            f = self.eng.look()
            ok = perceive.notice(f)
            if ok:
                self.eng.click(*ok, planned=f.game)
                return Result("verified", "closed a notice")
            if perceive.upgrade_tree(f):
                self.eng.click(65, 48, planned=f.game)
                return Result("verified", "went back from the upgrades page: that upgrade is still locked on this account")
            if perceive.screen(f) != "levelup" and not perceive.insta_reveal(f):
                return Result("failed", "no level-up or reward card on screen")
            self.eng.click(720, 480, planned=f.game)
            return Result("verified", "clicked past the card")
        return self._through(go)

    def speed(self, want: str) -> Result:
        def go() -> Result:
            f = self.eng.look()
            now = perceive.play_state(f)
            if now == "idle":
                return Result("failed", "no round is running")
            if now != want:
                self.eng.key("space", planned=f.game, deliberately=True)
            return Result("verified", f"speed {want}")
        return self._through(go)

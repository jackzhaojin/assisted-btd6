"""Test mode: a stand-in for the game window, so the eyes, hands, memory and loop can be
exercised on a machine without BTD6. It is deliberately not a game: a flat map with a
track, a HUD, towers drawn where they land, an upgrade panel, and rounds that end at once
with a made-up leak rule. It acts as both the screen and the mouse/keyboard."""

from __future__ import annotations

import math

from PIL import Image, ImageDraw

from .grid import _font
from .models import Hud
from .screen import Rect

TRACK = [(0.0, 0.55), (0.25, 0.55), (0.25, 0.3), (0.55, 0.3), (0.55, 0.75), (0.8, 0.75), (0.8, 0.45), (1.0, 0.45)]
COSTS = {"dart": 200, "farm": 1250, "village": 1200, "super": 2500}
KEYMAP_DEFAULT_COST = 400


def _seg_dist(p, a, b) -> float:
    (px, py), (ax, ay), (bx, by) = p, a, b
    dx, dy = bx - ax, by - ay
    t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy or 1)))
    return math.hypot(px - (ax + t * dx), py - (ay + t * dy))


class FakeWorld:
    def __init__(self, keys_to_towers: dict[str, str], width: int = 1600, height: int = 900,
                 cash: int = 650, lives: int = 150, max_round: int = 40, run_frames: int = 3):
        self.rect = Rect(0, 0, width, height)
        self.keys_to_towers = keys_to_towers
        self.w, self.h = width, height
        self.max_round = max_round
        self.run_frames = run_frames
        self.reset(cash, lives)

    def reset(self, cash: int = 650, lives: int = 150) -> None:
        self.cash, self.lives, self.round = cash, lives, 1
        self.towers: list[dict] = []
        self.held: str | None = None
        self.selected: dict | None = None
        self.cursor = (0.5, 0.5)
        self.running = 0
        self.tick = 0
        self.over: str | None = None

    # -- the HUD as the truth, for tests that skip the model --
    def hud(self) -> Hud:
        screen = self.over or ("playing" if self.running else "between_rounds")
        return Hud(screen=screen, round=self.round, max_round=self.max_round, cash=self.cash, lives=self.lives)

    def _norm(self, x: float, y: float) -> tuple[float, float]:
        return x / self.w, y / self.h

    def _on_track(self, x: float, y: float) -> bool:
        p = (x, y * 9 / 16)
        pts = [(a, b * 9 / 16) for a, b in TRACK]
        return any(_seg_dist(p, pts[i], pts[i + 1]) < 0.03 for i in range(len(pts) - 1))

    def _tower_at(self, x: float, y: float) -> dict | None:
        for t in self.towers:
            if math.hypot(t["x"] - x, (t["y"] - y) * 9 / 16) < 0.018:
                return t
        return None

    # -- Controls --
    def move(self, x: float, y: float) -> None:
        self.cursor = self._norm(x, y)

    def click(self, x: float, y: float) -> None:
        nx, ny = self._norm(x, y)
        self.cursor = (nx, ny)
        if self.over:
            if 0.4 < nx < 0.6 and 0.55 < ny < 0.68:  # the Restart button
                self.reset()
            return
        if self.held:
            cost = COSTS.get(self.held, KEYMAP_DEFAULT_COST)
            if self._on_track(nx, ny) or self._tower_at(nx, ny) or cost > self.cash:
                return  # refused; the tower stays on the cursor
            self.cash -= cost
            self.towers.append({"tower": self.held, "x": nx, "y": ny, "up": [0, 0, 0]})
            self.held = None
            return
        self.selected = self._tower_at(nx, ny)

    def key(self, name: str) -> None:
        if self.over:
            return
        if name in self.keys_to_towers:
            tower = self.keys_to_towers[name]
            if COSTS.get(tower, KEYMAP_DEFAULT_COST) <= self.cash:
                self.held = tower
        elif name == "esc":
            self.held, self.selected = None, None
        elif name in (",", ".", "/") and self.selected:
            path = ",./".index(name)
            cost = 150 * (self.selected["up"][path] + 1)
            if cost <= self.cash and self.selected["up"][path] < 5:
                self.cash -= cost
                self.selected["up"][path] += 1
        elif name == "backspace" and self.selected:
            self.cash += int(0.7 * COSTS.get(self.selected["tower"], KEYMAP_DEFAULT_COST))
            self.towers.remove(self.selected)
            self.selected = None
        elif name == "space" and not self.running:
            self.running = self.run_frames

    # -- Screen --
    def grab(self) -> Image.Image:
        self.tick += 1
        if self.running:
            self.running -= 1
            if self.running == 0:
                self._finish_round()
        return self.draw()

    def _finish_round(self) -> None:
        power = sum(1 + sum(t["up"]) for t in self.towers)
        leaks = max(0, self.round - 2 * power)
        self.lives = max(0, self.lives - leaks)
        self.cash += 100 + self.round + 20 * min(self.round, power * 3)
        if self.lives == 0:
            self.over = "defeat"
        elif self.round >= self.max_round:
            self.over = "victory"
        else:
            self.round += 1

    def draw(self) -> Image.Image:
        img = Image.new("RGB", (self.w, self.h), (92, 156, 74))
        d = ImageDraw.Draw(img)
        pts = [(x * self.w, y * self.h) for x, y in TRACK]
        d.line(pts, fill=(176, 140, 92), width=int(self.w * 0.045), joint="curve")
        if self.running:
            for i in range(6):
                t = ((self.tick * 0.07 + i * 0.13) % 1.0) * (len(TRACK) - 1)
                k = int(t)
                (ax, ay), (bx, by) = TRACK[k], TRACK[min(k + 1, len(TRACK) - 1)]
                f = t - k
                cx, cy = (ax + (bx - ax) * f) * self.w, (ay + (by - ay) * f) * self.h
                d.ellipse([cx - 12, cy - 15, cx + 12, cy + 15], fill=(220, 40, 40))
        big, small = _font(34), _font(20)
        for t in self.towers:
            cx, cy = t["x"] * self.w, t["y"] * self.h
            d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=(120, 72, 40), outline=(30, 20, 10), width=3)
            d.text((cx - 7, cy - 11), t["tower"][0].upper(), fill="white", font=small)
        if self.held:
            cx, cy = self.cursor[0] * self.w, self.cursor[1] * self.h
            d.ellipse([cx - 70, cy - 70, cx + 70, cy + 70], outline=(255, 255, 255), width=2)
            d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=(160, 110, 70))
        d.rectangle([0, 0, self.w * 0.6, self.h * 0.075], fill=(30, 30, 30))
        d.text((20, 14), f"${self.cash}", fill=(255, 220, 60), font=big)
        d.text((260, 14), f"Lives {self.lives}", fill=(255, 120, 120), font=big)
        d.text((self.w * 0.72, 14), f"Round {self.round}/{self.max_round}", fill="white", font=big)
        if self.selected:
            left = self.selected["x"] > 0.5
            x0 = 0 if left else self.w * 0.74
            d.rectangle([x0, self.h * 0.12, x0 + self.w * 0.26, self.h * 0.95], fill=(232, 222, 196))
            d.text((x0 + 20, self.h * 0.14), self.selected["tower"].title(), fill="black", font=big)
            for p in range(3):
                y = self.h * (0.3 + p * 0.2)
                for tier in range(5):
                    xx = x0 + 20 + tier * self.w * 0.045
                    fill = (60, 170, 60) if tier < self.selected["up"][p] else (190, 190, 190)
                    d.rectangle([xx, y, xx + self.w * 0.04, y + self.h * 0.12], fill=fill)
        bx0, by0 = 0.915 * self.w, 0.86 * self.h
        bx1, by1 = 0.995 * self.w, 0.985 * self.h
        if self.running:
            d.ellipse([bx0, by0, bx1, by1], fill=(60, 110, 200))
            d.text((bx0 + 30, by0 + 30), ">>", fill="white", font=big)
        else:
            d.ellipse([bx0, by0, bx1, by1], fill=(70, 190, 70))
            cx, cy = (bx0 + bx1) / 2, (by0 + by1) / 2
            d.polygon([(cx - 18, cy - 26), (cx - 18, cy + 26), (cx + 26, cy)], fill="white")
        if self.over:
            d.rectangle([self.w * 0.3, self.h * 0.3, self.w * 0.7, self.h * 0.72], fill=(40, 40, 60))
            title = "DEFEAT" if self.over == "defeat" else "VICTORY"
            d.text((self.w * 0.43, self.h * 0.36), title, fill="white", font=_font(56))
            d.rectangle([self.w * 0.4, self.h * 0.55, self.w * 0.6, self.h * 0.68], fill=(70, 160, 70))
            d.text((self.w * 0.45, self.h * 0.585), "Restart", fill="white", font=big)
        return img

    def idle_template(self, region) -> Image.Image:
        from assisted_gaming.pictures import crop

        saved = self.running
        self.running = 0
        img = crop(self.draw(), region)
        self.running = saved
        return img


class WorldHud:
    """Reads the fake world's state directly. Tests use it to skip the model entirely."""

    def __init__(self, world: FakeWorld):
        self.world = world

    async def read(self, frame) -> Hud:
        return self.world.hud()

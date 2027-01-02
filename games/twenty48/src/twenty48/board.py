"""The game as an object that draws itself and takes arrow keys: the canvas of the simulator engine. page.html is the same game for
a browser; a test holds the two to the same tiles."""

from __future__ import annotations

from PIL import Image, ImageDraw

SIZE = (480, 560)
COLOURS = {0: (205, 193, 180), 2: (238, 228, 218), 4: (237, 224, 200), 8: (242, 177, 121), 16: (245, 149, 99), 32: (246, 124, 95), 64: (246, 94, 59), 128: (237, 207, 114),
           256: (237, 204, 97), 512: (237, 200, 80), 1024: (237, 197, 63), 2048: (237, 194, 46)}


class Dice:
    """Small and the same in Python and in JavaScript (mulberry32), so that a seed is the same game on every engine."""

    def __init__(self, seed: int):
        self.a = seed & 0xFFFFFFFF

    def roll(self) -> float:
        self.a = (self.a + 0x6D2B79F5) & 0xFFFFFFFF
        t = self.a
        t = (t ^ (t >> 15)) * (t | 1) & 0xFFFFFFFF
        t ^= (t + ((t ^ (t >> 7)) * (t | 61) & 0xFFFFFFFF)) & 0xFFFFFFFF
        return ((t ^ (t >> 14)) & 0xFFFFFFFF) / 4294967296


def slide(row: list[int]) -> tuple[list[int], int]:
    """A row pushed to the left, and the points it makes. A tile joins only once in a move."""
    tiles, out, points = [v for v in row if v], [], 0
    while tiles:
        v = tiles.pop(0)
        if tiles and tiles[0] == v:
            v += tiles.pop(0)
            points += v
        out.append(v)
    return out + [0] * (4 - len(out)), points


class Board:
    def __init__(self, seed: int):
        self.dice, self.grid, self.score, self.moves = Dice(seed), [[0] * 4 for _ in range(4)], 0, 0
        self._new()
        self._new()

    def _new(self) -> None:
        free = [(r, c) for r in range(4) for c in range(4) if not self.grid[r][c]]
        r, c = free[int(self.dice.roll() * len(free))]
        self.grid[r][c] = 4 if self.dice.roll() < 0.1 else 2

    def _moved(self, name: str) -> tuple[list[list[int]], int]:
        turn = name in ("up", "down")
        rows = [list(c) for c in zip(*self.grid)] if turn else [list(r) for r in self.grid]
        points, out = 0, []
        for row in rows:
            back = name in ("right", "down")
            new, p = slide(row[::-1] if back else row)
            out.append(new[::-1] if back else new)
            points += p
        return ([list(c) for c in zip(*out)] if turn else out), points

    @property
    def over(self) -> bool:
        return all(self._moved(k)[0] == self.grid for k in ("left", "right", "up", "down"))

    def key(self, name: str) -> None:
        grid, points = self._moved(name)
        if grid != self.grid:
            self.grid, self.score, self.moves = grid, self.score + points, self.moves + 1
            self._new()

    def draw(self) -> Image.Image:
        im = Image.new("RGB", SIZE, (250, 248, 239))
        d = ImageDraw.Draw(im)
        d.text((16, 40), f"SCORE {self.score}", fill=(60, 50, 40), anchor="lm", font_size=34)
        if self.over:
            d.text((464, 40), "GAME OVER", fill=(180, 30, 30), anchor="rm", font_size=30)
        d.rectangle((0, 80, 480, 560), fill=(187, 173, 160))
        for r in range(4):
            for c in range(4):
                v, x, y = self.grid[r][c], 12 + c * 117, 92 + r * 117
                d.rectangle((x, y, x + 105, y + 105), fill=COLOURS.get(v, (60, 58, 50)))
                if v:
                    d.text((x + 53, y + 53), str(v), fill=(119, 110, 101) if v <= 4 else (249, 246, 242), anchor="mm", font_size=46 if v < 1000 else 36)
        return im

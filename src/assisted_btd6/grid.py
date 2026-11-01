"""The agent's way of pointing: a labeled grid over the game, like squares on a chess board.

Cells are named row letter + column number, "F12" is row F (6th from the top), column 12
(12th from the left). Positions are normalized (0..1) over the game area, so the same
cell means the same spot on any screen size.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from PIL import Image, ImageDraw, ImageFont

ROWS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
_CELL = re.compile(r"^\s*([A-Za-z])\s*(\d{1,2})\s*$")


@dataclass(frozen=True)
class Grid:
    cols: int
    rows: int

    @classmethod
    def for_size(cls, width: float, height: float, rows: int = 18) -> Grid:
        rows = max(4, min(rows, len(ROWS)))
        return cls(cols=max(8, round(rows * width / height)), rows=rows)

    def label(self, col: int, row: int) -> str:
        return f"{ROWS[row]}{col + 1}"

    def parse(self, cell: str) -> tuple[int, int]:
        m = _CELL.match(cell)
        if not m:
            raise ValueError(f"'{cell}' is not a cell name like F12")
        row = ROWS.index(m.group(1).upper())
        col = int(m.group(2)) - 1
        if row >= self.rows or not 0 <= col < self.cols:
            raise ValueError(f"'{cell}' is off the grid (rows A-{ROWS[self.rows - 1]}, columns 1-{self.cols})")
        return col, row

    def center(self, cell: str, dx: float = 0.0, dy: float = 0.0) -> tuple[float, float]:
        """Normalized point inside a cell; dx/dy nudge it by a fraction of a cell (-0.5..0.5)."""
        col, row = self.parse(cell)
        dx, dy = max(-0.5, min(0.5, dx)), max(-0.5, min(0.5, dy))
        return (col + 0.5 + dx) / self.cols, (row + 0.5 + dy) / self.rows

    def cell_at(self, x: float, y: float) -> str:
        col = min(self.cols - 1, max(0, int(x * self.cols)))
        row = min(self.rows - 1, max(0, int(y * self.rows)))
        return self.label(col, row)

    def overlay(self, img: Image.Image) -> Image.Image:
        """Draw faint cell lines and a small name in each cell's corner."""
        base = img.convert("RGBA")
        layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
        draw = ImageDraw.Draw(layer)
        w, h = base.size
        cw, ch = w / self.cols, h / self.rows
        for c in range(1, self.cols):
            x = round(c * cw)
            draw.line([(x, 0), (x, h)], fill=(255, 255, 255, 60), width=1)
        for r in range(1, self.rows):
            y = round(r * ch)
            draw.line([(0, y), (w, y)], fill=(255, 255, 255, 60), width=1)
        font = _font(max(8, int(min(cw, ch) * 0.3)))
        for r in range(self.rows):
            for c in range(self.cols):
                text = self.label(c, r)
                x, y = c * cw + 2, r * ch + 1
                box = draw.textbbox((x, y), text, font=font)
                draw.rectangle(box, fill=(0, 0, 0, 90))
                draw.text((x, y), text, fill=(255, 255, 255, 190), font=font)
        return Image.alpha_composite(base, layer).convert("RGB")


def _font(size: int) -> ImageFont.ImageFont | ImageFont.FreeTypeFont:
    try:
        return ImageFont.load_default(size=size)
    except TypeError:  # Pillow without sized default fonts
        return ImageFont.load_default()

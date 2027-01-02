"""2048 as a player meets it. Everything goes through the engine: the player sees only the picture, and the game's own code reads the
score off it, as it would have to with any game in a window. So it plays the same on every engine."""

from __future__ import annotations

import math
import re
from pathlib import Path

from assisted_gaming.bench.record import Outcome, Void
from assisted_gaming.engines import Engine, Frame, Surface
from assisted_gaming.play.turns import Budget, Look, NotAnOrder, TurnPack

from .board import SIZE, Board

KEYS = ("left", "right", "up", "down")
GOAL, FLOOR = 2048, 32  # the tiles that count as all and as nothing
RULES = """You are playing 2048. Every move pushes all tiles to one side of a 4 by 4 grid; two equal tiles that meet become one with their sum, and the sum is added to the score. After every move that changed something a new 2 (or now and then a 4)
appears on a free cell. The game is over when no move changes anything. Your goal: the largest tile you can make, 2048 if possible.

You see the grid in the picture. Answer with moves only, one a line, at most ten, carried out in order without another look: left, right, up or down. Give fewer moves when the grid is nearly full, because you cannot see the new tiles in between."""


def surface(app: str | None = None) -> Surface:
    return Surface("2048", SIZE, keys=frozenset(KEYS), app=app)


def open_engine(engine: str, seed: int) -> Engine:
    if engine == "sim":
        from assisted_gaming.engines.sim import open_sim

        return open_sim(surface(), Board(seed))
    if engine == "browser":
        from assisted_gaming.engines.browser import open_page

        return open_page(surface(f"{(Path(__file__).parent / 'page.html').as_uri()}?seed={seed}"))
    raise Void(f"2048 is not played on the engine '{engine}'")


def read(frame: Frame) -> tuple[int | None, bool, int]:
    """(score, over, largest tile), read off the picture."""
    from assisted_gaming import ocr

    top = " ".join(t.text for t in ocr.read(frame.crop(0, 0, SIZE[0], 78).resize((SIZE[0] * 2, 156)))).upper()
    score = re.search(r"SCORE\D*([\d ]+)", top.replace("O V", "0 V").replace("SC0RE", "SCORE"))
    tiles = [int(t.text) for t in ocr.read(frame.crop(0, 80, *SIZE)) if t.text.isdigit() and int(t.text) >= 2 and math.log2(int(t.text)).is_integer()]
    return int(score[1].replace(" ", "")) if score and score[1].strip() else None, "OVER" in top, max(tiles, default=2)


class Twenty48:
    rules = RULES

    def __init__(self, engine: Engine):
        self.engine = engine
        self.score, self.over, self.best = 0, False, 2
        self._see()

    def _see(self) -> Frame:
        frame = self.engine.look()
        score, self.over, best = read(frame)
        self.score, self.best = max(self.score, score or 0), max(self.best, best)
        return frame

    def look(self) -> Look:
        frame = self._see()
        return Look(f"Score {self.score}.", frame.image)

    def do(self, line: str) -> str:
        word = re.sub(r"[^a-z]", "", line.lower())
        if word not in KEYS:
            raise NotAnOrder("not one of: left, right, up, down")
        before = self.engine.look().image.tobytes()
        self.engine.key(word)
        self.engine.wait(0.03)
        frame = self.engine.look()
        if frame.image.tobytes() == before:
            return "changed nothing"
        _, self.over, _ = read(frame)
        return "moved"

    def outcome(self) -> Outcome:
        self._see()
        return Outcome(round(min(1.0, max(0.0, math.log2(self.best / FLOOR) / math.log2(GOAL / FLOOR))), 4), self.best >= GOAL, points=self.score, note=f"Largest tile {self.best}, score {self.score}.", stats={"tile": self.best})

    def close(self) -> None:
        self.engine.close()


PACK = TurnPack(lambda scenario, engine: Twenty48(open_engine(engine, int(scenario.settings["seed"]))), Budget(looks=60, orders=10, seconds=60))

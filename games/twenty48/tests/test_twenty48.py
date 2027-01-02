"""The page and the program are the same game, seen through the same engine contract."""

import random
import sys

import pytest

from twenty48.board import slide
from twenty48.pack import Twenty48, open_engine, read


def test_tiles_join_once():
    assert slide([2, 2, 2, 2]) == ([4, 4, 0, 0], 8) and slide([4, 2, 2, 0]) == ([4, 4, 0, 0], 4) and slide([0, 0, 2, 0]) == ([2, 0, 0, 0], 0)


@pytest.mark.skipif(sys.platform != "darwin", reason="reads the score with Apple Vision")
def test_sixty_moves_end_on_the_same_board():
    pytest.importorskip("playwright")
    sim, web = open_engine("sim", 7), open_engine("browser", 7)
    dice = random.Random(3)
    for _ in range(60):
        k = dice.choice(["left", "down", "right", "down", "up"])
        sim.key(k), web.key(k)
    board = sim.hands.canvas
    grid, score = web.hands.at.page.evaluate("[grid, score]")
    assert grid == board.grid and score == board.score
    for eng in (sim, web):
        assert read(eng.look()) == (board.score, board.over, max(map(max, board.grid)))  # what the player's side reads off the picture
        Twenty48(eng).close()

import pytest
from PIL import Image

from assisted_btd6.grid import Grid


def test_grid_follows_aspect():
    assert Grid.for_size(1920, 1080) == Grid(32, 18)
    assert Grid.for_size(3440, 1440).cols == 43


def test_cells_round_trip():
    g = Grid(32, 18)
    x, y = g.center("F12")
    assert g.cell_at(x, y) == "F12"
    assert g.center("A1") == pytest.approx((0.5 / 32, 0.5 / 18))
    assert g.cell_at(0.999, 0.999) == "R32"


def test_nudge_stays_in_cell():
    g = Grid(32, 18)
    x, y = g.center("C3", dx=0.5, dy=-0.5)
    assert g.cell_at(x - 1e-6, y + 1e-6) == "C3"


@pytest.mark.parametrize("bad", ["S1", "A33", "12", "AA1", ""])
def test_bad_cells(bad):
    with pytest.raises(ValueError):
        Grid(32, 18).parse(bad)


def test_overlay_keeps_size():
    img = Image.new("RGB", (640, 360), (0, 120, 0))
    assert Grid(32, 18).overlay(img).size == (640, 360)

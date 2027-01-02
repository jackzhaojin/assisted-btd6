"""What `btd6 calibrate` saves is what the next game finds, although pictures and settings lie in different folders."""

import shutil
from types import SimpleNamespace

from PIL import Image

from btd6 import cli, config
from btd6.classic import screen
from btd6.classic.game import Btd6


def test_the_next_game_finds_the_calibration(tmp_path, monkeypatch):
    (tmp_path / "config").mkdir()
    shutil.copy(config.ROOT / "config" / "btd6.toml", tmp_path / "config")
    monkeypatch.setattr(config, "ROOT", tmp_path)
    monkeypatch.setattr(config, "RUNTIME", tmp_path / "elsewhere" / "data")

    class Window:
        def __init__(self, rect):
            self.rect = rect

        def grab(self):
            return Image.new("RGB", (1440, 900), (40, 180, 60))

    monkeypatch.setattr(screen, "Screen", Window)
    monkeypatch.setattr(cli.time, "sleep", lambda s: None)
    cli.cmd_calibrate(config.load(tmp_path), SimpleNamespace(rect="0,0,1440,900"))
    settings = config.load(tmp_path)
    game = Btd6(settings, Window(screen.Rect(0, 0, 1440, 900)), controls=None)
    assert game.idle_template is not None and game.idle_template.getpixel((3, 3)) == (40, 180, 60)

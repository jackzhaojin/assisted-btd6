from dataclasses import replace

import pytest

from assisted_btd6 import config
from assisted_btd6.game import Btd6
from assisted_btd6.memory import Memory
from assisted_btd6.testing import FakeWorld


@pytest.fixture
def settings(tmp_path):
    s = config.load()
    return replace(
        s,
        game=replace(s.game, action_delay=0.0, idle_template=None, rect=None),
        timing=replace(s.timing, poll_seconds=0.0, mid_round_every=0.0, stall_seconds=2.0),
    )


@pytest.fixture
def world(settings):
    return FakeWorld({v: k for k, v in settings.keys.towers.items()})


@pytest.fixture
def game(settings, world):
    g = Btd6(settings, world, world, None)
    g.idle_template = world.idle_template(settings.game.play_button)
    return g


@pytest.fixture
def memory(tmp_path):
    return Memory.open(tmp_path / "memory")

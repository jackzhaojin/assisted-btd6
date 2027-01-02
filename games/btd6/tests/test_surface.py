"""The engine itself refuses what costs something in this game, whoever asks: real menu pictures on a pretend screen, pressed
through the same engine the live player uses. Until 1.0 only some callers asked before they clicked."""

import sys
from dataclasses import replace
from pathlib import Path

import pytest
from PIL import Image

from assisted_gaming import paths
from assisted_gaming.engines import Blocked
from assisted_gaming.engines.sim import open_sim
from btd6.control import coop, perceive
from btd6.control.surface import surface

FIX = Path(__file__).parent / "fixtures" / "engine"
pytestmark = pytest.mark.skipif(sys.platform != "darwin", reason="Apple Vision OCR")

# picture, a spot the players press there, spots nobody may ever press
SCREENS = [
    ("play_social.jpg", (605, 300), [(177, 300), (224, 730), (1210, 300)]),  # join a match; quick match, contested territory, the rest
    ("join_match.jpg", coop.CODE_FIELD, []),
    ("coop_challenge.jpg", (998, 710), [(444, 710), (1228, 705)]),
    ("upgrade_tree.jpg", (65, 48), [(1348, 795)]),  # back out of it; the store
    ("insta_reveal.jpg", (720, 480), []),  # the card after round 100
    ("season_goals.jpg", (65, 48), [(720, 830)]),
    ("daily_reward_panel.jpg", (406, 324), []),
    ("teams_notice.jpg", None, []),  # its OK, found on the picture
    ("coop_notice.jpg", None, []),
    ("retry_last_round.jpg", (865, 607), [(720, 508)]),  # free; the paid Continue
    ("event_choose_insta.jpg", (1219, 337), [(1010, 300)]),
    ("hero_page.jpg", (852, 514), [(1330, 160), (1330, 280), (852, 578), (1252, 828)]),  # the button of the chosen hero; his skins, 2,500 each
    ("hero_page_select.jpg", (850, 513), [(1330, 400), (1114, 520)]),  # SELECT, read as SELEGT; a skin for money, a scroll nobody knows
]


class Screen:
    def __init__(self, name):
        cut = Image.open(FIX / name).convert("RGB")
        self.picture, self.pressed = Image.new("RGB", (1440, 900), (40, 40, 40)), []
        self.picture.paste(cut, (0, 0) if cut.width == 1440 else (345, 290))  # only the retry dialog is a cut-out

    def draw(self):
        return self.picture

    def tap(self, x, y):
        self.pressed.append((x, y))


@pytest.mark.parametrize("name, free, costly", SCREENS, ids=[s[0].split(".")[0] for s in SCREENS])
def test_the_engine_refuses_purchases_and_lets_the_players_through(name, free, costly, monkeypatch, tmp_path):
    monkeypatch.setattr(paths, "STOP_FILE", tmp_path / "STOP")
    screen = Screen(name)
    eng = open_sim(replace(surface(), app=None), screen)
    spot = free or perceive.notice(eng.look())
    eng.click(*spot)
    assert screen.pressed == [tuple(spot)]
    for x, y in costly:
        with pytest.raises(Blocked) as e:
            eng.click(x, y)
        assert e.value.code == "forbidden"
    assert len(screen.pressed) == 1


def test_the_hero_page_is_no_running_game(monkeypatch, tmp_path):
    """It counts heroes ("20/51") and Benjamin's first line ends in "every round", so it passed for one until 2027-01-02. Skins stand
    there with a price and no word for money: on 2026-11-01 one was bought by accident."""
    monkeypatch.setattr(paths, "STOP_FILE", tmp_path / "STOP")
    screen = Screen("hero_page.jpg")
    eng = open_sim(replace(surface(), app=None), screen)
    assert perceive.screen(eng.look()) == "heroes"
    for spot in ((65, 48), (212, 500)):  # the way back, another hero
        eng.click(*spot)
    assert len(screen.pressed) == 2

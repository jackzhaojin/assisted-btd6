"""The start-up routine on a made-up game: it opens the daily present, reads what is being unlocked, and touches nothing else."""

import pytest
from PIL import Image

from btd6.control import perceive, startup
from assisted_gaming.engines import Blocked, Frame
from assisted_gaming.ocr import Text

HOME = [("PLAY", 718, 865), ("HEROES", 361, 876), ("MONKEYS", 190, 876), ("KNOWLEDGE", 1250, 876), ("POWERS", 1078, 876)]
SCREENS = {
    "title": [("START", 718, 803), ("Version 58.2", 200, 856)],
    "home": HOME,
    "money": [("165", 720, 515), ("Monkey Money", 720, 633)],
    "power": [("Cash Drop", 720, 633), ("X1", 720, 515)],
    "today": [("DAILY REWARD", 718, 381), ("TODAY", 451, 467), ("DAY 78", 581, 469), ("DAY 79", 712, 469), ("DAY 80", 842, 469), ("Monkey Money", 718, 645)],
    "claimed": [("DAILY ReWARD", 718, 381), ("CLAIMED DAY 78", 500, 467), ("DAY 79", 712, 469), ("DAY 80", 842, 469), ("Return in 4h 54m to claim your next reward!", 718, 645)],
    "unlock": [("SELECT A MONKEY SO POPS GO TOWARDS UNLOCKING IT!", 750, 44), ("MermonKeY", 1063, 393), ("•) 715,068", 1080, 450), ("SELECTED", 610, 690)],
    "nothing": [("SELECT A MONKEY SO POPS GO TOWARDS UNLOCKING IT!", 750, 44)],
    "logo": [("ninjakiwi", 700, 400), ("more awesomer", 700, 450), ("SUPPORTED BY", 300, 700), ("NZ On Air", 500, 700)],
    "shop": [("Special offer", 700, 200), ("BUY", 700, 700), ("$4.99", 700, 760), ("Skin", 700, 300)],
}


class Game:
    """Screens and what a click on a spot leads to."""

    def __init__(self, at="title", daily=("money", "today"), unlock="unlock", covered=0):
        self.at, self.daily, self.unlock, self.covered, self.clicks = at, list(daily), unlock, covered, []

    def front(self): ...

    def wait(self, s):
        if self.at == "logo":
            self.at = "title"

    def look(self):
        f = Frame(None, img := Image.new("RGB", (1440, 900), (0, 0, 0) if self.at in ("money", "power") else (90, 120, 150)), img)
        f._texts = [Text(w, 1.0, x - 40, y - 12, x + 40, y + 12) for w, x, y in SCREENS[self.at]]
        return f

    def click(self, x, y, planned=None):
        if self.at == "title" and self.covered:
            self.covered -= 1
            raise Blocked("BloonsTD6+ is on top of the game", "covered")
        self.clicks.append((self.at, x, y))
        if self.at == "title":
            self.at = "home"
        elif self.at == "home":
            self.at = self.daily.pop(0) if (x, y) == startup.DAILY else self.unlock
        elif self.at in ("money", "power"):
            self.at = self.daily.pop(0)
        elif (self.at in ("today", "claimed") and (x, y) == startup.CLOSE) or (self.at in ("unlock", "nothing") and (x, y) == startup.BACK):
            self.at = "home"


def test_the_first_start_of_the_day():
    assert perceive.screen(Game("home").look()) == "home"
    g = Game("logo", daily=("money", "power", "today"), covered=5)
    out = startup.prepare(g)
    assert len(out["daily"]["collected"]) == 2 and not out["daily"]["already_claimed"]
    assert out["unlocking"] == {"monkey": "Mermonkey", "pops_left": 715068, "selected": True}
    assert g.at == "home" and len(g.clicks) == 7


def test_a_present_already_collected_does_no_harm():
    out = startup.prepare(Game("home", daily=("claimed",)))
    assert out["daily"] == {"collected": [], "already_claimed": True, "next_in": "4h 54m"}


def test_it_says_when_no_monkey_is_being_unlocked():
    g = Game("home", daily=("claimed",), unlock="nothing")
    assert "Choose one" in startup.prepare(g)["unlocking"]["todo"] and g.at == "home"


@pytest.mark.parametrize("game", [Game("home", daily=("shop",)), Game("home", daily=("claimed",), unlock="shop"), Game("shop")])
def test_it_never_clicks_on_a_screen_it_does_not_know(game):
    with pytest.raises(Blocked):
        startup.prepare(game)
    assert not [c for c in game.clicks if c[0] == "shop"]


def test_a_locked_screen_opens_nothing_and_says_so(monkeypatch, capsys):
    import json

    from assisted_gaming.engines.mac import geometry
    from btd6.control import cli

    opened = []
    monkeypatch.setattr(geometry, "screen_locked", lambda: True)
    monkeypatch.setattr(startup.subprocess, "run", lambda *a, **k: opened.append(a))
    assert cli.main(["startup"]) == 2
    said = json.loads(capsys.readouterr().out)
    assert said["blocked"] == "locked" and "password or Touch ID" in said["reason"] and not opened

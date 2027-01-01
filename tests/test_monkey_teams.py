"""A Monkey Teams game allows the hero and a few towers; one other tower spoils it for good. And a Mortar can be aimed (2026-12-31)."""

from types import SimpleNamespace

import pytest

from assisted_btd6.engine import actions
from assisted_btd6.live.orders import Unclear, parse
from assisted_btd6.live.run import team

from test_live import World, play


def test_only_the_team_and_the_hero_are_ever_placed():
    looks = iter([["place dart 400 400", "place druid 500 400", "place mortar 600 400"], ["aim mortar1 520 660", "place hero 300 400", "start"]])
    w = World(rounds=1, cash=2000)
    p, _, _, log = play(w, lambda t: next(looks, ["wait"]), only=team("bomb, ice mortar"))
    placed = [c for _, c in w.calls if c.startswith("place")]
    assert placed == ["place mortar", "place hero"] and any(c == "aim 600,400 at 520,660" for _, c in w.calls)
    assert sum("spoils the team" in d.get("note", "") for _, k, d in log if k == "order") == 2


def test_the_team_survives_a_restart_and_a_typo_stops_before_the_game():
    p, _, _, _ = play(World(rounds=1), lambda t: ["start"] if "BETWEEN" in t else ["wait"], only=team("cannon ice"))
    q, _, _, _ = play(World(rounds=1), lambda t: ["start"] if "BETWEEN" in t else ["wait"])
    assert q.only == frozenset()
    q.restore(p.state())
    assert q.only == {"bomb", "ice", "hero"}
    with pytest.raises(ValueError, match="mortr"):
        team("mortr")
    assert team(None) == ()


def test_the_order_to_aim():
    o = parse("aim mortar1 520 660")
    assert (o.verb, o.tower, o.x, o.y) == ("aim", "mortar1", 520, 660)
    with pytest.raises(Unclear):
        parse("aim mortar1")


class Screen:
    """The panel with its button; after the button the panel is gone and a click sets the spot."""

    game = None

    def __init__(self, button=True):
        self.open, self.button, self.clicks = False, button, []

    def look(self):
        return self

    def click(self, x, y, planned=None):
        self.clicks.append((x, y))
        self.open = (x, y) != (165, 328)


def test_aiming_presses_the_button_and_then_the_spot(monkeypatch):
    def go(s):
        monkeypatch.setattr(actions, "pause", lambda t: None)
        monkeypatch.setattr(actions, "_close_panel", lambda e: setattr(e, "open", False))
        monkeypatch.setattr(actions, "panel", lambda f: {"name": "MORTAR MONKEY"} if f.open else None)
        monkeypatch.setattr(actions, "select", lambda e, x, y: (e.click(x, y), (e, {"name": "MORTAR MONKEY"}))[1])
        monkeypatch.setattr(actions, "perceive", SimpleNamespace(red_x=lambda f: False, plain=lambda t: t,
                            texts=lambda f: [SimpleNamespace(text="SET TARGET", center=(165, 328))] if f.button else []))
        return actions.aim(s, 985, 165, 520, 660)

    s = Screen()
    assert go(s).ok and s.clicks == [(985, 165), (165, 328), (520, 660)]
    assert not go(Screen(button=False)).ok

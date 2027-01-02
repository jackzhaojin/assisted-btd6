"""BTD6 in a contest: the live player on a pretend game, scored by the rounds it got through, and the memory left alone."""

import functools

import pytest
from test_live import Script, World, starts_when_idle

from assisted_gaming import games
from assisted_gaming.bench.record import Run, Void
from btd6.live import run as live
from btd6.pack import PACK, share
from btd6.paths import MEMORY


def test_the_share_of_a_game():
    assert share("victory", 80, "hard") == 1.0 and share("defeat", 3, "hard") == 0.0 and share("defeat", 42, "hard") == 0.5
    assert share("defeat", 98, "hard", "chimps") == round(92 / 95, 4)


@pytest.mark.parametrize("lives_lost, result", [(0, 1.0), (500, None)])
def test_a_run_for_the_table(tmp_path, monkeypatch, lives_lost, result):
    for name, path in (("LIVE", tmp_path / "live"), ("STATE", tmp_path / "live/state.json"), ("SAY", tmp_path / "live/say.txt")):
        monkeypatch.setattr(live, name, path)
    monkeypatch.setattr(live.Diary, "picture", lambda self, name, image: None)
    w = World(length=2.0, rounds=3, leaks={2: (1.0, lives_lost)} if lives_lost else None)
    monkeypatch.setattr(live, "run_live", functools.partial(live.run_live, hands=w, show=False))
    before = {p: p.stat().st_mtime_ns for p in MEMORY.rglob("*") if p.is_file()}
    record, told = Run("btd6", "ouch-easy", "scripted:test:none", learned="frozen", root=tmp_path / "bench"), []

    def opens(system):
        told.append(system)
        return Script(w, lambda text: ["place druid 560 300", "start"] if "no towers yet" in text else starts_when_idle(text))

    out = PACK.play(games.find("btd6").scenario("ouch-easy"), opens, record, engine="mac", learned="frozen")
    assert out.won == (not lives_lost) and out.share == (1.0 if not lives_lost else share("defeat", w.round, "easy")) and "THIS GAME: #Ouch, easy" in told[0]
    assert record.record["prompt"] and record.record["hero"] == "Benjamin" and record.record["game_version"] and {p: p.stat().st_mtime_ns for p in MEMORY.rglob("*") if p.is_file()} == before
    with pytest.raises(Void, match="does not write"):
        PACK.play(games.find("btd6").scenario("ouch-easy"), opens, record, engine="mac", learned="live")

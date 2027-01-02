"""A whole contest: the command, two minds that are real adapters with a pretend server behind them, real games played to their end,
records on disk, the table, the published list and the page."""

from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

import pytest

from assisted_gaming import cli, minds
from assisted_gaming.bench import page, record, score
from assisted_gaming.minds.codex import CodexMind

STUBS = Path(__file__).parent / "stubs"
# A plain player: reads the map in the look, builds beside the road, then starts waves.
PLAYER = '''
import re
def reply(text, pictures):
    assert pictures == 1
    if "Map (" not in text: return ["left", "down", "jump", "right"]
    rows = [l.split()[1:] for l in text.splitlines() if re.match(r"^ ?\\d  ", l)]
    cash = int(re.search(r"Cash \\$(\\d+)", text)[1])
    free = [(x, y) for y in range(9) for x in range(14) if rows[y][x] == "."]
    near = lambda c: sum(rows[y][x] == "#" for y in range(9) for x in range(14) if (x - c[0]) ** 2 + (y - c[1]) ** 2 <= 6)
    x, y = max(free, key=near)
    kind = KINDS[len(re.findall(r"level \\d(?:,|;|$)", text)) % len(KINDS)]
    return ["I build now.", f"build {kind} {x} {y}", "next", "build archer 0 0"]
'''


@pytest.fixture
def contest(tmp_path, monkeypatch):
    """Minds "weak", "good" and "broken" that run on the pretend server; everything is written below tmp_path."""
    scripts = {"weak": PLAYER + 'KINDS = ["archer"]', "good": PLAYER + 'KINDS = ["archer", "mage", "mage", "cannon", "frost"]', "broken": "def reply(text, pictures): raise RuntimeError('usage limit reached')"}
    for name, text in scripts.items():
        (tmp_path / f"{name}.py").write_text(text)
    monkeypatch.setattr(minds, "find", lambda name: name if isinstance(name, minds.Spec) else minds.Spec("codex", name.split(":")[-2] if ":" in name else name))
    monkeypatch.setattr(minds, "open_mind", lambda spec, system: CodexMind(system, spec.model, spec.effort, tempfile.mkdtemp(dir=tmp_path), [sys.executable, str(STUBS / "codex_server.py"), str(tmp_path / f"{spec.model}.py")]))
    monkeypatch.setattr(record, "data", lambda *p: tmp_path.joinpath("data", *p))
    monkeypatch.setattr(score, "data", lambda *p: tmp_path.joinpath("data", *p))
    monkeypatch.setattr(record.time, "sleep", lambda s: None)
    return tmp_path


def test_from_the_first_game_to_the_page(contest, capsys):
    assert cli.main(["bench", "tinytowers", "--minds", "weak,good,broken", "--scenarios", "hill,marsh", "--runs", "2", "--series", "test", "--at-once", "4"]) == 0
    runs = score.collect()
    assert len(runs) == 12 and {r["state"] for r in runs} == {"done", "void"}
    by = {m: [r for r in runs if f":{m}:" in r["mind"]] for m in ("weak", "good", "broken")}
    # The machinery's failures are void and listed, never a score of nothing.
    assert all(r["state"] == "void" and "usage limit" in r["void"] and "share" not in r for r in by["broken"])
    # The same player on the same scenario gets the same game.
    for m in ("weak", "good"):
        for s in ("hill", "marsh"):
            assert len({r["share"] for r in by[m] if r["scenario"] == s}) == 1
    r = by["good"][0]
    assert all(r[k] for k in ("commit", "prompt", "started", "ended", "seconds", "player", "app")) and r["looks"] > 5 and r["tokens"]["out"] == 20 * r["looks"]
    assert r["stats"]["not_orders"] >= r["looks"]  # "I build now." is no order, and the line after `next` was never read
    steps = [json.loads(l) for l in (contest / "data/bench" / r["id"] / "steps.jsonl").read_text().splitlines()]
    assert steps[-1]["kind"] == "over" and not any(s.get("line") == "build archer 0 0" for s in steps) and "not done" in next(s for s in steps if s["kind"] == "look" and s["ask"] == 2)["text"]
    assert (contest / "data/bench" / r["id"] / "001.jpg").exists()

    (rows,) = score.tables(runs).values()
    assert [x.mind.split(":")[1] for x in rows] == ["good", "weak", "broken"] and rows[0].share > rows[1].share > 0 and rows[2].runs == 0 and rows[2].void == 4
    assert "| 4 |" in score.text(runs) and "usage limit" in capsys.readouterr().out

    results = contest / "bench" / "results.jsonl"
    assert score.publish(runs, results) == 12 and score.publish(runs, results) == 0  # each run once
    out = page.write(score.published(results), contest / "bench").read_text()
    assert out.count("<svg") == 1 and "random play" in out and "Tiny Towers" in out and "http" not in out.replace("http://www.w3.org", "")
    assert "| **" in (contest / "bench" / "README.md").read_text()


@pytest.mark.parametrize("engine", ["sim", "browser"])
def test_one_game_on_two_engines(contest, engine):
    if engine == "browser":
        pytest.importorskip("playwright")
    if sys.platform != "darwin":
        pytest.skip("reads the score with Apple Vision")
    from assisted_gaming import games

    g = games.find("twenty48")
    small = type(g.pack())(g.pack().make, type(g.pack().budget)(looks=8))
    run = record.Run("twenty48", "one", "codex:weak:low", engine=engine)
    out = small.play(g.scenario("one"), lambda system: record.Counted(minds.open_mind(minds.Spec("codex", "weak"), system), run), run, engine=engine, learned="off")
    assert out.points == 156 and out.stats["tile"] == 32 and out.stats["orders"] == 24 and out.stats["not_orders"] == 8  # the same on both


def test_few_games_prove_little():
    assert [round(v, 2) for v in score.wilson(5, 5)] == [0.57, 1.0] and score.wilson(0, 0) == (0.0, 1.0)
    low, high = score.wilson(0.2 + 0.3 + 0.9 + 0.4, 4)
    assert low < 0.2 and high > 0.7 and score.wilson(3.0, 3)[0] < 0.5  # three perfect games do not promise a fourth


def test_every_game_here_can_be_found_and_says_what_it_needs():
    from assisted_gaming import games

    for g in games.all_games().values():
        assert g.scenarios and g.engines and len(g.terms) > 20 and hasattr(g.pack(), "play")
    with pytest.raises(KeyError, match="There are: "):
        games.find("chess")

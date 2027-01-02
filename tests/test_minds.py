"""One test set for every harness, through its real adapter: a pretend server on the other side speaks the real protocol.
`uv run pytest -m live` asks the real ones a few words each (needs the logins, uses a little of the plans)."""

from __future__ import annotations

import sys
import time
from pathlib import Path

import pytest
from PIL import Image

from assisted_gaming import minds
from assisted_gaming.minds import Done, Line, MindFailed, MindOff
from assisted_gaming.minds.acp import AntigravityMind
from assisted_gaming.minds.codex import CodexMind

STUBS = Path(__file__).parent / "stubs"
SCRIPT = '''
import os
PACE = 0.01
def reply(text, pictures):
    if "fail" in text: raise RuntimeError("out of ideas")
    if "die" in text: os._exit(1)
    if "keys" in text: return [k for k in os.environ if k.endswith("_API_KEY")] or ["no keys"]
    if "long" in text: return [f"line {i}" for i in range(400)]
    return [f"saw {pictures}", text.splitlines()[0], "", "last"]
'''


def codex(tmp_path):
    return CodexMind("You play.", "gpt-test", "low", str(tmp_path), [sys.executable, str(STUBS / "codex_server.py"), str(tmp_path / "script.py")])


def antigravity(tmp_path):
    return AntigravityMind("You play.", "gemini-test", "low", str(tmp_path), [sys.executable, str(STUBS / "acp_agent.py"), str(tmp_path / "script.py")])


@pytest.fixture(params=[codex, antigravity], ids=["codex", "antigravity"])
def mind(request, tmp_path, monkeypatch):
    for k in ("OPENAI_API_KEY", "GEMINI_API_KEY", "ANTHROPIC_API_KEY"):
        monkeypatch.setenv(k, "secret")
    (tmp_path / "script.py").write_text(SCRIPT)
    m = request.param(tmp_path)
    yield m
    m.close()


def hear(mind, ask, until=10.0):
    lines, end = [], time.monotonic() + until
    while time.monotonic() < end:
        for e in mind.poll():
            assert e.ask == ask
            if isinstance(e, Done):
                return lines, e
            lines.append(e)
        time.sleep(0.005)
    raise AssertionError("no end")


def test_a_conversation(mind):
    lines, done = hear(mind, mind.ask("hello", Image.new("RGB", (1440, 900))))
    assert [l.text for l in lines] == ["saw 1", "hello", "last"] and done.error is None and not done.interrupted
    assert lines[0].after < done.seconds and done.first == lines[0].after  # the first order is out before the answer is complete
    assert done.tokens == {"new": 400, "cached": 600, "out": 20} and mind.context == 1000 and mind.turns == 1 and not mind.busy
    lines, _ = hear(mind, mind.ask("no picture"))
    assert lines[0].text == "saw 0" and mind.turns == 2
    assert [l.text for l in hear(mind, mind.ask("any keys?"))[0]] == ["no keys"]  # plan logins only


def test_cutting_an_answer_off_and_starting_afresh(mind):
    ask = mind.ask("a long one")
    heard = []
    while not heard:
        heard += mind.poll()
        time.sleep(0.005)
    with pytest.raises(MindFailed):
        mind.ask("too early")
    mind.interrupt()
    assert mind.busy
    lines, done = hear(mind, ask)
    assert done.interrupted and len(heard) + len(lines) < 400
    assert hear(mind, mind.ask("next"))[0][1].text == "next"
    mind.ask("another long one")
    mind.renew("You were winning.")  # without waiting for the old answer
    lines, done = hear(mind, mind.ask("go on"))
    assert [l.text for l in lines] == ["saw 0", "You were winning.", "last"] and mind.turns == 1 and done.error is None


def test_trouble_is_told_and_survived(mind):
    _, done = hear(mind, mind.ask("please fail"))
    assert "out of ideas" in done.error and not mind.busy
    mind.renew("Once more.")
    assert hear(mind, mind.ask("ok"))[1].error is None
    _, done = hear(mind, mind.ask("now die"))
    assert "ended" in done.error
    _, done = hear(mind, mind.ask("anybody?"))
    assert "gone" in done.error and "/" not in done.error


def test_names_and_the_switch():
    assert str(minds.find("opus")) == "claude:claude-opus-5-6:low" and minds.find("terra:high").effort == "high"
    assert minds.find("codex:gpt-6.1-terra:low") == minds.find("terra")
    with pytest.raises(MindFailed, match="is no mind"):
        minds.find("hal")
    with pytest.raises(MindOff, match="Jack decides"):
        minds.open_mind("helium", "You play.")


@pytest.mark.live
@pytest.mark.parametrize("name", ["haiku", "terra"])
def test_the_real_ones_answer(name):
    mind = minds.open_mind(name, "You answer with one line for each thing asked, no other words.")
    try:
        picture = Image.new("RGB", (640, 400), (200, 20, 20))
        lines, done = hear(mind, mind.ask("Line one: the colour of the picture. Line two: the word done.", picture), until=60)
        print(name, mind.about(), done)
        assert mind.about()["answering"] == mind.model  # nobody else answers in its name
        assert done.error is None and "red" in lines[0].text.lower() and "done" in lines[-1].text.lower() and done.tokens["out"]
        mind.renew("The password is plum.")
        lines, done = hear(mind, mind.ask("What is the password?"), until=60)
        assert "plum" in " ".join(l.text for l in lines).lower() and done.error is None
        assert isinstance(lines[0], Line)
    finally:
        mind.close()

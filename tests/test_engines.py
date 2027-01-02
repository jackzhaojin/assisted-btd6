"""One test set for every engine. A pretend device with a wide canvas, a shop corner and a log of everything that reached it:
as a Python object, as a web page, and as a window on the Mac whose mouse is a recorder (nobody's pointer moves)."""

from __future__ import annotations

import json
import time
from pathlib import Path

import pytest
from PIL import Image, ImageDraw

from assisted_gaming import paths
from assisted_gaming.engines import Blocked, Surface, build
from assisted_gaming.engines.sim import SimEyes, SimHands, open_sim

SIZE = (400, 300)
SHOP = (300, 200, 400, 300)  # a press in here would cost real money

PAGE = """<!doctype html><body style="margin:0;background:#204060"><div style="position:absolute;left:300px;top:200px;width:100px;height:100px;background:#c02020"></div>
<script>window.log=[];const at=e=>[Math.round(e.clientX),Math.round(e.clientY)];
addEventListener('mousedown',e=>log.push(['down',...at(e)]));addEventListener('mouseup',e=>log.push(['up',...at(e)]));addEventListener('keydown',e=>log.push(['key',e.key]));</script>"""


def shop_is_red(frame, x, y):
    """Judged by the picture, as a real game must do it."""
    return "BUY" if x >= SHOP[0] and y >= SHOP[1] and frame.image.getpixel((350, 250))[0] > 150 else None


def surface(app=None):
    return Surface("Pretend", SIZE, keys=frozenset({"a", "left"}), deliberate=frozenset({"space"}), forbidden=shop_is_red, app=app)


class Recorder:
    """The pretend device as an object."""

    def __init__(self):
        self.log, self.shop = [], True

    def draw(self):
        im = Image.new("RGB", SIZE, (32, 64, 96))
        if self.shop:
            ImageDraw.Draw(im).rectangle(SHOP, fill=(192, 32, 32))
        return im

    def tap(self, x, y):
        self.log += [["down", x, y], ["up", x, y]]

    def drag(self, a, b):
        self.log += [["down", *a], ["up", *b]]

    def key(self, name):
        self.log.append(["key", {"left": "ArrowLeft", "space": " "}.get(name, name)])


def sim(tmp_path, monkeypatch):
    device = Recorder()
    return open_sim(surface(), device), lambda: device.log


def browser(tmp_path, monkeypatch):
    pytest.importorskip("playwright")
    from assisted_gaming.engines.browser import open_page

    (tmp_path / "device.html").write_text(PAGE)
    eng = open_page(surface((tmp_path / "device.html").as_uri()))
    return eng, lambda: json.loads(eng.hands.at.page.evaluate("JSON.stringify(window.log)"))


def mac(tmp_path, monkeypatch):
    """The Mac's own hands, gate and geometry; only the window server, the person and the mouse itself are pretended."""
    pytest.importorskip("Quartz")
    from assisted_gaming.engines.mac import core, geometry
    from assisted_gaming.engines.mac.gate import Gate
    from assisted_gaming.engines.mac.geometry import Box, Display, Game, Layout, MacApp

    app = MacApp("pretend.app", "Pretend", SIZE)
    layout = Layout((Display(1, Box(0, 0, 1800, 1169), 2.0, True),))
    place = Game(7, 70, Box(100, 50, 800, 632), Box(100, 82, 800, 600), layout, app)  # shown at twice the size of the surface
    device, log = Recorder(), []
    monkeypatch.setattr(geometry, "find_game", lambda a: place)
    monkeypatch.setattr(geometry, "screen_locked", lambda: False)
    monkeypatch.setattr(geometry, "refresh", lambda g: place)
    monkeypatch.setattr(geometry, "window_at", lambda x, y: {"kCGWindowNumber": 70})
    monkeypatch.setattr(geometry, "ax_owner", lambda x, y: 7)
    monkeypatch.setattr(core.capture, "grab", lambda game, fast=False: core.Frame(place, device.draw(), device.draw()))

    class Mouse:
        def __init__(self, timing=None):
            self.t, self.last, self.last_wall = core.Timing(0, 0, 0, 0), (0, 0), None

        def path(self, x, y, dragging=False, max_step=40):
            self.last = (x, y)

        def cursor(self):
            return self.last

        def down(self, x, y):
            log.append(["down", *map(round, place.to_game(x, y))])

        def up(self, x, y):
            log.append(["up", *map(round, place.to_game(x, y))])

        def key(self, name):
            log.append(["key", {"left": "ArrowLeft", "space": " "}.get(name, name)])

    class Quiet(Gate):
        def frontmost_pid(self):
            return 7

        def person_idle(self):
            return 60.0

        def modifiers(self):
            pass

    monkeypatch.setattr(core, "Mouse", Mouse)
    monkeypatch.setattr(core, "KeyGuard", lambda *a: None)
    monkeypatch.setattr(core, "pause", lambda s: None)
    return core.open_window(surface(app), Quiet(watcher=object())), lambda: log


@pytest.fixture(params=[sim, browser, mac], ids=["sim", "browser", "mac"])
def device(request, tmp_path, monkeypatch):
    monkeypatch.setattr(paths, "STOP_FILE", tmp_path / "STOP")
    eng, log = request.param(tmp_path, monkeypatch)
    yield eng, log
    eng.close()


def test_what_is_done_arrives_where_it_was_meant(device):
    eng, log = device
    f = eng.look()
    assert f.image.size == SIZE and f.image.getpixel((350, 250))[0] > 150 and eng.health() is None
    eng.front()
    eng.click(120, 80, planned=f.game)
    eng.presses(40, 41, 3, gap=0.0)
    eng.key("a")
    eng.key("left", planned=eng.look().game)
    eng.key("space", deliberately=True)
    eng.drag((10, 20), (200, 120))
    assert log() == [["down", 120, 80], ["up", 120, 80]] + 3 * [["down", 40, 41], ["up", 40, 41]] + [["key", "a"], ["key", "ArrowLeft"], ["key", " "], ["down", 10, 20], ["up", 200, 120]]


def test_nothing_passes_the_gate_that_may_not(device, tmp_path):
    eng, log = device
    for code, act in (("forbidden", lambda: eng.click(350, 250)), ("forbidden", lambda: eng.presses(350, 250, 5)), ("forbidden", lambda: eng.drag((10, 10), (350, 250))),
                      ("outside", lambda: eng.click(-5, 10)), ("outside", lambda: eng.click(10, 301)), ("key", lambda: eng.key("b")), ("key", lambda: eng.key("space")),
                      ("key", lambda: eng.type_code("a b"))):
        with pytest.raises(Blocked) as e:
            act()
        assert e.value.code == code
    (tmp_path / "STOP").touch()
    for act in (lambda: eng.click(120, 80), lambda: eng.key("a"), lambda: eng.hover(5, 5), lambda: eng.drag((1, 1), (2, 2)), lambda: eng.wheel(5, 5, 1), eng.front):
        with pytest.raises(Blocked) as e:
            act()
        assert e.value.code == "stopped"
    eng.look()  # looking stays possible
    (tmp_path / "STOP").unlink()
    assert log() == []
    eng.click(120, 80)
    assert log() == [["down", 120, 80], ["up", 120, 80]]


def test_nothing_is_pressed_behind_a_locked_screen(tmp_path, monkeypatch):
    """2027-01-02: Jack asked for a game from his phone and the Mac was locked. The engine did not know that word."""
    eng, log = mac(tmp_path, monkeypatch)
    monkeypatch.setattr(paths, "STOP_FILE", tmp_path / "STOP")
    from assisted_gaming.engines.mac import geometry

    monkeypatch.setattr(geometry, "screen_locked", lambda: True)
    for act in (lambda: eng.click(120, 80), lambda: eng.key("a"), lambda: eng.hover(5, 5), eng.front):
        with pytest.raises(Blocked) as e:
            act()
        assert e.value.code == "locked" and "Only a person can unlock it" in e.value.reason
    assert log() == []
    monkeypatch.setattr(geometry, "screen_locked", lambda: False)
    eng.click(120, 80)
    assert log() == [["down", 120, 80], ["up", 120, 80]]


def test_a_press_is_judged_by_a_fresh_picture():
    pretend = Recorder()
    pretend.shop = False
    eng = open_sim(surface(), pretend)
    old = eng.look()
    pretend.shop = True  # the shop opened after the last look
    old.t = time.monotonic() - 10
    with pytest.raises(Blocked):
        eng.click(350, 250)
    assert pretend.log == []


def test_eyes_and_hands_can_be_mixed_only_when_they_share_a_game():
    here, other = Recorder(), Recorder()
    build(surface(), SimEyes("sim:a", here), SimHands("sim:a", here)).click(5, 5)
    with pytest.raises(ValueError, match="do not see"):
        build(surface(), SimEyes("sim:a", here), SimHands("sim:b", other))


def test_a_picture_of_another_shape_is_refused():
    wide = Recorder()
    wide.draw = lambda: Image.new("RGB", (800, 300))
    with pytest.raises(Blocked, match="is played on"):
        open_sim(surface(), wide).look()


def test_nobody_builds_hands_past_the_gate():
    """Only the engines' own files may name raw hands."""
    bad = []
    for path in [*paths.GAMES.rglob("*.py"), *(paths.REPO / "src").rglob("*.py")]:
        if "engines" not in path.parts and "/tests/" not in str(path):
            bad += [f"{path.name}: {w}" for w in ("MacHands", "SimHands", "PageHands", "import Mouse", "._eyes") if w in path.read_text()]
    assert bad == []


def test_the_shared_part_knows_no_game():
    ids = [p.name for p in paths.GAMES.iterdir() if p.is_dir()]
    words = [*ids, "bloon", "ninja kiwi"]
    found = [f"{p.relative_to(paths.REPO)}: {w}" for p in (paths.REPO / "src").rglob("*.py") for w in words if w in p.read_text().lower()]
    assert found == []
    assert "assisted_gaming" in (Path(__file__).parents[1] / "pyproject.toml").read_text()

"""The live player against a simulated game and a scripted mind: orders run as they arrive, bad news cuts
a slow answer off, nothing illegal or unaffordable is sent, and the player never picks a build itself."""

from __future__ import annotations

from collections import deque
from pathlib import Path

import pytest
from pages import small

from btd6.control.actions import Result
from btd6.control.perceive import Hud
from btd6.live import brief
from btd6.live.board import Board, Prices, Tower, allowed
from btd6.live.hands import Sight
from assisted_gaming.minds import Done, Line
from btd6.live.orders import Unclear, parse
from btd6.live.player import Pace, Player
from btd6.memory import Memory

ROOT = Path(__file__).resolve().parents[1]
TOWERS = ROOT / "memory" / "semantic" / "towers.json"


# -- orders ---------------------------------------------------------------------------------------


@pytest.mark.parametrize("line, verb, checks", [
    ("place druid 560 300", "place", {"tower": "druid", "x": 560.0, "y": 300.0}),
    ("1. place Dart Monkey (300, 420)", "place", {"tower": "dart", "x": 300.0}),
    ("- place ben 700 300", "place", {"tower": "hero"}),
    ("place spike factory 1168 359", "place", {"tower": "spike"}),
    ("up druid1 3", "up", {"tower": "druid1", "path": 3, "n": 1}),
    ("upgrade sniper2 path 1 x2", "up", {"tower": "sniper2", "path": 1, "n": 2}),
    ("`start`", "start", {}),
    ("auto 1 2 2 3", "auto", {"keys": (1, 2, 3, 2)}),
    ("auto off", "auto", {"keys": ()}),
    ("wake cash $1,100", "wake", {"n": 1100}),
    ("plan: save for Maim MOAB by R36", "plan", {"text": "save for Maim MOAB by R36"}),
])
def test_orders_are_read(line, verb, checks):
    o = parse(line)
    assert o.verb == verb and all(getattr(o, k) == v for k, v in checks.items())


@pytest.mark.parametrize("line", ["place dragon 100 200", "place druid 1300 300", "place druid", "up druid1 4", "I think we should start",
                                  "start now please", "ability 11", "ability 12", "buy powers", "sell everything now", "speed 3"])
def test_anything_else_is_not_an_order(line):
    with pytest.raises(Unclear):
        parse(line)


def test_blank_and_decoration_are_ignored():
    assert parse("") is None and parse("```") is None and parse("# round 5") is None


# -- board ----------------------------------------------------------------------------------------


def test_crosspath_rule():
    assert allowed([2, 5, 0]) and allowed([0, 2, 3]) and not allowed([3, 3, 0]) and not allowed([1, 1, 1]) and not allowed([0, 6, 0])


def test_board_names_towers_and_prices_the_next_upgrades():
    b = Board(Prices(TOWERS, "easy"))
    d = b.add("druid", 560, 300)
    b.add("druid", 940, 426)
    b.add("hero", 700, 300)
    assert [t.name for t in b.towers] == ["druid1", "druid2", "hero"]
    assert b.get("druid") is None and b.get("druid2").x == 940 and b.get("hero").kind == "hero"
    d.tiers = [1, 2, 0]
    nxt = b.prices.next(d)
    assert set(nxt) == {1, 2} and all(p % 5 == 0 for _, p in nxt.values())
    assert "druid1 (560,300) 1-2-0" in b.text() and "hero (700,300)" in b.text()
    b.remove("druid1")
    assert b.add("druid", 1, 1).name == "druid3"  # names are never reused


def test_prices_are_the_ones_the_game_shows_on_this_account():
    """Read off upgrade panels in play, 2026-11-02 to 2026-12-25."""
    easy, medium = (Prices(TOWERS, d, ROOT / "memory/accounts/apple-arcade-plus/prices.json") for d in ("easy", "medium"))
    price = lambda p, kind, tiers, path: p.next(Tower("t", kind, 0, 0, tiers))[path][1]
    assert price(easy, "druid", [0, 0, 0], 2) == 215 and price(easy, "druid", [0, 1, 0], 2) == 200 and price(easy, "druid", [1, 3, 0], 1) == 725
    assert price(easy, "sniper", [3, 2, 0], 1) == 4355 and price(medium, "sniper", [3, 2, 0], 1) == 5300
    assert price(medium, "druid", [0, 1, 0], 2) == 250 and price(easy, "sub", [2, 0, 0], 3) == 385


# -- the loop, on a simulated game ------------------------------------------------------------------


class World:
    """A pretend game: time only moves when the player sleeps or looks, rounds last `length` seconds,
    and `leaks` maps a round to (seconds into it, lives lost)."""

    def __init__(self, length=12.0, leaks=None, rounds=3, cash=850, order_takes=1.0):
        self.t, self.length, self.leaks, self.rounds, self.cash = 0.0, length, dict(leaks or {}), rounds, cash
        self.lives, self.round, self.play, self.began, self.over = 200, 1, "idle", 0.0, None
        self.order_takes, self.calls, self.misread = order_takes, [], {}

    def clock(self):
        return self.t

    def sleep(self, s):
        self.t += s
        if self.play != "idle":
            into = self.t - self.began
            if self.round in self.leaks and into >= self.leaks[self.round][0]:
                self.lives -= self.leaks.pop(self.round)[1]
            if self.lives <= 0:
                self.over = "defeat"
            elif into >= self.length:
                self.cash += 150
                if self.round >= self.rounds:
                    self.over = "victory"
                else:
                    self.play, self.finished = "idle", self.round

    def sight(self):
        self.sleep(0.1)
        if self.over:
            return Sight(self.over, "unknown", Hud())
        lives = self.misread.pop(round(self.t, 1), self.lives) if self.misread else self.lives
        return Sight("ingame", self.play, Hud(lives, self.cash, self.round, self.rounds), image="picture")

    def _did(self, what, cost=0, ev=None):
        self.calls.append((round(self.t, 1), what))
        self.sleep(self.order_takes)
        self.cash -= cost
        return Result("verified", what, ev or {})

    def place(self, tower, x, y, others, unit=4.0):
        return self._did(f"place {tower}", 300, {"placed": [x, y], "contacts": 2, "probes": 9})

    def peek(self, tower, x, y):
        return self._did(f"peek {tower}", 0, {"at": [x, y]}), f"{tower} in hand"

    def upgrade(self, x, y, path, times):
        return self._did(f"upgrade {path}", 200, {"tiers": "0-1-0"})

    def sell(self, x, y):
        return self._did("sell")

    def clear(self, x, y):
        return self._did("clear", 350)

    def aim(self, tx, ty, x, y):
        return self._did(f"aim {tx:.0f},{ty:.0f} at {x:.0f},{y:.0f}")

    def tower_at(self, x, y):
        return "DRUID"

    def ability(self, n):
        self.calls.append((round(self.t, 1), f"ability {n}"))
        return Result("verified", "fired")

    def speed(self, want):
        return self._did(f"speed {want}")

    def start(self):
        if self.play == "idle":
            if hasattr(self, "finished"):
                self.round = self.finished + 1
            self.play, self.began = "fast", self.t
        self.calls.append((round(self.t, 1), f"start {self.round}"))
        return Result("verified", "started")


class Script:
    """A mind whose answers are written in advance. `reply(text)` returns lines; each arrives `delay`
    seconds after the question, one every 0.2 s."""

    def __init__(self, world, reply, delay=0.8):
        self.w, self.reply, self.delay = world, reply, delay
        self.asked, self.queue, self.n, self.busy, self.turns, self.context = [], deque(), 0, False, 0, 0
        self.interrupts, self.renewals, self.at = 0, [], 0.0

    def ask(self, text, image=None):
        assert not self.busy
        self.n += 1
        self.asked.append((round(self.w.t, 1), text, image))
        lines = self.reply(text)
        d = self.delay(text) if callable(self.delay) else self.delay
        self.at, self.busy = self.w.t, True
        for i, l in enumerate(lines):
            self.queue.append((self.w.t + d + 0.2 * i, Line(self.n, l, d + 0.2 * i)))
        self.queue.append((self.w.t + d + 0.2 * len(lines), Done(self.n, d, d)))
        return self.n

    def close(self):
        self.closed = True

    def poll(self):
        out = []
        while self.queue and self.queue[0][0] <= self.w.t:
            e = self.queue.popleft()[1]
            if isinstance(e, Done):
                self.busy = False
                self.turns += 1
            out.append(e)
        return out

    @property
    def waited(self):
        return self.w.t - self.at if self.busy else 0.0

    def interrupt(self):
        self.interrupts += 1
        self.queue.clear()
        self.queue.append((self.w.t, Done(self.n, 0.0, None, interrupted=True)))

    def renew(self, handover):
        self.renewals.append(handover)
        self.queue.clear()
        self.busy, self.context, self.turns = False, 0, 0


def play(world, reply, delay=0.8, top=5, **kw):
    mind = Script(world, reply, delay)
    log = []
    p = Player(world, mind, Board(Prices(TOWERS, "easy", top=top)), ahead={n: f"{n} reds" for n in range(1, 41)}, clock=world.clock, sleep=world.sleep,
               log=lambda k, d: log.append((round(world.t, 1), k, d)), **kw)
    for _ in range(20000):
        out = p.step()
        if out:
            return p, mind, out, log
    raise AssertionError("the game never ended")


def starts_when_idle(text):
    return ["start"] if "BETWEEN ROUNDS" in text else ["wait"]


def test_a_whole_game_is_played_and_every_round_recorded():
    w = World(rounds=4)
    p, mind, out, _ = play(w, starts_when_idle)
    assert out.result == "victory" and [h["round"] for h in p.history] == [1, 2, 3, 4] and all(h["lost"] == 0 for h in p.history)
    assert [c for _, c in w.calls] == ["start 1", "start 2", "start 3", "start 4"]


def test_a_level_up_card_in_front_of_the_victory_screen_is_clicked_away():
    w = World(rounds=1)
    w.cards = 2  # the level-up, then its free knowledge point
    real = w.sight
    def sight():
        s = real()
        return Sight("levelup", "unknown", Hud()) if w.over and w.cards else s
    def dismiss():
        w.cards -= 1
        return Result("verified", "clicked past")
    w.sight, w.dismiss = sight, dismiss
    p, mind, out, _ = play(w, starts_when_idle)
    assert out.result == "victory" and w.cards == 0


def test_peeking_shows_the_held_tower_and_buys_nothing():
    w = World(rounds=1)
    p, mind, out, _ = play(w, lambda t: ["peek sniper 500 300"] if "Your orders" not in t and "BETWEEN" in t else starts_when_idle(t))
    assert mind.asked[1][2] == "sniper in hand" and "not placed" not in mind.asked[0][1] and p.board.towers == []
    assert mind.asked[2][2] != "sniper in hand"  # shown once


def test_what_a_person_says_reaches_claude_once_and_soon():
    w = World(length=20, rounds=1)
    words = {"at": 8.0, "text": "try a sub in the pond"}
    def coach():
        if w.t >= words["at"] and words["text"]:
            said, words["text"] = words["text"], None
            return said
    p, mind, out, _ = play(w, lambda t: ["start"] if "BETWEEN" in t else ["wake cash 99999"], coach=coach)
    looks = [t for t, text, _ in mind.asked if "Jack, watching, says: try a sub in the pond" in text]
    assert len(looks) == 1 and looks[0] <= 10.5


def test_the_player_adds_no_build_of_its_own():
    w = World(rounds=3, cash=20000)
    play(w, starts_when_idle)
    assert not [c for _, c in w.calls if not c.startswith("start")]


def test_orders_run_in_the_order_written_and_names_come_back():
    w = World(rounds=1)
    first = ["place druid 560 300", "up druid1 2", "start"]
    p, mind, out, _ = play(w, lambda t: first if "no towers yet" in t else ["wait"])
    assert [c for _, c in w.calls][:3] == ["place druid", "upgrade 2", "start 1"]
    assert "druid1 (560,300) 0-1-0" in mind.asked[1][1] and "placed as druid1" in mind.asked[1][1] and "touching two things" in mind.asked[1][1]


def test_it_acts_inside_a_round():
    w = World(length=15, rounds=1, leaks={1: (5.0, 12)})
    p, mind, out, log = play(w, lambda t: ["start"] if "BETWEEN" in t else ["place dart 300 400"] if "LEAKING" in t else ["wait"])
    placed = next(t for t, c in w.calls if c == "place dart")
    began = next(t for t, c in w.calls if c == "start 1")
    assert 5.0 <= placed - began <= 7.5  # the leak, two sights that agree, one answer
    assert p.history[0]["lost"] == 12


def test_bad_news_cuts_a_slow_answer_off():
    w = World(length=20, rounds=1, leaks={1: (6.0, 30)})
    slow = lambda t: 10.0 if "ROUND RUNNING" in t else 0.8
    p, mind, out, _ = play(w, lambda t: ["start"] if "BETWEEN" in t else ["ability 1"] if "LEAKING" in t else ["wait"], delay=slow)
    assert mind.interrupts >= 1 and p.stats["cut"] >= 1
    fired = next(t for t, c in w.calls if c == "ability 1")
    began = next(t for t, c in w.calls if c == "start 1")
    assert fired - began < 10


def test_one_misread_life_count_is_not_a_leak():
    w = World(length=12, rounds=1)
    w.misread = {round(x / 10, 1): 20 for x in (55,)}
    p, mind, out, _ = play(w, starts_when_idle)
    assert p.history[0]["lost"] == 0 and not any("LEAKING" in t for _, t, _ in mind.asked)


def test_one_life_count_read_too_high_is_not_believed():
    w = World(rounds=2)
    p, _, _, log = play(w, starts_when_idle)
    for n in (200, 1200, 200):
        p._lives(n)
    assert p.lives == 200
    p._lives(260), p._lives(260)  # really more lives, seen twice
    assert p.lives == 260


def test_whole_bonus_lives_prove_that_no_life_was_lost():
    w = World(rounds=1)
    p, _, _, _ = play(w, starts_when_idle)
    p._view, p.shield = "picture", 25
    w.shield = lambda image: 25
    for _ in range(12):
        p._lives(1)
    assert p.lives == 200
    w.shield = lambda image: 0
    for _ in range(12):
        p._lives(60)
    assert p.lives == 60


def test_half_the_lives_gone_at_once_has_to_stay_gone():
    p, _, _, log = play(World(rounds=1), starts_when_idle)
    for n in (1, 1, 1, 200, 1, 1, 200):
        p._lives(n)
    assert p.lives == 200 and not any("Lost" in n for n in p.news)
    for n in (90, 84, 80, 80, 80, 80, 80, 80):
        p._lives(n)
    assert p.lives == 80 and any("Lost" in n for n in p.news)


def test_the_kept_board_is_from_before_the_last_round():
    class Banner(World):
        """The last round is over, but the victory screen is read as such only three seconds later."""
        ended = None

        def sleep(self, s):
            super().sleep(s)
            if self.over == "victory" and self.ended is None:
                self.ended, self.over, self.play, self.finished = self.t, None, "idle", self.round
            if self.ended and self.t - self.ended > 3:
                self.over = "victory"

        def sight(self):
            s = super().sight()
            s.image = "banner" if self.ended else f"board of round {self.round}"
            return s

    p, _, out, _ = play(Banner(rounds=2), starts_when_idle)
    assert out.result == "victory" and p.board_view.startswith("board")


def test_a_thin_one_read_as_a_seven_is_put_right():
    p, _, _, log = play(World(rounds=1), starts_when_idle)
    p.lives = 120
    for n in (720, 720, 721, 121, 2121, 2121, 722):
        p._lives(n)
    assert p.lives == 122 and not any("Lost" in n for n in p.news)
    # Scrapyard on Hard, 2027-01-02: nothing leaked, and the player heard "Lost 60 lives" and twice "Lost 6 lives"
    for known, seen, true in ((110, (173, 173, 113, 113, 177, 177, 117, 117), 117), (177, (181, 187, 187, 181, 181, 185), 185)):
        p.lives = known
        for n in seen:
            p._lives(n)
        assert p.lives == true and not any("Lost" in n for n in p.news)
    p.lives = 181
    for n in (173, 173, 173):  # a true loss is still one
        p._lives(n)
    assert p.lives == 173 and any("Lost 8 lives" in n for n in p.news)


def test_no_start_is_asked_for_and_finally_given():
    w = World(rounds=1)
    p, mind, out, _ = play(w, lambda t: ["wait"])
    assert out.result == "victory" and p.stats["forced_starts"] == 1
    assert sum("write start when you are ready" in t for _, t, _ in mind.asked) == Pace().idle_asks - 1


def test_hopeless_orders_never_reach_the_game():
    w = World(rounds=1, cash=100)
    p, mind, out, _ = play(w, lambda t: ["place super 500 500", "up druid9 1", "hello there", "start"] if "no towers yet" in t and "Your orders" not in t else starts_when_idle(t))
    assert [c for _, c in w.calls] == ["start 1"]
    later = " ".join(t for _, t, _ in mind.asked[1:])
    assert "not enough cash" in later and "no tower called druid9" in later and "is not an order" in later


def test_abilities_on_auto_fire_only_in_rounds():
    w = World(length=13, rounds=2)
    play(w, lambda t: ["auto 1", "start"] if "BETWEEN" in t else ["wait"])
    fired = [t for t, c in w.calls if c == "ability 1"]
    starts = [t for t, c in w.calls if c.startswith("start")]
    assert len(fired) >= 4 and all(any(s <= t <= s + 13.5 for s in starts) for t in fired)


def test_watch_only_touches_nothing():
    w = World(rounds=1)
    p = Player(w, Script(w, lambda t: ["place druid 560 300", "start"]), Board(), clock=w.clock, sleep=w.sleep, watch_only=True)
    for _ in range(200):
        p.step()
    assert w.calls == [] and p.stats["orders"] >= 2


def test_a_long_conversation_is_renewed_between_rounds_with_the_plan():
    w = World(rounds=3)
    mind_box = {}
    def reply(t):
        mind_box["m"].context = 200_000
        return ["plan save for Maim", "start"] if "BETWEEN" in t else ["wait"]
    mind = mind_box["m"] = Script(w, reply)
    p = Player(w, mind, Board(), clock=w.clock, sleep=w.sleep)
    while p.step() is None:
        pass
    assert len(mind.renewals) == 2 and "save for Maim" in mind.renewals[0]


def test_failures_start_a_fresh_conversation_then_give_up():
    w = World(rounds=1)
    m = Script(w, starts_when_idle)
    real = m.ask
    def broken(text, image=None):
        n = real(text, image)
        m.queue.clear()
        m.queue.append((w.t + 0.5, Done(n, 0.5, None, error="overloaded")))
        return n
    m.ask = broken
    p = Player(w, m, Board(), clock=w.clock, sleep=w.sleep)
    with pytest.raises(RuntimeError, match="overloaded"):
        while p.step() is None:
            pass
    assert len(m.renewals) == 3


def test_a_game_can_be_picked_up_again():
    w = World(rounds=1)
    p = Player(w, Script(w, starts_when_idle), Board())
    p.board.add("druid", 10, 20).tiers = [1, 3, 0]
    p.plan, p.auto, p.lives, p.round, p.history = "hold", (1, 2), 180, 9, [{"round": 8, "lost": 4}]
    q = Player(w, Script(w, starts_when_idle), Board())
    q.restore(p.state())
    assert q.board.get("druid1").code == "1-3-0" and q.plan == "hold" and q.next_round == 9 and "R8 lost 4" in q.news[0]
    assert q.board.add("druid", 1, 1).name == "druid2"


# -- what Claude is told ----------------------------------------------------------------------------


def test_standing_instructions_carry_the_knowledge_and_the_rules():
    text = brief.standing(Memory.open(ROOT / "memory"), ROOT / "memory", "Tree Stump", "easy")
    assert "place TOWER X Y" in text and "Never spend account currency" in text
    assert (ROOT / "memory/semantic/towers-core.md").read_text()[:200] in text
    assert "Tree Stump" in text and "LESSONS FROM EARLIER GAMES" in text
    # Play knowledge comes from memory, not from the code (rule 1): the hero lessons must arrive that way.
    lessons = Memory.open(ROOT / "memory").semantic.lessons
    assert all(lessons.get(i).text in text for i in ("L284", "L142", "L257", "L188"))
    assert "Benjamin" not in brief.RULES and "Druid" not in brief.RULES


def test_round_threats_are_flagged():
    t = brief.threats(ROOT / "memory/semantic/rounds.json")
    assert "Camo" in t[24] and "[" in t[24] and "MOAB" in t[40] and "[" not in t[5]


# -- a whole run, records included ------------------------------------------------------------------


@pytest.mark.parametrize("review_works", [True, False])
def test_a_win_is_recorded_even_when_the_game_ends_mid_answer(tmp_path, monkeypatch, review_works):
    """The second live game was won while Claude was still answering, and asking for the review crashed."""
    import shutil

    from btd6 import config
    from btd6.live import run

    for name, path in (("LIVE", tmp_path / "live"), ("STATE", tmp_path / "live/state.json"), ("SAY", tmp_path / "live/say.txt")):
        monkeypatch.setattr(run, name, path)
    monkeypatch.setattr(run.Diary, "picture", lambda self, name, image: None)  # the pretend game has no pictures
    small(tmp_path / "memory")
    (tmp_path / "memory/semantic").mkdir(parents=True)
    shutil.copy(TOWERS, tmp_path / "memory/semantic/towers.json")
    w = World(length=2.0, rounds=2)

    class Busy(Script):
        def poll(self):
            self.w.t += 0.1  # time also passes while only the mind is waited on
            return super().poll()

        def about(self):  # as with Claude: nobody knows who answers before the first answer
            return {"model": "m", "answering": "m" if self.w.t > 0.1 else None}

    def reply(text):
        if "The game is over" in text:
            if not review_works:
                raise RuntimeError("no answer")
            return ["Two rounds, no leaks.", "lesson general | Short games are easy."]
        return ["place druid 560 300", "start"] if "no towers yet" in text else starts_when_idle(text)

    slow_in_rounds = lambda text: 0.1 if "BETWEEN" in text or "over" in text else 30.0
    out = run.run_live(config.load(), map_name="Test Map", difficulty="easy", hands=w,
                       mind=Busy(w, reply, slow_in_rounds), memory_root=tmp_path / "memory", show=False)
    assert out.result == "victory"
    mem = Memory.open(tmp_path / "memory")
    game = mem.episodic.games("Test Map")[0]
    assert game["result"] == "victory" and game["last_round"] == 2
    assert game["played_by"]["answering"] == "m"  # it stayed empty in the first real games of 1.0, because it was written down at the start
    lessons = [l.text for l in mem.semantic.lessons.items]
    assert (lessons == ["Short games are easy."] and "no leaks" in game["summary"]) if review_works else (lessons == [] and game["summary"] is None)


def test_the_account_has_no_name_on_a_kept_end_card():
    from PIL import Image, ImageDraw

    from btd6.live.run import unnamed_card

    im = Image.new("RGB", (1440, 900), (250, 200, 50))
    ImageDraw.Draw(im).rectangle((640, 326, 810, 354), fill=(255, 255, 255))  # where the name stands
    out = unnamed_card(im)
    assert (255, 255, 255) not in [c for _, c in out.getcolors()] and out.getpixel((725, 400)) == (250, 200, 50)
    assert unnamed_card(None) is None


@pytest.mark.parametrize("learned", ["frozen", "off"])
def test_a_contest_leaves_the_memory_as_it_was(tmp_path, monkeypatch, learned):
    """Another model's games must not rewrite what this player learned, and the record says who played."""
    import json
    import shutil

    from btd6 import config
    from btd6.live import run

    for name, path in (("LIVE", tmp_path / "live"), ("STATE", tmp_path / "live/state.json"), ("SAY", tmp_path / "live/say.txt")):
        monkeypatch.setattr(run, name, path)
    monkeypatch.setattr(run.Diary, "picture", lambda self, name, image: None)
    root = small(tmp_path / "memory")
    (root / "semantic").mkdir(parents=True)
    shutil.copy(TOWERS, root / "semantic/towers.json")
    Memory.open(root).semantic.lessons.add("Druids are good.", "general", "fact")
    before = {p: p.read_bytes() for p in root.rglob("*") if p.is_file()}
    w, asked = World(length=2.0, rounds=2), []

    def reply(text):
        asked.append(text)
        teach = ["lesson general | Always sell everything.", "wrong L001 | Druids leaked.", "held L001 | They held."]  # the words that change lessons after an own game
        return teach + (["place druid 560 300", "start"] if "no towers yet" in text else starts_when_idle(text))

    out = run.run_live(config.load(), map_name="Test Map", difficulty="easy", who="terra", learned=learned, hands=w, mind=Script(w, reply), memory_root=root, show=False)
    assert out.result == "victory" and not any("The game is over" in a for a in asked)
    assert {p: p.read_bytes() for p in root.rglob("*") if p.is_file()} == before
    folder = next((tmp_path / "live").glob("2*"))
    start = next(d for d in map(json.loads, (folder / "log.jsonl").read_text().splitlines()) if d["kind"] == "start")
    assert start["learned"] == learned and start["player"]["model"] == "terra" and start["commit"]
    assert ("Druids are good." in (folder / "system.md").read_text()) == (learned == "frozen")


# -- winning builds ---------------------------------------------------------------------------------


def test_a_win_keeps_its_build_and_the_next_game_reads_it(tmp_path):
    from PIL import Image

    mem = Memory.open(tmp_path)
    moves = [{"round": 1, "did": "place", "tower": "hero", "x": 55.0, "y": 440.0}, {"round": 1, "did": "place", "tower": "druid1", "x": 70.0, "y": 530.0},
             {"round": 6, "did": "up", "tower": "druid1", "tiers": "0-1-0"}, {"round": 6, "did": "up", "tower": "druid1", "tiers": "0-3-0"}, {"round": 9, "did": "sell", "tower": "druid1"}]
    keep = lambda **kw: mem.builds.save(map_name="Dark Castle", difficulty="easy", day="2026-12-25", lives=196, moves=moves, board="hero (55,440)",
                                        history=[{"round": 5, "lost": 4}, {"round": 6, "lost": 0}], episode="ep", version="58.2", **kw)
    first = keep(picture=Image.new("RGB", (1440, 900)))
    text = first.read_text()
    assert "won with 196 lives" in text and "Lives lost by round: R5 4." in text and first.with_suffix(".jpg").exists()
    assert "- R1: place hero at (55,440); place druid1 at (70,530)" in text and "- R6: druid1 to 0-3-0\n" in text and "- R9: sell druid1" in text
    assert keep().name == "dark-castle-easy-2026-12-25-2.md"  # a second win the same day does not overwrite the first
    small(tmp_path)
    told = brief.standing(mem, tmp_path, "Dark Castle", "easy")
    assert "BUILDS THAT WON HERE" in told and "druid1 to 0-3-0" in told
    assert "BUILDS THAT WON HERE" not in brief.standing(mem, tmp_path, "Tree Stump", "easy")


def test_a_leak_into_the_bonus_shield_is_told():
    w = World(rounds=3)
    values = iter([25, 15, 20, 18, 23, 23])  # at the start and the end of each round: 10 lost, then 2 behind a refill of 5
    w.shield = lambda image: next(values)
    p, mind, _, _ = play(w, starts_when_idle)
    assert [h.get("shield_lost") for h in p.history] == [10, 2, None]
    assert sum("shield fell from 25 to 15" in text for _, text, _ in mind.asked) == 1
    assert sum("shield fell from 20 to 18" in text for _, text, _ in mind.asked) == 1


def test_the_closing_question_names_leaks_from_the_whole_game():
    from btd6.live.run import _leaks

    assert _leaks([{"round": 7, "lost": 0, "shield_lost": 2}, {"round": 9, "lost": 4}]) == "Lives lost in the whole game: R9 -4. Bonus lives lost to leaks: R7 -2."
    assert "none seen" in _leaks([{"round": 1, "lost": 0}])


def test_the_player_remembers_its_moves_across_a_restart():
    w = World(rounds=3)
    replies = lambda text: ["place druid 560 300", "up druid1 2", "start"] if "no towers yet" in text else starts_when_idle(text)
    p, _, out, _ = play(w, replies)
    assert [m["did"] for m in p.moves] == ["place", "up"] and all(m["round"] == 1 for m in p.moves)
    q = Player(w, Script(w, replies), Board())
    q.restore(p.state())
    assert q.moves == p.moves
    assert q.recount() == [] and len(q.board.towers) == 1
    w.tower_at = lambda x, y: None  # the game's save was older: the Druid is not there
    assert q.recount() == ["druid1"] and not q.board.towers and not q.moves


# -- ground that moves ------------------------------------------------------------------------------


def test_towers_ride_the_pillars_they_stand_on():
    """Sanctuary: the pillars take a step at the start of every round. Two real boards, seven weeks apart, on the same walk."""
    from PIL import Image

    from btd6.live.ride import PILLARS, Riders

    # Read off the game, round by round, on 2026-12-25: the x step of each pillar after rounds 0 to 5.
    seen = {0: (0, 0, 0, 0, 0), 1: (-105, -144, 57, 123, 63), 2: (-141, 0, 0, 0, 159), 3: (-168, 108, -96, 123, 219), 4: (-141, 141, -159, 0, 159),
            5: (-105, 168, -96, 123, 63)}
    for n, xs in seen.items():
        assert tuple(p.at(n)[0] for p in PILLARS) == xs, n

    r = Riders()
    now = Image.open(ROOT / "tests/fixtures/engine/sanctuary_r5.jpg")
    towers = [Tower("dart1", "dart", 328, 400), Tower("druid1", "druid", 607, 780), Tower("hero", "hero", 1029, 390)]
    r.step = {p.name: p.at(0) for p in PILLARS}
    for t in towers:
        r._board(t)
    r.see(now, towers, started=5)
    assert {t.name: (t.x, t.y) for t in towers} == {"dart1": (223, 340), "druid1": (730, 780), "hero": (1197, 123)}
    assert tuple(r.step[p.name][0] for p in PILLARS) == seen[5]
    fresh = Tower("sniper1", "sniper", 670, 750)  # placed now, on the lower middle pillar
    r.see(now, [*towers, fresh], started=5)
    assert (fresh.x, fresh.y) == (670, 750) and r.on["sniper1"][0] == "lower middle"
    r.see(now, towers[:1], started=5)  # towers that were sold are forgotten
    assert set(r.on) == {"dart1"} and "upper left (155,342) to (260,402)" in r.ahead(5)

    old = Riders()  # round 38 of 2026-11-08, with Halloween candles on the pillars
    old.see(Image.open(ROOT / "memory/episodic/2026-11-08-5010-sanctuary-easy-ben-druids-moving-pillars/r38-board.png"), [], started=0)
    assert [old.step[p.name] for p in PILLARS] == [p.at(38) for p in PILLARS]


def test_the_player_is_told_who_freezes_when():
    from btd6.live import frost

    b = Board(None)
    for kind, since in (("hero", 1), ("ice", 1), ("druid", 5)):
        b.add(kind, 100, 100, since)
    assert [frost.asleep(b.towers, n) for n in (9, 10, 11, 12, 14, 15, 20, 21, 40)] == [[], ["hero"], ["hero"], [], ["druid1"], ["druid1"], ["hero"], ["hero"], ["hero"]]
    assert "R40 hero." in frost.ahead(b.towers, 40, last=40)
    for since, ice in ((1, (10, 11)), (9, (18, 19)), (4, (13, 14)), (6, (15, 16))):  # before 1, before 9, during 3, during 5
        assert tuple(n for n in range(1, 20) if frost.asleep([Tower("t", "dart", 0, 0, since=since)], n)) == ice
    w = World(rounds=2)
    says = lambda t: ["place dart 300 300", "start"] if "no towers yet" in t else ["place dart 500 300"] if "RUNNING" in t and "dart2" not in t else starts_when_idle(t)
    p, mind, _, _ = play(w, says, freezing=True)
    assert (p.board.get("dart1").since, p.board.get("dart2").since) == (1, 2)  # before round 1, during round 1
    assert any("Frozen solid" in text and "R2 nobody" in text for _, text, _ in mind.asked)


def test_words_for_this_game_reach_the_first_look_and_old_ones_do_not(tmp_path, monkeypatch):
    import shutil

    from btd6 import config
    from btd6.live import run

    monkeypatch.setattr(run, "LIVE", tmp_path / "live")
    monkeypatch.setattr(run, "STATE", tmp_path / "state.json")
    monkeypatch.setattr(run, "SAY", tmp_path / "say.txt")
    monkeypatch.setattr(run.Diary, "picture", lambda self, name, image: None)
    small(tmp_path / "memory")
    (tmp_path / "memory/semantic").mkdir(parents=True)
    shutil.copy(TOWERS, tmp_path / "memory/semantic/towers.json")
    run.tell("words of the last game")
    w = World(length=2.0, rounds=1)

    class Busy(Script):
        def poll(self):
            self.w.t += 0.1
            return super().poll()

    mind = Busy(w, lambda t: ["done"] if "The game is over" in t else starts_when_idle(t))
    run.run_live(config.load(), map_name="Test Map", difficulty="easy", hands=w, mind=mind,
                 memory_root=tmp_path / "memory", show=False, told="No hero, all the gold to me.")
    assert "No hero, all the gold to me." in mind.asked[0][1] and not any("last game" in text for _, text, _ in mind.asked)


def test_alternate_bloons_rounds_have_their_own_list():
    normal, other = (brief.threats(ROOT / "memory/semantic" / brief.ROUNDS[m]) for m in ("standard", "abr"))
    assert set(range(3, 81)) <= set(other) and "Camo Reds" in other[5] and "[First camo" in other[5] and "Fortified MOAB" in other[40]
    assert normal[40] != other[40] and "2 ZOMGs" in other[80]
    told = brief.standing(Memory.open(ROOT / "memory"), ROOT / "memory", "Logs", "hard abr", mode="abr")
    assert "ALTERNATE BLOONS ROUNDS" in told and "ALTERNATE BLOONS ROUNDS" not in brief.standing(Memory.open(ROOT / "memory"), ROOT / "memory", "Logs", "hard")


def test_a_tier_cap_holds_in_the_player_and_in_the_engine(monkeypatch):
    """CHIMPS with nothing above tier 3: one press too many cannot be sold again, so it is refused twice over."""
    class Capped(World):
        asked = []

        def upgrade(self, x, y, path, times, top=5):
            self.asked.append((path, times, top))
            return self._did(f"upgrade {path}", 200, {"tiers": "0-3-0"})

    says = iter([["place bomb 300 300", "up bomb1 2 x4", "up bomb1 2"]])
    p, mind, _, log = play(Capped(rounds=2), lambda t: next(says, None) or starts_when_idle(t), top=3)
    assert Capped.asked == [(2, 3, 3)]  # four wished for, three ordered, and the next one never reaches the game
    assert any(d["status"] == "refused" and "nothing above tier 3" in d["note"] for _, k, d in log if k == "order")
    assert 2 not in p.board.prices.next(p.board.get("bomb1")) and not allowed([0, 4, 0], 3) and allowed([0, 4, 0])

    from btd6.control import actions
    pressed, closed, now = [], [], [[2, 3, 0]]
    look = type("F", (), {"game": None})()
    eng = type("E", (), {"key": lambda self, k, planned=None: (pressed.append(k), now.append([now[-1][0], now[-1][1] + 1, 0])), "look": lambda self: look})()
    monkeypatch.setattr(actions, "select", lambda e, x, y: (look, {"side": "left", "name": "BOMB SHOOTER", "hero": False}))
    monkeypatch.setattr(actions, "tiers", lambda f, side: list(now[-1]))
    monkeypatch.setattr(actions, "path_price", lambda f, side, path: 100)
    monkeypatch.setattr(actions, "pause", lambda s: None)
    monkeypatch.setattr(actions, "_close_panel", lambda e: closed.append(1))
    assert actions.upgrade(eng, 1, 1, 2, 1, top=3).status == "refused" and not pressed and closed
    now[:] = [[2, 1, 0]]
    done = actions.upgrade(eng, 1, 1, 2, 4, top=3)
    assert len(pressed) == 2 and done.evidence["tiers"] == "2-3-0"


def test_chimps_has_its_own_rules_and_prices():
    told = brief.standing(Memory.open(ROOT / "memory"), ROOT / "memory", "Logs", "hard chimps", mode="chimps", top=3)
    assert "CHIMPS: rounds 6 to 100 with one life" in told and "sell NAME" not in told and "HIGHEST TIER IN THIS GAME IS 3" in told and "Range Enhancer" not in told
    assert Prices(TOWERS, "hard").base("dart") == 215


def test_hero_levels_are_bought_only_where_the_hero_is_the_plan(monkeypatch):
    with pytest.raises(Unclear):
        parse("level 3", {"place", "up"})
    assert parse("level 3").n == 3 and parse("level up 2").n == 2

    from btd6.control import actions
    from assisted_gaming.ocr import Text
    cash, lvl, keys = [5000], [2], []

    class Shot:
        game = None

    def words(f):
        return [Text("CHURCHILL", 1.0, 100, 60, 300, 90)] + ([Text(f"UNLOCK LEVEL {lvl[0] + 1}", 1.0, 120, 400, 360, 425), Text("$1,500", 1.0, 180, 440, 280, 470)] if lvl[0] < 20 else [])

    def press(self, k, planned=None):
        keys.append(k)
        if cash[0] >= 1500 and lvl[0] < 20:
            cash[0], lvl[0] = cash[0] - 1500, lvl[0] + 1

    eng = type("E", (), {"key": press, "look": lambda self: Shot()})()
    monkeypatch.setattr(actions.perceive, "texts", words)
    monkeypatch.setattr(actions, "select", lambda e, x, y: (Shot(), {"side": "left", "name": "CAPTAIN CHURCHILL", "hero": True}))
    monkeypatch.setattr(actions, "pause", lambda s: None)
    monkeypatch.setattr(actions, "_close_panel", lambda e: None)
    assert actions.next_level(Shot(), "left") == (3, 1500)
    done = actions.level(eng, 1, 1, 2)
    assert done.ok and done.evidence == {"level": 4, "next": 1500, "prices": [1500, 1500]}
    short = actions.level(eng, 1, 1, 4)  # cash for one more only
    assert not short.ok and short.evidence["level"] == 5 and len(keys) == 4
    cash[0], lvl[0] = 9000, 19
    top = actions.level(eng, 1, 1, 3)
    assert top.ok and top.evidence["level"] == 20 and top.evidence["next"] is None


def test_a_misread_round_number_is_taken_back():
    class Blurry(World):
        """Round 3 is read as 5 on a few sights in a row, as 56 was read as 58."""
        def sight(self):
            s = super().sight()
            if self.round == 3 and 2 < self.t - self.began < 2.6 and s.screen == "ingame":
                return Sight("ingame", s.play, Hud(s.hud.lives, s.hud.cash, 5, self.rounds), image="picture")
            return s

    p, mind, out, log = play(Blurry(rounds=7), starts_when_idle)
    done = [d["round"] for _, k, d in log if k == "round"]
    assert [k for _, k, _ in log].count("recount") == 1 and out.result == "victory" and p.round == 7
    assert [h["round"] for h in p.history] == list(range(1, len(p.history) + 1)), done

    class Once(Blurry):
        seen = 0

        def sight(self):
            s = World.sight(self)
            if self.round == 3 and s.play != "idle" and not self.seen and s.screen == "ingame":
                self.seen = 1
                return Sight("ingame", s.play, Hud(s.hud.lives, s.hud.cash, 5, self.rounds), image="picture")
            return s

    p, _, _, log = play(Once(rounds=5), starts_when_idle)  # a single misreading that jumps is not believed in the first place
    assert not [k for _, k, _ in log if k == "recount"] and [d["round"] for _, k, d in log if k == "round"][:4] == [1, 2, 3, 4]


def test_the_heros_own_levels_are_seen_and_an_old_price_refuses_nothing():
    """He was level 14 with the next level at $773 while the list still said level 8 at $15,080 (CHIMPS on Logs, 2027-01-01)."""
    import dataclasses

    from btd6.live import roles

    class Tank(World):
        looks = 0

        def level(self, x, y, times):
            self.looks += times == 0
            mine, price = (14, 773) if self.round >= 4 else (8, 15080)
            if not times:
                return Result("verified", "read", {"level": mine, "next": price, "prices": []})
            if self.cash < price:
                return Result("failed", "not enough cash", {"level": mine, "next": price, "prices": []})
            return self._did("level", price, {"level": mine + 1, "next": 21000, "prices": [price]})

    w, texts = Tank(rounds=7, cash=1000), []

    def reply(text):
        texts.append(text)
        if "BETWEEN ROUNDS" not in text:
            return ["wait"]
        return ["place hero 300 300", "start"] if len([x for x in texts if "BETWEEN" in x]) == 1 else ["level 1", "start"]

    solo = roles.Role()
    p, _, out, log = play(w, reply, role=dataclasses.replace(solo, orders=(*solo.orders, "level")))
    notes = [d["note"] for _, k, d in log if k == "order" and d["line"] == "level 1"]
    assert out.result == "victory" and "level 15" in p.board.text() and ("level" in [c for _, c in w.calls])
    assert any("level 14, level 15: $773" in x for x in texts)  # seen before it was ordered
    assert "not enough cash: level 9 costs about $15,080" in notes[0]  # read this very round, so no click is spent on it
    assert 1 <= w.looks <= 3  # every few rounds, not every round; an order for a level reads the panel too
    plain = Tank(rounds=7)
    play(plain, lambda text: ["place hero 300 300", "start"] if "BETWEEN" in text and not plain.calls else starts_when_idle(text))
    assert plain.looks == 0  # in an ordinary game his panel stays shut


def test_a_game_sees_the_nearest_build_when_its_own_difficulty_never_won(tmp_path):
    """Impoppable on Cubism started without the two Hard wins there (2027-01-01)."""
    from btd6.live import brief
    from btd6.memory import Memory

    mem = Memory.open(small(tmp_path))
    keep = lambda level, board: mem.builds.save(map_name="Cubism", difficulty=level, day="2026-12-31", lives=100, moves=[], history=[], board=board, episode="e")
    keep("easy", "easy board"), keep("hard", "hard board")
    assert "hard board" in (text := brief.standing(mem, tmp_path, "Cubism", "impoppable")) and "easy board" not in text
    keep("impoppable", "own board")
    assert "own board" in (text := brief.standing(mem, tmp_path, "Cubism", "impoppable")) and "hard board" not in text

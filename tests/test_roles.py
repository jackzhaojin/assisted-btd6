"""One player, several roles: a role decides which orders exist, what is read, and who starts the rounds."""

import re
from pathlib import Path

import pytest

from assisted_btd6.engine.actions import Result
from assisted_btd6.live import brief, roles
from assisted_btd6.live.orders import VERBS, Unclear, parse
from assisted_btd6.live.roles import SOLO, BadRole, Role
from assisted_btd6.live.run import _scope
from assisted_btd6.memory import Memory

from test_live import World, play

MEMORY = Path(__file__).resolve().parents[1] / "memory"
HELPER = Role("helper", "helps", ("place", "up", "send", "collect", "plan", "wait", "wake"), ("map", "lessons"), ("general", "coop"), "Help.")


class Together(World):
    """The partner starts each round 20 s after the last, and once sends $400 between rounds."""

    def __init__(self, gift_at=None, **kw):
        super().__init__(**kw)
        self.idle_from, self.gift_at, self.rested = 0.0, gift_at, []

    def sleep(self, s):
        was = self.play
        super().sleep(s)
        if self.play == "idle":
            if was != "idle":
                self.idle_from = self.t
            if self.gift_at is not None and self.t >= self.gift_at:
                self.cash, self.gift_at = self.cash + 400, None
            if self.t - self.idle_from >= 20:
                self.round = self.finished + 1 if hasattr(self, "finished") else 1
                self.play, self.began = "fast", self.t

    def start(self):
        raise AssertionError("a supporting player pressed start in someone else's game")

    speed = start

    def send(self, times, keep):
        given = [int(self.cash * 0.2 * 0.8**i) for i in range(times)]
        return self._did(f"send x{times}", sum(given), {"sent": sum(given)})

    def rest(self, x, y):
        self.rested.append((round(self.t, 1), x, y))
        return Result("verified", "")


def test_a_supporting_player_never_starts_a_round_and_does_not_nag():
    w = Together(rounds=3)
    p, mind, out, _ = play(w, lambda t: ["start"], role=HELPER)
    assert out.result == "victory" and p.stats["forced_starts"] == 0
    waiting = [t for t, text, _ in mind.asked if "BETWEEN ROUNDS" in text]
    assert len(waiting) <= 3 * 6 and any("'start' is not yours" in text for _, text, _ in mind.asked)
    assert not any("write start" in text for _, text, _ in mind.asked)


def test_a_gift_is_noticed_once_and_soon():
    w = Together(rounds=2, gift_at=8.0)
    p, mind, _, log = play(w, lambda t: ["wait"], role=HELPER)
    told = [t for t, text, _ in mind.asked if "Your partner sent you $400" in text]
    assert len(told) == 1 and told[0] - 8.0 < 3
    assert [d["amount"] for _, k, d in log if k == "gift"] == [400]


def test_own_purchases_and_round_income_are_not_gifts():
    p, mind, _, log = play(Together(rounds=3), lambda t: ["place dart 300 300"] if "BETWEEN" in t else ["wait"], role=HELPER)
    assert not [1 for _, k, _ in log if k == "gift"]


def test_sending_cash_keeps_what_it_is_told_to_keep():
    p, mind, _, _ = play(w := Together(rounds=1, cash=1000), lambda t: ["send 2 keep 300", "send 1 keep 5000"] if "BETWEEN" in t else ["wait"], role=HELPER)
    assert any(c == "send x2" for _, c in w.calls) and not any(c == "send x1" for _, c in w.calls)
    assert p.stats["sent"] >= 360 and any("not more than the $5,000 to keep" in text for _, text, _ in mind.asked)


def test_the_mouse_rests_on_farms_that_drop_bananas_only():
    says = iter([["place farm 600 400", "place farm 900 400", "collect farm1 farm2 farm9"], ["collect farm1"], ["wait"]])
    p, mind, _, _ = play(w := Together(rounds=2, cash=5000), lambda t: next(says, ["wait"]), role=HELPER)
    assert any("no tower called farm9" in text for _, text, _ in mind.asked)
    assert w.rested and all(abs(x - 600) <= 50 and abs(y - 400) <= 50 for _, x, y in w.rested)
    assert {(x, y) for _, x, y in w.rested} == {(600, 400)}  # one farm: the mouse lies on it and is put back only now and then (Jack, 2027-01-01)
    gaps = [b[0] - a[0] for a, b in zip(w.rested, w.rested[1:])]
    assert all(g >= 0.9 for g in gaps)
    p.board.get("farm1").tiers = [2, 0, 3]
    assert "drops no bananas" in p._collect(parse("collect farm1")).note and p.farms == ()


@pytest.mark.parametrize("line, want", [("send 3 keep 500", (3, 500)), ("send 1", (1, 0)), ("send 4x keep $1,200", (4, 1200))])
def test_send_is_read(line, want):
    o = parse(line)
    assert (o.n, o.keep) == want


@pytest.mark.parametrize("line", ["send", "send all", "send 0 keep 5", "send 40", "collect", "collect dart1"])
def test_unclear_money_and_farm_orders(line):
    with pytest.raises(Unclear):
        parse(line)


def test_an_order_outside_the_role_is_refused():
    assert parse("start", SOLO.orders).verb == "start"
    with pytest.raises(Unclear, match="not yours"):
        parse("start", HELPER.orders)
    with pytest.raises(Unclear):
        parse("send 1", SOLO.orders)


# -- the role files ----------------------------------------------------------------------------------


@pytest.mark.parametrize("name", roles.names(MEMORY))
def test_every_role_file_loads_and_holds_a_job_not_a_script(name):
    r = roles.load(MEMORY, name)
    assert set(r.orders) <= set(VERBS) and r.about
    text = brief.standing(Memory.open(MEMORY), MEMORY, "Tricky Tracks", "easy", r)
    assert "No section" not in text and f"THIS GAME: Tricky Tracks" in text
    for verb in VERBS:
        assert (VERBS[verb] in text) == (verb in r.orders)
    # Rule 1: no spots and no "at round N buy X" in a role.
    assert not re.search(r"\(\s*\d{2,4}\s*,\s*\d{2,3}\s*\)", r.job) and not re.search(r"\b(by |at |before |in )?(round|R)\s?\d+", r.job)
    if r.coop:
        assert not r.leads and "speed" not in r.orders and "send" in r.orders and f"YOUR ROLE: {name}" in text


def test_a_bad_role_is_named():
    with pytest.raises(BadRole, match="Roles: "):
        roles.load(MEMORY, "wizard")


def test_solo_and_coop_records_stay_apart(tmp_path):
    from assisted_btd6.memory import Episode

    m = Memory.open(tmp_path)
    keep = dict(map_name="Dark Castle", difficulty="easy", day="2026-12-25", lives=200, moves=[], history=[], board="", episode="e")
    m.builds.save(**keep)
    m.builds.save(**keep, role="farmer")
    assert len(m.builds.files("Dark Castle", "easy")) == 1 and "co-op as farmer" in m.builds.text("Dark Castle", "easy", role="farmer")
    assert "co-op" not in m.builds.text("Dark Castle", "easy")
    for mode, summary in (("live", "alone"), ("live co-op farmer", "together")):
        e = Episode.start(m.episodic.dir, "Dark Castle", "easy", mode)
        e.finish("victory", 40, summary)
    assert "alone" in m.episodic.recollection("Dark Castle") and "together" not in m.episodic.recollection("Dark Castle")
    assert "together" in m.episodic.recollection("Dark Castle", coop=True)
    assert _scope("general", HELPER) == "coop" and _scope("map:ouch", HELPER) == "coop:ouch" and _scope("map:ouch", SOLO) == "map:ouch"
    m.semantic.lessons.add("send early", "coop", "fact")
    m.semantic.lessons.add("zones differ here", "coop:dark-castle", "fact")
    assert not m.semantic.lessons.relevant("dark-castle", None, {"farm"})
    assert len(m.semantic.lessons.relevant("dark-castle", None, {"farm"}, scopes=("general", "coop"))) == 2


# -- standing orders and the person's word -------------------------------------------------------------


BANK = Role("bank", "earns", ("place", "share", "send", "plan", "wait", "wake"), ("map",), (), "Bank.")


def test_sharing_happens_once_after_every_round_and_stops_when_told():
    says = iter([["share above 300"]])
    p, mind, _, log = play(w := Together(rounds=3, cash=1000), lambda t: next(says, ["wait"]), role=BANK)
    sent = [c for _, c in w.calls if c.startswith("send")]
    assert len(sent) == 2 and p.share == 300  # after rounds 1 and 2; the third ends the game
    assert w.cash >= 300 and p.stats["sent"] > 500
    says = iter([["share above 300"], ["share off"]])
    p, _, _, _ = play(w := Together(rounds=2, cash=1000), lambda t: next(says, ["wait"]), role=BANK)
    assert not [c for _, c in w.calls if c.startswith("send")] and p.share is None


def test_hold_stops_everything_until_go():
    w = Together(rounds=2, cash=2000)
    words = iter([None] * 3 + ["hold"])
    heard = {"go": False}

    def coach():
        if w.t > 60 and not heard["go"]:
            heard["go"] = True
            return "Go!"
        return next(words, None)

    # Round one would end at 32 s; the hold lasts until 60 s of the pretend clock.
    p, mind, out, _ = play(w, lambda t: ["place dart 300 300"], role=HELPER, coach=coach)
    assert not [t for t, _, _ in mind.asked if 5 < t < 59] and not [t for t, _ in w.calls if 5 < t < 59]
    assert not p.held and any("you may go on now" in text for _, text, _ in mind.asked)


def test_cash_never_goes_to_a_guessed_partner(monkeypatch):
    from assisted_btd6.engine import coop

    rows = [coop.Partner("Ann", 500, 100, (1, 1)), coop.Partner("Ben", 500, 100, (1, 2))]
    monkeypatch.setattr(coop, "open_panel", lambda eng: None)
    monkeypatch.setattr(coop, "partners", lambda f: rows)
    r = coop.send_cash(None)
    assert r.status == "refused" and "Ann, Ben" in r.note
    assert coop.send_cash(None, partner="Cleo").status == "failed"


@pytest.mark.parametrize("line, want", [("share above 500", (1, 500)), ("share over $1,000", (1, 1000)), ("share off", (0, 0))])
def test_share_is_read(line, want):
    o = parse(line)
    assert (o.n, o.keep) == want


def test_a_farm_says_what_it_pays_and_what_it_sells_for():
    """Jack, 2027-01-01: marketplaces and the sell back value. The player saw only the next price of a farm."""
    from assisted_btd6.live.board import Board, Prices, income
    assert [income("farm", t)[0] for t in ([0, 0, 0], [2, 0, 0], [0, 0, 3], [2, 0, 3], [4, 2, 0], [2, 0, 4])] == [80, 160, 320, 400, 1875, 1400]
    assert income("farm", [2, 0, 0])[1] == "if collected" and income("farm", [2, 0, 3])[1] == "by itself" and income("dart", [0, 2, 4]) == (0, "")
    b = Board(Prices(Path(__file__).parent.parent / "memory" / "semantic" / "towers.json", "hard"))
    b.add("farm", 100, 700).tiers = [2, 0, 3]
    b.add("dart", 300, 300)
    farm, dart = b.text().splitlines()
    assert "[pays $400 a round by itself; sells for about $4,9" in farm and "pays" not in dart


def test_farm_income_is_told_apart_from_the_bloons_money(tmp_path):
    """One farm was measured to the dollar this way on 2027-01-01: $80, $120 and $160 a round."""
    import json
    import sys

    sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))
    import income
    rounds = json.loads((Path(__file__).parent.parent / "memory/semantic/rounds.json").read_text())
    pays = {r["round"]: r["cash_earned"] for r in (rounds if isinstance(rounds, list) else rounds["rounds"])}
    log = [{"kind": "start", "difficulty": "hard", "mode": "standard"}, {"kind": "look", "text": "BETWEEN ROUNDS. Next is round 13 of 80, cash $2,000, lives 100."},
           {"kind": "order", "note": "placed as farm1 at (385,350)", "evidence": {"cash_before": 2000, "cash_after": 775}},
           {"kind": "round", "round": 13, "cash": 775 + pays[13] + 80, "lives": 100}, {"kind": "order", "note": "farm1 is now 1-0-0", "evidence": {}},
           {"kind": "round", "round": 14, "cash": 775 + pays[13] + 80 - 540 + pays[14] + 120, "lives": 100}]
    (tmp_path / "log.jsonl").write_text("\n".join(map(json.dumps, log)))
    assert [r["in"] - r["pops"] for r in income.table(tmp_path)] == [80, 120]

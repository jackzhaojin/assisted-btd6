"""Pouring money to the partner, and emojis: what the first co-op evening with Jack asked for (2026-12-25)."""

import sys
from types import SimpleNamespace

import pytest

from assisted_btd6.engine import coop
from assisted_btd6.engine.actions import Result
from assisted_btd6.engine.coop import split
from assisted_btd6.engine.ocr import Text
from assisted_btd6.live.orders import Unclear, parse
from assisted_btd6.live.roles import Role

from test_engine import frame_with
from test_live import play
from test_roles import Together


def test_enough_presses_to_empty_the_wallet():
    assert coop.presses_for(0) == 0 and coop.presses_for(75) == 1
    assert coop.presses_for(250) == 3  # 100, 100, 50
    assert coop.presses_for(2715) == 13  # twelve left $57 in the game
    assert coop.presses_for(1000, keep=500) == 3 and coop.presses_for(100000) == 15


def test_the_new_orders_are_read():
    o = parse("pour above 0", {"pour"})
    assert (o.verb, o.n, o.keep) == ("pour", 1, 0) and parse("pour off").n == 0
    assert parse("say money").text == "money" and len(coop.EMOJIS) == 30
    for bad in ("say hello", "pour", "pour everything"):
        with pytest.raises(Unclear):
            parse(bad)
    with pytest.raises(Unclear):
        parse("pour above 0", {"send"})


def test_emoji_places_follow_the_list():
    assert coop.EMOJIS["fine"] == (987, 217, True) and coop.EMOJIS["stop"] == (987, 577, True)
    assert coop.EMOJIS["camo"] == (987, 448, False) and coop.EMOJIS["benjamin"] == (1167, 628, False)


class Trickle(Together):
    """Pops pay $20 a second during a round, and the wallet empties when the send button is tapped."""

    def __init__(self, **kw):
        super().__init__(**kw)
        self.poured, self.shut = [], 0

    def sleep(self, s):
        super().sleep(s)
        if self.play != "idle":
            self.cash += round(20 * s)

    def pour(self, keep):
        had, self.cash = self.cash, min(self.cash, keep)
        self.poured.append((round(self.t, 1), self.play, had))
        self.sleep(0.8)
        return Result("verified", "tapped", {"cash": had, "presses": 3})

    def shut_panel(self):
        self.shut += 1
        return Result("verified", "")


BANK = Role("bank", "earns", ("place", "pour", "send", "plan", "wait", "wake"), ("map",), (), "Bank.")


def test_money_goes_over_all_the_time_also_during_rounds():
    says = iter([["pour above 0"]])
    p, _, _, log = play(w := Trickle(rounds=3, cash=1000), lambda t: next(says, ["wait"]), role=BANK)
    assert len([1 for _, phase, _ in w.poured if phase != "idle"]) >= 6 and p.pouring == 0
    assert w.poured[0][2] >= 1000 and not [1 for _, k, _ in log if k == "gift"]
    gaps = [b[0] - a[0] for a, b in zip(w.poured, w.poured[1:])]
    assert min(gaps) >= p.pace.pour


def test_pouring_stops_when_the_partner_sends_money():
    says = iter([["pour above 0"]])
    p, mind, _, log = play(w := Trickle(rounds=2, cash=500, gift_at=16.0), lambda t: next(says, ["wait"]), role=BANK)
    assert [k for _, k, _ in log].count("gift") >= 1 and p.pouring is None and w.shut
    assert any("Pouring has stopped" in text for _, text, _ in mind.asked)


@pytest.mark.skipif(sys.platform != "darwin", reason="Apple Vision OCR")
def test_the_emoji_tab_is_told_from_the_coins_and_its_top_from_its_end():
    top, end, coins, plain = (frame_with([(n, (0, 0))]) for n in ("coop_emojis_top.jpg", "coop_emojis_end.jpg", "coop_panel.jpg", "play_social.jpg"))
    assert coop.panel_shown(top) and coop.panel_shown(end) and not coop.panel_open(top) and not coop.panel_shown(plain)
    assert coop._at_top(top) and not coop._at_top(end)


def test_the_send_button_is_found_whatever_its_dollar_sign_reads_as():
    def row(button):
        class F:
            _texts = [Text("Ann12", 1.0, 1010, 170, 1170, 190), Text("$4,193", 1.0, 1100, 205, 1195, 235), Text(button, 1.0, 1080, 262, 1135, 286)]
        return coop.partners(F())
    for button in ("$434", "\u00b7434", "\u00a7434"):
        assert row(button)[0].send_amount == 434
    assert row("$O")[0].send_amount == 0


def test_the_partners_emoji_is_noticed_once_while_it_shows():
    from PIL import Image

    from assisted_btd6.live.signs import P1, Signs

    s, plain = Signs(), Image.open("tests/fixtures/engine/coop_emojis_top.jpg").convert("RGB")
    shown = plain.copy()
    shown.paste(Image.open(P1), (422, 422))
    assert s.see(plain, 0) is None and s.see("no picture", 0.5) is None
    x, y = s.see(shown, 1.0)
    assert abs(x - 452) <= 4 and abs(y - 444) <= 4
    assert s.see(shown, 1.5) is None and s.see(shown, 2.0) is None  # still the same one
    assert s.see(plain, 3.0) is None and s.see(shown, 5.0)


def test_a_window_over_the_game_is_waited_out_and_reported_when_it_stays(monkeypatch):
    from assisted_btd6.engine.gate import Blocked
    from assisted_btd6.live import hands

    waits = []
    monkeypatch.setattr(hands, "pause", waits.append)
    h = hands.EngineHands.__new__(hands.EngineHands)
    h.patience = 0
    tries = iter([Blocked("Notification Center is on top of the game", "covered")] * 2 + [None])

    def act():
        b = next(tries)
        if b:
            raise b
        return Result("verified", "clicked")
    assert h._through(act).status == "verified" and len(waits) == 2
    h.cover = 0
    tries = iter([Blocked("Window Server is on top of the game", "covered")])
    r = h._through(act)
    assert r.status == "blocked" and r.evidence["code"] == "covered"


def test_nothing_is_spent_before_the_partner_has_said_what_they_want():
    said = iter([None] * 60 + ["Farm for me: one Dart, then all your money to me."])
    eager = lambda t: ["place dart 300 300", "pour above 0"]
    p, mind, _, log = play(w := Trickle(rounds=3, cash=1000), eager, role=BANK, waits=True, coach=lambda: next(said, None))
    told = next(t for t, k, _ in log if k == "coach")
    done = [(t, d["line"]) for t, k, d in log if k == "order" and d["status"] == "verified"]
    refused = [(t, d["line"]) for t, k, d in log if k == "order" and d["status"] == "refused"]
    assert refused and max(t for t, _ in refused) <= told and done and min(t for t, _ in done) > told
    assert not p.waits and any("Farm for me" in text for _, text, _ in mind.asked) and w.poured


def test_money_stays_when_the_purchase_before_it_failed():
    class Covered(Trickle):
        """The first try to place fails, as under a notice: the wallet must not go to the partner in the same breath."""
        tried = 0

        def place(self, *a, **kw):
            self.tried += 1
            return Result("failed", "The hero did not arm") if self.tried == 1 else super().place(*a, **kw)

    says = iter([["place hero 300 300", "pour above 0"], ["place hero 300 300", "pour above 0"]])
    p, mind, _, log = play(w := Covered(rounds=3, cash=1000), lambda t: next(says, ["wait"]), role=BANK)
    orders = [(d["line"], d["status"]) for _, k, d in log if k == "order"]
    assert orders[:4] == [("place hero 300 300", "failed"), ("pour above 0", "refused"), ("place hero 300 300", "verified"), ("pour above 0", "verified")]
    assert any("Your money is still here" in text for _, text, _ in mind.asked) and w.poured and p.pouring == 0


def test_without_a_word_it_waits_the_whole_game():
    p, _, _, log = play(w := Trickle(rounds=2, cash=1000), lambda t: ["place dart 300 300"], role=BANK, waits=True)
    assert p.waits and not w.poured and not [c for _, c in w.calls if "dart" in c]


def test_an_emoji_counts_as_a_word():
    class Shown:
        def see(self, image, now):
            return (452, 444) if 5 < now < 5.2 else None
    p, _, _, log = play(Trickle(rounds=2, cash=1000), lambda t: ["pour above 0"], role=BANK, waits=True, signs=Shown())
    assert not p.waits and p.pouring == 0


def test_the_round_is_found_again_after_a_long_pause():
    from assisted_btd6.engine.perceive import Hud
    from assisted_btd6.live.hands import Sight

    p, _, _, _ = play(Trickle(rounds=1, cash=0), lambda t: ["wait"], role=BANK)
    p.round, p.lives, p._playing = 68, 1, 68
    p.restore(p.state())
    at = lambda r, lives=1: p._notice(Sight("ingame", "fast", Hud(lives=lives, cash=10, round=r, rounds=100)))
    at(74), at(74)
    assert p.round == 68
    at(74)
    assert p.round == 74
    at(90), at(90), at(90), at(90)
    assert p.round == 74  # once found, a far number is a misreading again
    for _ in range(4):
        at(75, lives=50)
    assert p.lives == 1 and p.round == 75  # a lone 1 read as 50


@pytest.mark.skipif(sys.platform != "darwin", reason="Apple Vision OCR")
def test_the_monkey_teams_notice_may_be_closed_and_nothing_else_clicked():
    from assisted_btd6.engine import perceive

    f = frame_with([("teams_notice.jpg", (0, 0))])
    x, y = perceive.notice(f)
    assert abs(x - 720) < 12 and abs(y - 632) < 12 and perceive.refused_at(f, x, y) is None
    assert perceive.refused_at(f, 700, 480)


@pytest.mark.skipif(sys.platform != "darwin", reason="Apple Vision OCR")
def test_a_coop_notice_over_the_game_is_closed_by_its_ok():
    from assisted_btd6.engine import perceive
    from assisted_btd6.live import hands

    clicks, f = [], frame_with([("coop_notice.jpg", (0, 0))])
    x, y = perceive.notice(f)
    assert abs(x - 720) < 12 and abs(y - 632) < 12
    assert perceive.notice(frame_with([("play_social.jpg", (0, 0))])) is None and perceive.notice(frame_with([("coop_panel.jpg", (0, 0))])) is None

    class Eng:
        def look(self):
            return f
        def click(self, x, y, planned=None):
            clicks.append((round(x), round(y)))
    h = hands.EngineHands(Eng())
    assert h.sight().screen == "notice" and h.dismiss().ok and clicks == [(round(x), round(y))]


@pytest.mark.skipif(sys.platform != "darwin", reason="Apple Vision OCR")
def test_the_upgrades_page_that_a_locked_upgrade_opens_is_left_again():
    from assisted_btd6.live import hands

    clicks, f = [], frame_with([("upgrade_tree.jpg", (0, 0))])

    class Eng:
        def look(self):
            return f
        def click(self, x, y, planned=None):
            clicks.append((x, y))
    h = hands.EngineHands(Eng())
    assert h.sight().screen == "upgrades" and h.dismiss().ok and clicks == [(65, 48)]


def test_bananas_from_obyns_trees_are_swept_up_while_money_is_poured():
    trees = Role("t", "", ("place", "collect", "pour", "wait"), ("map",), (), "T.")
    says = iter([["collect 830 320", "pour above 0"]])
    p, _, _, _ = play(w := Trickle(rounds=2, cash=500), lambda t: next(says, ["wait"]), role=trees)
    assert p.litter == ((830.0, 320.0),) and len(w.poured) > 3
    around = [(x, y) for _, x, y in w.rested if abs(x - 830) <= 60 and abs(y - 320) <= 45]
    assert len(set(around)) == 5 and len(around) >= 10
    p.restore(p.state())
    assert p.litter == ((830.0, 320.0),)
    assert parse("collect farm1 farm1 700 200").text == "farm1 700 200" and parse("collect off").text == ""
    for bad in ("collect 830", "collect dart1", "collect farm1 830"):
        with pytest.raises(Unclear):
            parse(bad)


def test_the_partners_name_is_painted_over_in_kept_pictures():
    from PIL import Image

    from assisted_btd6.live.run import unnamed

    im = Image.open("tests/fixtures/engine/coop_panel.jpg").convert("RGB").resize((1440, 900))
    out = unnamed(im)
    name = out.crop((985, 163, 1200, 196))
    assert len(name.getcolors(10_000)) == 1 and out.crop((0, 0, 980, 900)).tobytes() == im.crop((0, 0, 980, 900)).tobytes()
    assert unnamed(None) is None


def test_cash_is_shared_out_evenly_between_two_partners():
    """One press sends a fifth of what is left, so the first press is worth more than the second (Jack, 2027-01-01)."""
    given = [0, 0]
    for cash in (900, 73, 58, 365, 3000, 120, 94, 80, 51):
        split(cash, 0, given)
    assert sum(given) > 4300 and abs(given[0] - given[1]) <= 100
    assert split(40, 50, [0, 0]) == [] and split(600, 400, [0, 0]) == [0]


def test_a_partner_who_cannot_be_read_does_not_lose_their_share(monkeypatch):
    """Once only one of two names was read, and that one got the whole round's cash (2027-01-01)."""
    one, two = coop.Partner("Ann", 100, 20, (1100, 275)), coop.Partner("Bob", 90, 20, (1100, 427))
    seen = iter([[one], [one, two]])
    taps = []
    frame = SimpleNamespace(game=None)
    eng = SimpleNamespace(presses=lambda x, y, times, planned=None: taps.append(y))
    monkeypatch.setattr(coop, "open_panel", lambda eng: frame)
    monkeypatch.setattr(coop, "partners", lambda f: next(seen, [one]))
    monkeypatch.setattr(coop, "_cash", lambda f: 100)
    monkeypatch.setattr(coop.time, "sleep", lambda s: None)
    given = {0: 150, 1: 50}
    assert coop.pour(eng, 0, None, given).ok and taps == [427] and given == {0: 150, 1: 150}
    assert not coop.pour(eng, 0, None, given).ok and taps == [427]  # never read both again: nothing is sent


def test_the_tenth_ability_is_on_the_zero_key():
    assert parse("auto 1 2 10", {"auto"}).keys == (1, 2, 10) and parse("ability 0", {"ability"}).keys == (10,)


def test_a_key_with_uses_waiting_is_pressed_more_often():
    """Six Tacks share one key; pressed once a turn, two to five uses were always waiting (Lotus Island, 2027-01-01)."""
    assert parse("auto 1 2 3 3 4 4 4", {"auto"}).keys == (1, 2, 3, 4, 3, 4, 4) and parse("auto 1 1 1 1 1", {"auto"}).keys == (1, 1, 1)


def test_every_partner_is_unnamed_in_the_pictures():
    """With three players the second name stayed in the picture of a win (2027-01-01, seen before it was published)."""
    from PIL import Image, ImageDraw

    from assisted_btd6.live.run import unnamed
    im = Image.new("RGB", (1440, 900), (40, 90, 30))
    d = ImageDraw.Draw(im)
    for top in (163, 315):  # two rows of the panel, each with a name on it
        d.rectangle((925, top - 5, 1229, top + 140), fill=(186, 153, 102))
        d.rectangle((1010, top + 8, 1160, top + 26), fill=(255, 255, 255))
    d.rectangle((1000, 480, 1100, 495), fill=(1, 2, 3))  # the map below the panel stays as it is
    out = unnamed(im)
    assert out.getpixel((1080, 180)) == out.getpixel((1080, 332)) == (186, 153, 102) and out.getpixel((1050, 488)) == (1, 2, 3)

"""Pouring money to the partner, and emojis: what the first co-op evening with Jack asked for (2026-12-25)."""

import sys

import pytest

from assisted_btd6.engine import coop
from assisted_btd6.engine.actions import Result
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

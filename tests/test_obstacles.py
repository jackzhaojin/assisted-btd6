"""Map obstacles are paid away with the game's own cash, after the price was read (Cornfield, 2026-12-31)."""

import sys
from types import SimpleNamespace

import pytest

from assisted_btd6.engine import actions, perceive
from assisted_btd6.live.orders import Unclear, parse

from test_engine import frame_with


class Field:
    """Corn at (613,690). Its question stands at (618,629): X at (526,725), tick at (706,725)."""

    game = None

    def __init__(self, cash, price):
        self.cash, self.price, self.asked, self.clicks = cash, price, False, []

    def look(self):
        return self

    def click(self, x, y, planned=None):
        self.clicks.append((x, y))
        if self.asked and (x, y) == (706, 725):
            self.cash -= self.price
        self.asked = not self.asked and (x, y) == (613, 690)


def clear(monkeypatch, field, x=613, y=690):
    monkeypatch.setattr(actions, "pause", lambda t: None)
    monkeypatch.setattr(actions, "_cash", lambda f: f.cash)
    monkeypatch.setattr(actions, "panel", lambda f: None)
    monkeypatch.setattr(actions, "perceive", SimpleNamespace(
        forbidden_at=lambda f, x, y: None, removal=lambda f: (f.price, 618, 629) if f.asked else None))
    return actions.clear(field, x, y)


def test_corn_is_bought_when_the_cash_is_there(monkeypatch):
    f = Field(900, 700)
    r = clear(monkeypatch, f)
    assert r.ok and f.cash == 200 and "$700" in r.note


@pytest.mark.parametrize("cash, price", [(600, 700), (90_000, 50_000), (None, 350)])
def test_too_dear_or_unread_cash_is_answered_with_the_red_x(monkeypatch, cash, price):
    f = Field(cash, price)
    r = clear(monkeypatch, f)
    assert not r.ok and f.cash == cash and f.clicks[-1] == (526, 725) and not f.asked


def test_bare_ground_asks_nothing(monkeypatch):
    f = Field(900, 700)
    assert not clear(monkeypatch, f, 10, 10).ok and f.clicks == [(10, 10)]


@pytest.mark.skipif(sys.platform != "darwin", reason="Apple Vision OCR")
def test_the_price_is_read_off_the_real_question():
    price, x, y = perceive.removal(frame_with([("remove_prompt.jpg", (0, 0))]))
    assert price == 700 and abs(x - 618) < 6 and abs(y - 629) < 6
    assert perceive.removal(frame_with([("coop_panel.jpg", (0, 0))])) is None


def test_the_order():
    o = parse("clear 613 690")
    assert (o.verb, o.x, o.y) == ("clear", 613, 690)
    with pytest.raises(Unclear):
        parse("clear corn")

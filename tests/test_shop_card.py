"""A tower without a hotkey is taken from its card in the shop (the Mermonkey, 2026-12-29)."""

from assisted_btd6.engine import actions


class Shop:
    """The list shows the Mermonkey at her place only when scrolled to the right notch."""

    def __init__(self, at):
        self.at, self.held, self.did = at, None, []

    def wheel(self, x, y, n):
        self.at = max(0, self.at - n)
        self.did.append(n)

    def click(self, x, y, planned=None):
        self.held = "MERMONKEY" if self.at == actions.CARDS["mermonkey"][0] else "SUPER MONKEY"

    def key(self, name, planned=None):
        self.did.append(name)

    def look(self):
        return self


def pick(monkeypatch, at):
    s = Shop(at)
    monkeypatch.setattr(actions, "pause", lambda t: None)
    monkeypatch.setattr(actions, "header", lambda f: f.held or "")
    monkeypatch.setattr(actions.perceive, "red_x", lambda f: f.held)
    monkeypatch.setattr(actions, "_cancel_hold", lambda e: setattr(e, "held", None) or True)
    actions.pick_up(s, "mermonkey")
    return s


def test_the_card_is_found_wherever_the_shop_was_scrolled_to(monkeypatch):
    s = pick(monkeypatch, 0)
    assert s.held == "MERMONKEY" and s.did == [60, -26]
    s = pick(monkeypatch, 26)
    assert s.held == "MERMONKEY" and s.did == []  # still there from the last time


def test_a_tower_with_a_hotkey_is_not_looked_for(monkeypatch):
    s = Shop(0)
    actions.pick_up(s, "druid")
    assert s.did == ["g"]

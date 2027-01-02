"""scripts/event.py stops at the first thing it did not expect; menus only, no game needed."""

import importlib.util
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location("event", Path(__file__).resolve().parent.parent / "scripts" / "event.py")
event = importlib.util.module_from_spec(spec)
spec.loader.exec_module(event)


def fake(monkeypatch, *screens, block=None):
    sent, looks = [], list(screens)

    def engine(*args):
        if args == ("look",):
            name, text = looks.pop(0) if len(looks) > 1 else looks[0]
            return {"ok": True, "screen": name, "text": [[w, 0, 0] for w in text]}
        sent.append(" ".join(args))
        return {"ok": args[0] != block, "reason": "denied"}

    monkeypatch.setattr(event, "engine", engine)
    monkeypatch.setattr(event.time, "sleep", lambda s: None)
    return sent


def test_a_full_crate_is_left_for_someone_to_choose(monkeypatch):
    sent = fake(monkeypatch, ("other", ["CHOOSE FEATURED INSTA", "24/20", "COLLECT"]))
    with pytest.raises(event.Stop, match="Choose the featured Insta"):
        event.main(["bonus"])
    assert sent == ["click 1365 382"]


def test_an_odyssey_in_the_way_is_closed_and_the_event_found_one_icon_higher(monkeypatch):
    sent = fake(monkeypatch, ("other", ["ODYSSEY EVENT", "Welcome!"]), ("other", ["ODYSSEY EVENT"]), ("home", ["PLAY"]), ("home", ["PLAY"]),
                ("other", ["FEATURED INSTAS", "19/50"]), ("other", ["BONUS REWARDS"]))
    assert event.main(["bonus"]) == 0
    assert sent == ["click 1365 382", "click 719 641", "click 65 48", "click 1365 265", "click 1341 790"]


def test_a_saved_game_and_a_refused_click_stop_it(monkeypatch):
    sent = fake(monkeypatch, ("difficulty", ["EASY", "Saved game"]))
    with pytest.raises(event.Stop, match="Ask Jack"):
        event.main(["open", "367", "530"])
    assert sent == ["click 367 530"]
    sent = fake(monkeypatch, ("other", []), block="tap")
    with pytest.raises(event.Stop, match="denied"):
        event.main(["crate"])
    assert sent == ["tap COLLECT"]


def test_a_map_is_opened_on_easy_unless_another_difficulty_is_named(monkeypatch):
    for named, tapped in (([], "EASY"), (["hard"], "HARD")):
        sent = fake(monkeypatch, ("difficulty", ["EASY"]), ("difficulty", ["EASY"]), ("mode", ["STANDARD"]), ("ingame", ["ROUND"]))
        assert event.main(["open", "367", "530", *named]) == 0
        assert sent == ["click 367 530", f"tap {tapped}", "tap STANDARD"]
    assert event.main(["open", "367", "530", "chimps"]) == 2


@pytest.mark.parametrize("centres", [(594, 845), (469, 720, 971)])
def test_a_crate_is_opened_card_by_card_whether_it_has_two_or_three(monkeypatch, tmp_path, centres):
    from PIL import Image, ImageDraw

    page = Image.new("RGB", (1440, 900), (18, 20, 24))
    for x in centres:
        ImageDraw.Draw(page).rectangle((x - 62, 385, x + 62, 508), fill=(30, 92, 170))
    page.save(tmp_path / "look.png")
    monkeypatch.setattr(event, "LOOK", tmp_path / "look.png")
    sent = fake(monkeypatch, ("other", ["FEATURED INSTAS", "BONUS REWARDS"]))
    assert event.main(["crate"]) == 0
    assert [s for s in sent if s.endswith(" 445")] == [f"click {x} 445" for x in centres]
    Image.new("RGB", (1440, 900)).save(tmp_path / "look.png")
    with pytest.raises(event.Stop, match="by hand"):
        event.main(["crate"])


def test_the_goals_are_read_and_a_waiting_reward_is_not_clicked_through(monkeypatch, capsys):
    """On 2027-01-02 four clicks in a row went blind through "Team goal reached!"."""
    home, season, goals = ("home", ["PLAY"]), ("other", ["Team Stars Earned"]), ("other", ["TEAM GOALS PHASE 1", "4,242 / 5,000"])
    sent = fake(monkeypatch, home, season, season, goals, goals, season, home)
    assert event.main(["goals"]) == 0 and "4,242 / 5,000" in capsys.readouterr().out
    assert sent == ["click 850 60", "click 720 720", "click 65 48", "click 65 48"]
    sent = fake(monkeypatch, home, ("other", ["TEAM GOAL REACHED!", "CLAIMED"]))
    with pytest.raises(event.Stop, match="TEAM GOAL REACHED"):
        event.main(["goals"])
    assert sent == ["click 850 60"]

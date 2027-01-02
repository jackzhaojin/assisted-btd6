"""The control engine's maths and detectors, without the game: geometry and title bars, the
input gate's refusals, and the pixel detectors on small crops cut from real BTD6+ frames
(2026-11-03, 1440x900 layout)."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

from assisted_gaming.engines.mac import geometry

from btd6.control import perceive
from assisted_gaming.engines.mac.capture import Frame
from assisted_gaming.engines.mac.geometry import Box, Display, Game, Layout

FIX = Path(__file__).parent / "fixtures" / "engine"

# Jack's Mac on 2026-11-03: DELL main at the origin, the laptop screen below it at 2x.
DELL = Display(2, Box(0, 0, 2560, 1440), 1.0, True)
LAPTOP = Display(1, Box(0, 1440, 1800, 1169), 2.0, False)
LAYOUT = Layout((DELL, LAPTOP))


def game_at(x: float, y: float, layout: Layout = LAYOUT) -> Game:
    window = Box(x, y, 1440, 932)
    return Game(pid=111, wid=222, window=window, content=geometry.content_box(window, layout), layout=layout)


def frame_with(pieces: list[tuple[str, tuple[int, int]]], game: Game | None = None) -> Frame:
    """A 1440x900 frame (hires = same size) with fixture crops pasted at their positions."""
    img = Image.new("RGB", (1440, 900), (120, 90, 40))
    for name, at in pieces:
        img.paste(Image.open(FIX / name).convert("RGB"), at)
    return Frame(game or game_at(195, 1479), img, img)


# -- geometry -----------------------------------------------------------------------------------


def test_title_bar_is_stripped_for_16_10_content(monkeypatch):
    g = game_at(195, 1479)
    assert g.title_bar == 32
    assert g.size == (1440, 900)
    assert g.to_global(0, 0) == (195, 1511)


def test_title_bar_is_32_when_the_window_is_not_quite_16_10():
    """After full screen the game came back as a 1800x1162 window (2026-12-25)."""
    window = Box(0, 39, 1800, 1162)
    assert geometry.content_box(window, LAYOUT) == Box(0, 71, 1800, 1130)


def test_fullscreen_window_has_no_title_bar():
    window = LAPTOP.bounds
    assert geometry.content_box(window, LAYOUT) == window


def test_same_place_detects_window_and_monitor_changes(monkeypatch):
    a = game_at(195, 1479)
    assert a.same_place(game_at(195, 1479))
    assert not a.same_place(game_at(195, 30))  # moved to the DELL
    unplugged = Layout((Display(1, Box(0, 0, 1800, 1169), 2.0, True),))
    assert not a.same_place(game_at(195, 1479, unplugged))


def test_negative_origin_display_maps_points(monkeypatch):
    left = Layout((DELL, Display(3, Box(-1800, 100, 1800, 1169), 2.0, False)))
    g = game_at(-1700, 200, left)
    assert g.to_global(10, 10) == (-1690, 242)
    assert left.display_at(*g.to_global(720, 450)).id == 3


def test_a_pause_ends_on_time_even_when_sleep_does_not(monkeypatch):
    """A napping app's sleeps come back 80 ms late (2026-12-25). The first late one is noticed; the rest are not left to it."""
    import time

    from assisted_gaming.engines.mac import pause

    real, slept = time.sleep, []

    def napping(s):
        slept.append(s)
        real(s + 0.08 if s else 0)

    monkeypatch.setattr(pause, "_watch_until", -1e9)
    monkeypatch.setattr(pause.time, "sleep", napping)
    pause.pause(0.02)
    t = time.perf_counter()
    for _ in range(5):
        pause.pause(0.02)
    assert 0.1 <= time.perf_counter() - t < 0.18
    assert [s for s in slept if s] == [0.02]


# -- gate ---------------------------------------------------------------------------------------


@pytest.fixture
def gate(monkeypatch):
    from assisted_gaming.engines.mac.gate import Gate

    return Gate()


def test_gate_refuses_points_outside_the_game(gate):
    from assisted_gaming.engines.mac.gate import Blocked

    g = game_at(195, 1479)
    with pytest.raises(Blocked) as e:
        gate.point(g, 720, -20)  # the title bar
    assert e.value.code == "outside"
    with pytest.raises(Blocked):
        gate.point(g, 1441, 450)


def test_gate_refuses_when_something_covers_the_point(gate, monkeypatch):
    from assisted_gaming.engines.mac.gate import Blocked

    g = game_at(195, 1479)
    monkeypatch.setattr(geometry, "window_at", lambda x, y: {"kCGWindowNumber": 9, "kCGWindowOwnerName": "Control Center"})
    with pytest.raises(Blocked) as e:
        gate.point(g, 720, 450)
    assert e.value.code == "covered" and "Control Center" in e.value.reason


def test_gate_refuses_when_another_app_owns_the_spot(gate, monkeypatch):
    from assisted_gaming.engines.mac.gate import Blocked

    g = game_at(195, 1479)
    monkeypatch.setattr(geometry, "window_at", lambda x, y: {"kCGWindowNumber": 222})
    monkeypatch.setattr(geometry, "ax_owner", lambda x, y: 668)  # the Dock
    with pytest.raises(Blocked) as e:
        gate.point(g, 720, 450)
    assert e.value.code == "covered"
    monkeypatch.setattr(geometry, "ax_owner", lambda x, y: 111)
    assert gate.point(g, 720, 450) == (915, 1961)


def test_gate_waits_for_a_person(gate):
    from assisted_gaming.engines.mac.gate import Blocked

    class Watching:
        alive = True
        last_seen = (5, 0)

        def person_idle(self):
            return 0.4

    gate.watcher = Watching()
    with pytest.raises(Blocked) as e:
        gate.person()
    assert e.value.code == "person" and "mouse or keyboard" in e.value.reason


def test_gate_refuses_after_a_move(gate, monkeypatch):
    from assisted_gaming.engines.mac.gate import Blocked

    planned = game_at(195, 1479)
    monkeypatch.setattr(geometry, "refresh", lambda g: game_at(195, 30))
    with pytest.raises(Blocked) as e:
        gate.place(planned)
    assert e.value.code == "moved"


# -- detectors on real crops ----------------------------------------------------------------------


def test_held_tower_cancel_x():
    assert perceive.red_x(frame_with([("held_x.png", (1150, 95))]))
    assert not perceive.red_x(frame_with([("gear.png", (1150, 95))]))


@pytest.mark.parametrize("name, want", [("play_idle.png", "idle"), ("play_normal.png", "normal"), ("play_fast.png", "fast")])
def test_play_button_state(name, want):
    assert perceive.play_state(frame_with([(name, (1330, 760))])) == want


def test_tier_pips():
    from btd6.control.actions import tiers

    assert tiers(frame_with([("pips_020.png", (0, 360))]), "left") == [0, 2, 0]


def test_red_ring_means_invalid_spot():
    from btd6.control.placement import INVALID_MIN, VALID_MAX, redness

    base = frame_with([("ground.jpg", (180, 300))])
    red = frame_with([("ground_red.jpg", (180, 300))])
    valid = frame_with([("ground_valid.jpg", (180, 300))])
    assert redness(base, red, 305, 430) >= INVALID_MIN
    assert redness(base, valid, 530, 400) <= VALID_MAX


@pytest.mark.skipif(sys.platform != "darwin", reason="Apple Vision OCR")
def test_never_click_guards_the_hero_level_up():
    from assisted_gaming.engines.mac.ocr import Text

    f = frame_with([])
    f._texts = [Text("UnLOCK LeveL 4", 1.0, 990, 525, 1140, 548), Text("$1,179", 1.0, 990, 575, 1050, 598)]  # type: ignore[attr-defined]
    assert perceive.forbidden_at(f, 1020, 586)
    assert perceive.forbidden_at(f, 600, 300) is None
    f._texts = [Text("DEFEAT", 1.0, 600, 270, 840, 310), Text("ConTInue?", 1.0, 930, 735, 1060, 760)]  # type: ignore[attr-defined]
    assert perceive.forbidden_at(f, 995, 690)  # the Monkey Money price above it


@pytest.mark.skipif(sys.platform != "darwin", reason="Apple Vision OCR")
def test_only_the_free_retry_of_a_round_opens_beside_the_word_continue():
    from assisted_gaming.engines.mac.ocr import Text

    f = frame_with([("retry_last_round.jpg", (345, 290))])  # CHIMPS on Logs, round 98, 2027-01-01
    assert perceive.free_retry(f) and perceive.forbidden_at(f, 865, 607) is None and perceive.danger(f) is None
    assert perceive.forbidden_at(f, 720, 508) and perceive.forbidden_at(f, 720, 570)  # the question itself, and between the buttons
    seen = list(perceive.texts(f))
    for price in ("$100", "100", "Monkey Money"):  # a price anywhere in the popup and it stays shut
        g = frame_with([])
        g._texts = [*seen, Text(price, 1.0, 840, 550, 900, 572)]  # type: ignore[attr-defined]
        assert perceive.free_retry(g) is None and perceive.forbidden_at(g, 865, 607), price
    g._texts = [t for t in seen if "previous" not in t.text.lower()]  # type: ignore[attr-defined]
    assert perceive.free_retry(g) is None and perceive.forbidden_at(g, 865, 607)


@pytest.mark.parametrize("name, at, want", [
    ("spa_sub_valid.jpg", (620, 480), "valid"),  # Monkey Sub over a pool: grey circle, white outline
    ("spa_dart_invalid.jpg", (455, 420), "invalid"),  # Dart on the cobblestone track: red outline
])
def test_ghost_outline_on_water_and_stone(name, at, want):
    from btd6.control.placement import OWN_COLOURS, Probe, outline, redness

    base = frame_with([("spa_base.jpg", (380, 320))])
    now = frame_with([(name, (380, 320))])
    red, white = outline(base, now, *at)
    assert Probe(*at, redness(base, now, *at), red, white).verdict == want


@pytest.mark.parametrize("words, want", [
    (["Towers Placed", "Pop Count", "Next"], "victory"),  # the stats card: the VICTORY title does not OCR
    (["Congratulations! You completed this track on: Easy", "Home", "Review maP", "FReePLAY"], "victory"),
    (["DEFEAT", "Bloons Leaked", "RESTART", "ConTInue?"], "defeat"),
    (["RESTART?", "Are you sure you wish to restart?", "CANCEL", "RESTART"], "confirm"),
    (["EASY", "MEDIUM", "HARD", "REWARDS:"], "difficulty"),
])
def test_screen_from_text(words, want):
    from assisted_gaming.engines.mac.ocr import Text

    f = frame_with([])
    f._texts = [Text(w, 1.0, 0, 0, 10, 10) for w in words]  # type: ignore[attr-defined]
    assert perceive.screen(f) == want


def test_ingame_from_the_upgrades_button():
    f = frame_with([])
    f.image.paste((60, 200, 40), (1262, 50, 1410, 92))  # the bright green UPGRADES button
    f._texts = []  # type: ignore[attr-defined]
    assert perceive.screen(f) == "ingame"


@pytest.mark.skipif(sys.platform != "darwin", reason="Apple Vision OCR")
def test_coop_panel_partner_row():
    from btd6.control import coop

    f = frame_with([("coop_panel.jpg", (900, 120))])
    assert coop.panel_open(f)
    rows = coop.partners(f)
    assert rows and rows[0].name == "NobleSquire76"
    assert rows[0].cash == 1150 and rows[0].send_amount == 230
    x, y = rows[0].send_at
    assert abs(x - 1111) < 15 and abs(y - 274) < 15


def test_fullscreen_fill_has_no_title_bar_and_scales_game_points(monkeypatch):
    # The game's Window > Fullscreen on the laptop: 1800x1130 under the menu bar, no title bar
    # (the 32 pt strip is a separate window that slides in). Game points stay 1440x900.
    window = Box(0, 1479, 1800, 1130)
    g = Game(pid=111, wid=222, window=window, content=geometry.content_box(window, LAYOUT), layout=LAYOUT)
    assert g.content == window
    assert g.size == (1440, 900) and g.real_size == (1800, 1130)
    assert g.to_global(720, 450) == (900, 1479 + 565)
    assert g.to_game(*g.to_global(1194, 134)) == pytest.approx((1194, 134))


@pytest.mark.parametrize("raw, want", [("850", 850), ("2,622", 2622), ("26,147", 26147), ("2.622", 2622),
                                       ("26147", None), ("2,6147", None), ("1,04", None)])
def test_hud_cash_rejects_misread_commas(raw, want):
    # Infernal 2026-11-08: about $2,620 on screen came back from OCR as 26147.
    assert perceive.cash_text(raw) == want


def hud_frame(name: str) -> Frame:
    """A HUD strip cut from a real frame, on a plain 1440x900 frame with a 2x hires copy (the HUD
    reader works on hires, as on the Retina laptop)."""
    img = Image.new("RGB", (1440, 900), (120, 90, 40))
    img.paste(Image.open(FIX / name).convert("RGB"), (0, 0))
    return Frame(game_at(195, 1479), img, img.resize((2880, 1800), Image.LANCZOS))


def test_glyphs_count_the_drawn_digits_not_the_heart():
    # Bands from the OCR boxes; the window starts left of the heart's glow on purpose.
    assert len(perceive.glyphs(hud_frame("hud_119.png"), 60, 160, 55, 86)) == 3
    assert len(perceive.glyphs(hud_frame("hud_99.png"), 60, 160, 55, 84)) == 2
    assert len(perceive.glyphs(hud_frame("hud_panel_125.png"), 390, 490, 54, 82)) == 3


@pytest.mark.skipif(sys.platform != "darwin", reason="Apple Vision OCR")
@pytest.mark.parametrize("name, lives", [("hud_119.png", 119), ("hud_194.png", 194), ("hud_99.png", 99),
                                         ("hud_panel_125.png", 125), ("hud_holiday_200.png", 200), ("hud_moon_100.png", 100)])
def test_hud_reads_lives(name, lives):
    assert perceive.hud(hud_frame(name)).lives == lives


@pytest.mark.skipif(sys.platform != "darwin", reason="Apple Vision OCR")
@pytest.mark.parametrize("shift", [14, 0])
def test_lives_recover_a_dropped_leading_one(monkeypatch, shift):
    # Bloody Puddles 2026-11-08: 196 on screen read as 96. Replay that on a real 119: OCR drops the
    # 1, its box either starting at the next digit (shift) or still covering all three (0).
    from dataclasses import replace

    from assisted_gaming.engines.mac import ocr

    real = ocr.read

    def dropped(img, offset=(0, 0), scale=1.0):
        out = real(img, offset, scale)
        if img.width < 2000:  # the digits-only re-read
            return out
        return [replace(t, text="19", x0=t.x0 + shift) if t.text.strip() == "119" else t for t in out]

    monkeypatch.setattr(ocr, "read", dropped)
    assert perceive.hud(hud_frame("hud_119.png")).lives == 119


@pytest.mark.skipif(sys.platform != "darwin", reason="Apple Vision OCR")
def test_lives_unread_when_the_digits_do_not_match(monkeypatch):
    from dataclasses import replace

    from assisted_gaming.engines.mac import ocr

    real = ocr.read
    monkeypatch.setattr(ocr, "read", lambda img, offset=(0, 0), scale=1.0: [
        replace(t, text="19") if t.text.strip() == "119" else t for t in real(img, offset, scale)])
    assert perceive.hud(hud_frame("hud_119.png")).lives is None


class Scripted:
    """An engine whose looks return scripted frames in turn (the last one repeats)."""

    def __init__(self, frames):
        self.frames, self.looks = list(frames), 0

    def look(self, fast=False):
        f = self.frames[min(self.looks, len(self.frames) - 1)]
        self.looks += 1
        return f


def after_click(held: bool, cash: int | None) -> Frame:
    f = frame_with([("held_x.png", (1150, 95))]) if held else frame_with([])
    f.test_cash = cash  # type: ignore[attr-defined]
    return f


@pytest.mark.parametrize("frames, let_go, looks", [
    # Infernal 2026-11-08: Benjamin placed ($850 -> $185) while the X still showed at 0.3 s.
    ([after_click(True, 185)], True, 1),
    ([after_click(True, 850), after_click(True, 850), after_click(False, 185)], True, 3),
    ([after_click(True, 850)], False, 7),  # the game kept it: the X stays, cash unchanged
    ([after_click(True, None)], False, 7),  # cash unread is not proof of a placement
])
def test_released_waits_out_a_lingering_cancel_x(monkeypatch, frames, let_go, looks):
    from btd6.control import actions

    monkeypatch.setattr(actions, "_cash", lambda f: f.test_cash)
    monkeypatch.setattr(actions, "pause", lambda s: None)
    eng = Scripted(frames)
    _, ok = actions.released(eng, 850)
    assert ok is let_go and eng.looks == looks


def test_track_noise_is_removed_from_round_motion():
    from btd6.control import track

    idle = np.zeros((900, 1440), np.uint16)
    idle[300:310, 300:310] = 3  # lava flicker that moves with no bloons on the map
    rnd = np.zeros((900, 1440), np.uint16)
    rnd[300:310, 300:310] = 9
    rnd[500:520, 200:600] = 9  # a lane the bloons ran along
    mask = track.to_mask(rnd, quiet=track.noise(idle))
    assert mask[510, 400] and not mask[305, 305]


@pytest.mark.skipif(sys.platform != "darwin", reason="Apple Vision OCR")
def test_insta_reward_card_is_not_a_danger_screen():
    # The chest's reward card ("INSTA MONKEY!", Dart Monkey 0-2-3) only moves on when clicked;
    # every other screen naming Insta Monkeys stays blocked.
    f = frame_with([("insta_reveal.jpg", (0, 0))])
    assert perceive.insta_reveal(f)
    assert perceive.danger(f) is None
    new = frame_with([("insta_reveal_new.jpg", (0, 0))])  # Monkey Village 1-0-2 with a "New" tag
    assert perceive.insta_reveal(new) and perceive.danger(new) is None
    shop = frame_with([("coop_panel.jpg", (900, 120))])
    assert not perceive.insta_reveal(shop)


def test_the_daily_chests_money_card_may_be_clicked_away():
    from assisted_gaming.engines.mac.ocr import Text

    f = frame_with([("daily_chest_money.jpg", (0, 0))])  # 2026-12-25; the words as they were read off the sharper live picture
    f._texts = [Text("165", 1.0, 665, 490, 775, 545), Text("Monkey Money", 1.0, 590, 615, 850, 650)]  # type: ignore[attr-defined]
    assert perceive.money_reveal(f) and perceive.danger(f) is None and perceive.forbidden_at(f, 720, 450) is None
    for words in (["165", "Monkey Money", "Buy"], ["$165", "Monkey Money"], ["Monkey Money"]):  # a shop, a price, a label
        f._texts = [Text(w, 1.0, 600, 500, 700, 540) for w in words]  # type: ignore[attr-defined]
        assert not perceive.money_reveal(f) and perceive.danger(f)
    g = frame_with([])
    g._texts = [Text("165", 1.0, 660, 490, 780, 545), Text("Monkey Money", 1.0, 590, 615, 850, 650)]  # type: ignore[attr-defined]
    assert not perceive.money_reveal(g)  # the same words on an ordinary screen


@pytest.mark.skipif(sys.platform != "darwin", reason="Apple Vision OCR")
def test_on_the_play_social_screen_only_private_matches_may_be_opened():
    f = frame_with([("play_social.jpg", (0, 0))])
    assert perceive.refused_at(f, 605, 300) is None and perceive.refused_at(f, 65, 48) is None  # and the way back
    assert perceive.refused_at(f, 391, 300) is None and perceive.refused_at(f, 430, 480) is None  # create match, the week's Co-op Challenge
    for x, y in ((177, 300), (250, 365), (300, 300), (224, 730), (1210, 300), (890, 300), (605, 440), (1174, 628), (580, 614)):
        assert perceive.refused_at(f, x, y), (x, y)  # quick match up to its edge, contested territory, custom content, events
    other = frame_with([("event_choose_insta.jpg", (0, 0))])
    assert perceive.join_tile(other) is None and perceive.host_tiles(other) == []
    week = frame_with([("coop_challenge.jpg", (0, 0))])  # the page behind it, 2026-12-31: create, join, rules, back; no quick match
    assert all(perceive.refused_at(week, x, y) is None for x, y in ((722, 710), (998, 710), (1328, 250), (65, 48)))
    assert all(perceive.refused_at(week, x, y) for x, y in ((444, 710), (560, 750), (1228, 705), (720, 400)))


@pytest.mark.skipif(sys.platform != "darwin", reason="Apple Vision OCR")
def test_the_help_page_about_perks_can_only_be_closed():
    f = frame_with([("perks_help.jpg", (0, 0))])
    assert perceive.refused_at(f, 718, 748) is None
    assert perceive.refused_at(f, 720, 320) and perceive.refused_at(f, 65, 48)
    assert not perceive.perks_help(frame_with([("play_social.jpg", (0, 0))]))


@pytest.mark.skipif(sys.platform != "darwin", reason="Apple Vision OCR")
def test_the_daily_reward_panel_may_be_closed():
    f = frame_with([("daily_reward_panel.jpg", (0, 0))])
    assert perceive.daily_reward(f) and perceive.danger(f) is None and perceive.forbidden_at(f, 406, 324) is None
    assert not perceive.daily_reward(frame_with([("event_choose_insta.jpg", (0, 0))]))


@pytest.mark.skipif(sys.platform != "darwin", reason="Apple Vision OCR")
def test_only_the_tiles_of_a_free_crate_may_be_clicked_among_insta_labels():
    # The filled crate of 2026-12-25. Jack: choose Banana Farm or Super Monkey when they are offered, else anything.
    f = frame_with([("event_choose_insta.jpg", (0, 0))])
    assert perceive.danger(f) is None
    for x, y in ((1116, 337), (1219, 337), (1116, 430), (1219, 430)):
        assert perceive.forbidden_at(f, x, y) is None, (x, y)
    assert perceive.forbidden_at(f, 1167, 253)  # the label itself
    assert perceive.forbidden_at(f, 1010, 300)  # beside the tiles
    from assisted_gaming.engines.mac.ocr import Text

    words = [t for t in perceive.texts(f) if t.text.strip().upper() != "COLLECT"]
    g = frame_with([])
    g._texts = words  # type: ignore[attr-defined]  # the same label without a crate to collect
    assert perceive.featured_choice(g) is None and perceive.forbidden_at(g, 1219, 337)
    g._texts = [Text("FEATURED INSTAS", 1.0, 1085, 270, 1250, 290), Text("4/20", 1.0, 900, 465, 980, 495)]  # type: ignore[attr-defined]
    assert perceive.forbidden_at(g, 1219, 337)  # the plain event page


def test_white_outline_beats_red_sprite_parts():
    from btd6.control.placement import OWN_COLOURS, Probe

    assert Probe(0, 0, 0.0, red=339, white=1006).valid  # Boomerang on a valid spot, red headband
    # A tower's own colours: readings from the game, the last two over a reddish roof where the circle does not help.
    ninja, ice, spike = OWN_COLOURS["ninja"], OWN_COLOURS["ice"], OWN_COLOURS["spike"]
    assert Probe(0, 0, 0.0, red=833, white=959, own=ninja).valid and not Probe(0, 0, 0.23, red=1911, white=99, own=ninja).valid
    assert Probe(0, 0, 0.0, red=0, white=2228, own=ice).valid and not Probe(0, 0, 0.026, red=833, white=1267, own=ice).valid
    assert Probe(0, 0, 0.0, red=0, white=1582, own=spike).valid and not Probe(0, 0, 0.061, red=997, white=721, own=spike).valid
    assert not Probe(0, 0, 0.0, red=1000, white=200).valid  # a refused ghost's red outline
    assert not Probe(0, 0, 0.0, red=671, white=193).valid


@pytest.mark.skipif(sys.platform != "darwin", reason="Apple Vision OCR")
def test_golden_bloon_popup_ok_is_clickable():
    # Bloody Puddles 2026-11-08: the Golden Bloons tutorial says popping one earns Monkey Money.
    f = frame_with([("golden_bloon_popup.jpg", (0, 0))])
    assert perceive.danger(f) is None
    assert perceive.find(f, "OK")


def test_a_tower_the_game_moved_back_is_found_by_its_outline():
    """Tower Placement Snapping parks the held tower at the last legal spot; its place is read from the picture."""
    from types import SimpleNamespace

    from btd6.control.placement import find_ghost, ghost_mark

    def frame(at=None):
        rgb = np.full((900, 1440, 3), (120, 190, 40), np.uint8)
        rgb[330:340, 900:960] = 255  # something white that belongs to the map
        if at:
            yy, xx = np.mgrid[0:900, 0:1440]
            d = np.hypot((xx - at[0]) / 26, (yy - at[1] + 14) / 32)
            rgb[(d > 0.92) & (d < 1.05)] = 255
        return SimpleNamespace(rgb=rgb)

    base = frame()
    mark = ghost_mark(base, frame((980, 300)), 980, 300)
    x, y, share = find_ghost(base, frame((937, 338)), mark, (898, 373))
    assert abs(x - 937) <= 1 and abs(y - 338) <= 1 and share > 0.8
    assert find_ghost(base, base, mark, (898, 373)) is None  # nothing there: do not guess


@pytest.mark.skipif(sys.platform != "darwin", reason="Apple Vision OCR")
def test_the_bonus_shield_is_read():
    img = Image.new("RGB", (1440, 900), (90, 90, 90))
    img.paste(Image.open(FIX / "hud_shield_15.png").convert("RGB"), (0, 0))  # Ravine, round 5, 2026-12-25
    assert perceive.shield(img) == 15
    for name, want in (("hud_shield_dark_10.png", 10), ("hud_shield_dark_25.png", 25), ("hud_shield_barrels_25.png", 25)):  # Dark Dungeons twice, then Workshop's blue barrels
        img.paste(Image.open(FIX / name).convert("RGB"), (0, 0))
        assert perceive.shield(img) == want
    assert perceive.shield(Image.new("RGB", (1440, 900), (90, 90, 90))) is None


@pytest.mark.skipif(sys.platform != "darwin", reason="Apple Vision OCR")
def test_a_match_code_is_typed_only_on_its_own_screen_and_never_repeated():
    from btd6.control import coop
    from assisted_gaming.engines.mac.gate import Blocked
    from assisted_gaming.engines.mac.ocr import Text

    class Eng:
        def __init__(self, frame, shows):
            self.frame, self.shows, self.did = frame, shows, []

        def look(self):
            f = self.frame
            if any(d[0] == "type" for d in self.did):
                f._texts = [*perceive.texts(f), Text(self.shows, 1.0, 460, 490, 700, 535)]
            return f

        def click(self, x, y, planned=None): self.did.append(("click", x, y))
        def key(self, k): self.did.append(("key", k))
        def type_code(self, s): self.did.append(("type", s))

    join = lambda: frame_with([("join_match.jpg", (0, 0))])
    assert coop.join_screen(join()) and not coop.join_screen(frame_with([("play_social.jpg", (0, 0))]))
    e = Eng(join(), "AB0XYZ")  # the letter O read as a zero is the same code
    r = coop.enter_code(e, " abOxyz ")
    assert r.status == "verified" and e.did == [("click", 638, 513), ("type", "ABOXYZ")]
    assert "ABOXYZ" not in str(r.as_dict()).upper()
    assert coop.enter_code(Eng(join(), "QQQQQQ"), "ABCDEF").status == "unknown"
    assert coop.enter_code(Eng(join(), ""), "a b;c").status == "failed"
    typed = coop.field_text(frame_with([("join_match_typed.jpg", (0, 0))]))  # a made-up code in the real field, with the cursor behind it
    assert coop.reads_as(typed, "ZQOXIW") and not coop.reads_as(typed, "ZQOXIV") and not coop.reads_as(typed, "ZQOXI")
    with pytest.raises(Blocked):
        coop.enter_code(Eng(frame_with([("play_social.jpg", (0, 0))]), ""), "ABCDEF")


@pytest.mark.skipif(sys.platform != "darwin", reason="Apple Vision OCR")
def test_the_goals_page_of_a_season_has_a_way_back_and_nothing_else():
    f = frame_with([("season_goals.jpg", (0, 0))])
    assert perceive.refused_at(f, 65, 48) is None
    assert perceive.refused_at(f, 390, 403) and perceive.refused_at(f, 1348, 795)
    assert not perceive.season_goals(frame_with([("play_social.jpg", (0, 0))]))
    low = frame_with([("season_goals_low.jpg", (0, 0))])
    assert perceive.refused_at(low, 686, 464) is None and perceive.refused_at(low, 693, 376) is None
    assert perceive.refused_at(low, 390, 582) and perceive.refused_at(low, 1348, 795)


@pytest.mark.skipif(sys.platform != "darwin", reason="Apple Vision OCR")
def test_an_upgrade_may_be_unlocked_with_earned_experience_only():
    f = frame_with([("upgrade_tree.jpg", (0, 0))])
    for x, y in ((207, 612), (440, 455), (440, 635), (65, 48)):
        assert perceive.refused_at(f, x, y) is None, (x, y)
    assert perceive.refused_at(f, 720, 830) and perceive.refused_at(f, 1150, 50)
    from assisted_gaming.engines.mac.ocr import Text

    money = frame_with([("upgrade_tree.jpg", (0, 0))])
    money._texts = [*perceive.texts(f), Text("$500", 1.0, 180, 640, 240, 660)]  # type: ignore[attr-defined]
    assert perceive.refused_at(money, 207, 612)

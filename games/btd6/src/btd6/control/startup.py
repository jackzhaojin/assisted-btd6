"""What a person does before the first game of the day: get past the title, open the daily present, and see that a monkey is
being unlocked (Jack, 2026-12-25). It only collects what is free and looks; it never picks, buys or changes anything, and on
a screen it does not know it stops and says what it sees."""

from __future__ import annotations

import re
import subprocess
from typing import Any

from assisted_gaming.engines.mac import geometry

from . import perceive
from .surface import app
from assisted_gaming.engines import Blocked
from assisted_gaming.pause import pause

# Home, in game points on the 1440x900 picture. The holidays wrap both as presents; the places stay the same.
DAILY = (400, 540)  # left: the daily chest, free once a day
UNLOCK = (690, 610)  # middle: the monkeys still to unlock
BACK = (65, 48)
CLOSE = (406, 324)  # the X of the DAILY REWARD panel
MIDDLE = (720, 450)


def launch(wait: float = 60.0) -> bool:
    """Open the game if it is not running. True when it had to be opened."""
    try:
        geometry.find_game(app())
        return False
    except geometry.ScreenLocked:
        raise  # do not open a game nobody can see
    except geometry.GameNotFound:
        subprocess.run(["open", "-b", app().bundle], capture_output=True, timeout=10)
    for _ in range(int(wait)):
        pause(1.0)
        try:
            geometry.find_game(app())
            return True
        except geometry.GameNotFound:
            continue
    raise geometry.GameNotFound("The game was opened but its window did not appear.")


def _words(frame) -> str:
    return " | ".join(t.text.strip() for t in perceive.texts(frame))


def _click(eng, frame, at: tuple[float, float], settle: float = 2.5):
    bad = perceive.forbidden_at(frame, *at) or perceive.danger(frame)
    if bad:
        raise Blocked(f"'{bad}' is on screen; the start-up routine will not click there.", "denied")
    eng.click(*at, planned=frame.game)
    eng.wait(settle)
    return eng.look()


def _reach_home(eng, tries: int = 45):
    """Past the title. Logos come first, and a see-through window of the game's own lies over the title for up to half a minute
    after launch; both go away by themselves, so wait. Anything else that stays is reported, not clicked."""
    f = eng.look()
    for _ in range(tries):
        scr = perceive.screen(f)
        if scr == "home":
            return f
        start = perceive.find(f, "START") if scr == "title" else []
        if start:
            try:
                f = _click(eng, f, start[0].center)
                continue
            except Blocked as e:
                if e.code != "covered":
                    raise
        eng.wait(1.0)
        f = eng.look()
    if perceive.screen(f) == "home":
        return f
    raise Blocked(f"Expected the title or Home, saw: {_words(f)[:200]}", "screen")


def _daily(eng, home) -> tuple[dict[str, Any], Any]:
    """Click the left present every time: once collected it only says when the next one comes."""
    f = _click(eng, home, DAILY)
    cards: list[str] = []
    for _ in range(12):
        words = _words(f)
        if perceive.daily_reward(f):
            back = re.search(r"Return in ([\dhms ]+?) to claim", words, re.I)
            out = {"collected": cards, "already_claimed": not cards and "CLAIMED" in words.upper(), "next_in": back[1] if back else None}
            return out, _expect_home(eng, _click(eng, f, CLOSE, 1.5))
        if perceive.screen(f) == "home":
            if cards:
                return {"collected": cards, "already_claimed": False, "next_in": None}, f
            raise Blocked("The daily present did not open. Its place on Home may have changed; look and click it by hand.", "no_response")
        if perceive.reward_card(f):
            cards.append(words)
            f = _click(eng, f, MIDDLE)
        elif not perceive.texts(f):  # an opening animation
            eng.wait(1.0)
            f = eng.look()
        else:
            break
    raise Blocked(f"The daily present shows a screen the routine does not know: {_words(f)[:200]}", "screen")


def _expect_home(eng, f):
    for _ in range(5):
        if perceive.screen(f) == "home":
            return f
        eng.wait(1.0)
        f = eng.look()
    raise Blocked(f"Expected Home, saw: {_words(f)[:200]}", "screen")


def unlocking(frame) -> dict[str, Any]:
    """Read the unlock screen: which monkey the pops go to, and how many are left."""
    ts = perceive.texts(frame)
    name = next((t.text.strip().title() for t in ts if 900 <= t.center[0] <= 1230 and 370 <= t.center[1] <= 415), None)
    left = next((m[1] for t in ts if 900 <= t.center[0] <= 1230 and 420 <= t.center[1] <= 480 if (m := re.search(r"(\d[\d,]*)$", t.text.strip()))), None)
    chosen = any(t.text.strip().upper() == "SELECTED" for t in ts)
    return {"monkey": name if chosen else None, "pops_left": int(left.replace(",", "")) if chosen and left else None, "selected": chosen}


def _unlock(eng, home) -> tuple[dict[str, Any], Any]:
    f = _click(eng, home, UNLOCK)
    if "POPS GO TOWARDS UNLOCKING" not in _words(f).upper():
        raise Blocked(f"The middle present did not show the monkeys to unlock, but: {_words(f)[:200]}", "screen")
    out = unlocking(f)
    if not out["selected"]:
        out["todo"] = "No monkey is selected. Choose one on this screen (middle present on Home), look, and check that it says SELECTED."
    return out, _expect_home(eng, _click(eng, f, BACK, 1.5))


def prepare(eng) -> dict[str, Any]:
    eng.front()
    home = _reach_home(eng)
    daily, home = _daily(eng, home)
    unlock, _ = _unlock(eng, home)
    return {"daily": daily, "unlocking": unlock}

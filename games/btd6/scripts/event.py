"""The clicks around a collection event game, so that no session has to find them again. Menus only: it never plays, buys or
picks a reward, goes through the gated engine (`btd6e serve` must run), and stops at the first thing it did not expect.

  uv run python games/btd6/scripts/event.py bonus            Home > event page > the list of bonus maps
  uv run python games/btd6/scripts/event.py open X Y [hard]  a map of that list, by its place on the picture > Easy (or the one named) > Standard
  uv run python games/btd6/scripts/event.py next             after a win: Next > Home > event page > list (stops when a crate is full)
  uv run python games/btd6/scripts/event.py crate            a full crate (two or three cards), after the featured Insta was chosen by hand > list
  uv run python games/btd6/scripts/event.py goals            Home > the Social Season > its goals with their counters > Home; stops at a reward that waits
  uv run python games/btd6/scripts/event.py do STEP STEP..   single steps: "tap LABEL", "click X Y", "wait S", "expect WORDS"

Every command ends with a look; the picture is data/btd6/look.png. Places are game points on the 1440x900 picture (2026-12-25)."""

from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path

from btd6.paths import RUNTIME

ROOT = Path(__file__).resolve().parent.parent
LIST = ["click 1341 790", "wait 2", "expect bonus"]
SLOTS = (382, 265)  # the event's icon on the right of Home slides down when another event (an Odyssey) is on; never try the others: Contested Territory
CARDS = {2: (594, 845), 3: (469, 720, 971)}  # a silver chest has two cards, a gold one three (2026-12-29); all at y 445
LOOK = RUNTIME / "look.png"


class Stop(SystemExit):
    pass


def engine(*args: str) -> dict:
    out = subprocess.run(["uv", "run", "btd6e", *args], cwd=ROOT, capture_output=True, text=True).stdout.strip().splitlines()
    return json.loads(out[-1]) if out else {"ok": False, "reason": "the engine gave no answer; is `btd6e serve` running?"}


def words(look: dict) -> str:
    return " ".join(t[0] for t in look.get("text", []))


def steps(todo: list[str]) -> dict:
    for step in todo:
        verb, *rest = step.split()
        if verb == "wait":
            time.sleep(float(rest[0]))
        elif verb == "expect":
            want = " ".join(rest).lower()
            for _ in range(8):
                look = engine("look")
                if look.get("screen") == want or want in words(look).lower():
                    break
                time.sleep(1)
            else:
                raise Stop(f"STOP: expected '{want}', saw {look.get('screen')}: {words(look)[:300]}")
        else:
            done = engine(*step.split())
            if not done.get("ok"):
                raise Stop(f"STOP at '{step}': {done.get('reason')}")
    return engine("look")


def to_list() -> dict:
    for y in SLOTS:
        look = steps([f"click 1365 {y}", "wait 2"])
        if "featured insta" in words(look).lower():
            break
        if "odyssey" in words(look).lower():
            steps(["click 719 641", "wait 1"])
        steps(["click 65 48", "wait 1.5", "expect home"])
    else:
        raise Stop("STOP: no icon on the right of Home opened the collection event.")
    if "collect" in [t[0].strip().lower() for t in look.get("text", [])]:
        raise Stop("A crate is full. Choose the featured Insta (Banana Farm or Super Monkey, else any), look, then run `crate`.")
    return steps(LIST)


def cards() -> int:
    """How many closed cards lie on the dark page: with three, one is in the middle."""
    from PIL import Image

    im = Image.open(LOOK).convert("RGB")
    w, h = im.size

    def card(x: int) -> bool:
        r, g, b = im.getpixel((round((x - 40) * w / 1440), round(480 * h / 900)))
        return b > 90 and b > r + 30

    n = 3 if card(720) else 2
    if not all(card(x) for x in CARDS[n]):
        raise Stop("STOP: the cards of this crate lie somewhere new. Look at the picture and open them by hand.")
    return n


def main(argv: list[str]) -> int:
    what, rest = (argv[0], argv[1:]) if argv else ("", [])
    if what == "bonus":
        look = to_list()
    elif what == "open" and len(rest) in (2, 3) and (rest[2:] or ["easy"])[0].lower() in ("easy", "medium", "hard"):
        look = steps([f"click {rest[0]} {rest[1]}", "expect difficulty", "wait 1"])
        if "saved game" in words(look).lower():
            raise Stop("STOP: there is a saved game on this map. Ask Jack.")
        look = steps([f"tap {(rest[2:] or ['easy'])[0].upper()}", "expect mode", "tap STANDARD", "wait 4", "expect ingame"])
    elif what == "next":
        look = steps(["tap NEXT", "expect freeplay", "click 518 703", "wait 4"])
        if look.get("screen") == "home":
            look = to_list()
        elif "choose featured" in words(look).lower():
            raise Stop("A crate is full. Choose the featured Insta (Banana Farm or Super Monkey, else any), look, then run `crate`.")
        else:
            raise Stop(f"STOP: expected Home, saw: {words(look)[:300]}")
    elif what == "crate":
        steps(["tap COLLECT", "wait 3"])
        for x in CARDS[cards()]:
            look = steps([f"click {x} 445", "wait 2.3", "click 720 750", "wait 1.3"])
        print("got:", words(look))
        look = steps(["tap CONTINUE", "wait 2.5", "expect featured insta", *LIST])
    elif what == "goals":
        look = steps(["expect home", "click 850 60", "wait 2", "expect team stars", "click 720 720", "wait 2", "expect goals phase"])
        steps(["click 65 48", "wait 1.5", "expect team stars", "click 65 48", "wait 1.5", "expect home"])
    elif what == "do" and rest:
        look = steps(rest)
    else:
        print(__doc__)
        return 2
    print(look.get("screen"), look.get("hud") or "", words(look)[:600])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

"""Unlock a tower's upgrades with the experience it has earned. Read memory/procedural/skills/unlocking-upgrades.md first.
Works from a running game or from the menus, on the page of one tower's upgrades; `btd6e serve` must run, the live player must not.

  uv run python games/btd6/scripts/unlock.py show           what the page of the tower shows: its name, its XP, the chosen upgrade and its price
  uv run python games/btd6/scripts/unlock.py open           in a game: the UPGRADES button (it opens the tower chosen last in the shop), then show
  uv run python games/btd6/scripts/unlock.py take 0-0-2 1-0-0 ..   unlock these, in this order, each only if the XP is there
  uv run python games/btd6/scripts/unlock.py close          back to the game or the menu

Only "Unlock for N XP" is ever pressed: experience, never money (the engine checks the page, perceive.upgrade_tree)."""

from __future__ import annotations

import re
import sys

from event import engine, steps

COLUMNS, ROWS, BUTTON = (440, 610, 780, 949, 1119), (270, 455, 635), (207, 612)
SAME = str.maketrans("\u0410\u0412\u0415\u041a\u041c\u041d\u041e\u0420\u0421\u0422\u0425", "ABEKMHOPCTX")


def read() -> dict:
    look = engine("look")
    text = [(t[0].upper().translate(SAME), t[1], t[2]) for t in (look.get("after") or look).get("text", [])]
    number = lambda s: int(re.sub(r"\D", "", s) or 0)
    have = next((number(t) for t, x, y in text if t.startswith("XP") and y < 60), None)
    if have is None:
        raise SystemExit("This is not the page of a tower's upgrades.")
    price = next((number(t) for t, x, y in text if 60 < x < 360 and 575 < y < 655 and "XP" in t), None)
    chosen = next((t for t, x, y in text if 60 < x < 360 and 230 < y < 275), "?")
    return {"tower": next((t for t, x, y in text if y < 60 and not t.startswith("XP")), "?"), "xp": have, "chosen": chosen, "price": price}


def take(code: str) -> str:
    tiers = [int(c) for c in code.split("-")]
    path = next(i for i, n in enumerate(tiers) if n)
    steps([f"click {COLUMNS[tiers[path] - 1]} {ROWS[path]}", "wait 0.7"])
    page = read()
    if page["price"] is None:
        return f"{code} {page['chosen']}: nothing to unlock here (done already, or closed)"
    if page["price"] > page["xp"]:
        return f"{code} {page['chosen']}: costs {page['price']} XP, there are {page['xp']}"
    steps([f"click {BUTTON[0]} {BUTTON[1]}", "wait 0.9"])
    return f"{code} {page['chosen']}: unlocked for {page['price']} XP, {read()['xp']} left"


def main(argv: list[str]) -> int:
    if argv[:1] == ["take"] and len(argv) > 1 and all(re.fullmatch(r"[0-5]-[0-5]-[0-5]", a) and sorted(a.replace("-", ""))[:2] == ["0", "0"] and a != "0-0-0" for a in argv[1:]):
        for code in argv[1:]:
            print(take(code), flush=True)
        return 0
    if argv == ["close"]:
        steps(["click 65 48", "wait 1"])
        return 0
    if argv in (["show"], ["open"]):
        if argv == ["open"]:
            steps(["click 1335 70", "wait 1.2"])
        print(read())
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

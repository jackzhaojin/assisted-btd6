"""Into a private co-op match that Jack hosts. Menus only, through the gated engine (`btd6e serve` must run).

  uv run python games/btd6/scripts/coop.py code CODE     Home > Play Social > Join Match, type the code, read it back. Does not press GO
  uv run python games/btd6/scripts/coop.py go            press GO and show what comes next (the lobby: not seen yet, so nothing is clicked there)

The code is a key to a private match: do not write it into files, logs, commits or notes (this repo is public)."""

from __future__ import annotations

import sys

from event import engine, steps, words


def main(argv: list[str]) -> int:
    if argv[:1] == ["code"] and len(argv) == 2:
        steps(["expect home", "click 907 775", "wait 1.5", "expect play social", "click 605 300", "expect enter cod"])
        done = engine("code", argv[1])
        print((done.get("result") or {}).get("status") or done.get("blocked"), (done.get("result") or {}).get("note") or done.get("reason"))
        return 0 if done.get("ok") else 1
    if argv == ["go"]:
        look = steps(["expect enter cod", "click 952 510", "wait 3"])
        print(look.get("screen"), words(look)[:600])
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

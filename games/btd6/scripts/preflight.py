"""Print the knowledge to read before playing by hand: what memory/loading.md names for the game, and one tower in depth.

  uv run python games/btd6/scripts/preflight.py --map Cubism --difficulty impoppable farm village
  uv run python games/btd6/scripts/preflight.py sniper boomerang          only the towers

The live player needs none of this: `btd6 live` loads the same page itself and does not start without it."""

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEM = ROOT / "memory" / "semantic"


def section(name: str) -> str | None:
    for cat in ("primary", "military", "magic", "support"):
        for part in re.split(r"^## ", (SEM / f"towers-{cat}.md").read_text(), flags=re.M)[1:]:
            if name.lower() in part.splitlines()[0].lower():
                return "## " + part.strip()
    return None


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("towers", nargs="*")
    ap.add_argument("--map")
    ap.add_argument("--difficulty", default="easy")
    ap.add_argument("--mode", default="standard")
    a = ap.parse_args()
    if a.map:
        from btd6.cli import main as btd6

        btd6(["brief", "--map", a.map, "--difficulty", a.difficulty, "--mode", a.mode, "--text"])
    else:
        print((SEM / "towers-core.md").read_text())
    for n in a.towers:
        print(f"\n===== {n} =====\n{section(n) or 'NO SECTION FOUND: look in towers-meta.md'}")


if __name__ == "__main__":
    main()

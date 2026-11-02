"""Print the knowledge to read before playing: towers-core plus the section for each tower you plan to use.

Usage: uv run python scripts/preflight.py sniper boomerang village collection
Reads memory/semantic/towers-core.md in full, then finds each tower's section in towers-<category>.md.
"""

import re
import sys
from pathlib import Path

SEM = Path(__file__).resolve().parent.parent / "memory" / "semantic"
CATEGORIES = ["primary", "military", "magic", "support"]


def section(name: str) -> str | None:
    pat = re.compile(rf"^## .*{re.escape(name)}", re.I | re.M)
    for cat in CATEGORIES:
        text = (SEM / f"towers-{cat}.md").read_text()
        m = pat.search(text)
        if m:
            end = re.compile(r"^## ", re.M).search(text, m.end())
            return text[m.start(): end.start() if end else len(text)]
    return None


def skill(name: str) -> str | None:
    """A procedural skill whose file name contains the word, e.g. 'collection'."""
    for p in sorted((SEM.parent / "procedural" / "skills").glob(f"*{name.lower()}*.md")):
        return p.read_text()
    return None


def main(names: list[str]) -> None:
    print((SEM / "towers-core.md").read_text())
    print((SEM / "maps.md").read_text())
    for n in names:
        s = section(n) or skill(n)
        print(f"\n===== {n} =====\n{s if s else 'NO SECTION FOUND: use recall or towers-meta.md'}")


if __name__ == "__main__":
    main(sys.argv[1:])

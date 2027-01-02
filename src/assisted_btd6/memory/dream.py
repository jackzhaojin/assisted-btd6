"""The mechanical half of a dream: what is wrong with the memory as far as a program can tell. Deciding what to merge, to
settle or to retire is the other half, and needs somebody who reads (memory/procedural/skills/dreaming.md)."""

from __future__ import annotations

import re
from itertools import combinations
from pathlib import Path

from .semantic import Lesson, LessonStore

GAMES = (("easy", "standard"), ("medium", "standard"), ("hard", "standard"), ("impoppable", "standard"), ("hard abr", "abr"), ("hard chimps", "chimps"))
ALIKE = 0.33  # share of their longer words two lessons have in common before they are worth reading side by side
SMALL = set("about after again always because before being could every first from have into more most only other over that them then there they this what when where which with without".split())


def _words(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z]{4,}", text.lower()) if w not in SMALL}


def alike(lessons: list[Lesson]) -> list[tuple[float, Lesson, Lesson]]:
    out = []
    for a, b in combinations(lessons, 2):
        x, y = _words(a.text), _words(b.text)
        share = len(x & y) / max(1, min(len(x), len(y)))
        if share >= ALIKE:
            out.append((share, a, b))
    return sorted(out, key=lambda t: -t[0])


def last(root: Path) -> str:
    """The day of the last dream."""
    days = sorted(p.stem[:10] for p in (root / "dreams").glob("20*.md"))
    return days[-1] if days else ""


def faults(root: Path) -> list[str]:
    """What must not be: a test holds the memory to an empty list."""
    from ..live import loading

    page = loading.rules(root)
    store = LessonStore(root / "semantic" / "lessons.jsonl", root / "semantic" / "lessons.md")
    known = {l.id for l in store.items}
    out = loading.forgotten(root)
    if len(known) != len(store.items):
        out.append("two lessons have the same number")
    for l in store.items:
        try:
            loading.unmet(l.when, frozenset(), page.words)
        except loading.BadLoading as e:
            out.append(f"{l.id}: {e}")
        if l.retired and not any(n.startswith("retired: ") for n in l.notes):
            out.append(f"{l.id} is retired without a reason")
    return out


def report(root: Path) -> str:
    from ..live import brief, roles
    from . import Memory

    memory = Memory.open(root)
    since = last(root)
    live = [l for l in memory.semantic.lessons.items if not l.retired]
    out = [f"Last dream: {since or 'never'}. {len(live)} lessons in use, {len(memory.semantic.lessons.items) - len(live)} retired."]
    out += ["", "FAULTS (must be none)", *(f"- {f}" for f in faults(root) or ["none"])]
    new = [l for l in live if l.created[:10] >= since]
    out += ["", f"NEW SINCE THEN ({len(new)}): is it true beyond its one game? does it need a `when`?", *(f"- {l.line()[:170]}" for l in new)]
    doubt = [l for l in live if l.contradicted]
    out += ["", f"CONTRADICTED BY PLAY ({len(doubt)})", *(f"- {l.line()[:170]}" for l in doubt)]
    pairs = alike([l for l in live if not l.scope.startswith("map:")])
    out += ["", f"ALIKE ({len(pairs)}): say it once, or are they really two things?", *(f"- {a.id} {b.id} {share:.0%}: {a.text[:70]} / {b.text[:70]}" for share, a, b in pairs[:25])]
    out += ["", "WHAT A GAME READS (words, lessons, left out)"]
    for name in roles.names(root):
        for difficulty, mode in GAMES:
            if name != "solo" and mode != "standard":
                continue
            g = brief.load(memory, root, "Cubism", difficulty, roles.load(root, name), mode)
            out.append(f"- {name}, {difficulty}: {len(g.text.split()):,} words, {len(g.lessons)} lessons{' (FULL: some were cut)' if len(g.lessons) >= brief.LESSONS else ''}")
    return "\n".join(out)

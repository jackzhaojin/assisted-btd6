"""Semantic memory: what the agent knows about the game.

Two layers. Reference knowledge (towers, bloons, rounds, strategies) is seeded from online
guides and grows with research notes the agent saves when it gets stuck. Lessons are what
it concluded from its own play; each one carries how often later play confirmed or
contradicted it, so beliefs firm up or fade like a person's would.
"""

from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, Callable

KINDS = ("do", "avoid", "fact")


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:60] or "note"


def _norm(text: str) -> str:
    return re.sub(r"[^a-z0-9 ]+", "", text.lower()).strip()


@dataclass
class Lesson:
    id: str
    text: str
    scope: str  # general | map:<slug> | round:<n> | tower:<key>
    kind: str  # do | avoid | fact
    created: str
    game: str | None = None
    evidence: str | None = None
    confirmed: int = 0
    contradicted: int = 0
    notes: list[str] = field(default_factory=list)
    retired: bool = False
    # When play last confirmed or contradicted it, and the game version it was learned on.
    # Patches change the game, so an old, unconfirmed lesson deserves less trust.
    last_seen: str | None = None
    version: str | None = None
    when: str = ""  # in which kind of game it holds, in the words of memory/loading.md ("easy", "long, not chimps"); empty: in every one

    @property
    def strength(self) -> float:
        """One contradiction puts an untested lesson last; a second takes it out of play. Nothing is deleted."""
        return 1.0 + self.confirmed - 1.5 * self.contradicted

    def line(self) -> str:
        seen = (self.last_seen or self.created)[:10]
        ver = f", {self.version}" if self.version else ""
        return f"[{self.id}] ({self.kind}, {self.scope}, +{self.confirmed}/-{self.contradicted}, seen {seen}{ver}{f"; only: {self.when}" if self.when else ""}) {self.text}"


class LessonStore:
    def __init__(self, jsonl: Path, markdown: Path):
        self.jsonl = jsonl
        self.markdown = markdown
        self.items: list[Lesson] = []
        self._load()

    def _load(self) -> None:
        """Read the file again. Every change starts with this: a live player holds its store open for a whole game, and wrote
        back an old copy over a correction made meanwhile (2026-12-25). Lessons already handed out are updated in place."""
        if not self.jsonl.exists():
            return
        known = {l.id: l for l in self.items}
        self.items = []
        for line in self.jsonl.read_text().splitlines():
            if line.strip():
                now = Lesson(**json.loads(line))
                held = known.get(now.id)
                if held is not None:
                    vars(held).update(vars(now))
                self.items.append(held or now)

    def _save(self) -> None:
        self.jsonl.parent.mkdir(parents=True, exist_ok=True)
        self.jsonl.write_text("".join(json.dumps(asdict(l)) + "\n" for l in self.items))
        self.markdown.write_text(self.render())

    def get(self, lesson_id: str) -> Lesson | None:
        return next((l for l in self.items if l.id == lesson_id), None)

    def add(self, text: str, scope: str, kind: str, evidence: str | None = None, game: str | None = None,
            version: str | None = None) -> tuple[Lesson, bool]:
        """Store a lesson, or count it as confirmed if the same lesson is already known."""
        self._load()
        text, scope = text.strip(), scope.strip().lower() or "general"
        kind = kind if kind in KINDS else "fact"
        now = datetime.now().isoformat(timespec="seconds")
        for l in self.items:
            if not l.retired and _norm(l.text) == _norm(text):
                l.confirmed += 1
                l.last_seen = now
                if evidence:
                    l.notes.append(f"confirmed: {evidence}")
                self._save()
                return l, False
        lesson = Lesson(
            id=f"L{len(self.items) + 1:03d}",
            text=text,
            scope=scope,
            kind=kind,
            created=now,
            game=game,
            evidence=evidence,
            last_seen=now,
            version=version or None,
        )
        self.items.append(lesson)
        self._save()
        return lesson, True

    def judge(self, lesson_id: str, confirmed: bool, note: str = "") -> Lesson | None:
        self._load()
        l = self.get(lesson_id)
        if not l:
            return None
        if confirmed:
            l.confirmed += 1
        else:
            l.contradicted += 1
        l.last_seen = datetime.now().isoformat(timespec="seconds")
        if note:
            l.notes.append(("confirmed: " if confirmed else "contradicted: ") + note)
        self._save()
        return l

    def rewrite(self, lesson_id: str, text: str) -> Lesson | None:
        self._load()
        l = self.get(lesson_id)
        if l:
            l.notes.append(f"was: {l.text}")
            l.text = text.strip()
            self._save()
        return l

    def limit(self, lesson_id: str, when: str) -> Lesson | None:
        """Say in which kind of game a lesson holds. Its text and its count stay."""
        self._load()
        l = self.get(lesson_id)
        if l:
            l.when = when.strip()
            self._save()
        return l

    def retire(self, lesson_id: str, reason: str) -> Lesson | None:
        self._load()
        l = self.get(lesson_id)
        if l:
            l.retired = True
            l.notes.append(f"retired: {reason}")
            self._save()
        return l

    def relevant(self, map_slug: str | None, round_no: int | None, towers: set[str], limit: int = 14, scopes: tuple[str, ...] = (),
                 holds: Callable[[Lesson], bool] = lambda l: True) -> list[Lesson]:
        """The lessons that fit this moment, strongest and newest first. `scopes` narrows them for a role: general, map, coop,
        or tower:NAME. Co-op lessons (coop, coop:MAP) only come when asked for. `holds` says whether a lesson's own condition (`when`) is met."""
        def fits(l: Lesson) -> bool:
            if l.retired or l.strength <= -1 or not holds(l):
                return False
            if l.scope == "coop" or l.scope.startswith("coop:"):
                return "coop" in scopes and l.scope in ("coop", f"coop:{map_slug}")
            if scopes and l.scope not in scopes and l.scope.partition(":")[0] not in scopes:
                return False
            if l.scope == "general":
                return True
            kind, _, value = l.scope.partition(":")
            if kind == "map":
                return value == map_slug
            if kind == "tower":
                return value in towers
            if kind == "round" and round_no is not None and value.isdigit():
                return round_no - 2 <= int(value) <= round_no + 6
            return False

        picked = [l for l in self.items if fits(l)]
        # This map's own lessons always come first; more than a hundred others compete for the room that is left.
        picked.sort(key=lambda l: (l.scope in (f"map:{map_slug}", f"coop:{map_slug}"), l.strength, l.last_seen or l.created), reverse=True)
        return picked[:limit]

    def render(self) -> str:
        live = [l for l in self.items if not l.retired]
        out = [
            "# Lessons learned",
            "",
            "Written by the agent from its own play (`lessons.jsonl` is the source of truth).",
            "Format: [id] (kind, scope, +confirmed/-contradicted) lesson.",
            "",
        ]
        for scope in sorted({l.scope for l in live}):
            out.append(f"## {scope}")
            out.append("")
            for l in sorted((l for l in live if l.scope == scope), key=lambda l: -l.strength):
                out.append(f"- {l.line()}")
            out.append("")
        retired = [l for l in self.items if l.retired]
        if retired:
            out += ["## Retired", "", "Their words stand in `lessons.jsonl`.", ""]
            out += [f"- {l.id} {next((n for n in reversed(l.notes) if n.startswith('retired: ')), 'retired')}" for l in retired] + [""]
        return "\n".join(out)


def _section(text: str, heading: str, scored: bool = False):
    """The `## ` section whose title starts with `heading` (case-insensitive), up to the next `## `
    or `# ` line. An exact title (before any " (") beats a whole-word prefix, which beats any prefix,
    which beats a whole word inside the title: "Dart" finds "Dart Monkey", not "Dartling Gunner", and
    "Village" finds "Monkey Village". With `scored`, returns (rank, section)."""
    want = heading.strip().lower()
    if not want:
        return None
    lines = text.splitlines()
    best = None
    for i, line in enumerate(lines):
        if not line.startswith("## "):
            continue
        title = line[3:].strip().lower()
        short = title.split(" (")[0]
        if short == want:
            rank = 0
        elif title.startswith(want + " ") or title.startswith(want + "("):
            rank = 1
        elif title.startswith(want):
            rank = 2
        elif re.search(rf"\b{re.escape(want)}\b", short):
            rank = 3
        else:
            continue
        if best is None or rank < best[0]:
            best = (rank, i)
    if best is None:
        return None
    rank, start = best
    end = next((j for j in range(start + 1, len(lines)) if lines[j].startswith(("## ", "# "))), len(lines))
    body = "\n".join(lines[start:end]).strip()
    return (rank, body) if scored else body


class Semantic:
    def __init__(self, folder: Path):
        self.dir = folder
        self.lessons = LessonStore(folder / "lessons.jsonl", folder / "lessons.md")

    def topics(self) -> list[str]:
        skip = {"lessons", "README"}
        names = [p.stem for p in sorted(self.dir.glob("*.md")) if p.stem not in skip]
        names += [p.name for p in sorted(self.dir.glob("*.json"))]
        names += [f"research/{p.stem}" for p in sorted((self.dir / "research").glob("*.md"))]
        return names

    def read(self, topic: str) -> str:
        """A whole topic, one `## ` section of it ("towers-military#Sniper"), or, when no topic has
        that name, the section whose heading starts with it ("Sniper"). Sections keep a recall small:
        the tower guides run to 70 KB each."""
        topic = topic.strip().removesuffix(".md")
        if topic == "lessons":
            return self.lessons.render()
        name, _, heading = topic.partition("#")
        name = name.strip().removesuffix(".md")
        if not name:  # "#Sniper": no file named, search every file for the section
            topic = heading.strip()
        for path in (self.dir / f"{name}.md", self.dir / name):
            if path.is_file() and path.resolve().is_relative_to(self.dir.resolve()):
                text = path.read_text()
                if not heading.strip():
                    return text
                found = _section(text, heading)
                if found:
                    return f"(from {path.stem})\n{found}"
                heads = [l[3:].split(" (")[0] for l in text.splitlines() if l.startswith("## ")]
                return f"No section '{heading.strip()}' in {path.stem}. Sections: {', '.join(heads)}"
        hits = []
        for path in sorted(self.dir.glob("*.md")):
            if path.stem in {"lessons", "README"}:
                continue
            found = _section(path.read_text(), topic, scored=True)
            if found:
                hits.append((found[0], not path.stem.startswith("towers"), path.stem, found[1]))
        if hits:  # best match; on a tie the tower guides win ("Ninja" is the monkey, not Ninja Kiwi)
            *_, stem, text = min(hits, key=lambda h: h[:2])
            return f"(from {stem})\n{text}"
        return f"No topic '{topic}'. Topics: {', '.join(self.topics())}"

    def core(self) -> str:
        """The always-loaded tower knowledge (towers-core.md): goes into the player's and reviewer's
        instructions every game, so the basics never depend on remembering to recall them."""
        path = self.dir / "towers-core.md"
        return path.read_text().strip() if path.is_file() else ""

    def _json(self, name: str) -> Any:
        path = self.dir / name
        if not path.exists():
            return None
        try:
            return json.loads(path.read_text())
        except json.JSONDecodeError:
            return None

    def towers(self) -> list[dict[str, Any]]:
        data = self._json("towers.json")
        return data if isinstance(data, list) else []

    def rounds(self) -> dict[int, dict[str, Any]]:
        data = self._json("rounds.json") or {}
        return {int(r["round"]): r for r in data.get("rounds", []) if "round" in r}

    def is_danger(self, round_no: int | None) -> bool:
        if round_no is None:
            return False
        r = self.rounds().get(round_no)
        return bool(r and r.get("danger"))

    def threats_ahead(self, round_no: int | None, horizon: int = 6) -> list[str]:
        if round_no is None:
            return []
        rounds = self.rounds()
        out = []
        for n in range(round_no, round_no + horizon):
            r = rounds.get(n)
            if r and (r.get("danger") or r.get("notable")):
                flag = " (danger)" if r.get("danger") else ""
                out.append(f"R{n}{flag}: {r.get('notable') or 'hard round'}")
        return out

    def tower_card(self, keys: list[str]) -> str:
        """One line per tower the agent can place: hotkey id, cost, what it is good for."""
        known = {t.get("key"): t for t in self.towers()}
        lines = []
        for key in keys:
            t = known.get(key)
            if t:
                cost = t.get("base_cost_medium")
                roles = ", ".join(t.get("roles") or [])
                lines.append(f"- {key}: {t.get('name', key)}, ${cost} on Medium, {t.get('placement', '?')}, good for {roles or '?'}")
            else:
                lines.append(f"- {key}")
        return "\n".join(lines)

    def save_research(self, topic: str, notes: str, sources: list[str], game: str | None = None) -> Path:
        folder = self.dir / "research"
        folder.mkdir(parents=True, exist_ok=True)
        day = datetime.now().strftime("%Y-%m-%d")
        path = folder / f"{day}-{slug(topic)}.md"
        body = [f"# {topic}", "", f"Researched {day}" + (f" during {game}" if game else "") + ".", "", notes.strip(), ""]
        if sources:
            body += ["Sources:", ""] + [f"- {s}" for s in sources] + [""]
        if path.exists():
            path.write_text(path.read_text() + "\n---\n\n" + "\n".join(body))
        else:
            path.write_text("\n".join(body))
        return path

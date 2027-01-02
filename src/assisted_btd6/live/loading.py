"""Who reads what before a game. The rules stand in memory/loading.md, for people to read and change; this reads that page
and keeps to it. Anything it names that does not exist stops the start: until 2027-01-01 a CHIMPS game read 2,700 words about
farms it cannot build, while the discount Villages that do work there stood in a file no game ever opened."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

from .roles import Role, names

ACCOUNT = "apple-arcade-plus"  # the account the Mac plays on: its Monkey Knowledge changes some prices, and it has perks
OWN = ("map", "builds", "own builds", "solo builds", "past games", "lessons")  # put together for each game, not a file
ALWAYS = "always"


class BadLoading(ValueError):
    pass


@dataclass(frozen=True)
class Row:
    shelf: str
    what: str
    when: str


@dataclass(frozen=True)
class Rules:
    games: dict[str, frozenset[str]]
    rows: tuple[Row, ...]
    session: tuple[Row, ...]
    shelf: tuple[str, ...]  # files that are read only when somebody needs them
    roles: tuple[str, ...] = ("solo",)

    @property
    def words(self) -> frozenset[str]:
        """Every word a condition may use."""
        return frozenset({ALWAYS, "coop", "capped", *self.roles, *self.games}.union(*self.games.values()))


@dataclass
class Loaded:
    """What a game was given, and what it was not and why."""
    text: str = ""
    read: list[tuple[str, str, int]] = field(default_factory=list)  # shelf, what, words
    left: list[tuple[str, str, str]] = field(default_factory=list)  # shelf, what, the condition that did not hold
    lessons: list[str] = field(default_factory=list)

    def table(self) -> str:
        out = [f"READ: {len(self.read)} pieces, {len(self.text.split()):,} words with the rules"]
        out += [f"  {words:>6,}  {shelf}: {what}" for shelf, what, words in self.read]
        out += ["LEFT OUT"] + [f"          {shelf}: {what} (needs: {why})" for shelf, what, why in self.left]
        return "\n".join(out)


def _tables(text: str) -> dict[str, list[list[str]]]:
    """Heading -> the rows of the table under it."""
    out = {}
    for part in re.split(r"^## ", text, flags=re.M)[1:]:
        rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in part.splitlines() if l.startswith("|")]
        out[part.splitlines()[0].strip()] = rows[2:]
    return out


def rules(root: Path) -> Rules:
    page = root / "loading.md"
    if not page.exists():
        raise BadLoading(f"{page} is missing: without it nobody knows what a game has to read")
    t = _tables(page.read_text())
    try:
        found = Rules({g: frozenset(f.strip() for f in facts.split(",")) for g, facts in t["What is true in which game"]},
                      tuple(Row(*r) for r in t["What a game reads, in this order"]),
                      tuple(Row(*r) for r in t.get("What the session reads (Claude at the menus, outside a game)", [])),
                      tuple(f.strip() for files, _ in t.get("On the shelf, read when it is needed", []) for f in files.split(",")),
                      tuple(names(root)))
    except (KeyError, TypeError, ValueError) as e:
        raise BadLoading(f"{page.name} cannot be read: {e}") from e
    for row in found.rows:
        unmet(row.when, frozenset(), found.words)  # a misspelt word must not quietly leave something out
    return found


def facts(r: Rules, difficulty: str, mode: str, role: Role, top: int = 5) -> frozenset[str]:
    game = difficulty if mode == "standard" else mode
    if game not in r.games:
        raise BadLoading(f"loading.md says nothing about '{game}'. It knows: {', '.join(r.games)}")
    return r.games[game] | {game, role.name} | ({"coop"} if role.coop else set()) | ({"capped"} if top < 5 else set())


def unmet(when: str, true: frozenset[str], known: frozenset[str]) -> str:
    """The first part of a condition that does not hold, or nothing. 'long, not chimps, solo or teammate': every part must
    hold, and one of the words joined by 'or' is enough."""
    for part in (p.strip() for p in when.split(",") if p.strip()):
        ok = False
        for word in re.split(r"\s+or\s+", part):
            bare = word.removeprefix("not ").strip()
            if bare not in known:
                raise BadLoading(f"'{bare}' in the condition '{when}' is no word of loading.md")
            ok |= bare == ALWAYS or (bare in true) != word.startswith("not ")
        if not ok:
            return part
    return ""


def source(root: Path, name: str) -> Path:
    for folder in (root / "semantic", root / "accounts" / ACCOUNT, root / "procedural"):
        if (folder / f"{name}.md").is_file():
            return folder / f"{name}.md"
    raise BadLoading(f"loading.md names '{name}', and there is no such file")


def sections(text: str) -> dict[str, str]:
    """Title (without what stands in brackets) -> the section with its heading."""
    return {p.splitlines()[0].split(" (")[0].strip(): "## " + p.strip() for p in re.split(r"^## ", text, flags=re.M)[1:]}


def fetch(root: Path, what: str) -> str:
    name, _, heading = what.partition("#")
    text = source(root, name).read_text()
    if not heading:
        return text.strip()
    found = sections(text)
    if heading not in found:
        raise BadLoading(f"'{name}' has no section '{heading}'. It has: {', '.join(found)}")
    return found[heading]


def forgotten(root: Path) -> list[str]:
    """Files, and sections of files that are read by section, that stand nowhere on the page; and names on it that lead nowhere."""
    r, out = rules(root), []
    named = [row.what for row in (*r.rows, *r.session)] + list(r.shelf)
    for what in named:
        if what not in OWN:
            try:
                fetch(root, what)
            except BadLoading as e:
                out.append(str(e))
    whole = {w for w in named if "#" not in w}
    for folder, prefix in (("semantic", ""), (f"accounts/{ACCOUNT}", ""), ("procedural/skills", "skills/"), ("procedural/roles", "roles/")):
        for path in sorted((root / folder).glob("*.md")):
            name = prefix + path.stem
            if name in whole or name == "lessons" or (prefix == "roles/" and path.stem != "README"):
                continue
            by = {w.partition("#")[2] for w in named if w.startswith(name + "#")}
            out += [f"{name}#{s} is read by nobody" for s in sections(path.read_text()) if s not in by] if by else [f"{name} is read by nobody"]
    return out

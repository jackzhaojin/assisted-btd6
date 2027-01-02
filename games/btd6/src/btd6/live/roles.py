"""Roles: what the one live player is this time. A role is a small file in memory/procedural/roles/ that names the orders
it may give, which lessons concern it, and what its job is. The loop, the eyes and the hands are the same for all. What it
reads besides stands in memory/loading.md.

    ---
    about: one line for people
    orders: place peek up sell ability auto wake plan wait send
    lessons: general map tower:farm coop
    ---
    What the job is, in plain words.

A role describes a job. It never holds spots, build orders or "at round N buy X" (AGENTS.md rule 1)."""

from __future__ import annotations

import re
from dataclasses import dataclass, replace
from pathlib import Path

from .orders import VERBS

SOLO_ORDERS = ("place", "peek", "up", "sell", "aim", "clear", "ability", "auto", "collect", "start", "speed", "wake", "plan", "wait")


@dataclass(frozen=True)
class Role:
    name: str = "solo"
    about: str = "plays the whole game alone"
    orders: tuple[str, ...] = SOLO_ORDERS
    lessons: tuple[str, ...] = ()  # scopes to keep; empty means what a solo game gets
    job: str = ""

    @property
    def coop(self) -> bool:
        """Plays beside a person. Its records stay apart from the solo ones: half the income and a partner's towers
        make a different game, and a solo player must not copy such a build."""
        return self.name != "solo"

    @property
    def leads(self) -> bool:
        """Starts the rounds itself. A supporting player leaves that to the person."""
        return "start" in self.orders


SOLO = Role()


class BadRole(ValueError):
    pass


def folder(memory_root: Path) -> Path:
    return memory_root / "procedural" / "roles"


def names(memory_root: Path) -> list[str]:
    return sorted({"solo"} | {p.stem for p in folder(memory_root).glob("*.md") if p.stem != "README"})


def load(memory_root: Path, name: str = "solo") -> Role:
    path = folder(memory_root) / f"{name}.md"
    if not path.exists():
        if name == "solo":
            return SOLO
        raise BadRole(f"There is no role '{name}'. Roles: {', '.join(names(memory_root))}")
    m = re.match(r"---\n(.*?)\n---\n?(.*)", path.read_text(), re.S)
    if not m:
        raise BadRole(f"{path.name} has no header between --- lines")
    head = dict(re.findall(r"^(\w+):[ \t]*(.*)$", m[1], re.M))
    orders = tuple(head.get("orders", "").split()) or SOLO_ORDERS
    unknown = [o for o in orders if o not in VERBS]
    if unknown:
        raise BadRole(f"{path.name} names orders that do not exist: {', '.join(unknown)}")
    return Role(name, head.get("about", ""), orders, tuple(head.get("lessons", "").split()), m[2].strip())


def fit(role: Role, true: frozenset[str]) -> Role:
    """Without the orders this kind of game has no use for: nothing is sold in CHIMPS, and no farm stands there to collect from."""
    useless = {o for o, needs in (("sell", "selling"), ("collect", "income")) if needs not in true}
    return replace(role, orders=tuple(o for o in role.orders if o not in useless))

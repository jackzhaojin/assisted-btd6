"""The agent's three kinds of memory, kept as plain files under memory/ so a person can read them."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .builds import Builds
from .episodic import Episode, Episodic
from .procedural import Habit, Procedural
from .semantic import Lesson, Semantic, slug


@dataclass
class Memory:
    semantic: Semantic
    procedural: Procedural
    episodic: Episodic
    builds: Builds

    @classmethod
    def open(cls, root: Path) -> Memory:
        return cls(
            semantic=Semantic(root / "semantic"),
            procedural=Procedural(root / "procedural"),
            episodic=Episodic(root / "episodic"),
            builds=Builds(root / "procedural" / "builds"),
        )


__all__ = ["Builds", "Episode", "Episodic", "Habit", "Lesson", "Memory", "Procedural", "Semantic", "slug"]

"""The agent's three kinds of memory, kept as plain files under memory/ so a person can read them."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .episodic import Episode, Episodic
from .procedural import Habit, Procedural
from .semantic import Lesson, Semantic, slug


@dataclass
class Memory:
    semantic: Semantic
    procedural: Procedural
    episodic: Episodic

    @classmethod
    def open(cls, root: Path) -> Memory:
        return cls(
            semantic=Semantic(root / "semantic"),
            procedural=Procedural(root / "procedural"),
            episodic=Episodic(root / "episodic"),
        )


__all__ = ["Episode", "Episodic", "Habit", "Lesson", "Memory", "Procedural", "Semantic", "slug"]

"""Winning builds: what was built on a map in a game that was won, step by step, with a picture of the board.

One text file and one picture per win in `memory/procedural/builds/`, written by the live player when it wins and
read back the next time it plays that map. A build is a memory, not a script: the player gets it as text, looks at
the board it really has, and decides for itself (AGENTS.md rule 1).
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from .semantic import slug


class Builds:
    def __init__(self, folder: Path):
        self.dir = folder

    @staticmethod
    def _stem(map_name: str, difficulty: str, role: str | None) -> str:
        """Co-op wins are kept under their own names: a build made on half the income beside a partner is no solo build."""
        return f"{f'coop-{slug(role)}-' if role else ''}{slug(map_name)}-{slug(difficulty)}"

    def files(self, map_name: str, difficulty: str, role: str | None = None) -> list[Path]:
        """Every winning build here, newest first (the date is in the name)."""
        return sorted(self.dir.glob(f"{self._stem(map_name, difficulty, role)}-20*.md"), reverse=True)

    def text(self, map_name: str, difficulty: str, limit: int = 2, role: str | None = None) -> str:
        return "\n\n".join(p.read_text().strip() for p in self.files(map_name, difficulty, role)[:limit])

    def save(self, *, map_name: str, difficulty: str, day: str, lives: int | None, moves: list[dict[str, Any]], history: list[dict[str, Any]],
             board: str, episode: str, version: str | None = None, picture=None, role: str | None = None) -> Path:
        self.dir.mkdir(parents=True, exist_ok=True)
        stem = f"{self._stem(map_name, difficulty, role)}-{day}"
        n, name = 2, stem
        while (self.dir / f"{name}.md").exists():
            name, n = f"{stem}-{n}", n + 1
        lost = ", ".join(f"R{h['round']} {h['lost']}" for h in history if h.get("lost")) or "none"
        dents = ", ".join(f"R{h['round']} {h['shield_lost']}" for h in history if h.get("shield_lost"))
        out = [f"# {map_name}, {difficulty}{f', co-op as {role}' if role else ''}: won with {lives if lives is not None else '?'} lives on {day}", "",
               f"Lives lost by round: {lost}. {'Taken by the bonus shield: ' + dents + '. ' if dents else ''}Game version {version or 'unknown'}. Episode {episode}.", "",
               "What was bought, by the round it was bought before or in (places are pixels on the 1440x900 picture):"]
        out += [f"- R{r}: {'; '.join(what)}" for r, what in _by_round(moves)]
        out += ["", "The board at the end:", *(f"- {line}" for line in board.splitlines())]
        if hasattr(picture, "save"):
            picture.convert("RGB").save(self.dir / f"{name}.jpg", quality=80)
            out += ["", f"Picture: {name}.jpg"]
        path = self.dir / f"{name}.md"
        path.write_text("\n".join(out) + "\n")
        return path


def _by_round(moves: list[dict[str, Any]]) -> list[tuple[int, list[str]]]:
    """Moves grouped by round. Several upgrades of one tower in a round are one entry: where it ended up."""
    rounds: dict[int, dict[str, str]] = {}
    for i, m in enumerate(moves):
        here = rounds.setdefault(int(m.get("round") or 0), {})
        key = f"{m['did']} {m['tower']}" if m["did"] in ("up", "level") else str(i)
        here[key] = {"place": "place {tower} at ({x:.0f},{y:.0f})", "up": "{tower} to {tiers}", "level": "{tower} to {tiers}", "sell": "sell {tower}", "clear": "remove the {tower}"}[m["did"]].format(**m)
    return [(r, list(rounds[r].values())) for r in sorted(rounds)]

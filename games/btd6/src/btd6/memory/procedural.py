"""Procedural memory: how the agent actually played, and how each move turned out.

Every game is stored as a run of steps: the board before the round, the moves made, and
whether the round went clean. A habit is a move from a past run that started from the
same board on the same round. Habits that keep going clean become something the agent
can do without thinking, the way a practiced player stops deliberating over round 1.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any

from ..classic.models import Action
from .semantic import slug


@dataclass
class Habit:
    actions: list[Action]
    attempts: int
    clean: int
    games: list[str] = field(default_factory=list)

    @property
    def confidence(self) -> float:
        # Laplace rule of succession: one clean try is promising, not proven.
        return (self.clean + 1) / (self.attempts + 2)

    def describe(self) -> str:
        moves = "; ".join(a.signature() for a in self.actions) or "no moves, just start the round"
        return f"{moves} (clean {self.clean}/{self.attempts}, confidence {self.confidence:.2f})"


class Procedural:
    def __init__(self, folder: Path):
        self.dir = folder / "playbooks"

    def _path(self, map_name: str, difficulty: str) -> Path:
        return self.dir / f"{slug(map_name)}__{slug(difficulty)}.json"

    def load(self, map_name: str, difficulty: str) -> dict[str, Any]:
        path = self._path(map_name, difficulty)
        if path.exists():
            return json.loads(path.read_text())
        return {"map": map_name, "difficulty": difficulty, "runs": []}

    def _save(self, book: dict[str, Any]) -> None:
        self.dir.mkdir(parents=True, exist_ok=True)
        self._path(book["map"], book["difficulty"]).write_text(json.dumps(book, indent=1) + "\n")

    def _run(self, book: dict[str, Any], game: str) -> dict[str, Any]:
        for run in book["runs"]:
            if run["game"] == game:
                return run
        run = {"game": game, "started": datetime.now().isoformat(timespec="seconds"), "result": None, "steps": []}
        book["runs"].append(run)
        return run

    def record(self, game: str, map_name: str, difficulty: str, *, round_no: int, board_before: str,
               actions: list[Action], clean: bool, lives_lost: int | None, mode: str) -> None:
        book = self.load(map_name, difficulty)
        self._run(book, game)["steps"].append({
            "round": round_no,
            "board_before": board_before,
            "actions": [a.to_dict() for a in actions if a.shapes_board],
            "clean": clean,
            "lives_lost": lives_lost,
            "mode": mode,
        })
        self._save(book)

    def finish(self, game: str, map_name: str, difficulty: str, result: str, last_round: int | None) -> None:
        book = self.load(map_name, difficulty)
        run = self._run(book, game)
        run["result"] = result
        run["last_round"] = last_round
        self._save(book)

    def habit(self, map_name: str, difficulty: str, round_no: int, board: str, exclude_game: str | None = None) -> Habit | None:
        """The best-proven move for this round from this exact board, if one exists."""
        groups: dict[tuple[str, ...], Habit] = {}
        for run in self.load(map_name, difficulty)["runs"]:
            if run["game"] == exclude_game:
                continue
            for step in run["steps"]:
                if step["round"] != round_no or step["board_before"] != board:
                    continue
                actions = [Action.from_dict(a) for a in step["actions"]]
                key = tuple(a.signature() for a in actions)
                h = groups.setdefault(key, Habit(actions, 0, 0))
                h.attempts += 1
                h.clean += 1 if step["clean"] else 0
                h.games.append(run["game"])
        if not groups:
            return None
        return max(groups.values(), key=lambda h: (h.confidence, h.attempts))

    def summary(self, map_name: str, difficulty: str) -> str:
        runs = self.load(map_name, difficulty)["runs"]
        if not runs:
            return "No games played on this map and difficulty yet."
        lines = []
        for run in runs[-5:]:
            steps = run["steps"]
            leaks = sum(1 for s in steps if not s["clean"])
            auto = sum(1 for s in steps if s["mode"] == "auto")
            lines.append(
                f"- {run['game']}: {run.get('result') or 'unfinished'} at round {run.get('last_round') or (steps[-1]['round'] if steps else '?')}, "
                f"{len(steps)} rounds, {leaks} with leaks, {auto} on autoplay"
            )
        return "\n".join(lines)

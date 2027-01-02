"""The games that are here. A game is a folder games/<id>/ with a game.toml, which names its pack: the object that can play it.

    [game]
    name = "My Game"
    pack = "mygame.pack:PACK"
    engines = ["sim"]            the engines it can be played with, the usual one first
    random_play = 0.14           what random orders reach, as a floor to compare with
    [scenarios.hill]             what can be played and compared; the values are the pack's own business
    seed = 1"""

from __future__ import annotations

import importlib
import tomllib
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Protocol

from .bench.record import Outcome, Run
from .minds import Mind
from .paths import GAMES


@dataclass(frozen=True)
class Scenario:
    id: str
    title: str
    settings: dict[str, Any] = field(default_factory=dict)


class Pack(Protocol):
    def play(self, scenario: Scenario, open_mind: Callable[[str], Mind], run: Run, *, engine: str, learned: str) -> Outcome:
        """Play one game from start to end. `open_mind(system)` starts whoever plays, with the game's instructions. Raises
        bench.record.Void when the machinery failed and not the player."""
        ...


@dataclass(frozen=True)
class Game:
    id: str
    folder: Path
    name: str
    what: str
    terms: str
    engines: tuple[str, ...]
    needs: str  # what has to be running before it can be played; empty for a game that is only code
    scenarios: dict[str, Scenario]
    pack_path: str
    floor: float | None = None  # the score of random play

    def pack(self) -> Pack:
        module, _, name = self.pack_path.partition(":")
        return getattr(importlib.import_module(module), name)

    def scenario(self, name: str) -> Scenario:
        if name not in self.scenarios:
            raise KeyError(f"{self.name} has no scenario '{name}'. It has: {', '.join(self.scenarios)}")
        return self.scenarios[name]


def read(folder: Path) -> Game:
    t = tomllib.loads((folder / "game.toml").read_text())
    g = t["game"]
    scenarios = {k: Scenario(k, v.get("title", k), {a: b for a, b in v.items() if a != "title"}) for k, v in t.get("scenarios", {}).items()}
    return Game(folder.name, folder, g["name"], g["what"], g["terms"], tuple(g["engines"]), g.get("needs", ""), scenarios, g["pack"], g.get("random_play"))


def all_games(root: Path = GAMES) -> dict[str, Game]:
    return {p.parent.name: read(p.parent) for p in sorted(root.glob("*/game.toml"))}


def find(name: str) -> Game:
    games = all_games()
    if name not in games:
        raise KeyError(f"There is no game '{name}'. There are: {', '.join(games)}")
    return games[name]

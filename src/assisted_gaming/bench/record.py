"""The record of a run: everything needed to say later what was compared with what. It is written when a run begins, so that one
that breaks off leaves a trace too."""

from __future__ import annotations

import hashlib
import json
import platform
import subprocess
import time
from dataclasses import asdict, dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any

from .. import __version__
from ..paths import REPO, data

SCHEMA = 1


class Void(RuntimeError):
    """The machinery failed, not the player: a login, a limit, an engine that could not act. Listed, never counted."""


@dataclass
class Outcome:
    share: float  # 0 to 1: how much of the whole game was done. The one number that can be compared between games
    won: bool
    points: float = 0.0  # in the game's own measure
    note: str = ""
    stats: dict[str, Any] = field(default_factory=dict)


def _git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=REPO, capture_output=True, text=True).stdout.strip()


def provenance(memory: Path | None = None) -> dict[str, Any]:
    """Which state of this repository plays: its commit, whether code or settings were changed since, and the last commit of the game's memory."""
    out = {"app": __version__, "commit": _git("rev-parse", "--short", "HEAD"), "changed": bool(_git("status", "--porcelain", "--untracked-files=no", "--", "src", "games", "config", "pyproject.toml", "uv.lock")),
           "machine": f"{platform.system()} {platform.machine()}", "python": platform.python_version()}
    if memory is not None and memory.exists():
        out["memory"] = _git("log", "-1", "--format=%h", "--", str(memory))
    return out


class Counted:
    """A mind whose answers are added up in the record of a run. Everything else goes straight through."""

    def __init__(self, mind, run: Run):
        self._mind, self._run = mind, run

    def __getattr__(self, name):
        return getattr(self._mind, name)

    def poll(self):
        from ..minds import Done

        out = self._mind.poll()
        for e in out:
            if isinstance(e, Done) and not e.error:
                self._run.answered(e)
                if self._run.looks == 1 and hasattr(self._mind, "about"):
                    self._run.know(player=self._mind.about())  # now it is known which model answers
        return out


class Run:
    """One game played by one mind, on disk: run.json and steps.jsonl in data/bench/<id>/."""

    def __init__(self, game: str, scenario: str, mind: str, *, engine: str = "", learned: str = "off", series: str = "", memory: Path | None = None, root: Path | None = None):
        now = datetime.now()
        self.root = root or data("bench")
        stem = f"{now:%Y%m%d-%H%M%S}-{game}-{scenario}-{mind.replace(':', '-').replace('/', '-')}"
        self.dir, n = self.root / stem, 2
        while self.dir.exists():
            self.dir, n = self.root / f"{stem}-{n}", n + 1
        self.dir.mkdir(parents=True)
        self._t0 = time.monotonic()
        self.tokens = {"new": 0, "cached": 0, "out": 0}
        self.looks, self.first = 0, []
        self.record: dict[str, Any] = {"schema": SCHEMA, "id": self.dir.name, "series": series, "game": game, "scenario": scenario, "mind": mind, "engine": engine, "learned": learned,
                                       "started": now.isoformat(timespec="seconds"), "state": "running", **provenance(memory)}
        self._steps = open(self.dir / "steps.jsonl", "w")
        self._save()

    def _save(self) -> None:
        (self.dir / "run.json").write_text(json.dumps(self.record, indent=1) + "\n")

    def know(self, **facts: Any) -> None:
        self.record.update(facts)
        self._save()

    def prompt(self, system: str) -> None:
        """The instructions, kept as text and named by their fingerprint: two runs with the same one read the same words."""
        (self.dir / "system.md").write_text(system)
        self.know(prompt=hashlib.sha256(system.encode()).hexdigest()[:12], prompt_words=len(system.split()))

    def log(self, kind: str, **what: Any) -> None:
        self._steps.write(json.dumps({"t": round(time.monotonic() - self._t0, 2), "kind": kind, **what}, default=str) + "\n")
        self._steps.flush()

    def answered(self, done) -> None:
        """Add up what an answer took (a minds.Done)."""
        self.looks += 1
        if done.first is not None:
            self.first.append(round(done.first, 2))
        for k in self.tokens:
            self.tokens[k] += done.tokens.get(k, 0)

    def end(self, outcome: Outcome | None, void: str = "") -> dict[str, Any]:
        seconds = round(time.monotonic() - self._t0, 1)
        first = sorted(self.first)
        self.know(state="void" if outcome is None else "done", void=void, seconds=seconds, looks=self.looks, tokens=self.tokens,
                  first_median=first[len(first) // 2] if first else None, ended=datetime.now().isoformat(timespec="seconds"),
                  **(asdict(outcome) if outcome is not None else {}))
        self._steps.close()
        return self.record

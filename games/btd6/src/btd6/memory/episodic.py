"""Episodic memory: what happened, round by round, with pictures.

Each game gets a folder: game.json, rounds.jsonl (the record), journal.md (the story, for
reading along), shots/ (every screenshot, not committed) and moments/ (the few the agent
chose to keep, like the round it lost or the first time a new tower saved it).
"""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Any

from PIL import Image

from assisted_gaming.pictures import shrink
from .semantic import slug


class Episode:
    def __init__(self, folder: Path):
        self.dir = folder
        self.id = folder.name
        (folder / "shots").mkdir(parents=True, exist_ok=True)
        (folder / "moments").mkdir(exist_ok=True)

    @classmethod
    def start(cls, root: Path, map_name: str, difficulty: str, mode: str, player: str | None = None) -> Episode:
        now = datetime.now()
        name = f"{now:%Y-%m-%d-%H%M%S}-{slug(map_name)}-{slug(difficulty)}"
        n = 2
        while (root / name).exists():
            name = f"{now:%Y-%m-%d-%H%M%S}-{slug(map_name)}-{slug(difficulty)}-{n}"
            n += 1
        ep = cls(root / name)
        ep._write_meta({
            "id": name,
            "map": map_name,
            "difficulty": difficulty,
            "mode": mode,
            "player": player,
            "started": now.isoformat(timespec="seconds"),
            "result": None,
        })
        ep.journal(f"# {map_name}, {difficulty}\n\nStarted {now:%Y-%m-%d %H:%M} in {mode} mode.\n")
        return ep

    @property
    def meta(self) -> dict[str, Any]:
        return json.loads((self.dir / "game.json").read_text())

    def _write_meta(self, meta: dict[str, Any]) -> None:
        (self.dir / "game.json").write_text(json.dumps(meta, indent=1) + "\n")

    def know(self, **facts: Any) -> None:
        """Add facts to the record of the game: who played it, on which state of the code and the memory."""
        self._write_meta(self.meta | facts)

    def shot(self, name: str, img: Image.Image, width: int = 1280) -> Path:
        path = self.dir / "shots" / f"{name}.jpg"
        shrink(img, width).convert("RGB").save(path, quality=80)
        return path

    def moment(self, img: Image.Image, caption: str, round_no: int | None) -> Path:
        existing = len(list((self.dir / "moments").glob("*.jpg")))
        tag = f"r{round_no:03d}" if round_no else "r000"
        path = self.dir / "moments" / f"{existing + 1:02d}-{tag}-{slug(caption)[:40]}.jpg"
        shrink(img, 960).convert("RGB").save(path, quality=78)
        with open(self.dir / "moments.md", "a") as f:
            f.write(f"- ![{caption}](moments/{path.name}) Round {round_no or '?'}: {caption}\n")
        return path

    def log_round(self, record: dict[str, Any]) -> None:
        with open(self.dir / "rounds.jsonl", "a") as f:
            f.write(json.dumps(record) + "\n")

    def rounds(self) -> list[dict[str, Any]]:
        path = self.dir / "rounds.jsonl"
        if not path.exists():
            return []
        return [json.loads(l) for l in path.read_text().splitlines() if l.strip()]

    def journal(self, text: str) -> None:
        with open(self.dir / "journal.md", "a") as f:
            f.write(text.rstrip() + "\n\n")

    def finish(self, result: str, last_round: int | None, summary: str | None = None) -> None:
        meta = self.meta
        meta.update({"result": result, "last_round": last_round, "ended": datetime.now().isoformat(timespec="seconds")})
        self._write_meta(meta)
        if summary:
            (self.dir / "summary.md").write_text(summary.rstrip() + "\n")


class Episodic:
    def __init__(self, folder: Path):
        self.dir = folder

    def games(self, map_name: str | None = None) -> list[dict[str, Any]]:
        out = []
        for meta_path in sorted(self.dir.glob("*/game.json")):
            meta = json.loads(meta_path.read_text())
            if map_name is None or slug(meta.get("map", "")) == slug(map_name):
                summary = meta_path.parent / "summary.md"
                meta["summary"] = summary.read_text() if summary.exists() else None
                out.append(meta)
        return out

    def recollection(self, map_name: str, limit: int = 3, coop: bool = False) -> str:
        """Short memories of the last few games on this map, newest last. Solo and co-op games are kept apart."""
        games = [g for g in self.games(map_name) if g.get("result") and ("co-op" in (g.get("mode") or "")) == coop][-limit:]
        if not games:
            return "No finished games on this map yet."
        parts = []
        for g in games:
            head = f"{g['id']}: {g['result']} at round {g.get('last_round') or '?'}"
            summary = (g.get("summary") or "").strip()
            parts.append(head + ("\n" + summary[:900] if summary else ""))
        return "\n\n".join(parts)

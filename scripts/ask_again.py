"""Ask Claude about saved moments of real games again, with other instructions, and compare. No game and no mouse needed.
The idea is from AgenticSTS (knowledge/2026-12-25-game-agent-landscape.md, idea 3).

  uv run python scripts/ask_again.py --old before.md ...        see --help

Only moments that opened a conversation are used: the first look of a game, and the look right after the conversation was
renewed. Every other look leans on what was said before it. Uses the plan login, like the live player."""

from __future__ import annotations

import argparse
import json
import re
import tempfile
import time
from pathlib import Path

from PIL import Image

from assisted_btd6.live import brief, roles
from assisted_btd6.live.mind import ClaudeMind, Done, Line
from assisted_btd6.live.orders import Unclear, parse
from assisted_btd6.memory import Memory

ROOT = Path(__file__).resolve().parent.parent
LIVE = ROOT / ".btd6-engine" / "live"


def moments(game: Path) -> list[tuple[int, str, Path | None]]:
    """(look number, text, picture) of every look that opened a conversation."""
    out, opens = [], True
    for line in (game / "log.jsonl").read_text().splitlines():
        d = json.loads(line)
        if d["kind"] == "renewed":
            opens = True
        elif d["kind"] == "look" and opens:
            shot = next(iter(game.glob(f"{d['ask']:04d}-*.jpg")), None)
            out.append((d["ask"], d["text"], shot))
            opens = False
    return out


def ask(systems: dict[str, str], questions: list[tuple[str, str, Path | None]], times: int, model: str, effort: str, at_once: int = 6) -> list[dict]:
    """Every question, `times` times, with each set of instructions, a fresh conversation each."""
    todo = [(name, q, n) for q in questions for n in range(times) for name in systems]
    done, running = [], []
    with tempfile.TemporaryDirectory() as empty:
        while todo or running:
            while todo and len(running) < at_once:
                name, q, _ = todo.pop(0)
                mind = ClaudeMind(systems[name], model, effort, empty)
                mind.ask(q[1], Image.open(q[2]).convert("RGB") if q[2] else None)
                running.append((mind, {"with": name, "about": q[0], "lines": [], "first": None}))
            for item in list(running):
                mind, got = item
                for e in mind.poll():
                    if isinstance(e, Line):
                        got["lines"].append(e.text)
                    elif isinstance(e, Done):
                        got["first"], got["error"] = e.first, e.error
                        mind.close()
                        running.remove(item)
                        done.append(got)
            time.sleep(0.02)
    return done


def verdict(lines: list[str], verbs) -> str:
    bad = 0
    for l in lines:
        try:
            parse(l, verbs)
        except Unclear:
            bad += 1
    return f"{len(lines)} orders" + (f", {bad} NOT AN ORDER" if bad else "")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--games", nargs="*", default=[], help="folders in .btd6-engine/live, or parts of their names")
    ap.add_argument("--look", help="a made-up look instead: a text file")
    ap.add_argument("--map", help="the map for a made-up look")
    ap.add_argument("--difficulty", default="easy")
    ap.add_argument("--mode", default="standard", help="for a made-up look; a saved game knows its own")
    ap.add_argument("--top", type=int, default=5)
    ap.add_argument("--looks", nargs="*", type=int, help="only these look numbers of a game")
    ap.add_argument("--role", nargs="*", default=["solo"], help="compare roles")
    ap.add_argument("--then", action="store_true", help="also compare with the instructions the game was played with")
    ap.add_argument("--times", type=int, default=2)
    ap.add_argument("--model", default="claude-opus-5-6")
    ap.add_argument("--effort", default="low")
    a = ap.parse_args()
    root = ROOT / "memory"
    memory = Memory.open(root)
    jobs = []
    if a.look:
        jobs.append((a.map, a.difficulty, a.mode, a.top, None, [("made-up look", Path(a.look).read_text(), None)]))
    for part in a.games:
        for g in sorted(p for p in LIVE.iterdir() if p.is_dir() and part in p.name):
            start = json.loads((g / "log.jsonl").read_text().splitlines()[0])
            mode = start.get("mode", "standard")
            jobs.append((start["map"], start["difficulty"] + ("" if mode == "standard" else f" {mode}"), mode, a.top, g, [(f"{g.name} look {n}", t, s) for n, t, s in moments(g) if not a.looks or n in a.looks]))
    for map_name, difficulty, mode, top, game, questions in jobs:
        parts = {r: roles.load(root, r) for r in a.role}
        systems = {(r if len(parts) > 1 else "now"): brief.standing(memory, root, map_name, difficulty, p, mode, top) for r, p in parts.items()}
        if a.then and game is not None:
            systems = {"then": (game / "system.md").read_text()} | systems
        got = ask(systems, questions, a.times, a.model, a.effort)
        for about in dict.fromkeys(q[0] for q in questions):
            print(f"\n=== {map_name} {difficulty}, {about}")
            for name in systems:
                verbs = parts[name].orders if name in parts else None
                for g in (g for g in got if g["about"] == about and g["with"] == name):
                    first = f"{g['first']:.2f} s" if g["first"] else g.get("error")
                    print(f"[{name}] {first}, {verdict(g['lines'], verbs)}: " + " / ".join(re.sub(r"\s+", " ", l) for l in g["lines"]))


if __name__ == "__main__":
    main()

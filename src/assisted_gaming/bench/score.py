"""What the runs say, and how sure one can be of it. No ratings and no averages over different games: a table for each game, the
number of runs beside every number, and an interval that shows how little a few games prove."""

from __future__ import annotations

import json
import math
import random
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from ..paths import REPO, data

RESULTS = REPO / "bench" / "results.jsonl"  # the runs that are published, one a line


def wilson(wins: int, runs: int, z: float = 1.96) -> tuple[float, float]:
    """The range the true share of wins lies in, 19 times of 20. Five wins of five only say: more than 57 %."""
    if not runs:
        return 0.0, 1.0
    p, n = wins / runs, runs
    middle, width = p + z * z / (2 * n), z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return max(0.0, (middle - width) / (1 + z * z / n)), min(1.0, (middle + width) / (1 + z * z / n))


def spread(values: list[float], rounds: int = 2000) -> tuple[float, float]:
    """The range of the average, found by drawing the same runs again and again. With one run there is none."""
    if len(values) < 2:
        return 0.0, 1.0
    dice, n = random.Random(0), len(values)
    means = sorted(sum(dice.choice(values) for _ in range(n)) / n for _ in range(rounds))
    return means[int(0.025 * rounds)], means[int(0.975 * rounds)]


def collect(root: Path | None = None) -> list[dict[str, Any]]:
    """Every run on this machine."""
    return [json.loads(p.read_text()) for p in sorted((root or data("bench")).glob("*/run.json"))]


def published(path: Path = RESULTS) -> list[dict[str, Any]]:
    return [json.loads(l) for l in path.read_text().splitlines() if l.strip()] if path.exists() else []


def publish(runs: list[dict[str, Any]], path: Path = RESULTS) -> int:
    """Add runs to the published list, each once. Running and broken-off ones stay out; void ones go in, as void."""
    have = {r["id"] for r in published(path)}
    new = [r for r in runs if r["id"] not in have and r["state"] in ("done", "void")]
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a") as f:
        f.writelines(json.dumps(r) + "\n" for r in new)
    return len(new)


@dataclass
class Row:
    mind: str
    runs: int
    share: float
    low: float
    high: float
    wins: int
    win_low: float
    win_high: float
    seconds: float  # of a whole game
    first: float | None  # seconds to the first line of an answer
    out_tokens: float  # written, per game
    missed: float  # lines that were no order, per game
    void: int
    by_scenario: dict[str, list[float]]


def same(r: dict[str, Any]) -> tuple:
    """Runs are compared only when these agree."""
    return r["game"], r["learned"], r["engine"]


def tables(runs: list[dict[str, Any]]) -> dict[tuple, list[Row]]:
    """(game, learned, engine) -> the minds, best first."""
    groups: dict[tuple, dict[str, list[dict]]] = defaultdict(lambda: defaultdict(list))
    for r in runs:
        if r["state"] in ("done", "void"):
            groups[same(r)][r["mind"]].append(r)
    out = {}
    for key, minds in groups.items():
        rows = []
        for mind, mine in minds.items():
            done = [r for r in mine if r["state"] == "done"]
            shares, wins = [r["share"] for r in done], sum(r["won"] for r in done)
            by: dict[str, list[float]] = defaultdict(list)
            for r in done:
                by[r["scenario"]].append(r["share"])
            n = max(1, len(done))
            firsts = [r["first_median"] for r in done if r.get("first_median") is not None]
            rows.append(Row(mind, len(done), sum(shares) / n, *spread(shares), wins, *wilson(wins, len(done)), sum(r["seconds"] for r in done) / n,
                            sum(firsts) / len(firsts) if firsts else None, sum(r["tokens"]["out"] for r in done) / n,
                            sum(r.get("stats", {}).get("not_orders", 0) for r in done) / n, len(mine) - len(done), dict(by)))
        out[key] = sorted(rows, key=lambda r: -r.share)
    return out


def text(runs: list[dict[str, Any]]) -> str:
    out = []
    for (game, learned, engine), rows in tables(runs).items():
        out += [f"## {game}" + (f", {engine} engine" if engine else "") + (f", memory {learned}" if learned != "off" else ""), "",
                "| Mind | Games | Score | 95 % range | Wins | Seconds a game | First word | Words that were no order | Void |", "|---|---|---|---|---|---|---|---|---|"]
        for r in rows:
            out.append(f"| {r.mind} | {r.runs} | **{r.share:.0%}** | {f'{r.low:.0%} to {r.high:.0%}' if r.runs > 1 else 'one game'} | {r.wins} of {r.runs} | {r.seconds:.0f} | "
                       f"{f'{r.first:.1f} s' if r.first is not None else '-'} | {r.missed:.1f} | {r.void or ''} |")
        out.append("")
    return "\n".join(out) or "No runs yet."

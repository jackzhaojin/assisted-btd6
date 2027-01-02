"""The published results as a page (bench/index.html: one chart for each game, no other files needed) and as a table
(bench/README.md, for reading on GitHub). Both are drawn from bench/results.jsonl and never edited by hand."""

from __future__ import annotations

import html
from pathlib import Path
from typing import Any

from .. import games
from ..paths import REPO
from . import score

MAKERS = {"claude": ("Anthropic", 1), "codex": ("OpenAI", 2), "antigravity": ("Google", 3)}  # harness -> maker and its colour, always the same
LEFT, WIDTH, ROW, TOP = 230, 560, 46, 34

STYLE = """
:root{--surface:#fff;--ink:#191919;--soft:#666;--line:#e4e4e4;--s1:#257de0;--s2:#f47230;--s3:#00b894;--s0:#8a8a8a}
@media (prefers-color-scheme:dark){:root{--surface:#191919;--ink:#efefef;--soft:#9c9c9c;--line:#333;--s1:#338ced;--s2:#e76624;--s3:#00a888;--s0:#8a8a8a;color-scheme:dark}}
*{box-sizing:border-box}body{margin:0;background:var(--surface);color:var(--ink);font:15px/1.55 system-ui,sans-serif}
main{max-width:880px;margin:0 auto;padding:40px 24px 64px}h1{font-size:28px;margin:0 0 6px}h2{font-size:20px;margin:44px 0 2px}p{margin:4px 0 12px}.soft{color:var(--soft)}
svg{width:100%;height:auto;display:block;margin:8px 0 4px;font:13px system-ui,sans-serif}svg text{fill:var(--ink)}svg .soft{fill:var(--soft)}
.key{display:flex;gap:18px;flex-wrap:wrap;color:var(--soft);font-size:13px}.key i{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:6px}
.wide{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:13px;font-variant-numeric:tabular-nums}th,td{text-align:right;padding:6px 7px;border-bottom:1px solid var(--line);white-space:nowrap}
th:first-child,td:first-child{text-align:left}th{color:var(--soft);font-weight:500}
#tip{position:fixed;pointer-events:none;background:var(--ink);color:var(--surface);padding:6px 10px;border-radius:6px;font-size:13px;max-width:320px;opacity:0;transition:opacity .1s}
[data-tip]:focus{outline:2px solid var(--soft)}"""
SCRIPT = """const t=document.getElementById('tip');const show=(e,x,y)=>{t.textContent=e.dataset.tip;t.style.opacity=1;t.style.left=Math.min(x+12,innerWidth-t.offsetWidth-8)+'px';t.style.top=(y+14)+'px'};
document.querySelectorAll('[data-tip]').forEach(e=>{e.addEventListener('pointermove',v=>show(e,v.clientX,v.clientY));e.addEventListener('pointerleave',()=>t.style.opacity=0);
e.addEventListener('focus',()=>{const r=e.getBoundingClientRect();show(e,r.left,r.bottom)});e.addEventListener('blur',()=>t.style.opacity=0)})"""


def short(mind: str) -> tuple[str, str]:
    """('Opus 5.6', 'low') from claude:claude-opus-5-6:low."""
    _, model, effort = mind.split(":")
    words = model.removeprefix("claude-").split("-")
    name = [w for w in words if not w.replace(".", "").isdigit()]
    number = ".".join(w for w in words if w.replace(".", "").isdigit())
    if model.startswith("gpt"):
        return f"GPT-{number} {' '.join(name[1:]).title()}".strip(), effort
    return f"{' '.join(name).title()} {number}".strip(), effort


def chart(rows: list[score.Row], runs: list[dict[str, Any]], floor: float | None) -> str:
    """A row for each mind: every game a small dot, the average a large one, the line its 95 % range."""
    x = lambda v: LEFT + v * WIDTH
    height = TOP + ROW * len(rows) + 30
    out = [f'<svg viewBox="0 0 {LEFT + WIDTH + 70} {height}" role="img" aria-label="Score of each mind with its range">']
    for v in (0, 0.25, 0.5, 0.75, 1):
        out.append(f'<line x1="{x(v)}" x2="{x(v)}" y1="{TOP - 8}" y2="{height - 26}" stroke="var(--line)"/><text class="soft" x="{x(v)}" y="{height - 8}" text-anchor="middle">{v:.0%}</text>')
    if floor is not None:
        out.append(f'<line x1="{x(floor)}" x2="{x(floor)}" y1="{TOP - 8}" y2="{height - 26}" stroke="var(--soft)" stroke-dasharray="3 4"/><text class="soft" x="{x(floor)}" y="{TOP - 14}" text-anchor="middle">random play</text>')
    for i, r in enumerate(rows):
        y, (name, effort) = TOP + ROW * i + ROW / 2, short(r.mind)
        colour = f"var(--s{MAKERS.get(r.mind.split(':')[0], ('', 0))[1]})"
        out.append(f'<text x="0" y="{y - 1}" font-weight="600">{html.escape(name)}</text><text class="soft" x="0" y="{y + 15}">effort {effort}, {r.runs} game{"s" * (r.runs != 1)}</text>')
        if not r.runs:
            out.append(f'<text class="soft" x="{LEFT + WIDTH + 64}" y="{y + 5}" text-anchor="end">only void games</text>')
            continue
        out.append(f'<line x1="{x(r.low):.1f}" x2="{x(r.high):.1f}" y1="{y}" y2="{y}" stroke="{colour}" stroke-width="2" stroke-linecap="round"/>')
        mine = [q for q in runs if q["mind"] == r.mind and q["state"] == "done"]
        seen: dict[float, int] = {}
        for q in sorted(mine, key=lambda q: q["share"]):
            n = seen[q["share"]] = seen.get(q["share"], -1) + 1  # games with the same score stand above each other
            tip = html.escape(f"{name} on {q['scenario']}: {q['share']:.0%}. {q['note']} {q['seconds']:.0f} s", quote=True)
            out.append(f'<circle cx="{x(q["share"]):.1f}" cy="{y + 12 - 6 * n if n < 2 else y - 6 * n:.1f}" r="3.5" fill="{colour}" fill-opacity=".45"/><circle data-tip="{tip}" cx="{x(q["share"]):.1f}" cy="{y + 12 - 6 * n if n < 2 else y - 6 * n:.1f}" r="9" fill="transparent"/>')
        tip = html.escape(f"{name}: {r.share:.0%} on average, 95 % range {r.low:.0%} to {r.high:.0%}, {r.wins} of {r.runs} won", quote=True)
        out.append(f'<circle data-tip="{tip}" tabindex="0" cx="{x(r.share):.1f}" cy="{y}" r="7" fill="{colour}" stroke="var(--surface)" stroke-width="2"/>')
        out.append(f'<text x="{LEFT + WIDTH + 64}" y="{y + 5}" text-anchor="end" font-weight="600">{r.share:.0%}</text>')
    return "".join(out) + "</svg>"


def table(rows: list[score.Row]) -> str:
    head = "".join(f"<th>{h}</th>" for h in ("Mind", "Games", "Score", "95 % range", "Won", "Seconds a game", "First word", "Written, tokens", "No order", "Void"))
    body = "".join(
        "<tr>" + "".join(f"<td>{c}</td>" for c in (html.escape(" ".join(short(r.mind))), r.runs, f"{r.share:.0%}" if r.runs else "-", f"{r.low:.0%} to {r.high:.0%}", f"{r.wins} of {r.runs}",
                                                    f"{r.seconds:.0f}", f"{r.first:.1f} s" if r.first is not None else "-", f"{r.out_tokens:,.0f}", f"{r.missed:.1f}", r.void)) + "</tr>" for r in rows)
    return f'<div class="wide"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


def draw(runs: list[dict[str, Any]]) -> str:
    known, parts = games.all_games(), []
    for (game, learned, engine), rows in score.tables(runs).items():
        g = known.get(game)
        mine = [r for r in runs if score.same(r) == (game, learned, engine)]
        makers = sorted({MAKERS.get(r.mind.split(":")[0], ("Other", 0)) for r in rows}, key=lambda m: m[1])
        key = "".join(f'<span><i style="background:var(--s{n})"></i>{m}</span>' for m, n in makers)
        maps = len({r["scenario"] for r in mine})
        about = f"{len(mine)} games on {maps} scenario{'s' * (maps != 1)}, {engine or 'no'} engine, {'without memory of earlier games' if learned == 'off' else 'memory ' + learned}"
        parts.append(f"<h2>{html.escape(g.name if g else game)}</h2><p class=soft>{html.escape(g.what if g else '')}<br>{about}.</p><div class=key>{key}<span>large dot: average; small dots: single games; line: 95 % range</span></div>"
                     + chart(rows, mine, g.floor if g else None) + table(rows))
    return (f"<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>Which model plays best?</title><style>{STYLE}</style><main>"
            "<h1>Which model plays best?</h1><p class=soft>The same game, the same words and pictures, the same number of looks for everybody. Few games prove little: where two lines overlap, nobody has won yet.</p>"
            + "".join(parts) + f"</main><div id=tip role=status></div><script>{SCRIPT}</script></html>")


def write(runs: list[dict[str, Any]], folder: Path | None = None) -> Path:
    folder = folder or REPO / "bench"
    folder.mkdir(parents=True, exist_ok=True)
    page = folder / "index.html"
    page.write_text(draw(runs))
    (folder / "README.md").write_text(
        "# Which model plays best?\n\nDrawn by `uv run gaming publish` from [results.jsonl](results.jsonl); [index.html](index.html) has the charts. How a contest is held and what it can and cannot show: "
        "[../skills/running-a-contest.md](../skills/running-a-contest.md).\n\nScore: how much of a game was done, 0 to 100 %. The range is where the true average lies 19 times of 20; where two ranges overlap, nobody has won yet.\n\n"
        + score.text(runs) + "\n")
    return page

"""What you see in the terminal while it plays: the agent thinking out loud, its hands, and
how each round felt."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from rich.console import Console as RichConsole
from rich.panel import Panel

from .models import Hud


class Console:
    def __init__(self, quiet: bool = False):
        self.c = RichConsole(highlight=False)
        self.quiet = quiet

    def say(self, text: str) -> None:
        self.c.print(text)

    def warn(self, text: str) -> None:
        self.c.print(f"[yellow]! {text}[/yellow]")

    def game_start(self, map_name: str, difficulty: str, mode: str, hud: Hud) -> None:
        self.c.rule(f"[bold]{map_name} - {difficulty} - {mode} mode")
        self.c.print(f"HUD: {hud.line()}")

    def round_header(self, round_no: int, danger: bool, how: str, why: str) -> None:
        flag = " [red](danger round)[/red]" if danger else ""
        label = "[cyan]habit[/cyan]" if how == "habit" else "[magenta]thinking[/magenta]"
        self.c.rule(f"Round {round_no}{flag}  {label}")
        self.c.print(f"[dim]{why}[/dim]")

    def text(self, text: str) -> None:
        if not self.quiet:
            self.c.print(f"[italic]{text.strip()}[/italic]")

    def tool(self, name: str, args: dict[str, Any]) -> None:
        if self.quiet:
            return
        short = name.removeprefix("mcp__btd6__")
        if short in ("look",):
            self.c.print("[dim]  (looks at the screen)[/dim]")
            return
        shown = ", ".join(f"{k}={v}" for k, v in args.items() if k not in ("notes",))
        self.c.print(f"[dim]  > {short}({shown[:160]})[/dim]")

    def action(self, result) -> None:
        mark = "[green]ok[/green]" if result.ok else "[red]failed[/red]"
        self.c.print(f"  {mark} {result.note}")

    def thought(self, t) -> None:
        body = f"[bold]Plan:[/bold] {t.plan}\n[bold]Expecting:[/bold] {t.expectation} ({t.confidence:.0%} sure)"
        if t.reflection:
            body = f"[bold]Looking back:[/bold] {t.reflection}\n" + body
        self.c.print(Panel(body, border_style="magenta"))

    def feeling(self, round_no: int, feeling, seconds: float) -> None:
        color = {"cleared": "green", "victory": "bold green", "leaked": "yellow", "defeat": "bold red"}.get(feeling.outcome, "white")
        self.c.print(f"[{color}]Round {round_no}: {feeling.line}[/{color}] [dim]({seconds:.0f}s)[/dim]")

    def review(self, review: dict[str, Any]) -> None:
        nxt = "\n".join(f"- {x}" for x in review.get("next_time", []))
        self.c.print(Panel(f"{review.get('story', '')}\n\n[bold]Next time:[/bold]\n{nxt}", title="Looking back on the game", border_style="blue"))

    def game_end(self, result: str, round_no: int, folder: Path) -> None:
        self.c.rule(f"[bold]{result} at round {round_no}")
        self.c.print(f"Journal: {folder / 'journal.md'}")

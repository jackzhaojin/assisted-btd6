"""Bloons TD 6 in a contest: the live player, as in any other game, with frozen or no memory and a record of the run."""

from __future__ import annotations

from assisted_gaming.bench.record import Outcome, Run, Void

from . import config

ROUNDS = {"easy": (1, 40), "medium": (1, 60), "hard": (3, 80), "impoppable": (6, 100)}


def share(result: str, last: int | None, difficulty: str, mode: str = "standard") -> float:
    """The part of its rounds a game got through. `last` is the round it ended in."""
    first, end = (6, 100) if mode == "chimps" else ROUNDS[difficulty]
    return 1.0 if result == "victory" else round(max(0, (last or first) - first) / (end - first + 1), 4)


class Btd6:
    def play(self, scenario, open_mind, run: Run, *, engine: str, learned: str) -> Outcome:
        """The map has to be open on the screen, before its first round (a session does that with `btd6e`)."""
        from .live.run import run_live

        s, x = config.load(), scenario.settings
        if learned == "live":
            raise Void("a contest does not write into the memory; play with `btd6 live` for that")
        run.know(game_version=s.game.version, hero=x["hero"])

        def opens(system: str):
            run.prompt(system)
            return open_mind(system)

        try:
            out = run_live(s, map_name=x["map"], difficulty=x["difficulty"], mode=x.get("mode", "standard"), top=x.get("top", 5), learned=learned, opens=opens)
        except SystemExit as e:
            raise Void(str(e)) from e
        if out.result not in ("victory", "defeat"):
            raise Void(f"the game did not end by itself: {out.result} {out.stats.get('blocked', '')}".strip())
        keep = {k: out.stats.get(k) for k in ("looks", "orders", "failed", "cut", "renewed")}
        return Outcome(share(out.result, out.round, x["difficulty"], x.get("mode", "standard")), out.result == "victory", points=out.round or 0,
                       note=f"{out.result.capitalize()} in round {out.round}, {out.lives} lives.", stats={**keep, "lives": out.lives, "not_orders": out.stats.get("failed", 0)})


PACK = Btd6()

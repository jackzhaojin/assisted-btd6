"""`gaming`: what is here, play one game, hold a contest. Games with a life of their own bring their own commands as well."""

from __future__ import annotations

import argparse
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed

from . import games, minds
from .bench import score
from .bench.record import Counted, Run, Void
from .minds import MindFailed


def _one(game: games.Game, scenario: str, mind: str, *, engine: str, learned: str, series: str) -> dict:
    spec = minds.find(mind)
    run = Run(game.id, scenario, str(spec), engine=engine, learned=learned, series=series, memory=game.folder / "memory")
    try:
        out = game.pack().play(game.scenario(scenario), lambda system: Counted(minds.open_mind(spec, system), run), run, engine=engine, learned=learned)
    except (Void, MindFailed) as e:
        return run.end(None, void=f"{type(e).__name__}: {e}")
    except BaseException as e:
        run.end(None, void=f"{type(e).__name__}: {e}")
        raise
    return run.end(out)


def _tell(r: dict) -> str:
    who = f"{r['mind']} on {r['game']} {r['scenario']}"
    return f"{who}: void, {r['void']}" if r["state"] == "void" else f"{who}: {r['share']:.0%} in {r['seconds']:.0f} s. {r['note']}"


def cmd_list(a) -> None:
    for g in games.all_games().values():
        print(f"{g.id}: {g.name}. {g.what}\n  engines: {', '.join(g.engines)}" + (f"\n  needs: {g.needs}" if g.needs else "") + f"\n  scenarios: {', '.join(g.scenarios)}\n  terms: {g.terms}")
    print("\nminds: " + ", ".join(f"{n} ({s})" for n, s in minds.known().items()))


def cmd_play(a) -> None:
    g = games.find(a.game)
    r = _one(g, a.scenario or next(iter(g.scenarios)), a.mind, engine=a.engine or g.engines[0], learned=a.learned, series="")
    print(_tell(r), f"\ndata/bench/{r['id']}")


def cmd_bench(a) -> None:
    """Every mind plays every scenario `--runs` times. They take turns, so that a slow hour hits all of them alike."""
    g = games.find(a.game)
    names, scenarios = a.minds.split(","), a.scenarios.split(",") if a.scenarios else list(g.scenarios)
    specs = [str(minds.find(n)) for n in names]  # a wrong name stops everything before the first game
    for s in scenarios:
        g.scenario(s)
    todo = [(s, specs[(i + k + n) % len(specs)]) for n in range(a.runs) for k, s in enumerate(scenarios) for i in range(len(specs))]
    engine, done = a.engine or g.engines[0], []
    at_once = 1 if g.needs else a.at_once  # there is one real game on this machine
    print(f"{len(todo)} games of {g.name}: {len(specs)} minds, {len(scenarios)} scenarios, {a.runs} each; {at_once} at once")
    with ThreadPoolExecutor(at_once) as pool:
        for f in as_completed([pool.submit(_one, g, s, m, engine=engine, learned=a.learned, series=a.series) for s, m in todo]):
            done.append(f.result())
            print(f"[{len(done)}/{len(todo)}] {_tell(done[-1])}", flush=True)
    print("\n" + score.text(done))


def _chosen(a) -> list[dict]:
    runs = score.collect() if not a.published else score.published()
    return [r for r in runs if (not a.game or r["game"] == a.game) and (not a.series or r["series"] == a.series)]


def cmd_table(a) -> None:
    print(score.text(_chosen(a)))


def cmd_publish(a) -> None:
    from .bench import page

    n = score.publish([r for r in _chosen(a) if r["series"]])
    print(f"{n} runs added to {score.RESULTS.relative_to(score.REPO)}; page and table: {page.write(score.published()).relative_to(score.REPO)}")


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="gaming", description="Games played by AI, and a fair contest between models.")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list", help="the games, engines and minds that are here").set_defaults(do=cmd_list)
    pl = sub.add_parser("play", help="one game")
    pl.add_argument("game")
    pl.add_argument("scenario", nargs="?")
    pl.add_argument("--mind", default="opus")
    pl.add_argument("--engine")
    pl.add_argument("--learned", default="off", choices=["off", "frozen", "live"])
    pl.set_defaults(do=cmd_play)
    b = sub.add_parser("bench", help="a contest: every mind plays every scenario")
    b.add_argument("game")
    b.add_argument("--minds", required=True, help="names with commas between them, for example opus,sonnet,terra")
    b.add_argument("--scenarios", help="with commas between them; all without this")
    b.add_argument("--runs", type=int, default=1, help="games of each mind on each scenario")
    b.add_argument("--series", required=True, help="a name for this contest, for example 2027-01-02-first")
    b.add_argument("--engine")
    b.add_argument("--learned", default="off", choices=["off", "frozen"], help="a contest never writes into a game's memory")
    b.add_argument("--at-once", type=int, default=3)
    b.set_defaults(do=cmd_bench)
    for name, do, text in (("table", cmd_table, "the scores so far"), ("publish", cmd_publish, "put a contest's runs into bench/ and draw the page")):
        t = sub.add_parser(name, help=text)
        t.add_argument("--game")
        t.add_argument("--series")
        t.add_argument("--published", action="store_true", help="from bench/results.jsonl instead of this machine's runs")
        t.set_defaults(do=do)
    a = p.parse_args(argv)
    try:
        a.do(a)
    except (KeyError, MindFailed) as e:
        print(e.args[0] if e.args else e, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())

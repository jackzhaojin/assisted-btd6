"""btd6: run the agent, calibrate a machine, check memory, host co-op."""

from __future__ import annotations

import argparse
import json
import asyncio
import shutil
import subprocess
import sys
import time
from pathlib import Path

from . import config as config_mod
from .config import Settings


def build_game(s: Settings, test: bool):
    from .classic.game import Btd6

    if test:
        from .classic.testing import FakeWorld

        world = FakeWorld({v: k for k, v in s.keys.towers.items()})
        game = Btd6(s, world, world, None)
        game.idle_template = world.idle_template(s.game.play_button)
        return game, world

    if sys.platform == "darwin":
        # On the Mac the engine is the body: gated, verified input, live geometry.
        from .classic.engine_game import EngineGame

        return EngineGame(s), None

    from .classic.controls import PyAutoGuiControls
    from .classic.screen import Rect, Screen, find_window, focus, init_dpi

    init_dpi()
    window = find_window(s.game.window_titles)
    if not window:
        sys.exit("BTD6 window not found. Start the game before using real-game controls.")
    if s.game.rect:
        rect = Rect(*s.game.rect)
    elif window:
        rect = window.rect
    else:
        sys.exit("BTD6 window not found. Start the game (windowed or borderless is easiest), or pass --rect to calibrate.")
    return Btd6(s, Screen(rect), PyAutoGuiControls(lambda: focus(window)), window), None


def cmd_doctor(s: Settings, args) -> None:
    from .memory import Memory
    from .classic.screen import can_capture, find_window, init_dpi

    def line(ok, text):
        print(f"[{'ok' if ok else ' !'}] {text}")

    line(True, f"Python {sys.version.split()[0]} on {sys.platform}")
    claude = shutil.which("claude")
    version = subprocess.run([claude, "--version"], capture_output=True, text=True).stdout.strip() if claude else ""
    line(bool(claude), f"Claude Code CLI: {version or 'not found; install it and run `claude` once to log in'}")
    if args.login:
        from assisted_gaming.minds.claude_sdk import AgentError, run_agent, text_block

        schema = {"type": "object", "properties": {"ok": {"type": "boolean"}}, "required": ["ok"], "additionalProperties": False}
        try:
            run = asyncio.run(run_agent(content=[text_block("Answer ok=true.")], system="Reply with the structured answer only.",
                                        model=s.agent.hud_model, effort="low", schema=schema, cwd=s.root, max_turns=2))
            line(bool(run.output and run.output.get("ok")), f"Claude login works ({s.agent.hud_model} answered)")
        except AgentError as e:
            line(False, str(e))
    cap = can_capture()
    if cap is not None:
        line(cap, "Screen Recording permission for this terminal" + ("" if cap else ": grant it in System Settings > Privacy & Security"))
    if sys.platform == "darwin":
        from assisted_gaming.engines.mac import geometry

        from .control.surface import app

        try:
            g = geometry.find_game(app())
            line(g.size == (1440, 900), f"BTD6 window (engine): content {g.size} at {g.content.x:.0f},{g.content.y:.0f}"
                 + ("" if g.size == (1440, 900) else "; set the game's resolution to 1440 so the engine's layout holds"))
        except geometry.GameNotFound as e:
            line(False, f"BTD6 window (engine): {e}")
        line(True, "Round state: read from the Play button by the engine (no template needed)")
    else:
        init_dpi()
        w = find_window(s.game.window_titles)
        line(bool(w), f"BTD6 window: {w.owner} at {w.rect.as_tuple()}" if w else "BTD6 window: not found (start the game)")
        tpl = s.game.idle_template and (s.root / s.game.idle_template).exists()
        line(bool(tpl), "Play-button template: " + (s.game.idle_template if tpl else "missing, run `btd6 calibrate` between rounds"))
    m = Memory.open(s.memory_dir)
    topics = m.semantic.topics()
    line(bool(topics), f"Semantic memory: {len(topics)} topics, {len(m.semantic.lessons.items)} lessons")
    line(True, f"Episodic memory: {len(m.episodic.games())} games")
    print("Check the tower hotkeys in config/btd6.toml against BTD6 Settings > Hotkeys before the first game.")


def cmd_calibrate(s: Settings, args) -> None:
    from .classic.game import save_png
    from .classic.screen import Rect, Screen, find_window, init_dpi
    from assisted_gaming.pictures import crop
    from .classic.grid import Grid

    init_dpi()
    rect = Rect(*map(float, args.rect.split(","))) if args.rect else None
    if rect is None:
        w = find_window(s.game.window_titles)
        if not w:
            sys.exit("BTD6 window not found. Start the game or pass --rect left,top,width,height")
        rect = w.rect
    print("Open a map and stay between rounds (green play button showing). Capturing in 3 seconds...")
    time.sleep(3)
    frame = Screen(rect).grab()
    out = s.data_dir / "calibration"
    save_png(frame, out / "frame.png")
    save_png(crop(frame, s.game.play_button), out / "idle-button.png")
    save_png(Grid.for_size(rect.width, rect.height, s.game.grid_rows).overlay(frame), out / "grid-preview.png")
    path = config_mod.write_local(s, rect.as_tuple() if args.rect else None, (out / "idle-button.png").as_posix())
    print(f"Wrote {path}. Check {out / 'idle-button.png'} shows the play button and {out / 'grid-preview.png'} lines up with the map.")


def cmd_look(s: Settings, args) -> None:
    from .classic.game import save_png

    game, _ = build_game(s, args.test)
    game.focus()
    time.sleep(0.3)
    path = save_png(game.view(), Path(args.out))
    print(f"Saved {path} ({game.grid.cols}x{game.grid.rows} grid). Idle: {game.is_idle()}")


def hud_reader(s: Settings, game):
    """On the Mac the engine reads the HUD locally; elsewhere a small model does."""
    from .classic.hud import ClaudeHudReader

    if sys.platform == "darwin":
        from .classic.engine_game import EngineGame, EngineHudReader

        if isinstance(game, EngineGame):
            return EngineHudReader(game)
    return ClaudeHudReader(s)


def cmd_hud(s: Settings, args) -> None:
    game, _ = build_game(s, args.test)
    print(asyncio.run(hud_reader(s, game).read(game.frame())).line())


def cmd_play(s: Settings, args) -> None:
    from .classic.brain import ClaudeBrain
    from .classic.console import Console
    from .memory import Memory
    from .classic.session import Session

    console = Console(quiet=args.quiet)
    game, world = build_game(s, args.test)
    coop = None
    if args.coop:
        from .classic.coop.client import CoopClient

        coop = CoopClient(args.coop, args.player or "agent")
    memory_root = s.memory_dir if not args.test else s.data_dir / "test-memory"
    if args.test:
        seed = memory_root / "semantic"
        seed.mkdir(parents=True, exist_ok=True)
        for f in s.memory_dir.joinpath("semantic").glob("*.*"):
            if f.suffix in (".md", ".json") and not f.stem.startswith("lessons") and not (seed / f.name).exists():
                (seed / f.name).write_text(f.read_text())
        console.say(f"Test mode: fake game window, memory under {memory_root}")
    memory = Memory.open(memory_root)
    brain = ClaudeBrain(s, on_text=console.text, on_tool=console.tool)
    session = Session(
        s, game, brain, hud_reader(s, game), memory, console,
        map_name=args.map, difficulty=args.difficulty, mode=args.mode,
        games=args.games, max_rounds=args.rounds, coop=coop, player=args.player,
    )
    if not args.test:
        stop = ("Touch the mouse or keyboard to pause it; create data/STOP to stop it." if sys.platform == "darwin"
                else "Fling the mouse into a screen corner to stop it.")
        console.say(f"Starting in {args.countdown}s. The agent brings BTD6 to the front. {stop}")
        time.sleep(args.countdown)
    from assisted_gaming.minds.claude_sdk import AgentError
    from .classic.screen import FocusError

    try:
        results = asyncio.run(session.run())
    except (AgentError, FocusError) as e:
        sys.exit(str(e))
    console.say(f"Done: {', '.join(results)}")


def cmd_live(s: Settings, args) -> None:
    """Play the game that is on screen now, live: one open conversation for the whole game."""
    from .live.run import run_live

    out = run_live(s, map_name=args.map, difficulty=args.difficulty, who=args.mind, learned=args.learned,
                   watch_only=args.watch, resume=args.resume, stop_after=args.rounds, role=args.role, told=args.told, only=args.only, mode=args.mode, top=args.top, levels=args.levels, give_to=args.give_to)
    print(json.dumps({"result": out.result, "round": out.round, "lives": out.lives, **out.stats}, default=str))


def cmd_tell(s: Settings, args) -> None:
    from .live.run import tell

    tell(" ".join(args.text))
    print("The live player hears this with its next look.")


def cmd_memory(s: Settings, args) -> None:
    from .memory import Memory

    m = Memory.open(s.memory_dir)
    print("Semantic topics:", ", ".join(m.semantic.topics()) or "none")
    live = [l for l in m.semantic.lessons.items if not l.retired]
    print(f"\nLessons ({len(live)}):")
    for l in sorted(live, key=lambda l: -l.strength)[:20]:
        print(" ", l.line())
    print("\nGames:")
    for g in m.episodic.games(args.map)[-10:]:
        print(f"  {g['id']}: {g.get('result') or 'unfinished'} at round {g.get('last_round') or '?'}")
    if args.map:
        print(f"\nPlaybook ({args.map}, {args.difficulty}):\n{m.procedural.summary(args.map, args.difficulty)}")


def cmd_coop_server(s: Settings, args) -> None:
    from .classic.coop.server import serve

    server = serve(args.host, args.port, s.data_dir / "coop" / "team.json")
    print(f"Co-op coordinator on http://{args.host}:{args.port}  (open it in a browser to see the team and ask for cash)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


def cmd_brief(s, args) -> None:
    """What a game would read before it starts, by memory/loading.md, and what is left out and why."""
    from .live import brief, roles
    from .memory import Memory

    root = config_mod.ROOT / "memory"
    memory = Memory.open(root)
    if args.role == "session":
        print(brief.session(memory, root))
        return
    if not args.map:
        raise SystemExit("Name the map: btd6 brief --map Cubism --difficulty hard --mode chimps")
    label = args.difficulty if args.mode == "standard" else f"{args.difficulty} {args.mode}"
    given = brief.load(memory, root, args.map, label, roles.load(root, args.role), args.mode, args.top)
    print(given.text if args.text else f"{args.map}, {label}, {args.role}\n{given.table()}\nLESSONS: {len(given.lessons)}")


def cmd_dream(s, args) -> None:
    """The state of the memory, for putting it in order (memory/procedural/skills/dreaming.md)."""
    from .memory import dream

    print(dream.report(config_mod.ROOT / "memory"))


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(prog="btd6", description="An agent that plays BTD6 like a person and learns from it.")
    sub = p.add_subparsers(dest="cmd", required=True)
    dr = sub.add_parser("doctor", help="check this machine is ready")
    dr.add_argument("--login", action="store_true", help="also make one tiny Claude call to prove the login works")
    c = sub.add_parser("calibrate", help="capture the play button and grid preview (run between rounds)")
    c.add_argument("--rect", help="left,top,width,height of the game area if auto-detect fails")
    lk = sub.add_parser("look", help="save what the agent sees")
    lk.add_argument("--out", default="data/look.png")
    lk.add_argument("--test", action="store_true")
    hd = sub.add_parser("hud", help="read the HUD once")
    hd.add_argument("--test", action="store_true")
    pl = sub.add_parser("play", help="play: think every round, or auto (habits when confident)")
    pl.add_argument("--map", required=True)
    pl.add_argument("--difficulty", default="medium")
    pl.add_argument("--mode", choices=["think", "auto"], default="auto")
    pl.add_argument("--games", type=int, default=1, help="games in a row; after a loss it reviews and restarts")
    pl.add_argument("--rounds", type=int, help="stop after this many rounds")
    pl.add_argument("--coop", help="co-op coordinator URL, e.g. http://192.168.1.20:8765")
    pl.add_argument("--player", help="this player's name in co-op")
    pl.add_argument("--countdown", type=int, default=5)
    pl.add_argument("--quiet", action="store_true", help="hide the agent's running commentary")
    pl.add_argument("--test", action="store_true", help="fake game window, separate memory, real Claude")
    lv = sub.add_parser("live", help="play the game on screen live, with one open conversation (Mac engine)")
    lv.add_argument("--map", required=True)
    lv.add_argument("--difficulty", default="easy")
    lv.add_argument("--mind", default="opus", help="who plays: a name from config/minds.toml (opus, sonnet, terra ...), name:effort, or harness:model:effort")
    lv.add_argument("--learned", default="live", choices=["live", "frozen", "off"], help="live: read the memory and add to it; frozen: only read it; off: without lessons, builds and past games")
    lv.add_argument("--watch", action="store_true", help="write orders but carry none of them out")
    lv.add_argument("--resume", action="store_true", help="pick up the game a stopped live player left")
    lv.add_argument("--rounds", type=int, help="stop once this round is over")
    lv.add_argument("--give-to", help="with three or four players: a part of the name of the partner who gets the cash")
    lv.add_argument("--told", help="what your partner has already said for this game; the first look has it")
    lv.add_argument("--only", help="the towers a Monkey Teams game allows beside the hero, for example \"bomb ice mortar\"; every other one is refused")
    lv.add_argument("--mode", default="standard", choices=["standard", "abr", "chimps"], help="abr: Alternate Bloons Rounds, which has its own rounds; chimps: its rules, prices and no selling")
    lv.add_argument("--levels", action="store_true", help="the hero is the plan of this game: his levels may be bought with the game's cash")
    lv.add_argument("--top", type=int, default=5, choices=[2, 3, 4, 5], help="the highest tier allowed in this game; the engine refuses more")
    lv.add_argument("--role", default="solo", help="what the player is this time: a file in memory/procedural/roles/ (default: solo)")
    tl = sub.add_parser("tell", help="say something to the live player while it plays")
    tl.add_argument("text", nargs="+")
    mm = sub.add_parser("memory", help="what the agent remembers")
    mm.add_argument("--map")
    mm.add_argument("--difficulty", default="medium")
    bf = sub.add_parser("brief", help="show what a game reads before it starts, and what is left out and why")
    bf.add_argument("--map")
    bf.add_argument("--difficulty", default="hard")
    bf.add_argument("--mode", default="standard", choices=["standard", "abr", "chimps"])
    bf.add_argument("--role", default="solo", help="a role, or `session` for what Claude reads at the menus")
    bf.add_argument("--top", type=int, default=5, choices=[2, 3, 4, 5])
    bf.add_argument("--text", action="store_true", help="every word instead of the list")
    sub.add_parser("dream", help="check the memory: what nobody reads, what repeats itself, what each kind of game gets")
    cs = sub.add_parser("coop-server", help="host the co-op coordinator")
    cs.add_argument("--host", default="0.0.0.0")
    cs.add_argument("--port", type=int, default=8765)

    args = p.parse_args(argv)
    s = config_mod.load()
    {
        "doctor": cmd_doctor,
        "calibrate": cmd_calibrate,
        "look": cmd_look,
        "hud": cmd_hud,
        "play": cmd_play,
        "live": cmd_live,
        "tell": cmd_tell,
        "memory": cmd_memory,
        "brief": cmd_brief,
        "dream": cmd_dream,
        "coop-server": cmd_coop_server,
    }[args.cmd](s, args)


if __name__ == "__main__":
    main()

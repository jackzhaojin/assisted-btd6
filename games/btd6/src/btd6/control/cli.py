"""`btd6e`: the engine from the shell, for interactive sessions. Every command looks, acts through
the gate, looks again, and prints JSON. Frames go to data/btd6/ (gitignored).

  btd6e serve                start the engine server (keeps the presence tap and OCR warm)
  btd6e look                 screen, HUD, speed, danger word, text with positions; saves look.png
  btd6e front                bring the game to the front (checked)
  btd6e tap "PLAY"           click a label found by OCR on a fresh frame
  btd6e click 720 450        click a game point (1440x900 content, 1 px = 1 pt)
  btd6e hover 720 450
  btd6e key q
  btd6e place dart 500 400   place exactly there, verified
  btd6e near dart 300 500    place at the valid spot nearest to (300, 500), verified
  btd6e upgrade 620 691 1 --times 2
  btd6e sell 620 691
  btd6e speed fast

Commands go to the server when one is running, otherwise run in this process.
"""

from __future__ import annotations

import argparse
import json
import os
import socket
import sys
import time
import traceback
from pathlib import Path

from ..paths import RUNTIME
from . import perceive
from assisted_gaming.engines import Blocked

OUT = RUNTIME
SOCK = OUT / "engine.sock"


def _save(frame, name: str) -> str:
    OUT.mkdir(parents=True, exist_ok=True)
    p = OUT / name
    frame.image.save(p)
    return str(p)


def describe(frame, save: str | None = "look.png", text: bool = True) -> dict:
    scr = perceive.screen(frame)
    out: dict = {"screen": scr, "game": list(frame.game.size), "real": list(frame.game.real_size),
                 "window": [frame.game.window.x, frame.game.window.y], "capture": frame.source}
    if scr == "ingame":
        h = perceive.hud(frame)
        out["hud"] = {"lives": h.lives, "cash": h.cash, "round": h.round, "rounds": h.rounds}
        out["play"] = perceive.play_state(frame)
        out["holding_tower"] = perceive.red_x(frame)
    d = perceive.danger(frame)
    if d:
        out["danger"] = d
    if text:
        out["text"] = [[t.text, round(t.center[0]), round(t.center[1])] for t in perceive.texts(frame)]
    if save:
        out["frame"] = _save(frame, save)
    return out


def _similar(a, b, at_least: float = 0.8) -> bool:
    """Do two frames show mostly the same text? A tab or page change swaps most of it."""
    ta = {t.text.strip().upper() for t in perceive.texts(a)}
    tb = {t.text.strip().upper() for t in perceive.texts(b)}
    return not (ta or tb) or len(ta & tb) / max(1, len(ta | tb)) >= at_least


def parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog="btd6e")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("serve")
    sub.add_parser("stop")
    sub.add_parser("look")
    sub.add_parser("front")
    sub.add_parser("status")
    p = sub.add_parser("say", help="co-op: show the partner an emoji"); p.add_argument("name")
    p = sub.add_parser("code", help="co-op: type a match code into the Join Match screen; does not press GO"); p.add_argument("text")
    sub.add_parser("startup", help="before the first game: past the title, open the daily present, check which monkey is being unlocked")
    p = sub.add_parser("tap"); p.add_argument("label"); p.add_argument("--nth", type=int, default=0); p.add_argument("--contains", action="store_true")
    p = sub.add_parser("click"); p.add_argument("x", type=float); p.add_argument("y", type=float)
    p = sub.add_parser("hover"); p.add_argument("x", type=float); p.add_argument("y", type=float)
    p = sub.add_parser("wheel", help="scroll a list under x y; below zero shows what is further down. Presses nothing")
    p.add_argument("x", type=float); p.add_argument("y", type=float); p.add_argument("notches", type=int)
    p = sub.add_parser("key"); p.add_argument("name")
    p.add_argument("--pause", action="store_true", help="allow Escape with nothing held or selected (opens the pause menu)")
    p = sub.add_parser("place"); p.add_argument("tower"); p.add_argument("x", type=float); p.add_argument("y", type=float)
    p = sub.add_parser("near"); p.add_argument("tower"); p.add_argument("x", type=float); p.add_argument("y", type=float); p.add_argument("--max-r", type=float, default=96)
    p = sub.add_parser("plat", help="place on the moving platform (Sanctuary pillar) nearest x y")
    p.add_argument("tower"); p.add_argument("x", type=float); p.add_argument("y", type=float)
    p.add_argument("--dx", type=float, default=0.0); p.add_argument("--dy", type=float, default=-20.0)
    p = sub.add_parser("speed"); p.add_argument("want", choices=["fast", "normal"])
    p = sub.add_parser("start"); p.add_argument("--fast", action="store_true", help="also switch to fast forward")
    p = sub.add_parser("upgrade"); p.add_argument("x", type=float); p.add_argument("y", type=float); p.add_argument("path", type=int); p.add_argument("--times", type=int, default=1)
    p = sub.add_parser("sell"); p.add_argument("x", type=float); p.add_argument("y", type=float); p.add_argument("--expect")
    p = sub.add_parser("wait"); p.add_argument("seconds", type=float)
    p = sub.add_parser("send", help="co-op: send cash to a partner, verified by both wallets")
    p.add_argument("--times", type=int, default=1); p.add_argument("--partner"); p.add_argument("--keep", type=int, default=0)
    p = sub.add_parser("zoom"); [p.add_argument(a, type=float) for a in ("x0", "y0", "x1", "y1")]
    p = sub.add_parser("validity", help="probe a region with a held tower and draw where it fits")
    p.add_argument("tower"); [p.add_argument(a, type=float) for a in ("x0", "y0", "x1", "y1")]
    p.add_argument("--step", type=float, default=20)
    p = sub.add_parser("track", help="learn a map's track from moving bloons and draw it on track.png")
    p.add_argument("map", help="map slug, e.g. infernal"); p.add_argument("--seconds", type=float, default=20)
    p.add_argument("--show", action="store_true", help="only draw the saved track")
    p = sub.add_parser("until", help="wait for an event: round end, cash, round, a leak, or game over")
    p.add_argument("--idle", action="store_true", help="the round has ended (play button idle)")
    p.add_argument("--cash", type=int, help="cash at or above this")
    p.add_argument("--round", type=int, help="this round or later")
    p.add_argument("--leak", type=int, help="lives dropped by at least this much")
    p.add_argument("--timeout", type=float, default=120.0)
    for a in sub.choices.values():
        a.add_argument("--settle", type=float, default=0.6, help="seconds to wait before the after-look")
        a.add_argument("--quiet", action="store_true", help="omit the OCR text list")
    return ap


def run(eng, args) -> dict:
    from . import actions, placement

    result: dict = {"cmd": args.cmd}
    try:
        eng.hands.window.refind()
        if args.cmd == "look":
            result.update(describe(eng.look(), text=not args.quiet))
            result["ok"] = True
            return result
        if args.cmd == "zoom":
            f = eng.look()
            x0, y0 = max(0.0, args.x0), max(0.0, args.y0)
            x1, y1 = min(f.image.width, args.x1), min(f.image.height, args.y1)
            crop = f.crop(x0, y0, x1, y1, hires=True)
            OUT.mkdir(parents=True, exist_ok=True)
            path = OUT / "zoom.png"
            crop.save(path)
            k = crop.width / max(1.0, x1 - x0)
            result.update(ok=True, frame=str(path), origin=[x0, y0], scale=round(k, 3),
                          note=f"game point = ({x0:.0f} + px / {k:.2f}, {y0:.0f} + py / {k:.2f})")
            return result
        if args.cmd == "validity":
            from PIL import ImageDraw

            probes = placement.validity_map(eng, args.tower, (args.x0, args.y0, args.x1, args.y1), args.step)
            img = eng.look().image.copy()
            d = ImageDraw.Draw(img)
            for pr in probes:
                d.ellipse([pr.x - 4, pr.y - 4, pr.x + 4, pr.y + 4], fill=(0, 220, 0) if pr.valid else (230, 0, 0))
            OUT.mkdir(parents=True, exist_ok=True)
            img.save(OUT / "validity.png")
            good = [[round(pr.x), round(pr.y)] for pr in probes if pr.valid]
            result.update(ok=True, frame=str(OUT / "validity.png"), probes=len(probes), valid=good,
                          note=f"{len(good)} of {len(probes)} probed points accept a {args.tower} (green dots on the frame)")
            return result
        if args.cmd == "track":
            from . import track

            # Between rounds it records what moves anyway (lava, water) as noise; during a round
            # it records bloon motion minus that noise and adds it to the map's saved track.
            mask = track.load(args.map)
            note = "saved track"
            if not args.show:
                f = eng.look()
                if perceive.screen(f) != "ingame":
                    raise Blocked("Not in a game.", "screen")
                counts = track.record_motion(eng, args.seconds)
                if perceive.play_state(f) == "idle":
                    track.save(args.map, track.noise(counts), ".noise")
                    note = "recorded background motion between rounds; run it again during a round"
                    if mask is None:
                        result.update(ok=True, note=note)
                        return result
                else:
                    mask = track.merge(mask, track.to_mask(counts, quiet=track.load(args.map, ".noise")))
                    track.save(args.map, mask)
                    note = "added this round's bloon motion to the saved track"
            if mask is None:
                raise Blocked(f"No track saved for '{args.map}' yet; run it during a round.", "not_found")
            OUT.mkdir(parents=True, exist_ok=True)
            track.overlay(eng.look().image, mask).save(OUT / "track.png")
            result.update(ok=True, frame=str(OUT / "track.png"), track_points=int(mask.sum()), note=note)
            return result
        if args.cmd == "until":
            start = time.monotonic()
            f = eng.look()
            h0 = perceive.hud(f)
            # OCR can misread one digit (147 as 177): take the lower of two starting reads, and
            # require a leak to show on two polls in a row.
            again = perceive.hud(eng.look()).lives
            if h0.lives is None or (again is not None and again < h0.lives):
                h0.lives = again
            leak_hits = 0
            fired = None
            while time.monotonic() - start < args.timeout:
                scr = perceive.screen(f)
                if scr != "ingame":
                    # One misread frame must not end the wait: confirm on a full-resolution look.
                    f = eng.look()
                    scr = perceive.screen(f)
                h = perceive.hud(f) if scr == "ingame" else None
                if scr != "ingame":
                    fired = f"screen:{scr}"
                elif args.idle and perceive.play_state(f) == "idle":
                    fired = "idle"
                elif args.cash is not None and h.cash is not None and h.cash >= args.cash:
                    fired = "cash"
                elif args.round is not None and h.round is not None and h.round >= args.round:
                    fired = "round"
                elif args.leak is not None and h0.lives is not None and h.lives is not None and h0.lives - h.lives >= args.leak:
                    leak_hits += 1
                    fired = "leak" if leak_hits >= 2 else None
                elif args.leak is not None:
                    leak_hits = 0
                if fired:
                    break
                time.sleep(0.8)
                f = eng.look(fast=True)
            result.update(ok=True, fired=fired or "timeout", waited=round(time.monotonic() - start, 1))
            result["after"] = describe(eng.look(), text=not args.quiet)
            return result
        if args.cmd == "status":
            w = eng.hands.gate.watcher
            result.update(ok=True, presence={"tap": bool(w and w.alive), "person_idle_s": round(eng.hands.gate.person_idle(), 1)},
                          key_guard={"active_tap": eng.hands.guard.alive, "armed": eng.hands.guard.armed, "dropped": eng.hands.guard.dropped,
                                     "gives_back_to": eng.hands.guard.give_back_to})
            return result
        if args.cmd == "front":
            result["how"] = eng.front()
        elif args.cmd == "say":
            from . import coop

            result["result"] = coop.say(eng, args.name).as_dict()
        elif args.cmd == "code":
            from . import coop

            result["result"] = coop.enter_code(eng, args.text).as_dict()
        elif args.cmd == "startup":
            from . import startup

            result["result"] = startup.prepare(eng)
        elif args.cmd == "wait":
            time.sleep(args.seconds)
        elif args.cmd == "near":
            result["result"] = placement.place_near(eng, args.tower, args.x, args.y, max_r=args.max_r).as_dict()
        elif args.cmd == "place":
            result["result"] = actions.place(eng, args.tower, args.x, args.y).as_dict()
        elif args.cmd == "plat":
            result["result"] = placement.place_on_platform(eng, args.tower, args.x, args.y, args.dx, args.dy).as_dict()
        elif args.cmd == "upgrade":
            result["result"] = actions.upgrade(eng, args.x, args.y, args.path, times=args.times).as_dict()
        elif args.cmd == "sell":
            result["result"] = actions.sell(eng, args.x, args.y, expect=args.expect).as_dict()
        elif args.cmd == "send":
            from . import coop

            result["result"] = coop.send_cash(eng, args.times, args.partner, args.keep).as_dict()
        elif args.cmd == "start":
            f = eng.look()
            if perceive.screen(f) != "ingame":
                raise Blocked(f"Not in a game (screen: {perceive.screen(f)}).", "screen")
            state = perceive.play_state(f)
            if state == "idle":
                eng.key("space", planned=f.game, deliberately=True)
                time.sleep(0.6)
                f = eng.look()
                state = perceive.play_state(f)
                if state == "idle":
                    raise Blocked("Pressed Space but the round did not start.", "start")
            if args.fast and state == "normal":
                eng.key("space", planned=f.game, deliberately=True)
                time.sleep(0.5)
                state = perceive.play_state(eng.look())
            result["play"] = state
        elif args.cmd == "speed":
            f = eng.look()
            if perceive.play_state(f) == "idle":
                raise Blocked("Between rounds Space starts the round; use start --fast.", "speed")
            now = perceive.speed(f)
            if now != args.want:
                eng.key("space", planned=f.game, deliberately=True)
                time.sleep(0.5)
                now = perceive.speed(eng.look())
            result["speed"] = now
            if now != args.want:
                raise Blocked(f"Speed is {now}, not {args.want} (between rounds Space starts the round instead).", "speed")
        elif args.cmd in ("tap", "click", "hover", "key", "wheel"):
            before = eng.look()
            if args.cmd == "tap":
                if any(w in args.label.strip().upper() for w in perceive.NEVER_CLICK) or (
                    perceive.screen(before) == "defeat" and "CONTINUE" in args.label.strip().upper()
                ):
                    raise Blocked(f"'{args.label}' is never clicked by the engine.", "denied")
                d = perceive.danger(before)
                if d:
                    raise Blocked(f"This screen shows '{d}' (purchase, currency or competitive). Ask Jack.", "danger")
                hits = perceive.find(before, args.label, exact=not args.contains)
                if len(hits) <= args.nth:
                    raise Blocked(f"No '{args.label}' on screen.", "not_found")
                x, y = hits[args.nth].center
                bad = perceive.forbidden_at(before, x, y)
                if bad:
                    raise Blocked(f"'{bad}' is at that spot; the engine never clicks it.", "denied")
                eng.click(x, y, planned=before.game)
                result["at"] = [round(x), round(y)]
                time.sleep(0.6)
                mid = eng.look()
                # Animations change pixels without anything happening, so judge by text: the
                # same screen with the same label in the same place means the click did nothing.
                still = [t for t in perceive.find(mid, args.label, exact=not args.contains) if abs(t.center[0] - x) < 12 and abs(t.center[1] - y) < 12]
                same = perceive.screen(mid) == perceive.screen(before) and _similar(before, mid)
                if still and same:
                    # Many BTD6 buttons are an icon with the label underneath; the label is not
                    # clickable. Try the icon just above, with the same safety checks.
                    y2 = y - 70
                    bad = perceive.forbidden_at(mid, x, y2)
                    if bad:
                        raise Blocked(f"'{bad}' is near the icon above '{args.label}'; not clicking.", "denied")
                    eng.click(x, y2, planned=mid.game)
                    result["at"] = [round(x), round(y2)]
                    result["note"] = "the label did not respond; clicked the icon above it"
                    time.sleep(0.6)
                    last = eng.look()
                    again = [t for t in perceive.find(last, args.label, exact=not args.contains) if abs(t.center[0] - x) < 12 and abs(t.center[1] - y) < 12]
                    if again and perceive.screen(last) == perceive.screen(before) and _similar(before, last):
                        raise Blocked(f"Neither '{args.label}' nor the icon above it responded (locked, or not a button).", "no_response")
            elif args.cmd == "click":
                bad = perceive.refused_at(before, args.x, args.y)
                if bad:
                    raise Blocked(f"'{bad}' is on screen at or near that spot; the engine will not click there.", "denied")
                eng.click(args.x, args.y, planned=before.game)
            elif args.cmd == "wheel":
                eng.wheel(args.x, args.y, max(-40, min(40, args.notches)), planned=before.game)
            elif args.cmd == "hover":
                eng.hover(args.x, args.y, planned=before.game)
            elif args.cmd == "key":
                if (args.name == "esc" and not args.pause and perceive.screen(before) == "ingame"
                        and not perceive.red_x(before) and actions.panel(before) is None):
                    raise Blocked("Escape with nothing held or selected opens the pause menu; add --pause to mean it.", "denied")
                eng.key(args.name, planned=before.game)
        time.sleep(args.settle)
        result["after"] = describe(eng.look(), text=not args.quiet)
        result["ok"] = True
    except Blocked as b:
        result.update(ok=False, blocked=b.code, reason=b.reason)
        try:
            result["after"] = describe(eng.look(), text=False)
        except Exception:
            pass
    except Exception as e:  # never let one command take the server down
        result.update(ok=False, blocked="error", reason=f"{type(e).__name__}: {e}", trace=traceback.format_exc(limit=4))
    finally:
        eng.hands.remember()
    return result


def serve() -> int:
    from .surface import open_engine

    OUT.mkdir(parents=True, exist_ok=True)
    if SOCK.exists():
        SOCK.unlink()
    eng = open_engine()
    srv = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    srv.bind(str(SOCK))
    srv.listen(4)
    print(json.dumps({"serving": str(SOCK), "pid": os.getpid()}), flush=True)
    try:
        while True:
            conn, _ = srv.accept()
            with conn:
                data = b""
                while not data.endswith(b"\n"):
                    chunk = conn.recv(65536)
                    if not chunk:
                        break
                    data += chunk
                argv = json.loads(data or b"{}").get("argv", [])
                if argv[:1] == ["stop"]:
                    conn.sendall(json.dumps({"cmd": "stop", "ok": True}).encode() + b"\n")
                    break
                try:
                    args = parser().parse_args(argv)
                    out = run(eng, args)
                except SystemExit:
                    out = {"ok": False, "blocked": "usage", "reason": f"bad arguments: {argv}"}
                conn.sendall(json.dumps(out).encode() + b"\n")
    finally:
        srv.close()
        if SOCK.exists():
            SOCK.unlink()
    return 0


def _client(argv: list[str]) -> dict | None:
    if not SOCK.exists():
        return None
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    try:
        s.connect(str(SOCK))
    except OSError:
        return None
    with s:
        s.sendall(json.dumps({"argv": argv}).encode() + b"\n")
        data = b""
        while not data.endswith(b"\n"):
            chunk = s.recv(1 << 20)
            if not chunk:
                break
            data += chunk
    return json.loads(data)


def main(argv: list[str] | None = None) -> int:
    from assisted_gaming.engines.mac.geometry import GameNotFound, ScreenLocked

    argv = list(sys.argv[1:] if argv is None else argv)
    args = parser().parse_args(argv)
    try:
        return _main(argv, args)
    except GameNotFound as e:  # nothing to look at: say why, in the form every other refusal has
        print(json.dumps({"cmd": args.cmd, "ok": False, "blocked": "locked" if isinstance(e, ScreenLocked) else "no_game", "reason": str(e)}))
        return 2


def _main(argv: list[str], args) -> int:
    if args.cmd == "serve":
        return serve()
    if args.cmd == "startup":
        from . import startup

        startup.launch()
    out = _client(argv)
    if out is None:
        if args.cmd == "stop":
            out = {"cmd": "stop", "ok": True, "note": "no server running"}
        else:
            from .surface import open_engine

            out = run(open_engine(), args)
    print(json.dumps(out))
    return 0 if out.get("ok") else 2


if __name__ == "__main__":
    sys.exit(main())

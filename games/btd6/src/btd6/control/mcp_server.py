"""The engine as MCP tools for an interactive Claude Code session (`btd6-mcp`, registered in
.mcp.json). A thin front end: every call goes to the `btd6e serve` process, which owns capture
and input (only one process may), and is started here if it is not running.

Coordinates are game points on the 1440x900 frame that `look` returns. Every tool answers with
a short text digest (what happened, HUD, play state) and, when asked, the frame after the action.
"""

from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path

from mcp.server.mcpserver import Image, MCPServer

from assisted_gaming.paths import REPO

from .cli import OUT, SOCK, _client


def _jpeg(path: str) -> Image:
    """Frames go to the model as JPEG (about 200-350 KB for 1440x900 instead of 1.3 MB PNG)."""
    import io

    from PIL import Image as PILImage

    buf = io.BytesIO()
    PILImage.open(path).convert("RGB").save(buf, "JPEG", quality=85)
    return Image(data=buf.getvalue(), format="jpeg")

server = MCPServer("btd6", instructions=(
    "Controls Bloons TD 6+ on this Mac through a gated, verified engine. Read "
    "games/btd6/memory/procedural/skills/engine-control.md first. Coordinates are game points on the 1440x900 "
    "frame from look. Prefer near() for placing towers next to the track. If a call is blocked, read "
    "the reason and stop; never work around it."
))


def _ensure_server() -> None:
    if _client(["look", "--quiet"]) is not None:
        return
    OUT.mkdir(parents=True, exist_ok=True)
    subprocess.Popen(
        [sys.executable, "-m", "btd6.control.cli", "serve"], cwd=REPO,
        stdout=open(OUT / "serve.log", "a"), stderr=subprocess.STDOUT, start_new_session=True,
    )
    for _ in range(50):
        time.sleep(0.2)
        if SOCK.exists() and _client(["look", "--quiet"]) is not None:
            return
    raise RuntimeError("The engine server did not start; see data/btd6/serve.log.")


def _call(argv: list[str], image: bool) -> list:
    _ensure_server()
    out = _client(argv + ["--quiet"]) or {"ok": False, "reason": "no answer from the engine server"}
    after = out.get("after") or out
    digest = {k: out[k] for k in ("ok", "blocked", "reason", "result", "at", "note", "play", "how", "speed", "origin", "scale", "fired", "waited") if k in out}
    digest["now"] = {k: after.get(k) for k in ("screen", "hud", "play", "holding_tower", "danger") if after.get(k) is not None}
    parts: list = [json.dumps(digest)]
    frame = out.get("frame") or after.get("frame")
    if image and frame and Path(frame).exists():
        parts.append(_jpeg(frame))
    return parts


@server.tool()
def look(image: bool = True, text: bool = False) -> list:
    """Look at the game: screen, lives, cash, round, play state (idle/normal/fast), held tower,
    any danger word, and the 1440x900 frame. text=True adds every OCR'd label with its position."""
    _ensure_server()
    out = _client(["look"] + ([] if text else ["--quiet"])) or {}
    parts: list = [json.dumps({k: v for k, v in out.items() if k not in ("frame", "cmd")})]
    if image and out.get("frame"):
        parts.append(_jpeg(out["frame"]))
    return parts


@server.tool()
def zoom(x0: float, y0: float, x1: float, y1: float) -> list:
    """A sharper look at a region (from the 2x Retina capture). The reply says how to turn crop
    pixels back into game points."""
    return _call(["zoom", str(x0), str(y0), str(x1), str(y1)], image=True)


@server.tool()
def near(tower: str, x: float, y: float, max_r: float = 96, image: bool = False) -> list:
    """Place a tower at the valid spot nearest (x, y): point at the track edge you want. The engine
    moves the held ghost and reads the game's red circle to find the closest legal pixel, then
    verifies the placement. tower: hero, dart, boomerang, bomb, tack, ice, glue, sniper, sub,
    buccaneer, ace, heli, mortar, dartling, wizard, super, ninja, alchemist, druid, farm, spike,
    village, engineer, beast."""
    return _call(["near", tower, str(x), str(y), "--max-r", str(max_r)], image)


@server.tool()
def validity(tower: str, x0: float, y0: float, x1: float, y1: float, step: float = 20) -> list:
    """Hold a tower and probe a grid over a region: returns the points that accept it and a frame
    with green (fits) and red (refused) dots. About 0.2 s per point; best between rounds."""
    _ensure_server()
    out = _client(["validity", tower, str(x0), str(y0), str(x1), str(y1), "--step", str(step), "--quiet"]) or {}
    parts: list = [json.dumps({k: out.get(k) for k in ("ok", "blocked", "reason", "note", "valid", "probes")})]
    if out.get("frame"):
        parts.append(_jpeg(out["frame"]))
    return parts


@server.tool()
def place(tower: str, x: float, y: float, image: bool = False) -> list:
    """Place a tower exactly at (x, y), or be refused (red circle) with the tower dropped."""
    return _call(["place", tower, str(x), str(y)], image)


@server.tool()
def upgrade(x: float, y: float, path: int, times: int = 1, image: bool = False) -> list:
    """Upgrade the tower at (x, y) on path 1 (top), 2 (middle) or 3 (bottom). Verified by the
    tier pips; returns the new tiers. Refuses on the hero (Jack does not buy hero levels)."""
    return _call(["upgrade", str(x), str(y), str(path), "--times", str(times)], image)


@server.tool()
def sell(x: float, y: float, expect: str = "", image: bool = False) -> list:
    """Sell the tower at (x, y). expect: refuse unless the panel names this tower."""
    return _call(["sell", str(x), str(y)] + (["--expect", expect] if expect else []), image)


@server.tool()
def send_cash(times: int = 1, partner: str = "", keep: int = 0) -> list:
    """Co-op only: press a partner's send button up to `times` times (each press sends what the
    button shows: 20% of your cash at $500+). Verified by your cash falling and theirs rising.
    keep: stop before your cash would drop below this."""
    argv = ["send", "--times", str(times), "--keep", str(keep)] + (["--partner", partner] if partner else [])
    return _call(argv, image=True)


@server.tool()
def start(fast: bool = True) -> list:
    """Start the next round (verified from the play button), optionally at fast forward."""
    return _call(["start"] + (["--fast"] if fast else []), image=False)


@server.tool()
def until(idle: bool = False, cash: int | None = None, round: int | None = None, leak: int | None = None, timeout: float = 120) -> list:
    """Wait for an event instead of sleeping: the round ended (idle), cash reached a number, a round
    arrived, lives fell by `leak`, or the game left the in-game screen. Says which one fired."""
    argv = ["until", "--timeout", str(timeout)] + (["--idle"] if idle else [])
    for k, v in (("--cash", cash), ("--round", round), ("--leak", leak)):
        if v is not None:
            argv += [k, str(v)]
    return _call(argv, image=False)


@server.tool()
def speed(want: str) -> list:
    """Set fast or normal speed during a round (verified from the button glow)."""
    return _call(["speed", want], image=False)


@server.tool()
def key(name: str) -> list:
    """Press one allowed key: tower hotkeys, 1-0 (abilities), comma/period/slash, tab, backspace,
    esc, pageup, pagedown. Never sent while a modifier is held."""
    return _call(["key", name], image=False)


@server.tool()
def tap(label: str, nth: int = 0, image: bool = True) -> list:
    """Click a button by its on-screen text (OCR), never on purchase or competitive screens."""
    return _call(["tap", label, "--nth", str(nth)], image)


@server.tool()
def click(x: float, y: float, image: bool = True) -> list:
    """Click a game point. Refused near never-click labels and on danger screens."""
    return _call(["click", str(x), str(y)], image)


@server.tool()
def front() -> list:
    """Bring the game to the front (checked). Only when nobody is typing."""
    return _call(["front"], image=False)


def main() -> None:
    server.run("stdio")


if __name__ == "__main__":
    main()

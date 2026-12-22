"""The live player's command language: one order per line, short enough to be written in a blink and
strict enough that a half-written or chatty line is never carried out."""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from ..engine.actions import TOWERS

PLACEABLE = set(TOWERS) | {"hero"}
ALIASES = {"ben": "hero", "benjamin": "hero", "spactory": "spike", "boat": "buccaneer", "alch": "alchemist", "engi": "engineer",
           "cannon": "bomb", "spikefactory": "spike", "bananafarm": "farm"}

GRAMMAR = """\
place TOWER X Y        put a tower near X Y; the engine finds the legal spot and tucks it against its neighbours
peek TOWER X Y         hold a tower there without buying it: your next picture shows its reach, and in red what a wall hides
up NAME PATH           buy the next upgrade on a tower: up druid1 3   (add x2 to buy two: up druid1 2 x2)
sell NAME
ability N              fire ability N now (1 is the leftmost icon)
auto N N N             keep firing these abilities whenever a round is running; auto off stops
start                  start the next round
speed fast|normal      fast unless you need the time
wake cash N            during a round: ask me again when cash reaches N
plan TEXT              one line to yourself; it is shown back to you every time and survives a fresh conversation
wait                   nothing to do now"""


@dataclass(frozen=True)
class Order:
    verb: str
    raw: str
    tower: str = ""  # tower type for place, tower name (druid1) for up and sell
    x: float = 0.0
    y: float = 0.0
    path: int = 0
    n: int = 1
    keys: tuple[int, ...] = field(default=())
    text: str = ""


class Unclear(ValueError):
    """The line is not an order. The message is shown to Claude with the next look."""


def _clean(line: str) -> str:
    line = line.strip().strip("`").strip()
    return re.sub(r"^(?:[-*>]\s+|\d+[.)]\s+)", "", line)


def parse(line: str) -> Order | None:
    """The order on this line, None for a blank or decorative line, or raise Unclear."""
    raw = _clean(line)
    if not raw or raw.startswith(("#", "```")):
        return None
    w = raw.split()
    v = w[0].lower().rstrip(":")
    low = [p.lower().strip(",()") for p in w[1:]]
    if v == "plan":
        text = raw[4:].strip(" :")
        if not text:
            raise Unclear("plan needs some text")
        return Order("plan", raw, text=text[:400])
    if v in ("wait", "start") and not low:
        return Order(v, raw)
    if v in ("place", "peek"):
        m = re.fullmatch(r"([a-z]+(?: [a-z]+)?)[\s,(]+(\d+(?:\.\d+)?)[\s,]+(\d+(?:\.\d+)?)\)?", " ".join(p.lower() for p in w[1:]))
        if not m:
            raise Unclear(f"'{raw}' should be: {v} TOWER X Y")
        name = m[1].replace(" monkey", "").replace(" shooter", "").replace(" factory", "").replace(" gunner", "").replace(" pilot", "").replace(" ", "")
        name = ALIASES.get(name, name)
        if name not in PLACEABLE:
            raise Unclear(f"unknown tower '{m[1]}'. Towers: hero, {', '.join(sorted(TOWERS))}")
        x, y = float(m[2]), float(m[3])
        if not (0 <= x <= 1240 and 30 <= y <= 870):
            raise Unclear(f"({x:.0f}, {y:.0f}) is off the map; the map is x 10 to 1220, y 42 to 860")
        return Order(v, raw, tower=name, x=x, y=y)
    if v in ("up", "upgrade"):
        m = re.fullmatch(r"([a-z]+\d*)\s+(?:path\s*)?([123])(?:\s*x\s*([1-5]))?", " ".join(low))
        if not m:
            raise Unclear(f"'{raw}' should be: up NAME PATH, for example up druid1 3")
        return Order("up", raw, tower=ALIASES.get(m[1], m[1]), path=int(m[2]), n=int(m[3] or 1))
    if v == "sell" and len(low) == 1:
        return Order("sell", raw, tower=low[0])
    if v == "ability" and len(low) == 1 and re.fullmatch(r"[1-9]", low[0]):
        return Order("ability", raw, keys=(int(low[0]),))
    if v == "auto" and low:
        if low == ["off"]:
            return Order("auto", raw)
        if all(re.fullmatch(r"[1-9]", p) for p in low):
            return Order("auto", raw, keys=tuple(dict.fromkeys(int(p) for p in low)))
    if v == "speed" and low in (["fast"], ["normal"]):
        return Order("speed", raw, text=low[0])
    if v == "wake" and len(low) == 2 and low[0] == "cash" and re.fullmatch(r"\$?\d[\d,]*", low[1]):
        return Order("wake", raw, n=int(low[1].strip("$").replace(",", "")))
    raise Unclear(f"'{raw[:80]}' is not an order")

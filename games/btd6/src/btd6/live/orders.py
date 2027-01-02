"""The live player's command language: one order per line, short enough to be written in a blink and
strict enough that a half-written or chatty line is never carried out."""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from ..control.actions import TOWERS
from ..control.coop import EMOJIS

PLACEABLE = set(TOWERS) | {"hero"}
ALIASES = {"ben": "hero", "benjamin": "hero", "spactory": "spike", "boat": "buccaneer", "alch": "alchemist", "engi": "engineer",
           "cannon": "bomb", "spikefactory": "spike", "bananafarm": "farm"}

# Every order there is, with its line in the instructions. A role may use only some of them (roles.py).
VERBS = {
    "place": "place TOWER X Y        put a tower near X Y; the engine finds the legal spot and tucks it against its neighbours",
    "peek": "peek TOWER X Y         hold a tower there without buying it: your next picture shows its reach, and in red what a wall hides",
    "up": "up NAME PATH           buy the next upgrade on a tower: up druid1 3   (add x2 to buy two: up druid1 2 x2)",
    "sell": "sell NAME",
    "level": "level N                buy the hero's next N levels with this game's cash (1 to 9); it stops when the cash is out",
    "aim": "aim NAME X Y           set the spot a Mortar fires at: aim mortar1 520 660. Until then it fires at the start of the track. Best on a bend or where the road passes twice",
    "clear": "clear X Y              pay a removable obstacle of the map away (corn, rocks, cars) with this game's cash; the price is read first and nothing above your cash is bought",
    "ability": "ability N              fire ability N now (1 is the leftmost icon, 10 the tenth)",
    "auto": "auto N N N             keep firing these abilities whenever a round is running; write a key two or three times when its icon keeps showing uses waiting (auto 1 2 3 3 4); auto off stops",
    "start": "start                  start the next round",
    "speed": "speed fast|normal      fast unless you need the time",
    "wake": "wake cash N            during a round: ask me again when cash reaches N",
    "plan": "plan TEXT              one line to yourself; it is shown back to you every time and survives a fresh conversation",
    "wait": "wait                   nothing to do now",
    "collect": "collect NAME X Y       keep sweeping the mouse over these farms and places, so that bananas on the ground come to you (they rot after about 15 s). Obyn's Wall of Trees bursts into bananas when it is full: give the place of the trees. collect off stops",
    "share": "share above CASH       after every round send your partner what you have above CASH, until you write share off",
    "pour": "pour above CASH        keep tapping the send button all the time, also during rounds, down to CASH; it stops by itself when your partner sends you money; pour off stops it",
    "say": "say EMOJI              show your partner one emoji: fine more hi ready well-done good-job thanks sorry slow gg stop yes cool think laugh happy giggle dizzy cry camo lead ceramic moab weapons money farm dj benjamin",
    "send": "send N keep CASH       press the button that gives your partner a fifth of your cash, N times, never going below CASH",
}


def grammar(verbs) -> str:
    return "\n".join(VERBS[v] for v in VERBS if v in verbs)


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
    keep: int = 0  # cash that send leaves alone


class Unclear(ValueError):
    """The line is not an order. The message is shown to Claude with the next look."""


def _clean(line: str) -> str:
    line = line.strip().strip("`").strip()
    return re.sub(r"^(?:[-*>]\s+|\d+[.)]\s+)", "", line)


def parse(line: str, verbs=None) -> Order | None:
    """The order on this line, None for a blank or decorative line, or raise Unclear. `verbs` are the ones this role has."""
    o = _parse(line)
    if o is not None and verbs is not None and o.verb not in verbs:
        raise Unclear(f"'{o.verb}' is not yours to order in this role")
    return o


def _parse(line: str) -> Order | None:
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
    if v == "level" and low[-1:] and re.fullmatch(r"[1-9]", low[-1]) and low[:-1] in ([], ["hero"], ["up"]):
        return Order("level", raw, tower="hero", n=int(low[-1]))
    if v == "sell" and len(low) == 1:
        return Order("sell", raw, tower=low[0])
    if v == "aim":
        m = re.fullmatch(r"([a-z]+\d*)\s+(?:at\s+)?(\d+(?:\.\d+)?)[\s,]+(\d+(?:\.\d+)?)", " ".join(low))
        if not m or not (0 <= float(m[2]) <= 1225 and 30 <= float(m[3]) <= 870):
            raise Unclear(f"'{raw}' should be: aim NAME X Y, for example aim mortar1 520 660")
        return Order("aim", raw, tower=ALIASES.get(m[1], m[1]), x=float(m[2]), y=float(m[3]))
    if v == "clear":
        m = re.fullmatch(r"(\d+(?:\.\d+)?)[\s,]+(\d+(?:\.\d+)?)", " ".join(low))
        if not m or not (0 <= float(m[1]) <= 1225 and 30 <= float(m[2]) <= 870):
            raise Unclear(f"'{raw}' should be: clear X Y, a place on the map")
        return Order("clear", raw, x=float(m[1]), y=float(m[2]))
    if v == "ability" and len(low) == 1 and re.fullmatch(r"[1-9]|10|0", low[0]):
        return Order("ability", raw, keys=(int(low[0]) or 10,))
    if v == "auto" and low:
        if low == ["off"]:
            return Order("auto", raw)
        if all(re.fullmatch(r"[1-9]|10|0", p) for p in low):
            keys: list[int] = [int(p) or 10 for p in low]
            # Six Tacks on one key had two to five uses waiting (Lotus Island, 2027-01-01). Repeats go to the end, so that two presses of a key are never back to back.
            return Order("auto", raw, keys=tuple(k for n in range(3) for k in dict.fromkeys(keys) if keys.count(k) > n))
    if v == "speed" and low in (["fast"], ["normal"]):
        return Order("speed", raw, text=low[0])
    if v == "wake" and len(low) == 2 and low[0] == "cash" and re.fullmatch(r"\$?\d[\d,]*", low[1]):
        return Order("wake", raw, n=int(low[1].strip("$").replace(",", "")))
    if v == "collect" and low:
        if low == ["off"]:
            return Order("collect", raw)
        m = re.fullmatch(r"((?:farm\d+ ?)*)((?:\d+(?:\.\d+)? \d+(?:\.\d+)? ?)*)", " ".join(low))
        if m and (m[1] or m[2]):
            return Order("collect", raw, text=" ".join([*dict.fromkeys(m[1].split()), *m[2].split()]))
        raise Unclear("collect needs farms by name or places where money lies, for example collect farm1 farm2, collect 830 320, or collect off")
    if v in ("share", "pour"):
        m = re.fullmatch(r"(?:above|over)\s+\$?(\d[\d,]*)|off", " ".join(low))
        if not m:
            raise Unclear(f"{v} should be: {v} above CASH, or {v} off")
        return Order(v, raw, n=1 if m[1] else 0, keep=int((m[1] or "0").replace(",", "")))
    if v == "say" and len(low) == 1:
        if low[0] not in EMOJIS:
            raise Unclear(f"no emoji '{low[0]}'. There are: {' '.join(EMOJIS)}")
        return Order("say", raw, text=low[0])
    if v == "send":
        m = re.fullmatch(r"(\d{1,2})(?:\s*x)?(?:\s+keep\s+\$?(\d[\d,]*))?", " ".join(p.lower() for p in w[1:]))
        if not m or not 1 <= int(m[1]) <= 12:
            raise Unclear("send should be: send N keep CASH, with N from 1 to 12, for example send 3 keep 500")
        return Order("send", raw, n=int(m[1]), keep=int((m[2] or "0").replace(",", "")))
    raise Unclear(f"'{raw[:80]}' is not an order")

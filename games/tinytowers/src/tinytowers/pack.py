"""Tiny Towers as a player meets it: rules, a look in words and as a picture, and the order lines."""

from __future__ import annotations

import re

from PIL import Image, ImageDraw

from assisted_gaming.bench.record import Outcome
from assisted_gaming.play.turns import Budget, Look, NotAnOrder, TurnOver, TurnPack

from .world import CASH, FOES, GROWTH, H, KINDS, LIVES, REACH, SELL, W, WAVES, Refused, World

CELL = 60
COLOURS = {"archer": (70, 130, 60), "cannon": (70, 70, 80), "mage": (120, 70, 170), "frost": (90, 170, 220), "mill": (220, 170, 50)}


def _tower_lines(w: World) -> str:
    out = []
    for name, k in KINDS.items():
        prices = "/".join(f"${w.price(name, n)}" for n in (1, 2, 3))
        if k.income:
            does = f"no weapon; pays ${'/'.join(str(round(k.income * g)) for g in GROWTH)} after every wave"
        elif k.slow < 1:
            does = f"no damage; everything within {'/'.join(str(k.reach + r) for r in REACH)} cells moves at {k.slow:.0%} speed (two do not add up)"
        else:
            does = (f"{'/'.join(f'{k.damage * g:.3g}' for g in GROWTH)} damage a shot, {k.rate} shots a second, reach {'/'.join(str(k.reach + r) for r in REACH)} cells"
                    + (f", hits everything within {k.splash} cell of its target" if k.splash else "") + (", magic: ignores armour and is the only one that hits ghosts" if k.magic else ""))
        out.append(f"- {name} ({prices} for level 1/2/3): {does}")
    return "\n".join(out)


def rules(w: World) -> str:
    foes = "\n".join(f"- {n}: {f.hp} health, {f.speed} cells a second, pays ${f.bounty}, takes {f.toll} {'life' if f.toll == 1 else 'lives'} when it gets through"
                     + (f", armour {f.armour} (taken off every hit that is not magic; at least 1 always counts)" if f.armour else "") + (", a ghost: only magic hits it" if f.ghost else "")
                     for n, f in FOES.items())
    return f"""You are playing Tiny Towers, a small tower defense. Foes walk along a road from the left edge of the map to the right one in {WAVES} waves. You build towers beside the road. Nothing moves while you think.
Your goal: survive all {WAVES} waves with as many of your {LIVES} lives as you can. If the lives are gone, the game is over. What counts is how many waves you survive.

Answer with order lines only, one a line, at most twelve, no other words:
build KIND X Y     a tower on a free cell that is not road
up NAME            one level higher, 3 is the highest
sell NAME          gives back {SELL:.0%} of everything paid for it
next               start the next wave; it is played to its end, and then you get the next look. Give it as the last line, when you are done building; lines after it are not read

The map is {W} cells wide (X 0 to {W - 1}) and {H} high (Y 0 to {H - 1}, 0 at the top). Distances are measured in a straight line from cell to cell.
You start with ${CASH}. Every foe killed pays, every wave that is over pays $20 and $2 more for each wave so far. Cash does not grow by itself, except through mills.

Towers shoot at the foe in reach that is farthest along the road:
{_tower_lines(w)}

Foes (each wave they have 5.5% more health than at first):
{foes}"""


class TinyTowers:
    def __init__(self, seed: int):
        self.w = World(seed)
        self.rules = rules(self.w)
        self._ended = ""

    @property
    def over(self) -> bool:
        return self.w.over

    # -- what the player sees -------------------------------------------------

    def _map(self) -> str:
        at = {(t.x, t.y): t.kind[0].upper() for t in self.w.towers}
        rows = ["    " + " ".join(f"{x:>2}" for x in range(W))]
        for y in range(H):
            rows.append(f"{y:>2}  " + " ".join(" #" if (x, y) in self.w.cells else " " + at.get((x, y), ".") for x in range(W)))
        return "\n".join(rows)

    def look(self) -> Look:
        w = self.w
        coming = []
        for n in range(w.wave, min(w.wave + 4, WAVES)):
            kinds = [k for k, _ in w.coming[n]]
            coming.append(f"wave {n + 1}: " + ", ".join(f"{kinds.count(k)} {k}" for k in FOES if k in kinds))
        towers = [f"{t.name} ({t.x},{t.y}) level {t.level}" + (f", earned ${t.earned}" if KINDS[t.kind].income else "" if t.kind == "frost" else f", dealt {t.dealt:.0f} damage")
                  + (f", level {t.level + 1} costs ${w.price(t.kind, t.level + 1)}" if t.level < 3 else "") for t in w.towers]
        text = "\n".join(filter(None, [
            f"{w.wave} of {WAVES} waves are over. Cash ${w.cash}, lives {w.lives}.",
            self._ended,
            "Map (# road, letters are towers):", self._map(),
            "The road in order: " + " ".join(f"{x},{y}" for x, y in w.road) if w.wave == 0 and not w.towers else "",
            "Your towers: " + ("; ".join(towers) or "none"),
            "Coming: " + " | ".join(coming)]))
        return Look(text, self.draw())

    def draw(self) -> Image.Image:
        im = Image.new("RGB", (W * CELL, H * CELL), (150, 190, 120))
        d = ImageDraw.Draw(im)
        for x in range(W):
            for y in range(H):
                box = (x * CELL, y * CELL, (x + 1) * CELL - 1, (y + 1) * CELL - 1)
                d.rectangle(box, fill=(205, 185, 140) if (x, y) in self.w.cells else None, outline=(135, 172, 108))
        for t in self.w.towers:
            cx, cy = (t.x + 0.5) * CELL, (t.y + 0.5) * CELL
            r = (KINDS[t.kind].reach + REACH[t.level - 1]) * CELL if KINDS[t.kind].reach else 0
            if r:
                d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=COLOURS[t.kind])
            d.ellipse((cx - 22, cy - 22, cx + 22, cy + 22), fill=COLOURS[t.kind], outline=(20, 20, 20), width=2)
            d.text((cx, cy), f"{t.kind[0].upper()}{t.level}", fill=(255, 255, 255), anchor="mm", font_size=22)
        return im

    # -- what the player orders -----------------------------------------------

    def do(self, line: str) -> str:
        words = re.sub(r"[^a-z0-9 ]+", " ", line.lower()).split()
        try:
            match words:
                case ["build", kind, x, y] if x.isdigit() and y.isdigit():
                    t = self.w.build(kind, int(x), int(y))
                    return f"built {t.name}, ${self.w.cash} left"
                case ["up", name]:
                    t = self.w.up(name)
                    return f"{t.name} is level {t.level}, ${self.w.cash} left"
                case ["sell", name]:
                    return f"sold for ${self.w.sell(name)}"
                case ["next"]:
                    return self._next()
        except Refused as e:
            raise NotAnOrder(str(e)) from e
        raise NotAnOrder("not one of: build KIND X Y, up NAME, sell NAME, next")

    def _next(self) -> str:
        w, cash = self.w, self.w.cash
        w.next()
        through = ", ".join(f"{n} {k}" for k, n in w.leaked.items()) or "nobody"
        self._ended = f"Wave {w.wave} is over: {through} got through, {w.lost[-1]} lives lost, ${w.cash - cash} earned."
        return TurnOver(f"wave {w.wave} played")

    def outcome(self) -> Outcome:
        w = self.w
        won = w.lives > 0 and w.wave >= WAVES
        return Outcome(w.share(), won, points=w.wave if w.lives > 0 else w.wave - 1, note=f"{'Won' if won else 'Lost in wave ' + str(w.wave) if w.lives <= 0 else 'Stopped after wave ' + str(w.wave)}, {w.lives} lives, {len(w.towers)} towers.",
                       stats={"lives": w.lives, "waves": w.wave, "lost_by_wave": w.lost, "towers": [f"{t.kind} {t.level} ({t.x},{t.y})" for t in w.towers], "cash_left": w.cash})


PACK = TurnPack(lambda scenario, engine: TinyTowers(int(scenario.settings["seed"])), Budget(looks=45))

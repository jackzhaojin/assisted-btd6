"""Verified game actions. Each one looks first, acts through the gate, looks again, and says
plainly whether it worked, with the evidence. None of them retries on its own or chooses a
different spot: when something fails the agent hears why and decides what to do next.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

import numpy as np

from . import perceive
from assisted_gaming.engines.mac.capture import Frame
from assisted_gaming.engines.mac.core import Engine
from assisted_gaming.engines.mac.gate import Blocked
from assisted_gaming.engines.mac.pause import pause

# Default BTD6 hotkeys. The hero key (U) only selects a hero that is already placed, so an
# unplaced hero is placed from its card instead.
TOWERS = {
    "dart": ("q", "DART"), "boomerang": ("w", "BOOMERANG"), "bomb": ("e", "BOMB"), "tack": ("r", "TACK"),
    "ice": ("t", "ICE"), "glue": ("y", "GLUE"), "sniper": ("z", "SNIPER"), "sub": ("x", "SUB"),
    "buccaneer": ("c", "BUCCANEER"), "ace": ("v", "ACE"), "heli": ("b", "HELI"), "mortar": ("n", "MORTAR"),
    "dartling": ("m", "DARTLING"), "wizard": ("a", "WIZARD"), "super": ("s", "SUPER"), "ninja": ("d", "NINJA"),
    "alchemist": ("f", "ALCHEMIST"), "druid": ("g", "DRUID"), "farm": ("h", "BANANA"), "spike": ("j", "SPIKE"),
    "village": ("k", "VILLAGE"), "engineer": ("l", "ENGINEER"), "beast": ("i", "BEAST"),
    "mermonkey": (None, "MERMONKEY"),  # no hotkey: picked from its card in the shop, see CARDS
}
CARDS = {"mermonkey": (26, 1288, 533)}  # wheel notches down from the top of the shop, and where the card is then
HEROES = ("BENJAMIN", "QUINCY", "GWENDOLIN", "STRIKER", "OBYN", "CHURCHILL", "EZILI", "PAT", "ADORA",
          "BRICKELL", "ETIENNE", "SAUDA", "PSI", "GERALDO", "CORVUS", "ROSALIA", "SILAS")
UPGRADE_KEYS = {1: ",", 2: ".", 3: "/"}
SHOP = (1335, 450)
HEADER = (1240, 110, 1432, 152)  # shop header: names the card under the cursor or the tower being held


@dataclass
class Result:
    status: str  # verified | refused | failed | unknown
    note: str
    evidence: dict = field(default_factory=dict)

    @property
    def ok(self) -> bool:
        return self.status == "verified"

    def as_dict(self) -> dict:
        return {"status": self.status, "note": self.note, **({"evidence": self.evidence} if self.evidence else {})}


# -- perception helpers used by the actions -------------------------------------------------


def header(frame: Frame) -> str:
    from assisted_gaming.engines.mac import ocr

    x0, y0, x1, y1 = HEADER
    img = frame.crop(x0, y0, x1, y1, hires=True)
    return " ".join(t.text for t in ocr.read(img)).upper()


def ring_shift(before: Frame, after: Frame, gx: float, gy: float, r0: float = 45, r1: float = 100) -> float:
    """How much redder the ground around (gx, gy) became: green/red ratio before minus after.
    A valid ghost darkens its range circle (shift near 0 or negative); an invalid one tints it
    red (shift about +0.2 measured on Monkey Meadow's orange ground)."""
    def gr(fr: Frame) -> float:
        a = fr.rgb.astype(float)
        H, W, _ = a.shape
        yy, xx = np.mgrid[0:H, 0:W]
        d = np.hypot(xx - gx, yy - gy)
        px = a[(d > r0) & (d < r1)]
        return float(px[:, 1].mean() / max(1.0, px[:, 0].mean()))
    return gr(before) - gr(after)


def panel(frame: Frame) -> dict | None:
    """The upgrade panel if one is open: its side, tower name and sell value. A left panel
    covers x 0-470; a right panel sits between the map and the shop column (x 880-1232)."""
    sell = [t for t in perceive.find(frame, "SELL") if t.center[0] < 1232]
    if not sell:
        return None
    s = sell[0]
    side = "left" if s.center[0] < frame.image.width / 2 else "right"
    x0, x1 = (0, 470) if side == "left" else (880, 1232)
    texts = [t for t in perceive.texts(frame) if x0 <= t.center[0] <= x1]
    name = next((t.text.upper() for t in sorted(texts, key=lambda t: t.y0) if len(t.text) > 3 and t.y0 < 130 and not t.text[0].isdigit()), "")
    value = None
    for t in texts:
        v = t.text.strip()
        if v.startswith("$") and abs(t.center[1] - s.center[1]) < 40:
            value = perceive._num(v[1:])
    hero = any(h in name for h in HEROES) or any("UNLOCK LEVEL" in t.text.upper() for t in texts)
    return {"side": side, "name": name, "sell_value": value, "hero": hero}


PATH_TOP = (372, 497, 622)  # top of each path's band in a tower panel (1440x900 layout)
PIP_X = (14, 36)  # pip column of a left-side panel; a right-side panel is 900 pt further right


def tiers(frame: Frame, side: str) -> list[int]:
    """Owned tiers per path, counted from the green pips in the panel."""
    dx = 0 if side == "left" else 900
    a = frame.rgb.astype(int)
    out = []
    for top in PATH_TOP:
        col = a[top:top + 104, PIP_X[0] + dx:PIP_X[1] + dx]
        green = (col[:, :, 1] > 170) & (col[:, :, 0] < 190) & (col[:, :, 2] < 120) & (col[:, :, 1] - col[:, :, 0] > 40)
        rows = green.sum(1) > 6
        runs, inside, length = 0, False, 0
        for r in rows:
            if r:
                length += 1
                inside = True
            else:
                if inside and length >= 8:
                    runs += 1
                inside, length = False, 0
        if inside and length >= 8:
            runs += 1
        out.append(min(runs, 5))
    return out


def path_price(frame: Frame, side: str, path: int) -> int | None:
    """The price printed on a path's next-upgrade button."""
    dx = 0 if side == "left" else 900
    top = PATH_TOP[path - 1]
    for t in perceive.texts(frame):
        x, y = t.center
        if 180 + dx <= x <= 330 + dx and top - 10 <= y <= top + 110 and t.text.strip().startswith("$"):
            return perceive._num(t.text.strip()[1:])
    return None


def _cash(frame: Frame) -> int | None:
    return perceive.hud(frame).cash


def _ingame(frame: Frame) -> None:
    d = perceive.danger(frame)
    if d:
        raise Blocked(f"This screen shows '{d}'. No game actions here.", "danger")
    if perceive.screen(frame) != "ingame":
        raise Blocked(f"Not in a game (screen: {perceive.screen(frame)}).", "screen")


def _cancel_hold(eng: Engine) -> bool:
    """Drop a held tower. Escape is pressed only while the red cancel X is visible, because
    Escape with nothing held opens the pause menu."""
    f = eng.look()
    if not perceive.red_x(f):
        return True
    eng.key("esc", planned=f.game)
    pause(0.25)
    return not perceive.red_x(eng.look())


def released(eng: Engine, cash0: int | None, wait: float = 0.3, polls: int = 6, gap: float = 0.12) -> tuple[Frame, bool]:
    """The frame after a placement click, and whether the game let go of the tower. The cancel X
    can outlive a good click: on Infernal (2026-11-08) Benjamin was placed and $665 spent, yet the
    X still showed 0.3 s after the click, so a single look called him kept in hand. Keep looking
    for about a second; the tower is placed once the X is gone or the cash has fallen (cash only
    falls when something is bought). Only an X that stays with cash unchanged means refused."""
    pause(wait)
    f = eng.look()
    for i in range(polls + 1):
        if not perceive.red_x(f):
            return f, True
        cash = _cash(f)
        if cash0 is not None and cash is not None and cash < cash0:
            return f, True
        if i < polls:
            pause(gap)
            f = eng.look()
    return f, False


def _close_panel(eng: Engine) -> None:
    f = eng.look()
    if panel(f) is not None and not perceive.red_x(f):
        eng.key("esc", planned=f.game)
        pause(0.25)
        g = eng.look()
        if perceive.screen(g) == "paused":
            raise Blocked("Escape opened the pause menu. Close it with Continue.", "paused")


# -- actions ----------------------------------------------------------------------------------


def pick_up(eng: Engine, tower: str, game=None) -> None:
    """Take a tower in hand: by its hotkey, or by its card for one that has none. The caller checks what came."""
    key, word = TOWERS[tower]
    if key:
        eng.key(key, planned=game)
        return
    down, x, y = CARDS[tower]
    for scroll in (False, True):  # the shop stays where it was scrolled to, so usually the card is there already
        if scroll:
            eng.wheel(*SHOP, 60)
            pause(0.3)
            eng.wheel(*SHOP, -down)
            pause(0.6)
        eng.click(x, y)
        pause(0.2)
        if word in header(eng.look()):
            return
        if perceive.red_x(eng.look()):
            _cancel_hold(eng)


def place(eng: Engine, tower: str, gx: float, gy: float) -> Result:
    t = tower.lower()
    f0 = eng.look()
    _ingame(f0)
    if perceive.red_x(f0) and not _cancel_hold(eng):
        return Result("failed", "A tower was already held and could not be dropped.")
    f0 = eng.look()
    cash0 = _cash(f0)
    if t in TOWERS:
        word = TOWERS[t][1]
        pick_up(eng, t, f0.game)
    else:
        return Result("failed", f"Unknown tower '{tower}'. Known: {', '.join(sorted(TOWERS))}. Heroes: place_hero.")
    # The ghost appears only once the cursor moves over the map: approach, then settle.
    eng.hover(gx + 14, gy + 10)
    pause(0.04)
    eng.hover(gx, gy)
    pause(0.15)
    f1 = eng.look()
    head = header(f1)
    if not perceive.red_x(f1) or word not in head:
        _cancel_hold(eng)
        why = "not enough cash, or the tower is locked" if perceive.red_x(f1) or word not in head else ""
        return Result("failed", f"The {tower} did not arm (shop shows '{head}'). {why}".strip(), {"cash": cash0})
    from .placement import Probe, outline

    red, white = outline(f0, f1, gx, gy)
    shift = ring_shift(f0, f1, gx, gy)
    if not Probe(gx, gy, shift, red, white).valid:
        _cancel_hold(eng)
        return Result("refused", f"The ghost turned red at ({gx:.0f}, {gy:.0f}): the game will not take a {tower} there (track, water, too close to another tower, or out of your area). Dropped it.", {"ring_shift": round(shift, 3), "outline_red": red, "outline_white": white})
    eng.click(gx, gy)
    f2, let_go = released(eng, cash0)
    if not let_go:
        _cancel_hold(eng)
        return Result("refused", f"The game kept the {tower} in hand after the click at ({gx:.0f}, {gy:.0f}), so it refused the spot. Dropped it.", {"ring_shift": round(shift, 3)})
    cash2 = _cash(f2)
    spent = (cash0 - cash2) if cash0 is not None and cash2 is not None else None
    ev = {"cash_before": cash0, "cash_after": cash2, "ring_shift": round(shift, 3)}
    if spent is not None and spent > 0:
        return Result("verified", f"Placed {tower} at ({gx:.0f}, {gy:.0f}); cash {cash0} -> {cash2}.", ev)
    if spent == 0:
        # A free tower: confirm something now stands at the spot that was not there before.
        box = (int(gx - 18), int(gy - 22), int(gx + 18), int(gy + 14))
        moved = perceive.changed(f0, f2, box)
        ev["sprite_change"] = round(moved, 1)
        if moved > 12:
            return Result("verified", f"Placed {tower} at ({gx:.0f}, {gy:.0f}) for free (new sprite at the spot).", ev)
        return Result("unknown", f"The {tower} left the cursor, cash did not change and nothing new is visible at the spot.", ev)
    return Result("unknown", f"The {tower} left the cursor but cash could not be read to confirm it.", ev)


def select(eng: Engine, gx: float, gy: float) -> tuple[Frame, dict | None]:
    f0 = eng.look()
    _ingame(f0)
    if perceive.red_x(f0):
        _cancel_hold(eng)
        f0 = eng.look()
    if panel(f0) is not None:  # clicking a selected tower again would close its panel
        _close_panel(eng)
        f0 = eng.look()
    eng.click(gx, gy, planned=f0.game)
    pause(0.3)
    f1 = eng.look()
    return f1, panel(f1)


def upgrade(eng: Engine, gx: float, gy: float, path: int, times: int = 1, top: int = 5) -> Result:
    """`top`: the highest tier this game allows. It is read off the open panel before every press, because in CHIMPS nothing can be sold again."""
    if path not in UPGRADE_KEYS:
        return Result("failed", "Path must be 1 (top), 2 (middle) or 3 (bottom).")
    f1, p = select(eng, gx, gy)
    if p is None:
        return Result("failed", f"No upgrade panel opened at ({gx:.0f}, {gy:.0f}): no tower there.")
    if p["hero"]:
        _close_panel(eng)
        return Result("refused", f"That is the hero ({p['name']}). The upgrade keys level heroes up, which Jack does not want.")
    bought: list[int | None] = []
    f = f1
    before = tiers(f, p["side"])
    if top < 5 and before[path - 1] >= top:
        _close_panel(eng)
        return Result("refused", f"Refused. Path {path} of {p['name']} is at tier {before[path - 1]}, and this game allows nothing above tier {top}.", {"tiers": "-".join(map(str, before))})
    for i in range(min(times, top - before[path - 1]) if top < 5 else times):
        price = path_price(f, p["side"], path)
        eng.key(UPGRADE_KEYS[path], planned=f.game)
        pause(0.35)
        g = eng.look()
        now = tiers(g, p["side"])
        if now[path - 1] == before[path - 1] + 1:
            bought.append(price)
            before, f = now, g
        else:
            break
    _close_panel(eng)
    ev = {"tower": p["name"], "side": p["side"], "prices": bought, "tiers": "-".join(map(str, before))}
    if len(bought) == times:
        return Result("verified", f"Bought {times} path {path} upgrade(s) on {p['name']}; it is now {ev['tiers']}.", ev)
    if bought:
        return Result("failed", f"Bought {len(bought)} of {times} path {path} upgrades on {p['name']} (now {ev['tiers']}); the next did not go through (cash, or path closed).", ev)
    return Result("failed", f"The path {path} upgrade on {p['name']} did not go through: not enough cash, or the path is closed. It is {ev['tiers']}.", ev)


def next_level(frame: Frame, side: str) -> tuple[int, int | None] | None:
    """What the open hero panel offers: (the next level, its price in the game's cash). None at level 20 or without such a panel."""
    x0, x1 = (0, 470) if side == "left" else (880, 1232)
    ts = [t for t in perceive.texts(frame) if x0 <= t.center[0] <= x1]
    for t in ts:
        m = re.search(r"LEVEL\s*(\d{1,2})\b", perceive.plain(t.text).replace("O", "0"))
        if m and "UNL" in perceive.plain(t.text):
            below = sorted((o for o in ts if o is not t and "$" in o.text and -20 < o.center[1] - t.center[1] < 150), key=lambda o: abs(o.center[1] - t.center[1]))
            return int(m[1]), perceive._num(below[0].text.strip().lstrip("$ ")) if below else None
    return None


def level(eng: Engine, gx: float, gy: float, times: int = 1) -> Result:
    """Buy the hero's next levels with the game's own cash. Jack does not want that in ordinary games (towers first), so only a game whose plan is
    the hero gets this order (`--levels`; CHIMPS with nothing above tier 3, 2027-01-01). It costs no account currency."""
    f, p = select(eng, gx, gy)
    if p is None or not p["hero"]:
        if p is not None:
            _close_panel(eng)
        return Result("failed", f"No hero panel opened at ({gx:.0f}, {gy:.0f}).")
    bought, offer = [], next_level(f, p["side"])
    for _ in range(times):
        if offer is None:
            break
        eng.key(UPGRADE_KEYS[1], planned=f.game)
        pause(0.35)
        f = eng.look()
        now = next_level(f, p["side"])
        if now is not None and now[0] <= offer[0] or now is None and offer[0] < 20:
            offer = now or offer
            break
        bought.append(offer[1])
        offer = now
    _close_panel(eng)
    at = offer[0] - 1 if offer else 20 if bought else None
    ev = {"level": at, "next": offer[1] if offer else None, "prices": bought}
    if len(bought) == times or bought and offer is None:
        return Result("verified", f"The hero is now level {at}.", ev)
    return Result("failed", f"Bought {len(bought)} of {times} levels (the hero is level {at if at is not None else '?'}); the next did not go through: not enough cash, or he is at level 20.", ev)


def aim(eng: Engine, tx: float, ty: float, gx: float, gy: float) -> Result:
    """Set the spot a Mortar fires at: its panel's SET TARGET button, then the spot (tried on Scrapyard, 2026-12-31)."""
    f1, p = select(eng, tx, ty)
    if p is None:
        return Result("failed", f"No panel opened at ({tx:.0f}, {ty:.0f}): no tower there.")
    button = next((t.center for t in perceive.texts(f1) if "SET TARGET" in perceive.plain(t.text).upper()), None)
    if button is None:
        _close_panel(eng)
        return Result("failed", f"{p['name']} has no SET TARGET button")
    eng.click(*button, planned=f1.game)
    pause(0.35)
    f2 = eng.look()
    if panel(f2) is not None:
        _close_panel(eng)
        return Result("failed", "the SET TARGET button did not answer")
    eng.click(gx, gy, planned=f2.game)
    pause(0.35)
    f3 = eng.look()
    if panel(f3) is None and perceive.red_x(f3):
        _cancel_hold(eng)
        return Result("failed", f"no target can be set at ({gx:.0f}, {gy:.0f})")
    _close_panel(eng)
    return Result("verified", f"{p['name']} fires at ({gx:.0f}, {gy:.0f}) now")


MOST = 5000  # no obstacle worth removing costs more; Three Mines asks up to $100,000


def clear(eng: Engine, gx: float, gy: float) -> Result:
    """Pay a removable map obstacle away with the game's own cash. The price is read before anything is bought."""
    f1 = eng.look()
    bad = perceive.forbidden_at(f1, gx, gy)
    if bad:
        return Result("refused", f"'{bad}' is at that spot; the engine never clicks it.")
    cash0 = _cash(f1)
    eng.click(gx, gy, planned=f1.game)
    asked = None
    for _ in range(3):
        pause(0.3)
        f2 = eng.look()
        asked = perceive.removal(f2)
        if asked:
            break
    if not asked:
        if panel(f2) is not None:
            _close_panel(eng)
        return Result("failed", f"nothing to remove at ({gx:.0f}, {gy:.0f}): no question with a price came up", {"saw": [t.text for t in perceive.texts(f2) if t.center[0] < 1230][:14]})
    price, x, y = asked
    ev = {"price": price, "cash_before": cash0}
    if price > MOST or cash0 is None or price > cash0:
        eng.click(x - 92, y + 104, planned=f2.game)
        why = f"more than the engine ever pays (${MOST:,})" if price > MOST else f"your cash is {'unread' if cash0 is None else f'${cash0:,}'}"
        return Result("failed", f"removing that costs ${price:,}; {why}. Not bought.", ev)
    eng.click(x + 88, y + 104, planned=f2.game)
    pause(0.6)
    f3 = eng.look()
    if perceive.removal(f3):
        eng.click(x - 92, y + 104, planned=f3.game)
        return Result("failed", f"the ${price:,} question stayed open, so it was closed again", ev)
    ev["cash_after"] = _cash(f3)
    return Result("verified", f"removed for ${price:,}; that ground is free now", ev)


def sell(eng: Engine, gx: float, gy: float, expect: str | None = None) -> Result:
    f1, p = select(eng, gx, gy)
    if p is None:
        return Result("failed", f"No tower selected at ({gx:.0f}, {gy:.0f}).")
    if expect and expect.upper() not in p["name"]:
        _close_panel(eng)
        return Result("refused", f"The tower there is {p['name']}, not {expect}. Not selling.")
    cash0 = _cash(f1)
    eng.key("backspace", planned=f1.game)
    pause(0.35)
    f2 = eng.look()
    cash2 = _cash(f2)
    ev = {"tower": p["name"], "sell_value": p["sell_value"], "cash_before": cash0, "cash_after": cash2}
    if panel(f2) is None and cash0 is not None and cash2 is not None and cash2 > cash0:
        return Result("verified", f"Sold {p['name']} for ${cash2 - cash0}.", ev)
    return Result("unknown", "Pressed sell, but the cash change did not confirm it.", ev)

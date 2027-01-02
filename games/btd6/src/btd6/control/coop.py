"""Co-op cash sending (private co-op with Jack's own accounts only, AGENTS.md rule 4).

The co-op sidebar (coin tab) lists each partner: name, their cash, and a green button labelled
with exactly what one press sends (20% of your cash at $500 or more, $100 from $100 to $499,
everything below $100). Layout read from the 2026-11-02 co-op game: partner name about
(1089, 179), their cash (1148, 219), send button (1111, 274), 'Request $' (1094, 367), close X
(928, 168); with the panel closed, the two-monkey co-op button sits at about (1173, 198).
Verification is the wallets, not the click: own cash must fall and the partner's must rise.
"""

from __future__ import annotations

import re
import time
from dataclasses import dataclass

from . import perceive
from .actions import Result, _cash, _ingame
from assisted_gaming.engines.mac.capture import Frame
from assisted_gaming.engines.mac.core import Engine
from assisted_gaming.engines.mac.gate import Blocked

COOP_BUTTON = (1173, 198)
PANEL_X = (900, 1235)
CLOSE_X = (928, 168)
COINS_TAB, TALK_TAB = (1037, 139), (1160, 139)
CODE_FIELD = (638, 513)
GO = (952, 510)
# The emojis on the agent's account (Jack bought them; seen 2026-12-25): name -> x, y, and whether that is with the list at its top.
# The list has ten rows of three; a drag takes it from the top to the end.
_ROWS = [(y, True) for y in (217, 307, 397, 487, 577)] + [(y, False) for y in (268, 358, 448, 538, 628)]
EMOJIS = {n: (x, y, top) for (y, top), names in zip(_ROWS, (
    ("fine", "more", "hi"), ("ready", "well-done", "good-job"), ("thanks", "sorry", "slow"), ("afk", "gg", "freeplay"), ("stop", "yes", "cool"),
    ("think", "laugh", "happy"), ("giggle", "dizzy", "cry"), ("camo", "lead", "ceramic"), ("moab", "weapons", "money"), ("farm", "dj", "benjamin")))
    for x, n in zip((987, 1077, 1167), names)}
MONEY = re.compile(r"^(?:[^0-9A-Za-z\s]|S)\s*(?:\d[\d,\.]*|[Oo])$")  # the $ is now and then read as a dot, a section sign or an S


@dataclass
class Partner:
    name: str
    cash: int | None
    send_amount: int | None
    send_at: tuple[float, float] | None


def panel_open(frame: Frame) -> bool:
    return any("REQUEST" in t.text.upper() and PANEL_X[0] <= t.center[0] <= PANEL_X[1] for t in perceive.texts(frame))


def partners(frame: Frame) -> list[Partner]:
    """Partner rows in the open panel, top to bottom. A row is a name, then a $ amount (their
    cash) to its right, then the send button's $ amount below."""
    texts = [t for t in perceive.texts(frame) if PANEL_X[0] <= t.center[0] <= PANEL_X[1] and t.center[1] < 700]
    money = [t for t in texts if MONEY.match(t.text.strip())]
    names = [t for t in texts if not MONEY.match(t.text.strip()) and len(t.text.strip()) >= 3
             and "REQUEST" not in t.text.upper() and not re.fullmatch(r"[\d/,\. ]+", t.text.strip())
             and t.text.strip().upper() not in ("ROUND", "UPGRADES")]
    out = []
    for n in sorted(names, key=lambda t: t.center[1]):
        below = sorted([m for m in money if 0 < m.center[1] - n.center[1] < 130], key=lambda m: m.center[1])
        if len(below) < 2:
            continue
        cash, button = below[0], below[1]
        out.append(Partner(n.text.strip(), perceive._num(cash.text.strip()[1:]), perceive._num(button.text.strip()[1:]), button.center))
    return out


def panel_shown(frame: Frame) -> bool:
    """Is the co-op panel up, on either tab? The strip under its two tabs is plain brown, and its X is white on orange.
    The X alone was not enough: a boat on the water behind it is orange too (Infernal, round 80)."""
    bar = frame.rgb[164:172, 960:1220].astype(int)
    r, g, b = bar[:, :, 0], bar[:, :, 1], bar[:, :, 2]
    brown = ((r > 160) & (r < 215) & (r - g > 20) & (r - g < 50) & (r - b > 60) & (r - b < 110)).mean()
    return bool(brown > 0.8 and (frame.rgb[160:178, 918:938].min(axis=2) > 200).sum() > 120)


def _open(eng: Engine) -> Frame:
    f = eng.look()
    _ingame(f)
    if panel_open(f) or panel_shown(f):
        return f
    eng.click(*COOP_BUTTON, planned=f.game)
    time.sleep(0.6)
    return eng.look()


def open_panel(eng: Engine) -> Frame:
    """The panel on its coins tab. It opens on the tab that was used last (seen 2026-12-25)."""
    g = _open(eng)
    if not panel_open(g) and panel_shown(g):
        eng.click(*COINS_TAB, planned=g.game)
        time.sleep(0.5)
        g = eng.look()
    if not panel_open(g):
        raise Blocked("The co-op cash panel did not open (not a co-op game, or the button moved). Open it once by hand.", "coop")
    return g


def open_talk(eng: Engine) -> Frame:
    """The panel on its speech bubble tab: the emojis this account owns."""
    g = _open(eng)
    if panel_open(g):
        eng.click(*TALK_TAB, planned=g.game)
        time.sleep(0.5)
        g = eng.look()
    if panel_open(g) or not panel_shown(g):
        raise Blocked("The emoji tab did not open.", "coop")
    return g


def join_screen(frame: Frame) -> bool:
    up = [t.text.strip().upper() for t in perceive.texts(frame)]
    return "JOIN MATCH" in up and any(u.startswith("ENTER COD") for u in up)  # now and then read as CODG


def field_text(frame: Frame) -> str:
    """What stands in the code field, as read."""
    return "".join(t.text for t in perceive.texts(frame) if 445 <= t.center[0] <= 832 and 478 <= t.center[1] <= 548).replace(" ", "").upper()


def reads_as(got: str, code: str) -> bool:
    """Is this the code? O and 0, I and 1 and L look alike, and the blinking cursor behind the last letter is read as one more I."""
    alike = str.maketrans("O0I1L|", "001111")
    got, code = got.translate(alike), code.translate(alike)
    return got == code or got == code + "1"


def enter_code(eng: Engine, code: str) -> Result:
    """Type a match code that a partner gave us into the field, and read it back. It does not press GO. The code is a key to
    someone's private match: it is never written to a file or a log, and the result does not repeat it."""
    code = code.strip().upper()
    if not re.fullmatch(r"[A-Z0-9]{4,12}", code):
        return Result("failed", "That does not look like a match code (4 to 12 letters and digits).")
    f = eng.look()
    if not join_screen(f):
        raise Blocked("The screen with the code field is not open (Home > Play Social > Join Match).", "screen")
    eng.click(*CODE_FIELD, planned=f.game)
    time.sleep(0.4)
    for _ in range(12 if field_text(f) else 0):  # more than it can hold: the reading may have missed a letter
        eng.key("backspace")
    eng.type_code(code)
    got = None
    for _ in range(3):  # one reading in a few misses a word or takes the cursor for something else
        time.sleep(0.4)
        g = eng.look()
        if not join_screen(g):
            continue
        got = field_text(g)
        if reads_as(got, code):
            return Result("verified", f"All {len(code)} characters are in the field.")
    if got is None:
        return Result("unknown", "The code screen could not be read after typing; look at the picture.")
    return Result("unknown", f"The field shows {len(got)} characters and they do not read like the code. Compare it with the picture before pressing GO.")


def close_panel(eng: Engine) -> bool:
    """Shut the panel with its X if it is open. True when it is shut afterwards."""
    f = eng.look()
    if not panel_open(f) and not panel_shown(f):
        return True
    eng.click(*CLOSE_X, planned=f.game)
    time.sleep(0.5)
    g = eng.look()
    return not panel_open(g) and not panel_shown(g)


def _at_top(frame: Frame) -> bool:
    """Is the emoji list scrolled to its top? Then the red stop sign is whole, in the fifth row."""
    box = frame.rgb[550:606, 958:1016].astype(int)
    return int(((box[:, :, 0] > 170) & (box[:, :, 1] < 70) & (box[:, :, 2] < 70)).sum()) > 400


def say(eng: Engine, name: str) -> Result:
    """Show the partner one emoji. The panel shuts by itself after it, and the bubble stands on the map for a few seconds."""
    if name not in EMOJIS:
        return Result("failed", f"No emoji called '{name}'. There are: {', '.join(EMOJIS)}.")
    col, row, top = EMOJIS[name]
    f = open_talk(eng)
    for _ in range(2):
        if _at_top(f) == top:
            break
        eng.drag((1032, 300), (1032, 655)) if top else eng.drag((1032, 655), (1032, 300))
        time.sleep(0.7)
        f = eng.look()
    if not panel_shown(f) or _at_top(f) != top:
        close_panel(eng)
        return Result("failed", "The emoji list did not scroll to the right place; nothing was sent.")
    eng.click(col, row, planned=f.game)
    time.sleep(0.4)
    g = eng.look()
    return Result("unknown", "Pressed, but the panel is still open.") if panel_shown(g) else Result("verified", f"said {name}")


def presses_for(cash: int, keep: int = 0, most: int = 15) -> int:
    """How many presses of the send button bring `cash` down to `keep`: a fifth each from $500 up, then $100 each, then the rest."""
    n = 0
    while n < most and cash > keep:
        one = cash // 5 if cash >= 500 else min(cash, 100)
        if one <= 0 or cash - one < keep:
            break
        cash, n = cash - one, n + 1
    return n


def split(cash: int, keep: int, given: list[int], most: int = 15) -> list[int]:
    """Whose button to press, one press after the other, so that everybody has got about the same in the end: the next press goes to
    the one who has got least so far. `given` is what each had before; it is brought up to date."""
    order: list[int] = []
    while len(order) < most and presses_for(cash, keep, 1):
        one = cash // 5 if cash >= 500 else min(cash, 100)
        i = given.index(min(given))
        given[i], cash = given[i] + one, cash - one
        order.append(i)
    return order


def pour(eng: Engine, keep: int = 0, partner: str | None = None, given: dict[int, int] | None = None) -> Result:
    """Tap the send button until own cash is down to `keep`, and leave the panel open for the next time. Jack, 2026-12-25:
    spam it like a person, about every 100 ms. Not checked press by press; the next reading of the cash shows what is left.
    With three or four players `partner` says whose button (a part of the name is enough); without it all of them get the same
    (Jack, 2027-01-01), and `given` remembers from pour to pour what each row of the panel has got."""
    f = open_panel(eng)
    rows, cash = partners(f), _cash(f)
    for _ in range(4):  # a name or an amount is misread now and then: then the other one got it all (2027-01-01)
        if len(rows) >= len(given or ()) and all(r.send_at for r in rows):
            break
        time.sleep(0.25)
        f = open_panel(eng)
        rows, cash = partners(f), _cash(f)
    if len(rows) < len(given or ()):
        return Result("failed", f"Only {len(rows)} of {len(given or ())} partners could be read; nothing was sent.")
    if partner is not None and len(rows) > 1:
        rows = [r for r in rows if partner.lower() in r.name.lower()][:1]
    if not rows or any(r.send_at is None for r in rows):
        return Result("failed", "The send button could not be read.")
    if len(rows) > 1:
        if cash is None:  # an explosion behind the number hides it (2027-01-01); the button says a fifth of it, from $500 up
            one = rows[0].send_amount or rows[-1].send_amount
            if not one:
                return Result("failed", "The cash could not be read, so it could not be shared out.")
            cash = one * 5 if one > 100 else one
        before = given if given is not None else {}
        got = [before.get(i, 0) for i in range(len(rows))]
        order = split(cash, keep, got)
        for i in order:
            eng.presses(*rows[i].send_at, times=1, planned=f.game)
        before.update(enumerate(got))
        return Result("verified", f"tapped {len(order)} times, shared out to {len(rows)}", {"cash": cash, "presses": len(order), "given": got})
    n = presses_for(cash, keep) if cash is not None else 0 if keep else 3  # unread: a few taps do no harm when all of it goes
    if n:
        eng.presses(*rows[0].send_at, times=n, planned=f.game)
    return Result("verified", f"tapped {n} times", {"cash": cash, "presses": n})


def send_cash(eng: Engine, times: int = 1, partner: str | None = None, keep: int = 0) -> Result:
    """Press a partner's send button up to `times` times, each verified by both wallets.
    Stops early if own cash would fall below `keep`."""
    f = open_panel(eng)
    rows = partners(f)
    if not rows:
        return Result("failed", "The co-op panel is open but no partner row was readable.")
    if partner is None and len(rows) > 1:
        return Result("refused", f"Refused. There are several partners ({', '.join(r.name for r in rows)}); name one.")
    row = next((r for r in rows if partner is None or partner.lower() in r.name.lower()), None)
    if row is None:
        return Result("failed", f"No partner called '{partner}' in the panel ({', '.join(r.name for r in rows)}).")
    sent, log, name, alone = 0, [], row.name, len(rows) == 1
    for _ in range(times):
        for _ in range(4):  # the button's amount blinks through a change and is misread now and then
            f = open_panel(eng)  # it can be closed again after a press (first live game, 2026-12-25)
            rows = partners(f)
            row = next((r for r in rows if r.name == name), rows[0] if alone and len(rows) == 1 else None)
            if row is not None and row.send_at is not None and row.send_amount:
                break
            time.sleep(0.25)
        mine = _cash(f)
        if row is None or row.send_at is None or not row.send_amount:
            break
        if mine is not None and mine - row.send_amount < keep:
            log.append(f"stopped: sending ${row.send_amount} would leave less than ${keep}")
            break
        before_partner = row.cash
        eng.click(*row.send_at, planned=f.game)
        time.sleep(0.8)  # co-op actions sync with a short delay
        g = eng.look()
        after_rows = partners(g)
        after_partner = next((r.cash for r in after_rows if r.name == name or alone), None)
        after_mine = _cash(g)
        dropped = mine is not None and after_mine is not None and after_mine < mine
        rose = before_partner is not None and after_partner is not None and after_partner > before_partner
        if dropped or rose:
            sent += row.send_amount
            log.append(f"sent ${row.send_amount} (mine {mine} -> {after_mine}, {row.name} {before_partner} -> {after_partner})")
        else:
            log.append(f"press did not move either wallet (mine {mine} -> {after_mine})")
            break
    ev = {"partner": name, "presses": log, "sent": sent}
    if sent:
        return Result("verified", f"Sent ${sent} to {name} in {len([l for l in log if l.startswith('sent')])} press(es).", ev)
    return Result("failed", "No cash was sent.", ev)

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
from .capture import Frame
from .core import Engine
from .gate import Blocked

COOP_BUTTON = (1173, 198)
PANEL_X = (900, 1235)
CLOSE_X = (928, 168)
CODE_FIELD = (638, 513)
GO = (952, 510)
MONEY = re.compile(r"^\$\s*[\d,\.]+$")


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


def open_panel(eng: Engine) -> Frame:
    f = eng.look()
    _ingame(f)
    if panel_open(f):
        return f
    eng.click(*COOP_BUTTON, planned=f.game)
    time.sleep(0.6)
    g = eng.look()
    if not panel_open(g):
        raise Blocked("The co-op cash panel did not open (not a co-op game, or the button moved). Open it once by hand.", "coop")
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
    if not panel_open(f):
        return True
    eng.click(*CLOSE_X, planned=f.game)
    time.sleep(0.5)
    return not panel_open(eng.look())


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
    sent, log = 0, []
    for _ in range(times):
        f = eng.look()
        rows = partners(f)
        row = next((r for r in rows if r.name == row.name), None)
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
        after_partner = next((r.cash for r in after_rows if r.name == row.name), None)
        after_mine = _cash(g)
        dropped = mine is not None and after_mine is not None and after_mine < mine
        rose = before_partner is not None and after_partner is not None and after_partner > before_partner
        if dropped or rose:
            sent += row.send_amount
            log.append(f"sent ${row.send_amount} (mine {mine} -> {after_mine}, {row.name} {before_partner} -> {after_partner})")
        else:
            log.append(f"press did not move either wallet (mine {mine} -> {after_mine})")
            break
    ev = {"partner": row.name if row else None, "presses": log, "sent": sent}
    if sent:
        return Result("verified", f"Sent ${sent} to {row.name} in {len([l for l in log if l.startswith('sent')])} press(es).", ev)
    return Result("failed", "No cash was sent.", ev)

"""What is on screen, read locally (OCR plus a few pixel checks), no model call.

The model still looks at the frame and decides; this module answers the questions that must
not depend on a model's reading: which screen this is, how much cash there is, whether a
purchase or competitive screen is up (input is then refused), and whether an action worked.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

import numpy as np
from PIL import Image, ImageDraw

from assisted_gaming import ocr
from assisted_gaming.engines import Frame
from assisted_gaming.ocr import Text

# Words that mean a screen can spend account currency or enter a competitive or public mode.
# Clicking by label is refused on these screens, and these labels are never clicked.
DANGER_WORDS = (
    "UNLOCK", "PURCHASE", "BUY ", "BUY", "GET MORE", "SPECIAL OFFER", "CONTESTED TERRITORY", "RACE",
    "BOSS EVENT", "BOSS BLOON", "QUICK MATCH", "LEADERBOARD", "CHALLENGE BROWSER", "TROPHY STORE",
    "MONKEY MONEY", "INSTA MONKEY", "USE POWER", "DOUBLE CASH", "STORE",
)
NEVER_CLICK = {"BUY", "UNLOCK", "PURCHASE", "GET MORE", "QUICK MATCH", "CONTINUE FOR", "CONTINUE?", "WATCH",
               "UNLOCK LEVEL", "SEND TRAIN", "INSTA", "USE POWER", "ACTIVATE POWER"}
# In a game, these words are normal (hero level-up costs game cash, Monkey Money shows on no
# in-game screen), so they do not stop game actions; the labels are still never clicked.
INGAME_OK = {"UNLOCK", "BUY", "STORE"}


@dataclass
class Hud:
    lives: int | None = None
    cash: int | None = None
    round: int | None = None
    rounds: int | None = None


def texts(frame: Frame) -> list[Text]:
    cached = getattr(frame, "_texts", None)
    if cached is None:
        cached = ocr.read(frame.image)
        frame._texts = cached  # type: ignore[attr-defined]
    return cached


def words(frame: Frame) -> str:
    return " | ".join(t.text for t in texts(frame))


def _num(s: str) -> int | None:
    s = s.replace(",", "").replace(".", "").replace(" ", "")
    s = s.replace("O", "0").replace("o", "0").replace("l", "1").replace("I", "1").replace("S", "5")
    return int(s) if s.isdigit() else None


def cash_text(raw: str) -> int | None:
    """Cash as the HUD prints it: a comma every three digits from $1,000 up. OCR sometimes reads
    the comma as a digit (about $2,620 came back as 26147), so a reading with the wrong grouping is
    treated as unread rather than trusted."""
    raw = raw.replace(".", ",").replace(" ", "")
    if not re.fullmatch(r"\d{1,3}(,\d{3})*", raw):
        return None
    return _num(raw)


def hud(frame: Frame) -> Hud:
    """Lives, cash and round from the top strip of an in-game frame. Read from a fresh OCR of
    the strip at 2x so small digits are reliable; positions shift when a side panel is open."""
    strip = frame.crop(0, 0, frame.image.width, 105, hires=True)
    k = strip.width / frame.image.width
    found = ocr.read(strip, scale=k)
    out = Hud()
    for t in found:
        s = t.text.strip()
        m = re.fullmatch(r"\$\s*([\d,\.]+)", "$0" if re.fullmatch(r"[^\w\s]\s*[Oo0]", s) else s)  # an empty wallet reads as a letter
        if m and out.cash is None:
            out.cash = cash_text(m.group(1))
            continue
        m = re.search(r"(\d+)\s*/\s*(\d+)", s)
        if m and t.center[0] > frame.image.width * 0.45:
            out.round, out.rounds = int(m.group(1)), int(m.group(2))
            continue
    # Lives: the number just right of the heart, left of the cash.
    cash_x = next((t.x0 for t in found if t.text.strip().startswith("$")), frame.image.width / 2)
    for t in sorted(found, key=lambda t: t.x0):
        n = _num(t.text.strip())
        if n is not None and t.x1 <= cash_x and not t.text.strip().startswith("+"):
            out.lives = _lives(frame, t, n, cash_x)
            break
    return out


def shield(image: Image.Image) -> int | None:
    """The blue '+25' under the heart: bonus lives that take the first leaks and fill up again, so the life counter can
    stand still while bloons get through. Read off the 1440x900 picture from the blue ink alone, and only believed when
    as many digits were read as are drawn: read straight off the picture, Dark Dungeons (2026-12-25) gave nothing on 24
    of 85 pictures and 5 for 25 on four, and a leak in round 4 was reported a round late. The strict limit keeps out the blue
    barrels behind the heart on Workshop, which left all 85 pictures unread; the loose one reads the odd digit the strict one loses."""
    return next((n for n in (_blue_number(image, limit) for limit in (215, 170)) if n is not None), None)


def _blue_number(image: Image.Image, limit: int) -> int | None:
    a = np.asarray(image.convert("RGB").crop((30, 84, 104, 118)).resize((296, 136), Image.LANCZOS)).astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    ink = Image.fromarray(np.where((b > limit) & (b - r > 110) & (g - r > 10), 0, 255).astype("uint8")).copy()  # a picture made from an array cannot be drawn on
    for x in range(ink.width):  # the lower edge of the heart's ring hangs in from above
        if ink.getpixel((x, 0)) == 0:
            ImageDraw.floodfill(ink, (x, 0), 255)
    col = (np.asarray(ink) == 0).sum(axis=0)
    runs, start = [], None
    for i, v in enumerate([*col, 0]):
        if v and start is None:
            start = i
        elif not v and start is not None:
            if i - start >= 12:
                runs.append((start, i))
            start = None
    if not 2 <= len(runs) <= 3:  # the plus sign and one or two digits
        return None
    pad = Image.new("RGB", (376, 216), "white")
    pad.paste(ink.convert("RGB"), (40, 40))
    for t in ocr.read(pad):
        m = re.fullmatch(r"\D?\s*(\d{1,2})", t.text.strip().upper().replace("O", "0"))
        if m and len(m[1]) == len(runs) - 1 and int(m[1]) <= 50:
            return int(m[1])
    return None


def glyphs(frame: Frame, x0: float, x1: float, y0: float, y1: float) -> list[tuple[float, float]]:
    """The HUD's white digits between x0 and x1 (game points) in the band y0..y1, one (start, end)
    per glyph. The digits are pure white with a black outline, so each is a run of columns holding
    white ink. A run counts only if some column is at least 40% of the band tall and it is digit
    wide, which leaves out the heart's glow and the specks around it (calibrated on 60 frames,
    2026-11-09: the glyph count matched the digit count on every in-game frame)."""
    k = frame.hires.width / frame.image.width
    x0, x1 = max(0.0, x0), min(float(frame.image.width), x1)
    if x1 - x0 < 2 or y1 - y0 < 2:
        return []
    a = np.asarray(frame.crop(x0, y0, x1, y1, hires=True)).astype(int)
    col = (a.min(axis=2) > 225).sum(axis=0)
    h = a.shape[0]
    out, start = [], None
    for i, v in enumerate([*col, 0]):
        if v and start is None:
            start = i
        elif not v and start is not None:
            tall = col[start:i].max()
            # Ink cut off by the left edge of the window belongs to something wider standing there: the holiday
            # heart's white ring (2026-12-25) counted as a fourth digit of 200 and left the lives unread.
            ring = start == 0 and tall < 0.6 * h
            if tall >= 0.4 * h and 0.12 * h <= i - start <= 0.9 * h and not ring:
                out.append((x0 + start / k, x0 + i / k))
            start = None
    return out


def _lives(frame: Frame, t: Text, n: int, cash_x: float) -> int | None:
    """Check the lives reading against the digits actually drawn. OCR once read 196 as 96: the
    leading 1 sits against the heart and was dropped. When more glyphs are drawn than digits were
    read, read the digits again on their own (black on white, nothing else in the crop: a looser
    crop let the heart's edge read as an extra 1) and keep that only if its length matches the
    glyphs; otherwise the lives are unread rather than wrong."""
    h = t.y1 - t.y0
    runs = glyphs(frame, t.x0 - 0.8 * h, min(t.x1 + 1.6 * h, cash_x - 4), t.y0, t.y1)
    touching = [i for i, (a, b) in enumerate(runs) if b > t.x0 and a < t.x1]
    if not touching:
        return n
    lo, hi = touching[0], touching[-1]
    while lo > 0 and runs[lo][0] - runs[lo - 1][1] <= 0.35 * h:
        lo -= 1
    while hi + 1 < len(runs) and runs[hi + 1][0] - runs[hi][1] <= 0.35 * h:
        hi += 1
    drawn = runs[lo:hi + 1]
    if 100 <= n <= 250 and 1.8 * h <= t.x1 - t.x0 <= 2.6 * h:
        return n  # three digits in a box three digits wide: it is the count of the drawn ones that failed, on white ground (Moon Landing: 100 became 1, 2026-12-31)
    if len(drawn) == 1 and n >= 10:  # Impoppable's lone 1 beside the heart came back as 50 (2026-12-25)
        return 1 if drawn[0][1] - drawn[0][0] < 0.5 * h else None
    if len(drawn) <= len(str(n)):
        return n
    crop = np.asarray(frame.crop(drawn[0][0] - 1, t.y0 - 0.1 * h, drawn[-1][1] + 1, t.y1 + 0.1 * h, hires=True)).astype(int)
    ink = np.where(crop.min(axis=2) > 225, 0, 255).astype(np.uint8)
    pad = int(0.4 * ink.shape[0])
    img = Image.fromarray(np.pad(ink, pad, constant_values=255)).convert("RGB")
    for again in ocr.read(img):
        m = _num(again.text.strip())
        if m is not None and len(str(m)) == len(drawn):
            return m
    return None


def find(frame: Frame, label: str, exact: bool = True) -> list[Text]:
    want = label.strip().upper()
    hits = []
    for t in texts(frame):
        got = t.text.strip().upper()
        if (got == want) if exact else (want in got):
            hits.append(t)
    return hits


def insta_reveal(frame: Frame) -> bool:
    """The reward card shown when a chest opens: an 'INSTA MONKEY!' banner, the tower's name and its
    tiers (and 'New' for a first copy), nothing else. A click there only moves on to the next reward; nothing is used or spent."""
    ts = [t.text.strip().upper() for t in texts(frame)]
    rest = [t for t in ts if not t.startswith("INSTA MONKEY") and t != "NEW"]
    return len(rest) < len(ts) and len(rest) <= 2 and any(re.fullmatch(r"\d-\d-\d", t) for t in rest)


def money_reveal(frame: Frame) -> bool:
    """The card a free chest shows for Monkey Money: an amount, the words 'Monkey Money', nothing else, on a screen that is
    black at the edges. A click there only moves on to the next reward. A price has a dollar sign, a button or more words."""
    ts = sorted(t.text.strip().upper() for t in texts(frame))
    if len(ts) != 2 or ts[1] != "MONKEY MONEY" or not re.fullmatch(r"\d[\d,]*", ts[0]):
        return False
    return _dark_edges(frame)


def daily_reward(frame: Frame) -> bool:
    """The 'DAILY REWARD' panel after the daily chest: today's gift (TODAY, or CLAIMED later on) and the next four days. It sells
    nothing; the only button is its X."""
    up = " | ".join(t.text.strip().upper() for t in texts(frame))
    return "DAILY REWARD" in up and len(re.findall(r"\bDAY \d+", up)) >= 3


def reward_card(frame: Frame) -> bool:
    """One gift out of a chest on the dark star background: a name and an amount, no price and no button."""
    if insta_reveal(frame) or money_reveal(frame):
        return True
    words = [t.text.strip().upper() for t in texts(frame)]
    return 0 < len(words) <= 3 and not any("$" in w for w in words) and danger(frame) is None and _dark_edges(frame)


def _dark_edges(frame: Frame) -> bool:
    a = np.asarray(frame.image.convert("RGB")).astype(int)
    return all(a[y0:y0 + 40, x0:x0 + 40].max() < 60 for y0 in (0, a.shape[0] - 40) for x0 in (0, a.shape[1] - 40))


def featured_choice(frame: Frame) -> tuple[float, float, float, float] | None:
    """The box holding the four tiles under 'CHOOSE FEATURED INSTA' on a filled Collection Event crate, else None.
    Choosing one says which monkey a free crate should favour; nothing is used or spent (Jack allowed it, 2026-12-25).
    The crate's own COLLECT button must be on screen too, so the same words anywhere else stay blocked."""
    ts = [(t, t.text.strip().upper()) for t in texts(frame)]
    label = next((t for t, up in ts if up.startswith("CHOOSE FEATURED INSTA")), None)
    if label is None or not any(up == "COLLECT" for _, up in ts) or not any(re.fullmatch(r"\d+/\d+", up) for _, up in ts):
        return None
    x, y = label.center
    return x - 95, y + 45, x + 95, y + 218


def free_retry(frame: Frame) -> tuple[float, float, float, float] | None:
    """The OK button of 'Retry Last Round?' after a defeat, else None. It loads the round before again and costs nothing (CHIMPS has no
    paid Continue at all; seen 2027-01-01). Its question ends in 'continue?', the word that guards the paid one, so every line of the
    popup must be there, and a number or a price anywhere inside it keeps it shut."""
    ts = [(t, t.text.strip().upper()) for t in texts(frame)]
    title = next((t for t, up in ts if up.startswith("RETRY LAST ROUND?")), None)
    ok = next((t for t, up in ts if re.fullmatch("[O\u041e0][K\u041a]", up)), None)  # also read with Cyrillic letters
    if title is None or ok is None or not any(re.fullmatch("CAN[CG]EL", up) for _, up in ts) or not any("LOAD THE PREVIOUS ROUND" in up for _, up in ts):
        return None
    inside = [up for t, up in ts if 345 <= t.center[0] <= 1095 and title.y0 <= t.center[1] <= ok.y1 + 20]
    if any(re.search(r"[\d$]|MONKEY MONEY|TROPH|CONTINUE FOR", up) for up in inside):
        return None
    x, y = ok.center
    return x - 95, y - 28, x + 95, y + 28


def join_tile(frame: Frame) -> tuple[float, float, float, float] | None:
    """The JOIN MATCH tile on the Play Social screen, else None. Joining needs a code that someone gave us, so it leads only to
    a private match; Quick Match, Contested Territory and the rest of that screen stay closed (AGENTS.md rule 4)."""
    ts = [(t, t.text.strip().upper()) for t in texts(frame)]
    label = next((t for t, up in ts if up == "JOIN MATCH"), None)
    if label is None or not any(up == "PLAY SOCIAL" for _, up in ts) or not any(up == "CREATE MATCH" for _, up in ts):
        return None
    x, y = label.center
    return x - 90, y - 145, x + 90, y + 8


def host_tiles(frame: Frame) -> list[tuple[float, float, float, float]]:
    """CREATE MATCH and the week's Co-op Challenge on the Play Social screen: hosting a private match for Jack, asked for by him
    on 2026-12-31. Each box ends before QUICK MATCH begins; public matches stay closed (AGENTS.md rule 4)."""
    ts = [(t.center, t.text.strip().upper()) for t in texts(frame)]
    ups = {up for _, up in ts}
    if {"CREATE MATCH", "JOIN MATCH", "RULES"} <= ups and any(u.endswith("DAILY CHALLENGE") for u in ups):  # the page behind the Co-op Challenge tile
        return [(28, 12, 102, 84)] + [(x - 85, y - 105, x + 90, y + 12) for (x, y), up in ts if up in ("CREATE MATCH", "JOIN MATCH")] \
            + [(x - 45, y - 95, x + 45, y + 15) for (x, y), up in ts if up == "RULES"]
    if join_tile(frame) is None:
        return []
    boxes = [(x - 85, y - 145, x + 90, y + 8) for (x, y), up in ts if up == "CREATE MATCH"]
    return boxes + [(x - 75, y - 70, x + 125, y + 12) for (x, y), up in ts if up == "CO-OP" and 300 < x < 480 and 460 < y < 540]


def perks_help(frame: Frame) -> bool:
    """The help page about perks. It says "unlock Perks as rewards", but its only button is OK, which closes it."""
    ts = [t.text.strip().lower() for t in texts(frame)]
    return any("used for the whole season" in t for t in ts) and any("enable up to 3 perks" in t for t in ts)


LOOKALIKES = str.maketrans("\u0410\u0412\u0415\u041a\u041c\u041d\u041e\u0420\u0421\u0422\u0425\u0423", "ABEKMHOPCTXY")


def plain(text: str) -> str:
    """Upper case, with Cyrillic letters that look like Latin ones turned into those: "OK" was read with a Cyrillic K."""
    return text.strip().upper().translate(LOOKALIKES)


def upgrade_tree(frame: Frame) -> bool:
    """The page of one tower's upgrades. "Unlock for 160 XP" there costs experience the tower has earned in games, no money
    (Jack, 2026-12-29). Any price in money on the page, and it is not trusted."""
    up = " ".join(plain(t.text) for t in texts(frame))
    if "INGAME COST" not in up or not re.search(r"XP:? ?[\d,]+", up) or "$" in up or "BUY" in up or "MONKEY MONEY" in up:
        return False
    button = " ".join(plain(t.text) for t in texts(frame) if 60 < t.center[0] < 360 and 575 < t.center[1] < 655)
    return "UNLOCK" not in button or bool(re.search(r"[\d,]+ ?XP", button))


NOTICES = ("SHARE CASH AND HERO XP", "CONTINUED BY ANOTHER PLAYER", "RESTARTED BY ANOTHER PLAYER", "PICK ANY HERO AND USE ONLY")  # the last: Monkey Teams


def notice(frame: Frame) -> tuple[float, float] | None:
    """The OK button of a co-op notice that lies over a running game (at the start, after a Continue or a Restart by the
    partner), else None. The shop beside it stays lit, so it passes for a live game; on 2026-12-29 one hid the partner's hero."""
    im = frame.image
    blue = [im.getpixel((x, y))[:3] for x, y in ((345, 400), (1090, 400), (345, 560), (1090, 560))]
    if not all(80 <= r <= 125 and 120 <= g <= 165 and 190 <= b <= 225 for r, g, b in blue):
        return None  # looked at first: reading the text takes long
    ts = texts(frame)
    up = " ".join(plain(t.text) for t in ts)
    ok = [t.center for t in ts if plain(t.text) in ("OK", "0K") and 600 < t.center[0] < 840]
    return ok[0] if ok and any(n in up for n in NOTICES) else None


def removal(frame: Frame) -> tuple[int, float, float] | None:
    """The question that comes up after a click on a map obstacle: its price in the game's own cash, and where its words stand.
    The red X is 92 left and 96 below them, the green tick 88 right and 96 below (Cornfield, all 13 plots, 2026-12-31)."""
    for t in texts(frame):
        # On Three Mines the question was missed three times live and read well off the saved picture, so the sign before the number may be anything.
        m = re.search(r"REMOVE\s*FOR\s*[^\d\s]?\s*(\d[\d,.O]*)", plain(t.text).upper())
        if m:
            return int(re.sub(r"\D", "", m[1].replace("O", "0"))), *t.center
    return None


SELECT = re.compile("SELE[CG]T(ED)?")  # read as SELEGT on Striker Jones's page (2027-01-02)


def hero_page(frame: Frame) -> bool:
    """The page where the hero is chosen: a price in the game's cash, the count of heroes and skins at the upper left, no XP.
    Until 2027-01-02 it passed for a running game, because "20/51" stood there and "every round" in Benjamin's first line.
    This is how BTD6 draws it; another game brings its own list of pages where a press can cost something (Jack)."""
    ts = [(t.center, plain(t.text)) for t in texts(frame)]
    return any("INGAME COST" in up or SELECT.fullmatch(up) for _, up in ts) and any(x < 420 and y < 110 and re.fullmatch(r"\d+ ?/ ?\d+", up) for (x, y), up in ts)


def hero_choice(frame: Frame, gx: float, gy: float) -> bool:
    """Whether a press on the hero page is free: the way back, a hero in the column on the left, or the button while it says
    SELECT. The skins on the right and the button under a skin show a price without a word for money, so all else is refused."""
    if 28 <= gx <= 102 and 12 <= gy <= 84 or 20 <= gx <= 405 and 105 <= gy <= 890:
        return True
    return any(SELECT.fullmatch(plain(t.text)) and abs(gx - t.center[0]) < 90 and abs(gy - t.center[1]) < 35 for t in texts(frame))


def season_goals(frame: Frame) -> bool:
    """The Goals page of a Social Season. Its "unlock by completing tier 1" lines are no shop; the way back is harmless."""
    up = " ".join(t.text.upper() for t in texts(frame))
    return "ADD TO YOUR TEAM TOTALS" in up and "GOALS PHASE" in up


def refused_at(frame: Frame, gx: float, gy: float) -> str | None:
    """Why a click at this spot is not allowed, or None."""
    if hero_page(frame):
        return forbidden_at(frame, gx, gy) or (None if hero_choice(frame, gx, gy) else "a skin or an unlock on the hero page")
    if 625 <= gx <= 812 and 715 <= gy <= 778 and perks_help(frame):
        return None
    if (28 <= gx <= 102 and 12 <= gy <= 84 or 180 <= gy <= 780 and (662 <= gx <= 712 or 1318 <= gx <= 1368)) and season_goals(frame):
        return None  # the way back, and the small info and fold-out buttons on the right edge of the two lists
    if (28 <= gx <= 102 and 12 <= gy <= 84 or 370 <= gx <= 1185 and 200 <= gy <= 700 or 80 <= gx <= 338 and 580 <= gy <= 645) and upgrade_tree(frame):
        return None
    ok = notice(frame)
    if ok and abs(gx - ok[0]) < 70 and abs(gy - ok[1]) < 30:
        return None  # the Monkey Teams notice names Monkey Money as a reward, not a price (2026-12-31)
    near = forbidden_at(frame, gx, gy)
    if near:
        return near
    tile = join_tile(frame)
    if tile is not None and (tile[0] <= gx <= tile[2] and tile[1] <= gy <= tile[3] or (28 <= gx <= 102 and 12 <= gy <= 84)):
        return None  # the tile itself, or the back arrow out of that screen
    if any(x0 <= gx <= x1 and y0 <= gy <= y1 for x0, y0, x1, y1 in host_tiles(frame)):
        return None
    return danger(frame)


def danger(frame: Frame) -> str | None:
    """A word on screen that marks a purchase, currency or competitive screen, else None."""
    if insta_reveal(frame) or money_reveal(frame) or daily_reward(frame):
        return None
    up = " ".join(t.text.upper() for t in texts(frame))
    ingame = screen(frame) == "ingame"
    for w in DANGER_WORDS:
        if ingame and w.strip() in INGAME_OK:
            continue
        if w.strip() == "MONKEY MONEY" and "GOLDEN BLOON" in up:
            continue  # the Golden Bloon popup names Monkey Money as a reward for popping it, not a cost
        if re.search(rf"\b{re.escape(w.strip())}\b", up):
            return w.strip()
    return None


def screen(frame: Frame) -> str:
    """A coarse name for the current screen from its text."""
    up = [t.text.strip().upper() for t in texts(frame)]
    joined = " ".join(up)
    if "START" in up and "VERSION" in joined:
        return "title"
    if "ARE YOU SURE" in joined:
        return "confirm"
    if "VICTORY" in joined or ("POP COUNT" in joined and "TOWERS PLACED" in joined) or "CONGRATULATIONS" in joined or (
        "REVIEW MAP" in joined and "FREEPLAY" in joined.replace(" ", "")
    ):
        return "victory"
    if "DEFEAT" in joined or "BLOONS LEAKED" in joined:
        return "defeat"
    if "PAUSE" in up or ("HOME" in up and "CONTINUE" in up and "RESTART" in up):
        return "paused"
    if hero_page(frame):
        return "heroes"
    if upgrades_button(frame) or (re.search(r"\b\d+\s*/\s*\d+\b", joined) and ("UPGRADES" in up or "ROUND" in joined)):
        return "ingame"
    if "PLAY" in up and "MONKEYS" in up and "HEROES" in up:
        return "home"
    if "EASY" in up and "MEDIUM" in up and "HARD" in up:
        return "difficulty"
    if "STANDARD" in up and any(m in joined for m in ("PRIMARY ONLY", "DEFLATION", "MILITARY ONLY", "APOPALYPSE", "MAGIC MONKEYS ONLY", "HALF CASH")):
        return "mode"
    if "BEGINNER" in up or "INTERMEDIATE" in up or "ADVANCED" in up or "EXPERT" in up:
        return "maps"
    if "LEVEL UP" in joined or "LEVEL-UP" in joined or re.fullmatch(r"\d+ MONKEY KNOWLEDGE POINTS?!?", joined):
        return "levelup"  # the account's level-up card and the free point after it; a click moves on
    return "other"


def upgrades_button(frame: Frame) -> bool:
    """The bright green UPGRADES button above the shop: present (undimmed) only in a live game.
    44% of its box is that green in game frames; overlays (pause, victory, defeat) dim it."""
    box = frame.rgb[50:92, 1262:1410].astype(int)
    green = (box[:, :, 1] > 170) & (box[:, :, 0] < 160) & (box[:, :, 2] < 120)
    return float(green.mean()) > 0.3


def red_x(frame: Frame) -> bool:
    """The red cancel X that shows while a tower is held for placement (top right of the map,
    where the settings gear usually is)."""
    a = frame.rgb[110:160, 1168:1222].astype(int)  # measured at (1194, 134) on 1440x900
    red = (a[:, :, 0] > 180) & (a[:, :, 1] < 90) & (a[:, :, 2] < 90)
    return int(red.sum()) > 400


def changed(a: Frame, b: Frame, box: tuple[int, int, int, int]) -> float:
    x0, y0, x1, y1 = box
    pa = a.rgb[y0:y1, x0:x1].astype(int)
    pb = b.rgb[y0:y1, x0:x1].astype(int)
    return float(np.abs(pa - pb).mean())


def _hires_box(frame: Frame, k: float, x0: int, y0: int, x1: int, y1: int) -> np.ndarray:
    """A box of the sharp frame as integers. Cropped before converting: turning the whole Retina frame
    into 64-bit integers to look at one button took longer than reading the HUD."""
    return np.asarray(frame.hires.crop((int(x0 * k), int(y0 * k), int(x1 * k), int(y1 * k)))).astype(int)


def speed(frame: Frame) -> str:
    """'fast' or 'normal' from the fast-forward button's glow (bottom right). Measured on the
    1440x900 layout: the green around the arrows has mean red 126 at normal speed, 156 fast."""
    k = frame.hires.width / frame.image.width
    c = _hires_box(frame, k, 1358, 791, 1420, 833)
    g = c[(c[:, :, 1] > 150) & (c[:, :, 0] < 235)]
    if len(g) < 50:
        return "unknown"
    return "fast" if g[:, 0].mean() > 141 else "normal"


def forbidden_at(frame: Frame, gx: float, gy: float) -> str | None:
    """A never-click label at or just below/around (gx, gy), else None. Buttons often sit under
    their label (the hero's 'UNLOCK LEVEL 4' text sits about 50 pt above its price button), so
    each label's box is grown 40 pt sideways and 90 up and down (the defeat screen's paid
    'Continue?' has its Monkey Money price above it)."""
    scr = screen(frame)
    tiles = featured_choice(frame)
    chosen = tiles is not None and tiles[0] <= gx <= tiles[2] and tiles[1] <= gy <= tiles[3]
    again = free_retry(frame)
    retry = again is not None and again[0] <= gx <= again[2] and again[1] <= gy <= again[3]
    for t in texts(frame):
        up = t.text.upper()
        if retry and up.strip() == "WOULD YOU LIKE TO CONTINUE?":
            continue
        if chosen and up.strip().startswith("CHOOSE FEATURED INSTA"):
            continue
        if any(w in up for w in NEVER_CLICK) or (scr == "defeat" and "CONTINUE" in up):
            if t.x0 - 40 <= gx <= t.x1 + 40 and t.y0 - 90 <= gy <= t.y1 + 90:
                return t.text
    return None


def play_state(frame: Frame) -> str:
    """'idle' (between rounds: one play triangle), 'normal' or 'fast' (a round is running:
    two arrows, glowing when fast), or 'unknown'."""
    k = frame.hires.width / frame.image.width
    c = _hires_box(frame, k, 1360, 795, 1418, 830)
    white = (c[:, :, 0] > 225) & (c[:, :, 1] > 225) & (c[:, :, 2] > 225)
    cols = white.sum(0) > 3 * k
    runs, prev = 0, False
    for v in cols:
        if v and not prev:
            runs += 1
        prev = bool(v)
    if runs == 1:
        return "idle"
    if runs == 2:
        return speed(frame)
    return "unknown"

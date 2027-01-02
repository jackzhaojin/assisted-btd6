"""The words Claude gets: standing instructions once, then a short note with every look."""

from __future__ import annotations

import json
import re
from datetime import date
from pathlib import Path

from ..control.actions import TOWERS
from ..memory import Memory
from ..memory.semantic import slug
from . import loading
from .loading import Loaded
from .orders import grammar
from .roles import SOLO, Role, fit

WAIT = ("Your partner decides what this game needs. Until they show you an emoji or tell you something, nothing may be spent: no tower, no hero, no upgrade, no sending. "
        "Look at the map, write a plan, `say ready` once, and wait.")
LESSONS = 70  # general, map and tower lessons, the most confirmed first and then the newest

RULES = """\
You are playing Bloons TD 6 live, through an engine that sees the screen and moves the mouse for you. This is one
conversation that lasts the whole game. Every few seconds you get a look: numbers read from the screen, the towers and
where they stand, what your last orders did, and often a picture. You answer with orders.

Reply with order lines only, most urgent first, at most five. No other words: every line is carried out the moment you
finish writing it, and anything that is not an order is wasted time.

{grammar}

How it works
- X Y are pixels on the 1440x900 picture. The map is x 10 to 1220, y 42 to 860; the shop is on the right.
- You choose the tower and the place, for its reach over the track. The engine finds the legal spot nearest to it and tucks
  the tower against what is there, within about 40 px of where you point. Towers pack best when each one touches two things,
  so among spots with equal reach, point at the one beside a tower you already have. Two small or medium towers touch when
  their centres are about 55 px apart sideways or 47 px apart up and down (add 20 for a Super, Mortar or Village).
  Towers that must stay in a buffer's circle: point next to the buffer.
- Ranges: 1 unit of range is about 4.2 px sideways and 3.6 px up or down (the camera is tilted), so a range of 40 reaches
  about 165 px left and right and 145 px up and down from the tower.
- A peek shows in red the ground the tower in your hand could not see from there, so use it where tall things may block sight.
- When Jack says something in a look, he is watching: do it, unless it breaks a rule here or would lose the game.
- Name towers as the list names them (druid1, hero). Never level up the hero with cash; heroes level by themselves.
- A tower goes past tier 2 on one path only, takes a second path to tier 2, and leaves the third at 0.
- Between rounds you have time: read the threats ahead, spend the cash well, then start. During a round answer at once;
  a purchase that stops a leak now beats a better one later.
- If an order failed, read why before repeating it.

Jack's rules
- Never spend account currency: no Powers, Insta Monkeys, Monkey Money or Continues. The engine blocks them too.
- Keep the game on fast unless you need time. Use abilities; put safe ones on auto.
- Unspent cash is wasted: spend it, or have a named thing you are saving for in your plan.
"""


def threats(rounds_json: Path) -> dict[int, str]:
    """round number -> what it brings, from the round data."""
    if not rounds_json.exists():
        return {}
    out = {}
    for r in json.loads(rounds_json.read_text()).get("rounds", []):
        text = r.get("contents", "")
        if r.get("danger") and r.get("notable"):
            text += f" [{r['notable'].split('. ')[0].rstrip('.')}]"
        out[int(r["round"])] = text
    return out


# Written by games of our own, so a contest can leave it out; the rest is what guides say and every player gets. The map notes are in
# here because most of them tell how we won there.
LEARNED = ("map", "builds", "own builds", "solo builds", "past games", "economy#What our games showed", "lessons")
ROUNDS = {"standard": "rounds.json", "abr": "rounds-abr.json", "chimps": "rounds.json"}  # mode -> the file with its rounds
# Where no build of this difficulty won yet: whose build comes nearest, by rounds and prices. Its first line says what it was.
NEAR = {"hard chimps": ("impoppable", "hard"), "impoppable": ("hard", "hard abr", "medium", "easy"), "hard abr": ("hard", "impoppable", "medium", "easy"),
        "hard": ("impoppable", "hard abr", "medium", "easy"), "medium": ("hard", "easy"), "easy": ("medium", "hard")}
HERO_PLAN = ("IN THIS GAME THE HERO IS THE PLAN. Put your cash into his levels with the order `level N`; the rule against levelling him with cash does not hold here. "
             "He also earns levels by himself each round, which makes the next one cheaper, so buy when a level changes something or a hard round is near.")


def _map_notes(memory: Memory, map_name: str) -> str:
    path = memory.semantic.dir / "maps.md"
    if not path.exists():
        return ""
    parts = re.split(r"^## ", path.read_text(), flags=re.M)
    want = slug(map_name)
    return "\n".join("## " + p.strip() for p in parts[1:] if slug(p.splitlines()[0]).startswith(want))


def load(memory: Memory, root: Path, map_name: str, difficulty: str, role: Role = SOLO, mode: str = "standard", top: int = 5, learned: bool = True) -> Loaded:
    """The system prompt, and the list of what went into it: the rules and orders, then what memory/loading.md names for this kind of game."""
    page = loading.rules(root)
    true = loading.facts(page, difficulty, mode, role, top)
    why = lambda when: loading.unmet(when, true, page.words)
    role = fit(role, true)
    out = Loaded()

    def lessons() -> str:
        found = memory.semantic.lessons.relevant(slug(map_name), None, set(TOWERS) | {"hero"}, limit=LESSONS, scopes=role.lessons, holds=lambda l: not why(l.when))
        out.lessons = [l.id for l in found]
        return "LESSONS FROM EARLIER GAMES (after the game you will be asked which of them held)\n" + "\n".join(f"- {l.id} {l.text}" for l in found) if found else ""

    def builds(of: str | None) -> str:
        won = memory.builds.text(map_name, difficulty, role=of)
        for near in NEAR.get(difficulty, ()):  # an Impoppable game on Cubism did not see its two Hard wins there (2027-01-01)
            won = won or memory.builds.text(map_name, near, limit=1, role=of)
        return "BUILDS THAT WON HERE (your memory of those games, not orders: check that the bloons run the same way, use what fits, " \
            "fix what leaked, and where the map notes or a lesson say a spot was bad, they win over the build)\n" + won if won else ""

    def past() -> str:
        games = memory.episodic.recollection(map_name, limit=3, coop=role.coop)
        return "PAST GAMES HERE (picture coordinates; the same map can route bloons differently)\n" + games if games else ""

    own = {"map": lambda: _map_notes(memory, map_name), "builds": lambda: builds(None), "solo builds": lambda: builds(None),
           "own builds": lambda: builds(role.name), "past games": past, "lessons": lessons}
    blocks = [
        RULES.format(grammar=grammar(role.orders)),
        f"THIS GAME: {map_name}, {difficulty}, played on {date.today()}.",
        f"YOUR ROLE: {role.name}, {role.about}\n{role.job}" if role.coop else role.job,
        f"THE HIGHEST TIER IN THIS GAME IS {top}. The engine refuses every upgrade above it; x-{top}-x means no fourth or fifth tier on any path. Builds and lessons that name higher tiers do not apply." if top < 5 else "",
        HERO_PLAN if "level" in role.orders else "",
    ]
    for row in page.rows:
        if missing := why(row.when):
            out.left.append((row.shelf, row.what, missing))
            continue
        if not learned and row.what in LEARNED:
            out.left.append((row.shelf, row.what, "what play has taught, switched off"))
            continue
        text = own[row.what]() if row.what in own else loading.fetch(root, row.what)
        if text:
            blocks.append(text)
            out.read.append((row.shelf, row.what, len(text.split())))
        else:
            out.left.append((row.shelf, row.what, "nothing known yet"))
    out.text = "\n\n".join(filter(None, blocks))
    return out


def standing(memory: Memory, root: Path, map_name: str, difficulty: str, role: Role = SOLO, mode: str = "standard", top: int = 5) -> str:
    return load(memory, root, map_name, difficulty, role, mode, top).text


def session(memory: Memory, root: Path) -> str:
    """What Claude reads at the menus, outside a game: the skills for it, and the lessons about menus, goals and events."""
    page = loading.rules(root)
    menus = [l for l in memory.semantic.lessons.items if l.scope.startswith("ui") and not l.retired]
    return "\n\n".join([*(loading.fetch(root, r.what) for r in page.session), "LESSONS ABOUT MENUS, GOALS AND EVENTS\n" + "\n".join(f"- {l.id} {l.text}" for l in menus)])


def look_text(*, phase: str, round_no: int, cash: int | None, lives: int | None, board: str, results: list[str], news: list[str], ahead: dict[int, str], plan: str, auto: tuple[int, ...],
              rounds: int | None, unclear: list[str] = (), said: str = "", ground: str = "") -> str:
    """One look, as text. Short, because it is sent dozens of times."""
    where = f"Next is round {round_no} of {rounds or '?'}" if phase == "between rounds" else f"Round {round_no} of {rounds or '?'}"
    head = f"{phase.upper()}. {where}, cash {'unread' if cash is None else f'${cash:,}'}, lives {'unread' if lives is None else lives}."
    out = [head]
    if said:
        out.append("Jack, watching, says: " + said)
    if news:
        out.append("New: " + " ".join(news))
    if results:
        out.append("Your orders: " + " | ".join(results))
    if unclear:
        out.append("Not understood: " + " | ".join(unclear))
    out.append("Towers:\n" + board)
    if ground:
        out.append(ground)
    if ahead:
        out.append("Coming: " + "; ".join(f"R{n} {t}" for n, t in ahead.items()))
    if auto:
        out.append("On auto: abilities " + ", ".join(map(str, auto)))
    if plan:
        out.append("Your plan: " + plan)
    return "\n".join(out)


REVIEW = """\
The game is over: {result} at round {round}, lives {lives}. {facts}
Now, for your memory, answer in plain words instead of orders. First three to six short lines: what worked, what nearly went wrong
and when, and what you would do differently here.
Then judge the lessons you were given, only those this game really put to the test, at most eight, each on its own line as
held L012 | what in this game showed it
wrong L044 | what in this game showed it
Then new lessons, only if this game showed something that none of the lessons above says; at most three, each on its own line as
lesson SCOPE | TEXT
where SCOPE is general, map:{slug}, or tower:NAME. After a game that went as expected there is usually nothing new: write none.
Judge a decision by what you knew then, not by how it turned out. No dashes other than a plain hyphen."""

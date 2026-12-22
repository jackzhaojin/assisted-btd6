"""The words Claude gets: standing instructions once, then a short note with every look."""

from __future__ import annotations

import json
import re
from pathlib import Path

from ..memory import Memory
from ..memory.semantic import slug
from .orders import GRAMMAR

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
- Sub and buccaneer stand only in water; ice stands on land or water; everything else is for land (a Mermonkey does both and
  reaches further in water). Point inside the pond, pool or sea for a water tower.
- Every monkey needs line of sight: buildings, walls and big logs block shots, and a tower in hand shows in red the ground it
  cannot see. On a map with tall things, peek first, above all for a sniper, whose reach is the whole map minus the red; high
  spots (a roof, a water tower, a stump) see the most. A few attacks go over walls; the tower knowledge below lists them.
- When Jack says something in a look, he is watching: do it, unless it breaks a rule here or would lose the game.
- Name towers as the list names them (druid1, hero). Never level up the hero with cash; heroes level by themselves.
- A tower goes past tier 2 on one path only, takes a second path to tier 2, and leaves the third at 0.
- Between rounds you have time: read the threats ahead, spend the cash well, then start. During a round answer at once;
  a purchase that stops a leak now beats a better one later.
- If an order failed, read why before repeating it.

Jack's rules
- Never spend account currency: no Powers, Insta Monkeys, Monkey Money or Continues. The engine blocks them too.
- The hero is Benjamin, and he is the first tower you place. The Dart that shows FREE in the shop comes right after him.
- Druid 1-3-0 is a good early buy; its first top upgrade pops lead.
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


def _map_notes(memory: Memory, map_name: str) -> str:
    path = memory.semantic.dir / "maps.md"
    if not path.exists():
        return ""
    parts = re.split(r"^## ", path.read_text(), flags=re.M)
    want = slug(map_name)
    return "\n".join("## " + p.strip() for p in parts[1:] if slug(p.splitlines()[0]).startswith(want))


def standing(memory: Memory, root: Path, map_name: str, difficulty: str, kinds: set[str] = frozenset()) -> str:
    """The system prompt: rules, tower knowledge (AGENTS.md rule 7), this map, lessons, past games."""
    sem = root / "semantic"
    core = (sem / "towers-core.md").read_text() if (sem / "towers-core.md").exists() else ""
    lessons = memory.semantic.lessons.relevant(slug(map_name), None, set(kinds) | {"druid", "sniper", "spike", "bomb", "dart"}, limit=30)
    past = memory.episodic.recollection(map_name, limit=3)
    return "\n\n".join(filter(None, [
        RULES.format(grammar=GRAMMAR),
        f"THIS GAME: {map_name}, {difficulty}.",
        _map_notes(memory, map_name),
        "PAST GAMES HERE (picture coordinates; the same map can route bloons differently)\n" + past,
        "LESSONS FROM EARLIER GAMES\n" + "\n".join(f"- {l.text}" for l in lessons),
        "TOWER KNOWLEDGE\n" + core,
    ]))


def look_text(*, phase: str, round_no: int, cash: int | None, lives: int | None, board: str, results: list[str], news: list[str], ahead: dict[int, str], plan: str, auto: tuple[int, ...],
              rounds: int | None, unclear: list[str] = (), said: str = "") -> str:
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
and when, and what you would do differently here. Then up to four lessons worth keeping for other games, each on its own line as
lesson SCOPE | TEXT
where SCOPE is general, map:{slug}, or tower:NAME. Only lessons this game showed. No dashes other than a plain hyphen."""

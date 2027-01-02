"""Set a live game up: memory, instructions, engine, conversation, records; and tidy up afterwards."""

from __future__ import annotations

import dataclasses
import json
import re
import signal
import threading
import time
from pathlib import Path

from ..config import Settings
from ..paths import LIVE, MEMORY
from ..memory import Episode, Memory
from ..memory.semantic import slug
from . import brief, loading, roles
from .board import Board, Prices
from assisted_gaming import minds
from assisted_gaming.bench.record import provenance
from assisted_gaming.minds import Done, Line
from assisted_gaming.pause import pause
from .player import Outcome, Player
from .frost import FREEZING
from .ride import MOVING, Riders
from .orders import ALIASES, PLACEABLE
from .signs import Signs


STATE = LIVE / "state.json"
SAY = LIVE / "say.txt"  # what `btd6 tell` leaves for the player


def tell(text: str) -> None:
    """Say something to the player while it plays; it hears it with its next look."""
    LIVE.mkdir(parents=True, exist_ok=True)
    with open(SAY, "a") as f:
        f.write(text.strip() + "\n")


def heard() -> str | None:
    try:
        text = SAY.read_text()
        SAY.unlink()
    except FileNotFoundError:
        return None
    return " ".join(text.split()) or None


class Diary:
    """Everything that happened, one JSON line each, plus the pictures Claude was sent. Kept out of git;
    the episode gets the rounds and the story."""

    def __init__(self, folder: Path, episode: Episode | None, show: bool = True):
        folder.mkdir(parents=True, exist_ok=True)
        self.dir, self.episode, self.show = folder, episode, show
        self.t0 = time.time()
        self.file = open(folder / "log.jsonl", "a", buffering=1)
        self.after = lambda: None  # called after every order and round; saves the state

    def __call__(self, kind: str, data: dict) -> None:
        t = round(time.time() - self.t0, 2)
        self.file.write(json.dumps({"t": t, "kind": kind, **data}, default=str) + "\n")
        if self.episode is not None and kind == "round":
            self.episode.log_round(data)
        if kind in ("order", "round"):
            self.after()
        if self.show:
            line = {"line": lambda d: f"  > {d['text']}  ({d['after']} s)", "order": lambda d: f"    {d['status']}: {d['note']} [{d['took']} s]",
                    "round": lambda d: f"== round {d['round']} over, lives {d['lives']}, lost {d['lost']}, cash {d['cash']}",
                    "look": lambda d: f"[{t:7.1f}] look {d['ask']} {d['why']}{' +picture' if d['picture'] else ''}", "cut": lambda d: f"    cut off after {d['waited']} s",
                    "over": lambda d: f"== {d['result']} at round {d['round']}, lives {d['lives']}", "unclear": lambda d: f"    not an order: {d['line'][:80]}",
                    "loaded": lambda d: f"read {d['words']:,} words, {len(d['lessons'])} lessons; left out: " + "; ".join(f"{w} ({why})" for _, w, why in d["left"]),
                    "forced_start": lambda d: "    engine started the round", "renewed": lambda d: f"    fresh conversation: {d['why']}",
                    "coach": lambda d: f"    Jack says: {d['text']}",
                    "blockade": lambda d: f"!! {d['why']}"}.get(kind)
            if line:
                print(line(data), flush=True)

    def picture(self, name: str, image) -> None:
        if image is not None:
            image.convert("RGB").save(self.dir / f"{name}.jpg", quality=80)


def _leaks(history: list[dict]) -> str:
    """The whole game's leaks: by the end the conversation has been renewed and no longer holds the early rounds."""
    lives = ", ".join(f"R{h['round']} -{h['lost']}" for h in history if h["lost"]) or "none"
    bonus = ", ".join(f"R{h['round']} -{h['shield_lost']}" for h in history if h.get("shield_lost")) or "none seen"
    return f"Lives lost in the whole game: {lives}. Bonus lives lost to leaks: {bonus}."


def _review(mind, out: Outcome, player: Player, memory: Memory, episode: Episode, map_name: str, version: str | None) -> str:
    """Ask the player what it learned, in its own words, and keep the lessons."""
    # The game can end while Claude is still answering the last look. Let that go first.
    end = time.monotonic() + 15
    mind.interrupt()
    while mind.busy and time.monotonic() < end:
        mind.poll()
        time.sleep(0.05)
    leaks = _leaks(player.history)
    asked = mind.ask(brief.REVIEW.format(result=out.result, round=out.round, lives=out.lives, slug=slug(map_name),
                                 facts=f"{leaks} Towers at the end:\n{player.board.text()}\nOrders {player.stats['orders']}, failed {player.stats['failed']}."))
    lines, end = [], time.monotonic() + 60
    while time.monotonic() < end:
        for e in mind.poll():
            if e.ask != asked:
                continue  # the tail of the answer that was cut off
            if isinstance(e, Line):
                lines.append(e.text)
            elif isinstance(e, Done):
                end = 0
        time.sleep(0.05)
    story, told = [], set(re.findall(r"^- (L\d+) ", getattr(mind, "system", ""), re.M))
    for l in lines:
        j = re.match(r"(held|wrong)\s+(L\d+)\s*\|\s*(.+)", l, re.I)
        if j:
            _judge(memory, j[2].upper(), j[1].lower() == "held", j[3], episode, player.role, told)
            continue
        m = re.match(r"lesson\s+([\w:-]+)\s*\|\s*(.+)", l, re.I)
        if m:
            text = m[2].replace("\u2014", "-").replace("\u2013", "-").strip()
            memory.semantic.lessons.add(text, _scope(m[1].lower(), player.role), "fact", evidence=f"live player, episode {episode.id}", game=episode.id, version=version)
        else:
            story.append(l.replace("\u2014", "-").replace("\u2013", "-"))
    return "\n".join(story)


def _judge(memory: Memory, lesson: str, held: bool, why: str, episode: Episode, role: roles.Role, told: set[str]) -> None:
    """Note on a lesson whether this game bore it out. Only lessons the player was given count, and a co-op game says
    nothing about solo ones. Until 2026-12-25 the live player wrote four lessons a game and never looked at one again."""
    known = memory.semantic.lessons.get(lesson)
    if known is None or (told and lesson not in told) or (role.coop and not known.scope.startswith("coop")):
        return
    memory.semantic.lessons.judge(lesson, held, f"{why.replace(chr(0x2014), '-').replace(chr(0x2013), '-').strip()} ({episode.id})")


def _scope(scope: str, role: roles.Role) -> str:
    """What a co-op game teaches is kept apart: half the income and a partner's towers would mislead a solo player."""
    if not role.coop:
        return scope
    return f"coop:{scope.partition(':')[2]}" if scope.startswith("map:") else "coop"


def unnamed(image):
    """The partners' account names in the open co-op panel are painted over: these pictures go into a public repo. With three or four
    players every partner has a row, 152 px apart; a lower row is only painted where the panel is (2027-01-01)."""
    if not hasattr(image, "save"):
        return image
    out = image.convert("RGB").copy()
    w, h = out.size
    colour = lambda y: out.getpixel((round(1210 * w / 1440), round(y * h / 900)))
    panel = colour(180)
    for row in range(3):
        top = 163 + 152 * row
        if row and max(abs(a - b) for a, b in zip(colour(top + 17), panel)) > 30:
            break
        out.paste(panel, tuple(round(v) for v in (985 * w / 1440, top * h / 900, 1200 * w / 1440, (top + 33) * h / 900)))
    return out


def unnamed_card(image):
    """The end card with the account's name painted over; it stands above the medal's ribbon. Seen 2027-01-02, before it was published."""
    if not hasattr(image, "save"):
        return image
    out = image.convert("RGB").copy()
    w, h = out.size
    out.paste((60, 60, 60), tuple(round(v) for v in (600 * w / 1440, 322 * h / 900, 850 * w / 1440, 357 * h / 900)))
    return out


def _keepsakes(memory: Memory, episode: Episode, out: Outcome, player: Player, map_name: str, difficulty: str, version: str | None) -> None:
    """The board and the end screen, kept with the episode; and after a win, the build for next time."""
    if player.role.coop:
        player.board_view, player.end_view = unnamed(player.board_view), None  # the end screen shows the name in large letters
    elif out.result == "victory":
        player.end_view = unnamed_card(player.end_view)
    for view, caption in ((player.board_view, "The board before the last round"), (player.end_view, out.result.capitalize())):
        if hasattr(view, "save"):
            episode.moment(view, caption, out.round)
    if out.result == "victory":
        memory.builds.save(map_name=map_name, difficulty=difficulty, day=episode.id[:10], lives=out.lives, moves=player.moves, history=player.history,
                           board="\n".join(t.name + f" ({t.x:.0f},{t.y:.0f})" + ("" if t.kind == "hero" else " " + t.code) for t in player.board.towers),
                           episode=episode.id, version=version, picture=player.board_view, role=player.role.name if player.role.coop else None)


def team(only: str | None) -> tuple[str, ...]:
    """The towers of a Monkey Teams game, as typed: "bomb ice mortar". A wrong name stops everything before the game starts."""
    names = [ALIASES.get(w, w) for w in (only or "").lower().replace(",", " ").split()]
    wrong = [n for n in names if n not in PLACEABLE]
    if wrong:
        raise ValueError(f"unknown tower in --only: {', '.join(wrong)}")
    return tuple(names)


def run_live(s: Settings, *, map_name: str, difficulty: str, who: str = "opus", learned: str = "live", opens=None, watch_only: bool = False, resume: bool = False,
             stop_after: int | None = None, hands=None, mind=None, memory_root: Path | None = None, show: bool = True, role: str = "solo", told: str | None = None, only: str | None = None, mode: str = "standard", top: int = 5, levels: bool = False, give_to: str | None = None) -> Outcome:
    """`who` is the mind that plays (config/minds.toml). `learned` says what it knows from earlier play and whether it may add to
    it: `live` reads and writes the memory, `frozen` reads it and writes nothing, `off` has only the knowledge every player gets."""
    root = memory_root or MEMORY
    memory = Memory.open(root)
    part = roles.load(root, role)
    if levels:
        part = dataclasses.replace(part, orders=(*part.orders, "level"))
    label = difficulty if mode == "standard" else f"{difficulty} {mode}"  # what the records call it; prices go by the difficulty alone
    given = brief.load(memory, root, map_name, label, part, mode, top, learned=learned != "off")  # stops here when something it should read is missing
    system = given.text
    true = loading.facts(loading.rules(root), label, mode, part, top)
    part = roles.fit(part, true)
    if hands is None:
        from .hands import EngineHands

        hands = EngineHands()
        hands.give_to = give_to
    moving = slug(map_name) in MOVING
    first_sight = hands.sight()  # before any record is made: is there a game, and is the screen ours?
    if first_sight.screen != "ingame":
        raise SystemExit(f"No game is on screen (it shows '{first_sight.screen}'). Start one, then run this again.")
    saved = json.loads(STATE.read_text()) if resume and STATE.exists() else None
    same = saved and saved.get("episode") and (memory.episodic.dir / saved["episode"] / "game.json").exists()
    episode = None if watch_only or learned != "live" else Episode(memory.episodic.dir / saved["episode"]) if same else Episode.start(memory.episodic.dir, map_name, label, f"live co-op {part.name}" if part.coop else "live")
    stamp = time.strftime("%Y%m%d-%H%M%S")
    diary = Diary(LIVE / f"{stamp}-{slug(map_name)}{'-watch' if watch_only else ''}", episode, show)
    (diary.dir / "system.md").write_text(system)
    if not resume:
        heard()  # words left over from an earlier game are not meant for this one. What is meant for it comes as `told`
    mind = mind or (opens(system) if opens else minds.open_mind(who, system))  # `opens`: a contest brings its own way to start the mind
    about = mind.about() if hasattr(mind, "about") else {"harness": "?", "model": who}
    if episode is not None and not same:
        episode.know(played_by=about, game_version=s.game.version, **provenance(root))
    own = root / "accounts" / loading.ACCOUNT / "prices.json" if "knowledge" in true else None
    board = Board(Prices(root / "semantic" / "towers.json", "hard" if mode == "chimps" else difficulty, own, top))
    player = Player(hands, mind, board, ahead=brief.threats(root / "semantic" / brief.ROUNDS[mode]), log=diary, on_look=diary.picture,
                    watch_only=watch_only, stop_after=stop_after, coach=heard, sleep=pause, ride=Riders() if moving else None, role=part, freezing=slug(map_name) in FREEZING, signs=Signs() if part.coop else None, waits=part.coop, only=team(only))
    if saved:
        player.restore(json.dumps(saved))
        if not watch_only:
            player.recount()
    if told:  # what the partner has already said for this game; `btd6 tell` before the start was thrown away (2026-12-29)
        diary("coach", {"text": told})
        player.said, player.waits = " ".join(told.split()), False
    if player.waits:
        player.news.append(brief.WAIT)

    def keep() -> None:
        if not watch_only:
            STATE.parent.mkdir(parents=True, exist_ok=True)
            STATE.write_text(json.dumps(json.loads(player.state()) | {"episode": episode.id if episode else None}))

    diary.after = keep
    if not resume:
        keep()  # else a restart before the first order picks up the game before this one (2026-12-29)
    diary("start", {"map": map_name, "difficulty": difficulty, "mode": mode, "player": about, "learned": learned, **provenance(root), "role": part.name, "watch": watch_only, "resume": resume})
    diary("loaded", {"words": len(system.split()), "read": given.read, "left": given.left, "lessons": given.lessons})
    # A plain `kill` ends it as cleanly as Ctrl-C. (Ctrl-C itself never reaches a job started with `&`.)
    if threading.current_thread() is threading.main_thread():
        signal.signal(signal.SIGTERM, lambda *_: signal.raise_signal(signal.SIGINT))
        signal.signal(signal.SIGINT, signal.default_int_handler)
    try:
        try:
            out = player.run()
        except KeyboardInterrupt:
            out = player._over("stopped")
        first = sorted(out.stats.get("first") or [0])
        out.stats["first"] = {"n": len(first), "median": first[len(first) // 2], "p90": first[int(0.9 * (len(first) - 1))], "max": first[-1]}
        out.stats["list_price_usd"] = round(getattr(mind, "cost", 0.0), 2)
        about = mind.about() if hasattr(mind, "about") else about  # now it is known which model answered
        if episode is not None:
            episode.know(played_by=about)
            episode.finish(out.result, out.round)  # the result is kept whatever happens to the review
            if out.result in ("victory", "defeat"):
                _keepsakes(memory, episode, out, player, map_name, label, s.game.version or None)
                try:
                    story = _review(mind, out, player, memory, episode, map_name, s.game.version or None)
                    episode.finish(out.result, out.round, story or None)
                except Exception as e:
                    diary("review_failed", {"why": f"{type(e).__name__}: {e}"})
            episode.journal(f"{out.result} at round {out.round}, lives {out.lives}. Played by {about.get("model")} ({about.get("harness")}, effort {about.get("effort")}; the server says {about.get("answering") or "nothing about who answered"}).\n\nTowers at the end:\n{board.text()}\n\nStats: {json.dumps(out.stats, default=str)}")
            out.stats["episode"] = episode.id
        diary("finished", {"result": out.result, "player": about, "stats": out.stats})
        return out
    finally:
        mind.close()

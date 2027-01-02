"""The live loop: look, notice what changed, ask Claude, carry out each order the moment it arrives.

It never waits for an answer. While Claude thinks, it keeps looking; while an order is being carried
out, the next lines queue up. If something goes wrong during a slow answer, the answer is cut off and
the question asked again with the news in it.
"""

from __future__ import annotations

import json
import time
from collections import deque
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any

from ..control.actions import Result
from ..control.snug import UNITS, ground_distance, unit_from_contact
from . import brief, frost
from .board import Board, allowed
from assisted_gaming.minds import Done, Line, Mind
from .orders import Order, Unclear, parse
from .roles import SOLO, Role

RUNNING = ("normal", "fast")


def thin_ones(read: int, known: int) -> int:
    """The life count `read`, with a thin 1 that was read as a 7 put right. It stood for more lives than there were, and the next
    good reading was "Lost 60 lives" (113 as 173, 181 as 187 on Scrapyard, 2027-01-02; 121 as 721 before). Lives come back a few at a
    time, so of all ways to read the 7s the smallest count that is not below the known one is the true one."""
    ways = {""}
    for d in str(read):
        ways = {w + c for w in ways for c in ((d, "1") if d == "7" else (d,))}
    return min((int(w) for w in ways if int(w) >= known), default=read)


@dataclass
class Pace:
    busy: float = 4.0  # seconds between looks in a round when there is cash to use
    calm: float = 9.0  # and when there is not
    spare_cash: int = 200  # less than this buys nothing worth a question
    auto: float = 1.25  # seconds between presses of the abilities on auto; copies of a monkey share a key, one press fires one. At 6 s five Bombs made 85 abilities in a Hard game, at 2.5 s 272 (2026-12-31); 1.25 s serves about five Tacks 0-4-0 on one key at fast forward
    collect: float = 1.0  # seconds between two moves of the mouse over farms; bananas rot after about 15, at fast forward probably after 5
    partner: float = 12.0  # seconds between questions while a partner takes their time before a round
    pour: float = 1.5  # seconds between two bursts on the send button
    payday: float = 8.0  # after a round ends or starts, cash may still be that round's income
    lump: int = 600  # so much at once in the middle of a round is a gift, not pops
    cut_after: float = 1.2  # an answer slower than this is cut off by bad news
    stall: float = 25.0  # an answer slower than this is cut off anyway
    renew_context: int = 150_000  # tokens after which a fresh conversation is started, between rounds
    idle_asks: int = 4  # questions between two rounds before the round is started regardless
    lost: float = 0.6  # seconds between two sights that must agree before the game counts as over


@dataclass
class Outcome:
    result: str  # victory, defeat, stopped, stuck
    round: int | None
    lives: int | None
    stats: dict[str, Any] = field(default_factory=dict)


SPENDS = ("place", "up", "level", "sell", "clear", "send", "share", "pour")  # what a co-op player may not do before the partner has said what they want


class Player:
    def __init__(self, hands, mind: Mind, board: Board, *, ahead: dict[int, str] | None = None, pace: Pace | None = None,
                 log: Callable[[str, dict], None] | None = None, on_look: Callable[[str, Any], None] | None = None,
                 watch_only: bool = False, rounds: int | None = None, stop_after: int | None = None,
                 coach: Callable[[], str | None] | None = None, ride=None, role: Role = SOLO, freezing: bool = False, signs=None, waits: bool = False, only: tuple[str, ...] = (),
                 clock: Callable[[], float] = time.monotonic, sleep: Callable[[float], None] = time.sleep):
        self.hands, self.mind, self.board = hands, mind, board
        self.ahead, self.pace = ahead or {}, pace or Pace()
        self.log = log or (lambda kind, data: None)
        self.on_look = on_look or (lambda name, image: None)
        self.coach = coach or (lambda: None)  # what a person watching has just said, if anything
        self.signs = signs  # finds the partner's emojis on the map
        self.ride = ride  # keeps the board true on a map whose ground moves
        self.role = role
        self.freezing = freezing  # the map puts towers to sleep on a schedule (Glacial Trail)
        self.farms: tuple[str, ...] = ()  # farms the mouse rests on, by name
        self.litter: tuple[tuple[float, float], ...] = ()  # other places where bananas fall
        self._farm_at, self._farm_step = -1e9, 0
        self._resting: tuple[float, float] | None = None  # where the mouse lies still
        self._idle_since = -1e9
        self.share: int | None = None  # after every round, pass on what is above this
        self.pouring: int | None = None  # the same all the time, also during rounds
        self._poured_at, self._seen_cash = -1e9, None
        self._pay = (None, -1e9)  # the round and phase last seen, and since when
        self._shared = 0  # the last round after which that was done
        self.held = False  # the person asked for a pause
        self.only = frozenset(only) | {"hero"} if only else frozenset()  # Monkey Teams: no other tower may ever be placed (2026-12-31)
        self.waits = waits  # nothing is spent before the partner's first word or emoji (Jack, 2026-12-29)
        self._catch_up = False  # just restarted: the game may be many rounds further on
        self._far: tuple[int, int] = (0, 0)  # such a round number, and how often in a row it was seen
        self._lives_seen = self._lives_low = 0
        self._still: int | None = None  # own cash between rounds, when nothing of ours is moving it
        self._more: int | None = None  # a higher reading, to be seen twice
        self.said = ""
        self.peeked: Any = None  # the picture of a held tower, for the next look
        self.watch_only, self.rounds, self.stop_after = watch_only, rounds, stop_after
        self.clock, self.sleep = clock, sleep
        self.plan, self.auto, self.wake = "", (), None
        self.todo: deque[str] = deque()
        self.results: list[str] = []
        self._unbought = ""  # an order of this answer that should have bought something and did not
        self.news: list[str] = []
        self.unclear: list[str] = []
        self.urgent = False
        self.round: int | None = None
        self.lives: int | None = None
        self.cash: int | None = None
        self.history: list[dict] = []  # one entry per finished round
        self.moves: list[dict] = []  # every tower placed, upgraded or sold, with the round it was for
        self.shield: int | None = None  # bonus lives, read once a round; they fall before the lives do
        self._shield_round: int | None = None  # the round whose start it was read at
        self._view: Any = None  # the picture of the last sight
        self.board_view: Any = None  # the last picture between rounds: the whole build, no bloons in front
        self.end_view: Any = None  # the picture the game ended on
        self._phase = ""  # idle or running, as last seen
        self._maybe_lives: int | None = None
        self._round_start_lives: int | None = None
        self._playing: int | None = None  # the round number seen while it ran
        self._read_round: int | None = None  # the number last read off the screen, and how often in a row
        self._again = 0
        self._ask_id = 0
        self._spoke = False
        self._said_start = False
        self._asked_at = -1e9
        self._auto_at = -1e9
        self._idle_asks = 0
        self._new_phase = True  # the next look opens a phase: send a picture
        self._errors = 0
        self._off_since: float | None = None
        self.stats = {"looks": 0, "pictures": 0, "orders": 0, "failed": 0, "cut": 0, "forced_starts": 0, "renewed": 0, "first": [], "placed": []}

    # -- noticing -------------------------------------------------------------

    def _notice(self, s) -> None:
        h = s.hud
        phase = "idle" if s.play == "idle" else "running" if s.play in RUNNING else self._phase
        # A number is believed only a little ahead of the last one; OCR can turn 6 into 60.
        if h.rounds:
            self.rounds = h.rounds
        self._again = self._again + 1 if h.round is not None and h.round == self._read_round else 1 if h.round is not None else self._again
        self._read_round = h.round if h.round is not None else self._read_round
        if h.round is not None and (self.round is None or self.round <= h.round <= self.round + 1 or h.round <= self.round + 3 and h.round > self.round and self._again >= 2):
            self.round, self._catch_up = h.round, False
        elif h.round is not None and h.round < self.round and self._again >= 8 and self.round - h.round <= 4:
            self._count_back(h.round)
        elif h.round is not None and self._catch_up and self.round < h.round <= (self.rounds or 100):
            # After a pause of six rounds the count stood still at 68 until round 100 (Infernal, 2026-12-29).
            self._far = (h.round, self._far[1] + 1 if self._far[0] == h.round else 1)
            if self._far[1] >= 3:
                self.round, self._catch_up = h.round, False
        if h.cash is not None:
            self.cash = h.cash
        if h.lives is not None:
            self._lives(h.lives)
        if phase != self._phase:
            if self._phase == "running" and self._playing is not None:
                self._close_round(self._playing)
            self._phase, self._new_phase, self._idle_asks = phase, True, 0
            self._idle_since = self.clock()
            if phase == "running":
                self._round_start_lives = self.lives
        if phase == "running" and self.round != self._playing:
            if self._playing is not None and (self.round or 0) > self._playing:
                self._close_round(self._playing)  # Auto Start rolled into the next round without a pause
            self._playing = self.round
            self._round_start_lives = self.lives

    def _count_back(self, n: int) -> None:
        """One misread 58 for 56 put the count two ahead, and a smaller number was never believed again: victory "at round 83" of 80
        (Logs, 2027-01-01). Seen eight times in a row, the number on the screen is right, and what the count made up goes."""
        self.log("recount", {"was": self.round, "is": n})
        self.round = n
        if self._playing is not None:
            self._playing = n
        done = n - 1 if self._phase == "running" else n  # between rounds the screen still shows the one that is over
        while self.history and self.history[-1]["round"] > done:
            last = self.history.pop()
            if not self.history or self.history[-1]["round"] < done:
                self.history.append({**last, "round": done})
                break
        self.news.append(f"The round number was misread: this is round {n}.")

    @property
    def next_round(self) -> int:
        """The round that `start` would start, or the one running now."""
        if self._phase == "running":
            return self.round or 1
        return self.history[-1]["round"] + 1 if self.history else (self.round or 1)

    @property
    def started(self) -> int:
        """The number of the last round that was started; 0 before round 1."""
        return (self.round or 1) if self._phase == "running" else self.history[-1]["round"] if self.history else 0

    def _lives(self, now: int) -> None:
        """A drop counts once two sights agree, so one misread digit is not a disaster."""
        if self.lives is not None and now >= 1000 and abs(now % 1000 - self.lives) <= 10:
            now %= 1000  # an edge of the heart read as a digit in front: 2129 for 129 (Moon Landing, 2026-12-31)
        if self.lives is not None and now > self.lives:
            now = thin_ones(now, self.lives)
        if self.lives is not None and now > self.lives + (10 if self.lives <= 10 else 50):
            # 200 read once as 1200 became "Lost 1000 lives" a moment later, and a lone 1 is read as 50 now and then (2026-12-25)
            self._lives_seen = self._lives_seen + 1 if self._maybe_lives == now else 1
            self._maybe_lives = now
            if self._lives_seen < (6 if self.lives <= 10 else 2):
                return
        if self.lives is None or now >= self.lives:
            self.lives, self._maybe_lives, self._lives_low = now, None, 0
            return
        if now < self.lives / 2 and self.shield and self._read_shield() == self.shield:
            return  # the blue bonus lives go first; while they are whole, no life was lost and the number is misread
        self._lives_low = self._lives_low + 1 if now < self.lives / 2 else 0
        if 0 < self._lives_low < 6:
            return  # 200 read twice as 1 was "Lost 199 lives" and an alarm in rounds 16 and 17 of Cornfield (2026-12-31); a true crash stays low
        if self._maybe_lives is None or now > self._maybe_lives:
            self._maybe_lives = now
            return
        lost = self.lives - now
        self.lives, self._maybe_lives = now, None
        self.news.append(f"Lost {lost} lives.")
        if self._phase == "running" and lost >= max(3, 0.03 * (now + lost)):
            self.urgent = True

    def _close_round(self, n: int) -> None:
        if self.history and self.history[-1]["round"] >= n:
            return
        start = self._round_start_lives if self._round_start_lives is not None else self.lives
        rec = {"round": n, "lives": self.lives, "cash": self.cash, "lost": max(0, (start or 0) - (self.lives or 0)), "towers": len(self.board.towers)}
        self._look_at_shield(rec)
        self.history.append(rec)
        self._round_start_lives = self.lives
        self.news.append(f"Round {n} is over" + (f", {rec['lost']} lives lost in it." if rec["lost"] else ", no lives lost."))
        self._still = self._more = None
        self.log("round", rec)
        if self.ride is not None:
            self.log("ride", {"step": self.ride.step, "on": {n: v[0] for n, v in self.ride.on.items()}})

    def _read_shield(self) -> int | None:
        read = getattr(self.hands, "shield", None)
        return read(self._view) if read and self._view is not None else None

    def _shield_at_start(self) -> None:
        """It fills up again between rounds, so a small leak would hide behind the refill without a look at the start."""
        if self._phase == "running" and self._shield_round != self.started and self._view is not None:
            self._shield_round = self.started
            self.shield = max((n for n in (self.shield, self._read_shield()) if n is not None), default=None)

    def _look_at_shield(self, rec: dict) -> None:
        """Bonus lives take the first leaks, so a round can leak without a life lost. Say so."""
        now = self._read_shield()
        if now is None:
            return
        if self.shield is not None and now < self.shield:
            rec["shield_lost"] = self.shield - now
            self.news.append(f"The bonus shield fell from {self.shield} to {now} in round {rec['round']}: bloons got through, though no life may be lost yet.")
        self.shield = now

    def _gift(self) -> None:
        """Between rounds nothing pays, so cash that rises by itself came from the partner."""
        if self._phase != "idle" or self.cash is None or self.clock() - self._idle_since < 1.5:  # the last income is still landing
            self._still = self._more = None
        elif self._still is None or self.cash < self._still:
            # The first readings after a round still hold its last income.
            self._still = self.cash if self._more == self.cash else None
            self._more = self.cash
        elif self.cash > self._still:
            if self._more == self.cash:
                self.news.append(f"Your partner sent you ${self.cash - self._still:,}.")
                self.log("gift", {"amount": self.cash - self._still})
                self._still = self.cash
                self._idle_asks = 0  # money to use is worth a question at once
            self._more = self.cash

    # -- asking ---------------------------------------------------------------

    def _coming(self) -> dict[int, str]:
        first = self.next_round if self._phase == "idle" else self.next_round + 1
        span = 3 if self._phase == "idle" else 1
        near = {n: self.ahead[n] for n in range(first, first + span) if n in self.ahead}
        if self._phase == "idle":
            last = self.rounds or 100
            near.update({n: t for n, t in self.ahead.items() if first + span <= n <= min(first + 12, last) and "[" in t})
        return near

    def _why(self) -> str | None:
        """The reason to ask now, or None."""
        since = self.clock() - self._asked_at
        if self._phase == "idle":
            if self.role.leads:
                return "between rounds"
            # The partner starts the round, whenever they like. Ask when there is something new, else now and then.
            fresh = self._new_phase or self.said or self.peeked is not None or self.results or self.news or self.unclear
            if fresh and self._idle_asks < self.pace.idle_asks:
                return "between rounds" if since >= 1.0 else None
            return "between rounds" if since >= self.pace.partner else None
        if self._phase != "running":
            return None
        if self.urgent:
            return "leaking"
        if (self._new_phase or self.said or self.peeked is not None) and since >= 1.0:
            return "round running"
        if self.wake is not None and self.cash is not None and self.cash >= self.wake:
            self.wake = None
            self.news.append("Your cash target is reached.")
            return "round running"
        if self.wake is not None:
            return "round running" if since >= self.pace.calm else None
        rich = (self.cash or 0) >= self.pace.spare_cash
        return "round running" if since >= (self.pace.busy if rich or self.results else self.pace.calm) else None

    def _ask(self, s, why: str) -> None:
        if why == "between rounds":
            if self.role.leads and self._idle_asks >= self.pace.idle_asks:
                self._force_start()
                return
            self._idle_asks += 1
            if self.role.leads and self._idle_asks > 1:
                self.news.append("The round has not started; write start when you are ready.")
            if self._idle_asks == 1 and self.mind.turns and self.mind.context > self.pace.renew_context:
                self._renew("the conversation was getting long")
            if self._idle_asks == 1:
                self._look_at_hero()
        picture = s.image is not None and (self._new_phase or self.urgent or any("placed" in r or "Refused" in r for r in self.results) or self.stats["looks"] % 3 == 0)
        text = brief.look_text(phase=why, round_no=self.next_round, cash=self.cash, lives=self.lives, board=self.board.text(), results=self.results, news=self.news, ahead=self._coming(),
                               plan=self.plan, auto=self.auto, rounds=self.rounds, unclear=self.unclear, said=self.said,
                               ground=self.ride.ahead(self.started) if self.ride is not None and self._phase == "idle"
                               else frost.ahead(self.board.towers, self.next_round, last=self.rounds) if self.freezing and self.board.towers else "")
        image = s.image
        if self.peeked is not None:
            image, self.peeked, picture = self.peeked, None, True
        self._ask_id = self.mind.ask(text, image if picture else None)
        self.stats["looks"] += 1
        self.stats["pictures"] += bool(picture)
        self.log("look", {"ask": self._ask_id, "why": why, "picture": bool(picture), "text": text})
        if picture:
            self.on_look(f"{self._ask_id:04d}-r{self.round or 0:03d}-{why.replace(' ', '-')}", image)
        self.results, self.news, self.unclear, self.said, self._unbought = [], [], [], "", ""
        self.urgent = self._new_phase = self._spoke = self._said_start = False
        self._asked_at = self.clock()

    def _force_start(self) -> None:
        """Claude has been asked several times and has not started the round. Waiting longer wins nothing."""
        r = self.hands.start() if not self.watch_only else Result("verified", "watch only")
        self.stats["forced_starts"] += 1
        self.log("forced_start", {"note": r.note})
        self.news.append("The engine started the round because no start came.")
        self._idle_asks = 0
        self.sleep(0.5)

    def _handover(self, why: str) -> str:
        lost = [f"R{h['round']} lost {h['lost']}" for h in self.history if h["lost"]]
        return (f"This is a fresh conversation in the middle of the game ({why}). You are the same player. So far: {len(self.history)} rounds played, "
                f"lives {self.lives}. {'Leaks: ' + ', '.join(lost) + '.' if lost else 'No lives lost.'} "
                f"{'Your plan was: ' + self.plan if self.plan else 'You had no written plan.'}")

    def _renew(self, why: str) -> None:
        self.mind.renew(self._handover(why))
        self.todo.clear()
        self.stats["renewed"] += 1
        self.log("renewed", {"why": why})

    # -- hearing --------------------------------------------------------------

    def _hear(self) -> None:
        for e in self.mind.poll():
            if isinstance(e, Line):
                if e.ask == self._ask_id:
                    self._spoke = True
                    self.todo.append(e.text)
                    self.log("line", {"ask": e.ask, "text": e.text, "after": round(e.after, 2)})
            elif isinstance(e, Done):
                if e.first is not None:
                    self.stats["first"].append(round(e.first, 2))
                self.log("done", {"ask": e.ask, "seconds": round(e.seconds, 2), "first": e.first and round(e.first, 2), "cut": e.interrupted, "error": e.error, "tokens": e.tokens, "cost": round(e.cost, 4)})
                if e.error:
                    self._errors += 1
                    if self._errors >= 4:
                        raise RuntimeError(f"Claude could not answer {self._errors} times in a row: {e.error}")
                    self.sleep(1.5 * self._errors)
                    self._renew("the last one failed")
                    self._asked_at = -1e9
                elif not e.interrupted:
                    self._errors = 0

    # -- doing ----------------------------------------------------------------

    def _do(self, line: str) -> None:
        try:
            o = parse(line, self.role.orders)
        except Unclear as u:
            self.unclear.append(str(u))
            self.stats["failed"] += 1
            self.log("unclear", {"line": line, "why": str(u)})
            return
        if o is None:
            return
        if self.waits and o.verb in SPENDS:
            self.results.append(f"{o.raw}: not carried out. Your partner has not said yet what they want; spend nothing before that.")
            self.log("order", {"line": o.raw, "status": "refused", "note": "waiting for the partner's word", "took": 0.0, "evidence": {}})
            return
        if self._unbought and o.verb in ("pour", "send", "share") and o.n:
            # Twice (2026-12-29 and 2026-12-31) the whole wallet went to the partner in the breath after the hero had not been placed.
            self.results.append(f"{o.raw}: not carried out, because '{self._unbought}' just before it did not work. Your money is still here: buy that first, or order this again.")
            self.log("order", {"line": o.raw, "status": "refused", "note": f"'{self._unbought}' had failed", "took": 0.0, "evidence": {}})
            return
        self.stats["orders"] += 1
        t0 = self.clock()
        if self.pouring is not None and o.verb in ("place", "peek", "up", "level", "sell") and not self.watch_only:
            self.hands.shut_panel()  # it covers a corner of the map
        if self.watch_only and o.verb not in ("plan", "wait", "wake", "auto"):
            r = Result("verified", "watch only, not carried out")
        else:
            r = getattr(self, f"_{o.verb}")(o)
        if r is None:
            return
        self.stats["failed"] += not r.ok
        if o.verb not in ("plan", "wait", "wake", "auto", "ability"):
            self._resting = None  # the mouse was needed elsewhere
        if o.verb in ("place", "up"):
            self._unbought = "" if r.ok else o.raw
        if o.verb in ("place", "up", "level", "sell", "clear", "send"):
            self._still = self._more = None  # our own doing moves the cash; learn it afresh
        self.log("order", {"line": o.raw, "status": r.status, "note": r.note, "took": round(self.clock() - t0, 2), "evidence": r.evidence})
        if o.verb not in ("start", "auto") or not r.ok:
            self.results.append(f"{o.raw}: {r.note}")
        if r.status == "blocked" and r.evidence.get("code") in ("covered", "stopped", "moved", "no_game", "locked"):
            raise Blockade(r.note)

    def _plan(self, o: Order) -> None:
        self.plan = o.text

    def _wait(self, o: Order) -> None:
        return None

    def _wake(self, o: Order) -> None:
        self.wake = o.n

    def _auto(self, o: Order) -> Result:
        self.auto = o.keys
        self._auto_at = -1e9
        return Result("verified", f"abilities on auto: {', '.join(map(str, o.keys)) or 'none'}")

    def _collect(self, o: Order) -> Result:
        """Keep the mouse on farms that drop bananas. The player says which; the loop only keeps the mouse moving."""
        names = [w for w in o.text.split() if w[0].isalpha()]
        xy = [float(w) for w in o.text.split() if not w[0].isalpha()]
        farms = [self.board.get(n) for n in names]
        missing = [n for n, t in zip(names, farms) if t is None]
        if missing:
            return Result("failed", f"no tower called {', '.join(missing)}")
        paid = [t.name for t in farms if t.tiers[2] >= 3 or t.tiers[1] >= 3]
        self.farms = tuple(t.name for t in farms if t.name not in paid)
        self.litter = tuple(zip(xy[::2], xy[1::2]))
        self._farm_at, self._farm_step, self._resting = -1e9, 0, None
        where = [*self.farms, *(f"({x:.0f},{y:.0f})" for x, y in self.litter)]
        note = f"the mouse sweeps {', '.join(where)}" if where else "the mouse is free"
        return Result("verified", note + (f"; {', '.join(paid)} drops no bananas (Marketplace or Bank)" if paid else ""))

    def _tend(self) -> None:
        """One small move of the mouse over the farms, the way a person collects. Bananas fly in from about 200 px, so one stop
        per farm is enough; with four stops each the other farms' bananas would rot meanwhile."""
        if not (self.farms or self.litter) or self.watch_only or self.clock() - self._farm_at < self.pace.collect:
            return
        farms = [t for t in map(self.board.get, self.farms) if t]
        spots = [(t.x, t.y) for t in farms]
        # Trees that burst throw their bananas wider than a farm does.
        spots += [(x + dx, y + dy) for x, y in self.litter for dx, dy in ((-60, 0), (0, -45), (60, 0), (0, 45), (0, 0))]
        if spots:
            x, y = spots[self._farm_step % len(spots)]
            if len(spots) == 1 and self._resting == (x, y) and self._farm_step % 10:
                self._farm_step, self._farm_at = self._farm_step + 1, self.clock()
                return  # one farm: the mouse stays where it is (Jack, 2027-01-01: on a PC it need not move)
            r = self.hands.rest(x, y)
            self._farm_step += 1
            self._resting = (x, y) if r.ok else None
            if not r.ok:
                self.log("collect_failed", {"note": r.note})
        self._farm_at = self.clock()

    def _send(self, o: Order) -> Result:
        if self.cash is not None and self.cash <= o.keep:
            return Result("failed", f"you have ${self.cash:,}, not more than the ${o.keep:,} to keep")
        r = self.hands.send(o.n, o.keep)
        self.stats["sent"] = self.stats.get("sent", 0) + int(r.evidence.get("sent") or 0)
        return r

    def _say(self, o: Order) -> Result:
        return self.hands.say(o.text)

    def _share(self, o: Order) -> Result:
        self.share = o.keep if o.n else None
        return Result("verified", f"after every round what is above ${o.keep:,} goes to your partner" if o.n else "sharing is off")

    def _pour(self, o: Order) -> Result:
        self.pouring, self.share = (o.keep, None) if o.n else (None, self.share)
        if not o.n and not self.watch_only:
            self.hands.shut_panel()
        return Result("verified", f"everything above ${o.keep:,} goes to your partner as it comes in" if o.n else "pouring is off")

    def _keep_pouring(self) -> None:
        """Carry out the standing order to pour. Cash that arrives between rounds after the round's own income, or a big lump
        during one, is the partner's: then it stops, because they want it used here."""
        if self.pouring is None or self.watch_only or self.cash is None:
            return
        before, self._seen_cash = self._seen_cash, self.cash
        if self._pay[0] != (self.round, self._phase):
            self._pay = ((self.round, self._phase), self.clock())
        # Right after a burst the cash still reads as before for a moment: that was once taken for a gift, and pouring stopped (2026-12-25).
        settled = self.clock() - self._pay[1] > self.pace.payday and self.clock() - self._poured_at > 3 * self.pace.pour
        if settled and before is not None and self.cash - before >= (50 if self._phase == "idle" else self.pace.lump):
            self.pouring = None
            self.news.append(f"Your partner seems to have sent you cash; you have ${self.cash:,}. Pouring has stopped, so that you can use it.")
            self.log("gift", {"cash": self.cash, "before": before})
            self._idle_asks, self.urgent = 0, True
            self.hands.shut_panel()
            return
        if self.cash - self.pouring < (50 if self._phase == "running" else 1) or self.clock() - self._poured_at < self.pace.pour:
            return
        r = self.hands.pour(self.pouring)
        self._poured_at = self.clock()
        self.stats["poured"] = self.stats.get("poured", 0) + int(r.evidence.get("cash") or 0) * r.ok
        self.log("pour", {"note": r.note, "cash": self.cash} | ({"given": r.evidence["given"]} if "given" in r.evidence else {}))
        self._seen_cash = min(self.cash, self.pouring + 100) if r.ok else self.cash

    def _pass_on(self) -> None:
        """Carry out the standing order to share, once after each round, when its income has landed."""
        done = self.history[-1]["round"] if self.history else 0
        if (self.share is None or self._phase != "idle" or self._shared == done or self.watch_only or self.cash is None
                or self.clock() - self._idle_since < 1.5):
            return
        self._shared = done
        times, left = 0, float(self.cash)
        while left * 0.8 >= self.share and times < 12 and left >= 100:
            times, left = times + 1, left * 0.8
        if times:
            self._do(f"send {times} keep {self.share}")

    def _peek(self, o: Order) -> Result:
        r, image = self.hands.peek(o.tower, o.x, o.y)
        if image is None:
            return r
        self.peeked = image
        self._idle_asks = max(0, self._idle_asks - 1)  # looking around first is not stalling
        return Result(r.status, f"{r.note}. The picture with this look shows it in hand: red marks what it cannot see", r.evidence)

    def _place(self, o: Order) -> Result:
        price = self.board.prices.base(o.tower) if self.board.prices else None
        # Dart Monkeys can be free (Monkey Knowledge) and first towers discounted, so only a price that
        # is clearly out of reach is refused here; the game has the last word.
        if price and o.tower != "dart" and self.cash is not None and self.cash < 0.4 * price:
            return Result("failed", f"not enough cash: about ${price:,}, you have ${self.cash:,}")
        if self.only and o.tower not in self.only:
            return Result("refused", f"Refused. This game allows only the hero and {', '.join(sorted(self.only - {'hero'}))}; any other tower spoils the team for good")
        if o.tower == "hero" and self.board.get("hero"):
            return Result("failed", "the hero is already placed")
        r = self.hands.place(o.tower, o.x, o.y, self.board.discs(), self.board.unit)
        at = r.evidence.get("placed") or [o.x, o.y]
        if r.status == "unknown" and self.hands.tower_at(*at):
            r = Result("verified", f"Placed {o.tower}.", r.evidence)
        if not r.ok:
            return Result(r.status, ("Refused. " if r.status == "refused" else "") + r.note, r.evidence)
        # The first round it stands there from the start. Glacial Trail counts its freeze from that (measured 2026-12-25).
        t = self.board.add(o.tower, at[0], at[1], self.next_round + (self._phase == "running"))
        self._learn_size(t, r.evidence)
        self.moves.append({"round": self.next_round, "did": "place", "tower": t.name, "x": t.x, "y": t.y})
        self.stats["placed"].append({"name": t.name, "asked": [o.x, o.y], "at": at, "contacts": r.evidence.get("contacts"), "probes": r.evidence.get("probes")})
        snug = {2: ", touching two things", 1: ", touching one thing"}.get(r.evidence.get("contacts") or 0, "")
        return Result("verified", f"placed as {t.name} at ({at[0]:.0f},{at[1]:.0f}){snug}", r.evidence)

    def _learn_size(self, t, ev: dict) -> None:
        """Two towers seen touching give the real size of a footprint unit in pixels."""
        for x, y in ev.get("touching") or []:
            other = next((o for o in self.board.towers if o is not t and round(o.x) == x and round(o.y) == y), None)
            if other and t.kind in UNITS and other.kind in UNITS:
                d = ground_distance(t.x, t.y, other.x, other.y)
                u = unit_from_contact(UNITS[t.kind], UNITS[other.kind], d)
                if u:
                    self.board.unit += 0.5 * (u - self.board.unit)
                    self.log("size", {"unit": round(self.board.unit, 3), "seen": round(u, 3), "pair": [t.name, other.name]})

    def _up(self, o: Order) -> Result:
        t = self.board.get(o.tower)
        if t is None:
            return Result("failed", f"no tower called {o.tower}; the list has {', '.join(x.name for x in self.board.towers) or 'none'}")
        if t.kind == "hero":
            return Result("refused", "Refused. The hero levels by itself")
        want = list(t.tiers)
        want[o.path - 1] += 1
        top = self.board.prices.top if self.board.prices else 5
        if want[o.path - 1] > top:
            return Result("refused", f"Refused. {t.name} is {t.code}, and this game allows nothing above tier {top}")
        if not allowed(want, top):
            return Result("failed", f"path {o.path} is closed on {t.name} at {t.code}")
        nxt = (self.board.prices.next(t) if self.board.prices else {}).get(o.path)
        if nxt and self.cash is not None and self.cash < 0.7 * nxt[1]:
            return Result("failed", f"not enough cash: {nxt[0]} is about ${nxt[1]:,}, you have ${self.cash:,}")
        r = self.hands.upgrade(t.x, t.y, o.path, min(o.n, top - t.tiers[o.path - 1]), **({"top": top} if top < 5 else {}))
        if r.evidence.get("tiers"):
            t.tiers = [int(v) for v in r.evidence["tiers"].split("-")]
        if r.ok:
            self.moves.append({"round": self.next_round, "did": "up", "tower": t.name, "tiers": t.code})
        return Result(r.status, f"{t.name} is now {t.code}" if r.ok else r.note, r.evidence)

    def _level(self, o: Order) -> Result:
        t = self.board.get("hero")
        if t is None:
            return Result("failed", "there is no hero on the map yet")
        if t.next_price and t.read == self.next_round and self.cash is not None and self.cash < 0.9 * t.next_price:
            return Result("failed", f"not enough cash: level {t.level + 1} costs about ${t.next_price:,}, you have ${self.cash:,}")
        r = self.hands.level(t.x, t.y, o.n)
        if r.evidence.get("level"):
            t.level, t.next_price, t.read = int(r.evidence["level"]), int(r.evidence.get("next") or 0), self.next_round
        if r.evidence.get("prices"):
            self.moves.append({"round": self.next_round, "did": "level", "tower": "hero", "tiers": f"level {t.level}"})
        return Result(r.status, r.note, r.evidence)

    def _look_at_hero(self) -> None:
        """His true level and the price of the next one, every few rounds. Level 8 at $15,080, read in round 53, stood in the list up to round 98,
        where he was level 14 and the next level cost $773; the order for it would have been refused (CHIMPS on Logs, 2027-01-01)."""
        t = self.board.get("hero") if "level" in self.role.orders and not self.watch_only else None
        if t is None or t.read and self.next_round - t.read < 3:
            return
        r = self.hands.level(t.x, t.y, 0)  # opens his panel, reads it and closes it again
        t.read = self.next_round
        if r.evidence.get("level"):
            t.level, t.next_price = int(r.evidence["level"]), int(r.evidence.get("next") or 0)

    def _sell(self, o: Order) -> Result:
        t = self.board.get(o.tower)
        if t is None:
            return Result("failed", f"no tower called {o.tower}")
        r = self.hands.sell(t.x, t.y)
        gone = r.ok or (r.status == "unknown" and self.hands.tower_at(t.x, t.y) is None)
        if gone:
            self.board.remove(t.name)
            self.moves.append({"round": self.next_round, "did": "sell", "tower": t.name})
            return Result("verified", f"sold {t.name}", r.evidence)
        return r

    def _aim(self, o: Order) -> Result:
        t = self.board.get(o.tower)
        if t is None:
            return Result("failed", f"no tower called {o.tower}; the list has {', '.join(x.name for x in self.board.towers) or 'none'}")
        return self.hands.aim(t.x, t.y, o.x, o.y)

    def _clear(self, o: Order) -> Result:
        r = self.hands.clear(o.x, o.y)
        self.stats["cleared"] = self.stats.get("cleared", 0) + r.ok
        if r.ok:
            self.moves.append({"round": self.next_round, "did": "clear", "tower": f"obstacle at ({o.x:.0f},{o.y:.0f})"})
        return r

    def _ability(self, o: Order) -> Result:
        return self.hands.ability(o.keys[0])

    def _speed(self, o: Order) -> Result:
        return self.hands.speed(o.text)

    def _start(self, o: Order) -> Result:
        self._said_start = True
        if self._phase == "running":
            return Result("verified", "already running")
        r = self.hands.start()
        if r.ok:
            self._phase, self._new_phase, self._idle_asks = "running", True, 0
            self._playing = self.round = self.next_round_after_start()
            self._round_start_lives = self.lives
            self._asked_at = self.clock()  # give the round a moment before the first look into it
        return r

    def next_round_after_start(self) -> int:
        return self.history[-1]["round"] + 1 if self.history else (self.round or 1)

    def _fire_auto(self) -> None:
        if self.auto and self._phase == "running" and not self.watch_only and self.clock() - self._auto_at >= self.pace.auto:
            for n in self.auto:
                r = self.hands.ability(n)
                if not r.ok:
                    self.results.append(f"ability {n}: {r.note}")
            self._auto_at = self.clock()

    # -- the loop -------------------------------------------------------------

    def step(self) -> Outcome | None:
        s = self.hands.sight()
        if s.screen != "ingame":
            return self._away(s)
        self._off_since = None
        self._view = s.image
        self._notice(s)
        self._shield_at_start()
        if self.role.coop:
            self._gift()
        if self.signs is not None:
            at = self.signs.see(s.image, self.clock())
            if at:
                self.log("emoji", {"at": at})
                self.news.append(f"Your partner just showed you an emoji: the bubble above the red P1 sign near ({at[0]}, {at[1]}) in this picture. Read it, "
                                 "note in your plan what it said, and answer it: do what it asks if it asks something, else one emoji back.")
                self.peeked = s.image  # with the next look, even when that comes after the bubble is gone
                self._told()
        if self.ride is not None and s.image is not None:
            self.ride.see(s.image, self.board.towers, self.started)
        if self._phase == "idle" and not (self.rounds and self.next_round > self.rounds):
            self.board_view = s.image  # after the last round the victory banner already lies over it (Cornfield, 2026-12-31)
        if self.stop_after and self.history and self.history[-1]["round"] >= self.stop_after and self._phase == "idle":
            return self._over("stopped")
        self._hear()
        said = self.coach()
        if said:
            self.log("coach", {"text": said})
            word = said.strip(" .!").lower()
            if word in ("hold", "go"):
                self.held = word == "hold"
                self.news.append("Your partner asked you to hold; you may go on now." if word == "go" else "")
                self.news = [n for n in self.news if n]
            else:
                self.said = f"{self.said} {said}".strip()
                self._told()
        if self.held:  # hands off until the person says go: nothing is asked, bought, fired or moved
            self.todo.clear()
            self.sleep(0.2)
            return None
        if self.todo:
            self._do(self.todo.popleft())
            return None
        if self.mind.busy:
            slow = self.mind.waited
            if (self.urgent and slow > self.pace.cut_after and not self._spoke) or slow > self.pace.stall:
                self.stats["cut"] += 1
                self.log("cut", {"waited": round(slow, 2), "urgent": self.urgent})
                self.mind.interrupt()
                self._asked_at = -1e9
                if slow > self.pace.stall + 10:
                    self._renew("the last one stopped answering")
        else:
            why = self._why()
            if why:
                self._ask(s, why)
        self._fire_auto()
        self._keep_pouring()
        self._pass_on()
        self._tend()
        self.sleep(0.05)
        return None

    def _told(self) -> None:
        """The partner has spoken, so money may be spent. What was planned before that is dropped: it did not know."""
        if self.waits:
            self.waits, self._idle_asks, self._asked_at, self._ask_id = False, 0, -1e9, -1
            self.todo.clear()
            if self.mind.busy:
                self.mind.interrupt()

    def _away(self, s) -> Outcome | None:
        """Not the live game. The end screens finish; anything else is given time, then reported."""
        now = self.clock()
        if self._off_since is None:
            self._off_since = now
        gone = now - self._off_since
        if s.screen in ("levelup", "reward", "notice", "upgrades") and not self.watch_only:
            note = self.hands.dismiss().note
            self.log("level_up", {"note": note})
            if s.screen == "upgrades":
                self.news.append("The upgrade you ordered is still locked on this account (it needs experience first), and the game opened its upgrades page. Order another one.")
            self.sleep(1.5)
            return None
        if s.screen in ("victory", "defeat") and gone >= self.pace.lost:
            if self._phase == "running" and self._playing:
                self._close_round(self._playing)
            self.end_view = s.image
            return self._over(s.screen)
        if gone > 45:
            self.on_look("stuck", s.image)
            return self._over("stuck")
        self.sleep(0.3)
        return None

    def _over(self, result: str) -> Outcome:
        self.log("over", {"result": result, "round": self.round, "lives": self.lives})
        return Outcome(result, self.round, self.lives, dict(self.stats))

    def run(self) -> Outcome:
        while True:
            try:
                out = self.step()
            except Blockade as b:
                self.log("blockade", {"why": str(b)})
                self.stats["blocked"] = str(b)
                return self._over("stopped")
            if out is not None:
                return out

    # -- keeping and picking up a game -----------------------------------------

    def state(self) -> str:
        return json.dumps({"towers": [vars(t) for t in self.board.towers], "count": self.board._count, "unit": self.board.unit, "plan": self.plan,
                           "farms": list(self.farms), "litter": [list(p) for p in self.litter], "share": self.share, "pouring": self.pouring, "role": self.role.name, "auto": list(self.auto), "waits": self.waits, "only": sorted(self.only), "round": self.round, "lives": self.lives, "history": self.history, "moves": self.moves})

    def restore(self, text: str) -> None:
        from .board import Tower

        d = json.loads(text)
        self.board.towers = [Tower(**t) for t in d["towers"]]
        self.board._count, self.board.unit = d["count"], d["unit"]
        self.plan, self.auto, self.history = d["plan"], tuple(d["auto"]), d["history"]
        self.round, self.lives, self.moves = d["round"], d["lives"], d.get("moves", [])
        self.farms, self.share = tuple(d.get("farms", [])), d.get("share")
        self.litter = tuple(tuple(p) for p in d.get("litter", []))
        self.pouring = d.get("pouring")
        self.waits = d.get("waits", False)
        self.only = self.only or frozenset(d.get("only", []))
        self._catch_up = True
        self.news.append(self._handover("the player was restarted"))

    def recount(self) -> list[str]:
        """After picking a game up: take off the list every tower that is not on the map. The game's own save can be a
        round older than ours, so the last tower bought may be gone (Infernal, 2026-12-25)."""
        gone = [t.name for t in self.board.towers if self.hands.tower_at(t.x, t.y) is None]
        for name in gone:
            self.board.remove(name)
            self.moves = [m for m in self.moves if m["tower"] != name]
        if gone:
            self.news.append(f"Not on the map any more, taken off the list: {', '.join(gone)}.")
            self.log("recount", {"gone": gone})
        return gone


class Blockade(RuntimeError):
    """The engine withheld input for a reason that will not pass by itself."""

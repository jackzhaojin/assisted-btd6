"""The loop for a game that waits while a player thinks: show it, hear the orders, carry them out, show what came of it.

The same for every mind: the same words and picture, the same number of looks, the same time for an answer, and an order that
cannot be carried out costs nothing but the chance to do better with it."""

from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Any, Protocol

from ..bench.record import Outcome, Run, Void
from ..engines import Blocked
from ..minds import Done, Line, Mind


@dataclass
class Look:
    text: str
    picture: Any = None


class NotAnOrder(ValueError):
    """A line the game cannot use, and why. The player hears it with the next look."""


class TurnOver(str):
    """What came of an order after which the player has to look again; the rest of the answer is not read."""


class TurnGame(Protocol):
    rules: str  # the instructions: what the game is, the orders, how it is scored

    def look(self) -> Look: ...
    def do(self, line: str) -> str: ...  # carry one line out and say what came of it (a TurnOver ends the turn); raises NotAnOrder
    @property
    def over(self) -> bool: ...
    def outcome(self) -> Outcome: ...


@dataclass(frozen=True)
class Budget:
    looks: int = 60
    orders: int = 12  # carried out of one answer; the rest is not read
    seconds: float = 90.0  # for one answer; what was said until then counts
    context: int = 150_000  # tokens after which a fresh conversation goes on with a short handover
    failures: int = 3  # answers in a row the harness could not give


def _hear(mind: Mind, seconds: float) -> tuple[list[str], Done]:
    lines: list[str] = []
    cut = None
    while True:
        for e in mind.poll():
            if isinstance(e, Line):
                lines.append(e.text)
            elif isinstance(e, Done):
                return lines, e
        if cut is None and mind.waited > seconds:
            mind.interrupt()
            cut = time.monotonic()
        elif cut is not None and time.monotonic() - cut > 15:
            raise Void("the mind neither answered nor stopped")
        time.sleep(0.005)


def play(game: TurnGame, mind: Mind, run: Run, budget: Budget = Budget()) -> Outcome:
    notes: list[str] = []
    bad = slow = failures = orders = looks = 0
    while not game.over and looks < budget.looks:
        if mind.turns and mind.context > budget.context:
            mind.renew("This is a fresh conversation in the middle of the game. You are the same player.")
            run.log("renewed", context=mind.context)
        look = game.look()
        text = "\n".join([f"Look {looks + 1} of at most {budget.looks}.", *(["Your last orders: " + " | ".join(notes)] if notes else []), look.text])
        ask = mind.ask(text, look.picture)
        run.log("look", ask=ask, text=text, picture=look.picture is not None)
        if look.picture is not None and hasattr(look.picture, "save"):
            look.picture.convert("RGB").save(run.dir / f"{looks + 1:03d}.jpg", quality=70)
        lines, done = _hear(mind, budget.seconds)
        run.log("answer", lines=lines, seconds=round(done.seconds, 2), first=done.first and round(done.first, 2), cut=done.interrupted, error=done.error, tokens=done.tokens)
        if done.error:
            failures += 1
            if failures >= budget.failures:
                raise Void(f"the mind failed {failures} times in a row: {done.error}")
            time.sleep(min(20.0, 2.0 * failures))
            mind.renew("This is a fresh conversation in the middle of the game, because the last one failed. You are the same player.")
            continue  # the harness failed, so the look is not used up
        failures, looks, slow = 0, looks + 1, slow + done.interrupted
        notes = []
        if not lines:
            notes.append("you gave no orders")
        for line in lines[:budget.orders]:
            if game.over:
                break
            try:
                note = game.do(line)
                orders += 1
            except NotAnOrder as e:
                bad += 1
                note = f"not done: {e}"
            except Blocked as b:
                raise Void(f"the engine withheld input: {b.reason}") from b
            notes.append(f"{line[:60]} -> {note}")
            run.log("order", line=line, note=note)
            if isinstance(note, TurnOver):
                break
        if len(lines) > budget.orders:
            notes.append(f"{len(lines) - budget.orders} more lines were not read: at most {budget.orders} orders a look")
    out = game.outcome()
    out.stats |= {"looks": looks, "orders": orders, "not_orders": bad, "slow": slow, "finished": game.over}
    if not game.over:
        out.note = f"{out.note} The looks were used up before the game was over.".strip()
    run.log("over", share=out.share, won=out.won, note=out.note)
    return out


class TurnPack:
    """A pack for a game played with `play`: `make(scenario, engine)` gives the game."""

    def __init__(self, make, budget: Budget = Budget()):
        self.make, self.budget = make, budget

    def play(self, scenario, open_mind, run: Run, *, engine: str, learned: str) -> Outcome:
        game = self.make(scenario, engine)
        try:
            run.prompt(game.rules)
            mind = open_mind(game.rules)
            try:
                run.know(player=mind.about())
                return play(game, mind, run, self.budget)
            finally:
                mind.close()
        finally:
            getattr(game, "close", lambda: None)()

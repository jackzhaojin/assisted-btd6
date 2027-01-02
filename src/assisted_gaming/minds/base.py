"""What a player needs from a mind, whoever it is: ask with words and perhaps a picture, hear the answer line by line while it is
still being written, cut it off, start afresh, and know what it cost.

A mind never sees the game or the engine. It gets text and a picture and answers with text, so every one of them plays by the same
rules with the same eyes."""

from __future__ import annotations

import os
import queue
import time
from dataclasses import dataclass, field
from typing import Any, Protocol



@dataclass
class Line:
    """One finished line of an answer."""

    ask: int
    text: str
    after: float  # seconds from the question


@dataclass
class Done:
    """The answer to one question is complete (or was cut off, or failed)."""

    ask: int
    seconds: float
    first: float | None
    interrupted: bool = False
    error: str | None = None
    tokens: dict[str, int] = field(default_factory=dict)  # new, cached, out
    cost: float = 0.0  # dollars at list price since the start, where the harness says so


class MindFailed(RuntimeError):
    pass


class Mind(Protocol):
    system: str
    turns: int  # since this conversation started
    context: int  # tokens in it at the last answer

    def ask(self, text: str, image=None) -> int: ...
    def poll(self) -> list[Line | Done]: ...
    @property
    def busy(self) -> bool: ...
    @property
    def waited(self) -> float: ...
    def interrupt(self) -> None: ...
    def renew(self, handover: str) -> None: ...
    def about(self) -> dict[str, Any]: ...
    def close(self) -> None: ...


def plan_environment() -> dict[str, str]:
    """The environment without any API key: every mind runs on the login of its own tool (AGENTS.md rule 5)."""
    return {k: v for k, v in os.environ.items() if not k.endswith(("_API_KEY", "_AUTH_TOKEN"))}


class Conversation:
    """The half all minds share: numbering questions, cutting a stream of text into lines, and the queue between the thread that
    listens and the player that polls. A harness fills in `_send`, `_stop`, `_restart` and `_end`."""

    harness = "?"

    def __init__(self, system: str, model: str, effort: str):
        self.system, self.model, self.effort = system, model, effort
        self._out: queue.Queue[Line | Done] = queue.Queue()
        self._asks = 0
        self._current: tuple[int, float] | None = None  # the open question and when it was asked
        self._cut = False
        self._buffer, self._first = "", None
        self._handover = ""
        self.turns = self.context = 0
        self.cost = 0.0

    # -- the player's side ----------------------------------------------------

    @property
    def busy(self) -> bool:
        return self._current is not None

    @property
    def waited(self) -> float:
        return time.monotonic() - self._current[1] if self._current else 0.0

    def ask(self, text: str, image=None) -> int:
        if self.busy:
            raise MindFailed("asked while still answering")
        self._asks += 1
        self._current, self._cut, self._buffer, self._first = (self._asks, time.monotonic()), False, "", None
        if self._handover:
            text, self._handover = f"{self._handover}\n\n{text}", ""
        try:
            self._send(self._asks, text, image)
        except Exception as e:  # the player decides what to do; it must always hear back
            self._finish(self._asks, error=f"{type(e).__name__}: {e}")
        return self._asks

    def poll(self) -> list[Line | Done]:
        out = []
        while True:
            try:
                e = self._out.get_nowait()
            except queue.Empty:
                return out
            if isinstance(e, Done) and self._current and e.ask == self._current[0]:
                self._current = None
            out.append(e)

    def interrupt(self) -> None:
        """Cut the current answer off; its Done arrives through poll as usual."""
        if self.busy and not self._cut:
            self._cut = True
            self._stop()

    def renew(self, handover: str) -> None:
        """Start a fresh conversation that begins with `handover`: when the old one has grown long, and after a failure."""
        self.turns = self.context = 0
        self._handover = handover
        self._current = None
        self._restart()

    def about(self) -> dict[str, Any]:
        """Who this is, for the record of a run."""
        return {"harness": self.harness, "version": self._version(), "model": self.model, "effort": self.effort}

    def close(self) -> None:
        self._end()

    # -- the harness's side ---------------------------------------------------

    def _heard(self, ask: int, text: str) -> None:
        """A piece of the answer. Every line goes out the moment it is complete."""
        if self._cut or not self._current or ask != self._current[0]:
            return
        self._buffer += text
        while "\n" in self._buffer:
            line, self._buffer = self._buffer.split("\n", 1)
            self._say(ask, line)

    def _flush(self, ask: int) -> None:
        line, self._buffer = self._buffer, ""
        if not self._cut:
            self._say(ask, line)

    def _say(self, ask: int, line: str) -> None:
        if line.strip() and self._current and ask == self._current[0]:
            after = time.monotonic() - self._current[1]
            self._first = self._first if self._first is not None else after
            self._out.put(Line(ask, line.strip(), after))

    def _finish(self, ask: int, error: str | None = None, tokens: dict[str, int] | None = None) -> None:
        if not self._current or ask != self._current[0]:
            return  # the tail of a question that was given up
        self._flush(ask)
        tokens = tokens or {}
        if not error:
            self.turns += 1
            self.context = tokens.get("new", 0) + tokens.get("cached", 0) or self.context
        self._out.put(Done(ask, time.monotonic() - self._current[1], self._first, self._cut, error, tokens, self.cost))

    def _send(self, ask: int, text: str, image) -> None:
        raise NotImplementedError

    def _stop(self) -> None:
        raise NotImplementedError

    def _restart(self) -> None:
        raise NotImplementedError

    def _end(self) -> None:
        raise NotImplementedError

    def _version(self) -> str:
        return "?"

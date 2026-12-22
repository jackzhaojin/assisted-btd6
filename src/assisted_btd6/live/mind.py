"""The open conversation. One Claude session stays connected for the whole game; each look is one more
message in it, and orders come back line by line while Claude is still writing.

It runs on its own thread because the engine must own the main one (macOS app and capture calls
belong there) and is often busy for seconds holding a tower. The two sides meet in a queue.

Why open: starting a new Claude for every look took about 3 s to the first order, staying
connected about 0.8 s (knowledge/2026-12-21-real-time-control-skydive-freefall-claude.md).
"""

from __future__ import annotations

import asyncio
import queue
import threading
import time
from dataclasses import dataclass, field
from typing import Any, Protocol

from ..agent.sdk import image_block, text_block, use_subscription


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
    tokens: dict[str, int] = field(default_factory=dict)
    cost: float = 0.0


class Mind(Protocol):
    """What the player needs from a mind. Tests use a scripted one."""

    def ask(self, text: str, image=None) -> int: ...
    def poll(self) -> list[Line | Done]: ...
    @property
    def busy(self) -> bool: ...
    @property
    def waited(self) -> float: ...
    def interrupt(self) -> None: ...
    def renew(self, handover: str) -> None: ...
    def close(self) -> None: ...


class MindFailed(RuntimeError):
    pass


class ClaudeMind:
    def __init__(self, system: str, model: str, effort: str, cwd: str, cli_path: str | None = None):
        use_subscription()  # the plan login, never an API key (AGENTS.md rule 5)
        self.system, self.model, self.effort, self.cwd, self.cli_path = system, model, effort, cwd, cli_path
        self._out: queue.Queue[Line | Done] = queue.Queue()
        self._loop = asyncio.new_event_loop()
        self._thread = threading.Thread(target=self._loop.run_forever, name="live-mind", daemon=True)
        self._thread.start()
        self._client: Any = None
        self._asks = 0
        self._current: tuple[int, float] | None = None
        self._cut = False
        self.turns = 0  # since this conversation started
        self.context = 0  # tokens in it at the last answer
        self.cost = 0.0
        self._cost_before = 0.0
        self._handover = ""
        self._run(self._connect(), 60)

    # -- plumbing -----------------------------------------------------------

    def _run(self, coro, timeout: float):
        return asyncio.run_coroutine_threadsafe(coro, self._loop).result(timeout)

    def _options(self):
        from claude_agent_sdk import ClaudeAgentOptions

        return ClaudeAgentOptions(
            model=self.model, effort=self.effort, system_prompt=self.system, tools=[], setting_sources=[],
            include_partial_messages=True, cwd=self.cwd, cli_path=self.cli_path, permission_mode="dontAsk",
            # Without strict-mcp-config the account's claude.ai connectors (mail, chat, files) attach after the
            # first turn: 108 tools and about 103,000 tokens a player has no use for (measured 2026-12-21).
            extra_args={"strict-mcp-config": None, "disable-slash-commands": None, "no-session-persistence": None},
        )

    async def _connect(self) -> None:
        from claude_agent_sdk import ClaudeSDKClient

        self._client = ClaudeSDKClient(options=self._options())
        await self._client.connect()

    async def _disconnect(self) -> None:
        if self._client is not None:
            try:
                await self._client.disconnect()
            finally:
                self._client = None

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
        self._current, self._cut = (self._asks, time.monotonic()), False
        if self._handover:
            text, self._handover = f"{self._handover}\n\n{text}", ""
        blocks = ([image_block(image)] if image is not None else []) + [text_block(text)]
        asyncio.run_coroutine_threadsafe(self._answer(self._asks, blocks), self._loop)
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
        if self.busy and not self._cut and self._client is not None:
            self._cut = True
            asyncio.run_coroutine_threadsafe(self._client.interrupt(), self._loop)

    def renew(self, handover: str) -> None:
        """Start a fresh conversation that begins with `handover`. Used between rounds when the old
        one has grown long, and after a failure."""
        self._run(self._disconnect(), 20)
        self.turns = self.context = 0
        self._cost_before = self.cost
        self._handover = handover
        self._run(self._connect(), 60)

    def close(self) -> None:
        try:
            self._run(self._disconnect(), 10)
        except Exception:
            pass
        self._loop.call_soon_threadsafe(self._loop.stop)
        self._thread.join(timeout=5)

    # -- the conversation's side ----------------------------------------------

    async def _answer(self, ask: int, blocks: list[dict]) -> None:
        from claude_agent_sdk import ResultMessage, StreamEvent

        start = time.monotonic()
        buf, first, result = "", None, None
        error = None

        def emit(text: str) -> None:
            nonlocal first
            if text.strip():
                first = first if first is not None else time.monotonic() - start
                self._out.put(Line(ask, text.strip(), time.monotonic() - start))

        async def message():
            yield {"type": "user", "message": {"role": "user", "content": blocks}}

        try:
            await self._client.query(message())
            async for m in self._client.receive_response():
                if isinstance(m, StreamEvent):
                    ev = m.event
                    if ev.get("type") == "content_block_delta" and ev["delta"].get("type") == "text_delta":
                        buf += ev["delta"]["text"]
                        while "\n" in buf:
                            line, buf = buf.split("\n", 1)
                            if not self._cut:
                                emit(line)
                    elif ev.get("type") == "content_block_stop" and buf:
                        if not self._cut:
                            emit(buf)
                        buf = ""
                elif isinstance(m, ResultMessage):
                    result = m
            if result is None:
                error = "the conversation ended without a result"
            elif result.is_error and not self._cut:
                error = str(result.result or result.subtype)
        except Exception as e:  # the player decides what to do; it must always hear back
            error = f"{type(e).__name__}: {e}"
        u = (result.usage or {}) if result is not None else {}
        tokens = {"new": u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0), "cached": u.get("cache_read_input_tokens", 0),
                  "out": u.get("output_tokens", 0)}
        if result is not None:
            self.turns += 1
            self.context = tokens["new"] + tokens["cached"] or self.context
            self.cost = self._cost_before + (result.total_cost_usd or 0.0)
        self._out.put(Done(ask, time.monotonic() - start, first, self._cut, error, tokens, self.cost))

"""Claude through the Claude Agent SDK, on the plan you are signed into with Claude Code.

One session stays connected for the whole game; each look is one more message in it, and orders come back line by line while
Claude is still writing. It runs on its own thread because the engine must own the main one (macOS app and capture calls belong
there) and is often busy for seconds holding a tower. The two sides meet in a queue.

Why open: starting a new Claude for every look took about 3 s to the first order, staying
connected about 0.8 s (knowledge/2026-12-21-real-time-control-skydive-freefall-claude.md).
"""

from __future__ import annotations

import asyncio
import shutil
import threading
from typing import Any

from .base import Conversation, Done, Line, Mind, MindFailed
from .claude_sdk import image_block, text_block, use_subscription

__all__ = ["ClaudeMind", "Done", "Line", "Mind", "MindFailed"]


class ClaudeMind(Conversation):
    harness = "claude-agent-sdk"

    def __init__(self, system: str, model: str, effort: str, cwd: str, cli_path: str | None = None):
        super().__init__(system, model, effort)
        use_subscription()  # the plan login, never an API key
        self.cwd, self.cli_path = cwd, cli_path or shutil.which("claude")
        self._loop = asyncio.new_event_loop()
        self._thread = threading.Thread(target=self._loop.run_forever, name="live-mind", daemon=True)
        self._thread.start()
        self._client: Any = None
        self.answering: str | None = None  # the model the server names in its answers
        self._cost_before = 0.0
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

    def _send(self, ask: int, text: str, image) -> None:
        blocks = ([image_block(image)] if image is not None else []) + [text_block(text)]
        asyncio.run_coroutine_threadsafe(self._answer(ask, blocks), self._loop)

    def _stop(self) -> None:
        if self._client is not None:
            asyncio.run_coroutine_threadsafe(self._client.interrupt(), self._loop)

    def _restart(self) -> None:
        self._run(self._disconnect(), 20)
        self._cost_before = self.cost
        self._run(self._connect(), 60)

    def _end(self) -> None:
        try:
            self._run(self._disconnect(), 10)
        except Exception:
            pass
        self._loop.call_soon_threadsafe(self._loop.stop)
        self._thread.join(timeout=5)

    def about(self) -> dict[str, Any]:
        return super().about() | {"answering": self.answering}

    def _version(self) -> str:
        from importlib.metadata import version

        return version("claude-agent-sdk")

    # -- the conversation's side ----------------------------------------------

    async def _answer(self, ask: int, blocks: list[dict]) -> None:
        from claude_agent_sdk import ResultMessage, StreamEvent

        result = error = None

        async def message():
            yield {"type": "user", "message": {"role": "user", "content": blocks}}

        try:
            await self._client.query(message())
            async for m in self._client.receive_response():
                if isinstance(m, StreamEvent):
                    ev = m.event
                    if ev.get("type") == "message_start":
                        self.answering = ev["message"].get("model")
                    elif ev.get("type") == "content_block_delta" and ev["delta"].get("type") == "text_delta":
                        self._heard(ask, ev["delta"]["text"])
                    elif ev.get("type") == "content_block_stop":
                        self._flush(ask)
                elif isinstance(m, ResultMessage):
                    result = m
            if result is None:
                error = "the conversation ended without a result"
            elif result.is_error and not self._cut:
                error = str(result.result or result.subtype)
        except Exception as e:  # the player decides what to do; it must always hear back
            error = f"{type(e).__name__}: {e}"
        u = (result.usage or {}) if result is not None else {}
        if result is not None:
            self.cost = self._cost_before + (result.total_cost_usd or 0.0)
        self._finish(ask, error, {"new": u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0), "cached": u.get("cache_read_input_tokens", 0),
                                  "out": u.get("output_tokens", 0)})

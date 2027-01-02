"""Agents that speak the Agent Client Protocol. First user: Gemini through Antigravity (`agy acp`), on the Google login.

Gemini is switched off until Jack decides: Antigravity's terms allow running it through ACP with a custom agent, and in the same
paragraph forbid using it as "a raw model proxy for an external agent loop"; the penalty is losing Antigravity. Our loop could be
read as either (knowledge/2027-01-02-agent-harnesses.md, Terms). The switch is `allowed` in config/minds.toml."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

from ..pictures import shrink, to_jpeg_b64
from .process import ProcessMind

AGENT = """---
name: player
description: Plays a game by plain text orders.
tools: []
excludeDefaultComponents: true
mainAgent: true
subagent: false
---
"""


class AcpMind(ProcessMind):
    harness = "acp"

    def __init__(self, system: str, model: str, effort: str, cwd: str, command_line: list[str]):
        self._prompt: int | None = None
        self._session: str | None = None
        super().__init__(system, model, effort, cwd, command_line)
        self._request("initialize", {"protocolVersion": 1, "clientCapabilities": {"fs": {"readTextFile": False, "writeTextFile": False}, "terminal": False},
                                     "clientInfo": {"name": "assisted-gaming", "version": "1"}})
        self._restart()

    def _envelope(self, m: dict) -> dict:
        return {"jsonrpc": "2.0", **m}

    def _model_id(self) -> str | None:
        return None

    def _restart(self) -> None:
        self._session = self._request("session/new", {"cwd": self.cwd, "mcpServers": []})["sessionId"]
        if self._model_id():
            self._request("session/set_model", {"sessionId": self._session, "modelId": self._model_id()})

    def _send(self, ask: int, text: str, image) -> None:
        picture = [{"type": "image", "mimeType": "image/jpeg", "data": to_jpeg_b64(shrink(image, 1440))}] if image is not None else []
        self._prompt = self._request("session/prompt", {"sessionId": self._session, "prompt": [*picture, {"type": "text", "text": text}]}, wait=None)

    def _stop(self) -> None:
        self._tell("session/cancel", {"sessionId": self._session})

    def _event(self, method: str, p: dict) -> None:
        u = p.get("update") or {}
        if method == "session/update" and p.get("sessionId") == self._session and u.get("sessionUpdate") == "agent_message_chunk" and self._current:
            self._heard(self._current[0], (u.get("content") or {}).get("text", ""))

    def _answered(self, m: dict) -> None:
        if not self._current or m.get("id") != self._prompt:
            return
        if "error" in m:
            self._finish(self._current[0], error=str(m["error"].get("message", m["error"])))
            return
        r = m.get("result") or {}
        u = r.get("usage") or {}
        odd = None if r.get("stopReason") in ("end_turn", "cancelled") else f"stopped: {r.get('stopReason')}"
        self._finish(self._current[0], odd, {"new": u.get("inputTokens", 0), "cached": u.get("cachedReadTokens", 0), "out": u.get("outputTokens", 0)})


class AntigravityMind(AcpMind):
    harness = "antigravity-acp"

    def __init__(self, system: str, model: str, effort: str, cwd: str, command_line: list[str] | None = None):
        home = Path(cwd) / ".agents" / "agents"
        home.mkdir(parents=True, exist_ok=True)
        (home / "player.md").write_text(AGENT + system)  # replaces Antigravity's own instructions and tools
        super().__init__(system, model, effort, cwd, command_line or [shutil.which("agy") or "agy", "acp", "--disable-telemetry", "--sandbox", "--agent", "player"])

    def _model_id(self) -> str:
        return f"{self.model}-{self.effort}"  # the effort is part of the name

    def _version(self) -> str:
        r = subprocess.run([self.command[0], "--version"], capture_output=True, text=True, timeout=10)
        return r.stdout.strip() or "?"

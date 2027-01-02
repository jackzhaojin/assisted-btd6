"""ChatGPT's models through Codex, on the ChatGPT plan: `codex app-server`, one thread for a whole game.

Messages and switches: knowledge/2027-01-02-agent-harnesses.md (Codex 0.177.3). The protocol is marked experimental; when a new
Codex breaks this, `codex app-server generate-json-schema --experimental --out DIR` prints what it expects now."""

from __future__ import annotations

import itertools
import shutil
import subprocess
import tomllib
from pathlib import Path

from ..pictures import shrink
from .process import ProcessMind

# A player answers with text. Everything Codex could do besides is switched off; it also runs read-only in an empty folder.
OFF = ("apps", "plugins", "remote_plugin", "shell_tool", "unified_exec", "view_image", "image_generation", "goals", "memories", "hooks", "browser_use",
       "browser_use_external", "in_app_browser", "computer_use", "tool_suggest", "sleep_tool", "multi_agent", "workspace_dependencies", "shell_snapshot",
       "realtime_conversation", "model_catalog_lookup", "model_catalog_in_context")


def _servers() -> list[str]:
    """Names of the MCP servers in the person's own Codex settings, to leave them out. Nothing else is read, nothing is changed."""
    try:
        return list(tomllib.loads((Path.home() / ".codex" / "config.toml").read_text()).get("mcp_servers", {}))
    except (OSError, tomllib.TOMLDecodeError):
        return []


def command() -> list[str]:
    out = [shutil.which("codex") or "codex", "app-server", "--stdio"]
    for f in OFF:
        out += ["--disable", f]
    for setting in ("agents.enabled=false", "web_search=disabled", *(f"mcp_servers.{s}.enabled=false" for s in _servers())):
        out += ["-c", setting]
    return out


class CodexMind(ProcessMind):
    harness = "codex-app-server"

    def __init__(self, system: str, model: str, effort: str, cwd: str, command_line: list[str] | None = None):
        self._thread_id: str | None = None  # the server talks before it has answered the first request
        super().__init__(system, model, effort, cwd, command_line or command())
        self._pictures = itertools.count(1)
        self._turn: str | None = None  # the turn that answers the open question
        self._usage: dict[str, int] = {}
        self._request("initialize", {"clientInfo": {"name": "assisted-gaming", "version": "1"}, "capabilities": {"experimentalApi": True}})
        self._tell("initialized")
        self._restart()

    def _restart(self) -> None:
        r = self._request("thread/start", {
            "model": self.model, "cwd": self.cwd, "ephemeral": True, "approvalPolicy": "never", "sandbox": "read-only", "environments": [],
            "serviceTier": "default",  # never the faster tier that uses up more of the plan, whatever the person's own settings say
            "baseInstructions": self.system, "config": {"model_reasoning_effort": self.effort}})
        self._thread_id, self._turn = r["thread"]["id"], None
        self.answering = r.get("model") or self.model

    def _send(self, ask: int, text: str, image) -> None:
        items = []
        if image is not None:
            path = Path(self.cwd) / f"look-{next(self._pictures) % 4}.jpg"
            shrink(image, 1440).convert("RGB").save(path, quality=82)
            items.append({"type": "localImage", "path": str(path)})
        self._turn, self._usage = None, {}
        self._request("turn/start", {"threadId": self._thread_id, "effort": self.effort, "summary": "none", "input": [*items, {"type": "text", "text": text}]}, wait=None)

    def _stop(self) -> None:
        if self._turn:
            self._request("turn/interrupt", {"threadId": self._thread_id, "turnId": self._turn}, wait=None)

    def _answered(self, m: dict) -> None:
        if "error" in m and self._current and self._turn is None:
            self._finish(self._current[0], error=str(m["error"].get("message", m["error"])))

    def _event(self, method: str, p: dict) -> None:
        if p.get("threadId") not in (None, self._thread_id) or not self._current:
            return
        ask, turn = self._current[0], p.get("turnId") or (p.get("turn") or {}).get("id")
        if method == "turn/started":
            self._turn = turn
            if self._cut:
                self._stop()  # cut off before there was a turn to name
        elif turn is not None and self._turn is not None and turn != self._turn:
            return  # the tail of an older turn
        elif method == "item/agentMessage/delta":
            self._heard(ask, p.get("delta", ""))
        elif method == "item/completed":
            self._flush(ask)
        elif method == "thread/tokenUsage/updated":
            u = (p.get("tokenUsage") or {}).get("last") or {}
            cached = u.get("cachedInputTokens", 0)
            self._usage = {"new": u.get("inputTokens", 0) - cached, "cached": cached, "out": u.get("outputTokens", 0)}
        elif method == "turn/completed":
            t = p.get("turn") or {}
            failed = t.get("status") == "failed"
            # A turn that was cut off repeats the numbers of the one before.
            self._finish(ask, str((t.get("error") or {}).get("message") or "the turn failed") if failed else None, {} if self._cut else self._usage)

    def about(self) -> dict:
        return super().about() | {"answering": self.answering}

    def _version(self) -> str:
        r = subprocess.run([self.command[0], "--version"], capture_output=True, text=True, timeout=10)
        return r.stdout.strip() or "?"

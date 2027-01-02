"""A mind that lives in a program of its own and speaks JSON, one object per line, over its standard input and output."""

from __future__ import annotations

import itertools
import json
import os
import queue
import subprocess
import threading
from typing import Any

from .base import Conversation, MindFailed, plan_environment


class ProcessMind(Conversation):
    def __init__(self, system: str, model: str, effort: str, cwd: str, command: list[str]):
        super().__init__(system, model, effort)
        self.cwd, self.command = cwd, command
        self._name = os.path.basename(command[0])  # without the folder: these messages end up in published records
        self._ids = itertools.count(1)
        self._answers: dict[int, queue.Queue] = {}
        self._talk = threading.Lock()
        self._proc = subprocess.Popen(command, cwd=cwd, env=plan_environment(), stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                      stderr=subprocess.DEVNULL, text=True, bufsize=1)
        threading.Thread(target=self._listen, name=f"{self.harness}-listener", daemon=True).start()

    def _write(self, message: dict[str, Any]) -> None:
        with self._talk:
            try:
                self._proc.stdin.write(json.dumps(message) + "\n")
                self._proc.stdin.flush()
            except (BrokenPipeError, ValueError) as e:
                raise MindFailed(f"{self._name} is gone") from e

    def _tell(self, method: str, params: dict | None = None) -> None:
        """A message nobody answers."""
        self._write(self._envelope({"method": method, "params": params or {}}))

    def _request(self, method: str, params: dict, wait: float | None = 30.0) -> Any:
        """Send a request. With `wait`, its result; without, its number, and the answer comes to `_answered`."""
        n = next(self._ids)
        box: queue.Queue | None = None
        if wait is not None:
            box = self._answers[n] = queue.Queue()
        self._write(self._envelope({"id": n, "method": method, "params": params}))
        if box is None:
            return n
        try:
            m = box.get(timeout=wait)
        except queue.Empty:
            raise MindFailed(f"{self._name} did not answer '{method}' in {wait:.0f} s") from None
        finally:
            self._answers.pop(n, None)
        if m is None:
            raise MindFailed(f"{self._name} ended while starting")
        if "error" in m:
            raise MindFailed(f"{method}: {m['error'].get('message', m['error'])}")
        return m.get("result") or {}

    def _envelope(self, m: dict) -> dict:
        return m

    def _listen(self) -> None:
        for raw in self._proc.stdout:
            try:
                m = json.loads(raw)
            except ValueError:
                continue
            if "method" in m and "id" in m:
                self._asked(m)
            elif "method" in m:
                self._event(m["method"], m.get("params") or {})
            elif m.get("id") in self._answers:
                self._answers[m["id"]].put(m)
            else:
                self._answered(m)
        for box in list(self._answers.values()):
            box.put(None)
        if self._current:
            self._finish(self._current[0], error=f"{self._name} ended in the middle of an answer")

    def _asked(self, m: dict) -> None:
        """The program wants something from us (a permission, a file, a terminal). A player needs none of it."""
        self._write(self._envelope({"id": m["id"], "error": {"code": -32601, "message": "not available to a player"}}))

    def _event(self, method: str, params: dict) -> None: ...

    def _answered(self, m: dict) -> None: ...

    def _end(self) -> None:
        try:
            self._proc.stdin.close()
            self._proc.wait(timeout=3)
        except Exception:
            self._proc.kill()

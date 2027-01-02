"""A mind that is a function: for tests, and as a floor to compare with (an empty player, a random one). It thinks in no time.
Never a contestant: what it knows was written by a person."""

from __future__ import annotations

from collections.abc import Callable

from .base import Conversation


class ScriptedMind(Conversation):
    harness = "scripted"

    def __init__(self, reply: Callable[[str], list[str]], system: str = "", name: str = "script"):
        super().__init__(system, name, "none")
        self.reply = reply

    def _send(self, ask: int, text: str, image) -> None:
        self._heard(ask, "\n".join(self.reply(text)) + "\n")
        self._finish(ask, tokens={"new": len(text.split()), "cached": 0, "out": 0})

    def _stop(self) -> None: ...

    def _restart(self) -> None: ...

    def _end(self) -> None: ...

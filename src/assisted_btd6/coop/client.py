"""How a player's agent talks to the co-op coordinator."""

from __future__ import annotations

import json
import urllib.request
from typing import Any

from ..models import Hud


class CoopClient:
    def __init__(self, url: str, player: str, timeout: float = 4.0):
        self.url = url.rstrip("/")
        self.player = player
        self.timeout = timeout

    def _call(self, path: str, data: dict[str, Any] | None = None) -> Any:
        body = None if data is None else json.dumps(data).encode()
        req = urllib.request.Request(self.url + path, data=body, headers={"content-type": "application/json"})
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            return json.loads(resp.read())

    def team(self) -> dict[str, Any]:
        return self._call("/team")

    def report(self, round_no: int, hud: Hud, board: list[str]) -> None:
        self._call("/report", {"player": self.player, "round": round_no, "cash": hud.cash, "lives": hud.lives, "board": board})

    def open_requests(self, state: dict[str, Any] | None = None) -> list[dict[str, Any]]:
        state = state or self.team()
        return [r for r in state["requests"] if r["status"] == "open" and r["from"] != self.player and r["to"] in ("", self.player)]

    def waiting_on(self, player: str | None = None) -> bool:
        try:
            return bool(self.open_requests())
        except OSError:
            return False

    def describe(self) -> str:
        try:
            s = self.team()
        except OSError as e:
            return f"Co-op coordinator unreachable ({e})."
        lines = [f"You are {self.player}."]
        for name, p in s["players"].items():
            if name != self.player:
                lines.append(f"- {name}: round {p.get('round')}, ${p.get('cash')}, {p.get('lives')} lives (at {p.get('at')})")
        reqs = self.open_requests(s)
        lines += [f"- Request {r['id']} from {r['from']}: ${r['amount']}, {r['reason']}" for r in reqs] or ["- No open cash requests for you."]
        lines += [f"- Note from {n['player']}: {n['text']}" for n in s["notes"][-5:] if n["player"] != self.player]
        return "\n".join(lines)

    def resolve(self, request_id: str, status: str, note: str = "") -> str:
        r = self._call("/resolve", {"id": request_id, "by": self.player, "status": status, "note": note})
        return json.dumps(r)

    def note(self, text: str) -> str:
        self._call("/note", {"player": self.player, "text": text})
        return "Posted."

    def ask(self, amount: int, reason: str, to: str = "") -> dict[str, Any]:
        return self._call("/request", {"from": self.player, "to": to, "amount": amount, "reason": reason})

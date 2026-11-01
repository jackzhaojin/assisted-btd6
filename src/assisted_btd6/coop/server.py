"""Co-op coordinator: a tiny HTTP service one machine runs so every player (agent or person)
can see the team and ask each other for cash. Cash itself moves in the game, through the
co-op share button; this only carries the conversation.

    GET  /            page for people: team, requests, notes, and a form to ask for cash
    GET  /team        JSON state
    POST /report      {player, round, cash, lives, board}
    POST /request     {from, to, amount, reason}       (to may be "" for anyone)
    POST /resolve     {id, by, status: sent|declined, note}
    POST /note        {player, text}
"""

from __future__ import annotations

import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any


class Team:
    def __init__(self, path: Path | None = None):
        self.path = path
        self.lock = threading.Lock()
        self.state: dict[str, Any] = {"players": {}, "requests": [], "notes": []}
        if path and path.exists():
            self.state = json.loads(path.read_text())

    def _save(self) -> None:
        if self.path:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            self.path.write_text(json.dumps(self.state, indent=1))

    def report(self, d: dict[str, Any]) -> dict[str, Any]:
        with self.lock:
            name = str(d["player"])
            self.state["players"][name] = {
                "round": d.get("round"),
                "cash": d.get("cash"),
                "lives": d.get("lives"),
                "board": d.get("board", []),
                "at": time.strftime("%H:%M:%S"),
            }
            self._save()
            return {"ok": True}

    def request(self, d: dict[str, Any]) -> dict[str, Any]:
        with self.lock:
            req = {
                "id": f"R{len(self.state['requests']) + 1}",
                "from": str(d.get("from", "")),
                "to": str(d.get("to", "")),
                "amount": int(d.get("amount", 0)),
                "reason": str(d.get("reason", ""))[:300],
                "status": "open",
                "at": time.strftime("%H:%M:%S"),
            }
            self.state["requests"].append(req)
            self._save()
            return req

    def resolve(self, d: dict[str, Any]) -> dict[str, Any]:
        with self.lock:
            for req in self.state["requests"]:
                if req["id"] == d.get("id"):
                    req["status"] = d.get("status", "sent")
                    req["by"] = d.get("by", "")
                    req["note"] = str(d.get("note", ""))[:300]
                    self._save()
                    return req
            return {"error": f"no request {d.get('id')}"}

    def note(self, d: dict[str, Any]) -> dict[str, Any]:
        with self.lock:
            entry = {"player": str(d.get("player", "")), "text": str(d.get("text", ""))[:500], "at": time.strftime("%H:%M:%S")}
            self.state["notes"] = (self.state["notes"] + [entry])[-50:]
            self._save()
            return entry

    def snapshot(self) -> dict[str, Any]:
        with self.lock:
            return json.loads(json.dumps(self.state))


PAGE = """<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>BTD6 co-op team</title>
<style>
:root{--bg:#f6f7f9;--fg:#1d2329;--card:#fff;--line:#d9dee4;--muted:#66717d;--accent:#2f7d4f}
@media (prefers-color-scheme:dark){:root{--bg:#15191d;--fg:#e6e9ec;--card:#1d2328;--line:#2e363d;--muted:#94a0ab;--accent:#5dbb83}}
body{margin:0;padding:16px;background:var(--bg);color:var(--fg);font:15px/1.45 system-ui,sans-serif;max-width:860px}
h1{font-size:20px;margin:0 0 12px}h2{font-size:15px;margin:20px 0 8px;color:var(--muted)}
table{width:100%;border-collapse:collapse;background:var(--card)}td,th{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left}
form{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}input,button{font:inherit;padding:6px 8px;border:1px solid var(--line);border-radius:6px;background:var(--card);color:var(--fg)}
button{background:var(--accent);color:#fff;border:0}.muted{color:var(--muted)}
</style></head><body>
<h1>BTD6 co-op team</h1>
<h2>Players</h2><table id="players"></table>
<h2>Cash requests</h2><table id="requests"></table>
<form id="ask"><input name="from" placeholder="your name" required><input name="to" placeholder="ask who (blank = anyone)">
<input name="amount" type="number" min="1" placeholder="amount" required><input name="reason" placeholder="why"><button>Ask for cash</button></form>
<h2>Notes</h2><div id="notes"></div>
<form id="note"><input name="player" placeholder="your name" required><input name="text" placeholder="note to the team" required style="flex:1"><button>Post</button></form>
<script>
const esc=s=>String(s??"").replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
async function load(){const s=await (await fetch('/team')).json();
document.getElementById('players').innerHTML='<tr><th>Player</th><th>Round</th><th>Cash</th><th>Lives</th><th>Updated</th></tr>'+
Object.entries(s.players).map(([n,p])=>`<tr><td>${esc(n)}</td><td>${esc(p.round)}</td><td>${esc(p.cash)}</td><td>${esc(p.lives)}</td><td class=muted>${esc(p.at)}</td></tr>`).join('');
document.getElementById('requests').innerHTML='<tr><th>Id</th><th>From</th><th>To</th><th>Amount</th><th>Why</th><th>Status</th></tr>'+
s.requests.slice(-15).reverse().map(r=>`<tr><td>${esc(r.id)}</td><td>${esc(r.from)}</td><td>${esc(r.to||'anyone')}</td><td>${esc(r.amount)}</td><td>${esc(r.reason)}</td><td>${esc(r.status)} ${esc(r.note||'')}</td></tr>`).join('');
document.getElementById('notes').innerHTML=s.notes.slice(-12).reverse().map(n=>`<div><span class=muted>${esc(n.at)} ${esc(n.player)}:</span> ${esc(n.text)}</div>`).join('')||'<span class=muted>none yet</span>';}
for(const [id,url] of [['ask','/request'],['note','/note']]){document.getElementById(id).onsubmit=async e=>{e.preventDefault();
const d=Object.fromEntries(new FormData(e.target));await fetch(url,{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(d)});e.target.reset();load();};}
load();setInterval(load,3000);
</script></body></html>"""


def make_handler(team: Team):
    class Handler(BaseHTTPRequestHandler):
        def _send(self, code: int, body: bytes, kind: str) -> None:
            self.send_response(code)
            self.send_header("content-type", kind)
            self.send_header("content-length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def _json(self, obj: Any, code: int = 200) -> None:
            self._send(code, json.dumps(obj).encode(), "application/json")

        def do_GET(self):
            if self.path == "/":
                self._send(200, PAGE.encode(), "text/html; charset=utf-8")
            elif self.path == "/team":
                self._json(team.snapshot())
            else:
                self._json({"error": "not found"}, 404)

        def do_POST(self):
            length = int(self.headers.get("content-length") or 0)
            try:
                data = json.loads(self.rfile.read(length) or b"{}")
            except json.JSONDecodeError:
                return self._json({"error": "bad json"}, 400)
            routes = {"/report": team.report, "/request": team.request, "/resolve": team.resolve, "/note": team.note}
            fn = routes.get(self.path)
            if not fn:
                return self._json({"error": "not found"}, 404)
            try:
                self._json(fn(data))
            except (KeyError, ValueError, TypeError) as e:
                self._json({"error": str(e)}, 400)

        def log_message(self, *args):
            pass

    return Handler


def serve(host: str, port: int, state_file: Path | None = None) -> ThreadingHTTPServer:
    server = ThreadingHTTPServer((host, port), make_handler(Team(state_file)))
    return server

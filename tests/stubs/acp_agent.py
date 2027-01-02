"""A pretend agent that speaks the Agent Client Protocol as `agy acp` does: the same messages, no model. See codex_server.py."""

import base64
import json
import os
import sys
import threading
import time

space = {}
exec(open(sys.argv[1]).read(), space)
lock, stop, sessions = threading.Lock(), set(), 0


def out(m):
    with lock:
        print(json.dumps({"jsonrpc": "2.0", **m}), flush=True)


def prompt(n, session, text, pictures):
    reason = "end_turn"
    try:
        answer = "\n".join(space["reply"](text, pictures))
    except Exception as e:
        out({"id": n, "error": {"code": -32000, "message": str(e)}})
        return
    for i in range(0, len(answer), 9):
        if session in stop:
            reason = "cancelled"
            stop.discard(session)
            break
        out({"method": "session/update", "params": {"sessionId": session, "update": {"sessionUpdate": "agent_message_chunk", "content": {"type": "text", "text": answer[i:i + 9]}}}})
        time.sleep(space.get("PACE", 0.0))
    out({"id": n, "result": {"stopReason": reason, "usage": {"inputTokens": 400, "cachedReadTokens": 600, "outputTokens": 20}}})


for raw in sys.stdin:
    m = json.loads(raw)
    assert m["jsonrpc"] == "2.0"
    p = m.get("params", {})
    if "method" not in m:
        assert m["error"]  # our answer to the request above: a player reads no files
    elif m["method"] == "initialize":
        out({"id": m["id"], "result": {"protocolVersion": 1, "agentCapabilities": {"promptCapabilities": {"image": True}}}})
    elif m["method"] == "session/new":
        assert "tools: []" in open(os.path.join(p["cwd"], ".agents", "agents", "player.md")).read()
        sessions += 1
        out({"id": m["id"], "result": {"sessionId": f"S{sessions}"}})
        out({"id": 900 + sessions, "method": "fs/read_text_file", "params": {"path": "/etc/hosts"}})  # an agent that asks for more than it gets
    elif m.get("method") == "session/set_model":
        assert p["modelId"] == "gemini-test-low"
        out({"id": m["id"], "result": {}})
    elif m.get("method") == "session/prompt":
        pictures = [b for b in p["prompt"] if b["type"] == "image"]
        assert all(base64.b64decode(b["data"])[:2] == b"\xff\xd8" for b in pictures)
        text = next(b["text"] for b in p["prompt"] if b["type"] == "text")
        threading.Thread(target=prompt, args=(m["id"], p["sessionId"], text, len(pictures)), daemon=True).start()
    elif m.get("method") == "session/cancel":
        stop.add(p["sessionId"])

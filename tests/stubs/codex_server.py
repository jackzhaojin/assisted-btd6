"""A pretend `codex app-server`: the same messages, no model. What it says is decided by a small script file of Python (argv[1])
with a function reply(text, n_pictures) -> list of lines. Lines are streamed in small pieces, as the real one does."""

import json
import sys
import threading
import time

space = {}
exec(open(sys.argv[1]).read(), space)
lock, stop, turns, threads = threading.Lock(), set(), 0, 0


def out(m):
    with lock:
        print(json.dumps(m), flush=True)


def turn(thread, tid, text, pictures):
    out({"method": "turn/started", "params": {"threadId": thread, "turn": {"id": tid, "status": "inProgress"}}})
    status, error = "completed", None
    try:
        answer = "\n".join(space["reply"](text, pictures))
        for i in range(0, len(answer), 7):
            if tid in stop:
                status = "interrupted"
                break
            out({"method": "item/agentMessage/delta", "params": {"threadId": thread, "turnId": tid, "itemId": "i", "delta": answer[i:i + 7]}})
            time.sleep(space.get("PACE", 0.0))
    except Exception as e:
        status, error = "failed", {"message": str(e)}
    out({"method": "item/completed", "params": {"threadId": thread, "turnId": tid, "item": {"type": "agentMessage"}}})
    out({"method": "thread/tokenUsage/updated", "params": {"threadId": thread, "turnId": tid, "tokenUsage": {"last": {"inputTokens": 1000, "cachedInputTokens": 600, "outputTokens": 20}}}})
    out({"method": "turn/completed", "params": {"threadId": thread, "turn": {"id": tid, "status": status, "error": error}}})


ready = False
for raw in sys.stdin:
    m = json.loads(raw)
    p = m.get("params", {})
    if m["method"] == "initialize":
        assert p["capabilities"]["experimentalApi"] is True
        out({"id": m["id"], "result": {"userAgent": "stub"}})
    elif m["method"] == "initialized":
        ready = True
    elif m["method"] == "thread/start":
        assert ready and p["approvalPolicy"] == "never" and p["sandbox"] == "read-only" and p["ephemeral"] and p["serviceTier"] == "default" and p["baseInstructions"]
        threads += 1
        out({"method": "thread/started", "params": {"threadId": f"T{threads}", "thread": {"id": f"T{threads}"}}})  # before the answer, as the real one
        out({"id": m["id"], "result": {"thread": {"id": f"T{threads}"}, "model": p["model"]}})
    elif m["method"] == "turn/start":
        assert p["threadId"] == f"T{threads}"
        turns += 1
        pictures = [i for i in p["input"] if i["type"] == "localImage"]
        for i in pictures:
            assert open(i["path"], "rb").read(2) == b"\xff\xd8"  # a JPEG that is really there
        text = next(i["text"] for i in p["input"] if i["type"] == "text")
        out({"id": m["id"], "result": {"turn": {"id": f"U{turns}"}}})
        threading.Thread(target=turn, args=(p["threadId"], f"U{turns}", text, len(pictures)), daemon=True).start()
    elif m["method"] == "turn/interrupt":
        stop.add(p["turnId"])
        out({"id": m["id"], "result": {}})

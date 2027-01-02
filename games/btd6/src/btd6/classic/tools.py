"""The agent's tools, exposed to Claude as an in-process MCP server named "btd6"."""

from __future__ import annotations

import asyncio
from typing import Any

from claude_agent_sdk import create_sdk_mcp_server, tool

from assisted_gaming.pictures import to_jpeg_b64
from .hands import Hands

SERVER = "btd6"


def _reply(text: str, img=None) -> dict[str, Any]:
    content: list[dict[str, Any]] = [{"type": "text", "text": text}]
    if img is not None:
        content.append({"type": "image", "data": to_jpeg_b64(img), "mimeType": "image/jpeg"})
    return {"content": content}


def _obj(props: dict[str, Any], required: list[str]) -> dict[str, Any]:
    return {"type": "object", "properties": props, "required": required, "additionalProperties": False}


CELL = {"type": "string", "description": "Grid cell like F12 (row letter, column number)."}
NUDGE = {"type": "number", "minimum": -0.5, "maximum": 0.5, "description": "Shift within the cell, in cells. Optional."}


def build(hands: Hands, *, play: bool = True, memory_edit: bool = False) -> tuple[dict[str, Any], list[str]]:
    """Make the tool server. play=False leaves out board actions (for the post-game review)."""
    grid = hands.game.grid
    towers = sorted(hands.game.s.keys.towers)
    tools = []

    def add(fn):
        tools.append(fn)
        return fn

    def acted(result):
        status = "OK" if result.ok else "FAILED"
        return _reply(f"{status}: {result.note}", result.view)

    if play:

        @add
        @tool("look", f"Screenshot of the game now, with a {grid.cols}x{grid.rows} cell grid (rows A-{chr(64 + grid.rows)} top to bottom, columns 1-{grid.cols} left to right).", _obj({}, []))
        async def look(args):
            img = await asyncio.to_thread(hands.look)
            return _reply("The game now.", img)

        @add
        @tool("zoom", "Closer look around a cell, labeled with real cell names, to pick an exact spot.", _obj({"cell": CELL, "radius": {"type": "integer", "minimum": 1, "maximum": 6}}, ["cell"]))
        async def zoom(args):
            img = await asyncio.to_thread(hands.zoom, args["cell"], int(args.get("radius", 3)))
            return _reply(f"Around {args['cell']}.", img)

        @add
        @tool("place_tower", "Pick up a tower by its hotkey id and drop it on a cell. Checked afterwards.", _obj({"tower": {"type": "string", "enum": towers}, "cell": CELL, "dx": NUDGE, "dy": NUDGE}, ["tower", "cell"]))
        async def place_tower(args):
            r = await asyncio.to_thread(hands.place, args["tower"], args["cell"], float(args.get("dx", 0)), float(args.get("dy", 0)))
            return acted(r)

        @add
        @tool("upgrade_tower", "Select the tower on a cell and buy upgrades on one path (1 top, 2 middle, 3 bottom).", _obj({"cell": CELL, "path": {"type": "integer", "enum": [1, 2, 3]}, "times": {"type": "integer", "minimum": 1, "maximum": 5}}, ["cell", "path"]))
        async def upgrade_tower(args):
            r = await asyncio.to_thread(hands.upgrade, args["cell"], int(args["path"]), int(args.get("times", 1)))
            return acted(r)

        @add
        @tool("sell_tower", "Sell the tower on a cell.", _obj({"cell": CELL}, ["cell"]))
        async def sell_tower(args):
            return acted(await asyncio.to_thread(hands.sell, args["cell"]))

        @add
        @tool("set_targeting", "Cycle a tower's targeting (First, Last, Close, Strong...) a number of times.", _obj({"cell": CELL, "times": {"type": "integer", "minimum": 1, "maximum": 4}}, ["cell"]))
        async def set_targeting(args):
            return acted(await asyncio.to_thread(hands.target, args["cell"], int(args.get("times", 1))))

        @add
        @tool("click", "Click a cell. For buttons and popups, not for towers.", _obj({"cell": CELL, "dx": NUDGE, "dy": NUDGE}, ["cell"]))
        async def click(args):
            return acted(await asyncio.to_thread(hands.click, args["cell"], float(args.get("dx", 0)), float(args.get("dy", 0))))

        @add
        @tool("hover_over", "Move the mouse over cells to collect Supply Drop crates and farm bananas (collected by hovering; they disappear if left).", _obj({"cells": {"type": "array", "items": CELL, "minItems": 1, "maxItems": 12}}, ["cells"]))
        async def hover_over(args):
            return acted(await asyncio.to_thread(hands.sweep, list(args["cells"])))

        @add
        @tool("press_key", "Press a key: esc closes popups or a selection, number keys fire abilities.", _obj({"key": {"type": "string", "enum": ["esc", "enter", "tab", "1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]}}, ["key"]))
        async def press_key(args):
            return acted(await asyncio.to_thread(hands.press, args["key"]))

        @add
        @tool("keep_moment", "Save the current screenshot as a memory worth keeping, with a caption saying why.", _obj({"caption": {"type": "string"}}, ["caption"]))
        async def keep_moment(args):
            return _reply(hands.keep_moment(args["caption"]))

    @add
    @tool("recall", "Read a topic from semantic memory: towers, tower guides (towers-primary, towers-military, towers-magic, towers-support, towers-meta: why and when each monkey is built, crosspaths, ratings), bloons and rounds, strategies, game basics, co-op, lessons, research notes.", _obj({"topic": {"type": "string", "description": "Topic name, 'list' to see topics, 'topic#Section' for one section, or a tower name ('Sniper') for that tower's guide section."}}, ["topic"]))
    async def recall(args):
        topic = args["topic"].strip()
        if topic == "list":
            return _reply("Topics: " + ", ".join(hands.memory.semantic.topics() + ["lessons"]))
        return _reply(hands.recall(topic))

    @add
    @tool(
        "remember_lesson",
        "Write a lesson into semantic memory. Specific and actionable: what, when, why.",
        _obj({
            "lesson": {"type": "string"},
            "scope": {"type": "string", "description": "general, map:<map-slug>, round:<n>, or tower:<id>"},
            "kind": {"type": "string", "enum": ["do", "avoid", "fact"]},
            "evidence": {"type": "string", "description": "What you saw that taught you this."},
        }, ["lesson", "scope", "kind"]),
    )
    async def remember_lesson(args):
        return _reply(hands.remember(args["lesson"], args["scope"], args["kind"], args.get("evidence", "")))

    @add
    @tool("judge_lesson", "Record that a lesson proved right (confirmed) or wrong (contradicted) this time.", _obj({"id": {"type": "string"}, "confirmed": {"type": "boolean"}, "note": {"type": "string"}}, ["id", "confirmed"]))
    async def judge_lesson(args):
        return _reply(hands.judge(args["id"], bool(args["confirmed"]), args.get("note", "")))

    @add
    @tool("save_research", "Save what you learned from a web lookup into semantic memory, with source URLs.", _obj({"topic": {"type": "string"}, "notes": {"type": "string"}, "sources": {"type": "array", "items": {"type": "string"}}}, ["topic", "notes", "sources"]))
    async def save_research(args):
        return _reply(hands.save_research(args["topic"], args["notes"], list(args.get("sources", []))))

    if memory_edit:

        @add
        @tool("rewrite_lesson", "Replace a lesson's wording, e.g. to merge two overlapping lessons into one sharper one.", _obj({"id": {"type": "string"}, "lesson": {"type": "string"}}, ["id", "lesson"]))
        async def rewrite_lesson(args):
            return _reply(hands.rewrite(args["id"], args["lesson"]))

        @add
        @tool("retire_lesson", "Retire a lesson that turned out wrong or is now covered by another.", _obj({"id": {"type": "string"}, "reason": {"type": "string"}}, ["id", "reason"]))
        async def retire_lesson(args):
            return _reply(hands.retire(args["id"], args["reason"]))

    if hands.coop is not None:

        @add
        @tool("team_status", "Co-op: teammates' latest round, cash and lives, and open cash requests.", _obj({}, []))
        async def team_status(args):
            return _reply(await asyncio.to_thread(hands.team_status))

        @add
        @tool("answer_request", "Co-op: mark a cash request sent (after you shared the cash in game) or declined.", _obj({"id": {"type": "string"}, "status": {"type": "string", "enum": ["sent", "declined"]}, "note": {"type": "string"}}, ["id", "status"]))
        async def answer_request(args):
            return _reply(await asyncio.to_thread(hands.answer_request, args["id"], args["status"], args.get("note", "")))

        @add
        @tool("team_note", "Co-op: post a short note to the team (plans, what you cover, what you need).", _obj({"text": {"type": "string"}}, ["text"]))
        async def team_note(args):
            return _reply(await asyncio.to_thread(hands.team_note, args["text"]))

    server = create_sdk_mcp_server(SERVER, tools=tools)
    return {SERVER: server}, [f"mcp__{SERVER}__{t.name}" for t in tools]

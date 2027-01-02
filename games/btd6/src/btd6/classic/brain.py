"""The agent's mind: deliberate between rounds, review a finished game, find the way back to
round 1. Each is one Claude Agent SDK run with the btd6 tools."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any, Protocol

from PIL import Image

from ..config import Settings
from .models import Hud
from . import prompts, tools
from .hands import Hands
from assisted_gaming.minds.claude_sdk import image_block, run_agent, text_block

WEB = ["WebSearch", "WebFetch"]


@dataclass
class Thought:
    hud: Hud
    reflection: str
    plan: str
    expectation: str
    confidence: float
    start_round: bool
    note_to_human: str = ""
    cost_usd: float | None = None

    @classmethod
    def from_output(cls, out: dict[str, Any] | None, cost: float | None = None) -> Thought:
        out = out or {}
        return cls(
            hud=Hud.from_dict(out),
            reflection=out.get("reflection", ""),
            plan=out.get("plan", ""),
            expectation=out.get("expectation", ""),
            confidence=float(out.get("confidence") or 0.0),
            start_round=bool(out.get("start_round")) if out else False,
            note_to_human=out.get("note_to_human", "") if out else "The agent did not return an answer.",
            cost_usd=cost,
        )


class Brain(Protocol):
    async def think(self, brief: str, images: list[Image.Image], hands: Hands, careful: bool) -> Thought: ...
    async def review(self, record: str, hands: Hands, research: bool) -> dict[str, Any]: ...
    async def restart(self, hands: Hands) -> dict[str, Any]: ...


class ClaudeBrain:
    def __init__(self, settings: Settings, on_text: Callable[[str], None] | None = None,
                 on_tool: Callable[[str, dict[str, Any]], None] | None = None):
        self.s = settings
        self.on_text = on_text
        self.on_tool = on_tool

    async def think(self, brief: str, images: list[Image.Image], hands: Hands, careful: bool) -> Thought:
        research = self.s.agent.research_during_play
        servers, names = tools.build(hands, play=True)
        content = [text_block(brief)] + [image_block(i) for i in images]
        run = await run_agent(
            content=content,
            system=prompts.player_system(research, hands.memory.semantic.core()),
            model=self.s.agent.model,
            effort=self.s.agent.danger_effort if careful else self.s.agent.effort,
            schema=prompts.ROUND_SCHEMA,
            cwd=self.s.root,
            mcp_servers=servers,
            custom_tools=names,
            builtin_tools=WEB if research else [],
            max_turns=self.s.agent.max_turns,
            on_text=self.on_text,
            on_tool=self.on_tool,
        )
        return Thought.from_output(run.output, run.cost_usd)

    async def review(self, record: str, hands: Hands, research: bool) -> dict[str, Any]:
        servers, names = tools.build(hands, play=False, memory_edit=True)
        run = await run_agent(
            content=[text_block(record)],
            system=prompts.reviewer_system(research, hands.memory.semantic.core()),
            model=self.s.agent.model,
            effort=self.s.agent.danger_effort,
            schema=prompts.REVIEW_SCHEMA,
            cwd=self.s.root,
            mcp_servers=servers,
            custom_tools=names,
            builtin_tools=WEB if research else [],
            max_turns=self.s.agent.max_turns,
            on_text=self.on_text,
            on_tool=self.on_tool,
        )
        return run.output or {"story": "Review did not finish.", "worked": [], "failed": [], "next_time": []}

    async def restart(self, hands: Hands) -> dict[str, Any]:
        servers, names = tools.build(hands, play=True)
        run = await run_agent(
            content=[text_block("The game is over. Get back to round 1 of the same map and difficulty.")],
            system=prompts.RESTARTER,
            model=self.s.agent.model,
            effort=self.s.agent.effort,
            schema=prompts.RESTART_SCHEMA,
            cwd=self.s.root,
            mcp_servers=servers,
            custom_tools=names,
            max_turns=15,
            on_text=self.on_text,
            on_tool=self.on_tool,
        )
        return run.output or {"ready": False, "round": None, "note": "No answer."}

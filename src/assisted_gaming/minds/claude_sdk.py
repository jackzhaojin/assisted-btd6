"""One Claude Agent SDK run. The SDK drives the local Claude Code binary, so it runs on the
Claude login you are signed into (`claude /login`), not an API key."""

from __future__ import annotations

import os
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from claude_agent_sdk import (
    AssistantMessage,
    ClaudeAgentOptions,
    ClaudeSDKClient,
    ResultMessage,
    TextBlock,
    ToolUseBlock,
)

from ..pictures import to_jpeg_b64


class AgentError(RuntimeError):
    pass


LOGIN_HELP = "Claude Code is not logged in (or the login expired). In a terminal run `claude`, then /login, then try again."


def use_subscription() -> None:
    # An API key outranks the /login subscription; drop it for the SDK's Claude Code process.
    for name in ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN"):
        os.environ.pop(name, None)


def image_block(img) -> dict[str, Any]:
    return {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": to_jpeg_b64(img)}}


def text_block(text: str) -> dict[str, Any]:
    return {"type": "text", "text": text}


@dataclass
class Run:
    output: dict[str, Any] | None
    subtype: str
    turns: int
    cost_usd: float | None
    usage: dict[str, Any] | None
    text: list[str] = field(default_factory=list)


async def run_agent(
    *,
    content: list[dict[str, Any]],
    system: str,
    model: str,
    effort: str,
    schema: dict[str, Any],
    cwd: Path,
    mcp_servers: dict[str, Any] | None = None,
    custom_tools: list[str] = (),
    builtin_tools: list[str] = (),
    max_turns: int = 30,
    on_text: Callable[[str], None] | None = None,
    on_tool: Callable[[str, dict[str, Any]], None] | None = None,
) -> Run:
    use_subscription()
    options = ClaudeAgentOptions(
        model=model,
        effort=effort,
        system_prompt=system,
        tools=list(builtin_tools),
        allowed_tools=list(builtin_tools) + list(custom_tools),
        mcp_servers=mcp_servers or {},
        permission_mode="dontAsk",
        output_format={"type": "json_schema", "schema": schema},
        # Isolation: no user or project settings, CLAUDE.md, hooks or plugins.
        setting_sources=[],
        # And no claude.ai connectors: without this the account's mail, chat and file tools attach after the
        # first turn, 108 tools and about 103,000 tokens a turn (measured 2026-12-21). Our own mcp_servers stay.
        extra_args={"strict-mcp-config": None, "disable-slash-commands": None},
        max_turns=max_turns,
        cwd=str(cwd),
    )

    async def prompt():
        yield {"type": "user", "message": {"role": "user", "content": content}}

    texts: list[str] = []
    result: ResultMessage | None = None
    async with ClaudeSDKClient(options=options) as client:
        await client.query(prompt())
        async for msg in client.receive_response():
            if isinstance(msg, AssistantMessage):
                if getattr(msg, "error", None):
                    detail = " ".join(b.text for b in msg.content if isinstance(b, TextBlock))
                    if msg.error == "authentication_failed":
                        raise AgentError(f"{LOGIN_HELP} ({detail})")
                    raise AgentError(f"Claude run failed: {msg.error}. {detail}")
                for block in msg.content:
                    if isinstance(block, TextBlock) and block.text.strip():
                        texts.append(block.text)
                        if on_text:
                            on_text(block.text)
                    elif isinstance(block, ToolUseBlock) and on_tool:
                        on_tool(block.name, block.input)
            elif isinstance(msg, ResultMessage):
                result = msg
    if result is None:
        return Run(None, "no_result", 0, None, None, texts)
    return Run(
        output=result.structured_output if isinstance(result.structured_output, dict) else None,
        subtype=result.subtype,
        turns=result.num_turns,
        cost_usd=result.total_cost_usd,
        usage=result.usage,
        text=texts,
    )

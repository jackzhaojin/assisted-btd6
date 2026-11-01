"""A quick glance at the HUD after each round: round, cash, lives, and what screen is up.
Uses a small, fast model so autoplay rounds stay cheap."""

from __future__ import annotations

from typing import Protocol

from PIL import Image

from .agent import prompts
from .agent.sdk import image_block, run_agent, text_block
from .config import Settings
from .models import Hud
from .vision import shrink


class HudReader(Protocol):
    async def read(self, frame: Image.Image) -> Hud: ...


class ClaudeHudReader:
    def __init__(self, settings: Settings):
        self.s = settings

    async def read(self, frame: Image.Image) -> Hud:
        run = await run_agent(
            content=[text_block("Read this screen."), image_block(shrink(frame, 1100))],
            system=prompts.HUD_READER,
            model=self.s.agent.hud_model,
            effort="low",
            schema=prompts.HUD_SCHEMA,
            cwd=self.s.root,
            max_turns=3,
        )
        return Hud.from_dict(run.output)

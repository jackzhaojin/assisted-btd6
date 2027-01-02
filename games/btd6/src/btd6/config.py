"""Settings: config/btd6.toml (shared defaults) overlaid with config/local.toml (this machine)."""

from __future__ import annotations

import tomllib
from dataclasses import dataclass
from pathlib import Path

from .paths import GAME, RUNTIME
from typing import Any

ROOT = GAME
Region = tuple[float, float, float, float]


def _merge(base: dict[str, Any], over: dict[str, Any]) -> dict[str, Any]:
    out = dict(base)
    for key, value in over.items():
        if isinstance(value, dict) and isinstance(out.get(key), dict):
            out[key] = _merge(out[key], value)
        else:
            out[key] = value
    return out


@dataclass(frozen=True)
class GameCfg:
    window_titles: list[str]
    version: str
    grid_rows: int
    neutral_point: tuple[float, float]
    play_button: Region
    hud: Region
    left_panel: Region
    right_panel: Region
    idle_threshold: float
    change_threshold: float
    action_delay: float
    # Calibrated on each machine.
    rect: tuple[float, float, float, float] | None
    idle_template: str | None


@dataclass(frozen=True)
class Keys:
    play: str
    cancel: str
    sell: str
    targeting: str
    upgrade: list[str]
    towers: dict[str, str]


@dataclass(frozen=True)
class AgentCfg:
    model: str
    effort: str
    danger_effort: str
    hud_model: str
    max_turns: int
    view_width: int
    research_during_play: bool


@dataclass(frozen=True)
class AutoplayCfg:
    min_clean: int
    min_clean_danger: int
    min_confidence: float


@dataclass(frozen=True)
class TimingCfg:
    poll_seconds: float
    start_timeout: float
    round_timeout: float
    stall_seconds: float
    mid_round_shots: int
    mid_round_every: float


@dataclass(frozen=True)
class Settings:
    root: Path
    game: GameCfg
    keys: Keys
    agent: AgentCfg
    autoplay: AutoplayCfg
    timing: TimingCfg
    coop_port: int

    @property
    def memory_dir(self) -> Path:
        return self.root / "memory"

    @property
    def data_dir(self) -> Path:
        return RUNTIME if self.root == ROOT else self.root / "data"

    @property
    def local_config(self) -> Path:
        return self.root / "config" / "local.toml"


def load(root: Path = ROOT) -> Settings:
    with open(root / "config" / "btd6.toml", "rb") as f:
        raw = tomllib.load(f)
    local = root / "config" / "local.toml"
    if local.exists():
        with open(local, "rb") as f:
            raw = _merge(raw, tomllib.load(f))

    g, k, a, ap, t = raw["game"], raw["keys"], raw["agent"], raw["autoplay"], raw["timing"]
    return Settings(
        root=root,
        game=GameCfg(
            window_titles=list(g["window_titles"]),
            version=str(g.get("version", "")),
            grid_rows=int(g["grid_rows"]),
            neutral_point=tuple(g["neutral_point"]),
            play_button=tuple(g["play_button"]),
            hud=tuple(g["hud"]),
            left_panel=tuple(g["left_panel"]),
            right_panel=tuple(g["right_panel"]),
            idle_threshold=float(g["idle_threshold"]),
            change_threshold=float(g["change_threshold"]),
            action_delay=float(g["action_delay"]),
            rect=tuple(g["rect"]) if g.get("rect") else None,
            idle_template=g.get("idle_template"),
        ),
        keys=Keys(
            play=k["play"],
            cancel=k["cancel"],
            sell=k["sell"],
            targeting=k["targeting"],
            upgrade=list(k["upgrade"]),
            towers=dict(k["towers"]),
        ),
        agent=AgentCfg(
            model=a["model"],
            effort=a["effort"],
            danger_effort=a["danger_effort"],
            hud_model=a["hud_model"],
            max_turns=int(a["max_turns"]),
            view_width=int(a["view_width"]),
            research_during_play=bool(a["research_during_play"]),
        ),
        autoplay=AutoplayCfg(
            min_clean=int(ap["min_clean"]),
            min_clean_danger=int(ap["min_clean_danger"]),
            min_confidence=float(ap["min_confidence"]),
        ),
        timing=TimingCfg(
            poll_seconds=float(t["poll_seconds"]),
            start_timeout=float(t["start_timeout"]),
            round_timeout=float(t["round_timeout"]),
            stall_seconds=float(t["stall_seconds"]),
            mid_round_shots=int(t["mid_round_shots"]),
            mid_round_every=float(t["mid_round_every"]),
        ),
        coop_port=int(raw.get("coop", {}).get("default_port", 8765)),
    )


def write_local(settings: Settings, rect: tuple[float, float, float, float] | None, idle_template: str | None) -> Path:
    """Persist this machine's calibration. A rect is saved only when given by hand; otherwise
    the game window is found fresh on every run, so moving it is fine."""
    lines = ["# Written by `btd6 calibrate` for this machine. Not committed.", "", "[game]"]
    if rect:
        lines.append("rect = [" + ", ".join(f"{v:.1f}" for v in rect) + "]")
    if idle_template:
        lines.append(f'idle_template = "{idle_template}"')
    settings.local_config.write_text("\n".join(lines) + "\n")
    return settings.local_config

"""Who is thinking. Every harness keeps to `base.Mind`; `open_mind` starts one by name (config/minds.toml)."""

from __future__ import annotations

import shutil
import tempfile
import tomllib
from dataclasses import dataclass

from ..paths import REPO
from .base import Conversation, Done, Line, Mind, MindFailed
from .scripted import ScriptedMind

__all__ = ["Conversation", "Done", "Line", "Mind", "MindFailed", "MindOff", "ScriptedMind", "Spec", "find", "known", "open_mind"]

EFFORTS = ("low", "medium", "high", "xhigh", "max")


class MindOff(MindFailed):
    """This harness is switched off in config/minds.toml, and why."""


@dataclass(frozen=True)
class Spec:
    harness: str
    model: str
    effort: str = "low"

    def __str__(self) -> str:
        return f"{self.harness}:{self.model}:{self.effort}"


def _config() -> dict:
    return tomllib.loads((REPO / "config" / "minds.toml").read_text())


def known() -> dict[str, Spec]:
    return {name: find(text) for name, text in _config()["names"].items()}


def find(name: str) -> Spec:
    """'opus', 'opus:medium' or 'codex:gpt-6.1-terra:low'."""
    names = _config()["names"]
    head, _, effort = name.partition(":")
    if head in names:
        spec = find(names[head])
        return Spec(spec.harness, spec.model, effort or spec.effort)
    parts = name.split(":")
    if len(parts) not in (2, 3) or parts[0] not in _HARNESSES or (len(parts) == 3 and parts[2] not in EFFORTS):
        raise MindFailed(f"'{name}' is no mind. Names: {', '.join(names)}; or harness:model:effort with a harness of {', '.join(_HARNESSES)}")
    return Spec(*parts)


def _claude(spec: Spec, system: str, cwd: str) -> Mind:
    from .claude import ClaudeMind

    return ClaudeMind(system, spec.model, spec.effort, cwd)


def _codex(spec: Spec, system: str, cwd: str) -> Mind:
    from .codex import CodexMind

    return CodexMind(system, spec.model, spec.effort, cwd)


def _antigravity(spec: Spec, system: str, cwd: str) -> Mind:
    from .acp import AntigravityMind

    return AntigravityMind(system, spec.model, spec.effort, cwd)


_HARNESSES = {"claude": _claude, "codex": _codex, "antigravity": _antigravity}


def open_mind(name: str | Spec, system: str) -> Mind:
    """Start a mind in an empty folder of its own; closing it removes the folder."""
    spec = find(name) if isinstance(name, str) else name
    rule = _config().get(spec.harness, {})
    if not rule.get("allowed"):
        raise MindOff(f"{spec.harness} is switched off in config/minds.toml. {rule.get('why', '')}".strip())
    cwd = tempfile.mkdtemp(prefix="assisted-gaming-mind-")
    try:
        mind = _HARNESSES[spec.harness](spec, system, cwd)
    except BaseException:
        shutil.rmtree(cwd, ignore_errors=True)
        raise
    end = mind.close

    def close() -> None:
        end()
        shutil.rmtree(cwd, ignore_errors=True)

    mind.close = close  # type: ignore[method-assign]
    return mind

"""How a round felt. Popping everything is the small win; every leaked life stings a bit more."""

from __future__ import annotations

from dataclasses import dataclass

from .models import Hud


@dataclass
class Feeling:
    reward: float
    lives_lost: int | None
    cash_delta: int | None
    clean: bool
    outcome: str  # cleared | leaked | defeat | victory | unknown
    line: str


def feel(before: Hud, after: Hud) -> Feeling:
    lost = None
    if before.lives is not None and after.lives is not None:
        lost = max(0, before.lives - after.lives)
    cash = None if before.cash is None or after.cash is None else after.cash - before.cash

    if after.screen == "defeat" or after.lives == 0:
        return Feeling(-10.0, lost, cash, False, "defeat", "Defeat. The bloons got through. Time to work out why.")
    if after.screen == "victory":
        return Feeling(10.0, lost, cash, lost == 0, "victory", "Victory! Every round survived.")
    if lost is None:
        return Feeling(0.0, None, cash, False, "unknown", "Could not read lives, so not sure how that went.")
    if lost == 0:
        extra = f", cash {'+' if (cash or 0) >= 0 else ''}{cash:,}" if cash is not None else ""
        return Feeling(1.0, 0, cash, True, "cleared", f"Clean round: every bloon popped (+1.0{extra}).")
    reward = round(1.0 - min(6.0, 0.25 * lost), 2)
    sting = "a scratch" if lost <= 2 else "that hurt" if lost <= 20 else "a big leak"
    return Feeling(reward, lost, cash, False, "leaked", f"Leaked {lost} lives ({before.lives} to {after.lives}), {sting} ({reward:+.2f}).")

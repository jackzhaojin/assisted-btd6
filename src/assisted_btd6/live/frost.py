"""Glacial Trail: every tower but the Ice Monkey turns to ice for two rounds in ten, counted from the round it was placed in.
The player knows the rule from its map notes but not when each tower was placed, so who sleeps when is worked out here. A fact
about the board, like the moving pillars (ride.py); what to do about it is the player's business."""

from __future__ import annotations

FREEZING = {"glacial-trail"}
NEVER = {"ice"}


def asleep(towers, n: int) -> list[str]:
    """Placed while the counter showed N: frozen in N+9 and N+10, then every ten rounds (from guides, 2026-12-25; not measured yet)."""
    return [t.name for t in towers if t.kind not in NEVER and t.since is not None and n > t.since and (n - t.since) % 10 in (9, 0)]


def ahead(towers, first: int, span: int = 4, last: int | None = None) -> str:
    rounds = [n for n in range(first, first + span) if last is None or n <= last]
    return "Frozen solid, by the map's rule: " + "; ".join(f"R{n} {', '.join(asleep(towers, n)) or 'nobody'}" for n in rounds) + "."

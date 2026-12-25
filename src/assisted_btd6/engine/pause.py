"""Short waits that end on time.

When the window of the app that started this process is hidden (the game in full screen, say), macOS naps that app
and everything it started: a 30 ms sleep then takes about 110 ms, and nothing a process can ask for turns it off
(tried 2026-12-25: NSProcessInfo activity, QoS class, taskpolicy). Placing one tower takes thirty such waits, so
placements went from 4 to 20 seconds. So after a sleep that came back late, waits watch the clock instead for a
while, then try a real sleep again. Awake, nothing changes and no processor time is spent.
"""

from __future__ import annotations

import time

LATE = 0.025  # a sleep this much too long means timers are being held back
WATCH = 20.0  # seconds of watching the clock before trusting sleep again
SLACK = 0.15  # held-back sleeps end up to this much late, so a long wait sleeps until this close to its end

_watch_until = -1e9


def pause(seconds: float) -> None:
    global _watch_until
    begin = time.perf_counter()
    end = begin + max(0.0, seconds)
    if begin >= _watch_until:
        time.sleep(max(0.0, seconds))
        if time.perf_counter() - end > LATE:
            _watch_until = time.perf_counter() + WATCH
        return
    if seconds > 2 * SLACK:
        time.sleep(seconds - SLACK)
    while time.perf_counter() < end:
        time.sleep(0)  # returns at once, and lets the other threads run

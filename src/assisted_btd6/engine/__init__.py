"""The control engine: find the game, see it, act on it, and check every action.

Everything here works in game points: (0, 0) is the top-left of the game's content area (below
the macOS title bar) and one point is one pixel of the image the agent sees. Geometry is read
from the system again before every input, never cached, so moving the window or plugging and
unplugging monitors cannot send a click somewhere else. The engine executes and verifies; it
never decides what to build (AGENTS.md rule 1).
"""

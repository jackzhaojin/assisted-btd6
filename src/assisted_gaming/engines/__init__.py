"""Ways to see and touch a game. Each is a pair of eyes and hands behind the same contract and the same gate (contract.py).

mac      a window on this Mac; shares the mouse and the keyboard with the person at the computer
sim      a game that is a Python object in this process; for tests and for our own small games
browser  a page in a browser of its own; needs neither the mouse nor the screen"""

from .contract import Blocked, Engine, Frame, Surface, build

__all__ = ["Blocked", "Engine", "Frame", "Surface", "build"]

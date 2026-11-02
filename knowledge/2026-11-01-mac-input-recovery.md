# Mac input recovery and coordinate mapping

Date: 2026-11-01, local time. This is an observed setup for the Apple Arcade BTD6+ app,
not a general claim that every Mac or game window behaves the same way.

## What happened

- Computer use could see the game but map clicks did not change the screen after a monitor
  change. The previous troubleshooting is preserved in `memory/procedural/skills/ui-safety.md`.
- Quartz reported one active display and a `BloonsTD6+` window at logical coordinates
  `(124, 148, 1440, 932)`. The computer-use window screenshot was 2880 by 1864 pixels.
  The screenshot and input coordinates were therefore on different scales in this setup.
- The Python process launched by Codex reported `AXIsProcessTrusted() == False` before
  Jack granted additional access, and `True` afterward. The Python executable was the
  repository's `.venv/bin/python3`, launched through `uv` by the Codex desktop process.
  This confirms a permission change, but does not by itself establish the cause of every
  earlier computer-use click failure.
- With the game raised and Python trusted, `PyAutoGuiControls` clicked the Monkey Meadow
  tile using logical screen coordinates `(491, 400)`. The difficulty screen appeared.
  A click on the saved-game disk icon opened the existing ABR game; selecting the Alchemist
  and pressing Space also worked. Each result was checked in a new game screenshot.
  A click on the blue saved-game banner did not open it; the disk icon did.
- The saved game was at round 8, with Sauda, an Alchemist and a Dart Monkey. We started
  that round, then Jack asked us to stop and navigate to Team Goals. Do not infer a game
  result or team-goal progress from this control test.

## How to reproduce safely

1. Ask Jack to grant macOS Accessibility access to the relevant Codex/Python process if
   the trust check is false. Do not change security permissions on his behalf.
2. Check trust without prompting:

   ```python
   import ctypes
   lib = ctypes.CDLL('/System/Library/Frameworks/ApplicationServices.framework/ApplicationServices')
   lib.AXIsProcessTrusted.restype = ctypes.c_bool
   print(lib.AXIsProcessTrusted())
   ```

3. Inspect a fresh screenshot and find the current BTD6 window. Derive the target as a
   fraction of that window, then convert with `window.rect.point(x, y)`. Do not reuse
   these absolute coordinates after a display or window change.
4. Raise the game with computer use when needed. Use the game's verified foreground check
   and PyAutoGUI with its fail-safe enabled. Test one low-risk action and inspect a fresh
   screenshot. Stop if the screen or pointer does not respond as expected.

The guarded Python path used in this session was:

```python
from assisted_btd6.screen import find_window, focus
from assisted_btd6.controls import PyAutoGuiControls

window = find_window(['BloonsTD6+'])
if window is None:
    raise RuntimeError('Game window not found')
controls = PyAutoGuiControls(lambda: focus(window))
# x and y are freshly determined fractions of the current window.
controls.click(*window.rect.point(x, y))
```

The mouse can be moved to a screen corner to trigger PyAutoGUI's fail-safe. These manual
clicks are an input method, not a scripted build order. Never use the method to spend
account currency, make purchases, change settings, or enter public or competitive modes.
If Jack is navigating or demonstrating, leave his mouse and keyboard alone.

## Remaining limits

Foreground activation did not always work until the game was explicitly raised. A trusted
process and a foreground app do not prove that every click landed or that a placement was
valid. Verify each action visually. The automated harness has not yet been validated in a
real game with this setup, and its calibration and per-round capture need separate testing.

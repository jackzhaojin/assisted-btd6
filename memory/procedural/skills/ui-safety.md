# Skill: UI safety

- One deliberate click per call on any store, skin, hero-unlock or purchase screen. Take a screenshot after each click. Never batch clicks while a price or Unlock button is on screen. (2026-11-01: batched back-out clicks bought a 2,500 Monkey Money skin.)
- Monkey Money, Trophies, real money and paid Continues are never spent without Jack's explicit yes in chat. Event candy and free chests: Jack says always collect them.
- The back arrow sits at the top-left of the game window. Locate it in a fresh capture every time: an earlier note gave it as absolute screen coordinates, and those were wrong as soon as the window or the monitors changed (2026-11-02). Pages without it (Collection Event after a win) close only through their own controls.
- Escape with nothing selected opens the pause menu in a game. Close it with Continue (green button, centre-right), never by pressing Escape again.
- After a win, press Next once, then read the popup (Home, Review Map, Freeplay). More clicks can wander into event pages.
- The placement ghost sometimes freezes after Jack uses the mouse; if the ghost does not follow a mouse move, stop and tell Jack rather than guess-clicking a $500 tower.
- Never move the mouse while Jack is showing something; wait until he says to take control.

## Clicks ignored after a monitor change (2026-11-02)

- Symptom: the game shows in screenshots and Escape (keyboard) still works, but every mouse click is ignored, and screenshots say a "(name withheld)" process owns the window. One click was even refused as landing on the desktop shell.
- Things tried that did not fix it: request_access again, open_application, switch_display, mouse_move before click, double click. Keyboard keys do work (Escape backs out of a screen).
- What to do: stop and ask Jack to put the game back in full screen on one monitor, or click once in the window himself. Do not keep retrying clicks.

## Follow-up: Python control worked after access was granted (2026-11-01 local time)

- Jack granted more Accessibility access. A fresh Python trust check changed from false to true; a guarded PyAutoGUI click using current logical window coordinates opened Monkey Meadow. The saved-game disk icon, tower selection and Space also responded. This is evidence for the Python path, not proof of the cause of every earlier failure.
- The screenshot was twice the logical window dimensions on this Mac. Recalculate from the current window and screenshot; do not reuse old absolute coordinates. See `knowledge/2026-11-01-mac-input-recovery.md` for the exact check and procedure.
- Raise the game and verify the foreground before input, inspect the result after each action, and stop if it does not respond. Let Jack navigate without moving the mouse or sending keys.

## Working input path on the Mac (2026-11-02, confirmed)

- The cause was the computer-use full-screen overlay: a transparent window (layer 1000, whole screen) that swallowed clicks. Release full-screen control, then click from Python.
- Needs Accessibility and Screen Recording granted to the `claude.app` (lowercase, under Application Support/Claude/claude-code) that runs the shell. Check with `AXIsProcessTrusted()` and `CGPreflightScreenCaptureAccess()`.
- Loop: `Screen(window.rect).grab()` to a PNG (downscale to 1100 wide), read it, then `PyAutoGuiControls.click(rect.left + x*f, rect.top + y*f)` with f = rect.width / 1100. Raise the game first with `osascript -e 'tell application "BloonsTD6+" to activate'` (System Settings and the Claude app steal focus).
- Hotkeys sent with pyautogui.press did not place towers; clicking the tower card, hovering the spot (two small moves), then clicking worked every time.
  - Contradicted 2026-11-03 by the transcript forensics: of 64 tower-hotkey presses, every one with enough cash and nothing blocking armed a ghost, as long as a cursor move followed the key. The failing case was the hero key U, which only selects a hero that is already placed. Place an unplaced hero from its card; place other towers by hotkey, then a settle move, then a check, then a click.

## Clicks landed 271 pt off after a monitor was unplugged (2026-11-02 co-op)

- Jack unplugged the primary monitor mid-session. Afterwards a click aimed at the game's co-op icon opened the macOS Focus menu in the menu bar (271 pt too high, the height difference between the two remaining screens), drags hit the desktop and made Finder frontmost, and a scrolled tower list turned a Benjamin drag into a Boomerang. No cash was sent to Jack. The same class of failure happened on 2026-11-01, so writing the lesson down did not prevent it.
- Rules until the control engine replaces this path (knowledge/2026-11-03-control-engine-redesign.md):
  - Stop after the FIRST miss. Release control and tell Jack; do not keep clicking.
  - Never reuse absolute screen coordinates, from memory or from an older screenshot. After any monitor or window change, re-read the window bounds and check the mapping with a mouse move and a read-back before any click.
  - Never click a coordinate read from a window-only capture as if it were a full-screen frame position. The two frames have the same width but different scales and origins.
  - Release computer-use full-screen control before sending input from Python: its overlay swallows clicks.

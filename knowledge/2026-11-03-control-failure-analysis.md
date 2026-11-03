# Control failure analysis: why the agent could not click (2026-11-01 to 2026-11-02)

Date: 2026-11-03. Sources: the Claude Code session transcript
`~/.claude/projects/-Users-jackjin-dev-jackzhaojin-assisted-btd6/3d45c58e-9717-4391-a8cb-84ea90d177e1.jsonl`
(32,570 lines, Nov 1 18:43 to Nov 2 23:28 EST, cited as T:Lnnnn), its saved screenshots, the repo code,
and read-only probes on this Mac (macOS 26.5.1, Apple M4). A forensics workflow pulled every
computer-use action and harness command out of the transcript. Its scripts and the full incident
list (43 entries) were kept in the session scratchpad, not in the repo. The redesign this analysis
feeds is [2026-11-03-control-engine-redesign.md](2026-11-03-control-engine-redesign.md).

## What happened on the co-op night (2026-11-02, 23:15-23:28)

Jack hosted a private co-op game on his main account and asked the agent to place Benjamin and the
free Dart Monkey on Jzyi1, then send him as much cash as possible. The agent sent nothing.

- 23:18:56 and 23:19:08: clicks on the cash panel's X made the desktop shell frontmost; the
  Benjamin drags were refused (T:L32040, L32065).
- 23:19:02-23:19:20: consecutive screenshots showed the game window at three positions with no move
  command. A drag planned from one of them made Finder frontmost.
- 23:20:19: the agent moved the window to the laptop screen with the game's Window menu.
- 23:20:28: a drag that started on the Benjamin card scrolled the tower list and placed a Boomerang
  Monkey ($165) instead (T:L32198). Escape then opened the pause menu, and a "Send Train: $2500"
  prompt appeared; it was declined.
- 23:23:20: background `app_click` was refused because the Unity canvas has no accessibility
  elements.
- 23:23:30 and 23:23:42: coordinates read from the window-only capture (1372x888 frame) were clicked
  in the full-display frame (1372x891). Same width, different scale and origin, so nothing opened.
  Jack: "why do you keep clicking on the outside of the window?"
- 23:23:50: a click aimed at the co-op player icon in a fresh laptop-screen screenshot opened the
  macOS Focus menu in the menu bar instead. x was right; y was 271 pt too high, which is exactly
  1440 - 1169, the height difference between the DELL (main) and the laptop screen. Jack had
  unplugged the primary Odyssey monitor shortly before.
- 23:28: after the layout settled, four mouse-move probes were read back with Quartz
  `CGEventGetLocation`. Three landed within half a point of the target. The first landed on the DELL;
  Jack was active in the game at the time, so it may have been his mouse.

Which mechanism produced the 271 pt shift is not proven. A stale display layout inside the
computer-use tool after the unplug fits, as does a flip using the wrong screen height. The menu bar
showed BloonsTD6+ as active both in the bad frame and in the later good one, which weakens the
"wrong key-window screen" explanation.

## It had happened before

On 2026-11-01 21:32-22:20, after Jack switched monitors, 33 clicks and drags did nothing while the
keyboard still worked. The cause there was the computer-use full-screen overlay: a Claude window at
layer 1000 covering the screen swallowed clicks (T:L9312, L9326). The lesson was written into
[2026-11-01-mac-input-recovery.md](2026-11-01-mac-input-recovery.md) and
`memory/procedural/skills/ui-safety.md`, but nothing in code enforced it, so the next monitor change
broke control again.

## Scale of the problem

- 1,547 computer-use batches carried 2,397 clicks, 232 drags and 793 key presses, plus 3,269 fixed
  waits (4.1 hours of scripted sleep). 407 batches sent 3 or more inputs before looking; 261 had 10
  or more actions.
- The scratch harness `t.py` ran 1,036 times (2,022 clicks, 195 drags).
- The repo's own harness (`btd6 play`) never played a real game: its SDK calls failed with an expired
  login, and on this Mac it stops at the focus check and the missing idle template.
- Cost, estimated from timestamps: about 2 to 2.5 hours of play lost out of about 15 hours, about 1
  hour of Jack's hands-on time, about 42 of 215 user messages about control, about 20 physical
  takeovers (8 forced by control failures), and two lost games with a control cause.

## Failure classes

| Class | Count | Root cause |
|---|---|---|
| Invalid or unverified placement | 25 | No check of the ghost or range circle before committing, no check after (cash, panel), so misses surfaced late |
| Foreground focus lost | 15 | `screen.py:136` uses `NSApplicationActivateIgnoringOtherApps`, which macOS 14+ ignores; Jack's chat typing and system prompts took key focus |
| Pause menu or gear opened by mistake | 12 | Escape with nothing selected pauses; the panel X and the gear share a spot; panel state was never checked |
| Click landed off the game (desktop, Finder, menu bar) | 11 | Target computed from a screenshot whose window position or display mapping no longer matched |
| Menu navigation misclick | 8 | Multi-click batches with fixed waits ran across screen transitions (once onto the Contested Territory island) |
| Window moved, coordinates stale | 7 | Absolute screen coordinates reused across captures; window moved by Jack, by display changes, by the Window menu |
| Wrong tower card | 6 | Card positions assumed fixed, but the shop list scrolls and shifts after placements |
| Computer-use mode conflicts | 5 | Background clicks refused by Unity; full-screen mode adds an overlay and locks |
| Tool call mistakes | 5 | Raw low-level tool surface (bad enum, wrong identifiers, scroll sign) |
| Permission hurdles | 4 | Approval prompt on another monitor; Accessibility and Screen Recording granted per binary |
| Shared cursor with Jack | 4 | One cursor and one key focus; Dartlings aim at the cursor; chat typing steals focus |
| Upgrade panel on the other side | 3 | Upgrade clicks at fixed positions; the panel opens opposite the tower (one game lost at round 38) |
| Game state not observable | 3 | Speed, Auto Start and idle cash not read, so $10k-38k sat unspent |
| Display mapping wrong after a monitor change | 2 episodes | Overlay on Nov 1; 271 pt shift on Nov 2 |
| Coordinate frames mixed | 2 | At least six frames in play (CG points, 2x pixels, window capture, per-display captures, zoom crops, 1100-px thumbnails) |
| Currency at risk near purchase screens | 2 | A blind back-out batch bought a 2,500 Monkey Money skin (Nov 1); the Send Train prompt (Nov 2) |
| Stale capture | 1 | A 5-hour-old image read as current after a helper failed silently |

## Defects found in the repo harness (read-only audit)

- `screen.py:68-84` finds the window once by title substring; "BTD6" also matches an editor window
  titled `assisted-btd6`. The rect is frozen for the session (`cli.py:31-41`, `game.py:48-50`), and
  nothing handles display changes.
- `screen.py:87-93` assumes 16:9, but the BTD6+ window is a 32 pt title bar over 1440x900 pt of 16:10
  content, so the title bar stays in the "game rect" and grid row A sits on the close and zoom buttons.
- `screen.py:182-197` captures a screen region with `screencapture -R` (about 200 ms, and whatever
  covers the game is in the frame). Window-only capture by window id takes 12-20 ms and ignores
  occluding windows.
- `controls.py` uses pyautogui: the fail-safe corners are only those of the main display (the DELL),
  computed at import, so flinging the mouse into a corner of the laptop screen where the game runs
  does not stop it (a gap against AGENTS.md rule 6). Clicks have no hold time, and moves shorter than
  0.1 s teleport.
- `game.py`: `sell`, `target`, `click`, `press` and `start_round` always report success; `place`
  judges success by a pixel change that a projectile can cause and that Nudge mode turns into a false
  success; the panel check overlaps the always-visible shop.
- `config/btd6.toml` binds the hero to U, but U only selects a hero that is already placed.

## Root causes

1. No single coordinate model. Window and display geometry was not re-read right before each input,
   and nothing checked that the point under the cursor belonged to the game.
2. Open-loop input. Long blind batches with fixed sleeps and no check after each action.
3. Contested focus and cursor, with an activation call that no longer works on macOS 14+.
4. The computer-use tool was never designed for a Unity game: background clicks are refused and
   full-screen mode overlays the screen.
5. Game state the agent could not see (speed, Auto Start, cash, which panel is open).
6. Lessons were recorded as notes but not enforced in code.

## Facts that make an engine possible

- Python run from Claude Code's Bash has Screen Recording, Accessibility (post events) and Input
  Monitoring through the claude CLI's identity (verified with the `CGPreflight*` checks).
- Window-only capture by id (`CGWindowListCreateImage`) works at runtime on macOS 26.5.1, at
  2880x1864 px in 12-85 ms, even with other windows on top. It is obsoleted in the macOS 15 SDK;
  ScreenCaptureKit is the long-term path.
- Re-reading the display layout and the window bounds costs under 0.5 ms, so it can happen before
  every input.
- Apple Vision OCR reads lives, cash and round from the HUD strip in about 30 ms.
- Tower hotkeys armed a placement ghost every time cash allowed, as long as a cursor move followed
  the key (64 presses checked). The earlier belief that hotkeys do not place towers came from the hero
  key alone.

# Control engine redesign: verified input for BTD6+ on the Mac

Date: 2026-11-03 (built overnight, 00:20-02:30 EST, with Jack asleep and his go-ahead). Why it was
needed: [2026-11-03-control-failure-analysis.md](2026-11-03-control-failure-analysis.md) (43
control failures in two nights, the 271 pt misclick after a monitor unplug). The fuller v2 design,
written by a judge panel of three independent proposals plus adversarial review, is
[2026-11-03-control-engine-v2-design.md](2026-11-03-control-engine-v2-design.md); this note says
what exists now, what was measured, and what is still to do.

## Result

The engine in `src/assisted_btd6/engine/` played a full game: In The Loop, Easy, from the home
screen through Victory with 200/200 lives. That was 8 towers (each placed with `near`, verified),
28 upgrades (each verified from the panel's tier pips), 3 abilities and a free restart through a
confirm dialog, with no misclicks, no Powers and no Insta Monkeys. Every decision (tower, spot,
path, timing) came from the agent; the engine executed and checked.

A second game, Spa Pits Easy (stone, cobblestone track and teal pools), was also won through the
engine, narrowly (about 20/200; a thin test build). It is where the circle-colour validity check
failed over water and was replaced by the ghost-outline check, and where `validity` confirmed that
the cobblestone between the pools is all track.

Two more wins came after the fixes below, both with the game in its Window > Fullscreen mode
(macOS native full screen: 1800x1130 real, the engine still working in 1440x900 game points): Workshop, Easy, 200/200 (an
expert map that needed Jack's help the day before) and Tree Stump, Easy, 200/200.

It also kept working when the game window was moved to the other monitor (the DELL, 1x scale,
different global coordinates) and back to the laptop screen (2x) in the middle of the game, with
no recalibration.

## Architecture (as built)

```
Claude Code session --MCP stdio--> btd6-mcp (engine/mcp_server.py) --+
shell / scripts ------------------> btd6e <cmd> (engine/cli.py) -----+--unix socket--> btd6e serve
                                                                                      (one long-lived Engine)
btd6 play (SDK harness) ---------> engine/harness.py EngineGame (same interface as game.Btd6)
Engine (core.py)
  look -> capture.grab: ScreenCaptureKit window capture (legacy CGWindowListCreateImage, then
          `screencapture -l` as fallbacks), title bar cropped, 1 px = 1 game point; a machine-wide
          capture lock (data/engine/capture.lock) so only one process captures
  verbs -> gate (gate.py) before every event -> inputs.Hands: CGEventPost at the HID tap,
           private event source stamped with MARKER, keys and clicks held for frames
  presence.Watcher: listen-only session event tap on its own thread
  presence.KeyGuard: active key tap, armed only after the engine itself brings the game forward
perceive.py  OCR (Apple Vision), screen classes, HUD, danger words, never-click spots,
             held-tower X, play state (idle/normal/fast), speed, the UPGRADES button
actions.py   place, upgrade (tier pips), sell, select, panel reading
placement.py hold a tower, probe spots by the ghost's outline, place_near, validity
coop.py      co-op cash panel: partner rows, send_cash verified by both wallets
geometry.py  displays, the game window, content rect, hit tests (window list and accessibility)
```

- **One process owns capture and input.** `btd6e serve` holds the Engine; the CLI and the MCP
  server are clients over `.btd6-engine/engine.sock`. This is also required by macOS: on this Mac
  two processes capturing at once stall each other (the legacy call and ScreenCaptureKit alike,
  measured), and the presence tap has to run continuously between commands. A second process that
  tries to capture gets CaptureBusy instead of hanging.
- **Coordinates.** The agent works only in game points: a fixed 1440x900 frame for the game area,
  whatever the window's real size (windowed at the 1440 setting it is exactly that; in fullscreen on
  the laptop the area is 1800x1130 and frames are scaled to 1440x900). Every input event recomputes
  its global point from the window bounds read at that moment and scales it. There are no stored
  screen coordinates anywhere, and every measured position (cancel X, pips, buttons) holds in any
  window size. In fullscreen the window has no title bar (the 32 pt strip is a separate window that
  slides in), which the content-rect code now recognises from the window's own aspect.

## The gate (checked before every input event, fail closed)

1. No STOP file (`.btd6-engine/STOP`).
2. No input from a person or another program in the last 1.5 s (event tap: events with no source
   pid, or another pid, and without the engine's marker). Activation needs 5 s.
3. The window and the display layout are exactly as they were when the action was planned.
4. The game is the frontmost app and owns the menu bar (NSWorkspace, run loop pumped).
5. The point is inside the content area (inset 3 pt), on an active display, the game window is
   topmost there in the window list (the Dock's invisible full-display window excepted), and the
   accessibility element at the point belongs to the game's pid.
6. For keys: no modifier held (Shift+number fires Powers).
7. After the cursor arrives and before the button goes down: the cursor is where the engine put it.
8. After the engine itself brings the game forward, the key guard drops a person's key presses that
   would go into the game and hands the focus back to the app they were in, until they click inside
   the game. Tested with a stand-in process: the keys were dropped (no ghost armed) and the focus
   went back to Claude; after a click in the game, keys passed through.

## Deterministic tools (no model call)

- **Placement probe.** Hold the tower (hotkey, or the card for the hero), move the ghost, and compare
  with a frame taken before arming. The game outlines the ghost in white on a spot it accepts and
  in red on one it refuses: valid ghosts add 0 red and about 800-890 white pixels in a 100x105 box,
  refused ones add 870-1180 red and under 260 white (measured on In The Loop's autumn ground and
  on Spa Pits' stone, cobbles and teal pools, for a Dart and a Monkey Sub). The circle's colour
  (green/red ratio shift) is only the tiebreaker: a valid grey circle over teal water shifts it as
  much as a red one (+0.16), which first misread a Sub in a pool as refused. A probe takes about 100 ms.
- **`near(tower, x, y)`**: probe the asked point, then 12 directions at radius 16, 32, 56 and 96
  until one is valid, bisect each valid direction back toward the asked point, confirm with a slower
  look, commit, verify. Typical: 2 probes when the asked point is valid, 23-29 probes (3-4 s) when it
  had to slide off the track. Asking for a Dart on the track at (300, 500) placed it at (260, 504),
  touching the track edge. On Spa Pits a Sub asked for on the track (455, 420) went into the
  nearest pool at its edge (405, 420, 44 probes), and a Dart asked for on the track went onto the
  stone strip beside it (28 px, 32 probes).
- **Verification**: held tower = red cancel X at (1194, 134) (697 red pixels held vs 0-1 not); tower
  panel tiers from the green pips (x 14-36, path bands at y 372, 497, 622; +900 for right panels);
  play button: one white shape = idle, two arrows = running, arrow glow red-channel mean 126 normal vs
  156 fast; panel name and sell value by OCR; cash by OCR of the HUD strip at 2x.
- **Never-click spots**: labels such as UNLOCK LEVEL (hero level-up), Continue? on the defeat screen
  (Monkey Money), BUY, SEND TRAIN, QUICK MATCH, INSTA, USE POWER; each label's box grown 40 pt sideways
  and 90 pt up and down so the button under or over the label is covered. Danger words on menu screens
  (STORE, MONKEY MONEY, CONTESTED TERRITORY, RACE, BOSS EVENT, ...) block all clicks by label.

## Measurements behind it (this Mac, macOS 26.5.1, M4)

| Fact | Value |
|---|---|
| Display layout read, window bounds by id, hit test | under 0.5 ms; accessibility owner 1-30 ms |
| Window capture (CGWindowListCreateImage) | 15-25 ms nominal, 55-95 ms Retina; 330 ms via `screencapture -l` fallback |
| OCR (Vision, accurate) | about 100-300 ms full frame, 30 ms HUD strip; first call 1.2 s |
| Server round trip for `look` | about 0.3 s (two OCR passes); per-process CLI 0.6-1.1 s |
| Event tags in a listen-only session tap | engine events carry its pid (field 41) and MARKER (field 42); hardware events carry 0/0 |
| HID idle timer | reset by any real cursor motion, the engine's included; unusable alone |
| Activation from the background with Claude.app frontmost | `open -b com.ninjakiwi.bloonstd6plus` worked 6/6 (nobody typing) |
| Legacy capture in a second process | hangs (indefinitely) while another process captures; works again once it exits |
| ScreenCaptureKit (SCScreenshotManager) from Python | 38-74 ms for the full 2880x1800 window, also with the Claude window on top, once the calling thread spins its run loop (blocking on an event deadlocks: the first attempt never returned) |
| Two processes capturing at once | both stall (legacy and ScreenCaptureKit); hence the capture lock |
| Capture order now | legacy first (18-30 ms at 1x, 59-93 ms full in fullscreen; safe under the lock), ScreenCaptureKit second (40-110 ms), `screencapture -l` last; PIL's raw BGRX decoder for the pixels |
| Timers after posting a key | a process that has posted a keyboard event gets its timers fired about 100 ms late (sleep(0.05) took 140 ms, captures 3x slower, a probe 600 ms) until it holds an `NSProcessInfo` activity (UserInitiated, LatencyCritical); the engine now begins one before its first key. Raw key events built without `CGEventCreateKeyboardEvent` also avoided it |
| pyobjc lazy loading | not thread safe: two threads resolving a Quartz name at once raised KeyError and killed the presence tap thread; names are now resolved before the tap threads start, callbacks catch errors, and a dead watcher reports not alive |
| Placement probe | about 0.2 s (nudge 10 ms, two 30 ms captures, settle waits); a typical `near` 2-26 probes |
| Hotkeys | tower keys arm a ghost once the cursor moves over the map; U selects a placed hero only; Y is Glue Gunner |

## Tests

- `tests/test_engine.py` (25 tests): title bar and fullscreen geometry, monitor and window changes,
  negative display origins, every gate refusal (outside, covered by Control Center, owned by the
  Dock, a person, a move), and the detectors on crops of real frames in `tests/fixtures/engine/`
  (held X, idle/normal/fast button, 0-2-0 pips, red vs valid ring, never-click around the hero
  level-up and the paid Continue, the ghost outline on water and stone, the co-op partner row read
  from a real co-op frame, and the screen classes: victory card, rewards popup, defeat, confirm).
- Live checks done overnight: move to the DELL and back mid-game; a foreign mouse event blocks input
  for 1.5 s and names the pid; the STOP file blocks; clicking the hero level-up and tapping
  "Continue?" on the defeat screen are refused; upgrades refuse on the hero; tap falls back to the
  icon above a label; the full game.

## Known limits and next steps

- **Placement cost** is reported as cash before and after; mid-round income makes the difference
  smaller than the price. Upgrades report the price printed on the panel.
- **Track learning** (`track.py`) from frame motion is experimental: on In The Loop the falling
  leaves, water and trees moved as much as the bloons. Better: intersect motion with the ground the
  game refuses (probed), or track bloon blobs. Coverage scoring stays advisory (it must not choose
  spots on its own; AGENTS.md rule 1).
- **Co-op cash sending** (`btd6e send --times N`, MCP `send_cash`) is built and its panel reading is
  tested on the real co-op frame from 2026-11-02, but no press has been made in a live co-op game
  yet. First co-op night: open the coin tab once by hand if the engine's button click misses, then
  send one press and check both wallets.
- **SDK harness.** `btd6 play` on the Mac now builds `EngineGame` (smoke-tested live: cell placement,
  verified upgrade, Escape refused with nothing selected, round end seen from the Play button). The
  old `screen.py`/`controls.py` path remains for Windows; deleting it waits for Jack (below). The
  harness's per-round HUD glance no longer calls a model on the Mac: `EngineHudReader` reads round,
  cash, lives and the screen locally (`btd6 hud` printed "round 1/40, $850, 200 lives
  (between_rounds)"). A `btd6 play` run on the real game got through setup and the HUD to its first
  thinking step and stopped there because the terminal claude CLI's login has expired; a whole game
  with the model deciding needs Jack to log in again (`claude`, then /login).
- **Validated window modes:** windowed on the laptop (2x) and on the DELL (1x), and macOS native full
  screen on the laptop (the game's Window > Fullscreen: AXFullScreen true, its own Space, other
  windows on that display go offscreen; 1800x1130 under the visible menu bar, title bar as a separate
  32 pt strip). Workshop and Tree Stump were won in it.
- **Key guard limits.** It runs inside the engine server, so it protects only while the server runs,
  and the first key of a burst can race the focus hand-back (it is dropped either way). Modifier
  changes pass through so the system's modifier state stays consistent.

## Waiting for Jack (from the v2 design review)

- Hooks: `.claude/settings.json` PreToolUse hooks and permission rules so an interactive session
  cannot drive the game around the engine (raw computer-use clicks, ad-hoc CGEvent scripts). Not
  added: it changes how every session in this repo works, so it needs his OK. Open question E14:
  whether hooks still hold in bypass-permissions mode.
- The keyboard guard is built and ON: it arms only when the engine itself brings the game forward and
  disarms at his first click in the game. It intercepts his keystrokes in that window, so he may
  want it off; it is one line in `focus.ensure_front` (do not pass `guard`).
- Naming: the MCP server is registered as `btd6engine` in `.mcp.json`; the design suggests `btd6`.
- Memory wording: `ui-safety.md` still says account currency is never spent "without Jack's explicit
  yes in chat"; the design asks to drop that approval path entirely (rule 3 has no exception).
- The Windows harness code: delete, or move to a legacy folder.
- Placement rule 1, read strictly or not: `near` (kept) and `validity` (kept as a read-only
  diagnostic) versus probe-only tools where the agent always makes a second `place` call.

## Decision on "scripted placement"

The adversarial safety review argued that `near` and `validity_map` choose spots and so break rule 1.
Jack asked for exactly this tool ("moving mouse by pixels and then seeing the color changes ... that
should be a tool"). The line kept here: the agent chooses the tower and the point it wants; `near`
returns the legal pixel closest to that point and says how far it moved. Anything that would rank
or choose spots for the agent (coverage scoring) only reports, never commits. `validity` is the
same: it shows where a tower would fit and never places. The v2 review accepted deleting
`validity_map`; it is kept here as a read-only diagnostic until Jack decides.

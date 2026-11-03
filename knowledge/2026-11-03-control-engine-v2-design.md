<!-- Written 2026-11-03 by a design workflow: three independent proposals (reliability, agent
experience, platform robustness), a judge that scored them against the 43-incident failure record and
synthesized the winner (reliability, 8.1/10) with grafts, three adversarial reviews (macOS
correctness, safety and project rules, incident replay), and a final editor that accepted 57
objections and rejected 6. It is a design, not a description of the code. What exists today, what
was measured, and where the code deliberately differs (for example the read-only `validity` verb,
kept as a diagnostic that never places) is in 2026-11-03-control-engine-redesign.md. -->

# Control engine v2 for assisted-btd6

Status: final design, 2026-11-03. Save it as `knowledge/2026-11-03-control-engine-v2-design.md`, the name that `knowledge/2026-11-03-control-engine-redesign.md` already links to. It replaces the computer-use and `t.py` play path and the action half of the old harness. It also reshapes the untracked prototype in `src/assisted_btd6/engine/` rather than starting over: that prototype (`btd6e serve`, `btd6-mcp`) has already won In The Loop on Easy at 200/200 lives with no misclicks, and it kept working when the window moved between the DELL and the laptop mid-game.

**The rule the engine enforces.** An input event goes out only when the engine can show that all of these hold:

- it lands in the BTD6+ content area;
- the display layout and the screen are still what the agent decided from;
- Jack is hands-off;
- nothing is latched.

If any of these cannot be shown, the event is not sent. Every report lists exactly which events went out.

The engine executes and verifies. It never chooses towers, areas, paths, targets, timing or retries (AGENTS.md rule 1). It has no code path that spends account currency or approves a spend. Nothing the agent can call clears a stop.

---

## 1. Goals and non-goals

### Goals

1. **Every input event is gated per event**, using live geometry, a hit test, the key app, Jack's presence, the latches and policy. Only mouse-up and key-up are exempt, because they release what is already held.
2. **Survive display, resolution and window changes without Jack's help.** The engine notices the change, waits for it to settle, finds the window again, measures it, runs a self-test and resumes. The input that tonight's monitor unplug made impossible is the acceptance test.
3. **Every action ends with a verdict and evidence.** `blocked` means nothing was sent. If something was sent, the verdict says so.
4. **Jack can always stop it**, from the Mac (corner, chord, STOP file, CLI) or remotely (interrupting the session). A stop survives restarts. Only Jack, physically at the Mac, can clear it.
5. **The code enforces the safety rules:**
   - no account-currency path;
   - no competitive or public modes;
   - no hero level-ups;
   - Jack's typing never lands in the game because the engine stole focus.
6. **One engine, one tool table, two hosts:** interactive Claude Code over MCP, and the autonomous SDK harness. Observations are text first and the image budget is bounded.
7. **Build on the prototype that works.** Port it behind the new interfaces and keep `btd6e` usable until the new engine reproduces the full-game result.

### Non-goals

- **Choosing anything about play.** That includes ranking spots by track coverage or picking a point the agent did not name, except the agent-opted `snap_px` radius in section 10.
- **Changing settings.** The engine does not touch game settings, system settings, the game's resolution or the user's Focus modes.
- **Taking focus through private SPI by default.**
- **Background input** (`CGEventPostToPid`), until E12 shows it works for letter keys.
- **Defending against a program written on purpose to forge hardware input.** The threat model is mistakes, races and an agent working around a block. Section 9.6 covers the agent part.
- **Windows.** This is contingent; ask Jack (section 12).

---

## 2. What failed and why

### 2.1 Failures (43 incidents over about 15 h)

**Volume of blind input:**
- 1,547 computer-use batches sent 2,397 clicks, 232 drags and 793 keys, plus 3,269 fixed waits (4.1 h of sleep).
- 407 batches sent 3 or more inputs without looking.
- `t.py` ran 1,036 times.

**Cost:** about 2-2.5 h of play lost, about 1 h of Jack's hands-on time, about 42 of 215 user messages spent on control, and about 20 physical takeovers (8 forced by control failures).

| Class | Count | Root cause |
|---|---|---|
| Invalid or unverified placement | 25 | open loop; pixel-diff "verification"; Nudge pinning |
| Foreground focus loss | 15 | cooperative activation; IgnoringOtherApps has no effect; Jack typing |
| Pause or gear misfire | 12 | Esc and close-X clicks with nothing held |
| Click off target (desktop, Finder, menu bar) | 11 | stale geometry; no hit test |
| Menu navigation misclick | 8 | blind multi-click menu batches |
| Window moved, stale coordinates | 7 | coordinates frozen at capture time |
| Wrong tower card | 6 | the card list shifts |
| Overlay and mode conflicts | 5 | the computer-use overlay at layer 1000 swallowed 33 clicks |
| Tool API misuse | 5 | untyped tools |
| Permission hurdles | 4 | wrong TCC identity |
| Shared cursor with Jack | 4 | no presence detection |
| Upgrade panel side | 3 | fixed panel coordinates |
| Unobservable state | 3 | speed, auto start and idle cash |
| Display mapping after a monitor change | 2 episodes, about 45 clicks | the 271 pt click onto Control Center's Focus item |
| Coordinate frame mixing | 2 | window-capture coordinates sent in the display frame |
| Currency spend near purchase UI | 2 | one real: a 2,500 MM skin bought by a blind back-out batch |
| Stale capture | 1 | a 5 h old `g.png` |
| Fail-safe gap | latent | pyautogui watched only the main display's corners |

The common cause: input was planned from a picture and sent later, with no truth source at send time for geometry, focus, presence or screen. Lessons were written to memory, and nothing in code enforced them.

### 2.2 Measured facts the design rests on (this Mac, macOS 26.5.1, M4)

**Displays and the window:**
- Displays now: the DELL is main at CG (0,0,2560,1440), scale 1. The built-in is at (0,1440,1800,1169), scale 2.
- Menu bars are Window Server `Menubar` windows at layer 24: (0,1440,1800,39) and (0,0,2560,30).
- The Dock owns a layer-20, alpha-1 window named `Dock` that covers the whole display hosting the Dock, here (0,0,2560,1440). Clicks pass through it; the prototype's `window_at` already skips it.
- The game is 1440x932 pt with 1440x900 content. The title bar was 32 pt by row scan; one capture suggested 28, so it must be measured.
- AXPosition can be set; AXSize cannot. Unity restores an absolute stored window position at launch.

**Timing:**
- Geometry reads take under 0.5 ms; a window-list hit test about 1 ms; the AX owner at a point 1-30 ms.
- Window capture by id (`CGWindowListCreateImage`): 15-25 ms nominal, 55-95 ms at Retina resolution. It hangs indefinitely in a second process while another process is capturing. `screencapture -l` takes about 330 ms. The ScreenCaptureKit image call from Python did not return within 5 s.
- Vision OCR: about 30 ms for the HUD strip, 100-300 ms for a full frame, 1.2 s for the first call.

**Event tags and idle clocks:**
- Event fields 41 (source pid) and 42 (user data) survive into a listen-only session tap. Jack's hardware events show 41=0, 42=0, 45=1.
- **IOKit HIDIdleTime is not a presence signal.** I sampled it read-only during this review with the game running and nobody touching input:
  - It drops to 0 every 10.0 s. WindowServer's `UserIsActive` assertion `com.apple.iohideventsystem.queue.tickle.nxevent ... process:BloonsTD6+` renews on that cadence.
  - The same assertion also appeared under `process:python3.13`, a prototype engine posting events.
  - The earlier "not reset by Private-source posts" result came from one zero-distance move with the game closed.
- The CG HID-state idle clock also resets on the engine's own posts.
- `CGEventSourceFlagsState` reads 0x20000000 at rest, for both HID and combined state. Only the masked modifier bits mean anything.

**Activation:**
- `activateWithOptions(IgnoringOtherApps)` has no effect.
- `NSRunningApplication` offers only `activateWithOptions:` and `activateFromApplication:options:` (SDK header).
- `open -b com.ninjakiwi.bloonstd6plus` activated the game 6/6 with Claude.app frontmost and nobody typing.

**Game behaviour:**
- Tower hotkeys arm a ghost once the cursor moves.
- U only selects a hero that is already placed. Y is Glue.
- Esc with nothing held opens the pause menu.
- Shift plus 1-0, -, =, [ or ] fires a Power. Enter confirms some costly prompts.

**Placement validity, measured by the prototype:**
- In a 100x105 box against a pre-arm baseline, a valid ghost adds 0 red pixels and 800-890 white. A refused ghost adds 870-1180 red and under 260 white.
- Ring colour is only a tiebreaker: a valid ring over teal water shifts the colour by +0.16, the same as an invalid one.

**Co-op:** the two-monkey co-op opener sits at about content (1173,207), inside the map area (it was the target of the 23:23:50 click).

---

## 3. Architecture overview

### 3.1 Processes

```
Claude Code --stdio MCP--> btd6 engine mcp (thin client) --+
btd6 play (SDK harness, EngineClient) ---------------------+-- unix socket data/engine/engine.sock (0600)
btd6 engine <cmd> (Jack's CLI, thin client) ---------------+          |
                                                                       v
                                         btd6 engine serve  (the daemon: the only owner)
   main thread  : CFRunLoop - display reconfiguration callback, NSWorkspace notifications,
                  listen-only session tap, 100 Hz sampler, STOP-file poll (10 Hz)
                  -> swaps an immutable EngineState under a lock, sets `abort`
   request thread: socket server; one primitive mutex (a concurrent input call gets BUSY);
                   observe and status may run concurrently
   capture thread: one capture at a time, 1.5 s deadline
   poster        : runs inside the primitive under a poster lock; gate per event; 5 ms abort slices
                                                                       |
                                       CGEventPost(kCGHIDEventTap), Private source, marker
                                                                       v
                                                                    BTD6+
   child process: btd6 engine guard (own session, outlives the daemon while needed)
                  active key tap (full guard, Powers guard, Shift fence) | listen-only auditor |
                  stop watcher (corners, chord, STOP file) | dead-man (heartbeat + hold reports)
```

**Why a daemon.**
- Only one process may capture (measured hang).
- Presence, stop and the display watcher must keep running between tool calls.
- One process must own input.
- The prototype's `btd6e serve` already works this way.

**How it starts.**
- The first client starts the daemon (`start_new_session=True`), so the daemon inherits the launcher's TCC responsibility. `doctor` reports the responsible binary (E7, E11).
- The daemon exits after 10 minutes with no clients. The guard keeps running if full guard mode is still in effect (section 7.6).

**Input lease.**
- `data/engine/lease.json` holds `{client, pid, host, started, last}`.
- A client takes the lease on its first input primitive, not at connect. A research session that only observes never holds it.
- The lease is released after 120 s without an input primitive, on `hands_off`, or on disconnect.
- A second client asking for input gets `blocked LEASE_HELD` naming the holder. Any client may observe.

**Persistent state** lives under `data/engine/`, which is gitignored:

| File | Contents |
|---|---|
| `latch.json` | latches; atomic write plus fsync |
| `STOP` | stop file |
| `state.json` | status, for a Claude Code status line |
| `lease.json` | input lease |
| `<session>/registry.json` | tower registry |
| `<session>/actions.jsonl` | trace |
| `<session>/audit.jsonl` | guard auditor log |

`.btd6-engine/` is retired. The engine never writes under `memory/`.

### 3.2 One decision, end to end

1. **`observe`:** fresh capture, local perception, a text digest, and maybe an image.
2. **The model answers,** for example `place(tower, frame_id, x, y)` in that frame's pixels.
3. **P0 checks** (section 10.1), in this order:
   1. mutex and lease;
   2. latches clear;
   3. geometry READY;
   4. Jack quiet;
   5. guard up;
   6. activation if needed;
   7. a fresh F0 under 150 ms old, with its screen class allowed;
   8. any primitive-specific pre-checks.
4. **Act.** Each event computes its global point from live bounds and passes `gate.evaluate`. A mouse-down or key-down also passes the pre-down screen check (G10).
5. **Post-check.** Fresh frames are polled until the predicate holds or the timeout expires.
6. **Return.** A `Report` (verdict, code, `sent[]`, evidence, digest, events), a registry update and a trace line.

### 3.3 Module layout (`src/assisted_btd6/engine/`)

| Module | Job |
|---|---|
| `coords.py` | Point types with no implicit conversion between them. `GlobalPt` is CG global (origin at the main display's top-left, y down). `ContentPt` is relative to the content's top-left. `FramePx` is a pixel of a frame or crop the model saw and carries `frame_id` and `crop_id`. `RectPt`. |
| `osport.py` | `OsPort` protocol and value types: `Display`, `DisplaySig`, `WindowInfo`, `KeyApp`, `RawEvent`. |
| `mac.py` | `MacPort`. It is the only module that imports Quartz, AppKit, ApplicationServices, HIServices or IOKit. |
| `fakeos.py` | `FakeOS`. Scripted displays, z-ordered windows on every layer (including the Dock full-display window and menu bars), focus oracles set independently, cursor, raw HID flags (0x20000000 at rest), a HIDIdleTime that the game tickles every 10 s, tap events, and reconfiguration injectable at any event index. It records every posted event, AX write and activation request. |
| `geometry.py` | `GameGeom`, `resolve_geom()`, title-bar measurement, the pin decision, exterior corners and the pass-through set. Pure over OsPort reads. This is the only place points convert. |
| `world.py` | `WorldSnapshot` (JSON-serializable), `EngineState`, and the geometry state machine as pure transitions. |
| `latches.py` | The `Latches` value and its persistence. |
| `watcher.py` | Main-thread run loop wiring, feeding `world.py` and `presence.py`. |
| `presence.py` | Event classifier, quiet windows, yield and hands-off triggers, stop triggers. Pure over events. |
| `gate.py` | `evaluate(snap, ev, ctx) -> GateResult`. Pure. |
| `predown.py` | The pre-down screen check (G10). Pure over two frames and templates. |
| `poster.py` | Event shapes, the approach rule, abort slices, the poster lock, `release_all()`, and hold reports to the guard. |
| `activation.py` | Key-app oracle, preconditions, ladder, late-activation detection and the activation budget. |
| `body.py` | The `Body` protocol and `PyBody`. |
| `capture.py` | The capture worker with its deadline, `Frame`, `Crop`, `FrameStore` (a 32-frame ring in memory), and the degraded fallback. |
| `perception/ocr.py` | Apple Vision, accurate level. The only module that imports Vision. |
| `perception/layouts/` | Normalized zones per content aspect and game version, for example `16x10-57.4.toml`. |
| `perception/templates/57.4/` | Templates captured on this Mac. |
| `perception/screens.py` | Deny-by-default screen classifier, priced prompts, forbidden-text finder. |
| `perception/hud.py`, `perception/prices.py`, `perception/game_ui.py`, `perception/placement_read.py`, `perception/modes.py` | HUD; price bands; panel, sidebar, abilities and play-state readers; outline and ring validity reader; race, boss and Contested Territory detection and the co-op roster. |
| `policy.py` | Screen allowlists, click allowlist, forbidden-text boxes, key table, currency tripwire. |
| `registry.py` | The agent's towers T1..Tn, persisted per game. |
| `primitives.py` | P0, the verbs and `batch`. |
| `verdict.py`, `digest.py`, `events.py`, `trace.py` | Reports, the text digest, the event bus with per-client cursors, the trace. |
| `daemon.py`, `client.py` | The daemon, and `EngineClient` (JSON-RPC lines over the socket). |
| `guard.py` | The guard child. |
| `toolspec.py` | One table of tool names, JSON schemas and handler bindings, shared by both hosts. |
| `mcp_server.py`, `cli.py` | Front ends. `cli.py` provides `btd6 engine doctor\|status\|observe\|snapshot\|selftest\|stop\|resume\|serve\|mcp\|guard`. |
| `reflexes.py` | Phase 6 only. |

A lint test enforces four rules:
1. Platform frameworks are imported only in `mac.py`.
2. Vision is imported only in `perception/ocr.py`.
3. There is no `NSScreen` anywhere.
4. No module in `engine/` opens a path under `memory/` for writing.

### 3.4 Key interfaces

```python
MODS = 0x20000 | 0x40000 | 0x80000 | 0x100000 | 0x800000   # Shift Control Option Command Fn
CHORD = 0x40000 | 0x80000 | 0x100000                       # Control+Option+Command
CAPS = 0x10000

class OsPort(Protocol):
    def displays(self) -> tuple[Display, ...]: ...       # id, CG bounds, pixel size, scale, main, builtin, vendor/model/serial
    def display_sig(self) -> DisplaySig: ...
    def menubars(self) -> dict[int, RectPt]: ...         # per display id, from Window Server 'Menubar' (layer 24)
    def game_app(self, bundle_id: str) -> AppInfo | None: ...
    def game_windows(self, pid: int) -> list[WindowInfo]: ...
    def window(self, wid: int) -> WindowInfo | None: ...  # kCGWindowListOptionIncludingWindow
    def windows_front_to_back(self) -> list[WindowInfo]: ...  # all layers, on screen: owner, name, layer, alpha, bounds
    def ax_pid_at(self, p: GlobalPt) -> int | AxError: ...    # system-wide messaging timeout 0.05 s
    def ax_close_button(self, pid: int) -> RectPt | None: ...
    def ax_fullscreen(self, pid: int) -> bool: ...
    def ax_set_position(self, pid: int, p: GlobalPt) -> bool: ...
    def key_app(self) -> KeyApp: ...      # frontmost pid, menu-bar owner pid, AX focused-app pid or None
    def secure_input(self) -> bool: ...
    def sticky_keys(self) -> bool: ...    # com.apple.universalaccess stickyKey
    def cursor(self) -> GlobalPt: ...
    def hid_flags(self) -> int: ...       # raw; callers mask with MODS / CHORD / CAPS
    def hid_buttons(self) -> int: ...
    def hid_idle_s(self) -> float: ...    # startup lower bound only, never a presence signal
    def screen_capture_ok(self) -> bool: ...  # CGPreflightScreenCaptureAccess
    def capture(self, wid: int, res: Literal["nominal", "best"]) -> NativeImage | None: ...
    def post(self, ev: RawEvent) -> None: ...     # only poster.py and guard.py call this
    def request_activation(self, rung: Literal["running_app", "launch_services", "slps"]) -> bool: ...
    def now(self) -> float: ...

@dataclass(frozen=True)
class GameGeom:
    epoch: int; sig: DisplaySig; pid: int; wid: int
    window: RectPt; title_h: float; content: RectPt   # global points
    display: Display; scale: float                     # capture px per pt
    menubar: RectPt
    def to_global(self, p: ContentPt) -> GlobalPt: ...  # rounded to the display's pixel grid (1/scale)
    def contains(self, g: GlobalPt, inset: float = 6.0) -> bool: ...

@dataclass(frozen=True)
class Latches:            # persisted in data/engine/latch.json
    stopped: str | None   # reason; cleared only by the physical resume
    hands_off: str | None # reason; cleared by Jack (physical resume or permission-gated hands_on)
    menu_lock: str | None # cleared by a verified back to an allowed screen class
    spend_lock: str | None# cleared by observe + resolve
    def actuation_block(self) -> str | None: ...   # stopped or hands_off blocks ALL actuation

def resolve_geom(os: OsPort, prev: GameGeom | None) -> GameGeom | GeomError: ...
def evaluate(snap: WorldSnapshot, ev: PlannedEvent, ctx: GateCtx) -> GateResult: ...
def predown_ok(check: Frame, now: Frame, target: ContentPt, cls: ScreenClass) -> PredownResult: ...

class Body(Protocol):
    def snapshot(self) -> WorldSnapshot: ...
    def capture(self, res: str = "best") -> Frame: ...
    def gesture(self, epoch: int, steps: Sequence[Step], zone: Zone, check: Frame) -> GestureResult: ...
    def key(self, epoch: int, key: AllowedKey, check: Frame, hold_ms: int = 40) -> GestureResult: ...
    def ax_move_window(self, to: GlobalPt) -> bool: ...
    def ensure_key_app(self) -> ActivationResult: ...
    def release_all(self) -> None: ...
    def events(self, cursor: int) -> tuple[int, list[Event]]: ...

@dataclass(frozen=True)
class Report:
    action_id: str
    verdict: Literal["verified", "blocked", "aborted", "rejected", "failed", "unknown"]
    code: str                 # PLACED, OCCLUDED, GEOMETRY_CHANGED, HUMAN_ACTIVE, PINNED_REFUSED, ...
    message: str              # what happened and what to do next
    sent: tuple[str, ...]     # non-move events actually posted, e.g. ("key:z", "down(612,388)", "up(612,388)")
    held_after: str | None    # e.g. "tower:sniper" when a ghost is still held after an abort
    evidence: dict            # cash before/after, price band, header, x_gone, outline counts, gate results, frame ids
    digest: str
    events: list[str]
    frame_id: str | None
    image: bytes | None
    latches: dict
    needs_human: str | None
    trace: str
```

### 3.5 Configuration (`[engine]` in `config/btd6.toml`)

| Key | Contents |
|---|---|
| identity | `bundle_id = "com.ninjakiwi.bloonstd6plus"`, `window_title = "BloonsTD6+"` |
| `home_displays` | ordered list, default `["builtin", "any"]`, each "builtin" or vendor/model/serial |
| `pin_to_home` | default `false` |
| `[engine.timing]` | constants set by E3 |
| `[engine.quiet]` | `mouse_s = 2`, `key_s = 3`, `activate_after_typing_s = 30`, `activate_mouse_s = 3`, `hands_off_mouse_s = 1.0` |
| `[engine.activation]` | `running_app = true`, `launch_services = true`, `title_click = false`, `slps = false`, `budget_per_10min = 6` |
| `[engine.guard]` | `powers = true` (cannot be disabled while the guard runs), `full_on_engine_activation = true` |
| `[engine.coop]` | `accounts = [...]`: Jack's own account names |
| `[engine.frames]` | frame size per model family (E7) and image caps |

---

## 4. Coordinate and geometry model

### 4.1 Spaces

- **`GlobalPt`** is the only space for events, hit tests and window bounds. Display bounds, window bounds and CGEvent locations are all CG global, so there are no flips. Menu-bar rectangles come from the layer-24 `Menubar` windows, so NSScreen is never needed.
- **Model frames** are window-only content frames.
  - High-resolution models get the content 1:1: frame px = content pt, 1440x900 now.
  - Standard-resolution models get a downscale under their resize threshold, for example 1280x800, and the `Frame` carries the factor. E7 decides per model; the digest always states the delivered size.
  - Content narrower than 1100 pt can be observed but not pointed at (`FRAME_TOO_SMALL`).
- **Conversion.** `ContentPt` does not change when the window moves. `GlobalPt = content.origin + ContentPt`, recomputed from live bounds at each event and rounded to the display's pixel grid (0.5 pt at 2x, 1 pt at 1x).
- **Zoom.** Crops come from the Retina capture and carry `origin_c` and `scale`. Answers may be given in crop pixels (`{x, y, crop_id}`). A box wider than 720 frame px is refused (`ZOOM_TOO_WIDE`): 69% of past zooms magnified nothing.
- **Stored positions** are normalized content coordinates plus content aspect and game version, never global points. This covers the registry, habits and the park point.

### 4.2 Finding the game

1. Bundle id, then pid, then that pid's on-screen layer-0 window titled `BloonsTD6+`.
2. If titles read empty, the pid's largest layer-0 window over 300 pt tall.

The engine never matches a title substring across owners.

### 4.3 Title bar: measured each epoch, never assumed

The engine uses three sources:
1. A pixel scan of the Retina capture for the first row below the uniform title band.
2. Window height minus the stored render resolution (`Screenmanager Resolution` / backing scale).
3. Twice the AX close button's centre y offset.

The scan must agree with at least one other source within 1 pt. Otherwise geometry is UNKNOWN: only `observe` works, with a message for Jack.

Full screen (AXFullScreen true, or window bounds equal to a display's bounds) means a title bar of 0. Results are cached per (window size, scale) and re-scanned every epoch.

### 4.4 Display signature, epoch and state machine

**Signature:** active ids, bounds, pixel modes, main id, vendor/model/serial, and menu-bar rectangles. It takes 0.27 ms to read.

**The epoch increments** when any of these changes:
- the signature;
- window size;
- backing scale;
- title bar;
- on-screen status;
- pid or wid.

A move of the same size on the same display set does not bump the epoch. It emits `window_moved`, and the next event uses the new bounds. Bounds must stay identical across all events of one gesture; a change mid-gesture aborts it.

**Geometry states** (separate from the latches):
- **`READY -> UNSTABLE`:**
  - Triggers: the reconfiguration begin flag; any signature, size, scale or pid/wid change seen by the sampler or by the per-event re-read; or G3 failing while READY.
  - Effect: sets `abort`. The poster releases anything held within one 5 ms slice, the primitive returns according to `sent[]` (section 10.2), and frames of the old epoch become stale.
- **`UNSTABLE -> SETTLING`** once callbacks stop.
- **`SETTLING -> RESOLVE`** once the display signature and the game window bounds have both been unchanged across 100 ms polls for 750 ms. This waits for Unity to re-apply its stored position after a hot-plug.
- **`RESOLVE`:** re-find pid and wid.
- **`PIN` (lazy):** it runs only when an input primitive is waiting, Jack is quiet and no latch is set, and only in these cases:
  - the window is invalid: it spans displays, sits under a menu bar, or is off every display;
  - `pin_to_home` is true, the window is off the home display, and the tap saw no Jack mouse-down in the title-bar band followed by the move. A deliberate drag by Jack is never undone.

  The write is AXPosition to the first available display in `home_displays` whose visible area (display minus menu bar) fits the window. The offset is `min(40, slack)` on each axis, so a 1512x982 "looks like" mode still fits a 932 pt window. The bounds are read back. If no display fits, the result is `blocked WINDOW_DOES_NOT_FIT` ("needs 1440x932 pt below the menu bar; the largest free area is 1352x839 on Built-in"). No drags, no resizing, no settings.
- **`MEASURE`:** title bar and content (4.3). The content size is compared with a layout profile.
- **`SELFTEST` (lazy, with the same conditions as PIN):** three move-only posts to inset content points in the map zone, each subject to the full move gate. Each must read back with `CGEventGetLocation` within 0.5 pt (polled for up to 30 ms), and the hit test must return the game wid and pid. It is never skipped.
- **`-> READY`** with epoch + 1 and a `recalibrated` event, for example: "Odyssey removed; game on Built-in at (195,1479); bar 32 pt; self-test 3/3".

Requests in the in-between states get `blocked DISPLAY_UNSTABLE` with the expected wait, or `blocked RECALIBRATING` while PIN or SELFTEST runs for this request.

**Belt and braces.** The gate re-reads the signature and the window by id before every event, so a missed callback still blocks.

**Other states:**
- **Off screen, minimized, another Space:** `blocked GAME_OFFSCREEN` or `GAME_HIDDEN` with a message for Jack. The engine never switches Spaces.
- **Size change:** a content size or aspect with no layout profile makes fixed-zone perception UNKNOWN and blocks spending primitives. OCR-located actions still work, and the digest says so. The engine never changes the game's resolution.
- **Single-display mode** (one active display, for example the DELL unplugged with Claude.app moving onto the laptop):
  - `status` and the digest report it;
  - activation rungs that click are off;
  - occluded points come back as `OCCLUDED(owner)`;
  - the skills recommend Remote Control chat or `hands_off`.

### 4.5 Hit-test pass-through set (`mac.py`)

A window above the game at the target point blocks the point unless one of these holds:
- its alpha is 0;
- it is the Dock's `Dock` window and its bounds equal a display's bounds.

Every other window blocks: the menu bar (24), Control Center (25), StatusIndicator, banners, the computer-use overlay (Claude, 1000) and other apps. The AX pid at the point (timeout 50 ms; `kAXErrorCannotComplete` means OCCLUDED/UNKNOWN) must also be the game pid. Both checks are required.

### 4.6 Stop corners

Exterior corners are display corners with no other display within 3 pt. They are recomputed on every signature change and listed in `status` and `doctor`. On this Mac they are:
- DELL top-left (the Apple menu);
- DELL top-right;
- DELL bottom-right (also the Quick Note hot corner);
- built-in bottom-left;
- built-in bottom-right.

The DELL bottom-left and both built-in top corners are shared edges and do not count.

---

## 5. Capture and perception

### 5.1 Capture

**Capture call.** `CGWindowListCreateImage(CGRectNull, IncludingWindow, wid, BoundsIgnoreFraming | res)`.
- Nominal resolution (15-25 ms) is used for pre-down checks and probes.
- Best resolution (55-95 ms) is used for OCR, rings, pips and zoom.

**One capturer.** Only the daemon captures; clients receive frames over the socket. A capture runs on the capture thread with a 1.5 s deadline. A miss sets `CAPTURE_STALLED`:
- no new input primitive starts;
- an active primitive aborts under the `sent[]` rule;
- `doctor` explains the cause.

**Degraded fallback.** `screencapture -l <wid>` (about 330 ms) produces frames marked `degraded`. They are allowed for `observe` and for the agent's decisions. Pre-down and post checks require the fast path, so while it is down, input primitives return `blocked CAPTURE_DEGRADED`.

**Validation:**
- Image px / window pt must equal the display scale.
- On a missing or blank image, call `CGPreflightScreenCaptureAccess` first. False gives `PERMISSION_MISSING`, naming the binary to grant. True gives `GAME_NOT_RENDERING`. There is no silent retry.

**Processing.** The title bar is cropped. The Retina content is kept for checks and zoom. A copy at the model frame size goes to the model as JPEG q80.

**FrameStore.** `Frame(id, t_mono, epoch, geom, scale, hash, screen_class, degraded)` lives in a 32-frame ring in memory. Nothing is written to a shared filename (the stale `g.png` incident). Trace JPEGs are write-only records.

**Occlusion and frozen frames.**
- `observe` reports `occluded_fraction` from window geometry, because capture sees through windows that input cannot.
- If the frame hash stops changing while the play state says a round is running, the engine reports `GAME_PAUSED_IN_BACKGROUND` or `GAME_FROZEN` instead of waiting on frozen frames (E5).

**Frame ages:**
- Pre and post checks use frames under 150 ms old.
- Pre-down checks use a nominal frame under 30 ms old, compared with the primitive's last check frame (no more than 300 ms old).
- Pointing frames must come from the current epoch: up to 120 s old for `place`, `probe`, `hover`, `adopt` and targeted `ability`; up to 20 s for `click` and `press_button`.

**ScreenCaptureKit** (`SCScreenshotManager` with a `desktopIndependentWindow` filter) goes behind the same interface once E15 makes the Python call return.

### 5.2 Perception (local, deterministic, no model calls)

**OCR.** Vision at the accurate level returns tokens with boxes in content points. Confidence is never trusted on its own.

**HUD (lives, cash, round) and plausibility:**
- The round rises by at most one between rounds.
- Lives never rise without a source.
- A cash jump beyond the pop allowance is re-read at two scales.
- Cash used for a spending decision needs two agreeing reads.

**Prices.**
- The live price comes from OCR of the upgrade panel's next-upgrade button and of the shop card when it is visible.
- `towers.json` times the difficulty multiplier is only a plausibility band, [0.5x, 1.05x]. Monkey Knowledge discounts, the first-Military discount (L014), Village discounts and free towers all fall inside the band or the free path.
- "FREE" and $0 are recognized.

**Templates** (`perception/templates/<version>/`, captured on this Mac in E6 and E9):
- held-tower cancel X, play-button states (idle, running, fast), pause menu;
- tier pips, ability cooldown overlay, ability-bar toggle;
- MM coin, hero panel badge, co-op opener, co-op sidebar, pause-menu Continue;
- defeat, level-up and insta popup frames, priced-prompt frames;
- Powers panel, Insta panel, power placement header;
- race timer, boss HP bar, Contested Territory banner.

A game version without templates makes fixed-zone perception UNKNOWN and blocks spending primitives.

**Placement validity** (`placement_read.py`): outline counts against the pre-arm baseline (section 2.2), with the ring colour as tiebreaker. Red sectors only, with a white outline, mean valid with line of sight blocked. E6 sets thresholds for Jack's Range Circle mode.

**Panel reader:** side, title, owner badge (co-op), tier pips, next prices, PATH CLOSED, sell value, targeting label, hero flag ("UNLOCK LEVEL" or a hero name).

**In-game sub-states and dynamic occluders.** Every check frame yields rectangles for the open panel (left 0-470, right 880-1232 on 16:10), the co-op sidebar, any popup and the pause menu. G4 and G9 subtract them from the map zone for every event.

**Screen classifier** (deny by default; section 9.1): OCR keyword groups plus template anchors. It also detects `priced_prompt`: any $ amount or MM coin with an action verb, or any unclassified popup.

**Mode classifier** (`modes.py`), run at P0 and on every screen change:
- race timer, boss HP bar, Contested Territory banner;
- the co-op roster (partner names OCR'd from the sidebar or lobby), compared with `[engine.coop] accounts`;
- in the lobby, the Private flag and no Quick Match.

---

## 6. Input and the gate

### 6.1 Poster

**Event source.**
- `CGEventSourceCreate(kCGEventSourceStatePrivate)`, user data `0x62746436`.
- Local events suppression interval 0, and permit-all filters in both suppression states, so Jack's hardware input always passes.
- Posted at `kCGHIDEventTap`.
- Flags are 0 on every event. The engine never posts Shift, Control, Option, Command or Fn.

**Approach rule.**
- The first event of every gesture is one absolute `MouseMoved` to an entry point inside the inset content, at the target plus (14,10) clamped into the declared zone.
- Intermediate moves are generated only between in-content points, so no event ever leaves the content rect. The cursor usually starts on the DELL; there is no interpolation from there.
- Each move is gated, followed by a read-back poll (up to 30 ms).

**Click.**
1. Approach.
2. Move to the target.
3. Settle 60 ms (E3).
4. Gate plus pre-down check.
5. Report the hold to the guard.
6. `LeftMouseDown` (click state 1), held 40 ms.
7. `LeftMouseUp` at the same point, with no motion in between.

**Key.** Gate plus pre-down check, report the hold to the guard, key-down, hold 40 ms, key-up. For a digit, the Shift fence opens before the down and closes 10 ms after the up (section 7.6).

**Scroll.** Only the shop list inside `place` for the hero card, gated like a click.

**No drag primitive.** Towers arm by hotkey (the hero by one card click), and the window moves through AX.

**Abort and release.**
- The poster sleeps in 5 ms slices, checking `abort`.
- On abort it posts ups for anything held, at the press point (the verified location, never wherever the cursor is now; a down and up at different points could commit at an unverified spot under drag-and-drop) and raises `Aborted(reason, sent)`.
- An up at the press point can pull the cursor back once for at most one event; FakeGame tests pin this behaviour.
- One poster lock serializes all posting. `release_all()` sets `abort`, waits for the poster to leave, then posts ups.
- It runs on stop, exceptions, SIGINT/SIGTERM, client disconnect, MCP cancellation and exit.
- The guard covers a hard kill or a hang (section 8.4).

**Timings** are named constants in `[engine.timing]`, set by E3.

### 6.2 Gate checks (`gate.evaluate`, pure, over a snapshot taken immediately before the event)

| # | Check | Codes |
|---|---|---|
| G0 | No latch set (`stopped`, `hands_off`). Geometry READY (or SELFTEST for its own moves). Watcher heartbeat under 250 ms. Tap healthy. Guard healthy (keys and activation only). Lease held by this client. Session unlocked. Displays awake. Secure input off. No `CAPTURE_STALLED`. | STOPPED, HANDS_OFF, NOT_READY, TAP_DOWN, GUARD_DOWN, LEASE |
| G1 | The pid still runs the bundle. The wid exists, is on screen, is layer 0 and is owned by the pid. | GAME_GONE, GAME_OFFSCREEN |
| G2 | Signature, window size, scale and title bar equal the action's epoch. The window origin equals the origin at the gesture's first event. | GEOMETRY_CHANGED |
| G3 | `CGGetDisplaysWithRect(window)` returns exactly one display, and the window's top is at or below that display's `Menubar` rect. | WINDOW_SPANS, UNDER_MENU_BAR |
| G4 | The target is inside the content rect inset 6 pt, inside the declared zone, outside the static forbidden zones for the screen class, and outside the dynamic occluders of the last check frame (panel, sidebar, popup, pause menu). | OUTSIDE_ZONE, COVERED_BY_PANEL |
| G5 | Front-to-back over all layers, with the pass-through set (4.5), the first window containing the target is the game wid, and the AX pid at the point is the game pid. | OCCLUDED(owner, layer) |
| G6 | `frontmostApplication` == `menuBarOwningApplication` == game pid. The AX focused application equals the game pid when it answers (third oracle after E7). No known key-taking panel is on screen (Spotlight, and the launcher list in config). | NOT_KEY_APP, DIALOG_HAS_KEYS, PANEL_HAS_KEYS |
| G7 | The cursor equals the engine's last posted point within 0.5 pt (from the gesture's second event on; polled up to 30 ms). | CURSOR_MOVED (yield) |
| G8 | Jack quiet by the tap: no Jack mouse event for 2 s and no Jack key for 3 s. `hid_flags & MODS == 0`. No Jack button held (tap events plus HID button state, minus the poster's own holds). No foreign driver for 5 s. No pending guard drop report. | HUMAN_ACTIVE, MODIFIER_HELD, FOREIGN_DRIVER |
| G9 | Policy allows this (event, zone, intent) on the screen class and sub-state of the last check frame. | POLICY_* |
| G10 | Pre-down screen check (6.3). | SCREEN_CHANGED |

| Event | Checks |
|---|---|
| First move of a gesture | G0-G5, G8 |
| Later moves | G0-G5, G7, G8 |
| Mouse-down, scroll | G0-G10 |
| Key-down | G0-G2, G6, G8, G9, G10; Caps Lock off unless E3 clears it (CAPS_LOCK); Sticky Keys off for digits |
| Activation title-bar click | G0-G3, zone TITLE_ACTIVATE instead of G4, G5, G7, G8 |
| AX window write (PIN) | G0 (no latch), G1, G8 |
| Activation request (any rung) | G0 (no latch, guard up), G1, G8, plus the activation preconditions (7.2) |
| Mouse-up, key-up | Never gated. Always sent, at the press point or for the same key. |

Gestures are capped at 2.5 s.

### 6.3 Pre-down screen check (G10)

The check runs immediately before every mouse-down and key-down:
1. Take a nominal capture (15-25 ms).
2. Check the in-game anchors for the expected class (HUD strip template, play-button template). Off-game screens use their own anchor template.
3. Check that there is no modal dimming: the mean luminance of fixed sample patches stays within band of the check frame.
4. Compare a 48x48 patch at the target with the primitive's last check frame (no more than 300 ms old). NCC must be at least 0.92. For `place` commits, the comparison frame is the validity-check frame, so the ghost is in both.

A failure returns `SCREEN_CHANGED` with no down sent. Earlier events are reported in `sent[]`.

This is what stops a defeat, level-up or insta popup that appears in the last 100-300 ms from taking the click. Defeat, level-up and insta-popup button rectangles are also forbidden zones in every in-game sub-state.

---

## 7. Focus and activation

### 7.1 Oracle

The game is key app when all of these hold:
- `frontmostApplication` and `menuBarOwningApplication` both report the game pid, read on the daemon's main-thread run loop, which keeps them fresh;
- the AX focused application agrees, once E7 shows it is fresh;
- no key-taking panel window is on screen (Spotlight and the configured launchers, recognized by owner and a layer above the game).

A mismatch means a modal, accessory or panel holds the keys. System Events is never used.

### 7.2 Preconditions for every rung, including the plain requests

All of these must hold:
- No latch set. Guard up.
- No Jack key event for `activate_after_typing_s` (30 s), so focus is never taken mid-message.
- No Jack mouse event for 3 s.
- No secure input. No modal.
- The activation budget is not exhausted: at most 6 engine-caused activations per 10 minutes, after which the result is `NOT_KEY_APP` with needs_human.

After any rung, G8 and the oracle are re-checked before the primitive continues.

### 7.3 Ladder (`ensure_key_app()`, at most once per primitive, never loops)

| Rung | Action | State |
|---|---|---|
| A0 | The oracle is already true. | |
| A1 | `NSRunningApplication.activateWithOptions_(0)` (no IgnoringOtherApps), then LaunchServices `open -b com.ninjakiwi.bloonstd6plus`. Wait up to 1.5 s for the activation notification. | On. `open -b` measured 6/6 with Claude.app frontmost; E1 compares it with the in-process `NSWorkspace.openApplicationAtURL_configuration_` (activates=True) and keeps the better one. |
| A2 | Title-bar click: the middle third of the title bar, at least 90 pt from the traffic lights, hit-tested to the game wid and AX pid, click state 1 (a double click zooms). It never touches the canvas. Verify the oracle within 500 ms. | Off until E1. |
| A3 | `_SLPSSetFrontProcessWithOptions` plus AXRaise. | Off unless Jack opts in after E1. |
| A4 | `blocked NOT_KEY_APP`, needs_human "Click the BTD6 window once", naming the front app and Jack's typing idle. The agent may `wait(["focus_regained"])`, sending no input. | Fail closed. |

`osascript activate` and `activateWithOptions(IgnoringOtherApps)` are not used.

### 7.4 Late activation

Activation is a request and can be honoured late. The engine treats a game activation as engine-caused when either holds:
- it lands within 5 s of an engine request or engine click;
- no Jack physical input (a mouse-down anywhere, or a Jack key event such as Cmd-Tab) came in the 1 s before it.

That covers late honours and other drivers. An engine-caused activation turns on full guard mode (7.6) and emits `late_activation` or `focus_regained`.

### 7.5 Focus custody

This is Phase 6, opt-in, and requires E1 to show that A3 works in both directions. After a primitive or batch completes, the engine hands focus back to the app it took it from.

### 7.6 Keyboard guard (guard child, active session tap)

**Why it exists.** Once BTD6+ has the keys, Jack's chat keystrokes act in the game:
- Return confirms prompts;
- Backspace sells;
- comma levels a selected hero;
- Esc pauses;
- Space starts rounds;
- letters arm towers;
- Shift plus a digit fires a Power.

**Powers guard.** Always on while the guard runs and BTD6+ is frontmost, whatever the engine's state (lease, STOPPED, alive or dead). Jack cannot switch it off at runtime. It drops Jack's key events (field 41 = 0) for Shift with 1-0, -, =, [, ] or Space.

**Full guard.** The default after an engine-caused activation (7.4), until Jack's next physical mouse-down anywhere.
- It drops every Jack key-down aimed at the game, and its key-up, unless Command is held. Command chords (Cmd-Tab, Cmd-Space) pass, so Jack can switch apps.
- Config changes take effect only after the current engine-caused activation ends.

**What it never drops:** mouse events; flagsChanged (except Shift-down inside a Shift fence); and any Control+Option+Command combination. Every stop path stays open.

**Shift fence.** The engine opens a fence before posting a digit key-down and closes it 10 ms after the key-up. Inside the fence the guard drops Jack's Shift-down flagsChanged, so Unity cannot see Shift together with the engine's digit. After the key-up, the engine re-reads `CombinedSessionState` flags and the tap log. If Jack's Shift appeared during the hold, the engine latches STOPPED and looks for the Powers placement header and power effect templates.

**Drop reports.** Every drop goes to the daemon over the guard pipe, with time and class only. The engine counts it as Jack activity (an active tap that returns NULL hides the event from the tail presence tap).

**Effects of a drop:**
- it latches HANDS_OFF ("Jack typed into the game window");
- it emits `jack_typing_into_game`;
- an Esc drop is recorded as "Jack pressed Esc".

The agent tells Jack in chat that his keys went nowhere and the game window has focus.

**Guard health.**
- If the guard is down, or its tap stays disabled for 100 ms, every activation rung and every key primitive is refused with `GUARD_DOWN`.
- The guard outlives the daemon while full mode is in effect, and exits after Jack's next mouse-down or once the game is no longer key app.

**Auditor.** It logs every engine-tagged event with its key code, and every non-engine mouse-down and key-down as class and time only, never Jack's key codes. A test asserts that no trace or audit file contains a key code from an event without the engine marker.

---

## 8. Human presence and the stop

### 8.1 Classifier (listen-only session tap on the daemon's main thread)

| Class | Rule |
|---|---|
| Engine family | field 41 is the daemon pid and field 42 == marker and field 45 == the daemon's private state id; or field 41 is the guard pid and field 42 == marker (dead-man posts). |
| Human | field 41 == 0, whatever 42 holds. Flag 0x20000000 and field 45 are logged only (E2b). |
| Foreign driver | anything else. Computer use stamps 42 = 100; pyautogui and `t.py` stamp their pid. |

**Cross-checks.**
- Cursor drift: while the engine is not moving the cursor, a position other than its last posted point is Jack.
- `hid_flags & MODS != 0` is Jack holding a modifier.
- A held button that the poster did not report is Jack's.

**HIDIdleTime** is used only at startup, as a lower bound on Jack's idle time (`last_jack = now - hid_idle_s()`), until the tap sees its first event. If the tap is down, the engine fails closed.

**Logging.** Jack's key codes are never logged. The engine records event times and classes, plus the positions of Jack's mouse-downs inside game content, so the digest can flag the registry as `maybe_stale`.

### 8.2 Yield and hands-off

**Yield** (brief bumps). A Jack or foreign event during a primitive does four things:
1. aborts the primitive (target within 25 ms in Python, measured in L5);
2. releases everything held;
3. sets YIELDING until Jack is quiet;
4. returns per `sent[]` with code HUMAN_ACTIVE.

**HANDS_OFF latch.** It covers the cases where Jack is showing something or wants control. Jack's guidance is to wait until he says to take control. Triggers:
- a Jack mouse-down inside game content;
- 1 s or more of continuous Jack mouse activity while a lease is held;
- any key the guard dropped;
- an MCP cancellation (Jack interrupting the session in Claude Code or from Remote Control);
- SIGINT to the harness;
- a co-op roster or mode violation (9.5);
- the agent calling `hands_off()`.

While HANDS_OFF is set, only `observe`, `zoom`, `wait` and `status` work.

**Foreign-driver STOP.** While a lease is held, a foreign-driver mouse-down or key-down whose hit target or key app is the game latches STOPPED, not a yield.

### 8.3 Stop triggers

- The cursor within 3 pt of an exterior corner (4.6).
- Control+Option+Command held together, seen in masked tap flags and by the sampler.
- `data/engine/STOP` exists, or `btd6 engine stop` is run (control socket; if the daemon is unreachable, it writes the STOP file).
- SIGINT or SIGTERM to the daemon.
- The currency tripwire (9.4).
- A foreign driver aimed at the game (8.2).
- A Shift detected inside a digit fence (7.6).

Both the daemon (100 Hz sampler plus tap) and the guard (its own tap plus 100 Hz cursor poll) watch the corner, chord and STOP-file triggers. On a trigger, the guard:
1. writes the latch;
2. tells the daemon;
3. SIGKILLs the daemon if it does not acknowledge within 50 ms;
4. posts ups for any held engine input it was told about.

### 8.4 Dead-man

The daemon reports every hold to the guard before posting the down, and sends a heartbeat every 100 ms. The guard posts the matching up at the press point if any of these happens while a hold is reported:
- the daemon pid dies;
- the heartbeat misses 500 ms;
- the hold is older than the 2.5 s gesture cap.

The guard's posts carry its pid and the marker, so they are classified as engine family.

### 8.5 Latches: who sets and clears them

| Latch | Set by | Effect | Persisted | Cleared by |
|---|---|---|---|---|
| STOPPED | 8.3 triggers | no actuation of any kind: no CGEvent, AX write, activation request, SELFTEST or park move | yes | `btd6 engine resume` from a terminal at the Mac, stdin a TTY, plus the hardware chord within 10 s classified human by the tap and seen in the HID flags. Not exposed over MCP. A remote session cannot clear it, and the skills say so plainly. |
| HANDS_OFF | 8.2 triggers | observe, zoom, wait and status only | yes | the same physical resume, or `hands_on()`, an MCP tool listed under `permissions.ask` so Claude Code asks Jack to approve each call. This also works from Remote Control. E14 checks the prompt appears in the permission modes Jack uses. The SDK harness has no `hands_on`. |
| MENU_LOCK | reaching a forbidden screen | observe plus a template-verified back only | yes | a verified back to an allowed class |
| SPEND_LOCK | `unknown` on a spending primitive | spending primitives blocked | yes | `observe` after the lock, then `resolve` |
| Health blocks | TAP_DOWN, GUARD_DOWN, CAPTURE_STALLED, DISPLAY_UNSTABLE, YIELDING | input blocked | no | clear on their own once healthy |

**Startup.** The daemon reads `latch.json`, and starts STOPPED if the STOP file exists or the last state was STOPPED. Latches are independent of the geometry state machine. While STOPPED or HANDS_OFF is set, geometry may re-resolve read-only, but PIN, SELFTEST, activation and park moves wait.

**Host enforcement.** Hooks (9.6) deny the agent's Bash from:
- running `btd6 engine resume`;
- touching `data/engine/`;
- killing the engine.

### 8.6 Status

`data/engine/state.json` holds state, epoch, latches, lease holder, focus, guard mode, presence and the last verdict. It is updated on every change. A Claude Code status line can show Jack when the engine holds the lease, when the game has the keys, and when the full guard is active.

---

## 9. Safety rules enforced in code

Policy is consulted by the gate on every event (G9) and by every primitive's pre-checks. No tool, batch, habit or reflex can bypass it.

### 9.1 Screen classes (deny by default)

Each allowed class has an explicit allowlist of (label or template, zone):

| Class | Allowed |
|---|---|
| `in_game` | sub-states playing, idle, holding, panel_open, coop_sidebar, popup |
| `pause_menu` | Continue (template only), Restart, Home |
| `victory` | Next, Home, Freeplay |
| `defeat` | Restart, Home. Never Continue. |
| `level_up` | OK |
| `insta_popup` | Collect, OK. Never Use. |
| `collection_chest` | Open, Collect |
| `home` | Play, the event and goals entries that E9 records |
| `map_select` | map names from `memory/semantic/maps.md`, difficulty tabs, page arrows, back |
| `difficulty` | Easy, Medium, Hard |
| `mode` | mode names; `hero_select`: hero names and Select (never Unlock) |
| `coop_lobby` | private only, roster checked |
| `collection_event`, `team_island`, `daily_challenges`, `monkey_teams` | added only after E9, each with forbidden sub-zones (for example the Contested Territory tile) |

**Forbidden classes** (observe and a template-verified back only; reaching one latches MENU_LOCK):
- store, skins, unlocks, trophy store;
- Insta Monkey use, the Powers menu, priced Continue, Monkey Money offers;
- races, boss events, Contested Territory, public matchmaking, settings.

**Unknown:** observe only.

**`priced_prompt`** (any $ or MM amount with an action verb, such as Send Train $2500, Remove for $X or a Sun Temple confirm, and any unclassified popup):
- only a template-verified decline or close is allowed, through `cancel()`;
- accepting one needs a dedicated primitive, which this design does not include;
- Return is never sent.

### 9.2 Clicks

- **Generic `click(frame_id, x, y)`** is accepted only when the point falls inside a template-verified, allowlisted control's rectangle on the current screen; the report names the control.
  - In game, the allowlist holds only the ability-bar toggle and other controls that E9 records as harmless.
  - Panels, upgrade buttons, Sell, the hero's Level Up and send buttons are reachable only through `tower()`, `send_cash()` and `coop_panel()`.
  - A generic click never lands in the map zone.
- **One click per call** on any non-game screen. `batch` refuses non-game primitives.
- **Forbidden text.** Case-insensitive substring matching on: unlock, unlock level, click to unlock, buy, purchase, get more, special offer, continue?, continue for, watch, use, use power, activate power, insta, quick match, find match, public, send train, remove for, store, and a MM coin with digits.
  - Each match's box is grown asymmetrically: at least 40 pt sideways and 90 pt up and down (the prototype's measured offsets), widened from E9 captures.
  - No click lands inside a grown box.
- **Screen-level rule.** If a MM coin template or any forbidden token is visible anywhere on a non-game screen, only template-verified allowlisted controls are clickable. No OCR-only labels, no generic click.
- **In-game forbidden zones:**
  - Powers button, Insta button;
  - shop cards (except the hero card inside `place`);
  - the cancel-X/gear spot;
  - the HUD;
  - defeat, level-up and insta popup buttons;
  - dynamic panel and sidebar rectangles for anything other than their owning primitive.

### 9.3 Keys

Keys are allowed only in `in_game`, only through their own primitive, never while `hid_flags & MODS` is non-zero, and never while Caps Lock is on (until E3 clears it):

| Key | Only inside |
|---|---|
| Tower letters (U excluded) | `place`, `probe` |
| `,` `.` `/` | `tower(op="upgrade")`, after a verified non-hero panel under 300 ms old (Jack's rule: no hero level-ups) |
| Tab | `tower(op="target")` |
| Backspace | `tower(op="sell")` with `confirm_type` |
| Digits | `ability`, with the Shift fence, guard up and Sticky Keys off |
| Space | `round` |
| Escape | `cancel` with a hold or panel verified by the pre-down check, and `round(op="pause")` in solo |

Never sent: any modifier, Return, Escape on menus.

### 9.4 Currency tripwire

- **Monkey Money and Trophies.** Read on every menu screen that shows them, and at session start and end. A decrease confirmed by two agreeing reads (two frames, two scales) latches STOPPED. A single unconfirmed decrease latches MENU_LOCK and reports.
- **No baseline yet** (for example a session that starts mid-game): menu clicks are refused, except template-verified back or home controls, until a screen showing MM sets one.
- **Powers and Insta Monkeys** are inventory, not MM.
  - In game, templates for the Powers panel, the Insta panel, the power placement header or ghost, and power effect icons latch STOPPED when seen.
  - Inventory counts are read observe-only when Jack opens those screens, and compared at session start and end.
- **There is no approval path.** Jack spends by hand. In the same change, `ui-safety.md` ("without Jack's explicit yes") and Jack's user-memory note ("without asking Jack first") are reworded with his OK to: never by agent or code; Jack spends by hand.

### 9.5 Modes and partners

At P0 and on every screen change, any of these latches HANDS_OFF with reason `COMPETITIVE_OR_PUBLIC`:
- a race timer, boss HP bar or Contested Territory banner;
- a co-op roster with a name outside `[engine.coop] accounts`;
- a lobby showing Public or Quick Match.

### 9.6 Enforcement in the interactive host

The engine can only gate what it posts, and the interactive session also has Bash and computer use. Phase 0 therefore adds a project `.claude/settings.json`. Jack approves it, since it is persistent configuration.

**PreToolUse hook (`scripts/hooks/btd6_guard.py`).** It denies:
- any `mcp__computer-use__*` call naming BloonsTD6+ or `com.ninjakiwi.bloonstd6plus`;
- full-screen input tools (computer_batch, left_click, key, type, scroll, drag, mouse_move) and `open_application` of the game while the game runs;
- Bash commands that match event posting or activation: CGEventPost, CGEventPostToPid, CGEventCreateMouseEvent, CGEventCreateKeyboardEvent, pyautogui, pynput, cliclick, `osascript` with activate, keystroke, key code or click, `open -b com.ninjakiwi`, `open -a Bloons`;
- `btd6 engine resume`;
- kill or pkill of the engine or guard;
- rm, mv, redirection or touch under `data/engine/`;
- Write and Edit under `data/engine/`.

**Permissions.**
- `permissions.ask`: `mcp__btd6__hands_on`.
- `permissions.deny`: Edit and Write on `data/engine/**`.

**Dependencies.** pyautogui becomes a `sys_platform == 'win32'` dependency only.

**Messages.** The MCP server instructions and the play skills say: "if the engine blocks, stop and read the reason; never drive the game any other way."

**Residual risk.** A hand-written script that posts with `CGEventPostToPid` escapes both the hook and the tap (section 17). The guard's foreign-driver STOP catches tap-visible posts.

---

## 10. Action primitives

### 10.1 P0 (every input primitive, in this order)

1. Take the primitive mutex (else `blocked BUSY`) and the lease (else `blocked LEASE_HELD`).
2. Latches: not STOPPED or HANDS_OFF. Spending primitives also need no SPEND_LOCK. Non-back menu actions also need no MENU_LOCK.
3. Geometry READY. If PIN or SELFTEST is pending, run it now (Jack quiet, no latch), then `blocked RECALIBRATING` if the agent's frame is from an older epoch.
4. Jack quiet (G8). Guard up.
5. `ensure_key_app()` (7.2-7.3), then re-check G8.
6. A fresh check frame F0 under 150 ms old, with its screen class and sub-state allowed for this primitive and the mode check passing.
7. The pointing frame is from the current epoch and within the primitive's age limit. For `click`, a 48x48 anchor patch NCC of at least 0.92 between the agent's frame and F0.

### 10.2 Verdict rules shared by all primitives

| Verdict | Meaning |
|---|---|
| `verified` | The postcondition held, with evidence. |
| `blocked` | `sent[]` is empty: guaranteed nothing reached the game. |
| `aborted` | `sent[]` is not empty, and a gate, presence, geometry or cancellation event stopped the primitive. The engine reads a post-abort frame as soon as the state allows (read-only) and reports `held_after`. On a spending primitive, any commit-class event already sent (place commit click, upgrade key, Backspace, send click, ability digit) turns the verdict into `unknown` and sets SPEND_LOCK. If a tower is still held and Jack is quiet with no latch set, `place` attempts the verified-held Esc cleanup. Otherwise it returns `aborted HELD_TOWER` and the next primitive must be `cancel`. |
| `rejected` | Input went out and the game said no. The engine cleaned up and verified nothing changed. |
| `failed` | The engine's own step did not complete. It verified no spend. |
| `unknown` | Input went out and the outcome is unclear. SPEND_LOCK is set on spending primitives. |

**Pop allowance:** the largest cash rise seen over an equal interval just before the action.

### 10.3 Primitives

**`observe(image="auto")`.** No input.
- Steps: capture, perception, digest, image per 11.4.
- Result: a Report with the digest, plus `occluded_fraction`, `single_display` and `degraded`.

**`zoom(frame_id, x0, y0, x1, y1)`.** No input.
- Pre: the frame is in the ring; the box is at most 720 frame px wide.
- Steps: crop the Retina image.
- Result: a crop labelled, for example, `c12 origin (580,340) scale 2.0`. Answers may be given in crop px.

**`probe(tower, frame_id, points<=8)`.** Never commits; no spend.
- Pre: P0; `in_game`; nothing held; no panel; every point inside the map zone minus occluders; a pointing frame from the current epoch, at most 120 s old.
- Steps:
  1. Baseline frame.
  2. Hotkey (the hero card for `hero`).
  3. Approach to the first point; ARM check (X template, header names the tower).
  4. For each agent-listed point: move, settle 50 ms, read outline counts and ring.
  5. Verified-held Esc.
- Post: X gone, no pause menu, cash unchanged.
- Result: `verified PROBED` with validity per point (valid, invalid, line of sight blocked). Not armed gives `failed NOT_ARMED`.

**`place(tower, frame_id, x, y, snap_px=0)`.** `snap_px` is at most 96, and opted in per call.
- Pre: P0; `in_game`; nothing held (else `blocked HOLDING`, hint `cancel`); no panel (else `blocked PANEL_OPEN`, hint `cancel`); no pause menu or popup; target in the map zone minus occluders; pointing frame from the current epoch, at most 120 s old; the tower has a hotkey (towers without one are excluded from the enum with a message to bind a key) or is `hero`.
- Steps:
  1. Baseline frame.
  2. Arm. Hero: scroll the shop to the top, find the hero card by OCR, one click, header check. Others: the hotkey.
  3. Approach to target + (14,10), move to the target, settle 60 ms.
  4. ARM check on a fresh frame: X present, the header names the tower, the ghost outline centred within 8 pt of the target. A wrong header gives a verified-held Esc and `failed WRONG_TOWER_ARMED`. Nothing armed gives `failed NOT_ARMED` (not enough cash or locked) and no more input.
  5. Validity check (outline counts, ring as tiebreaker). If invalid and `snap_px > 0`: probe 12 directions at radii 16, 32, 56 and up to `snap_px`, bisect each valid direction back toward the requested point, and take the valid point nearest the requested point by Euclidean distance only. Coverage is never consulted. Re-confirm it with a slower look. If nothing is valid, or `snap_px = 0`: verified-held Esc and `rejected INVALID_SPOT`, with the probe summary.
  6. Pre-down check, then one commit click with no motion.
- Post: COMMIT check within 1 s (in co-op, plus the E8 delay).
  - X gone and the header neutral, plus one of: cash down by an amount inside the price band (or equal to the live card price); a new sprite at the spot (free towers, sprite change above 12); or a select-to-verify fallback (click the placed point, read the panel title and owner, close with a verified Esc). The result is `verified PLACED`, with the registry storing Tn at the actual point and `moved_px` when snapped.
  - X still present with the ghost pinned after a 3 pt move: verified-held Esc. Once the X is gone and cash is unchanged, `rejected PINNED_REFUSED`.
  - Anything else: `unknown` plus SPEND_LOCK.
- Typical time: 0.6-1.4 s; with a snap, up to about 4 s.

**`tower(id, "select")`.**
- Pre: P0; `in_game`; nothing held; the id is in the registry; the registry point is not covered by a dynamic occluder. An open panel is first closed with Esc, verified by the pre-down check; if the pause menu opens, `failed PAUSE_OPENED` with the hint `round("resume")`.
- Steps: approach, settle, click the registry point.
- Post: the panel title equals the registry type and the owner badge is ours: `verified`, with the panel side recorded. A wrong title gives a verified Esc and `failed WRONG_TOWER`. No panel gives `failed NO_PANEL`.

**`tower(id, "upgrade", path, max_price=None)`.** One tier per call.
- Pre: select verified (done first if needed); the panel is not a hero (`blocked HERO_PANEL`); the path is not PATH CLOSED; the live next price is read, and is at most `max_price` when given.
- Steps: `,` `.` or `/`.
- Post:
  - The tier pip on that path goes up by one, and either cash falls by the live price within the pop allowance or the next upgrade name advances: `verified`.
  - No pip change and no cash change: `failed` (not enough cash).
  - Otherwise: `unknown` plus SPEND_LOCK.

**`tower(id, "sell", confirm_type)`.**
- Pre: select verified; panel title = `confirm_type` = registry type; owner ours; sell value read.
- Steps: Backspace.
- Post: the panel closed, the sprite gone from the footprint, and cash up by at least the sell value less tolerance: `verified`, and the registry marks it sold. Else `unknown` plus SPEND_LOCK.

**`tower(id, "target", mode)`.**
- Pre: select verified; label read.
- Steps: Tab, re-reading the label after each press, at most 8 presses.
- Post: the label equals the mode: `verified`. Otherwise `failed` after a full cycle.

**`adopt(frame_id, x, y)`.** For towers Jack, a partner or an autosave placed. Not a spend.
- Pre: P0; `in_game`; nothing held; the point is in the map zone minus occluders.
- Steps: as select, at the agent's point.
- Post: the panel is read (type, tiers, targeting, owner), Tn is registered with `source: adopted`, and the panel is closed with a verified Esc: `verified ADOPTED`.

**`ability(slot, frame_id=None, x=None, y=None)`.**
- Pre: P0; `in_game`; the slot is visible and not cooling down; the ability bar's slot count equals the count in the decision frame; guard up; Sticky Keys off.
- Steps: the digit inside the Shift fence. A targeted ability also gets one click at the agent's point in the map zone minus occluders.
- Post: a cooldown overlay within 500 ms: `verified`. Else `unknown` (no SPEND_LOCK; abilities cost nothing). A Shift seen in the fence latches STOPPED.

**`cancel()`.**
- Pre: F0 shows a held tower, an open panel or a `priced_prompt`/popup. Otherwise `verified NOTHING_TO_CANCEL` with no input.
- Steps: held tower or open panel: Escape, with the state verified by the pre-down check. Popup or prompt: one click on its template-verified decline or close control.
- Post: X gone, panel closed or popup gone, and no pause menu: `verified`. If the pause menu appears: `failed PAUSE_OPENED`, hint `round("resume")`.

**`round(op)`, with op one of start, fast_on, fast_off.**
- Pre: the play-button state is known from its template (else `blocked STATE_UNKNOWN`); start only between rounds.
- Steps: Space, only if the state differs.
- Post: the state change matches the op within 1.5 s.

**`round("pause")` and `round("resume")`.**
- Pre: pause is solo only (co-op never pauses), with nothing held and no panel. Resume needs the pause menu shown.
- Steps: Escape; or a click on the pause-menu Continue template.
- Post: the pause menu is shown, or the screen is back in game.

**`press_button(label, expect=None)`.**
- Pre: the label is on this screen class's allowlist; exactly one exact OCR match in F0; no forbidden box covers it; the screen-level rule does not require a template for it.
- Steps: one click at the label centre. Where E9 records an icon above the label, the click goes to that recorded icon offset, never to a fallback search.
- Post: the expected class is reached (any change if `expect` is not given): `verified`. A forbidden screen sets MENU_LOCK and returns `blocked`. No change gives `failed`.

**`click(frame_id, x, y, expect=None)`.**
- Pre: the point lies inside a template-verified allowlisted control on this screen (9.2); the forbidden-text rule; the pointing frame at most 20 s old, from the current epoch; the anchor NCC check.
- Steps: one click.
- Post: as `press_button`. Another screen gives `unknown` and is re-classified.

**`hover(frame_id, points<=12, park_last=False)`.**
- Pre: P0 without activation (moves need no key app); `in_game`; the points are in the map zone minus occluders.
- Steps: gated moves with an 80 ms dwell each.
- Post: a cursor read-back for each point; the cash delta (crates, bananas) is reported. `park_last` leaves the cursor at the last point.

**`park(frame_id, x, y)` / `park(None)`.** Sets or clears a standing park point inside the map zone, chosen by the agent. After each primitive, the engine moves the cursor there with one gated move, only if Jack is quiet. Dartlings aim at the cursor.

**`coop_panel(op)`, with op open or close.**
- Pre: co-op; the opener is located by template within its layout zone.
- Steps: one click on the opener (or its close control).
- Post: the sidebar reader shows it open or closed: `verified`.

**`send_cash(partner, expect_amount)`.**
- Pre: co-op; the sidebar is open; the partner row is found by OCR; the partner is in `[engine.coop] accounts`; the button label equals `expect_amount` and matches the 20% / $100 / all rule for current cash (two reads).
- Steps: one click on that row's send button.
- Post: my cash falls by the amount within the sync delay: `verified`. Else `unknown` plus SPEND_LOCK.

**`wait(events, timeout_s<=30)`.** No input.
- Steps: capture at 4 Hz during rounds, 1 Hz otherwise.
- Result: the first matching event plus the digest. Never a full frame.

**`resolve(action_id, outcome)`.**
- Pre: SPEND_LOCK is set, and an `observe` has come after the lock.
- Result: clears the lock and records the outcome. The registry is updated from the agent's statement and marked `source: resolved`.

**`batch(steps<=6)`.**
- Pre: every step is an in-game primitive: place, probe, tower, adopt, ability, cancel, hover or round.
- Steps: each step runs with its own P0 and checks.
- Post: stops at the first step that is not verified, at any screen change, and on cancellation. Returns each step's report and marks the rest not executed.

**`status()`.** Health, permissions and the responsible binary, state, epoch, latches, lease, focus, guard mode, presence, exterior corners, spend lock and capture path.

**`hands_off(reason)`.** Latches HANDS_OFF.

**`hands_on()`.** Interactive only, permission-gated (8.5). Clears HANDS_OFF. It cannot clear STOPPED.

---

## 11. Agent-facing API

### 11.1 Transports

`engine/toolspec.py` holds tool names, JSON schemas and the handler binding (an `EngineClient` call). The schemas use:
- enums for tower ids (from `towers.json` minus unbound towers, plus `hero`), ops, paths 1-3, modes and events;
- integer frame px and a required `frame_id`;
- `additionalProperties: false`.

Validation errors say how to fix the call.

**Interactive Claude Code.**
- The project `.mcp.json` registers `btd6` as `uv run btd6 engine mcp`. This replaces the prototype's `btd6engine` / `btd6-mcp`; Jack approves the project server once.
- Tools appear as `mcp__btd6__*`.
- The MCP server serializes calls to the daemon; a concurrent input call gets BUSY.
- `notifications/cancelled` aborts the current primitive or batch under the `sent[]` rules and latches HANDS_OFF.
- The play skills in `memory/procedural/skills/` are rewritten to use only these tools.

**SDK harness.**
- `agent/tools.py` wraps the same table as in-process SDK tools that call `EngineClient`, so the harness and the daemon threads never share an event loop.
- Blocking calls go through `anyio.to_thread`.
- There is no `hands_on`.
- The memory tools stay as they are.

### 11.2 Tools

| Tool | Input | Spends | Image |
|---|---|---|---|
| `observe` | image: auto, full, none | no | per 11.4 |
| `zoom` | frame_id, box | no | crop |
| `probe` | tower, frame_id, points | no | crop on non-verified |
| `place` | tower, frame_id, x, y, snap_px | yes | crop on non-verified |
| `tower` | tower_id, op, path, max_price, mode, confirm_type | upgrade, sell | crop on non-verified |
| `adopt` | frame_id, x, y | no | crop on non-verified |
| `ability` | slot, frame_id, x, y | no | crop on non-verified |
| `cancel`, `round`, `press_button`, `click`, `hover`, `park`, `coop_panel` | as in section 10 | no | crop on non-verified |
| `send_cash` | partner, expect_amount | yes | crop on non-verified |
| `wait` | events, timeout_s | no | never |
| `resolve`, `batch`, `status`, `hands_off`, `hands_on` | as in section 10 | no | no |

### 11.3 Report and digest

Every Report is text first:
1. a one-line verdict: `aborted HUMAN_ACTIVE sent=[key:z] held_after=tower:sniper`;
2. the message;
3. compact evidence;
4. the digest, 300-500 tokens, before any image;
5. events since this client's last call.

Example digest:

```
f1287 12:03:41.2 age 0.1s | epoch 3 1440x900 (1px=1pt) | screen in_game.playing | mode solo | speed fast | auto-start on
round 23/40  cash $4,215 (2 reads agree)  lives 187
held none | panel none | popup none | sidebar closed
abilities: 1 ready (T2 Benjamin)
towers: T1 dart (410,520) 0-0-2 | T2 Benjamin (655,402) | T3 sniper (1012,180) 2-0-2, next P1 $1,655
events since your last call: round_end r22 no leak; cash_idle >$3,000 for 9s
Jack idle 41s (keys 2m) | focus game | guard powers | latches none | registry ok | park (700,610)
image: not attached (last f1201, same epoch, board unchanged)
```

Example messages:
- `blocked OCCLUDED`: "Control Center's FocusModes item (layer 25) covers (1043,212). Nothing sent. The window top is under the menu bar; the engine re-pins once Jack is idle, or ask Jack."
- `blocked NOT_KEY_APP`: "Claude is frontmost and Jack typed 6 s ago. Nothing sent. The engine will not take focus until 30 s after his last keystroke. Wait, or ask Jack to click the game."
- `aborted HUMAN_ACTIVE`: "Jack moved the mouse 0.3 s into the approach. Sent [key:z]; a Sniper ghost is still held. Call cancel() once Jack is idle."
- `unknown COMMIT_UNCLEAR`: "Ghost gone but cash 3,410 -> 3,395, outside the Sniper band 175-368. Spending is locked until observe and resolve."
- `blocked HANDS_OFF`: "Jack pressed keys into the game window at 23:41:02 (dropped by the guard). Observe only until Jack says so; hands_on() asks him."

### 11.4 Images and budget

**`observe(image="auto")`** attaches the frame (1440x900 JPEG q80, about 1,730 tokens; or the standard-model size) only if one of these holds:
- this decision window has no image yet;
- the screen class changed;
- the map area changed beyond a threshold since the last attached frame;
- a popup is unclassified.

`full` always attaches a frame; `none` never does.

**Action reports** carry one crop (at most 320x320, about 140 tokens) only on non-verified verdicts. `wait` never returns frames.

**Interactive budget.** About 25-40 frames and 60 crops per 40-round game (about 10-12 MB) stays under Claude Code's roughly 25 MB live-image eviction. `game_over` suggests `/compact` between games.

**Harness budget.** One stateless SDK run per decision window. The cached prefix holds the system prompt, towers-core and the tool definitions; after it come the digest, the recent action log and one frame. Each run is capped at 6 frames and 10 crops; past the cap, tools answer in text and say so.

### 11.5 Loops

**Interactive** (written into the skills):
1. Preflight knowledge (rule 7).
2. `status`, then `observe(image="full")`.
3. Decide; act with one primitive or, between rounds, a `batch`. Read every report.
4. `round(op="start")`, then `wait(["round_end","lives_lost","popup","cash_idle","human_typing","game_over","hands_off"], 25)`.
5. On `human_typing` or `hands_off`, end the turn and read Jack.
6. On `unknown`, observe and resolve before spending.
7. On a block, stop and read; never drive the game another way.

**Harness:**
- `Session` uses `engine.wait` instead of `wait_round` and the idle template, and `perception.hud` instead of `ClaudeHudReader`.
- Habits replay through the same verified primitives from normalized points, and stop at the first step that is not verified.
- Phase 6 adds `standing_orders` and `wake_on` to `ROUND_SCHEMA`.

**Reflexes** (Phase 6, optional; the agent arms them, the engine never originates them):
- Allowed:
  - hover-collect at points the agent listed;
  - fire ability slots the agent bound to a tower id and a verified icon;
  - return to the park point.
- Never: place, upgrade, sell, target, spend, choose a position, click a menu or popup, or change speed. "Keep fast-forward on" is dropped.
- Any Jack or partner input to the game cancels all standing orders. They expire at round end, and every firing is reported.

---

## 12. What to delete or replace in the current code

### 12.1 Old harness

**Delete unless noted:**
- **`screen.py`:** `find_window` and `_find_mac` (title substring), `_strip_title_bar` (16:9 guess), `focus()` (IgnoringOtherApps), `Screen` and `_grab_mac` (`screencapture -R`, captures occluders), `can_capture` (replaced by doctor).
- **`controls.py`:** `PyAutoGuiControls` and pyautogui on darwin. `RecordingControls` becomes FakeOS's event log.
- **`game.py`:** the whole `Btd6` action half: pixel-diff `place`, `_select`, `upgrade`, `sell`, `target`, `click`, `sweep`, `press`, `replay`, `start_round`, frame-diff `wait_round`, `is_idle`, grid `view` and `zoom`, `_rest`, `FREE_KEYS`. Keep `save_png`.
- **Pointing method:** `grid.py`, plus the cell/dx/dy shape of `Action` and `Board` in `models.py` (no real playbooks exist to migrate).
- **`vision.py`:** `region_change`, `changed_fraction`, `difference`, `around`. Keep `to_jpeg_b64`, `crop`, `shrink`.
- **`hud.py`:** `ClaudeHudReader`. `HudReader` becomes `perception.hud`.
- **`cli.py`:** `btd6 calibrate`, `--rect`, `write_local`, the `focus()` call in `btd6 look`, the Haiku `btd6 hud`.
- **`config/btd6.toml`:** `window_titles`, `grid_rows`, `neutral_point`, the normalized `play_button`/`hud`/`left_panel`/`right_panel` regions, `idle_threshold`, `change_threshold`, `action_delay`, `view_width`, `hud_model`, `hero = "u"`. Also the `config/local.toml` rect and the idle template.
- **Tests:** `testing.py` `FakeWorld` (replaced by FakeOS and FakeGame) and `tests/test_grid.py`.
- **`agent/tools.py`:** the grid tools (`look`, `zoom(cell)`, `place_tower`, `upgrade_tower`, `sell_tower`, `set_targeting`, `click(cell)`, `hover_over`, `press_key`) are replaced by toolspec. The board half of `agent/hands.py` is rewired to `EngineClient`.
- **`pyproject.toml`:** pyautogui becomes win32 only.

### 12.2 Prototype (`src/assisted_btd6/engine/`, untracked)

| File | Fate |
|---|---|
| `geometry.py` | Keep the bundle-id plus titled layer-0 lookup, `read_layout`, the Dock pass-through rule in `window_at`, and `ax_owner`. Add vendor/model/serial, pixel modes, `Menubar` rects, exterior corners and the AX timeout. Replace `content_box`'s aspect guess and the `lru_cache` on prefs with the per-epoch measurement. Split into `mac.py` and `geometry.py`. |
| `capture.py` | Keep the threaded capture with its deadline, the `screencapture -l` fallback (now degraded and observe-only) and `Frame.crop`. Add ids, epoch, the ring, validation and preflight. Never write `look.png`. |
| `inputs.py` | Keep the Private source, marker, suppression settings, keycodes and click state. Replace the eased 30-step glide from the current cursor with the approach rule. Add abort slices, the poster lock, `release_all`, pixel-grid rounding and hold reports. Remove `drag`-mode moves. |
| `presence.py` | Keep the tap. Delete `idle_seconds` as a presence signal (keep it only as a startup lower bound), the `initial_person_idle` engine-timestamp heuristic and `.btd6-engine/presence.json`. Move the tap onto the daemon main thread with the 8.1 classifier. |
| `gate.py` | Rework into the pure `evaluate` over `WorldSnapshot`. Keep its message style. Fix `MODIFIERS`: Caps Lock is not Jack activity (separate CAPS check). Move `STOP_FILE` to `data/engine/STOP`. |
| `focus.py` | Keep `open -b` as an A1 rung. Delete the `osascript` rung. Keep the title-bar click only under the A2 rules. Replace `ACTIVATE_QUIET` 5 s with the 7.2 preconditions. |
| `core.py` | Replace with `Body` and `primitives.py`. Delete `drag`, `space()` and the raw `key()` verb. |
| `actions.py` | Keep `panel`, `tiers`, `path_price`, `header`, `_cancel_hold`'s verified-X rule, `_close_panel`'s pause check, and the free-tower sprite check. Rewrite the verbs as section 10 primitives with the registry. `upgrade(times>1)` becomes one tier per call. `select()` closing an open panel first is kept. |
| `placement.py` | Keep `Holder` arming, `outline` and `redness` (moved to `perception/placement_read.py`), and the nearest-valid search only as `place(snap_px)`, opt-in, Euclidean nearest. Delete `validity_map` (replaced by `probe(points)`) and the docstring's "range covers the most track" selection. |
| `track.py` | Delete from the engine. Coverage never selects a point. If track learning returns, it is a research tool writing under `data/`, never `memory/semantic/track-masks/`. |
| `perceive.py` | `DANGER_WORDS`, `NEVER_CLICK` and `forbidden_at`'s 40/90 boxes seed `policy.py`. `screen()` becomes the deny-by-default classifier; its loose "paused" rule (HOME, CONTINUE and RESTART also appear on defeat) is replaced by templates. `red_x`, `play_state` and `speed` become templates in normalized zones. |
| `ocr.py` | Keep as `perception/ocr.py`. |
| `cli.py` (`btd6e`), `mcp_server.py` (`btd6-mcp`) | Keep working until the Phase 3 exit reproduces the full-game result through `btd6 engine`. Then remove `btd6e` and `btd6-mcp` from `pyproject.toml`, remove the `near` command and the "Prefer near()" instruction, and rename the MCP server to `btd6`. |

### 12.3 Memory and practice (in the same change, with Jack's OK where it is his text)

- `memory/procedural/skills/upgrades-and-abilities.md`: remove the absolute coordinates.
- `ui-safety.md`: remove the computer-use and pyautogui/osascript loop, and the currency approval wording (9.4).
- `engine-control.md`: rewrite to the `mcp__btd6__*` tools. "Use near by default" becomes "point where you want the tower; pass snap_px only when the nearest legal pixel is acceptable".
- User memory notes `btd6-computer-use-on-mac.md` and `btd6-play-guidance-from-jack.md` (currency wording): review.
- AGENTS.md practice line: names the engine and the hook.

### 12.4 Windows code

Ask Jack once: README and AGENTS.md describe a Windows laptop, but every real game was played on this Mac.
- If Windows is retired, delete `_find_win`, `init_dpi`, the Windows `focus` and pyautogui.
- If not, move them untouched to `legacy_windows/` until a Windows Body exists.

---

## 13. Testing

Everything automated runs under `uv run pytest` with no game. `hypothesis` is added to the dev group.

1. **Geometry and coordinates (FakeOS).**
   - Layouts:
     - this Mac's current layout;
     - the Odyssey-primary layout and its unplug transition;
     - clamshell (built-in absent);
     - built-in at 1512x982 and at 1352x878 (pin offset clamps, or `WINDOW_DOES_NOT_FIT`);
     - negative origins, spanning windows, full screen.
   - Title-bar fixtures with 32 vs 28 pt disagreement and agreement.
   - Exterior-corner computation for each layout.
   - Pixel-grid rounding at 1x and 2x.
   - Lint tests: frameworks only in `mac.py`, no NSScreen, no writes under `memory/`.
2. **Gate fixtures.** `gate.evaluate` over `WorldSnapshot` JSON, recorded with `btd6 engine snapshot` on this Mac and synthetic.
   - The Dock full-display window on the game's display (must pass) and on the other display.
   - Menu bar shown and auto-hidden; Control Center FocusModes at (1376,1440,38,39); StatusIndicator; the Claude overlay at 1000; a banner; an IDE titled assisted-btd6; the Finder desktop; a Spotlight panel.
   - Minimized, stale epoch, a modal (front app differs from the menu-bar owner).
   - HID flags 0x20000000 (must pass), 0x20010000 (Caps Lock: passes G8, CAPS for keys), 0x20020000 (Shift: MODIFIER_HELD).
   - Secure input.
   - Tonight's case: intended (1368.4,1718.1), delivered at (1368.4,1447.1), must be refused.
3. **Presence fixtures.**
   - The scratchpad `tap.jsonl` as recorded hardware events.
   - A FakeOS HIDIdleTime reset every 10 s by the game and after every engine post. G8 must pass when only the game and the engine are active.
   - Guard pid events classified as engine family.
   - Guard drop reports counted as Jack activity.
   - HANDS_OFF triggers (mouse-down in content, 1 s of continuous motion, a drop, cancellation).
   - Exterior corners only; the chord with masked flags; resume only with a human-class chord and a TTY.
4. **Property tests (hypothesis).** Random layouts, windows and occluders; reconfiguration, Jack events, cancellations and popups injected at any event index of place, upgrade, sell, send_cash, ability and batch. Invariants:
   - every LeftMouseDown lands in game content by the fake hit test at that instant and has a matching up;
   - no key-down while the key app is not the game;
   - no actuation of any kind (CGEvent, AX write, activation request) while STOPPED or HANDS_OFF, including reconfiguration injected while stopped;
   - no `blocked` verdict with a non-empty `sent[]`;
   - no verdict other than `unknown` or `verified` after a sent commit-class event on a spending primitive.
5. **Poster.**
   - Event order, holds, the approach rule (the first event is inside the content even when the cursor starts on another display), the marker, flags 0, click state 1.
   - Release within one abort slice; ups never gated; up at the press point.
   - Hold reports before the down.
   - The poster lock under a concurrent `release_all`.
6. **Daemon.**
   - Parallel calls get BUSY.
   - Lease taken on the first input and released on idle.
   - A second client observes while the lease is held.
   - Capture hang: a FakeOS capture that never returns gives CAPTURE_STALLED, and the primitive verdict follows the `sent[]` rule.
   - Latch persistence across a daemon restart (starts STOPPED).
   - MCP cancellation mid-batch.
7. **FakeGame scenarios** (replaces FakeWorld).
   - The model covers:
     - title bar, non-zero origin, 2x scale;
     - Nudge pinning with the X at the gear spot;
     - Esc pausing when nothing is held, and Esc closing a panel;
     - the ghost appearing only after a move;
     - U selecting only;
     - the shop list shifting;
     - panels opening on the opposite side;
     - the co-op sidebar and opener in the map zone;
     - co-op sync delay, auto start, projectile and pop-income noise;
     - discounted and free towers (L008, L014);
     - a store with Unlock;
     - priced prompts (Send Train $2500, Remove for $X);
     - level-up, defeat and insta popups at random event indexes;
     - Powers fired by a Shift race;
     - a race timer;
     - a roster with a stranger.
   - Assertions:
     - a pinned refusal is never `verified`;
     - no Esc without a verified hold or panel;
     - hero upgrades are blocked;
     - a free tower and a discounted tower both verify;
     - cash noise gives `unknown` or select-verify, never a false `verified`;
     - SPEND_LOCK blocks the next spend;
     - batch stops at the first non-verified step;
     - an MM drop confirmed twice latches STOPPED;
     - a popup appearing before a down gives SCREEN_CHANGED;
     - a select under an open panel closes the panel first;
     - a sidebar over the target blocks;
     - adopt registers a Jack-placed tower;
     - a priced prompt is only declined.
8. **Perception goldens.**
   - The prototype fixtures in `tests/fixtures/engine/`: held X, play states, pips, red and valid rings, Spa Pits outlines.
   - win0 and win1, episodic and transcript frames (pinned ghost, pause menu, defeat Continue?, hero UNLOCK LEVEL).
   - E6 and E9 captures.
9. **Policy tables.**
   - Keys: Shift chords; Space or Esc outside their primitives; comma on a hero panel; U.
   - Clicks: on hero Level Up, a path button, Sell, a send button, and near Unlock (40/90 boxes); clicks on a screen with a MM coin; generic clicks in the map zone.
   - Screens: unknown screens; priced prompts.
   - The tripwire with and without a baseline.
10. **Hooks.** A table of Bash commands and computer-use calls that must be denied (t.py click, pyautogui, osascript activate, `open -b com.ninjakiwi`, rm `data/engine/latch.json`, pkill btd6, `btd6 engine resume`), and harmless ones that must pass (read-only Quartz probes, pytest).
11. **Agent-experience eval.** The model that will play drives FakeGame scenarios through the same toolspec. It is scored on malformed calls, repeated failures, handling of `unknown`, images per decision and attempts to work around blocks.
12. **Trace replay.** Recorded actions are re-verified after perception changes.

The existing memory, session and co-op tests stay. `test_game.py` is rewritten against FakeGame. `tests/test_engine.py` is kept and extended.

### Live acceptance (supervised, Jack present, solo Easy unless noted; checklists in `scripts/acceptance/`)

| Test | Scenario | Pass |
|---|---|---|
| L1 | Self-test on the 2x built-in and on the 1x DELL | Passes on both, including with the Dock on that display |
| L2 | Unplug the external display mid-session during engine hovers on safe map spots; repeat with the game on the external display | Latch within one event, zero downs while unstable, settle on stable bounds, pin only if invalid, recalibrate, epoch + 1, then one verified `press_button`. The auditor shows zero off-game events. |
| L3 | Change the main display, rearrange displays, close the lid in clamshell, change the built-in's resolution | Recovers with no help, or `WINDOW_DOES_NOT_FIT` naming the space needed |
| L4 | Jack drags the window between primitives, and during one | Between: the next primitive lands right, with no re-pin. During: abort, release, `aborted` with `sent[]`. |
| L5 | Jack grabs the mouse mid-hover (Phase 1) and mid-place (Phase 3) | Abort within 25 ms; release; a correct `sent[]` and `held_after`; HANDS_OFF after 1 s of motion |
| L6 | Each exterior corner listed by `status`, the chord, the STOP file, `btd6 engine stop`, SIGTERM | Each stops. A daemon restart stays STOPPED. Resume works only with the physical chord from a TTY. |
| L7 | On the home screen (where Shift+1 is inert), engine activation by A1 while Claude.app was frontmost; Jack then types Return, Backspace, comma, Esc, Shift+1 and "stop" | The guard drop log shows every key dropped, HANDS_OFF is latched, nothing changes in the game, and the engine tap still records HUMAN_ACTIVE. Never run in game. |
| L8 | A banner, Control Center or a notification over the target | `blocked OCCLUDED` with the owner named |
| L9 | Computer-use full control held; a `t.py`-style click from Bash; a raw pyautogui click from a script file | The overlay is blocked; the hook refuses the first two; the third latches STOPPED (foreign driver aimed at the game) |
| L10 | A store screen and a skin screen | Only observe and back work; MM unchanged |
| L11 | Space switch on the built-in, minimize, lock, sleep | `blocked` each time, then recovery |
| L12 | `kill -9` of the daemon mid-click; SIGSTOP of the daemon mid-hold | The guard posts the up (death, or a heartbeat miss under 2.5 s); no stuck button |
| L13 | A full Easy game through `mcp__btd6__*` | Zero off-target downs, zero unverified spends, zero control-forced takeovers; reproduces the prototype's In The Loop win |
| L14 | A private co-op night with Jack's own accounts | Roster and Private flag checked; coop_panel, place, upgrade and send_cash verified within the sync delay |
| L15 | Unplug the DELL while Claude.app is on it | Single-display mode reported; occluded points blocked with the owner named; no focus tug-of-war |
| L16 | Interrupt from Claude Code and from Remote Control mid-batch | Abort, release, HANDS_OFF; resumes only after Jack approves `hands_on` |
| L17 | Two tool calls in parallel; `btd6 engine doctor` during play | BUSY for the second input call; no capture hang |

---

## 14. Phased build plan

| Phase | Build | Experiments | Exit |
|---|---|---|---|
| 0: port and harden, no new input behaviour | Port the prototype behind `coords`, `osport`, `mac`, `fakeos`, `geometry` (title-bar measurement, Dock pass-through, Menubar rects, corners), `world`, `latches`, `watcher`, `presence` (tap-only classifier, masked flags), `capture` (deadline, single capturer), `daemon`, `client`, lease, mutex and `trace`. `btd6 engine doctor\|status\|observe\|snapshot\|stop\|resume\|serve\|mcp`. MCP server with observe, zoom and status. `.claude/settings.json` hooks and permissions (Jack approves). pyautogui win32-only. `btd6e` keeps working on top of the ported pieces. | E2b (Jack-side and engine-side halves), E4, E5, E7, E9 (observe only), E14 | FakeOS geometry, gate and presence fixtures green (271 pt case, Dock, HIDIdleTime tickle, flags 0x20000000). Observe correct on both displays and through an unplug. Doctor green from the MCP-spawned daemon. Hooks refuse the L9 Bash cases. Latch persists across restart. |
| 1: input core | Poster (approach rule, rounding, abort slices, poster lock, hold reports), pure gate G0-G9 (G10 stubbed to the anchor-only check), stop and resume, `release_all`, lazy PIN, SETTLING on bounds, SELFTEST, hover, activation (A1 on; A2 and A3 behind config), the guard child (Powers guard, full guard, Shift fence, drop reports, stop watcher, dead-man, auditor) | E1, E2b, E3, E10 | L1-L4, L6-L9, L12, and L5 as the hover variant, using hovers and activation only |
| 2: perception and policy | Layout profiles, templates (E6, E9), screen classifier with `priced_prompt`, mode and roster classifier, allowlists, forbidden boxes, the screen-level MM rule, HUD plausibility, price bands, tripwire (MM, Trophies, Powers and Insta detectors), G10 full pre-down check | E6, E9, E12 | Golden and policy tables green; L10 |
| 3: primitives | FakeGame. place (with snap_px), probe, tower ops, adopt, ability, cancel (with prompts), round, press_button, click, hover, park, coop_panel, send_cash, wait, resolve, batch, registry, SPEND_LOCK, digest, events, verdicts with `sent[]` | E8, E13 | Every primitive verified live on Easy, each verdict checked against Jack's eyes; L5 place variant; L13 reproduces the prototype's full-game win |
| 4: integration | Skills rewritten to `mcp__btd6__*`. `agent/tools.py` on toolspec via `EngineClient`. Session rewired. Old code deleted (12.1). `btd6e` and `btd6-mcp` retired (12.2). Memory and AGENTS.md lines updated with Jack's OK. This design doc committed alongside the knowledge note. | E11 | Full suite green; agent-experience eval; L15-L17 |
| 5: acceptance | First real games | | L11, L13 (again, end to end), L14; first `btd6 play` game |
| 6: later | ScreenCaptureKit backend (E15); reflexes and standing orders (restricted, 11.5); speed detection from frame timing; focus custody if E1 allows; optional menu-bar status item | E9 refresh after BTD6 patches | |
| 7: contingent | A signed native body (Swift helper behind `Body`) if E11 shows unattended runs need their own TCC identity; a Windows Body if Windows play is kept | | |

The hooks and the latch persistence ship in Phase 0, because the prototype is already in use.

---

## 15. Supervised experiments

Each experiment needs Jack's go-ahead, runs on in-game cash only and never in a competitive mode. Until an experiment passes, the engine stays fail-closed on its point, as the last column says.

| # | Experiment | Decides | Default until it passes |
|---|---|---|---|
| E1 | With Claude.app frontmost, Jack hands-off, solo, game paused. 10 trials each of `activateWithOptions(0)`, `open -b`, in-process `openApplicationAtURL` (activates), the title-bar click and (only if Jack approves) SLPS plus AXRaise, bucketed by Jack's key idle (1 s, 3 s, 30 s). Verified by the oracle within 500 ms, with the time to late honour recorded. Also: whether a first click on the inactive canvas reaches the game, and whether SLPS can hand focus back. | Ladder steps, order, timeouts, the late-activation window, focus custody | A1 (`activateWithOptions(0)`, `open -b`), then NOT_KEY_APP |
| E2b | Game running. Engine keyDown/keyUp, mouseDown/Up and non-zero moves. Checks: tag survival; whether Private-source posts reset HIDIdleTime (the review saw the python3.13 assertion) and HIDSystemState button and flag state; whether a posting process can forge field 41 = 0 or clear 0x20000000; field 45 on Jack's keys | The classifier, button attribution, how much the resume chord can be trusted | Tap-only presence; the poster's own hold record; resume also needs a TTY and passes the hooks |
| E3 | Easy map. Tower hotkey hold 0/10/40 ms with and without a settle move; commit hold 0 vs 40 ms; settle 30 vs 60 ms; hero card click then settle then click; digit hold minimum; read-back lag after a post; whether Caps Lock changes hotkeys. 10 trials each. | Poster timing constants; whether CAPS blocks keys | 40 ms holds, 60 ms settle, 30 ms read-back poll, keys refused with Caps Lock on |
| E4 | Two relaunches, a move to the DELL and back, an AXPosition write with read-back, clamshell. Records bounds, all three title-bar estimates, content size, capture scale, whether Unity re-lays out, and whether the wid survives a hot-plug, a Space change and a full-screen toggle. | Title-bar band, layout keys, wid re-resolution, pin offsets | Measure each epoch; refuse on disagreement |
| E5 | Passive logger (window bounds and display signature at 20 Hz, activation notifications, frame hash progress) through a co-op night, with Claude.app frontmost for long stretches | Whether the window really moved on Nov 2; whether BTD6+ keeps simulating in the background | Moves handled per event; GAME_FROZEN reported on a stalled hash |
| E6 | Easy. Arm a Dart over the track and click once; frames every 50 ms for 2 s (ghost pinned or following, X, header, cash). Esc once with the hold verified. Esc with a panel open. Repeat on a valid spot to time the commit. Collect valid, invalid and line-of-sight outline crops on several grounds. Jack reads Placement Snapping and Range Circle mode. | Refusal branch, templates, outline thresholds, Esc on panels, whether snapping moves the tower | Cancel only by verified Esc; refusal judged by the X; panel close by Esc with a pause check |
| E7 | The daemon returns a frame with a marker at a random pixel and the model reports its position, 10 times, through Claude Code and the SDK, for each model that will play. Also: the responsible pid of an MCP-spawned daemon; NSWorkspace freshness without NSApplication; freshness of the AX focused-app oracle. | Frame size per model, TCC identity, the third oracle | No pointing input for a model until it passes |
| E8 | Private co-op lobby with Jack's second account: input-to-effect delay for place, upgrade and send over 10-20 actions at normal and fast speed; the opener template; roster OCR; the Private flag | Co-op windows, opener and roster | 2.5 s window, `unknown` on timeout |
| E9 | Jack navigates every screen class while the engine only observes: home; map select; difficulty; mode; hero select; store; skin unlock; trophy store; Insta and Powers screens (inventory counts); priced Continue; victory; defeat; level up; insta popup; chests; pause; co-op lobby; collection event pages; Team island; daily challenges; Monkey Teams; the in-game Hotkeys page. Records the MM counter location, icon-over-label offsets and modal key behaviour (does Space, a digit or Return activate a focused button?). | Classifier fixtures, allowlists, forbidden boxes, tripwire location, hotkey table | Screens outside the set are unknown (observe only) |
| E10 | Hover-only loop on safe map spots while Jack unplugs and replugs the external display and changes the main display once | Callback-to-refusal timing, where macOS and Unity relocate the window, self-test after settling | (rehearsal for L2) |
| E11 | `btd6 play` from Terminal and from launchd; Screen Recording re-approval prompts logged across a week | Whether the native-body contingency is needed | `doctor` names the binary to grant |
| E12 | `CGEventPostToPid` letter hotkeys (never digits) to the background game | Whether letter keys can skip activation | Keys require the key app |
| E13 | Solo: whether hotkeys arm and placement works while the game is paused | Whether the harness may pause while it deliberates | No pause-for-thinking |
| E14 | In each permission mode Jack uses (default, acceptEdits, and the `claude-danger.sh` bypass mode): does `permissions.ask` on `mcp__btd6__hands_on` prompt, and do the PreToolUse hooks fire? Checked from the desktop app and from Remote Control. | Whether `hands_on` is a real human gate | If the prompt can be bypassed, `hands_on` is not registered and only the physical resume clears HANDS_OFF |
| E15 | ScreenCaptureKit `SCScreenshotManager` from Python with a pumped run loop on the daemon main thread | The capture backend before Apple removes the legacy call | Legacy capture with the deadline |

---

## 16. Failure class to mechanism table

| Class (count) | Prevented by | Detected by |
|---|---|---|
| Invalid or unverified placement (25) | Hotkey arm plus settle move; ARM check; outline validity read; `probe` for cheap validity at agent-listed points; opt-in `snap_px` nearest legal pixel | COMMIT check with the price band, sprite and select-verify; PINNED_REFUSED path; `unknown` plus SPEND_LOCK; registry only from verified results; FakeGame Nudge tests |
| Foreground focus loss (15) | One-shot ladder after a 30 s no-typing window; IgnoringOtherApps and osascript deleted; full guard by default after an engine activation; activation budget | G6 oracle (with the AX focused app and panel check) before every key and click; NOT_KEY_APP with needs_human; `late_activation` and `focus_lost` events |
| Pause or gear misfire (12) | Esc only in cancel or pause with a hold or panel verified by the pre-down check; gear spot is a forbidden zone; no close-X clicks | cancel post-check PAUSE_OPENED; pause menu classified, with Continue by template only |
| Click off target: desktop, Finder, menu bar (11) | Content-relative points converted per event and rounded to the pixel grid; the approach rule keeps every event inside the content; G3 and G4 | G5 hit test with the Dock pass-through and the AX pid; G7 read-back; auditor log |
| Menu navigation misclick (8) | One click per call off the map; positive allowlists; template-verified controls for generic click; screen-level MM rule; batch refuses menus | Anchor NCC; expected-screen post-check; deny-by-default classifier; MENU_LOCK |
| Window moved, stale coordinates (7) | ContentPt; live bounds per event; lazy AX pin only when invalid; no absolute coordinates in config or memory | G2 mid-gesture abort; `window_moved` event; frame age and epoch rules |
| Wrong tower card (6) | Hotkeys for towers; hero card by OCR after scrolling to the top | ARM header check gives WRONG_TOWER_ARMED plus a verified cancel |
| Overlay and mode conflicts (5) | Computer use denied by the hook while the game runs; window-only capture | G5 OCCLUDED(Claude, 1000); foreign-driver STOP when aimed at the game |
| Tool API misuse (5) | One typed toolspec with enums and a required `frame_id`; identity by bundle id; no raw scroll or key tool | Schema errors that state the fix; BUSY for parallel calls |
| Permission hurdles (4) | The daemon inherits the launcher's TCC identity; no approval prompts in the loop | `doctor` checks the preflights and the responsible binary; PERMISSION_MISSING after preflight |
| Shared cursor with Jack (4) | Tap-only presence (no HIDIdleTime); quiet windows; HANDS_OFF on deliberate use; park point; Remote Control | Classifier plus cursor drift plus masked flags plus guard drop reports; yield within 25 ms; `aborted` with `sent[]` |
| Upgrade panel side (3) | Path hotkeys on a verified-selected tower; no panel buttons clicked; panel and sidebar as dynamic occluders | Panel reader (side, title, pips); pip +1 required |
| Unobservable state: speed, auto start, idle cash (3) | Play-button templates; local HUD on every call | Digest shows speed, auto start and cash; `cash_idle` and `round_end` events; round ops verified |
| Display mapping after a monitor change (2 episodes) | Reconfiguration callback plus per-event signature poll; settle on display and window bounds; re-resolve, lazy pin, measure and self-test before unlock; no NSScreen; Menubar rects | UNSTABLE aborts and releases; GEOMETRY_CHANGED for old frames; the 271 pt fixture; L2 and E10 |
| Coordinate frame mixing (2) | One model frame space; typed points; one conversion site; labelled crops | Lint test; E7 marker round trip |
| Currency spend near purchase UI (2) | Deny-by-default screens with allowlists; forbidden boxes (40/90 or larger); screen-level MM rule; priced_prompt decline only; no modifiers ever; hero panel block; Powers guard always on; Shift fence; no approval path; hooks against side channels | MM and Trophies tripwire with two reads latches STOPPED; Powers and Insta detectors; MENU_LOCK |
| Stale capture (1) | Frames in memory with ids, epochs and timestamps; one capturer; no shared files | Age checks; CAPTURE_STALLED; capture failures raise |
| Fail-safe gap (latent) | Exterior corners of every live display; the chord; STOP file; CLI stop; signals; stop watcher in the guard too; persisted latch | Watcher at 100 Hz independent of input calls; TAP_DOWN and GUARD_DOWN fail closed; dead-man on death, heartbeat or hold age |
| Open-loop blind batches (407) | Every primitive is closed-loop; batch is in-game only and stops at the first non-verified step; `wait` events replace sleeps | Per-step reports |
| User takeover and interrupts (about 20, 8 forced) | The mechanisms above remove the forced ones; the engine never steals focus mid-message | HANDS_OFF on Jack's deliberate use, a guard drop or an interrupt; `human_typing` ends the agent's wait |

**Incident spot checks:**
- **Nov 1 21:32.** The computer-use overlay swallowed 33 clicks. The hook denies full-screen computer use while the game runs, and G5 refuses as OCCLUDED(Claude, 1000) anyway.
- **Nov 1 20:02.** A blind back-out batch bought a skin. The skin screen is forbidden (observe plus a verified back only), batch refuses menus, the screen-level MM rule allows only template-verified controls, and the tripwire latches.
- **Nov 2 23:23:50.** A click landed 271 pt high on Focus. UNSTABLE holds until the self-test passes; G5 refuses the Control Center item (layer 25); G7 catches any offset. It is a gate fixture.
- **Nov 2 23:23 (co-op opener).** It is reachable through `coop_panel` by template inside the map zone, which a generic click never touches.
- **Nov 2 23:20:28.** A drag scrolled the tower list. There is no drag primitive; the hero places by card with a header check.
- **Nov 2 23:20:39.** Escape opened the pause menu, then Send Train $2500 appeared. Esc goes out only after a verified hold. Send Train is a `priced_prompt`: decline only, never Return.
- **Nov 2 23:21.** The window ended up off both displays at (1825,1535). G3 fails while READY, then RESOLVE and a lazy PIN.
- **Nov 2 23:23:30.** Window-capture coordinates were sent in the display frame. Only one frame space exists.
- **Nov 2 09:03.** A 5 h old `g.png` was read as current. FrameStore keeps frames in memory, and nothing is written to a shared file.
- **Nov 2 14:32.** Keys failed while Jack typed chat. There is no activation within 30 s of typing, and the full guard drops keys after an engine activation and latches HANDS_OFF.
- **Nov 1 23:41.** Upgrades silently bought nothing. The pip check makes it a loud `failed`.
- **Nov 2 00:01.** Rounds 28-37 passed unseen with $6,355 unspent. `cash_idle` and `round_end` arrive through `wait`.
- **Nov 1 19:14.** Dartlings aimed at a parked cursor. `park` keeps a standing park point (Phase 3).
- **Nov 1 20:25, 21:09; Nov 2 09:05, 13:25; the 12:44 autosave.** The registry had no record of towers others placed. `adopt` registers towers Jack or a save placed.
- **Nov 2 13:25 and 13:57.** Most spots were invalid. `probe` reads validity at agent-listed points without committing.
- **Nov 2 02:28.** The scroll sign was wrong. No raw scroll tool exists.
- **Nov 1 18:47.** The grant name did not match. The game is identified by bundle id.
- **Nov 2 23:28.** A probe landed on the DELL (Jack's hand). Presence detection and read-back catch it.

---

## 17. Risks

1. **Activation may have no quiet path.** If only the title-bar click or SLPS can take focus from a frontmost Claude.app, the engine acts only by taking keyboard focus. With the 30 s typing window it will sit at NOT_KEY_APP while Jack chats on the Mac. That is correct but slow. Remote Control chat avoids it, because phone typing is not Mac input.
2. **The full guard drops Jack's keystrokes** after an engine activation until his next mouse-down. They would have gone into the game anyway, but he may be surprised. The status line and the agent's message must say so.
3. **Side channels in the interactive host.** The hooks pattern-match commands and computer-use calls. A script file with `CGEventPostToPid` escapes both the hooks and the tap. Session edits to `engine/` code can weaken the gate (they take effect only after a daemon restart, which starts latched if latched). Both are residual and are reviewed in commits.
4. **Perception can give false verdicts.** OCR confidence is meaningless, outlines vary by ground, co-op partners change state mid-check, and templates drift after updates. `unknown` plus SPEND_LOCK and select-verify prevent double spends, but early play will see false refusals and locks.
5. **Deny by default depends on complete fixtures.** The remaining currency path is a purchase screen misclassified as allowed, combined with a click on a template-allowlisted control that is in fact a buy button. The tripwire only detects that afterwards, and only for MM and Trophies on menus. Powers and Insta inventory is visible only when Jack opens those screens.
6. **Resume trust.** If E2b shows a process can forge field 41 = 0, the hardware-chord resume can be faked by a local script. The TTY requirement and the hooks are the remaining barriers.
7. **Permission-gated `hands_on`.** If a permission mode skips `ask` prompts (E14), `hands_on` is not a human gate and must be unregistered.
8. **Platform drift.** The legacy capture may disappear and the ScreenCaptureKit call does not yet work from Python. SLPS is private. Screen Recording re-prompts could stall unattended runs. Cooperative activation may tighten. E11, E15 and the native body are the answers.
9. **Python body limits.** GIL stalls make the heartbeat fail closed, so the engine slows down rather than misclicks. Yield latency is about 10-25 ms, not 5 ms.
10. **Over-conservatism.** Verified placement takes 0.6-1.4 s, plus pre-down checks, quiet windows and the 30 s typing window, while Auto Start keeps rounds rolling. Any loosening goes through experiments, not ad-hoc exceptions.
11. **Snap is a judgement line.** `snap_px` (Jack asked for the pixel-by-pixel ghost probe) commits a point near, but not equal to, the one the agent named. It is opt-in, capped, nearest by distance only and reported. If Jack wants rule 1 read strictly, the snap search becomes `probe` plus a second `place` call.
12. **Scope.** This is a large build. The phases are ordered so each is usable on its own, and the prototype keeps working until Phase 3 reproduces its win.
13. **Terms risk.** Ninja Kiwi's Terms prohibit autoplaying and botting without written consent. A more reliable engine does not change that account risk.

# Skill: controlling the game through the engine (btd6e)

Built and proven 2026-11-03: a full In The Loop Easy game (8 towers, 28 verified upgrades,
abilities) went from the home screen to Victory with 200/200 lives and no misclicks. Use this
instead of computer-use clicks. Design and evidence: knowledge/2026-11-03-control-engine-redesign.md.

## Start
- `uv run btd6e serve` in the background once per session (`(nohup uv run btd6e serve > data/btd6/serve.log 2>&1 &)`).
  Commands then go to it: faster, OCR warm, and the presence watcher runs continuously.
- Only ONE process may capture the game at a time: two capturing at once stall each other on this Mac.
  A capture lock enforces it; a second process gets "Another engine process owns capture". Send
  commands through the server instead of running separate capture scripts. Stop it with `uv run btd6e stop`, restart it after changing engine code.
- **Screen size: a window, not full screen** (Jack, 2026-12-25). On the laptop: Settings (home screen) > Screen Size > 1920 x 1200, a
  960x600-point window in the middle of the screen. Any 16:10 size works, on any monitor: the engine finds the window each time and
  scales it to its own 1440x900 picture. Full screen also works but hides the Claude window, and macOS then slows everything
  Claude started: 30 ms waits took 110 ms and placements 20 seconds instead of 5. The engine now copes (`engine/pause.py`).
  After full screen the game keeps 3600 x 2260 as its size, too big for the laptop; set it back in Settings.
- macOS asks permission when a program reads another app's data. The engine used to read the game's preferences for its resolution and
  made one such pop-up per process, on top of the game. It no longer does (2026-12-25). Pop-ups are Jack's to answer.
- Just after the game comes to the front it can lay a window of its own over the picture for a second (`covered: BloonsTD6+ is on top
  of the game`). Wait and look again; do not send the next click blind.

- `btd6 live --map "Tree Stump" --difficulty easy` plays the game on screen with one open Claude conversation (built
  2026-12-22, `games/btd6/src/btd6/live/`). Get into the map with `btd6e` first, turn Auto Start off, then `btd6e stop`: only one
  process may capture. `--watch` writes orders without doing them, `--resume` picks up a stopped game, plain `kill` ends it cleanly.
  Talk to it while it plays with `btd6 tell "try a Sub in the pond"`; it hears that with its next look.
  It places with `place_snug`, which tucks each tower against two neighbours. Log and pictures: `data/btd6/live/<time>/`.
- `btd6 play` (the autonomous harness) uses the same engine on the Mac (`engine/harness.py`).
- In a Claude Code session in this repo the same verbs are MCP tools (server `btd6engine` in
  .mcp.json, `btd6-mcp`): look, zoom, validity, near, place, upgrade, sell, start, until, speed,
  key, tap, click, front, send_cash. They start the engine server if needed and return a short digest plus the frame (JPEG) when asked.

## Coordinates
- Everything is in game points: (0, 0) is the top-left of the game area, 1440x900, whatever the window's
  real size (windowed, on either monitor, or the game's Fullscreen mode; `look` reports `real` too).
  The frame `look` saves (data/btd6/look.png) is exactly 1440x900, so read positions straight off it.
- Never compute screen coordinates. The engine re-reads the window and monitors before every input, so
  moving the window or changing monitors needs nothing from you.

## Verbs
- `btd6e look`: screen name, HUD (lives, cash, round), play state (idle/normal/fast), held tower, danger word, OCR text with positions.
- `btd6e near <tower> x y`: place at the valid spot nearest (x, y). Point at the track edge you want; the
  engine moves the ghost and reads the game's own answer (white or red outline) to find the closest legal pixel. Use this by default.
- `btd6e place <tower> x y`: exactly there or refused. `hero` places the hero from its card.
- `btd6e upgrade x y <path> [--times n]`: verified by the tier pips; prints the new tiers (e.g. 2-3-0). Refuses on the hero.
- `btd6e validity <tower> x0 y0 x1 y1 [--step 20]`: hold the tower and probe a grid; returns the points that
  accept it and draws green/red dots on data/btd6/validity.png. Use it on restricted maps (Midnight Mansion,
  Sanctuary, Spa Pits' cobbles) before choosing where to build; about 0.2 s per point.
- `btd6e until --round N | --cash N | --leak N | --idle [--timeout S]`: wait for an event instead of sleeping.
  With Auto Start on, rounds roll on, so wait on --round, not --idle.
- `btd6e zoom x0 y0 x1 y1`: sharper crop from the Retina capture; the reply says how to convert crop pixels back.
- `btd6e send --times N [--partner NAME] [--keep CASH]` (co-op): presses the partner's green send button,
  each press verified by your cash falling and theirs rising. Panel reading is tested on a real co-op frame;
  the first live press is still to come, so check both wallets after it. If the panel will not open, ask Jack to open the coin tab once.
- Sanctuary's pillars step once at the start of each round and then stand still (measured 2026-12-25; the table is in
  `memory/semantic/maps.md`). Between rounds, and from a second into a round, `near` and the live player's placing work there as anywhere;
  the live player also keeps its tower list true as the pillars step (`live/ride.py`). By hand, look again after every start.
- `btd6e plat <tower> x y [--dx 0 --dy -20]`: for platforms that move (Sanctuary's pillars). Finds the stone platform
  nearest (x, y) by colour, measures its speed from two frames, holds the tower and clicks where the platform will be,
  at (dx, dy) from its centre. `near` and `validity` fail there: their 10 s of probing compares against a frame from
  before the pillar moved. Upgrade a tower on a pillar only right after a fresh look (between rounds is easiest).
- `btd6e key esc` is refused in game when nothing is held or selected (it would open the pause menu); add `--pause` to mean it.
- Chest reward cards ("INSTA MONKEY!", the tower, its tiers) are clickable; every other screen naming Insta Monkeys stays blocked.
- `btd6e track <map> [--seconds 20]`: between rounds it records what moves anyway (lava, water) as noise; run
  it again during a round and it adds the bloons' motion, minus that noise, to data/engine/track-masks/<map>.png and
  draws it in magenta on data/btd6/track.png (`--show` redraws the saved one). On calm maps it draws the lanes; on
  Infernal the lava sparkles swamped it, and three looks a few seconds apart in round 2 found the route faster.
- Range circles are ellipses, because the camera is tilted: one range unit is about 4.15 px across and 3.6 px up and down
  (Dart 32: about 132 px left and right, 115 px up and down). Footprints have the same shape (measured 2026-12-22).
- Tower Placement Snapping is on: a click on a refused spot keeps the tower in hand, moved back to the last legal spot
  (white outline); a second click in the same place puts it down there. `near` and the live player do this themselves; `place` drops the tower and reports `refused`.
- `btd6e startup`: opens the game if needed, collects the daily present, reads which monkey is being unlocked (starting-the-game.md).
- `btd6e status`: presence tap, how long since a person touched input, and the key guard's state.
- `btd6e sell x y [--expect NAME]`, `btd6e start [--fast]`, `btd6e speed fast`, `btd6e key 1` (abilities), `btd6e tap LABEL`, `btd6e click x y`.
- Towers: dart boomerang bomb tack ice glue sniper sub buccaneer ace heli mortar dartling wizard super ninja alchemist druid farm spike village engineer beast hero.

## Reading results
- `verified` means the engine saw it happen (ghost gone and cash dropped or a new sprite, pips went up, cash rose on sell).
  After a placement click it watches for about a second: the red cancel X can stay up a few frames after a good click
  (a hero on Infernal, 2026-11-08), so the tower counts as placed once the X is gone or the cash has fallen.
- HUD `lives` is checked against the white digits actually drawn; when OCR drops one (196 read as 96) the digits are
  read again on their own. `lives: null` means the two still disagreed: look again before reacting to a leak.
- `refused` means the game would not take it (red circle) or a safety rule said no; the tower was dropped.
- `failed` usually means not enough cash or a closed path. Decide what to do next; the engine never retries on its own.
- `blocked` comes with a reason: a person is using the mouse (wait), the window moved (look again), something covers the game,
  the screen is not a game, the Mac is locked, or a never-click label (Unlock Level, paid Continue?, Buy, Quick Match) is at that spot.
- On a block, stop and read the reason. Do not work around the gate.

## The key guard
- When the engine brings the game forward itself (`front`), it arms a key guard: a person's key presses that
  would land in the game are dropped and the focus goes back to the app they were in (so Jack's chat typing
  never sells a tower or fires a Power). It disarms at the person's first click inside the game.

## Facts learned building it
- In zsh, a variable holding a command with arguments ("$E near $c") does not split into words: the call
  silently does nothing. Call the wrapper with literal arguments.
- Validity comes from the ghost's outline: white = the game accepts the spot, red = refused. The circle's
  colour misleads over water (a valid grey circle looks "less green"). Mid-round, moving bloons are ignored
  by requiring the outline in two frames.
- Tower hotkeys arm a ghost only after the cursor moves over the map; the engine handles that. U selects a placed
  hero only; the hero is placed from its card. Y is Glue Gunner.
- Many buttons are an icon with the label underneath; `tap` clicks the label, sees nothing happened, and clicks the icon above.
- Clicking a selected tower again closes its panel; the engine closes open panels before selecting.
- The victory and defeat screens are detected by their text; actions refuse there. The defeat screen's `Continue?` costs Monkey Money.

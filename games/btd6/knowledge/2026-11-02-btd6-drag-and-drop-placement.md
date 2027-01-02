# BTD6 precise tower placement: drag and drop, nudge, hotkeys

Date: 2026-11-02. Web research only, no game control. Trust levels: B = fan/guide site (moderate), C = forum/anecdote or my inference (low). Nothing here is from Ninja Kiwi docs, so verify in game.

## Placement modes

- Tap-to-place / hotkey: select tower, ghost follows the cursor, click to place. (B/C)
- Drag and drop: press on the tower icon in the shop, drag onto the map, release to place. (B)
- Nudge mode (setting "Disable Nudge Mode", default reported as nudge ON, so the disable box is unchecked): releasing over an invalid spot leaves the ghost where it is instead of snapping back to the cursor. Then press and hold away from the tower and drag; it moves slowly in tiny steps for pixel-level adjustment; release over a valid (non-red) spot to place. Disable Nudge Mode ON: the ghost keeps following the cursor, snapping to it as soon as the cursor is on a valid spot. Sources: bloon.games (B), primagames.com (B). One source says the default may differ by platform.
- Drop & Lock: mobile option per a Steam discussion (C): drag to the spot, tower locks, then nudge by swiping anywhere on screen. Not confirmed for desktop.

## Ghost and blocking

- Range circle shows under the ghost while placing; it turns red when the spot is invalid (B). Blockers: the track, deep water (for land towers), other towers and obstacles (the last two are general game knowledge, C).
- Water towers (Monkey Buccaneer, Sub) need water; land towers cannot go in it.

## Hotkeys

- Hover the cursor where you want the tower, press its hotkey (e.g. Q Dart, W Boomerang...), the ghost appears at the cursor, then click to place. Holding Shift while placing keeps the same tower selected to place several (bloonswiki table via search snippet, B; one Steam user said Shift did nothing, C). Esc cancels.

## Tight-spot tips

- Use nudge mode for tiny gaps, Banana Farms and Villages (maximise coverage).
- Place so the range circle covers the track bend; check the circle before the click.
- Monkey Village buff shows as a buff icon on affected towers; camo needs detection (Lead-pop and camo-seeing upgrades, Village Radar Scanner, etc.).

## Update 2026-12-22: Tower Placement Snapping, and why our towers had gaps

**The setting.** Tower Placement Snapping, under Settings > Accessibility > advanced options (Jack, 2026-12-22). Added in
version 49.0, so v57.4 should have it. Fan wikis, read through search summaries because both refused to load, say it holds the
tower at the last valid spot when the pointer moves onto an invalid one, and releasing places it there. The two wikis word
it slightly differently; our own test is below. It is separate from Nudge Mode, and the two can be combined [bloon.games].
Settings are Jack's to change.

**Jack's rule.** Put each tower against as many touching surfaces as possible (other towers, walls, track edge) by
moving a pixel at a time. Equal circles pack best as hexagons, and touching two things each time gets there on its own.

**What the engine did until 2026-12-22.** `near` accepted the asked point as soon as it was legal, so it never closed a gap. In
the November session's log 22 of 27 placements landed exactly where asked; the other five moved 6 to 40 points and took 23
to 79 probes at about 0.2 s each, and ended beside one surface, not two.

**Why a better model does not fix it.** Opus 5.6 and Sonnet 5.6 point at towers with a median error of 12 and 8 points
([measurements](../../../knowledge/2026-12-21-real-time-control-skydive-freefall-claude.md)). Touching needs about 1 or 2.

### Tested in the game, 2026-12-22 (v58.2, Tree Stump Easy)

- **Snapping is on in this account, and works with hotkey and click.** With the pointer on a refused spot the game draws two red
  ghosts, one at the pointer and one parked at the last legal pointer position. Click 1 does not place: the held tower jumps to
  the parked spot and turns white. Click 2, without moving, places it there. Jack confirmed the same by hand.
- The parked spot is simply the last legal place the pointer was. Moved slowly (1 or 2 px per event) it parks on the edge itself; a
  pointer that jumps from open ground into the track parks back on open ground. The game does not look for the nearest edge.
- Reading the outline at the pointer stays correct with snapping on (24 of 24 probes, checked against a slower reading).
- **The camera is tilted, so footprints and range circles are ellipses.** Dart, Glue and Druid pressed together solve to 4.17 px per
  footprint unit across and 3.63 px up and down (ratio 0.87). A Sniper then predicted from those numbers touched the Glue and the
  Druid at 4.21 and 4.19. The Dart's range circle measures 4.13 and 3.59 px per range unit, the same shape. Treating footprints
  as circles on screen is wrong by up to 7 px, which is why computed gaps never closed.
- Between rounds one frame settles a probe: 24 of 24 agreed at 20, 35 and 50 ms of settling, 60 to 90 ms per probe instead of 174.
- A separate pointer does not work here: mouse moves posted to the game's process only, plain and with three kinds of window fields,
  were ignored while the real pointer stayed still. The engine needs the real pointer. (Skydive shows its own pointer in other apps;
  how, and whether it works in BTD6 without moving the real one, was not tested.)

### Built: `place_snug` (`src/assisted_btd6/engine/snug.py`, `placement.py`)

The player says which tower and roughly where. The engine then works in ground coordinates (screen y divided by 0.87), where
footprints are circles:
1. computes the points where the new circle touches two placed towers, nearest to the asked point first, and presses in to the pixel;
2. otherwise feels for the nearest surface with six rays and rolls along it until a second thing blocks (track edge, log, tower);
3. never goes more than about 40 px from the asked point: reach over the track matters more than packing;
4. clicks, and if snapping holds the tower at the last legal spot, clicks once more and records where it landed.
Against brute force on 199 simulated boards it was legal every time and found a two-contact spot in 104 of the 108 cases where one
existed. In the game: Druid against Dart and Glue in 22 probes (3.3 s), Sniper against Glue and Druid in 10 probes (2.4 s).
Farm, Ace and Heli have square footprints and still go to the nearest legal spot. Benjamin measures as a medium (r7) footprint: he
stands exactly as far from a road as a Druid does.

## Automation (my inference, C)

A bot should not teleport the mouse. Procedure:
1. Hover the shop icon / focus the window; mouse-down on the icon (or press hotkey with cursor over the map).
2. Move in small steps (e.g. 15-30 px, 10-20 ms each) toward the target so the game registers the drag.
3. Pause ~100 ms near the target, screenshot, check the ghost is not red.
4. If red: with nudge on, release, then press at an empty spot and drag in steps of 2-5 px; with nudge off, just move the cursor to a valid spot.
5. Mouse-up on a non-red spot, then verify the tower exists (cash dropped, tower visible). If not, Esc and retry.
6. Hotkey variant is simpler: move cursor, press key, small move, click.

## Sources
- https://bloon.games/what-is-nudge-mode-in-btd6-and-how-does-it-work
- https://primagames.com/tips/what-is-btd6-nudge-mode-answered
- https://www.magicgameworld.com/?p=27335
- https://steamcommunity.com/app/960090/discussions/0/6929409304779853033

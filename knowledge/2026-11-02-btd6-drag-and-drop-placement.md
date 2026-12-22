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
it slightly differently. Not tested in our game: whether it works with hotkey and click, and whether it is on. It is
separate from Nudge Mode, and the two can be combined [bloon.games]. Settings are Jack's to change.

**Jack's rule.** Put each tower against as many touching surfaces as possible (other towers, walls, track edge) by
moving a pixel at a time. Equal circles pack best as hexagons, and touching two things each time gets there on its own.

**What the engine does today.** Hotkey (the hero from its card), move the pointer, one left click, then check the cancel X, the cash
and the spot. It never drags: `Engine.drag` exists and nothing calls it. `near` accepts the asked point as soon as it is legal,
so it never closes a gap. In the November session's log 22 of 27 `near` placements landed exactly where asked; the other five
moved 6 to 40 points and took 23 to 79 probes at about 0.2 s each. When it does search, it backs along one of 12 directions to
within 2 to 5 points, so it ends up beside one surface, not two.

**Why a better model does not fix it.** Opus 5.6 and Sonnet 5.6 point at towers with a median error of 12 and 8 points
([measurements](2026-12-21-real-time-control-skydive-freefall-claude.md)). Touching needs about 1 or 2.

**Proposed, not built: a "tuck" action.** The player picks the tower, the area and what to touch. The engine then:
1. keeps exact positions of the towers it placed, with footprints from `towers.json`
   (r6 small, r7 medium, r8 large, r11 XL; at about 4 points per unit two Druids touch at about 56 points between centres);
2. works out the points where the new circle touches two neighbours, or one neighbour and a wall or track edge;
3. tries those first, moves in 1 point steps until the outline turns red, and backs off one step;
4. clicks, then checks as it does now.
Coverage comes first: a tight spot that reaches less track is worse. The 4 points per unit scale is rough and needs
measuring in game, and square footprints (Farm, Ace, Heli) need their own rule.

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

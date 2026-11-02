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

# Skill: placing towers and heroes

Select the tower by hotkey or card (use the card for a new hero). Move the preview in small steps.

- Check the preview outline for validity and the range circle for useful track coverage.
  White meant valid and red meant invalid in the [2026-12-15 Tree Stump run](../../episodic/2026-12-15-tree-stump-easy-skydive/journal.md)
  on Bloons TD 6+ v57.4.12224. The earlier grey/green circle cue can mislead over water
  ([outline measurements](../../../../../knowledge/2026-11-03-control-engine-redesign.md)).
  Stay off the track, other towers and props. Check terrain and edge clearance.
  After placing, verify the tower and cash against the displayed price. A free Dart need not reduce cash.
- A frozen ghost that never changes colour is a UI bug, not a verdict; see ui-safety.md.
- Pick the spot by track coverage: the range circle should cover as much lane as possible. Crossings and inside corners with lane on several sides beat open grass.
- Straight shooters (Dart Monkey, Bomb Shooter, Striker Jones, Sniper line of fire) want the shot to travel down a lane, so place them so a long straight stretch lies in front of them. Radial towers (Tack Shooter) fit anywhere with lane on many sides.
- Heroes: melee heroes (Sauda) in a loop or at a crossing; short-range or curse heroes (Ezili) at the front of the track; Obyn, Corvus and Benjamin are simple, place and forget; Brickell needs water. A top-path Alchemist in range buffs Sauda.
- Always place the free Dart Monkey (in unrestricted games) close to the road in a loop.
- When two towers of the same kind exist, compare range circles and upgrade the one that covers more track.
- Hotkeys: Q dart, W boomerang, E bomb, R tack, T ice, Y glue, Z sniper, X sub, C buccaneer, V ace, B heli, N mortar, M dartling (avoid for now), F alchemist, G druid, H farm, J spike, K village, L engineer, U hero.

## Jack's hero-card tip (2026-11-01)

- To get back to the hero card, click an empty part of the middle of the map to minimize
  open panels, then find and click the hero card. First make sure no tower ghost is held:
  a map click while holding a ghost can place a tower instead of closing a panel. Verify the
  resulting card and placement visually.
- Jack wants experiments with a wider variety of monkeys and teams. Dartling aiming is a
  bit off, so stay cautious with it. Generally avoid water towers unless the map or Monkey
  Teams calls for them. Keep the specific team restriction intact for the current game.

## Hover and drag placement (Jack's coaching, 2026-11-02)

- Much of BTD6 is played by hovering. Pick the card (or drag it out of the panel), then move the cursor a few pixels at a time, screenshot, and only release or click when the ghost is not red. No big jerky moves, no blind clicks.
- Drag and Drop is on in the pause menu. Prefer mouse down on the card, small mouse moves across the map, mouse up on a clear spot. Red ghost means on a tower or on the track.
- A tower inside a Monkey Village shows buff icons beside it; that means the buff is active.
- Click any tower to see its range circle before trusting it. Short-range towers (Sauda, Ice, Glue) need the lane inside the circle.
- Cash over about 5,000: Escape to pause, Auto Start off, plan and spend, Auto Start on, Continue.
- After a Village (Bigger Radius, Jungle Drums, Radar Scanner, Primary Training) the primary towers all gain range and camo.

## Drag and drop that works (confirmed 2026-11-02)

pyautogui: moveTo the tower card, mouseDown, wait 0.2s, then 30 small moveTo steps (0.03s apart) to the target, wait 0.4s, mouseUp. A Dart Monkey dropped exactly where released, with no red ghost problems. This replaces the click-hover-click method for placing. Take a screenshot after every drop.

## Pack towers tight, in a hex (Jack's coaching, 2026-11-02)

- Most towers have round footprints, so the tightest packing is a hexagonal ring: one tower in the middle and up to six touching around it, the way circles pack. Fit as many monkeys as possible inside the range circle of one Village, Alchemist or hero, because every buff is range-based.
- Place pixel by pixel: drag slowly (small steps, pause, screenshot), nudge a few pixels at a time, and stop as soon as the ghost goes red; then back off one step. Drag and drop precision is the core mechanic, so every future session must start by confirming drag works (see "Drag and drop that works" above, and knowledge/2026-11-02-btd6-drag-and-drop-placement.md).
- Order: buffer first (Village or Alchemist beside the hero), then pack damage towers inside its circle, then check for buff icons.

## More coaching (2026-11-02, later)

- Placement is hard: turn Auto Start off when you need time, place, then turn it back on. Pausing (Escape) and upgrading mid round is fine.
- If you might lose and have cash, stop auto start and spend it all (core rule in towers-core.md).
- Alchemist top path is almost always worth it; check its range circle first.
- A ghost that stays red after a drag means you are over a tower or the lane: cancel with the red X on the right, then retry a few pixels away.

## Playing by hand, without the live player (moved here from towers-core on 2027-01-01)

- Small steps, release only on a non-red ghost, then look: the tower exists and the cash dropped. The engine does this itself.
- Aim: a Mortar needs a target point (re-aim after the defense moves); Dartling and Heli follow the mouse unless locked (Heli: or on Pursuit); an Ace flies a set pattern.
- Desperado, Mermonkey and Skywarden have no hotkey; dragging the card works. Never bind keys or change settings yourself.
- If you might lose and hold cash you can place, turn Auto Start off right away (Escape, toggle, Continue), place, upgrade, check ghosts and circles, then turn it back on. Pausing to place or upgrade in a round is fine too. Auto Start on by default, on hard modes start every round yourself (Jack).
- Menus: one screenshot per screen change, never batch clicks across screens. Back out of Goals with three single clicks; stay off Contested Territory.

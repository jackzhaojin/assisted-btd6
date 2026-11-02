# Placement rules, naval play, hero levels, screen watching

Date: 2026-11-01. Web search only (bloonswiki.com pages returned 403 to direct fetch, so
everything below comes from search snippets). Trust labels: HIGH = wiki text quoted by the
search, MED = consistent across several snippets, LOW = unverified or from memory. Verify
LOW items in the first real game and record the result in `memory/semantic/`.

## 1. Placement rules

- The placement circle turns red when the cursor is over ground that tower cannot occupy
  (track, other towers, props, water for land towers, land for water towers, map edge).
  HIGH: https://bloon.games/what-is-nudge-mode-in-btd6-and-how-does-it-work (nudge mode
  keeps the tower where it is on a red release so it can be dragged to green).
  Red = "cannot stand here". It says nothing about whether it can shoot.
- Line of sight (LoS) is a separate system. Obstacles (walls, trees, props, terrain
  height) block towers that are affected by them. A tower sees past an object only if the
  object is lower than the tower's own elevation (terrain under it plus its height). HIGH:
  https://www.bloonswiki.com/Line_of_sight
- When a LoS-affected tower is selected, blocked areas inside its range are shaded red (or
  black with the accessibility setting). A red patch inside the range circle means "cannot
  hit here"; a red tower ghost means "cannot place here". HIGH (same page).
- Affected: Sniper Monkey (global range but needs clear vision, HIGH). Unaffected: Monkey
  Ace and Alchemist (HIGH), and by the wiki's wording anything that flies over the map,
  which fits Heli Pilot and Carrier Flagship (MED, Heli not named explicitly). Mortar
  Monkey, Dartling Gunner, Wizard: not confirmed. LOW. Check each by selecting the placed
  tower and looking for red shading.
- Map border / black border pages exist (https://www.bloonswiki.com/Map_border) but the
  snippets gave no rule on edge distance. LOW.

## 2. Naval play

- Water towers (Sub, Buccaneer, Brickell, Mermonkey) can only sit on water. Water towers
  also get a roughly 17 percent buff from Carrier Flagship per the Luminous Cove page
  (MED). On maps with water apart from the track, the question is range from the water to
  the track, not the water size.
- Luminous Cove (Intermediate): HIGH/MED from https://www.bloonswiki.com/Luminous_Cove and
  https://bloons.fandom.com/wiki/Luminous_Cove. Most of the map is water, with the track
  looping around a heart-shaped middle that is surrounded by water; the middle of the loop
  is the prime water spot. Two entrances: bloons alternate sides by round (odd rounds from
  the left, clockwise; even rounds from the right, counterclockwise). The stretches before
  the waterfall on both lanes are raised, so most towers are blocked by LoS from reaching
  them. The wiki points at Heli Pilot and Carrier Flagship (ignore LoS) for those. A
  hidden extra water area unlocks only via the Mermonkey T5 easter egg; ignore it.
- No source gave exact coordinates or a Buccaneer-specific placement for this map. LOW.
  Plan: place Buccaneer/Sub in the water inside or beside the loop, then test the red
  LoS shading and the range circle against the track before spending upgrade money.
- Buccaneer paths (generic, LOW; community pages are low quality): Merchantman (income),
  Cannon Ship (damage), Monkey Pirates, Aircraft Carrier (path 1 top, strong on this map).
  Medium costs found: base 335 (newer figure; an older page says 500), Merchantman 2300,
  Destroyer 3050 (v46). Cannon Ship, Pirates, Carrier, Brickell, Sub costs: not found.
  Read costs from the in-game upgrade panel instead of trusting memory.
- Sources: https://www.bloonswiki.com/Strategy:Monkey_Buccaneer_(BTD6) (marked incomplete),
  https://www.bloonswiki.com/Monkey_Buccaneer_(BTD6).

## 3. Hero level 10 timing

- HIGH: map difficulty multiplies end-of-round XP for heroes: Beginner 1.0, Intermediate
  1.1, Advanced 1.2, Expert 1.3 (https://www.bloonswiki.com/Map_difficulty). Luminous Cove
  is Intermediate, so 1.1. Monkey Education knowledge gives +8 percent hero XP. Each hero
  has its own XP curve multiplier (https://www.bloonswiki.com/Hero). Freeplay cuts XP.
- NOT FOUND: a separate Easy/Medium/Hard hero XP multiplier. Search found none, so treat
  game mode as having no known multiplier. What differs is round count (Easy and Medium
  end at 40 or 60, Hard at 80), and XP grows with later rounds, so level 10 arrives by
  round count, not by multiplier. From memory (LOW) level 10 usually lands well before
  round 40 on Medium. Easy can end at round 40 and still reach it, but the safest
  reliable pick is Medium on Intermediate or higher. Confirm by logging hero level per
  round in the first real game.

## 4. Watching the game from screenshots

Searched GitHub bots (snippets only, repos not opened):
- https://github.com/linus-jansson/btd6farmer - mss + opencv + pytesseract, gameplan files
  (inspired by Py_AutoBloons). Closest to our stack. MED.
- https://github.com/Schnurzel700/BTD6bot - OCR heavy, round-by-round plans; README says
  tests are hard because of heavy OCR. MED.
- https://github.com/piweiblen/BloonsPlayer, https://github.com/GraemeIBB/BloonPlayer,
  https://github.com/EliteCreature/BloonBot (fixed 1920x1080) - cv2 / template matching
  and fixed-resolution assumptions. LOW (not inspected).
Common pattern: grab one fixed-size window with mss, crop fixed HUD boxes (cash, lives,
round), upscale and threshold, then OCR the digits; template-match buttons and menu states.

## Changes to make

1. Placement: after hovering a spot, treat a red ghost as "pick another spot" and a red
   shading inside the selected tower's range as "wrong tower for this spot". Before buying
   a Sniper/Mortar/Dartling/Wizard, hover and compare against the red LoS shading; prefer
   Ace, Heli, Alchemist, Carrier where LoS is bad.
2. Naval: on water maps, ask "where is the water" first (frame the map, find blue), put
   Buccaneer/Sub on the water nearest the track, then verify range covers track pixels.
   Do not place land towers in water or the reverse.
3. Hero: pick Intermediate map on Medium; log hero level each round to calibrate item 3.
4. Capture: crop fixed HUD regions with mss per tick (cash, lives, round), upscale 3x and
   threshold before OCR, and sample 2-3 frames about 150 ms apart, taking the majority
   reading. Use template matching only for buttons and the red/green ghost state.
5. Read upgrade costs from the panel and store them in semantic memory; do not hardcode.

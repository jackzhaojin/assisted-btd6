# Lessons learned

Written by the agent from its own play (`lessons.jsonl` is the source of truth).
Format: [id] (kind, scope, +confirmed/-contradicted) lesson.

## general

- [L011] (do, general, +1/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Spend cash at the start of the final round, not near its end: the game ends the instant the final round's last bloon pops, and unspent cash is wasted ($19,884 on Monkey Meadow Medium, $3,181 on In The Loop Easy).
- [L004] (do, general, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Supply Drop crates and farm bananas are collected by hovering the mouse over them, and they vanish after a few seconds. Hover them right after they land.
- [L005] (fact, general, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Activated abilities fire with number keys 1-9 or the bottom-bar icons, but only while the game window is frontmost.
- [L006] (do, general, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Read the name label of the tower you picked up before placing it. The tower panel shifts (discounts, free towers, scrolling) and the wrong icon places the wrong monkey.
- [L007] (avoid, general, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) In a Military-only game, do not click the free tower icons. Monkey Knowledge gives a free Dart Monkey and Glue Gunner; both are Primary and break the rule.
- [L008] (fact, general, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Monkey Knowledge changes the economy: starting cash, shield lives, discounts and free towers differ by account. Read cash and prices from the screen each game instead of trusting wiki numbers.
- [L009] (fact, general, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Trust in-game round tips over the wiki round tables. At HUD round 41/60 the game said the first MOAB comes next round, while the wiki data says round 40. Recheck how the HUD counts rounds.
- [L014] (fact, general, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) The first Military tower placed in a game is discounted (Sniper $200, Sub $185 on Easy); once one is placed, the others go back to full price (Sub $275). Place the most expensive Military tower first to get the most from it.
- [L015] (fact, general, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) While holding a tower, a red range circle usually means the spot is refused (Brickell at In The Loop's pond edge did not place). Once a red circle still placed, so after clicking check that cash dropped rather than trusting the colour.

## map:in-the-loop

- [L013] (fact, map:in-the-loop, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) In The Loop's pond fits Admiral Brickell plus one Sub, no more; its west edge refuses placement. Plan the rest of the defense on land.

## map:monkey-meadow

- [L001] (do, map:monkey-meadow, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Monkey Meadow Medium with only Military monkeys: Silas at the center plus Snipers won with no leaks. Sniper A went 0-1-0, 0-2-0, 0-3-0 by R16, 1-3-0 by R18, 2-3-0 by R25, 2-4-0 by R45 and 2-5-0 by R54; Sniper B 4-0-2 Maim MOAB by R41.

## tower:hero

- [L010] (fact, tower:hero, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Silas, the ice hero, alone at the map center held round 1 on Medium, and his freeze briefly stopped even a MOAB.

## tower:sniper

- [L002] (do, tower:sniper, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Buy Sniper Night Vision (0-1-0) early: it covers camo long before round 24 and leads into Shrapnel and Bouncing Bullet, the Sniper's crowd path.
- [L003] (fact, tower:sniper, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) A Sniper 4-0-2 (Maim MOAB) stuns and shreds MOABs; one was enough for every MOAB on Medium up to round 60.

## tower:sub

- [L012] (do, tower:sub, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) A Monkey Sub with Advanced Intel (2-0-x) shoots any bloon another tower can see, so next to an infinite-range Sniper even a Sub in a tiny pond covers the whole map. Sub 2-0-4 plus Sniper 4-2-0 and Brickell won In The Loop Easy with no leaks.

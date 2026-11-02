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
- [L016] (fact, general, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) A red ghost or red range circle when placing means the spot is refused: not water for naval towers, a raised ledge or prop, too close to another tower, or the track. Move the mouse first (two small moves), check the colour, then click. A placed tower shows cash dropping, and sometimes needs a second click to select it.
- [L021] (do, general, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Fire activated abilities as soon as they are ready, especially early while learning; Jack wants them spammed. Number keys work while the game is frontmost.
- [L024] (fact, general, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) In the in-game Hotkeys page: Space = play/fast forward, backquote = pause, 1-0 = activated abilities 1-10, M = Dartling, C = Buccaneer, U = heroes. Escape with nothing selected opens the pause menu. The ghost shows only after the mouse moves.
- [L025] (do, general, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Social-season goals pay only through individual goals, not per win. Stack several in one game: pick a hero and army that fit the army-restriction goal, leak on purpose for the damage goal, and use an income hero for cash goals.
- [L026] (do, general, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Place short-range towers (Dart Monkey, Tack, Boomerang) right beside the road, close enough that the range circle covers a long straight stretch of track; they shoot in a line and darts pierce, so a lane-adjacent spot kills far more than a spot across the grass. A Dart Monkey placed hard against the road on Monkey Meadow did more than my far-corner placements.
- [L027] (do, general, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Hover a tower ghost over a candidate spot and only click when it is green; if red, nudge toward the road or onto grass. Red usually means on the track or too close to another tower. Check the range circle covers track before clicking.
- [L029] (avoid, general, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Do not leak past round 3 on purpose. A blue wave at R4 or R5 can take 70+ lives in seconds; at 34 lives with 11 blues about to leak the game ended in defeat at round 5 (the $100 Continue is paid and off limits). Place defenses the moment round 4 starts.
- [L031] (do, general, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Fast forward is the normal speed to play at (press Space twice); drop to normal speed only when struggling.
- [L032] (avoid, general, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Never buy hero level-ups with in-game cash (Jack's rule). Spend cash on upgrades for Snipers and other towers instead, and consider Banana Farms then Marketplaces for the economy unless saving for a big upgrade; do not sit on cash.
- [L034] (fact, general, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Clicking a hero card while another tower is held only cancels it; click the card a second time to get the ghost, move the mouse, then click the map. Escape right after placing opens the pause menu (nothing is selected), so skip it.
- [L036] (avoid, general, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) On any store, skin, hero-unlock or purchase screen, take a screenshot after every single click and use exactly one deliberate Back press. Batched back-out clicks bought the Biker Bones skin (2,500 Monkey Money) by accident on 2026-11-01. Never batch clicks while a price or Unlock button is on screen.
- [L037] (do, general, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Track coverage is the main placement rule: pick the spot whose range circle covers the MOST track (a crossing, or an inside corner where the lane passes on several sides), not the first free green spot. Jack placed Striker Jones at the crossing near the top of Monkey Meadow and it covered much more lane than my spot at the lane entrance.
- [L038] (fact, general, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Heroes and towers that shoot straight lines (Striker Jones' shells, Bomb Shooters, Dart Monkeys) hit more bloons when the lane runs along or through the line of fire; a crossing lets the same shot hit bloons on two legs.
- [L039] (do, general, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) The free Dart Monkey card must be clicked, then the mouse moved, before the ghost shows; the card is at the second slot of the top row of the tower panel. Place it on grass inside a loop where track surrounds it.
- [L040] (do, general, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Straight-line shooters (Dart Monkey, Bomb Shooter, Striker Jones) should be placed so their shot travels DOWN a lane, along a straight stretch, so each projectile pierces several bloons. Radial towers like the Tack Shooter can go anywhere with lane on many sides, e.g. an inside corner or crossing.

## map:in-the-loop

- [L013] (fact, map:in-the-loop, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) In The Loop's pond fits Admiral Brickell plus one Sub, no more; its west edge refuses placement. Plan the rest of the defense on land.

## map:luminous-cove

- [L017] (fact, map:luminous-cove, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Side pools on Luminous Cove are valid water: Buccaneers placed there sit beside the bloon lanes and work. The lagoon's inner ledge refuses placement; the lagoon holds Brickell plus one Buccaneer.
- [L018] (do, map:luminous-cove, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Buccaneer build that won Luminous Cove Medium with no leaks: Grape Shot then Hot Shot (lead), Crow's Nest (camo) on some, Cannon Ship, Monkey Pirates (MOAB harpoon) on the rest, one with Merchantman for income, plus Admiral Brickell.

## map:monkey-meadow

- [L001] (do, map:monkey-meadow, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Monkey Meadow Medium with only Military monkeys: Silas at the center plus Snipers won with no leaks. Sniper A went 0-1-0, 0-2-0, 0-3-0 by R16, 1-3-0 by R18, 2-3-0 by R25, 2-4-0 by R45 and 2-5-0 by R54; Sniper B 4-0-2 Maim MOAB by R41.
- [L033] (do, map:monkey-meadow, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) A good default defense on Monkey Meadow Medium: the free Dart Monkey on the upper loop's inside corner, a Tack Shooter in the left loop, a hero at the lane entrance, and two Snipers in the open ground right of the lane with camo, lead, Bouncing Bullet and Maim MOAB; held 150/150 lives with two different heroes.

## tower:buccaneer

- [L020] (fact, tower:buccaneer, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Merchantman (Buccaneer 0-2-3) income counts toward the Generate Cash social-season goal: about 6,600 cash generated across a Medium game with one Merchantman from R30.

## tower:dartling

- [L022] (fact, tower:dartling, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Dartling Gunners fire toward the mouse cursor in Normal targeting. Park the cursor on the lane every monkey must pass (the exit lane worked) and do not move it; every Dartling then fires along that line.
- [L030] (avoid, tower:dartling, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Do not use Dartling Gunners until the agent is better at mouse control: they aim at the cursor and every mistake leaks. Prefer Snipers (unlimited range), Dart Monkeys beside the road, Subs and Buccaneers on water.

## tower:hero

- [L010] (fact, tower:hero, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Silas, the ice hero, alone at the map center held round 1 on Medium, and his freeze briefly stopped even a MOAB.
- [L019] (fact, tower:hero, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Heroes can be levelled with in-game cash from the hero panel (Admiral Brickell L10 cost 16,346, L11 21,008). Useful for a level-10 hero goal when natural XP is slow.
- [L023] (fact, tower:hero, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Benjamin L4 Cyber Security restores lives each round (71 to 150 over about 25 rounds on Medium). Deliberate early leaks are safe with him, and it fills the 'generate lives' team goal.
- [L028] (do, tower:hero, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Put Ezili (and other short-range heroes) near the FRONT of the track (where bloons enter), not at the exit, so her curses and abilities hit bloons early and often.
- [L035] (fact, tower:hero, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Corvus has a 15-spell Spellbook (button on his panel) and an 800 mana pool; Spirit Walk asks for a target (cancel with its X). Simple heroes (Obyn, Quincy, Benjamin) are better while learning; use Corvus only when a quest needs him.

## tower:sniper

- [L002] (do, tower:sniper, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) Buy Sniper Night Vision (0-1-0) early: it covers camo long before round 24 and leads into Shrapnel and Bouncing Bullet, the Sniper's crowd path.
- [L003] (fact, tower:sniper, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) A Sniper 4-0-2 (Maim MOAB) stuns and shreds MOABs; one was enough for every MOAB on Medium up to round 60.

## tower:sub

- [L012] (do, tower:sub, +0/-0, seen 2026-11-01, BTD6+ Apple Arcade, 2026-11) A Monkey Sub with Advanced Intel (2-0-x) shoots any bloon another tower can see, so next to an infinite-range Sniper even a Sub in a tiny pond covers the whole map. Sub 2-0-4 plus Sniper 4-2-0 and Brickell won In The Loop Easy with no leaks.

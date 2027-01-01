# Season goal: remove obstacles and win (research, 2026-12-31)

Goal text: "Remove obstacles 5 times and win the game". Game version 58.2. Written for solo Standard games.
Research only: nothing here was played for this goal yet.

Marks: **[own]** seen in our own games, **[2+]** two or more separate sources agree, **[1]** one source only,
**[guess]** reasoned, no source. Sources S1 to S9 are at the end.

## Short answer

- Prices are in-game cash and are the **same on Easy, Medium and Hard** [S6 snippet; own: on Easy, Cornfield charged the list prices $350, $350 and $500].
- Cash does not carry over between games, so the number that adds up is **removals per won Easy game**.
- **Cornfield on Easy is the first pick**: 5 removals for $2,200, 9 for $4,800, all 13 for $9,300, and we already won it on Easy with 200/200 (2026-11-02, by hand, before the engine and the live player; no saved build).
- **High Finance** has the most, 15 for $12,550, but we never played it, and one source doubts that its buildings are "removals".
- **Quiet Street** is the cheapest for the first five ($1,250, the five cars) but ends at 7 per game, or 5 if its ponds do not count.
- Buy the removals late (about rounds 30 to 39 on Easy), when the defence stands, and **before the last round ends**.

## How it works

- Click the object, read "Remove for $X", confirm with the green tick; the red X cancels [own, lesson L304].
- Aim at the middle of the object. If the prompt shows $5,000 or more, cancel.
- **Does a removed object come back in the same game? No source says so.** All describe it as gone for that game, so one object = one removal [guess, likely]. Exceptions:
  - Polyphemus: the left eye (a lake) closes again at the start of every round that ends in 6. Opening it costs 500 x floor((round - 6) / 10): $500 in round 16, $1,000 in 26, $1,500 in 36 [1, S2]. Whether that counts for the goal is unknown.
  - Bloody Puddles: the $1,000 removal goes wrong, the helicopter falls on the rocks, and truck and helicopter then cost another $500 [1, S2]. So two paid removals there.
  - Tricky Tracks' train, Workshop's machines, Castle Revenge's valve can be paid for again and again, but they are machines, not obstacles [S1, S2]. Do not count on them [guess].
- **Water and ground changes** (Quiet Street's ponds, #Ouch, Sunken Columns, Last Resort, Ship Capture's hatch) are paid for the same way, but whether they count as "obstacles" is not confirmed.
- A new game or a restart puts everything back [guess]. The goal asks for a win, so removals in a lost game probably do not count [guess].
- An old wiki note reports a bug: after leaving and resuming a saved game, removed objects can be back or the other way round [S9 snippet, version unknown]. Play the game in one go.
- Perk **Obstacle Demolition**: 80% off each removal, at most $2,000 off [S7 snippet]. Our perks note lists it as one to be earned this season. With it: Cornfield all 13 for about $1,860, High Finance all 15 for about $2,510, Quiet Street all 7 for about $450.
- Tiers: an earlier season asked for 20, 40, 70, 125 and 200 [S8 snippet; S4 confirms 200]. This season starts at 5, so its later numbers are not known.
- From our perks note: what is done while a goal is still locked does not count, and Freeplay does not count.
- The code under `src/` has no step for the Remove prompt (searched for "obstacle", "removable", "remove for"): today it is a plain click, a look, and a click on the tick. The live player has no order for it, and we have no record of the engine's gate meeting this prompt.

## Table: maps with removable obstacles

Price is per object, the same on every difficulty. "Sum" = all of them.

### Beginner

| Map | Count | Price | Where | Sum | Trust |
|---|---|---|---|---|---|
| Skates | 3 houses | $500 | right curve; water appears under them | $1,500 | price [2+], count [1, S2] |
| The Cabin | 1 car | $500 | lower right | $500 | [2+] |
| Three Mines 'Round | 6 crystals | $435, $3,000, $10,000, $25,000, $50,000, $100,000 | $435 below the middle ring, $3,000 far left, $10,000 inside the ring lower right | do not | [2+]; $50,000 [own] |

Three Mines pays back more than it costs, 10 rounds later: $435 gives $870, $3,000 gives $4,600, $10,000 gives $15,000 [1, S2].
Whether mining counts as "remove" is unknown. A cheap test ($435), not a plan.
One Two Tree clears itself, nothing to buy. The other Beginner maps have nothing removable.

### Intermediate

| Map | Count | Price | Where | Sum | Trust |
|---|---|---|---|---|---|
| **Quiet Street** | 5 cars + 2 frozen ponds | $250 cars, $500 ponds | cars on the right side, ponds at the top and the bottom | $2,250 | [2+]; ponds may not count |
| Encrypted | 4 altars under rocks | $250 | centre; each altar takes one class of tower only | $1,000 | [2+] |
| Polyphemus | 8 rocks or walls | $500 | around the island | $4,000 | [2+] |
| Scrapyard Derby (new in 58.0) | 6 | $500, then $500 more each time | not described | $10,500 | [1, S2] |
| KartsNDarts | 4 (or 2) | $500 | inside the two loops | $2,000 | price [2+]; S1 says two per loop, S2 reads like one per loop |
| Bazaar | 4 trees | $500 | both sides | $2,000 | price [2+], count [1, S1] |
| Chutes | 2 statues | $350 | middle, left and right | $700 | [2+] |
| Downstream | 2 rock piles | $350 | inside the two loops | $700 | [2+] |
| Haunted | 2 dead trees | $500 | at the house door | $1,000 | [2+] |
| Cracked | 1 rock | $1,000 | middle; water under it | $1,000 | [2+] |
| Streambed | 1 skull | $1,000 | middle | $1,000 | [2+] |
| Rake | 1 statue | $1,000 | lower right | $1,000 | [2+] |
| Firing Range | 1 watchtower | $1,000 | middle | $1,000 | [2+] |
| Spice Islands | 1 palm island | $1,000 | one of the small islands | $1,000 | [2+] |
| Luminous Cove | seaweed | free, by tapping | on the stone carving | $0 | [1, S1]; probably does not count [guess] |

### Advanced

| Map | Count | Price | Where | Sum | Trust |
|---|---|---|---|---|---|
| **High Finance** | 15 building sites | 3 x $350, 4 x $500, 2 x $750, 2 x $1,000, 4 x $1,500 | see below | $12,550 | [2+]; does it count: see conflict below |
| **Cornfield** | 13 corn plots | 2 x $350, 4 x $500, 3 x $700, 3 x $1,000, 1 x $1,500 | see below | $9,300 | [2+]; $350 and $500 plots [own] |
| Dark Path | 8: two caves, 4 steps each | $250, $500, $1,000, $1,000 per cave | caves upper left and lower right | $5,500 | [2+]; that each step counts once is a [guess] |
| Mushroom Grotto | 4 + 1 | $250 each, then $400 | four corners, then all together | $1,400 | [2+]; they are lit, not removed, may not count |
| Spillway | 4 | $2,000 | around the central pool | $8,000 | price [2+], count [1, S2] |
| Peninsula | 3 rocks with seaweed | $500 | around the peninsula | $1,500 | [2+] |
| Mesa | 3 rocks | $500 | on the hills of the lower lane | $1,500 | [2+] |
| Pat's Pond | 2 or 4 | $500 | trees above and below the pond, rocks left and right | $1,000 to $2,000 | price [2+], the count differs |
| Midnight Mansion | 2 drawers | $250 | upper left and upper right | $500 | [2+], price [own] |
| Cargo | 2 trucks | $500 | upper left and lower right, **only after round 38** | $1,000 | [2+] |
| Another Brick | 2 | $1,000 | left of the wall, above and below the free spot | $2,000 | price [2+], count [1, S2] |
| Sunken Columns | 2 pools | $1,000 | on the two columns, no tower on the water | $2,000 | [2+] |
| Last Resort | 2 (or 1) | $1,000 | ice at the upper right, a pool spot | $2,000 | ice [2+], pool [1, S1] |
| X Factor | 1 | $2,000 | middle | $2,000 | [2+] |
| Ship Capture | 1 hatch | $1,000 | middle of the ship, no tower on it | $1,000 | [2+] |

### Expert

| Map | Count | Price | Where | Sum | Trust |
|---|---|---|---|---|---|
| Dark Castle | 4 woods | $1,000 | left side, over the lanes | $4,000 | [1, S2], price [own] |
| Quad | 4 greenhouses | $1,500 | one at each entrance | $6,000 | [1, S2] |
| #Ouch | 1 | $1,000 | the central pond becomes land; only without a tower on the water, so it clashes with our Sub build | $1,000 | [1, S2] |
| Bloody Puddles | 1 truck, then the wreck | $1,000, then $500 | middle | $1,500 | [1, S2] |

Flooded Valley has a secret dam for $5,000 [S1]: leave it alone.

## Ranking for Easy Standard

Cash on Easy, from our own notes: about $17,000 after round 39, plus about $6,900 from Benjamin, so about $23,500 before round 40.
Our leaner Easy wins spent $11,100 to $17,300. That leaves roughly $6,000 to $12,000 for obstacles in a game with Benjamin, about $6,900 less without him.

Cheapest first, what N removals cost:

| Map | 5 | 7 | 9 | 11 | 13 | 15 |
|---|---|---|---|---|---|---|
| Quiet Street | $1,250 | $2,250 | - | - | - | - |
| High Finance | $2,050 | $3,050 | $4,550 | $6,550 | $9,550 | $12,550 |
| Cornfield | $2,200 | $3,400 | $4,800 | $6,800 | $9,300 | - |
| Polyphemus | $2,500 | $3,500 | 8 for $4,000 | - | - | - |
| Dark Path | $2,500 | $4,500 | 8 for $5,500 | - | - | - |

1. **Cornfield** - 9 to 12 per game is realistic. One long lane, already won on Easy without a leak. 25 removals in about 3 games, 100 in about 9 to 12.
2. **High Finance** - 11 to 14 per game. S4 reports about 14 per Easy game. New map for us, and the first MOAB takes the short path. 25 in 2 to 3 games, 100 in about 8 to 10.
3. **Quiet Street** - 5 sure, 7 with the ponds, with the least cash at risk. 25 in 4 to 5 games, 100 in 15 to 20. Best if the goal stops at small numbers.
4. **Dark Path** - up to 8, won on Easy before ([episode](../memory/episodic/2026-11-02-3950-dark-path-easy-ben-collection/summary.md)).
5. **Polyphemus** - 8 for $4,000, but two lanes at the same time and a new map for us.

Easy beats Medium: 40 rounds instead of 60, and Easy cash already pays for nearly all plots. Medium gives about $54,000 by round 59,
so it pays for everything, but it takes longer and ends with a BFB. Use it only if the goal asks for it.

**Conflict to settle first:** S3 calls the High Finance buildings paid placement spots rather than removals, while S4 (played an earlier season) says every building counts,
and the wiki's tip for the same goal names High Finance as the map with the most [S8 snippet]. Likely they count. Test before a series: win one Easy game with a few sites bought and read the goal's counter.

## Cornfield (Advanced)

- **Route:** in at the top left, one long winding lane, out at the top right. No water. Longest lanes of the Advanced maps together with High Finance's S path.
- **Plots** (S2, S3): far left column $500 / $350 / $500 from top to bottom; scarecrow column $700 / $1,000 / $700; above the free middle plot $1,000, below it $700;
  the big plot to the right $1,500, the one below that $1,000; far right column $500 / $350 / $500.
- **What won for us on Easy** ([episode](../memory/episodic/2026-11-02-3940-cornfield-easy-ben-collection/summary.md), 200/200, $17,270 spent): Benjamin and a Dart (2-0-4 by round 32) in the middle plot;
  far left middle plot for $350 in round 4, Boomerang there, 4-0-2 by round 14; far right middle plot for $350 in round 16, Bomb there, 2-4-0 by round 34; lower far left plot for $500 in round 37, Sniper 3-0-2.
- **For the goal:** that game removed three plots; two more $500 plots make five, $1,000 extra. For more: the same kind of defence, then the last $500 plot, then the $700 ones, from about round 30 on. Cut corn also opens the view for Dart, Sniper and Bomb.
- **Medium and Hard** (S3): Village and Alchemist on cheap plots, Dart 4-0-2 Juggernaut around rounds 31 to 50, then a Wizard toward Phoenix or a Heli toward Apache Dartship.
  The Juggernaut's balls bounce off standing corn, so it gets weaker when much is cut: then lean on Heli, Sniper and Bomb instead [second half: guess].
- **Watch:** round 24 camo (corn can hide the lane from the camo tower), round 40 MOAB, round 63 ceramics.

## High Finance (Advanced)

- **Route:** odd rounds the long S path, in at the top right, over the bridge in the middle, out at the bottom left. Even rounds the short U path, in at the top left of the middle, down, along the bottom, out at the top right of the middle.
  **Rounds 40 and 60 are even, so the MOAB and the BFB take the short path.**
- **Start:** only the small park in the middle, with a pond. It reaches both paths and can hold a whole defence.
- **Sites** (S2): $350: top right of the middle, bottom left, bottom right. $500: top middle, bottom middle, right of the park upper, above the park.
  $750: left of the park lower, below the park. $1,000: left of the park upper, right of the park lower. $1,500: two at the far left, two at the far right.
- **Easy, as played by S4:** Sauda, then two Buccaneers in the pond, each 0-0-2 first, then 0-3-2, set to Strong. Sauda's leap on the round 40 MOAB, which can otherwise leak. All spare cash into buildings.
- **Easy, as advised by S3:** hero and Dart in the park, Buccaneer in the pond, Boomerang; camo by round 24 (Village 0-2-0); a Destroyer 3-2-0 or a MOAB Mauler 0-3-2 that reaches the U path before round 40. No buildings early.
- **Medium and Hard** (S3): Buccaneer to 4-2-0 Aircraft Carrier, Village 2-2-0, Alchemist 3-0-1 beside the boats, Spike Factory at the lower right of the park's footpath. Helis only fit on the $1,500 roofs.

## Quiet Street (Intermediate)

- **Route:** bloons come from the upper left and the lower left **at the same time**, run side by side around the circle on the right and leave on the opposite side.
  Blimps use their own thicker road from round 40: in at the bottom left, around the circle on the inner side, out at the top left.
- **Spots:** the island with the tree in the middle of the circle sees most of all three lanes; otherwise the top side of the street. Long range is worth more than short range early.
  Walls at the left and bushes at the right block the view and cannot be removed.
- **Easy** (S3): hero on the island, Dart at the top side from round 3, camo by round 23 and lead by round 27 (Wizard 1-0-2 does both, or a Ninja 2-0-1 for camo),
  a Dartling 0-2-3 on the island in the thirties, and a Bomb 2-3-0 **on the blimp road** before round 40: towers placed only for the bloon lanes may not reach it.
- **Medium and Hard** (S3): Ninja 4-0-1 with an Alchemist 4-2-0 on the island, Wizard toward 1-0-4, Mortar 0-2-4 before round 63, Dartling 0-2-4, Glue 2-0-3 on the blimp road.
- **For the goal:** the cars are $250 each and open ground, so they can go first. The ponds ($500) last.
- **Watch:** the early rounds are harder than on most Intermediate maps, because one tower rarely covers both lanes.

## Could not check

- bloonswiki.com and bloons.fandom.com were not opened; S6 to S9 are search summaries of their pages. No Reddit thread on this goal turned up.
- The Easy, Medium and Hard guides on S3 are videos; only the text of its map pages was read.
- Nothing found on: whether the counter moves during the game or only after the win, and whether removals beyond a tier count for the next one.

## Sources

- S1: https://bloxodes.com/wiki/bloons-td-6/maps (read 2026-12-31; page updated 2026-11-26, before 58.0; Beginner to Advanced only)
- S2: https://wiki.biligame.com/btd6/%E5%9C%B0%E5%9B%BE (Chinese wiki, map page, read and translated 2026-12-31; has the 58.0 map, shows an update date of 2026-12-07)
- S3: https://bloon.games/btd6-wiki/maps/cornfield/, https://bloon.games/btd6-wiki/maps/high-finance/, https://bloon.games/btd6-wiki/maps/quiet-street/ (read 2026-12-31)
- S4: https://www.treyexgaming.com/?p=13680 (6 May 2026, guide to an earlier season's goals, 200 obstacles)
- S5: our own notes: [maps](../memory/semantic/maps.md), [lessons](../memory/semantic/lessons.md) L304, [cash table](../memory/semantic/game-basics.md)
- S6: https://www.bloonswiki.com/Removable (search summary only)
- S7: https://www.bloonswiki.com/Obstacle_Demolition (search summary only)
- S8: https://www.bloonswiki.com/Social_Season_Event (search summary only)
- S9: a page of bloons.fandom.com on removable obstacles (search summary only, exact page not identified)

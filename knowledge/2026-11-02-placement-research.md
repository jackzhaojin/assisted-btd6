# Placement research: general rules, per-map notes, screenshot sources

Date: 2026-11-02. Web search plus WebFetch. Extends the four 2026-11-01/02 placement notes; does not repeat them.
Trust tags: [high] wiki text seen in a snippet, [medium] one community source or consistent weak sources, [low] my inference from game mechanics, verify in play.

## Summary (read this first)

1. Access was poor again: bloonswiki.com (403), fandom (402), breezewiki mirrors (Anubis block), bloon.games CHIMPS pages (no positions, only upgrade lists). Only search snippets and sarahs-btd6-site.onrender.com were readable. No source gives pixel or coordinate positions for any map; the best available are landmark-relative sentences from the wiki.
2. No guide anywhere gave a "best 2-3 anchor spots, village spot, late-game stack" for these maps. Where I could not source it, the map section says so and gives an inference tagged [low]. The agent should learn those spots itself and write them to memory.
3. Strongest new map facts: Park Path (water at centre, land towers just above and above-right of it), Spa Pits (keep a spot beside the central pool for a Village), Cubism (water on top pool, left-of-centre intersections), The Cabin (pond upper-middle split by a bridge; trees, car, cabin block line of sight), Skull Tweak (skull blocks sight; two lakes), In The Loop (top-right loop is water).
4. Generic rules are mostly [low]/[medium]: bends and crossings for short range, long range anywhere with clear sight, Village between its recipients, boats where one water spot sees track on both sides.
5. Screenshot references: wiki map pages (each has a layout image), sarahs-btd6-site per-map pages (layout image plus CHIMPS step screenshots on Monkey Meadow), bloon.games map pages. Listed in section 4; nothing downloaded.

## 1. General placement rules for a vision agent

### 1.1 How to read the screen before placing
- Red ghost = cannot stand here; red shading inside a selected tower's range = line of sight blocked [high, wiki Line_of_sight, see earlier note].
- Selecting an already-placed tower shows its range circle; place the next one so circles overlap on track you want double coverage on [low].
- Hover test before paying: with a tower armed, move the ghost over the intended spot; the range ring under the ghost is the real coverage. Compare ring against track pixels. [medium, drag note says ring shows under ghost]

### 1.2 Class rules (position relative to track)
- Coverage and opportunities: a good spot sees lots of track AND lets bloons enter range several times (naguide analysis, summary only) [medium]. https://naguide.com/?p=87842
- Bends and zones: a tower on a curve can hit two different track sections; on a straight it gets one pass [medium, r/btd6 beginner thread summary]. https://r.darklab.sh/r/btd6/s/ADJmNwXAhI
- Tack Shooter: corners and intersections [medium, generic guide snippet]. Closer to the track gives longer attack window (starts sooner, ends later) [medium, naguide]. Tack range is short and radial, so the spot must have track within about one range radius on several sides. One CHIMPS thread argues the exact loop centre is NOT always best for Tack; a spot with track on more sides at short distance can beat it [medium].
- Dart / short-range single lane: sit right beside a straight section so shots travel along the line of bloons (pierce along the lane) [medium]; beside a bend if you want two sections [medium].
- Boomerang: its path is an arc that returns; place near a curve or intersection so the arc crosses track twice [low]. No source gave a rule; verify by watching where the boomerang flies.
- Bomb / Ice / Glue: put at a chokepoint, crossing, or just after the entrance so the whole stream is slowed or hit; Ice has short radius [low], Ice display range is small (Blooncyclopedia lists 20 range units) [medium]. Glue and Ice want spots where bloons bunch (end of a long straight, tight bend) [low].
- Do not put Ice beside a Tack Shooter: old BTD5 thread says freeze blocks the tack; the exception is Ring of Fire [low, BTD5 era, unverified in BTD6]. https://steamcommunity.com/app/306020/discussions/0/141136086912288657
- Mortar / Sniper / Intel / long range: position matters little, line of sight matters a lot. Pick a spot with no trees, walls or props between it and the track. Mortar is fixed-point targeting; I found no minimum range figure [low].
- Heli, Ace, Alchemist, Carrier: ignore line of sight (wiki) [high]; use on maps with big blockers (Skull Tweak skull, Cabin trees/cabin, Luminous Cove).
- Melee heroes (Sauda, Adora is ranged): bend or crossing, never a straight [low].
- Monkey Village: large footprint, buff radius only reaches towers whose centres are inside it [low]. Place it BETWEEN the attackers it feeds and near track, not at the map edge. Village gives +10 percent range to towers inside (Blooncyclopedia) [medium], so it favours long-range towers. Save one pool-adjacent spot for it on Spa Pits [high].
- Banana Farm: safe off-track, in a spot nobody else needs. Do not take a prime attacker spot for a farm [low]. Frozen Over shelf blocks farms but not Sniper/Mortar [high, earlier note].
- Boats (Buccaneer, Sub): the key test is whether ONE water spot has track on two sides within range. Park Path centre water is exactly that [high]; Downstream "water to the right of the track start" lets Buccaneer fire both sides [high]. If water is far from track, Buccaneer path 3 (planes) beats cannons because planes roam [medium]. https://www.bloonswiki.com/Strategy:Monkey_Buccaneer_(BTD6)
- Carrier Flagship platforms block placement around their edges; only water towers near Lord of the Abyss can be placed there [medium]. Leave a gap when stacking.
- Late-game stack: put the strongest towers where the most track is in range of the most ranges: usually the map centre or a pocket enclosed by the track [low]. Build the stack INSIDE one Village radius and one Alchemist radius [medium, naguide/Steam guide summary: place key towers as close to Alchemist and Village as possible].

### 1.3 Line of sight and obstruction rules
- Obstacles (walls, trees, props, car, cabin, skull) block LoS-affected towers; sight passes only if the obstacle is lower than the tower's elevation [high, bloonswiki Line_of_sight].
- Tower footprints also block: you cannot place a tower on another tower, track, prop, or deep water for land towers [high/medium].
- Removable obstacles (cost cash): The Cabin car costs 500 [high snippet] but a fan site says removing it "does literally nothing" for strategy [medium]. Three Mines crystals block placement and sight; first is worth removing [high, earlier note]. Check cost on the prompt; never press anything that costs account currency (AGENTS.md rule 3). Removal here costs in-game cash only.
- Edge: no rule found for border distance [low].

### 1.4 Common mistakes (from sources and reasoning)
- Buying a LoS-affected tower without checking red shading [high].
- Placing every tower on one straight with no second chance for leaks; add coverage down-track [medium, naguide/r/btd6].
- Taking the best central spot with a Farm [low].
- Putting short-range towers on the wrong side of a bend, away from where the track curls [low].
- Putting Village at a spot that covers track but where few attackers can stand inside its radius [low].
- Forgetting that a boat needs water within range of track, not just water [high].
- Assuming Ice next to Tack is fine [low, see above].

## 2. Per-map notes

Format: water / valid land / anchors / Village / boat / late stack. "NONE FOUND" means no source; the [low] line is only a prior.

### The Cabin (hardest Beginner map)
- Water: pond in the upper middle, split by a bridge; useful for water strategies with wide coverage [high, bloonswiki, via search snippet]. https://www.bloonswiki.com/The_Cabin
- Land: trees limit placeable space heavily; trees, car (bottom-right, removable) and the cabin block LoS. Track is short and spread out [high]. A fan site says the track "doesn't allow much tower flexibility", boats fit, Tacks "kinda" [medium]. https://sarahs-btd6-site.onrender.com/guides/maps/easy-maps/the-cabin
- Anchors: NONE FOUND. [low] Ace/Heli/Alchemist ignore LoS; a ranking list calls the map strong for Sniper and Mortar [low, opinion site]. Use hover test for red shading before each purchase.
- Village: NONE FOUND [low: central clear gap, shop only after hover showing no trees].
- Boat: pond upper-middle; best spot is the one nearest the track on both sides of the bridge [low].
- Late stack: NONE FOUND.

### Three Mines 'Round
- Water: small puddles for water towers; land towers on dried land and bridges, not riverbanks [high, earlier note, wiki].
- Track loops three times anticlockwise around the centre; most towers get several chances at each bloon [high]. Bananite crystals block placement and sight [high].
- Anchors: inside the loop(s) near the centre where all three loops are in range [medium]. Wiki achievement route puts Sauda and a Glaive Ricochet inside the loop's left edge to mine small crystals early [medium]. https://www.bloonswiki.com/Inflated
- CHIMPS guide uses Quincy, Buccaneer 5-2-?, Wizard 0-2-4, Glaive Lord; no positions [medium]. https://bloon.games/how-to-beat-chimps-on-three-mines-round
- Village / boat / late stack: NONE FOUND [low: centre pocket for stack; puddle nearest a loop for boat].

### Monkey Meadow
- No water [high]. 1 entrance, 1 exit, 0 junctions. Bushes block LoS slightly at all corners except the bottom-left [medium].
- Anchor: the centre, just below the top enclosed area, widest coverage [high]. Higher placement lets projectiles reach other track sections [medium].
- A CHIMPS page gives tower order but only landmark-relative hints: Gwen "next to the tack", Alchemist "as close to the tack as possible" [medium]. Its numbered step screenshots show the exact spots (section 4).
- Village / late stack: centre cluster around the tack and spac [low]. Hero Sauda on top of the central tower per a spam site [low].

### In The Loop
- Three inward-facing moderate loops joined by four straights; almost no obstruction of range [medium]. Top-right loop is water, mostly for water-tower support, not a full naval strategy [medium].
- Trees and a wheelbarrow near the top-right block LoS [medium].
- Tack suits loops where the full radius is used; a Reddit thread disputes loop centre as the best Tack spot [medium].
- Anchors/Village/stack: NONE FOUND [low: centre of the middle loop, buffed by a Village on the open centre ground].
- Sandbox note: Apache Prime / Comanche Commander carry single-lane Beginner maps [low, user sandbox].

### Skull Tweak
- Water: two lakes, one at the top, one below the skull split into four quadrants by bridges [high]. Towers cannot go on the skull nor the crevasses [high].
- The skull is a major LoS blocker; Ace and Heli Pilot reach everything [high]. Interacting with the water spots in front of the skull moves the entrance to the eyes (harder) [high]. Do not click those spots.
- Anchors / Village / boat / stack: NONE FOUND [low: flying towers on open ground; boat in the lake nearest a straight].

### Spa Pits
- Water: five hot springs in place of tar pits take water towers; central pool [high]. Do not clear the map in a way that flips it to Tar Pits (pools become tar, towers on water are force-sold) [high wiki; claim of no CHIMPS solution is [medium]]. https://www.bloonswiki.com/Spa_Pits
- Land is scarce; avoid tower spam [high]. Keep at least one spot beside the central pool free for a Monkey Village [high].
- CHIMPS guide puts a Monkey Sub "in the centre of the map" and a Buccaneer early [medium]. https://bloon.games/how-to-beat-chimps-on-spa-pits/
- Anchors: spots around the central pool (land and water both) [medium]. Boat: central pool [high]. Late stack: ring around the pool inside one Village radius [low].

### Tinkerton
- Water present; spread-out track; enter left, exit bottom-right; above-average Beginner difficulty [high].
- Decent-range towers in the middle cover many parts at once [high]. The orange-juice containers (bottom left) let land towers see over obstacles [high, earlier note]. One-use rocket is negligible [high].
- Anchors / Village / boat / stack: NONE FOUND [low: middle for long-range, juice containers for LoS-sensitive towers].

### Park Path
- Water: central; Buccaneers there reach track on all sides, firing both sides [high]. https://www.bloonswiki.com/Park_Path_(BTD6)
- Land towers: immediately above and above-right of the central water; they reach entrance, later middle, and exit [high].
- Track is compressed vertically; trees block LoS; track spirals, 1 entrance and 1 exit [high/medium].
- Boat: central water [high]. Village: the land patch above or above-right of the pool, next to the attackers [low].
- Late stack: land above the pool plus Buccaneers in the pool [medium, derived].

### Cubism
- Water: moderate; top pool fits about five Buccaneers plus one Sub with precision; up to 30 subs across all water [high, wiki mirror snippet].
- Long map, many central spots for short and long range; diagonal track makes it hard to fit several large towers centrally [high].
- Many intersections left of the map's centre: the best tower zone [high]. Sauda/Etienne ideas ("high ground near entrance") are spam-site [low].
- Village / stack: left of centre intersections; boats in the top pool [medium, derived].

### Logs
- Easiest map; very long track, many intersections, all straight lines; bloons damaged under the logs so the full track is usable [high]. Second longest after Scrapyard [high].
- Anchors: any intersection; Village at a junction where several straights cross [low]. Water: NONE FOUND for placement.

### Scrapyard
- Longest map. Hard parts: limited space, poor coverage from spread-out track, LoS blockers [high].
- Limited-range towers on the top-left box; long-range on the boxes [high, earlier note]. Anchors beyond this: NONE FOUND [low: use flying towers around blockers].

## 3. How to use this

- Treat each NONE FOUND as: the agent must find the spot in play (hover, check ring, check red shading), then record it in `memory/semantic/` per map, with "confirmed or contradicted later".
- Use the per-map [high] items as hints: boat spot, water, blockers, "keep a pool-adjacent spot for Village" on Spa Pits.
- No scripted build orders. These are placement hints only (AGENTS.md rule 1).

## 4. Where screenshots of good placements live (do not download; copy references later)

- Wiki map pages (layout images, water marked in infobox; some have placement diagrams): https://www.bloonswiki.com/The_Cabin , /Three_Mines_%27Round , /Monkey_Meadow_(BTD6) , /In_The_Loop , /Skull_Tweak , /Spa_Pits , /Tinkerton , /Park_Path_(BTD6) , /Cubism , /Logs , /Scrapyard [high that pages and images exist; page text blocked to fetch].
- Wiki water-placement project (user page, potentially per-map water diagrams; unreadable to me): https://www.bloonswiki.com/User:Planterror/Project_Water_Placement [low, content unseen].
- Wiki generic strategy sections sandbox: https://www.bloonswiki.com/User:Qwertyxp2000/Sandbox/Generic_map_strategy_sections [low].
- Fandom file example for sub placement images: https://bloons.fandom.com/wiki/File:StreambedSub.png and https://bloons.fandom.com/wiki/File:1st_row_sub.PNG [medium that such images exist].
- sarahs-btd6-site (readable, fan guide): map layout images per map and 11 step-by-step CHIMPS screenshots on Monkey Meadow, e.g. https://sarahs-btd6-site.onrender.com/guides/maps/easy-maps/monkey-meadow (images chimps1..chimps11 under /guides/maps/easy-maps/monkey-meadow/); also /the-cabin and /park-path (layout image pic2 only; CHIMPS "coming soon") [medium].
- bloon.games map pages: https://bloon.games/btd6-beginner-maps/spa-pits/ (linked from the Spa Pits CHIMPS guide), plus CHIMPS guides for Three Mines 'Round and Spa Pits (upgrade lists, images are placeholders) [low for placement use].
- Reddit r/btd6 zone/placement thread (text; images unknown): https://r.darklab.sh/r/btd6/s/ADJmNwXAhI [medium].
- YouTube: searches returned no usable direct links for these maps. Search titles "Cabin CHIMPS easy strategy" etc. later; none verified [low].
- Do not trust: SEO hero-placement listicles (copychief, eaglehills, courses.theabundantartist) [low, spam-grade].

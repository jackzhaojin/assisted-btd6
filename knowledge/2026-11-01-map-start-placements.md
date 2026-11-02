# Beginner and Intermediate maps: early placement and map unlocks

Date: 2026-11-01. Web search only. bloonswiki.com and the fandom wiki returned 403/402 to
direct fetch, so everything comes from search snippets of the wiki pages. Trust labels:
HIGH = wiki text quoted in a snippet, MED = one community source or inferred from wiki
wording, LOW = from memory or unverified. Verify LOW and MED items in play and record the
result in `memory/semantic/`. Several maps returned no usable text at all (listed in
section 4); the honest answer there is "unknown".

Principles are hints for the agent to reason with, not a build order (see AGENTS.md rule 1).

## 1. Map unlocks (cost)

- Intermediate unlocks after 5 unique map wins, Advanced after 12, Expert after 20. HIGH.
  https://www.bloonswiki.com/Map and https://www.bloonswiki.com/Map_difficulty (snippets).
- Winning repeatedly on the same map does not count; it must be different maps. MED
  (Steam/search summary). After a threshold you pick which map of that tier to unlock. MED.
- After the first-time tutorial only Beginner maps are open. MED.
  https://bloons.fandom.com/wiki/Map_Difficulty
- Cost: no search result mentioned Monkey Money or Trophies as a price for ordinary maps.
  So the best reading is: maps unlock by playing (unique wins), not by spending. MED.
  The only Monkey Money gate seen was for old Extreme tracks, which are not in scope. LOW.
  The Trophy Store was not covered; I believe it sells cosmetics and does not sell maps. LOW.
  Playing never needs spending, which fits AGENTS.md rule 3. Check the in-game unlock
  dialog on the laptop before ever pressing a button that could spend.
- Map counts: bloonswiki says 90 maps (26 Beginner, 26 Intermediate, 24 Advanced,
  14 Expert); fandom said 88 at v55. HIGH for the lists existing, MED for exact counts.
  https://www.bloonswiki.com/List_of_maps_in_BTD6
- XP multipliers: Beginner 1x, Intermediate 1.1x, Advanced 1.2x, Expert 1.3x. HIGH
  (fandom Map Difficulty).

## 2. Easiest for a first win, and awkward ones

Easiest (HIGH unless noted):
1. Logs: wiki calls it the easiest map in the game: very long track, many placements with
   good coverage, many intersections; bloons take damage under the logs so the full track
   is usable. https://www.bloonswiki.com/Logs
   https://www.thegamer.com/bloons-tower-defence-6-easiest-maps-chimps/ (MED)
2. Resort: second easiest; loops and a straight top lane give pierce; central pool allows
   water towers. https://www.bloonswiki.com/Resort
3. Three Mines 'Round (MED: bloon.games ranks it third; wiki confirms the loops).
4. Cubism: fourth easiest; many intersections, long track, water, good spots near the
   centre. https://www.bloonswiki.com/Cubism
5. Four Circles (MED, bloon.games ranking
   https://bloon.games/top-5-easiest-maps-for-chimps-beginners/).
- Monkey Meadow: easy to complete with few towers (MED, bloon.games farming guide). TheGamer
  says it is not the easiest for CHIMPS because there is no water (MED).
- Note: these rankings are for CHIMPS and general difficulty, not for a bot reading
  screenshots, so treat as a prior.

Awkward for beginners:
- Hedge: one of the hardest Beginner maps because of obstacles; the two central spaces fit
  only the smallest towers; wall-seeing towers (Wizard) and Heli Pilot stand out. HIGH.
  https://www.bloonswiki.com/Hedge
- Town Center: among the harder Beginner maps; best towers go in the central portion;
  ocean on the left supports water towers. HIGH. https://www.bloonswiki.com/Town_Center
- Tinkerton: above-average Beginner difficulty. HIGH. https://www.bloonswiki.com/Tinkerton
- Spa Pits: tight space, few land spots, so avoid tower spam. HIGH.
  https://www.bloonswiki.com/Spa_Pits
- A Steam commenter put Town Center and Lotus Island among the hardest Beginner maps. LOW
  (anonymous forum post, partly unclear).

## 3. Per-map early placement principles

General (MED, fits the sources below): towers that cover several track sections at once
beat towers on one straight stretch. Short-range towers (Dart, Tack, Ice, melee heroes)
belong at the centre of a loop, at crossings, or by the inside of a bend. Long-range towers
(Sniper, Mortar) go anywhere with clear sight; they care about line of sight, not position.

- Monkey Meadow: centre of the map just below the top enclosed area gives the widest
  coverage. HIGH. https://www.bloonswiki.com/Monkey_Meadow_(BTD6). A higher tower can
  reach other path sections (MED, guide in search results). No water.
- Logs: any spot with intersections; use the long track. HIGH (see above).
- Resort: loops and the straight top lane for pierce; pool between the inner rectangles
  for water towers. HIGH.
- Cubism: put towers close to the top of a shape (kill zone); centre; water spot exists.
  HIGH.
- Four Circles: centre covers four sectors and several straight lines; pools in the top-left
  and bottom-right circles. HIGH. https://www.bloonswiki.com/Four_Circles
- Three Mines 'Round: path loops three times anticlockwise around the centre. Land towers on
  dried land and bridges, not riverbanks; small puddles take water towers. Bananite crystals
  block placement and line of sight; the first crystal is worth removing, the rest are
  optional. HIGH. https://www.bloonswiki.com/Three_Mines_'Round and
  https://bloons.fandom.com/wiki/Three_Mines_'Round
- Scrapyard: limited-range towers on the top-left box to hit bloons many times; long-range
  towers on the boxes also good. HIGH. https://www.bloonswiki.com/Scrapyard
- Spa Pits: central water space suits water towers; land is scarce. HIGH.
- Tinkerton: decent-range towers in the middle cover many track parts; the orange juice
  containers (bottom left) let land towers see over obstacles. HIGH.
- Town Center: central portion; left ocean for water towers. HIGH.
- Hedge: walls block line of sight; the two central gaps fit only small towers. HIGH.
- Frozen Over: ice shelf at the top only interferes with Banana Farm placement; Sniper or
  Mortar can sit on it; many small triangles suit Tack and Ice. HIGH.
  https://www.bloonswiki.com/Frozen_Over
- Winter Park: place where one tower covers several sections; the fountain is ringed by
  track, so Buccaneers at its left/right extreme cover four sections. HIGH.
  https://www.bloonswiki.com/Winter_Park
- Candy Falls: vertical chocolate river in the centre takes water towers; the watermill
  near the candy house blocks placement. HIGH. https://www.bloonswiki.com/Candy_Falls
- Park Path: curvy track suits area-damage towers. LOW (ranking list only).
- Skates: frozen loops, cross-paths good for high-damage towers. LOW (ranking list only).
- Carved: visibility challenges, Mortar does well. LOW (ranking list only).
- Luminous Cove (Intermediate): see `2026-11-01-placement-and-naval-play.md`.

Sauda-type melee heroes: no map-specific source found. Reasoning only: melee range is short,
so place at a bend or crossing where bloons pass within reach, and avoid straight
stretches. LOW.

## 4. Gaps (no usable text found)

Tree Stump, Skull Tweak, In The Loop, Alpine Run, One Two Tree, The Cabin, Lotus Island,
Middle of the Road, End of the Road, and most Intermediate maps apart from Luminous Cove.
Beginner list (HIGH, bloonswiki category): Alpine Run, Candy Falls, Carved, Cubism, End Of
The Road, Four Circles, Frozen Over, Hedge, In The Loop, Logs, Lotus Island, Middle of the
Road, Monkey Meadow, One Two Tree, Park Path, Resort, Scrapyard, Skates, Skull Tweak, Spa
Pits, The Cabin, Three Mines 'Round, Tinkerton, Town Center, Tree Stump. Winter Park is
listed in search results with Beginner-style content but its tier was not confirmed. The
Intermediate category snippet (incomplete) named Adora's Temple, Ancient Portal, Balance,
Bazaar, Bloonarius Prime, Chutes, Covered Garden, Cracked, Downstream, Encrypted, Firing
Range, Haunted, KartsNDarts, Lost Crevasse, Luminous Cove, Moon Landing, Polyphemus,
Protect The Yacht, Quarry, Quiet Street, Rake, Spice Islands, Spring Spring, Streambed,
Sulfur Springs, Water Park. Next step if wanted: look at map screenshots in play and let the
agent record placement lessons itself.

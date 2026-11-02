Purpose: beginner-level BTD6 strategy knowledge - openers, camo/lead timing, economy, hero choice, placement heuristics and worked example build orders - for the agent to reason from (examples, not scripts to replay blindly).

Sources (retrieved 2026-11-01):
- https://mobilegamemaster.com/btd6-best-towers-for-beginners-early-game/ (openers: triple dart, ninja carry, sub spam; Nov 2025)
- https://steamcommunity.com/app/960090/discussions/0/596272651478029114 ("Give tips to beginners" thread, Apr 2025)
- https://bloon.games/btd6-monkey-meadow-east-standard-strategy-guide (Monkey Meadow Easy, Mar 2024)
- https://www.bloonswiki.com/Monkey_Meadow_(BTD6) and https://www.bloonswiki.com/Category:Beginner_maps_in_BTD6 (via search summaries)
- https://bloon.games/top-5-easiest-maps-for-chimps-beginners/ and https://bloons.fandom.com/wiki/Tree_Stump (map features, via search summaries)
- https://basicallyaverage.com/what-pops-bloons/ (counters per threat, Oct 2023)
- https://www.dexerto.com/gaming/bloon-td6-best-heroes-1767215/ (heroes, Jan 2023)
- https://github.com/hemisemidemipresent/cyberquincy (prices, round cash) and Bloonology stat sheets (farm income, village buffs) - see `towers.md`

All prices are Medium unless noted. Budget checks use the cumulative-cash table in `game-basics.md` (cash if every bloon is popped, start included).

## Core checklist (applies to every map)

By the round shown, the place where bloons pass must have:
1. **R20**: something that is not explosion-only (blacks). R22: not freeze-only (whites). R25: not magic-only (purples).
2. **R24 / R33**: camo detection (R24 is one camo green; R33 is 33 camo bloons - the real test).
3. **R28**: lead popping (6 leads; 9 at R30, 14-15 at R37-38).
4. **R38+**: multi-damage attacks for ceramics (10 HP each).
5. **R40**: dedicated MOAB damage. A MOAB leak (616 lives) ends a Medium game.
6. **R60 (Medium final)**: enough blimp damage for a BFB (700-HP shell, then 4 MOABs).

Community rule (Steam 2025): get camo first, then lead, then something that does both.

## Early-game openers (rounds 1-20)

- **Triple Dart**: 2-3 Dart Monkeys ($200 each) near the start of the track, upgraded toward 0-3-2 (Triple Shot + Enhanced Eyesight camo). Suggested maps: Logs, Monkey Meadow, Cubism.
- **Ninja carry**: one Ninja ($400, sees camo) pushed toward 4-0-1 (Bloonjitsu, total $5,050) as fast as money allows, plus 1-2 darts. Community claims a 4-0-1/4-0-2 ninja carries much of rounds 1-30+.
- **Sub spam** (water maps only): one Sub upgraded to 2-0-3 (total $3,505), then 2-3 more. Subs do NOT pop lead or see camo on their own - add a 0-2-0 Heat-Tipped sub (lead) and a camo source.
- Other community "carries" (Steam 2025): 0-0-3 Dart early; 4-2-0 Alchemist buffing a strong tower; 0-3-2 Wizard (needs a separate purple answer); 0-4-2 Buccaneer on water; Heli 3-0-0 then 3-2-0 then 4-2-0 for single-lane maps.
- Place the hero early (rounds ~3-15) so it gains levels. On Medium the hero is usually affordable around R3-R5.
- Spend as money arrives instead of saving: an idle $500 early is wasted DPS. Exception: save before R40 for a MOAB answer.

## Covering camo and lead before they arrive

| Need | Cheapest reliable options (total Medium cost) | Notes |
|---|---|---|
| Camo by R24 (really R33) | Ninja $400; Desperado 0-1-0 $450; Dart 0-0-2 $490; Mermonkey 0-0-1 $500; Sniper 0-1-0 $600; Wizard 0-0-2 $850; Ice 2-0-0 $900 | Village 0-2-0 ($3,450) later gives camo to everything in its radius |
| Lead by R28 | Bomb $375 (not black); Alchemist $550; Wizard 0-1-0 $550; Sniper 1-0-0 $700; Boomerang 0-0-2 $715; Druid 1-0-0 $750; Sub 0-2-0 $1,075 | Boomerang 0-2-2 ($1,140) is a common all-round R28 fix |
| Camo + lead together (R37, R59) | Engineer 0-3-0 foam $1,850; Ninja 0-0-3 Flash Bomb $3,400; Village 0-2-0 next to a lead popper; Village 0-3-0 MIB $10,950 | R59 has 50 camo leads |
| First MOAB R40 | Bomb 0-3-0 MOAB Mauler (2-3-0 total $2,925); Bomb 0-4-0 MOAB Assassin ability (2-4-0 $6,375); Sniper 3-0-0+; Sub 0-3-0; Ninja 0-0-4 Sticky Bomb | Use abilities on the blimp itself |
| BFB R60 | two MOAB Assassins' abilities, Sniper 4-0-0 Maim MOAB (stuns), Super Monkey 3-0-0, Wizard 4-0-x | Cumulative cash by R59 is about $54k |

## Economy

- **Banana Farm** ($1,250): base 4 bananas x $20 = $80/round, bananas must be clicked within 15 s (30 s with 0-1-0). Payback: base ~16 rounds; 2-0-0 ($2,350 total, $160/round) ~15 rounds; 0-0-3 Marketplace ($4,600 total, $320/round, paid automatically) ~14 rounds. For an agent that acts through clicks, Marketplace saves collecting work.
- **When farming pays**: only if rounds remaining exceed payback. On Medium (ends R60) a farm bought after about R44 cannot pay for itself; on Easy (ends R40, prices x0.85 so payback is about 12-13 rounds) after about R27-R28; on Hard (ends R80) after about R64. Farm income is the same on every difficulty. Buy farms in calm stretches (e.g. after R17, between threat rounds), never in place of a missing camo/lead/MOAB answer. Community advice: farms help learning but do not build a whole plan on them; they are disabled in CHIMPS.
- **Farms are a reserve**: selling refunds 70%, so a farm can be sold in an emergency to fund defense.
- **Monkey Village**: 0-0-1 Monkey Business makes tier 1-3 upgrades in range 10% cheaper; 0-0-3 Monkey Town adds +50% pop cash for towers in range. Its main value is 0-2-0 camo and 2-0-0 attack speed for a cluster of towers.
- **Pop income drops** to 50% after R50 and 20% after R60, so the cash curve flattens late. Spend heavily before R50 on things you will need anyway.
- Other income: Buccaneer 0-0-3 Merchantman, Druid 0-4-0, Alchemist 0-0-3, Engineer 0-0-4, Benjamin hero.

## Hero choice (see `towers.md` for the full table)

- **Quincy** ($540): always available; simple damage. Default first game.
- **Sauda** ($600) or **Obyn** ($650): easier early game; community warns Sauda reliance fails on multi-lane maps.
- **Ezili** (camo from level 1) or **Etienne** (gives all towers camo at a mid level) when camo is the problem.
- **Gwendolin**: fire pops lead early; cannot pop purples until level 16 (2023 guide).
- **Benjamin**: economy only - pick when the defense is already comfortable.
- Heroes must be owned; this project never buys heroes or other account items.

## Placement heuristics

- **Range circle vs track length**: the best spot puts the most track inside the circle. Inside a bend or a loop beats beside a straight; a crossing where the track passes twice counts double.
- **Short range (Tack 23, Ice 20, Dart 32)** goes right against the track on a curve. **Infinite range** (Sniper, Mortar, Dartling, Ace) can sit anywhere - do not waste prime curve spots on them.
- **Splash** (Bomb, Mortar, Ice, Wizard Wall of Fire) where bloons bunch: bends, crossings, slow zones.
- **Early towers near the entrance** get many shots at each bloon (mobilegamemaster "near the front of the track"); add a cheap leak catcher near the exit later (Spike Factory is ideal: it sees camo).
- **Cluster for buffs**: Village radius is 40; place it where 3+ attacking towers touch the circle, and plan big footprints (Village XL, Super XL, Farm XXL, Heli XXL) away from the best track spots.
- **Line of sight**: map objects can block projectiles. Guided Magic, Glaive Ricochet, Druid lightning, Spike Factory and Skywarden Thundering Arc work over walls. On Tree Stump the central stump ignores the surrounding logs.
- **Water**: Sub and Buccaneer only on water; Mermonkey gains range on water; Ice 0-3-0 Arctic Wind lets land towers stand on nearby water.
- **Targeting**: default is First. Strong helps snipers vs ceramics/blimps; Close for short-range towers near crossings.
- **Read the map from the first round**: watch where R1 bloons enter and exit before committing big money.

## Example build orders (reason from these; adapt to the actual board)

These are composed from the cited community openers and counters, with budgets checked against round cash. They have not been played by this agent yet - record what actually happened in episodic memory and confirm or contradict them as lessons. "By R" means the purchase should be done before that round starts. Costs are Medium tier prices; brackets show [running total spent / cumulative cash after the previous round].

### 1. Monkey Meadow - Medium (first Medium game)
Map: beginner, no water, one winding single lane with open placement; the centre covers several passes of the track.
- R1: 2 Darts at the first bend near the entrance, ranges overlapping [$400 / 650].
- By R5: Hero (Quincy $540) where it covers a crossing or bend [940 / 1,221].
- By R9: Dart A 0-2-0 ($290), Dart B 0-0-1 ($90) [1,320 / 1,930].
- By R13: Ninja ($400) + 1-0-0 ($350) where the track passes twice [2,070 / 2,824].
- By R17: Ninja 2-0-1 ($650) - camo solved early [2,720 / 3,899].
- By R22: Bomb Shooter 2-0-0 ($1,275) on a bend after the ninja - lead for R28 [3,995 / 5,219].
- Optional by R27: Banana Farm ($1,250) in a corner [5,245 / 6,629].
- By R33: Ninja 3-0-1 ($900), Bomb 2-2-0 ($650) [6,795 / 9,447].
- By R40: Bomb 2-3-0 MOAB Mauler ($1,000), Ninja 4-0-1 Bloonjitsu ($2,750) [10,545 / 16,985].
- R40-R46: Village 2-2-0 touching Ninja + Bomb ($5,350; radar = camo for all) [15,895 / 26,056].
- R46-R50: Bomb 2-4-0 MOAB Assassin ($3,450), second Bomb 2-3-0 ($2,925) [22,270 / 38,310].
- R50-R59: second Bomb to 2-4-0 ($3,450), then more blimp damage (e.g. Sniper 4-0-0 Maim MOAB $10,500 or Alchemist 3-0-0 next to a bomb $2,550). Fire both Assassin abilities at the R60 BFB.

### 2. Logs - Medium (water variant)
Map: beginner, long zigzag path with water access.
- R1: Dart ($200) at the entrance + Sub ($325) in water beside a long straight [525].
- By R6: Sub 0-0-1 Twin Guns ($450) [975 / 1,385].
- By R9: Hero ($540; Pat Fusty can stand in water if owned) [1,515 / 1,930].
- By R14: Sub 2-0-1 Advanced Intel ($630), second Sub ($325) [2,470 / 3,106].
- By R19: Sub 1 to 2-0-2 Airburst ($1,000) [3,470 / 4,422].
- By R23: Ninja 1-0-0 ($750) near the subs - camo [4,220 / 5,517].
- By R27: Sub 2 to 0-2-0 Heat-Tipped ($750) - lead [4,970 / 6,629].
- By R33: Sub 1 to 2-0-3 Triple Guns ($1,100), Sub 2 to 2-2-0 ($630), Ninja 2-0-1 ($650) [7,350 / 9,447].
- By R40: Sub 2 to 2-3-0 Ballistic Missile ($1,350) and Village 0-2-0 over the subs ($3,450) so every sub sees camo [12,150 / 16,985].
- R40-R50: two more 2-0-3 subs ($3,505 each), Sub 1 to 2-0-4 Armor Piercing ($2,500) [21,660 / 38,310].
- R50-R59: a blimp answer for R60 (Sub 2-4-0 First Strike $13,000, or a 2-4-0 Bomb $6,375 on land).

### 3. Tree Stump - Medium
Map: beginner; logs around the track block line of sight; towers on the central stump ignore those obstacles.
- R1: 2 Darts near the entrance [400].
- By R5: Hero ($540; Obyn if owned - his attacks pass walls) [940 / 1,221].
- By R11: Wizard ($250) on the stump, 1-0-2 (Guided Magic through walls + Monkey Sense camo, $775) [1,965 / 2,443].
- By R16: Boomerang ($315) 0-2-0 ($425) where it sees a long stretch [2,705 / 3,631].
- By R24: Boomerang 0-2-2 Red Hot Rangs ($400) - lead; optional farm ($1,250) [4,355 / 5,794].
- By R33: Ninja 2-0-1 ($1,400), Wizard 2-0-2 ($450), Boomerang 0-3-2 Bionic ($1,250) [7,455 / 9,447].
- By R40: Bomb 2-3-0 ($2,925) [10,380 / 16,985].
- R40-R47: Village 2-2-0 on/near the stump ($5,350), Wizard 3-0-2 Arcane Mastery ($1,450), Bomb 2-4-0 ($3,450), Ninja 4-0-1 ($3,650) [24,280 / 27,693].
- R48-R59: second Bomb 2-4-0 ($6,375), Wizard 4-0-2 Arcane Spike ($10,000) for the R60 BFB.

### 4. Town Center - Medium
Map: beginner but one of the trickier ones; several crossings, obstacles (range boosters help).
- R1: Tack Shooter ($260) right on a crossing + Dart ($200) [460].
- By R4: Tack 0-0-2 ($300) [760 / 1,046].
- By R8: Hero ($540) [1,300 / 1,730].
- By R15: Ninja 2-0-1 ($1,400) at a crossing [2,700 / 3,365].
- By R22: Bomb 2-0-0 ($1,275) at a crossing; Tack 2-0-2 ($370) [4,345 / 5,219].
- By R28: Tack 3-0-2 Hot Shots ($600) - lead; Village 1-0-0 ($1,600) touching tack + bomb + ninja [6,545 / 7,291].
- By R40: Bomb 2-3-0 ($1,650), Ninja 4-0-1 ($3,650), Village 1-2-0 radar ($2,250) [14,095 / 16,985].
- R40-R50: Tack 4-0-2 Ring of Fire ($3,500), Bomb 2-4-0 ($3,450), Village 2-2-0 ($1,500), second Bomb 2-4-0 ($6,375) [28,920 / 38,310].
- R50-R59: Alchemist 3-0-0 or 4-0-0 next to the Ring of Fire ($2,550-$5,400); more blimp damage for R60.

### 5. In The Loop - Easy (simplest first win)
Map: beginner; tight loops where splash hits many bloons. Easy = prices x0.85, 200 lives, ends after R40 (one MOAB). Prices below are approximate Easy prices.
- R1: Bomb Shooter (~$320) inside the tightest loop + Dart (~$170) [~490].
- By R5: Quincy (~$460) [~950 / 1,221].
- By R12: Bomb 2-0-0 (~$770) [~1,720 / 2,632].
- By R19: Ninja 2-0-1 (~$1,190) - camo; darts and ninja cover R20 blacks [~2,910 / 4,422].
- By R27: Bomb 2-2-0 (~$550), a second Dart 0-2-2 (~$665) [~4,125 / 6,629].
- By R35: Bomb 2-3-0 MOAB Mauler (~$850), Ninja 3-0-1 (~$765) [~5,740 / 10,564].
- By R40: Ninja 4-0-1 (~$2,340), Bomb 2-4-0 MOAB Assassin (~$2,935); fire the ability at the R40 MOAB [~11,015 / 16,985].
- Alternative first game: the same plan on Monkey Meadow Easy (bloon.games' Easy guide uses Quincy at intersections, a Bomb 2-3-0 then 2-4-0 in the first square, and a Dart 0-2-2 plus an end-of-map dart).

## What to learn from each game (for lessons)

- Which round first leaked, what type, and whether the checklist above was met at that spot.
- Whether money sat unspent for more than a round.
- Whether a placement covered less track than expected (range circle vs actual path).
- Whether an ability (MOAB Assassin, hero) was ready and used when the blimp arrived.

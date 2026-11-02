Purpose: why towers win or lose - which damage answers which bloon property, which towers make each other stronger, when spending pays back, where to place, and how to play Military Only - so the agent can reason about new boards instead of replaying build orders.

Note: these are reference notes to check against real play. The agent's own confirmed lessons (lessons.md) outrank anything here. Tags: [version or date the source states, or "version unstated"] and [trust: high / medium / low]. High = Ninja Kiwi or stat sheets taken from game data; medium = established guides and wiki strategy pages; low = one forum post, or not cross-checked. Current game is about v57; BTD6+ builds may lag Steam, so stat-sheet numbers from v50-v55 can be stale.

Sources (retrieved 2026-11-01):
- Bloonology stat sheets (game-data stat dumps, indexed by https://github.com/hemisemidemipresent/cyberquincy/blob/master/helpers/bloonology.js): Sniper https://pastebin.com/raw/8uQuKygM (v53.1), Heli https://pastebin.com/raw/dfwcqzDT (v52.1), Mortar https://pastebin.com/raw/64s0RqaZ (v53.2), Dartling https://pastebin.com/raw/DDkmKP6n (v52.1), Ace https://pastebin.com/raw/hACdmBFa (v52.0), Sub https://pastebin.com/raw/F9i5vPX9 (v55.2), Buccaneer https://pastebin.com/raw/EuiGUBWs (v55.2), Ice https://pastebin.com/raw/3VKx3upE (v53.1), Glue https://pastebin.com/raw/cg8af3pj (v52.0), Alchemist https://pastebin.com/raw/76m7ATYF (v53.2), Village https://pastebin.com/raw/e2QHaQSD (v52.2), Silas https://pastebin.com/raw/YzUizHHx (v50.2), Striker Jones https://pastebin.com/raw/hrH8q0bd (v52.2), Rosalia https://pastebin.com/raw/CbXjwva7 (v44.1), Ezili https://pastebin.com/raw/dYu1B9bp (v45.3), Brickell https://pastebin.com/raw/amw39T29 (v45.3)
- Upgrade prices: `towers.json` in this folder (CyberQuincy costs.json, auto-fetched 2026-08-30, ~v56)
- Round cash: `rounds.json` in this folder (CyberQuincy round data, ~v52-53)
- https://www.bloonswiki.com/Strategy:Military_Only and https://www.bloonswiki.com/Military_Only (page is a stub, last updated for v46.3; direct fetch works since 2026-11-02 and confirms 60 rounds on Medium)
- https://www.bloonswiki.com/Damage_type , https://www.bloonswiki.com/Bloon_immunity , https://www.bloonswiki.com/Glass_Bloon_(BTD6) (via search summaries; immunity details)
- https://steamcommunity.com/app/960090/discussions/0/3887226396796027847 (military tips thread, Sep-Oct 2023)
- https://www.pocketgamer.com/bloons-td-6/tier-list-best-heroes (updated 2026-11-01, v57.4; hero roles only)
- Banana Farm stat sheet https://pastebin.com/raw/Es0nVqt1 (v52.2)
- https://bloon.games/complete-guide-to-banana-farms-in-btd6/ (2026-05-05; farm paths, Banana Farmer power)
- https://www.bloonswiki.com/EZ_Collect_(BTD6) , https://www.bloonswiki.com/Banana_Salvage_(BTD6) , https://www.bloonswiki.com/Banana_Farmer_(BTD6) , https://www.bloonswiki.com/Banana_Farm_(BTD5) (via search summaries; direct fetch blocked)
- https://www.bloonswiki.com/Spa_Pits , https://www.bloonswiki.com/In_The_Loop , https://www.bloonswiki.com/Skates (via search summaries; map ease and water spots)
- https://steamcommunity.com/app/960090/discussions/0/3041607080058110658/?ctp=3 (farm hover-cluster comment, date not shown)

Code reading: `a-b-c` = tiers on path 1-2-3. Crosspath rule: one path to 5, one other to 2, third stays 0. Prices are Medium.

## 1. Damage types (short version; full table in `bloons-and-rounds.md`)

| Type | Cannot damage | Notes |
|---|---|---|
| Normal | nothing | the universal answer; Sniper 1-0-0 makes the rifle normal [v53.1] [trust: high] |
| Sharp | lead, frozen bloons | most darts; this matters when a freezer (Silas, Ice) is on the same lane [version unstated] [trust: medium] |
| Explosive | black, zebra, DDT | bombs, mortar base shell, Ace pineapples [trust: high] |
| Fire | purple | Buccaneer Hot Shot grapes, Gwendolin before L16 [trust: medium] |
| Energy | lead, purple | Dartling 3-0-0 Laser Cannon, Wizard base [trust: medium] |
| Plasma | purple | Ezili curse, Adora bolt, Obyn spirit [v45-52 sheets] [trust: high for the type, medium for the immunity] |
| Cold | white and lead (so zebra too); black is fine | settled by the bloonswiki BTD6 damage-type table (2026-11-02). Ice 2-0-0 Cold Snap switches to Glacier, which pops lead but still not white [trust: high] |
| Frigid | white, zebra, purple (wiki immunity page); lead unverified | Silas ice-ball and fragments are frigid [version unstated] [trust: low] |
| Glacier / metal freeze | glacier can hit frozen bloons; "metal" variants also hit lead | Silas explosion is glacier, Frozen Burial is metal glacier freeze [v50.2] [trust: medium] |
| Shatter | lead | Silas Frozen Cascade blast [v50.2] [trust: medium] |

## 2. Bloon property -> what beats it

| Property | Cheapest reliable answers (Medium total) | Common traps |
|---|---|---|
| **Camo** (detect) | Ninja base $400; Desperado 0-1-0 $450; Dart 0-0-2 $490; Mermonkey 0-0-1 $500; Skywarden 2-0-0 $520; Sniper 0-1-0 $600; Mortar 0-0-1 $800 (since v56.0); Druid 4-0-0 $7,800 (since v54.0); Ace 0-2-0 $1,350; Dartling 0-1-0 $1,100; Heli 0-2-0 $2,400; Buccaneer 0-0-2 $950; Village 0-2-0 Radar $3,450 gives detection to every tower in 40r (48r with 1-0-0) [v52.2] [trust: high]. Heroes: Ezili, Sauda, Silas, Geraldo nails from L1; Quincy L5; Etienne drones L5, global camo for all towers L8 [hero sheets] [trust: high] | Sub 2-0-0 Advanced Intel only shoots what other towers can see; a camo bloon that only one tower can see is easy to leak [v55.2] [trust: high] |
| **Camo** (remove, so every tower can hit it) | Mortar 0-0-3 Signal Flare: flare 50p, 52 blast radius, removes camo, total $2,300 [v53.2] [trust: high]; Sub 3-0-0 sonar 100p removes camo, total $1,655 (water) [v55.2] [trust: high]; Ice 3-0-0 Ice Shards removes camo and regrow, total $2,400, and 4-0-0 Embrittlement adds lead removal and +1 damage taken, total $4,700 [bloonswiki v55-57] [trust: high]; Ninja 0-2-0, Wizard 0-0-3 Shimmer, Engineer 0-3-0 (see `towers.md`); heroes: Ezili L9 curse removes camo/regrow/fortified, Brickell L15 mines, Corvus L5 Vision spell (15 s) [hero sheets] [trust: high] | MOAB Glue (Glue 0-0-3) does NOT remove camo; the v52.0 sheet has no camo removal on any glue tier [trust: high]. Alchemist has none either; its acid puddles cannot hit camo [v53.2] [trust: high]. Village Radar gives detection, it does not strip camo |
| **Lead** | Mortar base (explosive) $600; Sniper 1-0-0 $700; Sub 0-2-0 $1,075; Buccaneer 0-2-0 $1,450 (fire); Ace 0-1-0 pineapples $1,000; Heli 3-0-0 rotors $4,250; Dartling 0-3-0 Hydra $6,550; Alchemist 2-0-0 Acidic Mixture Dip (total $1,150) gives lead popping to the towers it dips; the Alchemist's own acid potions pop lead too [v53.2, corrected 2026-11-02] [trust: high] | Sharp, shatter, energy all bounce off lead. Silas ice-wall cannot affect lead [v50.2] [trust: high] |
| **Purple** | anything sharp, explosive or normal: snipers, mortars, darts | Energy/fire/plasma towers: Wizard base, Buccaneer Hot Shot grapes, Dartling Laser Cannon line, heroes Adora, Ezili, Obyn, Gwendolin before L16 [trust: medium] |
| **Black** | sharp or normal: Sniper, Heli darts, Mortar 0-3-0 (Heavy Shells turn the shell normal) [v53.2] [trust: high] | Bomb Shooter and base Mortar, Ace pineapples. Striker Jones L5 lets explosives hurt blacks (partial; 100% at L19) [v52.2] [trust: high] |
| **White** | anything not cold | Ice base, Silas slow aura and ice-wall (until Silas L13 removes all white immunity) [v50.2] [trust: high] |
| **Zebra** | sharp or normal | both explosive and cold fail; an Ice + Bomb lane has no zebra answer |
| **Regrow** | pop fast; Village 0-1-0 pauses regrow (+$250); Ice 4-0-0, Ezili L9, Corvus haunt remove it | slow, low-damage towers let it heal back |
| **Fortified** (from R45) | doubles health: fortified ceramic 20, fortified MOAB 400. Alchemist 0-2-0 or Ezili L9 strip it | 1-damage high-pierce attacks barely dent fortified ceramics |
| **Ceramic** (10 HP shell) | damage per hit, and ceramic-damage bonuses: Sniper 3-0-0 does 70 to ceramics; Mortar 0-3-0 5 per hit; Sub 0-3-0 missile 6 [sheets v53-55] [trust: high] | pierce-heavy 1-damage towers (Heli base, Ace base, Silas fragments) |
| **MOAB-class** | single-target damage plus control: Sniper 3-0-0 (20 per shot), 2-0-3 / 2-0-4 (fast 7-9 dmg), 4-x-x Maim MOAB stuns MOABs 3 s per hit; Ace 3-0-0 blimp missiles 18 dmg; Heli 0-0-3 MOAB Shove (MOABs and BFBs only since v57.0); Buccaneer 0-4-0 MOAB Takedown hooks the strongest blimp every 45 s (not ZOMG/BAD) [sheets] [trust: high] | Ice base cannot target blimps; Silas ice-wall needs 30 pierce per blimp and freezes it only 1 s [v50.2] [trust: high]. A MOAB leak costs 616 lives, so on Medium (150 lives) one leak ends the game |

## 3. Synergies worth knowing (one line why)

- **Village 0-2-0 Radar + any lead popper**: camo and lead solved at one spot for $3,450 [v52.2] [trust: high].
- **Village 2-0-0 Jungle Drums**: every tower in radius attacks at 85% cooldown (about 18% more DPS) [v52.2] [trust: high].
- **Village 0-3-0 MIB**: every tower in radius deals normal damage, so purple/lead/black stop mattering [v52.2] [trust: high].
- **Alchemist 2-0-0+ next to a fast attacker**: acid-dip gives lead popping and +1 ceramic/MOAB damage for 10-30 shots; 3-0-0 brew adds +1 dmg, +2 pierce, 90% cooldown, +10% range [v53.2] [trust: high]. Best on high attack-rate towers (each shot gets the +1).
- **Glue + damage**: base glue slows bloons to 50% for 11 s or 3 layers; since v57.0 Stickier Glue (0-0-1) lasts 18 s and MOAB Glue (0-0-3) holds blimps at 62.5% for 6.75 s [v57.0 update history] [trust: high]. Slower bloons stay longer in splash zones.
- **Ice/Silas + normal or explosive damage**: freezes clump and slow bloons, but frozen bloons ignore sharp damage. Pair freezers with normal (Sniper 1-0-0+, Mortar 0-3-0), explosive or glacier, not plain darts [trust: medium].
- **Ice 4-0-0 Embrittlement**: brittle bloons lose lead and frozen immunity and take +1 from everything for 2 s; removes camo and regrow [v53.1] [trust: high].
- **Striker Jones + Bombs/Mortars**: 90% cooldown from L4 (81% at L18), mortar blast +10% at L7, black immunity removed at L5 [v52.2] [trust: high].
- **Rosalia + Aces/Helis**: 10% off placing and upgrading aces and helis in her workshop range from L6 [v44.1] [trust: high].
- **Admiral Brickell + water towers**: reworked in v57.0: the pierce aura starts at level 4 for every water tower in range; Naval Tactics starts weaker (0.66x cooldown until level 16), applies to all water and amphibious towers from level 8, and adds +1 damage from level 14 [v57.0 patch notes] [trust: high]. The older v45.3 numbers (+1 pierce at L8, 50% cooldown for 12 s) are out of date.
- **Ezili totem (L7)**: towers in 78r get 85% cooldown, +1 pierce, +20% range and camo for 60 s, costs 1 life [v45.3] [trust: high].
- **Etienne L8**: camo detection for every tower on the map [version unstated] [trust: high].
- **Several Sniper 0-4-0 Supply Drops**: using one fires every other ready cash Supply Drop too [v53.1; the wiki's v57 mechanics text still says so, though the in-game description no longer mentions it] [trust: medium-high]. Since v57.0 each Supply Drop has an Ammo Swap toggle (cash crate or ammo crate, shared cooldown): check it is on the cash crate when the drop is meant as income [v57.0 patch notes] [trust: high].
- **Mid-level classics** (community, [version unstated] [trust: medium]): Ninja 4-0-x + Alchemist 4-x-0; Bomb 2-3-0/2-4-0 near a Radar village; Sub 2-0-3 spam with one 0-2-0 for lead; Heli 3-2-0 -> 4-2-0 on single-lane maps.

## 4. Economy theory

- **Income per round (Medium, all pops)** from `rounds.json` [~v52-53] [trust: high]: R10 $314, R20 $186, R27 $662, R30 $337, R35 $1,150, R39 $1,759, R40 $521, R45 $2,422, R50 $3,016. Pop cash halves after R50, so R51-R59 averages about $2,000. Cumulative: after R27 $7,291; after R39 $16,985; after R50 $38,310; after R59 $54,212.
- **Cheapest move that handles the next threat**: look up the next danger round (`bloons-and-rounds.md`), list what it needs (camo, lead, ceramic damage, blimp damage), buy the cheapest option that covers it at the place bloons actually pass, then put the rest into growth (economy or the tower you will scale anyway).
- **Payback rule**: an income purchase is worth it only if rounds left > cost / extra income per round. Banana Farm base pays back in about 16 rounds (see `strategies.md`), so on Medium stop buying farms after about R44.
- **Sniper Supply Drop** (0-4-0, $7,600 for the tier; since v57.0 the Ammo Swap toggle must be on the cash crate): $1,100 per drop, 90 s cooldown (90 s initial), max 3 uses and none after 180 s into a round [v53.1] [trust: high]. With one drop per round that is about 7 rounds to pay back, and it still shoots. Unverified how many drops a typical Monkey Meadow round allows; record it.
- **How long must a defense buy survive?** Selling refunds 70% (`game-basics.md`), so a tower that later gets sold costs only 30% of its price. A temporary fix bought for one danger round and sold later is cheap; a tier you will keep upgrading is never wasted.
- **Leak math**: a leak costs the bloon's RBE in lives. Ceramic 104, MOAB 616. Saving money by under-building before a MOAB round is never worth it on Medium.
- **Spend before R50**: anything you will need for R60 is cheaper (relative to income) to buy by R50.

## 5. Placement theory

- **Coverage**: the value of a spot = track length inside the range circle. Inside of a bend or a spot where two passes of the track overlap beats a straight. Village range is 40, Ice zone 20, Heli 42 around the heli, Silas 55 [sheets] [trust: high].
- **Infinite-range towers** (Sniper, Mortar, Dartling, Ace flight path) go on leftover spots, never on a prime bend.
- **Mortar** shoots at a target point you set; its base shell has 18 random spread and a 20 blast radius [v53.2] [trust: high]. Aim at the densest crossing or bend early in the track; re-aim after moving defense.
- **Dartling** fires toward the cursor by default (confirmed, bloonswiki Targeting priority v53.2) [trust: high]. For an agent that also moves the mouse to click, that is unreliable, so set its Locked targeting (a fixed aim point, available from 0-0-0) or get 0-0-4 BADS Target Independent (range 130). Heli has the same trap: it defaults to Follow Mouse.
- **Ace** flies a pattern (circle radius 80, figure-8 radius 40; 0-0-2 Centered Path is movable) [v52.0] [trust: high]. Pick the pattern that crosses the most track.
- **Heli**: 2-0-0 Pursuit chases bloons on its own; otherwise it locks to a place you set [towers.md] [trust: medium].
- **Chokepoints**: splash (Mortar, Bomb, Silas explosions) where bloons bunch. Slows and freezes (Silas aura 30r, ice) placed before the damage, so bloons arrive slow.
- **Targeting** (Tab to cycle): First = leak prevention (default). Strong = Sniper on MOAB/ceramic rounds so bullets hit the biggest threat. Last = spreads damage from the back of a dense group. Close = short-range towers at a crossing.
- **Leak catcher**: keep one global-range tower (a Sniper on First) able to hit anything near the exit.

## 6. Military Only

Mode facts: played on Medium, unlocked after beating the map on Medium Standard; only Military towers and heroes allowed [v46.3] [trust: medium]. The wiki says camo and lead are less of a threat than in Primary Only [v46.3] [trust: medium]. Ends at R60 like Medium standard [bloonswiki Strategy:Military_Only, v46.3] [trust: medium]. Military towers: Sniper, Sub, Buccaneer, Ace, Heli, Mortar, Dartling (Sub and Buccaneer need water; Monkey Meadow has none).

### How each military tower covers the threats

| Tower | Camo | Lead / black / purple | Ceramic + MOAB | Agent notes |
|---|---|---|---|---|
| Sniper ($350) | 0-1-0 Night Vision, +2 dmg to camo [v53.1] [trust: high] | 1-0-0 Full Metal Jacket = normal damage (all three) [v53.1] [trust: high] | 3-0-0: 20 dmg, 70 to ceramics. 4-0-0: 30 dmg, stuns MOAB 3 s, BFB 1.5 s. 2-0-3: 7 dmg every 0.26 s (~27 DPS). 2-0-4: 9 to blimps every 0.13 s (~69 DPS) [v53.1] [trust: high] | infinite range, no aiming, one target per shot. 2-3-0 bullets bounce (3 pierce) and shrapnel turns normal [trust: high] |
| Heli ($1,500) | 0-2-0 IFR (total $2,400) | 3-0-0 Razor Rotors: 2 dmg normal, 10 pierce [v52.1] [trust: high] | 0-0-3 MOAB Shove pushes a MOAB backward; Apache 4-0-0 $20,000 | 3-2-0 solos easy, 4-2-0 medium on beginner maps (one 2023 forum post); the wiki prefers 3-0-2/4-0-2 for damage and warns it defaults to Follow Mouse [trust: low] |
| Mortar ($600) | 0-0-1 Increased Accuracy camo (since v56.0, total $800); 0-0-3 Signal Flare removes camo for everyone | base explosive pops lead, not black; 0-3-0 Heavy Shells turns the shell normal [v53.2] [trust: high] | 0-3-0: 5 to ceramics, 3 to MOABs, 0.81 s reload [v53.2] [trust: high]; 0-0-4 Shattering Shells for blimps | cheapest splash; must be aimed |
| Ace ($800) | 0-2-0 Spy Plane (total $1,350) | 0-1-0 pineapples explosive (lead yes, black no) | 3-0-0 Fighter Plane: blimp-only seeking missiles 18 dmg every 3 s [v52.0] [trust: high] | needs a big runway; random-ish coverage |
| Dartling ($850) | 0-1-0 (total $1,100) | 0-3-0 Hydra explosions are normal and see camo [v52.1] [trust: high]; 3-0-0 Laser Cannon is energy (no lead/purple) | 4-0-0 Plasma Accelerator $11,750 | cursor-aimed; avoid for the agent before 0-0-4 |
| Sub ($325, water) | 3-0-0 sonar removes camo | 0-2-0 Heat-Tipped = normal | 0-3-0 Ballistic Missile 6 to ceramics and MOABs | 2-0-3 spam is the classic water build |
| Buccaneer ($400, water) | 0-0-2 Crow's Nest | 0-2-0 Hot Shot fire (lead yes, purple no) | 0-4-0 MOAB Takedown every 45 s [v55.2] [trust: high] | 0-0-3 Merchantman income |

### Viable builds (Medium standard or Military Only, beginner single-lane maps)

1. **Sniper pair + Silas (this account's winning shape)**: the agent beat Monkey Meadow Medium, all 60 rounds with no lives lost, using Silas, a Sniper 2-5-0 (Elite Sniper with Supply Drop) and a Sniper 4-0-2 (Maim MOAB) [coordinator report, 2026-11-01; confirm in lessons.md] [trust: high for this account]. Roles: one sniper on the middle path (camo, bounce, crowd, then Supply Drop cash), one on top + bottom (lead, ceramics, MOAB stun and speed).
2. **Heli carry**: Heli 2-0-0 Pursuit early, 3-2-0 by R30 (lead + camo), 4-2-0 later; add a Sniper 4-0-x for blimps [Steam 2023] [trust: low].
3. **Mortar + Sniper**: Mortar 0-3-0 aimed at the main bend (crowd, lead, black, ceramics), Mortar 0-2-3 for decamo, Snipers for blimps [composed from sheets] [trust: medium].
4. **Ace**: 3-2-0 (missiles + camo + pineapples, total $3,350) or 2-0-3 Neva-Miss (total $5,400) as crowd support; not a solo answer [composed] [trust: low].
5. **Water maps**: Sub 2-0-3 x2-3 plus one Sub 2-3-0 and a Sub 3-0-x for decamo; Buccaneer 0-4-0 for blimps [composed from `strategies.md` and sheets] [trust: medium].

### Recommended buy order (Monkey Meadow, Silas, Medium) - composed, check against play

An example to reason from, not a script: adapt it to the actual board, cash and leaks. Budget is the cumulative cash after the round before ("by R" = done before that round starts). Matches the shape that won; exact rounds have not been replayed.

| By round | Buy | Running spend / cash available |
|---|---|---|
| R1 | Mortar $600 aimed at the central bend where the track passes twice | 600 / 650 |
| R7 | Silas $850 near the busiest bend (aura 30r slows bloons into the mortar) | 1,450 / 1,548 |
| R9 | Sniper A $350, target First | 1,800 / 1,930 |
| R13 | Mortar 0-1-0 $400, Sniper A 1-0-0 $350 (lead) | 2,550 / 2,824 |
| R18 | Sniper B $350 + 1-0-0 $350; Sniper A 1-1-0 $250 (camo) | 3,500 / 4,064 |
| R24 | Mortar 0-2-0 $500; Sniper A 2-2-0 $1,750 | 5,750 / 5,794 |
| R28 | Mortar 0-3-0 $900 (normal shell: lead, black, ceramics) | 6,650 / 7,291 |
| R33 | Sniper A 2-3-0 $2,100 (bounce); Sniper B 2-0-1 $1,750 | 10,500 / 9,447 - short by about $1,000: finish 2-3-0 by R35 instead |
| R39 | Sniper B 2-0-2 $450 then 3-0-2 $2,200; set it to Strong | 13,150 / 15,226 |
| R40-R44 | Sniper B 4-0-2 Maim MOAB $6,300 | 19,450 / 22,918 |
| R45-R48 | Sniper A 2-4-0 Supply Drop $7,600; use the drop every round it is ready | 27,050 / 27,693 |
| R49-R59 | Sniper A 2-5-0 Elite Sniper $12,000; extra Sniper 2-0-3 or Mortar 0-2-3 if money remains | 39,050 / 38,310-54,212 |
| R60 (BFB) | Maim MOAB stuns, Silas Frozen Burial (L10+) to freeze blimps 3 s, all snipers on Strong | - |

R40 check with this build: Sniper 3-0-2 does 20 per 0.78 s to a MOAB (~26 DPS) and the MOAB has 200 HP, so about 8 s of fire, plus Sniper A and the mortar for the 4 ceramics [v53.1 math] [trust: medium].

**Round 40 warning**: standard round data puts the first MOAB on R40 [~v52-53] [trust: high for Steam data]. In this account's BTD6+ build the game's own tip said the first MOAB comes the round after HUD round 41. Treat the MOAB round as unverified for BTD6+; read the in-game round preview/tip and have blimp damage ready one round early.

## 7. Next quest: win with only Military monkeys and heroes

Goal: a win on an easy map using only Military towers (Sniper, Sub, Buccaneer, Ace, Heli, Mortar, Dartling) plus a hero. This is a self-imposed rule in Standard mode, not a game mode.

- **Difficulty**: Standard Easy is the one to play. Easy ends after R40 (fewest rounds), prices are x0.85 and you get 200 lives (`game-basics.md`) [~v52-56] [trust: high]. Easy's alternate modes are Primary Only and Deflation, so the game's own Military Only mode exists only on Medium [v46.3] [trust: medium]. If Jack wants the Military Only medal, that is Medium (see section 6).
- **Already done once**: this account won Monkey Meadow Medium Standard with only Silas and Snipers (2-5-0 and 4-0-2), which is a Military-only win in practice [coordinator report 2026-11-01] [trust: high for this account]. Easy should be easier: 20 fewer rounds, cheaper towers, no BFB.
- **Map**:
  - Monkey Meadow: single lane, open, no water, already won here. Best first choice [trust: high for this account].
  - Logs or Resort: the wiki rates them the two easiest maps in the game [version unstated] [trust: medium]. Logs has water for Subs and Buccaneers per `strategies.md` [trust: medium]; Resort's water was not checked (unverified).
  - In The Loop has a water space for up to four Buccaneers or Subs [version unstated] [trust: medium].
- **Final round warning**: the standard round data has the first MOAB on R40, which is also Easy's last round [~v52-53] [trust: high for Steam data]. This BTD6+ build's tip said the first MOAB comes after HUD round 41. On Easy that would mean no MOAB at all before the win, but plan as if R40 has one. Read the round preview in game (unverified).
- **Hero**: Silas (owned, proven with snipers; his slow aura and freezes give one-shot snipers more time; sees camo from L1) [v50.2] [trust: high]. Alternatives if owned: Striker Jones with Mortars, Rosalia (10% off Aces/Helis), Brickell on water, Etienne (camo for every tower from L8), Benjamin for cash. See `heroes.md`.

### Buy order by round (Easy, Monkey Meadow, Silas) - an example to reason from, not a script

Easy prices are Medium x0.85, rounded to the nearest $5 (shown as "about"; the upgrade panel shows the real price). "By R" = done before that round starts, budget = cumulative cash after the round before (`rounds.json`; pop cash per bloon is assumed the same on Easy, unverified).

| By round | Buy (about Easy price) | Covers | Running spend / cash |
|---|---|---|---|
| R1 | Mortar ($510) aimed at the central bend where the track passes twice | early crowds; explosive pops lead later | 510 / 650 |
| R4 | Sniper A ($300), target First | leak catcher anywhere | 810 / 1,046 |
| R7 | Silas ($720) at the busiest bend, ahead of the mortar's aim point | slow, freeze, camo vision | 1,530 / 1,548 |
| R11 | Mortar 0-1-0 ($340), Sniper A 1-0-0 Full Metal Jacket ($300) | lead and every other type for the sniper | 2,170 / 2,443 |
| R16 | Sniper A 1-1-0 Night Vision ($215); Sniper B ($300) + 1-0-0 ($300); Mortar 0-2-0 ($425) | **camo by R24 done early**; two normal-damage snipers | 3,410 / 3,631 |
| R24 | Sniper A 2-1-0 ($1,105) then 2-2-0 shrapnel ($385); Sniper B 1-0-1 ($385) | R24 camo, R25 purples, crowd | 5,285 / 5,794 |
| R28 | Mortar 0-3-0 Heavy Shells ($765) | **lead by R28**: 2 FMJ snipers + normal-type mortar shell | 6,050 / 7,291 |
| R33 | Sniper B 2-0-1 ($1,105), 2-0-2 ($385) | R33 camo wave, R35 rainbows | 7,540 / 9,447 |
| R38 | Sniper A 2-3-0 bounce ($1,785); Sniper B 3-0-2 Deadly Precision ($1,870), set to Strong | R38 ceramics (70 per hit) | 11,195 / 13,949 |
| R40 | Sniper B 4-0-2 Maim MOAB (about $5,355) | R40 MOAB: stun 3 s per hit; save Silas Frozen Burial (L10) for it | 16,550 / 16,985 |

Spare cash after R33 can go into a third Sniper 2-0-3 or Mortar 0-2-3 (Signal Flare, removes camo for everything) instead.

### Water variant (Logs or In The Loop)

- **Buccaneer 0-2-3** (about $3,740 Easy, $4,400 Medium): fire grapes pop lead, Crow's Nest sees camo, Merchantman pays $200 per round; the 0-2-3 grapes keep camo [v55.2] [trust: high]. One boat covers camo + lead + income.
- **Sub 2-0-x**: Advanced Intel lets subs shoot anything another tower can see; 0-2-0 Heat-Tipped for lead; 3-0-0 sonar removes camo [v55.2] [trust: high].
- **Buccaneer 0-4-0 MOAB Takedown**: hooks the strongest blimp every 45 s [v55.2] [trust: high]. A strong R40 answer on water (0-4-0 and 0-0-3 cannot both be on one boat; use two boats).

## 8. Farming and collection

### Banana Farm (Support - not allowed in Military-only games)

Base $1,250: 4 bunches x $20 = $80 per round; bananas vanish after 15 s [v52.2] [trust: high]. Path names and prices from `towers.json` (~v56).

| Upgrade | Price | What changes | Collects for you? |
|---|---|---|---|
| 1-0-0 / 2-0-0 / 3-0-0 / 4-0-0 | 500 / 600 / 3,000 / 19,000 | 6, 8, 16 bunches ($120, $160, $320); 4-0-0 = 5 crates x $300 ($1,500) | no; crates must be hovered or picked up [2026-05] [trust: medium] |
| 0-1-0 Long Life Bananas | 300 | bananas last 30 s | no |
| 0-2-0 Valuable Bananas | 800 | $25 bunches ($100/round) | no |
| 0-3-0 Monkey Bank | 3,650 | $225/round into the bank ($233 with More Valuable Bananas MK) + 15% interest per round, cap $7,000 | no: withdraw by hand from the farm panel (exact button unverified). Bigger Banks MK raises the cap by $2,500 to $9,500 [bloonswiki 2026-11-02] [trust: high] |
| 0-4-0 IMF Loan | 7,200 | ability: instant loan, repaid from income; 85 s cooldown, max 2 per round, bank cap $10,000 | n/a. Loan size $9,000, or $10,000 with the Backroom Deals MK, which also lowers the repay rate to 40% [bloonswiki 2026-11-02] [trust: high] |
| 0-0-1 EZ Collect | 250 | larger pickup area; uncollected bananas still pay $10 (half) when they expire | partly: half value automatically [v52.2] [trust: high] |
| 0-0-2 Banana Salvage | 400 | uncollected bananas pay $17; farm sells for 80% instead of 70%; banks auto-collect when full (wiki) | mostly [v52.2] [trust: high]; bank part [trust: medium] |
| 0-0-3 Marketplace | 2,700 | $20 x 16 = $320 per round, paid with no bananas | **yes, fully automatic** [v52.2] [trust: high] |
| 0-0-4 Central Market | 15,000 | $70 x 16 = $1,120 per round; each one gives Merchantmen +10% income (stacks 10) | yes [v52.2] [trust: high] |
| 0-0-5 Monkey Wall Street | 70,000 | $4,000 and 15 lives at the end of each round; auto-collects bananas, crates, Bloon Traps and Supply Drops within range 75 [bloonswiki 2026-11-02] [trust: high] | yes |

Payback (Medium, total spent / income per round; derived from the numbers above) [trust: medium]:
- Base farm: 1,250 / 80 = about 16 rounds. 2-0-0: 2,350 / 160 = 15. 3-2-0 style: about 17. 4-x-0: marginal 19,000 / 1,180 = 16.
- 0-0-3 Marketplace (2-0-3 is $400/round): 4,600 / 320 = 14.4 rounds, no clicking. Best farm for an agent that would otherwise have to chase bananas with the mouse.
- 0-3-0 Bank: total $6,000; the balance reaches the $7,000 cap after about 12 rounds if never withdrawn (estimate), so payback is about 11-12 rounds, but only if you withdraw near the cap every time.
- **When farming pays**: buy only if rounds left > payback. Medium ends at R60: last sensible farm buy about R44 (R46 for Marketplace). Easy ends at R40 and prices are x0.85 (farm income is the same on every difficulty; the wiki has one income table): payback about 13 rounds (Marketplace about 12), so stop by about R26-R28. Never buy a farm in place of a missing camo, lead or MOAB answer.

### Military income (allowed in Military-only games)

- **Buccaneer 0-0-3 Merchantman**: $200 at the end of each round; damage doubles while you hold at least $10,000 [v55.2] [trust: high]. Total $3,350 Medium (400 + 200 + 350 + 2,400): about 17 rounds to pay back as pure income, about 12 counting only the $2,400 tier, and the boat still fights (camo from Crow's Nest). Crosspath 0-2-3 adds lead-popping fire grapes; 2-0-3 shoots faster.
- **Buccaneer 0-0-4 Favored Trades** ($5,500): $500 per round, faster darts, towers in range sell for +4% (stacks to +12%) [v55.2] [trust: high]. Marginal payback 5,500 / 300 = about 18 rounds, so only before about R42 on Medium; on Easy (about $4,675, same income) only before about R24.
- **Sniper 0-4-0 Supply Drop** ($7,600): $1,100 per drop, 90 s cooldown, at most 3 per round and not after 180 s into a round [v53.1] [trust: high]; firing one also fires the other ready cash drops (wiki, v57; no longer in the in-game description); the Ammo Swap toggle (v57.0) must be on the cash crate. Since v57.1 the 0-4-0 bullet is sharp, so a 0-4-x sniper needs 1-x-x for lead. The only income path on land maps in Military-only play.
- **Heroes**: Benjamin is the economy hero; Rosalia discounts Aces/Helis. See `heroes.md`.

### Collecting bananas by hand

- Move the mouse over the bananas; no click needed. Source: BTD5's in-game text; no BTD6-specific source was found, but players describe hovering over clustered farms [BTD5; Steam, date not shown] [trust: medium]. Verify on the first farm: if hovering does not collect, try a click.
- Bananas vanish after 15 s (30 s with 0-1-0) [v52.2] [trust: high]. Collect during the round, not just at the end.
- Bananas fly to the pointer from 50 units away, 75 with EZ Collect (0-0-1) [bloonswiki EZ Collect, 2026-11-02] [trust: high].
- Agent tip (composed): build farms next to each other so one mouse sweep covers them all, and sweep every 10 s or so during long rounds. Prefer Marketplace (0-0-3) to avoid the clicking.
- **Auto-collect sources**:
  - The **Banana Farmer** is real. It is a Power placed between rounds that gathers bananas in its radius; the Pro version has 25% more range [version unstated] [trust: medium]. It costs 50 Monkey Money [2026-05] [trust: medium]. **This project never uses Powers or Monkey Money**, so it is off the table.
  - No Monkey Knowledge that auto-collects bananas was found. The only MK effect found raises bank capacity [trust: low].
  - Allowed in-game options: EZ Collect / Banana Salvage (pay out on expiry), Marketplace / Central Market / Wall Street (no bananas at all), Banana Salvage auto-withdrawing a full bank.

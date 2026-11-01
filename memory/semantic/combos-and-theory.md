Purpose: why towers win or lose - which damage answers which bloon property, which towers make each other stronger, when spending pays back, where to place, and how to play Military Only - so the agent can reason about new boards instead of replaying build orders.

Note: these are reference notes to check against real play. The agent's own confirmed lessons (lessons.md) outrank anything here. Tags: [version or date the source states, or "version unstated"] and [trust: high / medium / low]. High = Ninja Kiwi or stat sheets taken from game data; medium = established guides and wiki strategy pages; low = one forum post, or not cross-checked. Current game is about v57; BTD6+ builds may lag Steam, so stat-sheet numbers from v50-v55 can be stale.

Sources (retrieved 2026-11-01):
- Bloonology stat sheets (game-data stat dumps, indexed by https://github.com/hemisemidemipresent/cyberquincy/blob/master/helpers/bloonology.js): Sniper https://pastebin.com/raw/8uQuKygM (v53.1), Heli https://pastebin.com/raw/dfwcqzDT (v52.1), Mortar https://pastebin.com/raw/64s0RqaZ (v53.2), Dartling https://pastebin.com/raw/DDkmKP6n (v52.1), Ace https://pastebin.com/raw/hACdmBFa (v52.0), Sub https://pastebin.com/raw/F9i5vPX9 (v55.2), Buccaneer https://pastebin.com/raw/EuiGUBWs (v55.2), Ice https://pastebin.com/raw/3VKx3upE (v53.1), Glue https://pastebin.com/raw/cg8af3pj (v52.0), Alchemist https://pastebin.com/raw/76m7ATYF (v53.2), Village https://pastebin.com/raw/e2QHaQSD (v52.2), Silas https://pastebin.com/raw/YzUizHHx (v50.2), Striker Jones https://pastebin.com/raw/hrH8q0bd (v52.2), Rosalia https://pastebin.com/raw/CbXjwva7 (v44.1), Ezili https://pastebin.com/raw/dYu1B9bp (v45.3), Brickell https://pastebin.com/raw/amw39T29 (v45.3)
- Upgrade prices: `towers.json` in this folder (CyberQuincy costs.json, auto-fetched 2026-08-30, ~v56)
- Round cash: `rounds.json` in this folder (CyberQuincy round data, ~v52-53)
- https://www.bloonswiki.com/Strategy:Military_Only and https://www.bloonswiki.com/Military_Only (via search summaries; page is a stub, last updated for v46.3; direct fetch blocked)
- https://www.bloonswiki.com/Damage_type , https://www.bloonswiki.com/Bloon_immunity , https://www.bloonswiki.com/Glass_Bloon_(BTD6) (via search summaries; immunity details)
- https://steamcommunity.com/app/960090/discussions/0/3887226396796027847 (military tips thread, Sep-Oct 2023)
- https://www.pocketgamer.com/bloons-td-6/tier-list-best-heroes (updated 2026-11-01, v57.4; hero roles only)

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
| Cold | white, zebra; lead and frozen per one wiki page | the wiki pages disagree on lead; Ice base is told to ignore lead either way [version unstated] [trust: medium] |
| Frigid | white, zebra, purple (wiki immunity page); lead unverified | Silas ice-ball and fragments are frigid [version unstated] [trust: low] |
| Glacier / metal freeze | glacier can hit frozen bloons; "metal" variants also hit lead | Silas explosion is glacier, Frozen Burial is metal glacier freeze [v50.2] [trust: medium] |
| Shatter | lead | Silas Frozen Cascade blast [v50.2] [trust: medium] |

## 2. Bloon property -> what beats it

| Property | Cheapest reliable answers (Medium total) | Common traps |
|---|---|---|
| **Camo** (detect) | Ninja base $400; Desperado 0-1-0 $450; Dart 0-0-2 $490; Mermonkey 0-0-1 $500; Sniper 0-1-0 $600; Ace 0-2-0 $1,350; Dartling 0-1-0 $1,100; Heli 0-2-0 $2,400; Buccaneer 0-0-2 $950; Village 0-2-0 Radar $3,450 gives detection to every tower in 40r (48r with 1-0-0) [v52.2] [trust: high]. Heroes: Ezili, Sauda, Silas, Geraldo nails from L1; Quincy L5; Etienne drones L5, global camo for all towers L8 [hero sheets] [trust: high] | Sub 2-0-0 Advanced Intel only shoots what other towers can see; a camo bloon that only one tower can see is easy to leak [v55.2] [trust: high] |
| **Camo** (remove, so every tower can hit it) | Mortar 0-0-3 Signal Flare: flare 50p, 52 blast radius, removes camo, total $2,300 [v53.2] [trust: high]; Sub 3-0-0 sonar 100p removes camo, total $1,655 (water) [v55.2] [trust: high]; Ice 4-0-0 Embrittlement removes camo and regrow, total $4,700 [v53.1] [trust: high]; Ninja 0-2-0, Wizard 0-0-3 Shimmer, Engineer 0-3-0 (see `towers.md`); heroes: Ezili L9 curse removes camo/regrow/fortified, Brickell L15 mines, Corvus L5 Vision spell (15 s) [hero sheets] [trust: high] | MOAB Glue (Glue 0-0-3) does NOT remove camo; the v52.0 sheet has no camo removal on any glue tier [trust: high]. Alchemist has none either; its acid puddles cannot hit camo [v53.2] [trust: high]. Village Radar gives detection, it does not strip camo |
| **Lead** | Mortar base (explosive) $600; Sniper 1-0-0 $700; Sub 0-2-0 $1,075; Buccaneer 0-2-0 $1,450 (fire); Ace 0-1-0 pineapples $1,000; Heli 3-0-0 rotors $4,250; Dartling 0-3-0 Hydra $6,550; Alchemist 1-0-0 acid-dip gives lead popping to the tower it buffs [v53.2] [trust: high] | Sharp, shatter, energy all bounce off lead. Silas ice-wall cannot affect lead [v50.2] [trust: high] |
| **Purple** | anything sharp, explosive or normal: snipers, mortars, darts | Energy/fire/plasma towers: Wizard base, Buccaneer Hot Shot grapes, Dartling Laser Cannon line, heroes Adora, Ezili, Obyn, Gwendolin before L16 [trust: medium] |
| **Black** | sharp or normal: Sniper, Heli darts, Mortar 0-3-0 (Heavy Shells turn the shell normal) [v53.2] [trust: high] | Bomb Shooter and base Mortar, Ace pineapples. Striker Jones L5 lets explosives hurt blacks (partial; 100% at L19) [v52.2] [trust: high] |
| **White** | anything not cold | Ice base, Silas slow aura and ice-wall (until Silas L13 removes all white immunity) [v50.2] [trust: high] |
| **Zebra** | sharp or normal | both explosive and cold fail; an Ice + Bomb lane has no zebra answer |
| **Regrow** | pop fast; Village 0-1-0 pauses regrow (+$250); Ice 4-0-0, Ezili L9, Corvus haunt remove it | slow, low-damage towers let it heal back |
| **Fortified** (from R45) | doubles health: fortified ceramic 20, fortified MOAB 400. Alchemist 0-2-0 or Ezili L9 strip it | 1-damage high-pierce attacks barely dent fortified ceramics |
| **Ceramic** (10 HP shell) | damage per hit, and ceramic-damage bonuses: Sniper 3-0-0 does 70 to ceramics; Mortar 0-3-0 5 per hit; Sub 0-3-0 missile 6 [sheets v53-55] [trust: high] | pierce-heavy 1-damage towers (Heli base, Ace base, Silas fragments) |
| **MOAB-class** | single-target damage plus control: Sniper 3-0-0 (20 per shot), 2-0-3 / 2-0-4 (fast 7-9 dmg), 4-x-x Maim MOAB stuns MOABs 3 s per hit; Ace 3-0-0 blimp missiles 18 dmg; Heli 0-0-3 MOAB Shove; Buccaneer 0-4-0 MOAB Takedown hooks the strongest blimp every 45 s (not ZOMG/BAD) [sheets] [trust: high] | Ice base cannot target blimps; Silas ice-wall needs 30 pierce per blimp and freezes it only 1 s [v50.2] [trust: high]. A MOAB leak costs 616 lives, so on Medium (150 lives) one leak ends the game |

## 3. Synergies worth knowing (one line why)

- **Village 0-2-0 Radar + any lead popper**: camo and lead solved at one spot for $3,450 [v52.2] [trust: high].
- **Village 2-0-0 Jungle Drums**: every tower in radius attacks at 85% cooldown (about 18% more DPS) [v52.2] [trust: high].
- **Village 0-3-0 MIB**: every tower in radius deals normal damage, so purple/lead/black stop mattering [v52.2] [trust: high].
- **Alchemist 1-0-0+ next to a fast attacker**: acid-dip gives lead popping and +1 ceramic/MOAB damage for 10-30 shots; 3-0-0 brew adds +1 dmg, +2 pierce, 90% cooldown, +10% range [v53.2] [trust: high]. Best on high attack-rate towers (each shot gets the +1).
- **Glue + damage**: glued bloons move at 25% for 24 s or 3 layers; MOAB Glue holds MOABs at 62.5% for 9 s [v52.0] [trust: high]. Slower bloons stay longer in splash zones.
- **Ice/Silas + normal or explosive damage**: freezes clump and slow bloons, but frozen bloons ignore sharp damage. Pair freezers with normal (Sniper 1-0-0+, Mortar 0-3-0), explosive or glacier, not plain darts [trust: medium].
- **Ice 4-0-0 Embrittlement**: brittle bloons lose lead and frozen immunity and take +1 from everything for 2 s; removes camo and regrow [v53.1] [trust: high].
- **Striker Jones + Bombs/Mortars**: 90% cooldown from L4 (81% at L18), mortar blast +10% at L7, black immunity removed at L5 [v52.2] [trust: high].
- **Rosalia + Aces/Helis**: 10% off placing and upgrading aces and helis in her workshop range from L6 [v44.1] [trust: high].
- **Admiral Brickell + water towers**: +1 pierce passive (L8); Naval Tactics makes water towers normal, camo, 50% cooldown for 12 s [v45.3] [trust: high].
- **Ezili totem (L7)**: towers in 78r get 85% cooldown, +1 pierce, +20% range and camo for 60 s, costs 1 life [v45.3] [trust: high].
- **Etienne L8**: camo detection for every tower on the map [version unstated] [trust: high].
- **Several Sniper 0-4-0 Supply Drops**: using one fires every other available Supply Drop too [v53.1] [trust: high].
- **Mid-level classics** (community, [version unstated] [trust: medium]): Ninja 4-0-x + Alchemist 4-x-0; Bomb 2-3-0/2-4-0 near a Radar village; Sub 2-0-3 spam with one 0-2-0 for lead; Heli 3-2-0 -> 4-2-0 on single-lane maps.

## 4. Economy theory

- **Income per round (Medium, all pops)** from `rounds.json` [~v52-53] [trust: high]: R10 $314, R20 $186, R27 $662, R30 $337, R35 $1,150, R39 $1,759, R40 $521, R45 $2,422, R50 $3,016. Pop cash halves after R50, so R51-R59 averages about $2,000. Cumulative: after R27 $7,291; after R39 $16,985; after R50 $38,310; after R59 $54,212.
- **Cheapest move that handles the next threat**: look up the next danger round (`bloons-and-rounds.md`), list what it needs (camo, lead, ceramic damage, blimp damage), buy the cheapest option that covers it at the place bloons actually pass, then put the rest into growth (economy or the tower you will scale anyway).
- **Payback rule**: an income purchase is worth it only if rounds left > cost / extra income per round. Banana Farm base pays back in about 16 rounds (see `strategies.md`), so on Medium stop buying farms after about R44.
- **Sniper Supply Drop** (0-4-0, $7,600 for the tier): $1,100 per drop, 90 s cooldown (90 s initial), max 3 uses and none after 180 s into a round [v53.1] [trust: high]. With one drop per round that is about 7 rounds to pay back, and it still shoots. Unverified how many drops a typical Monkey Meadow round allows; record it.
- **How long must a defense buy survive?** Selling refunds 70% (`game-basics.md`), so a tower that later gets sold costs only 30% of its price. A temporary fix bought for one danger round and sold later is cheap; a tier you will keep upgrading is never wasted.
- **Leak math**: a leak costs the bloon's RBE in lives. Ceramic 104, MOAB 616. Saving money by under-building before a MOAB round is never worth it on Medium.
- **Spend before R50**: anything you will need for R60 is cheaper (relative to income) to buy by R50.

## 5. Placement theory

- **Coverage**: the value of a spot = track length inside the range circle. Inside of a bend or a spot where two passes of the track overlap beats a straight. Village range is 40, Ice zone 20, Heli 42 around the heli, Silas 55 [sheets] [trust: high].
- **Infinite-range towers** (Sniper, Mortar, Dartling, Ace flight path) go on leftover spots, never on a prime bend.
- **Mortar** shoots at a target point you set; its base shell has 18 random spread and a 20 blast radius [v53.2] [trust: high]. Aim at the densest crossing or bend early in the track; re-aim after moving defense.
- **Dartling** fires toward the cursor (until 0-0-4 BADS gives its own targeting) [towers.md] [trust: medium]. For an agent that also moves the mouse to click, that is unreliable. Avoid unless BADS.
- **Ace** flies a pattern (circle radius 80, figure-8 radius 40; 0-0-2 Centered Path is movable) [v52.0] [trust: high]. Pick the pattern that crosses the most track.
- **Heli**: 2-0-0 Pursuit chases bloons on its own; otherwise it locks to a place you set [towers.md] [trust: medium].
- **Chokepoints**: splash (Mortar, Bomb, Silas explosions) where bloons bunch. Slows and freezes (Silas aura 30r, ice) placed before the damage, so bloons arrive slow.
- **Targeting** (Tab to cycle): First = leak prevention (default). Strong = Sniper on MOAB/ceramic rounds so bullets hit the biggest threat. Last = spreads damage from the back of a dense group. Close = short-range towers at a crossing.
- **Leak catcher**: keep one global-range tower (a Sniper on First) able to hit anything near the exit.

## 6. Military Only

Mode facts: played on Medium, unlocked after beating the map on Medium Standard; only Military towers and heroes allowed [v46.3] [trust: medium]. The wiki says camo and lead are less of a threat than in Primary Only [v46.3] [trust: medium]. Ends at R60 like Medium standard [unverified]. Military towers: Sniper, Sub, Buccaneer, Ace, Heli, Mortar, Dartling (Sub and Buccaneer need water; Monkey Meadow has none).

### How each military tower covers the threats

| Tower | Camo | Lead / black / purple | Ceramic + MOAB | Agent notes |
|---|---|---|---|---|
| Sniper ($350) | 0-1-0 Night Vision, +2 dmg to camo [v53.1] [trust: high] | 1-0-0 Full Metal Jacket = normal damage (all three) [v53.1] [trust: high] | 3-0-0: 20 dmg, 70 to ceramics. 4-0-0: 30 dmg, stuns MOAB 3 s, BFB 1.5 s. 2-0-3: 7 dmg every 0.26 s (~27 DPS). 2-0-4: 9 to blimps every 0.13 s (~69 DPS) [v53.1] [trust: high] | infinite range, no aiming, one target per shot. 2-3-0 bullets bounce (3 pierce) and shrapnel turns normal [trust: high] |
| Heli ($1,500) | 0-2-0 IFR (total $2,400) | 3-0-0 Razor Rotors: 2 dmg normal, 10 pierce [v52.1] [trust: high] | 0-0-3 MOAB Shove pushes a MOAB backward; Apache 4-0-0 $20,000 | 3-2-0 solos easy, 4-2-0 medium on beginner maps (one 2023 forum post) [trust: low] |
| Mortar ($600) | 0-0-3 Signal Flare camo + removes camo for everyone | base explosive pops lead, not black; 0-3-0 Heavy Shells turns the shell normal [v53.2] [trust: high] | 0-3-0: 5 to ceramics, 3 to MOABs, 0.81 s reload [v53.2] [trust: high]; 0-0-4 Shattering Shells for blimps | cheapest splash; must be aimed |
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
| R6 | Silas $850 near the busiest bend (aura 30r slows bloons into the mortar) | 1,450 / 1,548 |
| R8 | Sniper A $350, target First | 1,800 / 1,930 |
| R13 | Mortar 0-1-0 $400, Sniper A 1-0-0 $350 (lead) | 2,550 / 3,106 |
| R18 | Sniper B $350 + 1-0-0 $350; Sniper A 1-1-0 $250 (camo) | 3,500 / 4,422 |
| R24 | Mortar 0-2-0 $500; Sniper A 2-2-0 $1,750 | 5,750 / 5,961 |
| R28 | Mortar 0-3-0 $900 (normal shell: lead, black, ceramics) | 6,650 / 7,557 |
| R33 | Sniper A 2-3-0 $2,100 (bounce); Sniper B 2-0-1 $1,750 | 10,500 / 9,652 - slip one buy to R35 if short |
| R39 | Sniper B 2-0-2 $450 then 3-0-2 $2,200; set it to Strong | 13,150 / 16,985 |
| R40-R44 | Sniper B 4-0-2 Maim MOAB $6,300 | 19,450 / 22,918 |
| R45-R48 | Sniper A 2-4-0 Supply Drop $7,600; use the drop every round it is ready | 27,050 / 30,536 |
| R49-R59 | Sniper A 2-5-0 Elite Sniper $12,000; extra Sniper 2-0-3 or Mortar 0-2-3 if money remains | 39,050 / 38,310-54,212 |
| R60 (BFB) | Maim MOAB stuns, Silas Frozen Burial (L10+) to freeze blimps 3 s, all snipers on Strong | - |

R40 check with this build: Sniper 3-0-2 does 20 per 0.78 s to a MOAB (~26 DPS) and the MOAB has 200 HP, so about 8 s of fire, plus Sniper A and the mortar for the 4 ceramics [v53.1 math] [trust: medium].

**Round 40 warning**: standard round data puts the first MOAB on R40 [~v52-53] [trust: high for Steam data]. In this account's BTD6+ build the game's own tip said the first MOAB comes the round after HUD round 41. Treat the MOAB round as unverified for BTD6+; read the in-game round preview/tip and have blimp damage ready one round early.

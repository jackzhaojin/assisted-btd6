# Military towers: Sniper, Sub, Buccaneer, Ace, Heli, Mortar, Dartling (BTD6 v57.4)

Purpose: why and when players build each military tower (Sniper, Sub, Buccaneer, Ace, Heli, Mortar, Dartling), the crosspaths they pick and why, strengths, weaknesses, ranges, buffs, ratings and recent patch changes, for game v57.4. Researched 2026-11-02 from bloonswiki (tower, stats, upgrade and update-history pages, patch notes v54.0-v57.4) plus community sources; see knowledge/2026-11-02-tower-guides-research.md. Reference notes: your own confirmed lessons outrank them. Cross-tower ratings, patch summary and threat answers are in towers-meta.md; prices per upgrade in towers.json.

Account build: the Apple Arcade account (BTD6+) shows v57.0 features (the Insta Store tab and round-100 Insta Monkey challenges), so the v56 and v57 changes below apply to it. If something does not match, the game wins; Jack can read the exact version in Settings (the agent changes nothing there).

Military is the long-range and specialist category: global or near-global attackers (Sniper, Mortar, Dartling, Ace, Heli), two water-only towers (Sub, Buccaneer), and several cheap answers to camo, lead and blimps. Most military towers either need a decision from the player (a target point, a flight path, cursor aim, an ability press, water) or need line of sight, so placement and setup matter more than for primary towers. Prices are Medium and were checked against bloonswiki tower pages (v57) and `towers.json`: every military price matched, and no military price moved in v57.x. Tags: [vX.Y] = version a source states; [trust: high|medium|low]; "synthesized" = my own reasoning from the cited facts.

| Tower | Role | Built for | Go-to builds (codes) | When it comes out | Overall verdict |
|---|---|---|---|---|---|
| Sniper Monkey | global single-target, blimp control, income | leak catching, camo/lead early, ceramics, MOAB stun, Supply Drop cash | 2-3-0, 3-0-2, 4-0-2 / 4-2-0, 2-5-0 / 0-5-2, 2-0-4 | R1-R10 base spam on some maps; core by R20-40; Maim before R40 | Flexible everywhere with line of sight; the account's proven carry with Silas. Weak to dense crowds without path 2 |
| Monkey Sub | homing early damage, decamo, ability support (water) | early lanes, Advanced Intel coverage, decamo, BAD/boss burst | 2-0-2, 2-0-3, 2-0-4, 3-0-1, 4-0-1, 2-3-0 / 0-3-1, 0-4-x | R1 on water maps (Dart + Sub start); mid-game spam | Excellent early and as support; falls off late; water only |
| Monkey Buccaneer | two-sided DPS, blimp hooks, income (water) | early crowds (Grape Shot), mid-game DPS (Destroyer), Merchantman income | 3-2-0 / 3-1-0, 1-4-0 / 2-4-0, 4-2-0 / 4-0-2, 0-2-3 / 0-0-3 | R5-R20 Grape/Hot Shot; Destroyer or Pirates mid; Flagship late | Strong value per dollar where water touches the track; the water income option |
| Monkey Ace | obstacle-ignoring flying DPS | maps with line-of-sight problems, R40 MOAB (Fighter Plane), late carry | 3-0-0 / 4-0-2, 1-3-0 / 1-4-0, 2-0-3, 2-0-4 -> 2-0-5 | Rarely early ($800, misses); mid-game Fighter/Dart Storm; late T5s | Inconsistent until high tiers; Flying Fortress/Sky Shredder are strong late. Big runway |
| Heli Pilot | mobile all-type damage, blimp stall, utility | single-lane maps, MOAB Shove stall, Chinook utility | 3-0-2 / 3-2-0, 4-0-2, 0-1-3, 0-4-x, 1-0-4 | Mid-game ($1,500 base); Razor Rotors R25-40 | Good mid-game carry or support on one-lane-per-round maps; must not be left on Follow Mouse |
| Mortar Monkey | global splash at a chosen point | bends/loops, decamo for the team, mid-late carry (Artillery, Pop and Awe) | 0-3-2 / 2-3-0, 2-4-0 -> 2-5-0, 3-0-2, 0-0-1 / 0-2-3, 2-0-5 | R1 in CHIMPS on tight-bend maps; decamo by R24-33; Artillery mid | Strong if re-aimed; Pop and Awe is a top T5 for its cost. Needs a target point |
| Dartling Gunner | infinite-range stream, aim-dependent | open maps with straights, mid-game (Hydra, BADS), bosses (M.A.D) | 0-3-0 / 1-4-0, 4-2-0, 2-0-4 -> 2-0-5, 1-5-0 | Mid-game; T5s are late (expensive) | Powerful but cursor-aimed by default; use Locked or BADS Target Independent |

**Military Only coverage at a glance** (Medium, 60 rounds [v46.3 wiki strategy page]; only military towers and heroes allowed; unlocked after a Medium Standard win on that map [game-basics.md; not on the strategy page] [trust: medium]):

| Tower | Camo (cheapest, total) | Lead / black | Ceramic | MOAB-class | Land/water | Military Only verdict |
|---|---|---|---|---|---|---|
| Sniper | 0-1-0 $600 (sees camo, +2 camo dmg) | 1-0-0 $700 normal dmg (all types) | 3-0-x (+50 ceramic) | 4-x-x stun, 2-0-4 DPS | land, needs line of sight | can carry alone with a hero (account win) |
| Sub | 3-0-0 $1,655 decamo; 2-0-0 borrows others' vision | 0-2-0 $1,075 | 0-3-x missiles | 0-3-x, 2-0-4, 0-4-0 ability | water | strong if water touches lanes |
| Buccaneer | 0-0-2 $950 | 0-2-0 $1,450 (fire grapes; darts stay sharp) | Destroyer, Pirates grapes | Pirates hook, Carrier missiles | water | wiki top pick for Military Only |
| Ace | 0-2-0 $1,350 | 0-1-0 pineapples explode (lead yes, black no) | weak until T4 | 3-0-0 missiles (not DDT) | land, any spot | support, expensive |
| Heli | 0-2-0 $2,400 | 3-0-0 $4,250 rotors normal | rotors, Apache | 0-0-3 Shove stall | land, any spot | good on single-lane maps |
| Mortar | 0-0-1 $800 sees camo (v56); 0-0-3 $2,300 decamo for all | explosive pops lead, not black/zebra until 0-3-0 | 0-3-0 +3, 4-0-x | weak until 0-4-0 | land, any spot | best military splash; team decamo |
| Dartling | 0-1-0 $1,100 | 0-3-0 $6,550 Hydra (normal) | Hydra, BADS | 3-0-0 / 4-0-0 beam, M.A.D | land, any spot | T5s too expensive before R60 (wiki); cursor issue |

---

## Sniper Monkey (Military, $350, key Z, range infinite (needs line of sight), land)

**In one line**: an infinite-range rifle that hits one target instantly; becomes camo/lead fix, ceramic one-shotter, blimp stunner, group popper or cash generator depending on path.

**Why and when people build it**:
- **Leak catcher and early fixer**: base Snipers are good on spaced bloons (R6, R8) and bad on dense clumps (R10); "spamming Snipers is better than upgrading them early", e.g. Geared runs up to 4 base Snipers [v51.2 strategy page] [trust: medium]. FMJ 1-0-0 ($700) and Night Vision 0-1-0 ($600) are the cheap lead and camo fixes; NVG handles the camo green on R24 and yellows on R33 [v51.2] [trust: medium].
- **Mid-game choice of identity** [v51.2-v57.1 wiki] [trust: medium]: x-0-2 crosspaths "are more consistent during mid-game to snipe key targets"; x-2-0 does group damage and later area stun. 2-3-0 Bouncing Bullet is a mid-game cleanup tower on maps without simultaneous lanes, useless vs a lone tough target like the R40 MOAB. 3-0-2 Deadly Precision one-shots ceramics in the 40s and early 50s (70 to ceramics) and is cheaper and stronger than 2-0-3 for MOAB and ceramic damage [v56.3] [trust: medium].
- **Blimp control**: 4-x-x Maim MOAB is "a flexible method of stunning blimps across any range" and a good support from mid-game to R150 [v55.2] [trust: medium]. Consensus crosspath is 4-2-0 (shrapnel stuns several blimps, can stun DDTs; loves Berserker Brew); 4-0-2 stalls a single blimp and is the boss-event choice [v55.2] [trust: medium]. A Steam answer (Feb 2021) and the Round 65 wiki page also favor 4-2-0 on Strong [trust: low-medium].
- **Income and late support**: 0-4-0 Supply Drop gives "weak cash generation by itself" and is mainly a stepping stone; Elite Sniper (x-5-x) is "a relatively cheap T5 for mid-game that handles bloon rushes well but struggles against blimps" [Strategy page v51.2]. The Supply Drop page (v57.0) adds that with stalled rounds (2+ drops per round) it out-earns Banana Farms, and is sub-par without stalling; the Elite Sniper page calls it "good for general gameplay ... generating solid amounts of income" [v57.1] [trust: medium]. Pair it with Maim or Cripple MOAB. Elite's global x0.75 cooldown buff speeds every other Sniper.
- **Bosses**: 2-0-4 Full Auto and 2-0-5 Elite Defender are the single-target boss builds and ignore Vortex's shield; Cripple MOAB (5-x-x) is the boss/BAD debuff (+5 damage from all sources) [v52.1-v55.2] [trust: medium].
- **Map features**: needs line of sight; elevated spots (Water Park lifeguard seat) are prized; path 2 wants to face oncoming bloons so shrapnel flies into the crowd [v51.2] [trust: medium]. It does not care where it stands, so it is the natural tower to put inside a Village or Alchemist radius (synthesized).
- **Modes**: Race events (3-0-0 instantly pops the last bloon), Least Cash boss events (4-0-x on Last to stall), CHIMPS (Elite Sniper spam strategies; Supply Drop cash disabled) [v53.0-v57.1] [trust: medium].
- **Military Only**: Sniper alone covers every bloon property: camo 0-1-0, lead/frozen/black 1-0-0 (normal), ceramics 3-0-x, MOAB stun 4-x-x, DDT with 4-2-0 or any 1-1-0+ (camo + normal). The wiki Military Only page names Maim MOAB a recommended tower (Strong targeting, Shrapnel crosspath for multi-blimp stun) [v46.3] [trust: medium]. This account won Monkey Meadow Medium (60 rounds, no lives lost) with Silas + Sniper 2-5-0 + Sniper 4-0-2, and In The Loop Easy with Brickell + Sub 2-0-x + Snipers [episodic 2026-11-01] [trust: high for this account].
- **When not**: as primary late damage ("hard to use as primary damage" late) or on maps where walls block sight; 0-4-0 Supply Drop in CHIMPS (no cash).

**Strengths**: infinite range, instant hits (no misses), cheap camo and lead, normal damage from 1-0-0, ceramic one-shots (3-0-x), blimp stun, map-wide speed buff (Elite), income outside CHIMPS.
**Weaknesses**: one target per bullet on paths 1 and 3, so dense rushes overwhelm it; line of sight; wastes damage on reds; Supply Drop cash needs clicking (hover) and does not exist in CHIMPS; Maim cannot stun BADs or bosses; stun duration is short on ZOMG/DDT (0.75 s).

**Paths at a glance**:
- Path 1 (damage): 1-0-0 Full Metal Jacket $350 (4 dmg, normal type); 2-0-0 Large Caliber $1,300 (7 dmg); 3-0-0 Deadly Precision $2,200 (20 dmg, +50 ceramic); 4-0-0 Maim MOAB $6,300 (30 dmg, stun MOAB 3 s, BFB 1.5 s, ZOMG/DDT 0.75 s); 5-0-0 Cripple MOAB $32,000 (140 dmg, stun MOAB 7 s, +5 damage taken debuff, 28-dmg explosion).
- Path 2 (groups, income): 0-1-0 Night Vision $250 (camo, +2 camo dmg); 0-2-0 Shrapnel Shot $450 (5 shrapnel per hit); 0-3-0 Bouncing Bullet $2,100 (hits 3 targets, 40 bounce range, 80 with 2-x-x); 0-4-0 Supply Drop $7,600 (ability: $1,100 cash crate or ammo crate; 5 hits per bullet); 0-5-0 Elite Sniper $12,000 (x0.4 cooldown, $3,000 cash crate, all Snipers x0.75 cooldown and Elite targeting).
- Path 3 (speed): 0-0-1 $450 and 0-0-2 $450 (each -30% cooldown); 0-0-3 Semi-Automatic $2,700 (0.26 s); 0-0-4 Full Auto Rifle $4,100 (0.13 s, +2 MOAB); 0-0-5 Elite Defender $14,900 (0.065 s, +4 MOAB, faster as bloons advance, 4x speed for 7 s on losing lives).
- Paragon: S.P.I.D.E.R. Monkey $800,000 (v57.0), irrelevant to standard play.

**Crosspaths that matter**:

| Build | Medium total | What the side path adds | When / why | Rating |
|---|---|---|---|---|
| 1-1-0 | $950 | lead + camo on one rifle | cheapest single tower covering R24 camo and R28 lead; the Military Only page's camo-lead answer [v46.3] | staple utility |
| 2-2-0 | $2,700 | 7-dmg normal bullet + normal shrapnel (3 dmg) | early-mid allrounder; leads into 2-3-0 or 4-2-0 | good (synthesized) |
| 2-3-0 | $4,800 | bounce range 80, normal shrapnel | self-sufficient cleanup; better on simultaneous-lane maps than 0-3-2 [v52.2] | wiki: preferred self-sufficient |
| 0-3-2 | $4,050 | attack speed | preferred with Berserker Brew [v52.2] | wiki: preferred with brew |
| 3-0-2 | $5,100 | faster one-shots of ceramics | ceramics in the R40s and early 50s (CHIMPS on short maps like #Ouch), the R40 MOAB; Strong targeting [v51.2-v53.0] | wiki: preferred for 3-x-x |
| 4-2-0 | $11,200 | shrapnel stuns more blimps (66% duration), DDT stun | general blimp support; best with Berserker Brew [v55.2] | wiki: generally recommended |
| 4-0-2 | $11,400 ($10,400 with Cheaper Maiming MK) | faster single-blimp stun | stalling one blimp; boss events; this account's Maim build | wiki: niche, but strong with Elite buff (synthesized) |
| 2-4-0 | $12,400 | normal bullets (lead) after v57.1 | stepping stone to 2-5-0; better ammo-crate synergy [v57.0] | stepping stone |
| 2-5-0 | $24,400 | self-sufficient lead popping, damage | standard play Elite; account's winning build | wiki: more self-sufficient |
| 0-5-2 | $23,650 | attack speed | recommended Elite crosspath, best with brew; no lead after v57.1 unless ammo crate [v57.1] | wiki: recommended |
| 2-0-4 | $9,700 | 7-dmg bullet, so 9 to blimps every 0.13 s | mid-game MOAB DPS, Vortex | wiki: tailored to MOABs |
| 0-2-4 / 0-2-5 | $8,750 / $23,650 | shrapnel cone, camo | CHIMPS sniper spam on maps where it faces oncoming bloons [v55.2] | map-dependent |
| 5-0-2 | $43,400 | debuff uptime | bosses, BAD; preferred over 5-2-0 except Phayze/freeplay [v52.1] | niche |

**Range and key numbers** (Stats page v55.1 plus v57 changes) [trust: high]:
- Targeting range infinite (display 20); footprint radius 6 (small). Targeting: First, Last, Close, Strong (+Camo prioritization with NVG; Elite option after 0-5-0).
- Base: 2 dmg sharp, 1.59 s, cannot see camo, cannot pop lead/frozen.
- 2-3-0: 7-dmg normal bullet hitting up to 3 bloons (80 bounce range), 5 shrapnel per impact (3 dmg, 2 pierce, +2 camo), 1.59 s.
- 3-0-2: 20 dmg (70 to ceramics) every 0.779 s, about 90 DPS to ceramics (synthesized).
- 4-0-2: 30 dmg (80 to ceramics) every 0.779 s; with an Elite Sniper anywhere, 0.584 s. Since 0.584 s is shorter than the 0.75 s ZOMG/DDT stun, one 4-0-2 under the Elite buff can in principle keep a single ZOMG stunned (synthesized; supported by the Maim MOAB page v55.2: 4-0-2, or 4-0-1 with enough speed buffs, keeps full stun uptime on ZOMGs in boss events).
- 2-5-0: 0.636 s; bullets hit up to 5 bloons, shrapnel pierce 5; cash crate $3,000.
- Supply Drop: 90 s cooldown (full at purchase), max 3 uses per round per Sniper, stops recharging 180 s into a round; crate lands after 1.5 s and lasts 15 s; firing one fires every other ready cash Supply Drop; upgrading to Elite resets the cooldown to 90 s [v57 wiki] [trust: high].

**Buffs it wants / buffs it gives**: Berserker Brew/Stronger Stimulant is the standard partner for 0-x-2 crosspaths, 4-2-0 and 0-2-x shrapnel builds (pierce and speed) [wiki strategy v52-v57] [trust: medium]. Jungle Drums or Berserker Brew give 5-0-2 full debuff uptime. Village MIB/Radar not needed if NVG/FMJ bought. Geraldo (Jar of Pickles, Sharpening Stone), Ezili's Sacrificial Totem and Dan's Rabble Rouser trigger or boost Elite Defender [v55.2] [trust: medium]. Silas slows and freezes; Snipers with FMJ hit frozen bloons [account + v50.2] [trust: high]. Monkey Knowledge: Ceramic Shock (ceramic hits slow, free), Cheaper Maiming (Maim -$1,000), Master Defender (Elite Defender passive 5 s cooldown), Flanking Maneuvers (+~11% speed on Last). Gives: Elite Sniper x0.75 cooldown to all Snipers; ammo crate buffs 2 nearby Snipers with Shrapnel Shot+; Cripple MOAB +5 damage from all sources; Maim stun gives every other tower time.

**Rating** (synthesized from wiki strategy text v51.2-v57.1; no current community tier list found): Early B (cheap fixes, weak to clumps) / Mid A (2-3-0, 3-0-2, Maim, Elite Sniper all cited as mid-game strong) / Late B (support: stun, buffs; not main damage) / Bosses A (2-0-4/2-0-5 Vortex, Cripple debuff, 4-0-2 stall) / CHIMPS B (spam strategies work; no income).

**Recent patch changes (v54.0 to v57.4)** [Update history page; trust: high]:
- v54.0: 0-2-5 Elite Defender shrapnel 2 -> 1 dmg, +1 ceramic (nerf to "shrapnel defender" early carry); v54.1/54.2 aligned 0-2-4 the same way.
- v56.0: Elite targeting fixed after R80.
- **v57.0**: Supply Drop rework: a toggle swaps the ability between the $1,100 cash crate and an ammo crate (+3 pierce, 2x damage, 2x lifespan, normal damage for 6 shots; both share the cooldown); Elite Sniper's ammo crate also buffs up to 2 nearby Snipers (with Shrapnel Shot+). Large Calibre renamed Large Caliber. Elite Defender leak buff cut 4x -> 2x (undocumented). S.P.I.D.E.R. Monkey Paragon added ($800,000).
- **v57.1**: x-4-x and x-5-x bullets changed Normal -> Sharp: 0-4-0, 0-5-0 and 0-5-2 no longer pop lead with the bullet unless 1-x-x or an active ammo crate; 2-4-0/2-5-0 unaffected. Ammo crate can be used more than once (bug fix). Elite Defender leak buff back to 4x. Paragon: boss bonus +15,500 -> +500, shrapnel pierce 100 -> 1.
- v57.2: ammo-crate buff ends when the Sniper is sold; pierce cap on bullets (no gameplay effect). v57.3: Paragon Single Out boss one-shot bug fixed. v57.4: none.
- Context (v53.0): Deadly Precision $2,500 -> $2,200 and +50 ceramic; Maim $6,000 -> $6,300 (total unchanged). Dev note in v57.0: v58 may move x-4-x shrapnel pierce into the ammo crate.

**Agent notes**:
- Needs no aiming; set targeting with Tab: Strong for ceramic/MOAB snipers, First for leak catchers; Elite option = First if any visible bloon is past 75% of the track; otherwise the strongest non-MOAB bloon that splits into several children (ceramic, rainbow, lead/zebra, white/black/purple; only before R81), so it shoots ceramics before MOABs; otherwise Strong [Elite Sniper page] [trust: high].
- Supply Drop/Elite: press the ability key (key 1 worked when BTD6 was frontmost, account journal), then hover the crate within 15 s (lesson L004). Check the cash/ammo toggle before firing; default not verified. Fire it every time it is ready; buy Elite right after using a drop since the upgrade resets the cooldown to 90 s.
- Small footprint (r6); place on leftover spots with line of sight, ideally inside buff radii. On path 2, face it toward oncoming bloons.
- XP to unlock: Maim 10,500, Supply Drop 11,000, Elite Sniper 35,000, Full Auto 10,000, Elite Defender 30,000, Cripple 37,500 (account Sniper XP reported very high).

---

## Monkey Sub (Military, $325, key X, range 42, water)

**In one line**: a cheap water tower with homing darts that turns into the best early lane-coverer (Advanced Intel), a decamo/ability-cooldown support (path 1), a missile and BAD-killer (path 2) or a buffable dart spammer (path 3).

**Why and when people build it**:
- **Early game on water maps**: "Dart + Sub starts work on many maps" (#Ouch, Bloody Puddles), a solo Sub start works on Flooded Valley and Erosion; early Subs build toward 2-0-2 [v57 wiki tower page] [trust: medium]. Homing darts mean placement matters less than for darts, but homing is "hard to predict" on harder maps.
- **Advanced Intel (2-x-x)** lets the Sub shoot anything inside another tower's range; with a Sniper (infinite range) that is effectively global, which is why 2-0-4 "can grant infinite range" [v52.2] [trust: medium]. Camo only if the vision-sharing tower sees camo. This is how the account covered every lane of In The Loop from a small pond [episodic 2026-11-01] [trust: high for this account]. **Doubt, 2026-12-22:** wiki summaries say it borrows only the small circle drawn around the Sniper, so the pairing may not be global; untested, see knowledge/2026-12-22-global-range-and-line-of-sight.md.
- **Decamo**: 3-0-0 Submerge and Support is "a cheap and solid de-camo tower, working best around bends"; on maps without bends a global decamo like Signal Flare is better; unsubmerge it on rounds without camo [v54.3] [trust: medium]. 4-0-1 Bloontonium Reactor is a multi-purpose early-mid tower with near-instant DDT decamo and -15% ability cooldowns for water towers [v53.2] [trust: medium].
- **Mid-game damage**: 2-0-3 Triple Guns is cost-ineffective alone but space-saving and strong with Berserker Brew; 2-0-4 Armor Piercing Darts carries mid-game with brew but falls off after R62 [v49.3-v52.2] [trust: medium]. 2-3-0 / 0-3-1 Ballistic Missile is good on clumps (40 pierce, ignores walls) but cannot hurt black/zebra [v54.3] [trust: medium].
- **BAD and boss burst**: 0-4-0 First Strike does 10,000 + 350 splash on the strongest bloon; bought during R99 in CHIMPS to one-shot a damaged R100 BAD; instakills Bloonarius/Vortex tiers [v57.2] [trust: medium]. 5-0-1 Energizer is a hero-XP/ability-cooldown support (Brickell, Psi, Churchill, Sauda) mostly for freeplay and bosses [v51.0] [trust: medium].
- **Military Only**: lead 0-2-0, camo via 3-0-0 or by borrowing a Sniper's NVG vision, MOAB via 0-3-x or 2-0-4, and the wiki's Military Only page recommends Armor Piercing Darts/Sub Commander on water-rich maps with Brickell [v46.3] [trust: medium]. A Steam thread (Sep 2023) suggests several 2-0-4 Subs plus a 2-0-5 for ceramics and MOABs on water maps, and 2-4-0 Buccaneer + 4-2-0 Sub as a pair [trust: low].
- **When not**: no water near the track; as the only late answer (Sub Commander struggles past R80 and against super ceramics, lead rounds 63/75 block it) [v51.0] [trust: medium].

**Strengths**: cheap, homing, small footprint, global reach via Intel, cheap reliable decamo, missiles ignore walls, best ability-cooldown support in the game (Reactor/Energizer), huge single hit (First Strike).
**Weaknesses**: water only; no camo or lead at base; low pierce/damage without brew; missiles cannot pop black/zebra; 3-0-0 stops attacking while submerged; late-game falloff.

**Paths at a glance**:
- Path 1: 1-0-0 Longer Range $130 (range 52); 2-0-0 Advanced Intel $500; 3-0-0 Submerge and Support $700 (decamo pulse, 100 pierce, 1.35 s; no attack while submerged); 4-0-0 Bloontonium Reactor $2,400 (submerged damage pulse 1 dmg, 50 pierce, 0.28 s, no lead; water towers in range -15% ability cooldown); 5-0-0 Energizer $28,000 (all abilities -20%, water -40%, heroes in range +50% XP).
- Path 2: 0-1-0 Barbed Darts $450 (+3 pierce); 0-2-0 Heat-tipped $300 (normal damage: lead, frozen); 0-3-0 Ballistic Missile $1,350 (+8 range, missiles 3 explosive +3 ceramic +3 MOAB, 40 pierce, 1 s); 0-4-0 First Strike Capability $13,000 (ability); 0-5-0 Pre-emptive Strike $29,000 (750-dmg missile at every blimp that enters, stronger ability and missiles).
- Path 3: 0-0-1 Twin Guns $450 (2x speed); 0-0-2 Airburst Darts $1,000 (dart splits into 3); 0-0-3 Triple Guns $1,100 (0.25 s); 0-0-4 Armor Piercing Darts $2,500 (2 dmg, +2 MOAB, +1 fortified); 0-0-5 Sub Commander $25,000 (2x damage and +4 pierce to Subs in range; Sub Admiral MK makes it global).

**Crosspaths that matter**:

| Build | Medium total | What the side path adds | When / why | Rating |
|---|---|---|---|---|
| 2-0-2 | $2,405 | Intel range + airbursts | standard early Sub; preferred over 2-2-0 except vs early leads [v48.2 user strategy] | wiki: preferred early |
| 0-2-0 / 2-2-0 | $1,075 / $1,705 | lead | the one Heat-tipped Sub in a spam group (strategies.md) | utility |
| 2-0-3 | $3,505 | Intel (and borrowed camo) | classic spam unit; alternating-lane maps [v49.3] | wiki: generally superior crosspath |
| 2-0-4 | $6,005 | infinite range via Intel | mid-game MOAB/ceramic with brew; Sub Commander armies [v52.2] | wiki: largely better |
| 3-0-1 | $2,105 | faster decamo pulse (0.945 s) | decamo vs fast camo bloons [v54.3] | wiki: greatly improves consistency |
| 4-0-1 | $4,505 | faster damage pulse (0.196 s) | cleanup + DDT decamo + cooldowns [v53.2] | wiki: optimal outside races |
| 2-3-0 / 0-3-1 | $3,055 / $2,875 | Intel reach / missile speed | 2-3-0 when Intel is needed to reach lanes, 0-3-1 when base range suffices [v54.3] | wiki: map-dependent |
| 0-4-2 / 2-4-0 | $16,875 / $16,055 | ability unaffected by crosspath | bought for the First Strike ability (wiki: during R99 in CHIMPS, for the R100 BAD) [v57.2] | niche burst |
| 0-5-2 | $45,875 | missile damage | DDT/BAD answer with Sub Commander and Brickell [v57.0] | niche CHIMPS |
| 5-0-1 | $32,505 | speed | hero leveling, freeplay, bosses [v51.0] | niche |
| 2-0-5 | $31,005 | Intel range | Sub Commander army center [v51.0] | decent T5 |

**Range and key numbers** [Stats v55.1] [trust: high]:
- Range 42; 52 with Longer Range; Ballistic Missile +8. Footprint radius 7 per the wiki (towers.json says small r6). Targeting First/Last/Close/Strong; 3-0-0 adds a Submerge toggle.
- Base dart: 1 dmg sharp, 2 pierce (+1 Naval Upgrades MK), 0.75 s, homing.
- 2-0-3: 0.251 s, each dart splits into 3 airbursts (4 with Quad Burst MK) of 1 dmg, 2 pierce.
- 2-0-4: main dart 2 dmg (+2 MOAB, +1 fortified); airbursts 1 dmg, 5 pierce, +1 MOAB.
- First Strike: 10,000 to the strongest bloon + 350 splash (80 pierce, radius 65), sees camo and pops all types; cooldown 60 s per stats (20 s initial); Pre-emptive Strike shortens it (stats 45 s, wiki prose 30 s; conflict).

**Buffs it wants / buffs it gives**: Berserker Brew/Stronger Stimulant is "a must" for Triple Guns, Airburst and AP Darts (low pierce/damage) [v49.3-v52.2] [trust: medium]. Admiral Brickell: v57.0 moved her water-tower pierce buff to level 4 and made Naval Tactics work on all water and amphibious towers [v57.0 patch notes] [trust: high]. Carrier Flagship +25% attack speed to water towers. Village Radar if Subs lack camo. MK: Naval Upgrades (+1 pierce), Breaking Ballistic, Quad Burst, Sub Admiral, Flanking Maneuvers. Gives: shared lane coverage concept (Intel), decamo pulse (3-0-0+), -15%/-40% water ability cooldowns (Reactor/Energizer), -20% global ability cooldowns and +50% hero XP (Energizer).

**Rating** (synthesized from wiki strategy text v48.2-v57.2): Early A (Dart + Sub starts) / Mid A- (2-0-3, 2-0-4, 4-0-1 with brew) / Late C (Sub Commander struggles) / Bosses B (First Strike instakills, Energizer support) / CHIMPS B (First Strike on R100 BAD). Water-only maps only.

**Recent patch changes (v54.0 to v57.4)**: v56.0: Pre-emptive Strike no longer cuts the ability cooldown by 20 s when upgraded from 0-4-0 (removes a sell/buy trick); Nautic Siege Core buffs now affect Dan D'Monke. v57.0: icon change only. No v57.x balance change. Context: v53.0 Submerge pulse 1.5 s -> 1.35 s, Reactor $2,300 -> $2,400. Brickell's v57.0 water buffs indirectly help Subs [trust: high].

**Agent notes**:
- Water only: the placement circle shows red on land. Small footprint, fits tiny ponds.
- 3-0-0 auto-switches to Submerge when bought; it stops shooting while submerged. Toggle it off on rounds with no camo, on for camo rounds (needs remembering).
- **Line of sight counts for the Sub, also after 2-0-0 Advanced Intel** (Jack, watching Bloody Puddles, 2026-12-25): the truck beside the centre-left puddle blocked it like a Sniper. Peek at the red area and choose the edge of the water that looks past the obstacle.
- Advanced Intel needs other towers' ranges over the lanes; pairing with a Sniper for global reach is in doubt (see above), so count on normal-range towers along the track, and pair with a camo-seeing tower for camo.
- First Strike: ability key; aims itself at the strongest bloon. Will not fire with no bloon on screen.
- XP: Intel 750, Submerge 2,250, Heat-tipped 600, Airburst 1,000, Triple Guns 2,750, AP Darts 10,000, Reactor 11,000, First Strike 20,000 (account Sub XP reported very high).

---

## Monkey Buccaneer (Military, $400, key C, range 60, water)

**In one line**: a two-sided water gunboat with cheap, powerful low tiers: Grape Shot crowds, Destroyer DPS, Monkey Pirates hooks, Aircraft Carrier planes, and Merchantman income.

**Why and when people build it**:
- **Where water touches the track on both sides**: it fires from both sides at once (right cannon fires if a target sits in a 90 degree cone), so it excels on maps like #Ouch and Quad where it can shoot both sides [v51.2] [trust: medium]. Good range and pierce for the price; base is a viable opener with Military Conscription [v51.2 strategy page] [trust: medium].
- **Early crowds**: Grape Shot (0-1-0) is "a potent low-tier upgrade"; Hot Shot (0-2-0) gives cheap lead popping and burn [v51.2] [trust: medium]. Cannon Ship (0-3-0) is a cost-effective early group popper, weak to ceramics and blimps [v55.2] [trust: medium].
- **Mid-game DPS**: Destroyer "with several of them being able to take down the mid-game on nearly all maps with water"; crosspath one to 3-2-0 and the rest 3-1-0 (only one Hot Shot needed); pairs with Berserker Brew and Brickell [v56.3] [trust: medium]. Aircraft Carrier (4-x-x) is a strong mid-game tower best on one-lane-per-round maps; planes chase inconsistently on simultaneous lanes [v54.0] [trust: medium].
- **Blimps**: Monkey Pirates (0-4-0) hooks a MOAB, BFB or visible DDT every 45 s; wiki Military Only page calls it "a cheap finisher that can one-hit kill the BFB on round 60 with its ability" [v46.3] [trust: medium]. Pirate Lord (x-5-x) is a solid T5 that needs Brickell and Stronger Stimulant late; 2-5-0 recommended [v57.0] [trust: medium].
- **Income**: Merchantman (0-0-3) pays $200 per round automatically; spamming Merchantmen can beat Banana Farms on water maps, and Trade Empire becomes worth it after about 16 Merchantmen [v55.2] [trust: medium]. Favored Trades is less efficient for income but gives +4% sell value per stack (max 3) [v57.4] [trust: medium]. Income does nothing in CHIMPS.
- **Late**: Carrier Flagship is "a great global damage option for the mid-late game" with an easy save-up from Aircraft Carrier; +25% attack speed to all water towers and Aces; two land platforms on deck [v55.2] [trust: medium]. CHIMPS: Destroyers + Permanent Brew past R80 is "exceptionally powerful" [v56.3] [trust: medium].
- **Military Only**: the wiki lists Destroyer, Aircraft Carrier, Carrier Flagship and Monkey Pirates among the best Military Only towers (Flagship "effectively guarantees victory"), with Brickell the best hero on water-heavy maps [v46.3] [trust: medium]. Covers lead (Hot Shot), camo (Crow's Nest), blimps (Pirates, Carrier) and income alone. Account: won Luminous Cove Medium with Brickell and five Buccaneers (Grape/Hot Shot, Cannon Ship, Crow's Nest, Pirates, one Merchantman at $220/round) [episodic 2026-11-01] [trust: high for this account].
- **When not**: no water, water far from the track (then 4-0-2/5-0-2 planes or Long Range help), heavy DDT rounds without Brickell or decamo (it pops DDTs only with Hot Shot/Flagship and needs camo).

**Strengths**: cheap strong tiers, double-sided fire, high range and pierce, hooks delete blimps without their children, income, Flagship buffs and platforms.
**Weaknesses**: water only; large footprint (r8); grapes cannot pop purple when fire; weak to DDTs; Carrier planes inconsistent on multi-lane maps; each side's shot uses a separate Alchemist charge.

**Paths at a glance**:
- Path 1: 1-0-0 Faster Shooting $275; 2-0-0 Double Shot $425; 3-0-0 Destroyer $3,350 (x5 attack speed for darts and grapes); 4-0-0 Aircraft Carrier $8,000 (up to 3 planes, anti-MOAB missiles); 5-0-0 Carrier Flagship $26,000 (stronger planes, +25% speed to water towers and Aces, 2 platforms).
- Path 2: 0-1-0 Grape Shot $550 (5 grapes, 6 with Big Bunch MK); 0-2-0 Hot Shot $500 (fire grapes, lead, burn 2 per 1.5 s); 0-3-0 Cannon Ship $900 (bombs + 8 frags); 0-4-0 Monkey Pirates $3,900 (3 bombs, +5 MOAB, MOAB Takedown 45 s); 0-5-0 Pirate Lord $29,000 (6 hooks, can take ZOMGs at 3 hooks each, 30 s, +100% pop cash from hooked blimps).
- Path 3: 0-0-1 Long Range $200 (range 71, +2 pierce); 0-0-2 Crow's Nest $350 (camo); 0-0-3 Merchantman $2,400 ($200/round, x2 damage at $10,000+ cash); 0-0-4 Favored Trades $5,500 ($500/round, sell value +4% per stack); 0-0-5 Trade Empire $23,000 ($800/round, buffs up to 20 Merchantmen).

**Crosspaths that matter**:

| Build | Medium total | What the side path adds | When / why | Rating |
|---|---|---|---|---|
| 0-2-0 | $1,450 | lead + burn | cheap early lead answer | staple |
| 3-2-0 / 3-1-0 | $5,500 / $5,000 | grapes fired at Destroyer speed; one Hot Shot for lead | mid-game Destroyer spam; grape crosspaths preferred over path 3 [v56.3] | wiki: strong, versatile |
| 1-3-0 / 0-3-1 | $2,625 / $2,550 | speed / pierce | Cannon Ship: Faster Shooting for general play, Long Range for races [v55.2] | wiki |
| 1-4-0 / 2-4-0 | $6,525 / $6,950 | speed / speed + extra grape | Monkey Pirates; R60 BFB hook; Military Only finisher. Monkey Pirates page (v55.2) and Strategy page (v51.2) prefer Faster Shooting (1-4-0) and call Double Shot unnecessary at this tier; the Military Only page (v46.3) says Double Shot; 2-4-0 is also the step to 2-5-0 | wiki: decent T4 |
| 0-4-2 | $6,800 | camo, DDT hooks without camo support | when innate camo is needed [v55.2]; strategies.md lists 0-4-2 as a community carry | situational |
| 4-2-0 | $13,500 | Hot Shot planes and ship | Carrier when base range reaches all lanes [v54.0] | wiki: superior if lanes in range |
| 4-0-2 | $13,000 | plane pierce + camo | Carrier when water is far from lanes [v54.0] | wiki: stronger otherwise |
| 5-2-0 / 5-0-2 | $39,500 / $39,000 | same logic | Flagship late carry; Brickell optimal [v55.2] | wiki: great |
| 2-5-0 | $35,950 | speed, extra grape | Pirate Lord recommended crosspath [v57.0] | wiki: recommended |
| 0-0-3 / 0-2-3 | $3,350 / $4,400 | Hot Shot grapes = lead + camo + income on one boat | income boat that still defends; skip crosspaths if pure income [v55.2] | good income |
| 0-2-4 | $9,900 | damage | income + damage; farms paragon power [v57.4] | niche |

**Range and key numbers** [Stats v55.1 plus v56 changes] [trust: high]:
- Range 60 (71 with Long Range); footprint radius 8; targeting First/Last/Close/Strong (+Camo prioritization with Crow's Nest).
- Base: darts 1 dmg, 4 pierce, 1 s, both sides.
- 3-2-0: twin darts every 0.15 s; 6 fire grapes per volley (5 base + 1 from Double Shot; 7 with Big Bunch MK) every 0.2025 s (v56.0), burn 2 per tick.
- 2-4-0: 3 bombs (3 dmg explosive, +5 MOAB, 20 explosion pierce after v56.0), grapes 4 dmg +2 ceramic, hook 45 s (40 s with Faster Takedowns MK).
- Merchantman: $200 per round ($220 with Trade Agreements MK), paid automatically at round end.
- Pirate Lord hooks: up to 6 MOAB/BFB/DDT (camo needed for DDTs) or 2 ZOMGs, 30 s.

**Buffs it wants / buffs it gives**: Admiral Brickell is "crucial" for Destroyer, Carrier and Pirate Lord strategies (Naval Tactics speed, damage, DDT popping, +1 pierce; since v57.0 the pierce buff starts at level 4) [v55.2-v57.0] [trust: medium]. Berserker Brew and Permanent Brew (Destroyer's 1 base pierce), Stronger Stimulant (Pirates/Pirate Lord), Overclock, Embrittlement. Central Market farms boost Merchantman income. MK: Naval Upgrades, Big Bunch, Faster Takedowns, Trade Agreements, Flanking Maneuvers. Gives: Flagship +25% attack speed to every water tower and Monkey Ace; deck platforms let land towers (Snipers, Dartlings) see over obstacles; Favored Trades sell bonus; income.

**Rating** (synthesized from wiki strategy text v51.2-v57.4): Early B (Grape/Hot Shot cheap and strong if water fits) / Mid A (Destroyer, Carrier, Pirates) / Late A- (Flagship, Pirate Lord with Brickell) / Bosses B (Flagship buffs and platforms, Favored Trades sellback) / CHIMPS A- (Destroyer + Permanent Brew, Pirate Lord; no income). Income on water maps: A.

**Recent patch changes (v54.0 to v57.4)** [trust: high]:
- v54.0: Aircraft Carrier planes wander less (flyover 90 -> 75, faster turning) but forward darts slower (0.18 -> 0.21 s); Flagship $24,500 -> $26,000 and its speed buff 0.85x -> 0.8x (+18% -> +25%); Monkey Pirates grapes 5 -> 4 dmg; Pirate Lord grape ceramic +8 -> +4 and cooldown 0.65 -> 0.845 s.
- v55.0: Merchantman and up deal x2 damage while you hold $10,000+; Favored Trades/Trade Empire x3 at $50,000+.
- v56.0: Grape Shot cooldown 1.3 -> 1.35 s (Destroyer grapes 0.195 -> 0.2025 s); Cannon Ship explosion pierce 28 -> 20; Pirate Lord $27,000 -> $29,000 and no ability-cooldown cut on upgrade.
- v57.x: no Buccaneer change; Brickell v57.0 buffs help.

**Agent notes**:
- Water only; large footprint (r8). Choose a water spot with track on both sides, close enough that grapes land.
- MOAB Takedown (Pirates) and Carrier/Flagship need ability or no input respectively: press the hook ability when a MOAB/BFB is on screen (it picks the strongest valid blimp). The account wasted abilities in the Luminous Cove win (journal).
- Merchantman cash is automatic (no clicking). Keep in mind its damage doubles while you bank $10,000+.
- XP: Grape 200, Hot Shot 650, Crow's Nest 600, Cannon Ship 2,700, Destroyer 3,000, Merchantman 3,100, Favored Trades 10,000, Aircraft Carrier 12,500, Monkey Pirates 13,000 (account Buccaneer XP reported very high).

---

## Monkey Ace (Military, $800, key V, range 22 around the plane (flies a circle of radius 80 around its runway), land)

**In one line**: a plane that flies a fixed pattern over everything, dropping darts, pineapples, bombs or missiles; inconsistent and pricey early, a strong obstacle-ignoring carry at tier 5.

**Why and when people build it**:
- **Maps with line-of-sight problems**: Aces ignore obstacles, so they work on all maps; Dart Storm is effective on obstacle maps like Ravine "where other towers fall off" [v51.0-v53.2] [trust: medium].
- **R40 MOAB on cluttered maps**: Fighter Plane (3-0-0) is "a decent long-range method for popping early MOABs for cheap", used to beat the R40 MOAB on maps with obstacles or as a step to Dart Storm; crosspath generally not needed [v53.2] [trust: medium]. Its missiles cannot damage black, so not DDTs.
- **The big problem**: "very high potential damage, but usually wastes most of its shots away from Bloons"; Ace micro (cycling flight paths) helps but is ignored in casual play; Wingmonkey MK is the casual alternative [v51.0] [trust: medium]. Neva-Miss (0-0-3) is "not cost-efficient ... simply adds homing" without brew [v49.3] [trust: medium].
- **Late carry**: Sky Shredder (5-x-x) is "a highly versatile global range tower suitable for all players"; Flying Fortress (0-0-5) "is always a strong late-game option and does a lot of Boss damage" [v51.0-v52.2] [trust: medium]. Spectre (0-0-4) is an effective but very expensive mid-game carry; Rosalia + Spectre -> Flying Fortress is a CHIMPS line (the v55.0 nerf may have weakened it, wiki flags) [v55.2] [trust: medium].
- **Races and Ground Zero**: Bomber Ace line is for races and CT Time Attack; Ground Zero's ability wipes the screen (700 dmg, 2,000 pierce, 35 s); Tsar Bomba (3,000 dmg, 8 s stun) for BFB/ZOMG/fortified DDT waves [v50.2-v53.0] [trust: medium].
- **Military Only**: covers camo (0-2-0), lead partly (pineapples/bombs explosive: no black/zebra), MOABs (3-0-0 missiles, not DDT); wiki suggests Benjamin to save for Ace T5s in Military Only [v46.3] [trust: medium]. Rosalia (level 6) cuts Ace and Heli prices 10% in her workshop range [heroes.md, v44.1] [trust: high]. In this account's style (one or two deep towers), an Ace is a support, not the carry (synthesized).
- **When not**: as an early tower (shots miss, $800 base); on tight budgets in the mid-game (Spectre $23,400 tier); when you will not manage flight paths.

**Strengths**: ignores walls and terrain, covers wide areas, strong MOAB missiles (path 1), screen-wide ability (path 2), homing and huge late DPS (path 3), placeable far from the track.
**Weaknesses**: misses a lot without homing; big runway; expensive key tiers; explosive attacks miss black/zebra; early tiers poor value; flight timing for bomber runs.

**Paths at a glance**:
- Path 1: 1-0-0 Rapid Fire $450; 2-0-0 Lots More Darts $550 (12 darts); 3-0-0 Fighter Plane $1,000 (MOAB-only missiles 18 dmg, 3 s); 4-0-0 Operation: Dart Storm $3,300 (16 darts, 2x speed, missiles 24 dmg); 5-0-0 Sky Shredder $42,500 (32 darts, 3 dmg normal, missiles 150).
- Path 2: 0-1-0 Exploding Pineapple $200 (1 dmg explosion, 20 pierce, radius 35 since v54.0); 0-2-0 Spy Plane $350 (camo, 2x camo damage); 0-3-0 Bomber Ace $900 (4-bomb runs over the track, 3 dmg); 0-4-0 Ground Zero $16,000 (ability 700 dmg screen-wide; bombs 15 dmg); 0-5-0 Tsar Bomba $26,000 (ability 3,000 dmg + 8 s stun).
- Path 3: 0-0-1 Sharper Darts $500 (8 pierce); 0-0-2 Centered Path $550 (circle radius 90 around a point you choose); 0-0-3 Neva-Miss Targeting $2,550 (homing darts); 0-0-4 Spectre $23,400 (0.06 s homing darts/bombs, always First); 0-0-5 Flying Fortress $90,000 (3 streams First/Last/Close, all normal damage).

**Crosspaths that matter**:

| Build | Medium total | What the side path adds | When / why | Rating |
|---|---|---|---|---|
| 0-2-0 | $1,350 | camo | cheapest Ace camo | utility |
| 3-0-0 | $2,800 | (none needed) | R40 MOAB on obstacle maps [v53.2] | wiki: decent, cheap |
| 3-2-0 | $3,350 | camo + pineapples | Military Only support (combos-and-theory.md) | synthesized: OK |
| 4-0-2 | $7,150 | pierce, movable path | Dart Storm; Sharper Darts preferred, Centered Path optional [v53.2] | wiki: preferred |
| 5-0-2 / 5-2-0 | $49,650 / $49,150 | pierce + mobility / camo + 2x camo dmg (DDTs) | Sky Shredder [v52.2] | wiki: both good |
| 1-3-0 / 1-4-0 | $2,700 / $18,700 | bombing-run speed | Bomber / Ground Zero; ability unaffected by crosspath [v50.2-v52.2] | races |
| 1-5-0 | $44,700 | run speed | Tsar Bomba [v53.0] | CHIMPS/races niche |
| 2-0-3 | $5,400 | more darts per second | Neva-Miss; needs brew to be worth it [v49.3] | wiki: poor value alone |
| 2-0-4 / 2-0-5 | $28,800 / $118,800 | higher DPS | Spectre / Flying Fortress; top crosspath except vs Phayze [v49.3-v55.2] | wiki: strong late |

**Range and key numbers** [Stats v55.1; mechanics pages] [trust: high]:
- Attack radius 22 around the plane (display range); default Circle path radius 80 around the runway; Figure Infinite and Figure Eight are the other default patterns; Centered Path radius 90 around a chosen point. Footprint 28 x 18 (rectangular runway, one of the largest).
- Base: 8 darts in 360 degrees, 1 dmg, 5 pierce, 1.68 s.
- 3-0-0: 12 darts every 1.26 s + 2 missiles (18 dmg, 4 pierce) every 3 s, MOAB-only, Strong.
- 4-0-x: 16 darts every 0.63 s, missiles 24 dmg every 1.5 s.
- 0-4-0 ability: 700 dmg, 2,000 pierce, whole screen, 35 s cooldown (about 11.7 s initial), hits all types.
- 0-0-4: alternating homing darts (6 dmg, 4 pierce) and bombs (3 dmg +4 ceramic, 20 pierce) every 0.06 s.

**Buffs it wants / buffs it gives**: Berserker Brew suits many-projectile tiers (Dart Storm, Sky Shredder, Neva-Miss) but less so Spectre's very fast stream [v53.2-v55.2] [trust: medium]. Carrier Flagship +25% attack speed to Aces. Rosalia (10% discount, extra damage and knockback). Geraldo Rejuv Potion and Churchill pair with Tsar Bomba. Adora or Bloon Solver clean up Sky Shredder leaks. MK: Airforce Upgrades (+1 pierce at tier 3+), Accelerated Aerodarts, Targeted Pineapples, Gun Coolant (+10% speed), Aeronautic Subsidy (T5 -10%), Wingmonkey. Gives: nothing to other towers.

**Rating** (synthesized from wiki strategy text v49.3-v55.2): Early D / Mid B- (Fighter Plane, Dart Storm on obstacle maps; Spectre pricey) / Late A (Sky Shredder, Flying Fortress) / Bosses A (Flying Fortress) / CHIMPS B (Rosalia line, Tsar ability).

**Recent patch changes (v54.0 to v57.4)** [trust: high]: v54.0: pineapple radius 25 -> 35. v55.0: Spectre darts 8 -> 6 dmg and bomb ceramic bonus +5 -> +4; Flying Fortress $85,000 -> $90,000 and darts 8 -> 6 (save-up to FF made harder). v56.0 to v57.4: no Ace tower change found (v57.0 patch notes: MK Accelerated Aerodarts now also affects Goliath Doomship frontal darts).

**Agent notes**:
- Needs a big flat land spot for the runway (28 x 18); the plane itself flies anywhere, so the runway can sit off the track.
- No target point needed at base, but the pattern decides damage: pick the flight pattern (Tab cycles Circle / Figure Infinite / Figure Eight) that crosses the most track; with 0-0-2 set the Centered Path point on the busiest section. Buying Centered Path switches the Ace to it with the point at the map center [Ace page]; moving the point needs a click on the map after choosing it (unverified flow).
- Ground Zero/Tsar Bomba: ability key; save it for dense waves or blimps.
- Cursor does not matter. Screenshots will show the plane moving; do not read its position as placement.
- XP: Spy Plane 600, Fighter Plane 2,700, Bomber Ace 2,500, Neva-Miss 3,000, Dart Storm 8,000, Ground Zero 15,000, Spectre 19,000, Tsar Bomba 30,000, Sky Shredder 35,000, Flying Fortress 45,000.

---

## Heli Pilot (Military, $1,500, key B, range 42 around the moving heli, land)

**In one line**: an expensive helicopter you move around the map; Razor Rotors make it an all-type popper, MOAB Shove stalls blimps, Chinook adds utility.

**Why and when people build it**:
- **Single-lane-per-round maps**: "especially excelling on one-lane-per-round map formats"; on split lanes it handles one region at a time; slow flight means position it ahead of bloons rather than chasing [v56.0] [trust: medium].
- **Razor Rotors (3-0-0)** "partially carries early midgame on a variety of non-simultaneous lane maps", pops all visible types, struggles vs dense groups and simultaneous lanes. 3-0-2 has better DPS; 3-2-0 adds innate camo [v56.0] [trust: medium]. v56.0 cut Razor Rotors to $1,450, making 3-0-0 $4,250 total.
- **The "3-2-0 then 4-2-0 solos single-lane maps" claim** (Steam 2023, strategies.md, combos-and-theory.md) is partly supported: wiki says Razor Rotors carries early-mid on non-simultaneous maps, Apache "takes down most mid-game rounds with ease on maps with one active entrance per round", but Apache is "an expensive but only decent T4", struggles vs fortified MOABs on short maps and R76, and 4-0-2 is preferred over 4-2-0 for DPS (4-2-0 only when camo is needed on the heli itself) [v56.0-v56.3] [trust: medium]. On Medium (60 rounds) 4-2-0 costs $25,150, a big share of the R60 economy (synthesized).
- **Blimp stall**: MOAB Shove (0-0-3) is "the cheapest but virtually guaranteed way to deal with the outer layer of a single MOAB, such as the round 40 MOAB"; 0-1-3 "can essentially stop a single BFB"; since v57.0 it no longer moves ZOMGs (0-0-4 still does) [v57.4] [trust: medium]. In many cases it substitutes for a mid-game carry so others can save for T5s.
- **Utility**: Downdraft (0-3-0) blows back non-blimps (not lead or MOABs); Support Chinook (0-4-0) is "one of the best" support towers: reposition towers, drop cash and lives crates; Special Poperations adds a Marine [v51.2-v55.2] [trust: medium]. Comanche Defense (0-0-4) is a burst/carry tower when timed well [v57.0] [trust: medium].
- **Military Only**: 3-2-0 covers camo, lead, black and frozen on one tower; 0-1-3/0-2-3 handles R40 MOAB and R60 BFB stall; camo also at 0-2-0. Rosalia discounts it (wiki Military Only page) [v46.3] [trust: medium]. Community anecdotes call a top-path Heli a carry "through most maps" with Village + Alchemist (Steam 2022) [trust: low].
- **When not**: simultaneous multi-lane maps; tight early budgets ($1,500 base); if nobody will set its movement (it follows the mouse by default).

**Strengths**: ignores obstacles, moves anywhere, all-type damage from 3-0-0, cheap blimp stall, abilities with cash/lives, Pursuit makes it self-driving.
**Weaknesses**: $1,500 base; huge 27 x 27 pad; base darts sharp (no lead/frozen); slow flight; poor on simultaneous lanes; Apache Prime outclassed by other T5s in normal play [v57.0] [trust: medium].

**Paths at a glance**:
- Path 1: 1-0-0 Quad Darts $800; 2-0-0 Pursuit $500 (auto-follows the first bloon); 3-0-0 Razor Rotors $1,450 (normal aura, 2 dmg, 10 pierce, 0.45 s, radius 35); 4-0-0 Apache Dartship $20,000 (machine gun, 4 homing rockets with range 84, rotors 4 dmg); 5-0-0 Apache Prime $45,000 (lasers/plasma; rockets +15 MOAB).
- Path 2: 0-1-0 Bigger Jets $300 (+30 speed, stronger shove); 0-2-0 IFR $600 (camo); 0-3-0 Downdraft $3,500 (blowback 32-150 units); 0-4-0 Support Chinook $9,500 (Reposition, Supply Crate abilities); 0-5-0 Special Poperations $30,000 (Monkey Marine ability; with Door Gunner MK carries a tower that keeps attacking).
- Path 3: 0-0-1 Faster Darts $250 (range 54.6); 0-0-2 Faster Firing $350 (-20% cooldown); 0-0-3 MOAB Shove $3,400 (pushes MOAB/BFB/DDT, not ZOMG; homing missile 2 dmg +5 MOAB, infinite range); 0-0-4 Comanche Defense $8,500 (mini Comanches when bloons get far; shove affects ZOMGs); 0-0-5 Comanche Commander $35,000 (3 permanent Comanches).

**Crosspaths that matter**:

| Build | Medium total | What the side path adds | When / why | Rating |
|---|---|---|---|---|
| 2-0-0 | $2,800 | (Pursuit itself) | self-driving early heli; required step to 3-x-x anyway | utility |
| 3-0-2 | $4,850 | range 54.6 + 25% speed | better Razor Rotors DPS [v56.0] | wiki: better DPS |
| 3-2-0 | $5,150 | camo, flight speed | self-sufficient all-type popper; distant alternating maps like Chutes [v56.0] | wiki: camo option |
| 4-0-2 | $24,850 | DPS | Apache [v56.3] | wiki: preferred |
| 4-2-0 | $25,150 | camo, speed | only if camo must be on the heli [v56.3] | wiki: worse DPS |
| 5-0-2 | $69,850 | DPS | Apache Prime; Rosalia discount in CHIMPS [v57.0] | outclassed in normal play |
| 0-1-3 | $5,800 | stronger shove | single MOAB/BFB stall; R40 MOAB [v57.4] | wiki: preferred |
| 0-2-3 | $6,400 | camo (shove DDTs) | DDT stall; outclassed by Bloon Sabotage [v57.4] | niche |
| 0-3-0 / 0-3-2 | $5,900 / $6,500 | more blowback | ceramic stall; CHIMPS [v51.2] | support |
| 0-4-0 / 0-4-2 | $15,400 / $16,000 | blowback | utility: reposition, crates [v55.2] | wiki: "one of the best" support |
| 1-0-4 / 2-0-4 | $14,800 / $15,300 | Comanche DPS / auto movement | Comanche Defense [v57.0] | decent |
| 1-0-5 | $49,800 | dart DPS | Comanche Commander, smooth save-up [v52.2] | decent T5 |

**Range and key numbers** [Stats v55.1; Heli page] [trust: high]:
- Targeting range 42 around the heli (display 22); 54.6 with Faster Darts; Apache rockets 84; MOAB Shove missile infinite. Pad footprint 27 x 27. Base flight speed 40 units/s (+30 with Bigger Jets).
- Base: 2 darts, 1 dmg, 3 pierce, 0.57 s, sharp, always target First.
- 3-0-0: 4 darts + rotor aura 2 dmg normal, 10 pierce (+1 Airforce MK), every 0.45 s (0.3 s with Rapid Razors MK), radius 35.
- 4-0-0: + machine gun 1 dmg, 7 pierce, 0.05 s (no lead); rockets 4 x 2 dmg, 40 pierce, 1 s (no black); rotors 4 dmg, 20 pierce.
- 0-0-3: shove (1 pierce, MOAB/BFB/DDT), missile 2 dmg +2 ceramic +5 MOAB, 10 pierce, every 3 s.

**Buffs it wants / buffs it gives**: Village + Alchemist with top path (Steam 2022, low); Rosalia 10% discount on placing and upgrading [v44.1] [trust: high]; Geraldo and Gwendolin buff Comanche Defense [v57.0] [trust: medium]; Glue Storm and blimp debuffs help Comanche Commander. MK: Airforce Upgrades (+1 pierce tier 3+), Rapid Razors, Charged Chinooks (+25% crate cash/lives), Door Gunner. Gives: Chinook moves towers and drops cash/lives; Downdraft and Shove buy time for every other tower; Door Gunner can carry a Favored Trades (sell bonus anywhere) [v57.4] [trust: medium].

**Rating** (synthesized from wiki strategy text v51.2-v57.4): Early C (expensive) / Mid B+ on single-lane maps, C on simultaneous lanes (Razor Rotors, Shove) / Late B- (Comanche Commander decent, Apache Prime outclassed) / Bosses B (Chinook/Spec Ops in Least Cash/Tiers; Shove stall) / CHIMPS B (Shove and Downdraft stalls, Rosalia Apache line).

**Recent patch changes (v54.0 to v57.4)** [trust: high]:
- v54.0: Downdraft cooldown 0.2 -> 0.18 s; Chinook/Spec Ops supply crates now fire from all such helis at once; Monkey Marine can be redeployed; MOAB Shove/Comanche missile MOAB bonus +2 -> +5.
- v56.0: Razor Rotors $1,850 -> $1,450, Apache $19,600 -> $20,000 (4-0-0 total unchanged); Spec Ops reposition cooldown trick removed.
- **v57.0**: MOAB Shove (0-0-3) no longer affects ZOMGs (undocumented; 0-0-4 still does). Erosion crash with Helis fixed.
- **v57.2**: Comanche Defense bug that could stop other towers targeting bloons fixed. v57.3/57.4: none.

**Agent notes**:
- **Default movement is Follow Mouse on PC**: the heli flies to the cursor [Targeting priority page v53.2] [trust: high]. An agent that moves the mouse to click panels will drag the heli around. Right after placing, switch to Lock in Place (defaults to map center; set the point) or Patrol Points, and after 2-0-0 to Pursuit (no micro). Re-check after every upgrade.
- Pad is 27 x 27: place it on open land away from prime track spots; the heli itself flies anywhere and ignores walls.
- Abilities: Chinook Supply Crate (cash and lives crates; collection method unverified, probably hover like Supply Drop), Reposition (click tower then target spot), Marine (Spec Ops).
- XP: Pursuit 650, IFR 650, MOAB Shove 2,500, Razor Rotors 2,700, Downdraft 3,300, Comanche Defense 12,500, Chinook 15,000, Apache 20,000.

---

## Mortar Monkey (Military, $600, key N, range infinite (fires at a set target point), land)

**In one line**: global artillery that drops explosive shells around a point you choose; strong splash, team decamo, and some of the best mid-late tiers in the game, at the cost of aiming.

**Why and when people build it**:
- **Splash on loops and bends**: "flexible at dealing grouped damage on a focused area anywhere on screen, but require micromanagement"; aim ahead of bloons, preferably around bends; can be an early CHIMPS carry on tight-bend maps like Dark Path and Glacial Trail; most power is in tier 3+ [v57 wiki tower page] [trust: medium]. Shell Shock 3-0-2 excels on maps with solid loops (Moon Landing, Dark Path) and can pop a whole rainbow in one shot [v55.2] [trust: medium].
- **Heavy Shells (0-3-x)** turns the shell normal (pops black, zebra, DDT if visible) and adds ceramic/lead/MOAB/stunned bonuses; "target it on top of the best loop"; mainly a step to Artillery Battery [v56.3] [trust: medium].
- **Team decamo**: Signal Flare (0-0-3) is "a cheap and fairly reliable de-camo option", best on one-lane-per-round maps targeted on a bend near the entrance; 0-2-3 preferred for consistency [v53.2] [trust: medium]. It strips camo for every tower, which is ideal when the main damage dealers lack camo detection (synthesized). Since v56.0, 0-0-1 Increased Accuracy lets the Mortar itself hit camo ($800 total).
- **Mid-late carry**: Artillery Battery (2-4-0) is "a solid mid-game tower ... retains power into the late game" [v53.2] [trust: medium]. Pop and Awe (2-5-0) "is among the strongest Tier 5 upgrades for its cost ... one of the top options for CHIMPS, provided it can be micromanaged" [v57.4] [trust: medium]. Blooncineration (2-0-5) trivializes R81-100 blimps [v54.0] [trust: medium]. The Biggest One (5-0-x) is a global group popper and blimp stunner [v53.2] [trust: medium].
- **Hero**: Striker Jones is "the only viable hero" for The Biggest One and the best for Pop and Awe, Artillery and Blooncineration: faster attacks, black popping, stun bonus via Concussive Shell [v53.2-v57.4] [trust: medium].
- **Military Only**: lead native (explosive), black/zebra/DDT from 0-3-0, camo from 0-0-1 (own) or 0-0-3 (whole team), ceramics via 0-3-0/3-0-2; blimps are weak until 0-4-0. The best military splash and the cheapest global decamo; pair with Snipers for blimps (combos-and-theory.md build 3) [synthesized] [trust: medium].
- **When not**: if nobody will re-aim it; on maps with spread-out simultaneous lanes (one aim point); base and path-1 shells cannot pop black/zebra (path 1 needs Striker).

**Strengths**: global, ignores walls, cheapest real splash in military, native lead popping, team decamo, stuns, strong T4/T5s for the price, Pop and Awe screen-wide stun ability.
**Weaknesses**: needs a target point and re-aiming; random spread (18 units base); explosive base misses black/zebra; XL footprint (r11); weak single-target before 0-4-0; one aim point covers one area.

**Paths at a glance**:
- Path 1: 1-0-0 Bigger Blast $300 (radius 20 -> 28, +20 pierce); 2-0-0 Bloon Buster $500 (3 dmg); 3-0-0 Shell Shock $825 (radius 38, 0.5 s stun except black/zebra, 57-radius shockwave); 4-0-0 The Big One $7,000 (10 dmg, radius 58, normal shockwave); 5-0-0 The Biggest One $36,000 (25 dmg +30 ceramic/MOAB, radius 74, brief blimp stun).
- Path 2: 0-1-0 Faster Reload $400 (1.5 s); 0-2-0 Rapid Reload $500 (1.08 s); 0-3-0 Heavy Shells $900 (0.81 s, normal damage, bonuses); 0-4-0 Artillery Battery $6,500 (0.27 s; Bombardment ability 4x speed for 8 s, 60 s cooldown); 0-5-0 Pop and Awe $38,000 (permanent 4x; ability stuns everything but BADs/bosses and deals 20/s for 8 s).
- Path 3: 0-0-1 Increased Accuracy $200 (spread 18 -> 8, camo detection since v56.0); 0-0-2 Burny Stuff $400 (fire burn); 0-0-3 Signal Flare $1,100 (decamo blast radius 52, 50 pierce, includes DDTs); 0-0-4 Shattering Shells $9,500 (strips camo/regrow, fortified up to BFB; blimp burn); 0-0-5 Blooncineration $40,000 (walls of fire, 100/tick blimp burn).

**Crosspaths that matter**:

| Build | Medium total | What the side path adds | When / why | Rating |
|---|---|---|---|---|
| 0-0-1 | $800 | accuracy + camo detection (v56.0) | cheapest Mortar that hits camo | new utility |
| 0-2-3 | $3,200 | reload speed | Signal Flare consistency, camo pinks [v53.2] | wiki: generally preferred |
| 0-1-3 | $2,700 | some speed | enough to decamo DDTs on a consistent bend [v53.2] | wiki: often enough |
| 0-3-2 | $3,000 | burn + camo | Heavy Shells for damage with innate camo [v56.3] | wiki: preferred for damage |
| 2-3-0 | $3,200 | pierce + damage | when another Mortar supplies burn; races [v56.3] | wiki: alternative |
| 3-0-2 | $2,825 | burn | Shell Shock default; pops a rainbow per shot [v55.2] | wiki: preferred |
| 4-0-2 / 4-2-0 | $9,825 / $10,125 | burn 12 / stuns + speed | Big One: 4-0-2 raw damage, 4-2-0 short or multi-lane maps [v56.3] | wiki: map-dependent |
| 2-4-0 | $9,700 | pierce, radius, damage | Artillery Battery, "optimal in almost all cases" [v53.2] | wiki: optimal |
| 2-5-0 | $47,700 | same | Pop and Awe [v57.4] | wiki: top CHIMPS T5 |
| 0-0-4 / 0-1-4 | $11,800 / $12,200 | speed for multi-lane | defortify blimps (R98) [v55.2] | niche late |
| 2-0-5 / 0-2-5 | $52,600 / $52,700 | burn dmg + wall pierce / consistency | Blooncineration; 0-2-5 on short maps [v54.0] | wiki: strong |
| 5-0-2 / 5-2-0 | $45,825 / $46,125 | burn / stun reliability | Biggest One: 5-0-2 long maps, 5-2-0 short [v53.2] | wiki |


**Range and key numbers** [Stats v55.1; tower page] [trust: high]:
- Global targeting at the set point; base spread 18 (8 with 0-0-1); footprint radius 11 (XL). Display range 30 is irrelevant.
- Base: 2 dmg explosive, 25 pierce, blast radius 20, 2 s.
- 0-3-0: every 0.81 s, normal type; +1 vs lead/DDT, +3 ceramic, +1 MOAB, +1 fortified, +2 vs stunned.
- 2-4-0: every 0.27 s (0.0675 s during Bombardment, 8 s, 60 s cooldown).
- 3-0-2: radius 38 + 0.5 s stun (19 radius, not black/zebra) + burn 2 per 0.625 s.
- 0-0-3: decamo blast radius 52, 50 pierce (72.8 radius, 90 pierce with 1-0-3).

**Buffs it wants / buffs it gives**: Striker Jones above all (L4 90% cooldown, L5 black popping, L7 blast +10%, Concussive Shell stun bonus) [heroes.md v52.2; wiki v53.2-v57.4] [trust: high/medium]. Overclock for The Biggest One; Berserker Brew for Blooncineration walls; blimp stunners (Relentless Glue, Maim MOAB) feed Heavy Shells/Pop and Awe stunned bonus (synthesized from wiki: "towers that stun blimps ... Pop and Awe can take advantage of its bonus damage to stunned Bloons" [v57.4]). MOAB Eliminator for BADs. MK: Extra Burny Stuff, Paint Stripper (defortify DDTs), Budget Battery (Artillery -$600). Gives: Signal Flare/Shattering decamo for all towers; stuns; Pop and Awe gives every Artillery Battery +1 BAD/boss damage.

**Rating** (synthesized from wiki strategy text v53.2-v57.4): Early B (good on tight bends, needs aim) / Mid A (Artillery, Signal Flare) / Late A (Pop and Awe, Blooncineration) / Bosses B / CHIMPS A (Pop and Awe with micro).

**Recent patch changes (v54.0 to v57.4)** [trust: high]: v55.2: Shattering Shells/Blooncineration decamo blast also strips Regrow (for Lych). **v56.0: Increased Accuracy (0-0-1) and Burny Stuff (0-0-2) gain camo detection**, so a $800 Mortar hits camo. v57.0 to v57.4: no Mortar change found.

**Agent notes**:
- Needs a target point: select the Mortar, use its Set Target control, click the spot (the wiki lists Set Target as its only targeting option) [v53.2] [trust: high]. Whether placement immediately prompts for a target in current versions is unverified; check the reticle after placing.
- Aim at the densest bend or crossing early in the track; re-aim when the defense or the threat moves. With Signal Flare aim near the entrance so bloons lose camo before reaching other towers.
- XL footprint (r11): place it on leftover land; it reaches everywhere.
- Striker's Target Focus ability turns Mortars into Follow Mouse while active (cursor issue for an agent).
- XP: Increased Accuracy 140, Burny Stuff 650, Signal Flare 2,200, Heavy Shells 2,300, Shell Shock 2,500, Shattering 12,000, Artillery 12,500, Big One 15,000, Pop and Awe 32,000.

---

## Dartling Gunner (Military, $850, key M, range infinite (aimed), land)

**In one line**: a fast, infinite-range gun that fires toward the cursor (or a locked point); becomes a laser beam, a rocket pod launcher, or a self-targeting buckshot turret.

**Why and when people build it**:
- **Open maps and straights**: "infinite range, controllable shots, and fast firing makes it excel at carrying on open maps such as Muddy Puddles"; lower tiers bridge early to mid-game [v55.2] [trust: medium]. Plasma Accelerator is "strongest on maps with straight lines or where the beam can pass multiple parts of the track ... often better placed near the edge of maps" [v53.0] [trust: medium].
- **Hydra Rocket Pods (0-3-0)** "excels at breaking crowds ... lack of damage type weaknesses", handles early MOABs and ceramic children, extremely buffable; no crosspath needed (1-3-0 for accurate micro) [v52.2] [trust: medium]. Rocket Storm (1-4-0) is a mid-game carry when micromanaged [v52.2] [trust: medium].
- **BADS (0-0-4)** is "a mid-game carry with good damage, knockback, range, and receptiveness to buffs" and a step to Bloon Exclusion Zone, a late carry that can handle the BAD; 2-0-4 is the better step [v55.2] [trust: medium]. Buckshot (0-0-3) alone is unreliable [v55.2] [trust: medium].
- **Bosses**: M.A.D is "a staple against Boss Bloons" and one of the most cost-efficient for T2-T3 bosses; too expensive and weak to super ceramics for normal games [v52.2] [trust: medium].
- **Military Only**: the wiki says to avoid Dartling T5s in Military Only because they "may not be affordable before Round 60"; use Monkey Pirates or First Strike instead [v46.3] [trust: medium]. Lower tiers still cover camo (0-1-0), lead/all types (0-3-0 Hydra), MOAB damage (3-0-0 laser +2 MOAB, 4-0-0 +10).
- **Account experience**: Benjamin + four Hydra/Rocket Storm Dartlings won Monkey Meadow Medium by "parking the mouse on the exit lane so every Dartling aimed at it"; in the Ezili game, Dartlings cost lives through cursor aiming and were dropped [episodic 2026-11-01] [trust: high for this account].
- **When not**: when the cursor must move elsewhere often (Normal targeting); purple rounds on the laser line (3-0-0 energy cannot pop purple; 4-0-0 plasma pops lead but not purple); tight budgets (Hydra line totals $6,550 for 0-3-0).

**Strengths**: infinite range, very fast fire, controllable focus, Hydra hits all bloon types, BADS/BEZ self-target, great boss damage (M.A.D), buffable.
**Weaknesses**: cursor-aimed by default; expensive early ($850 base, lead at $6,550 or $16,800); laser path weak to purple; BADS range is 130, not global; Plasma weak to super ceramics; T5s very expensive.

**Paths at a glance**:
- Path 1: 1-0-0 Focused Firing $300 (spread -60%); 2-0-0 Laser Shock $900 (shock DoT, +1 dmg from other path-1 Dartlings; any tier since v56.0); 3-0-0 Laser Cannon $3,000 (energy, 2 dmg, 6 pierce, +2 MOAB; no purple); 4-0-0 Plasma Accelerator $11,750 (beam 1 dmg 50 pierce, tip 2 dmg +10 MOAB, plasma: lead yes, purple no); 5-0-0 Ray of Doom $75,000 (30 dmg normal beam, 999 pierce).
- Path 2: 0-1-0 Advanced Targeting $250 (camo); 0-2-0 Faster Barrel Spin $950 (0.132 s); 0-3-0 Hydra Rocket Pods $4,500 (missiles with up to 3 explosions, 2 dmg, all types); 0-4-0 Rocket Storm $5,000 (ability, 45 s since v54.0); 0-5-0 M.A.D $65,000 (+450 MOAB per missile).
- Path 3: 0-0-1 Faster Swivel $150; 0-0-2 Powerful Darts $1,200 (+2 pierce, shatter type: frozen yes, lead no); 0-0-3 Buckshot $3,000 (6 pellets, 3 dmg, 4 pierce, knockback, 1.2 s since v54.0); 0-0-4 Bloon Area Denial System $12,000 (4 barrels, 0.3 s, Target Independent option); 0-0-5 Bloon Exclusion Zone $58,000 (6 barrels, 6 dmg, 12 pellets).

**Crosspaths that matter**:

| Build | Medium total | What the side path adds | When / why | Rating |
|---|---|---|---|---|
| 0-1-0 | $1,100 | camo | cheapest Dartling camo | utility |
| 0-3-0 / 1-3-0 | $6,550 / $6,850 | (none) / accuracy | Hydra crowds; 1-3-0 for micro [v52.2] | wiki: no crosspath needed |
| 1-4-0 | $11,850 | ability accuracy | Rocket Storm [v52.2] | wiki: recommended |
| 3-2-0 | $6,250 | camo + speed | Laser Cannon step to Plasma [v56.0] | wiki: preferred |
| 4-2-0 | $18,000 | camo + speed | Plasma Accelerator, "almost always" [v53.0] | wiki: best |
| 5-2-0 | $93,000 | DPS | Ray of Doom [v55.2] | late only |
| 2-0-3 | $6,400 | shock DoT | Buckshot step [v55.2] | wiki: usually best |
| 2-0-4 / 0-2-4 | $18,400 / $18,400 | more damage, accuracy / knockback + camo | BADS: 2-0-4 better step to BEZ; 0-2-4 for camo and ceramic knockback [v55.2] | wiki: 2-0-4 |
| 2-0-5 | $76,400 | damage | BEZ late carry [v55.2] | wiki: strong late |
| 1-5-0 | $76,850 | ability accuracy | M.A.D for bosses [v52.2] | bosses |

**Range and key numbers** [Stats v55.1; Targeting priority v53.2] [trust: high]:
- Global range along the aim line; base spread 23 degrees, swivel 180 deg/s (440 with Faster Swivel). Footprint radius 7 (medium). Targeting: Normal (follows cursor), Locked (fixed point), Target Independent (BADS/BEZ: barrels pick First/Last/Close/Strong within 130 units).
- Base: 1 dmg, 1 pierce, sharp, 0.2 s.
- 0-3-0: every 0.132 s; missile 6 pierce, explosions 2 dmg, 6 pierce, radius 8, normal (all types).
- 4-0-0: beam every 0.2 s, 1 dmg, 50 pierce; tip 2 dmg +10 MOAB; plasma.
- 0-0-4: 4 barrels, 0.3 s per volley, 6 pellets x 3 dmg x 4 pierce (since v54.0 damage 4 -> 3, speed 1.5 -> 1.2 s base).

**Buffs it wants / buffs it gives**: Stronger Stimulant for Hydra ("reliably handle hyperdense bloons") [v52.2] [trust: medium]; Alchemist Acidic Mixture Dip for BADS/BEZ pierce and DDT popping (wiki suggests four isolated Alchemists for BEZ) [v55.2] [trust: medium]; Overclock/Ultraboost with M.A.D; Energizer for Rocket Storm/M.A.D cooldowns. Carrier Flagship platforms let it see over obstacles. MK: Emergency Unlock (button snaps Locked/Independent Dartlings back to Normal), Gorgon Storm (Rocket Storm stuns), Cross the Streams (plasma pools where beams cross). Gives: Laser Shock bonus damage to other path-1 Dartlings; buckshot knockback.

**Rating** (synthesized from wiki strategy text v52.2-v56.0): Early C (expensive, aim) / Mid B (Hydra, Rocket Storm, BADS) / Late A- (BEZ, Ray of Doom if affordable) / Bosses A (M.A.D) / CHIMPS B (BEZ with Alchemists). For this agent: subtract a grade on Normal targeting.

**Recent patch changes (v54.0 to v57.4)** [trust: high]: v54.0: Ray of Doom DoT 5 s -> 30 s; Rocket Storm $5,850 -> $5,000 but ability 40 s -> 45 s (also M.A.D), 0-4-2 ability missile pierce 10 -> 12; Buckshot $3,400 -> $3,000, cooldown 1.5 -> 1.2 s, damage 4 -> 3 (BADS too); BEZ damage 8 -> 6, faster; Laser Shock crosspath on the buckshot line weaker. v56.0: Laser Shock bonus works with any path-1 tier. v57.x: no Dartling change found.

**Agent notes**:
- **Normal targeting follows the cursor** on PC; the agent's mouse moves to click buttons, so aim drifts [Targeting priority v53.2] [trust: high]. Use **Locked** (available from 0-0-0): it fires at a fixed point the player chooses. A Steam/wiki snippet says switching to Locked by hotkey locks onto where the mouse currently points, and the upgrade panel closes when retargeting (Steam Dec 2022) [trust: low]; verify in game by pointing at a straight first, then selecting Locked.
- BADS/BEZ: select Target Independent, then no aiming is needed, but range is 130, not global; place it within 130 of the track.
- Do not take Emergency Unlock-style actions by accident: the MK button resets every Locked Dartling to Normal.
- Rocket Storm/M.A.D: ability key; aim matters (fires along the gun's direction).
- XP: Advanced Targeting 130, Laser Cannon 2,600, Hydra 2,700, Buckshot 3,000, Plasma 12,500, Rocket Storm 14,000, BADS 15,000, BEZ 55,000, M.A.D 60,000, Ray of Doom 75,000.

---

## Sources (all retrieved 2026-11-02)

- https://www.bloonswiki.com/Sniper_Monkey_(BTD6), https://www.bloonswiki.com/Monkey_Sub_(BTD6), https://www.bloonswiki.com/Monkey_Buccaneer_(BTD6), https://www.bloonswiki.com/Monkey_Ace_(BTD6), https://www.bloonswiki.com/Heli_Pilot_(BTD6), https://www.bloonswiki.com/Mortar_Monkey_(BTD6), https://www.bloonswiki.com/Dartling_Gunner_(BTD6): upgrade mechanics, Medium prices, XP per tier, hotkeys, Military Conscription prices, Monkey Knowledge, short strategy sections (v51.0-v57). Prices match `memory/semantic/towers.json` for all 7 towers.
- https://www.bloonswiki.com/Stats:Sniper_Monkey_(BTD6) and the matching Stats pages for the other six: range, footprint, damage, pierce, cooldown per tier (data v55.1; v56-v57 changes applied by hand).
- https://www.bloonswiki.com/Update_history:Sniper_Monkey_(BTD6) and the matching Update history pages: balance changes v53.0-v57.2.
- https://www.bloonswiki.com/Update_history:Bloons_TD_6/Version_57.0 (and Version_57.1 to Version_57.4, 56.0 to 56.3, 55.0, 54.0): patch notes; Sniper Supply Drop rework, MOAB Shove ZOMG change, Brickell water-tower changes (v57.0), Sniper damage-type change (v57.1).
- https://www.bloonswiki.com/Strategy:Sniper_Monkey_(BTD6) (v51.2) and https://www.bloonswiki.com/Strategy:Monkey_Buccaneer_(BTD6) (v51.2): in-depth strategy.
- Upgrade pages (e.g. https://www.bloonswiki.com/Supply_Drop_(BTD6), https://www.bloonswiki.com/Maim_MOAB_(BTD6), https://www.bloonswiki.com/Destroyer_(BTD6), https://www.bloonswiki.com/MOAB_Shove_(BTD6), https://www.bloonswiki.com/Pop_and_Awe_(BTD6)): per-upgrade strategy sections with crosspath advice, "last updated" v49.3-v57.4 as tagged inline.
- https://www.bloonswiki.com/Strategy:Military_Only (v46.3) and https://www.bloonswiki.com/Military_Only: mode rules (60 rounds, Medium), recommended towers (Destroyer/Carrier/Flagship, AP Darts/Sub Commander, Monkey Pirates, Maim MOAB), towers to avoid (Dartling T5s), hero synergies.
- https://www.bloonswiki.com/Targeting_priority (v53.2): Heli defaults to Follow Mouse; Dartling Normal/Locked/Target Independent; Mortar Set Target only; Ace flight patterns; Elite targeting rule.
- https://www.bloonswiki.com/User:Qwertyxp2000/Strategy:Monkey_Sub_(BTD6) (v48.2): early Sub crosspaths (2-0-2 preferred).
- https://steamcommunity.com/app/960090/discussions/0/5966762350804970869 (Sep 2023): water-map advice (2-0-4 Subs + 2-0-5; 2-4-0 Buccaneer + 4-2-0 Sub). Low trust.
- https://steamcommunity.com/app/960090/discussions/0/3112519747618693610 (Feb 2021): Sniper 4-2-0 on Strong for blimps. Low trust.
- https://steamcommunity.com/app/960090/discussions/0/3723946017825247676 (Dec 2022): Dartling Locked vs Normal behavior on PC. Low trust.
- Web search snippets (Steam 2020-2022) for Heli top-path carry claims; no current (2026) community tier list was found, and the "2026 tier list" pages returned were SEO filler (not used).
- Account experience: `memory/episodic/2026-11-01-180606-monkey-meadow-medium`, `-183835-in-the-loop-easy`, `-185600-luminous-cove-medium`, `-191000-monkey-meadow-medium-benjamin`, `-193000-monkey-meadow-medium-ezili` summaries/journals.

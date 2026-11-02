# Primary monkeys + Primary Training Village: builds research (2026-11-02, target v57.4)

Question: which Primary crosspaths (Dart, Boomerang, Bomb, Tack, Ice, Glue) pair best with a Primary Training Village and cheap support, which Village upgrades they want, the Village radius geometry, 8 builds for Medium R1-R60, early openings, and what the Village does not buff.

Trust tags: [high] = bloonswiki (Blooncyclopedia) stat/upgrade page or patch history read directly 2026-11-02; [medium] = wiki strategy text or several community sources agree; [low] = one post, old (2020-2021) community opinion, or my own arithmetic. [unverified v57] = could not confirm against the v57.x game. "Synthesized" = my reasoning from cited numbers, not a source claim. Prices are Medium and come from the wiki Village cost table plus the repo's towers-primary.md (itself wiki-based). Session note: bloons.fandom.com and www.bloonswiki.com returned 402/403 to WebFetch; pages were read through the in-app browser instead (same content).

## Summary (read this first)

1. Naming correction. In the game and wiki the Village top path is "Primary Training" and it is 3-0-0, not 2-x-x. 2-0-0 is Jungle Drums, 1-0-0 Bigger Radius, 4-0-0 Primary Mentoring, 5-0-0 Primary Expertise. Radar Scanner is 0-2-0 (needs Grow Blocker 0-1-0 first, so 0-2-0 total is $3,450 and Radar alone is $2,000). [high] https://www.bloonswiki.com/Monkey_Village_(BTD6)
2. Exact buffs [high]: base Village +10% range to everything in radius; Jungle Drums (2-0-0) cuts attack cooldown 15% (about +17.6% attack speed); Primary Training (3-0-0) adds to Primary-category towers only +1 pierce, +10% range (multiplicative with the 10%), +25% projectile speed; Primary Mentoring (4-0-0) adds +5 range (additive), tier 1 upgrades free, ability cooldown -15%, and raises Village radius 48 -> 55; Primary Expertise (5-0-0) +3 pierce instead of +1, free tier 1 and 2 upgrades, -25% cooldown, plus a Mega Ballista. Radar (0-2-0) gives camo detection to every tower in radius with guaranteed uptime. Monkey Business/Commerce (0-0-1/0-0-2) give 10% + 5% discounts on towers and upgrades up to tier 3.
3. Cumulative Medium prices [high]: 2-0-0 $3,100; 3-0-0 $3,900; 2-2-0 $5,350; 3-2-0 $6,150; 4-2-0 $8,650; 0-2-0 $3,450; 0-0-2 $2,200; 3-0-2 $4,900.
4. Radius: 40 base, 48 with Bigger Radius (1-0-0), 55 with Mentoring (4-0-0) or Expertise [high]. Because the number is measured in map units from the Village centre, a 48 circle is about 96 units across, enough to cover a bend plus both flanks. Realistic count of useful tower slots inside it is about 8-14 (arithmetic below, synthesized/low).
5. Which Primary gains most from Primary Training (synthesized from wiki numbers + wiki strategy text): low-pierce, many-projectile towers (Tack Sprayer/Overdrive/Tack Zone, Glue incl. MOAB Glue, Crossbow/Sharp Shooter at pierce 5). Little gain for high-pierce towers (M.O.A.R Glaives 60, Glaive Lord: wiki says a flat +1 "is not very impactful" on those). Ice and Bomb barely care about the +1 pierce but like the range and Drums. [medium] https://www.bloonswiki.com/Primary_Training_(BTD6)
6. Strongest side-path crosspaths for this setup: Boomerang 4-0-2 / 4-2-0 (cheap M.O.A.R cleanup, R63-type crowd control, lead with the 0-0-2 side), Bomb 0-4-0 or 0-4-2 (Assassin is "guaranteed" for R40 and R60) with 2-3-0 or 2-4-0 as ceramic-friendly variant, Dart 0-2-3 -> 0-2-4 (camo, early MOAB, takes speed buffs), Tack 3-2-0 / 2-0-3 on a bend, Glue 0-2-3 MOAB Glue ($5,255) or 3-2-0 Dissolver ($3,475), Ice 4-2-0 as a support-only slot. Details per tower in sections below.
7. Village upgrade order that fits Medium: Drums first (2-0-0, $3,100) once 3 or more real attackers are in the circle, Radar before R24 camo only if no cheap Dart 0-0-2 / Ice 2-0-0 covers camo (wiki says Radar is "recommended from round 42" and early camo should come from cheaper sources, but this project's rules put the Village radar by R18-R24 for a cluster), Primary Training next ($800 on top of 2-0-0). Mentoring ($2,500) only if the cluster has abilities (Assassin, Turbo Charge, Fan Club) per the wiki; Expertise ($25,000) is not worth it on Medium.
8. Village does NOT give Primary Training/Mentoring to heroes, boats, Military, Magic or Support towers: the "Primary" buff is category-gated. Those towers still get the base +10% range, Jungle Drums, Radar and (if present) MIB. Evidence: wiki update history says a v14.0 bugfix stopped the Village from breaking Sub Commander/Sub Admiral behaviour, which shows subs are in scope of the generic buffs; the wiki gives no explicit hero ruling [medium for subs, low for heroes, unverified v57].
9. Key counter-risks of a Primary-only mid defence: no black/zebra for Bomb-only lanes (R20), frozen bloons ignore sharp when Ice is nearby, no camo on Bomb/Boomerang/Tack/Glue without Radar (R24, R33, R37 camo white), leads before R28 need Bomb, 0-0-2 Boomerang, Tack 3-x-x or Ice 2-0-0 (Jack's coaching), and the R40 MOAB and R60 BFB need a real blimp answer (Bomb 0-3-0/0-4-0, Dart 0-2-4 crits, Boomerang 0-2-4 Press, Glue MOAB).
10. Best 8 builds are listed in section 7; the cheapest solid one is "Boomerang 4-0-2 x2-3 + Village 3-2-0 + Bomb 0-4-0" at roughly $23k, all in place by about R40.

## 1. Village upgrade reference (Medium, v55-v57 wiki)

Sources: https://www.bloonswiki.com/Monkey_Village_(BTD6) , /Primary_Training_(BTD6) , /Primary_Mentoring_(BTD6) , /Jungle_Drums_(BTD6) , /Radar_Scanner_(BTD6) , /Stats:Monkey_Village_(BTD6) [all high unless noted]. Stats page says "last updated version 46.2" for range numbers; the Mentoring history log shows the 48 -> 55 radius move in v51.0, so the 55 figure is current.

| Code | Name | Upgrade cost | Cumulative | Effect |
|---|---|---|---|---|
| 0-0-0 | Village | $1,200 | $1,200 | +10% range to all in radius; display range 40; land only |
| 1-0-0 | Bigger Radius | $400 | $1,600 | radius 40 -> 48 (+8, 20%) |
| 2-0-0 | Jungle Drums | $1,500 | $3,100 | -15% attack cooldown (~+17.6% speed), all towers |
| 3-0-0 | Primary Training | $800 | $3,900 | Primary only: +1 pierce, +10% range (multiplicative), +25% projectile speed |
| 4-0-0 | Primary Mentoring | $2,500 | $6,400 | Primary: +5 range (additive), free tier 1 upgrades, ability cooldown -15%; radius 48 -> 55 (v51.0) |
| 5-0-0 | Primary Expertise | $25,000 | $31,400 | Primary: +3 pierce (not +1), free tier 1 and 2 upgrades, cooldown -25%; Mega Ballista (10 normal, +270 ceramic and MOAB, 2.5 s, infinite range, camo) |
| 0-1-0 | Grow Blocker | $250 | $1,450 | stops regrow inside radius |
| 0-2-0 | Radar Scanner | $2,000 | $3,450 | camo detection to every tower in radius, guaranteed uptime |
| 0-3-0 | Monkey Intelligence Bureau | $7,500 | $10,950 | all projectiles in radius become normal damage (pop everything, incl. lead, black, purple, frozen) |
| 0-0-1 | Monkey Business | $500 | $1,700 | 10% discount, towers/upgrades up to tier 3 (12% with Insider Trades MK) |
| 0-0-2 | Monkey Commerce | $500 | $2,200 | +5% more; up to 3 Commerce villages stack to 25% total |

Combos used here (cumulative): 2-2-0 $5,350, 3-2-0 $6,150, 4-2-0 $8,650, 3-0-2 $4,900, 2-0-2 $4,100. Medium sell value is 70% (repo core note).

Strategy text from the wiki [medium, v55.2/v57.0]:
- Jungle Drums: "one of the Village's best upgrades in most situations"; more cost-efficient after a solid early defence exists because it then buffs more and stronger towers; less effective on attacks with extra delays (Desperado pistol, Enforcer shotgun) and when damage comes from abilities not affected by attack speed.
- Primary Training: "fairly inexpensive and provides a valuable pierce buff to many Primary towers such as The Tack Zone, Perma Charge, and MOAB Glue"; range and projectile speed matter less than pierce; flat +1 is weak on towers that already have high pierce, such as Glaive Lord.
- Primary Mentoring: most useful for Primary towers with abilities (MOAB Eliminator, Perma Charge, Super Monkey Fan Club); the range and free tier 1s "usually not worth its cost alone, unless wanting more coverage of the Village buffs"; usually better to stay at Primary Training with no ability towers. Mentoring's +5 range is enough to stop Desperado shotgun Wanderer stacks near an Alchemist (irrelevant here, Desperado locked).
- Radar Scanner: "recommended to purchase it from round 42 onwards in normal gameplay"; early game camo-popping from cheaper sources is still needed; guaranteed uptime except vs Phayze.
- The wiki Primary page states "primary towers receive significant buffs when placed within range of a Primary Training Village or its upgrades. This is core to many strategies" [medium]. https://www.bloonswiki.com/Primary
- Community: an old Steam reply says "the primary training upgrade is all that you need, pair it with something like tack zone and its an easy win" (Jan 2020, [low]). https://steamcommunity.com/app/960090/discussions/0/2666627242540925454 . A 2020 Steam player lists Village "230 almost essential for late game" for DDTs ([low], old; v57 Village is different).
- Wiki on Bomb: it is "usually safe" to take a 2-2-0 Village to 3-2-0 Primary Training instead of 2-3-0 MIB for Mauler or Recursive Cluster builds if Striker Jones is the hero (search summary of Bomb strategy text; the repo towers-primary.md independently notes Striker removes black immunity) [medium].
- A search summary of r/btd6 mentions a CHIMPS build with a 5-2-0 village + glue + alchemist, and a Tack Zone build with a 4-0-0 village and 3-0-1 alchemist later 4-2-0 village; no thread URL was readable ([low]).

## 2. How the buffs actually change each primary (synthesized from numbers)

Arithmetic uses the repo's stat lines (towers-primary.md, wiki-based). Drums = x1.176 shots/s. Primary Training = pierce +1, range x1.10 (on top of the Village's own x1.10, so about x1.21 total), projectile speed x1.25. All [low] as arithmetic, inputs [high].

| Tower/build | Base pierce | PT +1 pierce is | Drums+PT total DPS gain (rough) | Comment |
|---|---|---|---|---|
| Dart 0-2-4 Sharp Shooter | 5 | +20% pierce | ~x1.18 speed, pierce only matters in clumps | speed matters most; sharp type |
| Dart 0-2-3 Crossbow | 5 | +20% | same | camo cheaply; range 60 -> ~73 |
| Boomerang 4-0-2 | 60 | +1.7% | ~x1.18 | pierce irrelevant, range and Drums help |
| Boomerang 0-2-4 Press | n/a | n/a | press rate buff by Drums | MOAB Press 200+ pierce, cooldown-based |
| Bomb 0-4-0 | 22 base, high | tiny | Drums on main attack; Assassin ability is a cooldown ability, only Mentoring helps | range 54 -> ~65 |
| Tack 3-2-0 / 2-0-3 | Hot Shots 1; Sprayer 2 | +100% / +50% | ~x1.18 speed, pierce big | best gain |
| Glue (any) | 1 (Bigger Globs 2, Splatter up to 5) | +100% at base | slow uptime up | MOAB Glue benefits most per wiki |
| Ice 4-2-0 | 40 | +2.5% | Drums speed raises debuff uptime | range 25 -> ~30 helps coverage of the track |

## 3. Per-primary crosspath analysis (with a Primary Training Village)

Base facts come from towers-primary.md (already in the repo) so only the new Village angle is spelled out. Version tags are the source's.

### Dart Monkey
- 0-2-3 Crossbow ($1,355) -> 0-2-4 Sharp Shooter ($3,405) is the village-friendly line: Very Quick Shots is "better overall" and takes attack-speed buffs best; the wiki Primary Only page says one 0-2-3 crossbow "can defeat all Camos on most maps" and 0-2-4 handles the early MOAB (repo towers-primary.md, [medium]). With Drums the 0.475 s Sharp Shooter fires about every 0.40 s. Strong because crit (every 10th shot, 60 damage) scales with fire rate.
- 0-2-5 Crossbow Master ($24,905): "can carry a defense to round 80"; on Medium it is optional. Takes flat pierce buffs well since v57.0 two-bolt change (repo, [medium]). A Medium game rarely reaches $21,500 for the upgrade before R50 unless farming.
- 0-0-2 Enhanced Eyesight ($490) is the cheapest Primary camo (wiki Primary Only page: only Enhanced Eyesight, Cold Snap and Eagle Eye give camo inside Primary) [high]. With Radar in the circle this is redundant for that Dart but still the right early buy before the Village exists.
- Gives nothing to the Village; fails: lead (sharp) until 4-0-0 or 0-0-5; frozen bloons near Ice; crossbow bolts miss curves; no area damage on R63-type rushes without support.

### Boomerang Monkey
- 4-0-2 M.O.A.R + Red Hot Rangs ($3,795) or 4-2-0 ($3,820): high-pierce crowd cleaner; "excels against rounds such as 63" (repo, v55.2 [medium]); pierce 60 so +1 from PT is irrelevant, but Drums, range, Brew help. Lead from the 0-0-2 side; 4-2-0 is better paired with an Alchemist brew (repo, wiki).
- 3-0-2 Glaive Ricochet ($1,795) is the cheap early power spike on single-lane maps (repo, v52.2). 0-2-2 ($1,140) is the standard R26-R28 lead fix. 
- 0-2-4 MOAB Press ($5,140) knocks blimps back and is a staple blimp staller; the R40 MOAB and R60 BFB cleanup are plausible with it plus Glue 0-2-3 (repo notes v55.2). Mentoring's -15% ability cooldown does not touch Press (passive). 2-4-0 Turbo Charge ($6,670) is an ability: Mentoring helps its cooldown, Drums do not change the 10 s burst (repo, [medium]).
- No camo (except Glaive Lord orbit): needs Radar in radius. A Boomerang must be near the track curve: the arc matters. Medium footprint r7.

### Bomb Shooter
- 0-4-0 MOAB Assassin ($5,475) "is a guaranteed solution to Round 40 and Round 60" (repo, wiki v54.1, [medium]); 0-3-0/0-3-1 ($2,025/$2,225) is "usually enough" for R40. 0-4-2 ($5,975) is the current wiki pick for spamming Assassins; 2-4-0 ($6,375) is the older classic and better against ceramic crowds inside blimps (repo, [medium]). 2-3-0 ($2,925) is the cheap classic MOAB/ceramic holder.
- PT +1 pierce is minor for Bomb (22 base), but projectile speed +25% and range +21% are real for missile and bomb flight; Mentoring cooldown helps Assassin spam (wiki says Mentoring is for ability Primaries). 
- Never alone: no black, zebra, DDT, camo. Needs a sharp/normal tower on the same lane. R20 has 6 blacks.

### Tack Shooter
- Best Primary Training target at low cost: Tack Sprayer (16 tacks, pierce 2 -> 3 with PT) and Hot Shots pierce 1 -> 2 (doubles). 3-2-0 ($1,555) is the general lead-capable bend tower; 2-0-3 ($1,380) the early carry; 4-2-0 ($5,055) is mid-game cleanup, fire damage cannot pop purple (R25+ purples must be handled by others) [v56.0, medium].
- Range 23 means only bends/crossings; PT range +21% (about 28) still tiny. Needs Radar for camo (no path detects). Overdrive 2-0-4 ($4,580) is strong vs blimps when track runs over it (v52.2 [medium]).

### Ice Monkey
- Role is support; wiki Strategy:Primary Only says Embrittlement/Snowstorm are not worth it in a pure Primary-only mode before R40 and Cryo Cannon "can conflict with other Primary Monkeys due to freezing Bloons, preventing Sharp damage type towers from attacking them" (v49.3, outdated flag, [medium]). Pair Ice only with Bomb, Glue, Tack with Hard Tacks MK, or buy 4-x-x Embrittlement ($4,850 for 4-0-1 / $5,200 for 4-2-0) which removes frozen immunity.
- 4-2-0 ($5,200) = +1 damage taken and lose lead/frozen immunity for debuffed bloons; the Village adds range (+21% to about 30) and Drums raises its debuff uptime. 0-2-4 Icicles ($5,900) is the traditional R63 pick but predates the v54.0 Icicles rework [unverified v57]; on Medium there is no R63, so it is not needed.
- Fails: whites/zebras/lead at base; blimps until Embrittlement/Icicles; adds nothing alone.

### Glue Gunner
- 3-2-0 Bloon Dissolver ($3,475) "optimal"; 0-2-3 MOAB Glue ($5,255 since v57.0) is the low-cost reliable MOAB slow (6.75 s since v57.0); both gain big from PT +1 pierce (wiki: "very useful for MOAB Glue, particularly if it doesn't have Glue Splatter"; the 0-2-x crosspath already includes Splatter at tier 2 so the gain is smaller on 0-2-3). Tack, Bomb and Dart all benefit from the slow. (all repo + wiki, [medium])
- Glue Strike 0-4-0 ($7,925 with 2-4-0 variant) is late/boss; not needed on Medium.
- Fails: no damage alone (except Corrosive), no camo, shorter glue since v57.0.

## 4. Support extras outside the Village

- Jungle Drums (2-0-0): in Jack's usage "Jungle Drums 0-2-0" is a naming slip, see Summary item 1. Priority 1 for any cluster of 3 or more attackers.
- Radar Scanner (0-2-0): $2,000 on top of Drums or alone; before R24 only if no cheap camo; strongly recommended by R33-R37 when the camo white/zebra waves arrive. Buy the 0-1-0 Grow Blocker first ($250) - it is a prerequisite, so a Radar village is 0-2-0 = $3,450 total.
- Monkey Commerce village (0-0-2 $2,200): wiki says a single 0-0-2 pays itself if you buy more than about $4,400 of tier 1-3 stuff in range (repo support note, [high] v56.1 text); good for primary-heavy builds because primaries are mostly tier 1-3. Do not buy it right before R40. A second village with the same Primary Training adds nothing (repo core note, [medium]).
- Alchemist: 3-2-0 Berserker Brew ($3,275) / 3-0-1 ($3,200) is the cheap multiplier for one carry: +1 damage, +2 pierce, +10% range, -10% cooldown for 25 shots (40 with the 3-2-0). Brew works with Boomerang 4-2-0 ("4-2-0 better with Berserker Brew", repo, v55.2), Tack Overdrive, Crossbow Master; it worsens Sharp Shooter (v52.2 repo note) because flat damage splits ceramics. Alchemist 2-0-0 Acidic Mixture Dip gives lead popping to a tower (repo). All [medium].
- Banana Farm: Marketplace 0-0-3 is the Jack-approved default; 2-0-3 $5,700; payback about 14.3 rounds on Medium so the last sensible farm is about R45 (repo support note) [medium].
- Cash-saving trick: Monkey Commerce plus Business reduces costs of towers up to tier 3 only; tier 4-5 upgrades are not discounted [high].

## 5. Village radius geometry (units, placement, count)

Facts [high]: Village display range 40, 48 with Bigger Radius, 55 with Mentoring/Expertise (wiki stats). Footprint sizes per repo towers.json (from stat sheets): Dart, Tack, Ice, Glue radius 6; Boomerang, Bomb radius 7; Village XL (exact radius unverified, repo says XL; the Banana Farm is XXL 30x30). Placement mechanics: the wiki added "now highlights towers in range when placing it" in v17.0 [high] (Village page update history), so the placement ghost shows which towers will be covered. Jack's coaching: click a tower to see its range circle; buffed towers show small buff icons [high for this project].

Whether range is measured to the tower centre or edge is not stated by any wiki page I could read [unverified v57]; the safe working rule is: the tower centre must be inside the Village circle, and use the placement highlight to confirm.

Capacity arithmetic [low, synthesized]:

| Village radius | Circle area (r^2*pi) | Max r6 towers (hex lattice, centres 12 apart, ~125 units^2 each) | Max r7 towers (centres 14 apart, ~170 units^2 each) |
|---|---|---|---|
| 40 | 5,027 | about 40 | about 29 |
| 48 | 7,238 | about 58 | about 42 |
| 55 | 9,503 | about 76 | about 56 |

Subtract the Village's own XL footprint (roughly 600-900 units^2) and the track band: a track about 2 towers wide cuts a stripe through the circle and takes up roughly a third to a half of the area, and towers cannot sit on the track. Practical estimate with the 48 circle: 8-14 attackers plus support towers, not 40+. Use "Village centre 1 tower-width off the track, on the inside of a bend" so the circle covers the longest track length.

Placement rules for attackers inside the circle:
1. The track stretch inside the circle is 2*sqrt(R^2 - d^2) where d is the Village's distance from the track centreline. At d = 20 and R = 48 it is about 87 units of track covered, at R = 40 about 69 (synthesized, low).
2. Short-range towers (Tack 23, Ice 20, Glue 46, Dart 32, Boomerang 43, Bomb 40) must be near or on the track-edge but inside the Village circle. Tack and Ice on the inside of bend; Dart/Boomerang/Bomb on either flank. Bombs and Boomerangs have medium footprint (r7) so they pack worse than Darts/Tacks.
3. Pack in a hex (this project's skill), not a row, so more towers share the same circle.
4. Don't put the Village on the best track spot: its XL footprint wastes a prime bend. Put it one step back, with attackers closer to the track.
5. Two Villages: do not put both with Drums (same-type buffs from a second village add nothing, repo core note; v11.0 fixed an issue where multiple nearby villages could cancel Drums for some crosspaths [high] Primary Training page history). A second Village with 0-0-2 Commerce is the correct second village.
6. MIB, if used, applies to everything in the circle, so Bomb + Boomerang + Dart mix on one lane becomes black/zebra-safe.

## 6. Early rounds 1-15 openings with cheap/free money (Medium)

Medium starts with $650 and 150 lives (standard difficulty facts [medium, from memory of the game, not re-verified this session]). The Apple Arcade account has Bonus Monkey! (one free Dart OR free Glue per game, not both) from repo notes. Early-round enemy facts: reds/blues R1-R10, greens/yellows by R15, first camo R24, first lead R28 (core note).

Opening candidates, cheapest to dearest [medium unless noted]:
1. Free Dart (Bonus Monkey!) + $650: second Dart ($200) + 0-2-0 Very Quick Shots ($290 cumulative on the first) - two cheap Darts at 0-2-0 cover R1-R12 on most maps (wiki: Dart is "early game powerhouse"). Add a Boomerang ($315) with the next $300.
2. $650: Boomerang 0-2-0 ($565) pairs with the free Dart; saves for a Bomb ($375) at R10-R14 for first clumps and lead.
3. $650: Dart ($200) + Tack ($260) on a tight bend + 1-0-0/2-0-0 Tack speed ($150 + $220) for crowded early rounds; Tack is "maybe the best quick lead breaker" at 3-0-0 ($600) per a 2020 player ([low]) and Hot Shots pops lead since early; but the Tack needs a bend (see map).
4. Do not buy the Village before R10-R15: it needs 3+ attackers inside its circle to pay off, and 2-0-0 ($3,100) is out of reach until about R12-R15 at ~$1,100 earned per 8 rounds (rough). Jack's play-discipline rule: Village with Radar by R18.
5. Before the Village: put every extra dollar into a second tier-3 carry (Dart 0-2-3, Boomerang 3-0-2/0-2-2, Bomb 2-3-0 or 0-3-0), not into tier 4+ solo upgrades.
6. Glue free-tile alternative: if the free Glue is taken instead of the Dart, spend $200-$250 on Dart + Boomerang; glue helps no damage but multiplies it; low value before R20.
7. At R10-R15 buy a Banana Farm only if the defence is clearly holding (Jack: farm only after early rounds are safe; Marketplace 0-0-3 default).
8. Check hotkeys: Dart Q, Boomerang W, Bomb E, Tack R, Ice T, Glue Y, Village K (towers.json).

## 7. Best 8 builds for Medium R1-R60 (approx cost, what each fails against)

Costs are Medium cumulative and in addition to the free/first opening towers. Unless noted all use a Village with Jungle Drums + Primary Training (3-0-0 $3,900) and Radar after. All build totals are my arithmetic from wiki/repo prices [low]; the strategy claims behind them are cited in sections 1-3.

1. Boomerang wall + Bomb: Village 3-2-0 ($6,150) + 2x Boomerang 4-0-2 ($7,590) + 1 Bomb 0-4-0 ($5,475) + one Dart 0-2-3 camo backup ($1,355). Total about $20,600 plus whatever early towers survive. Strengths: crowd control (R63-type, but Medium only reaches R60), lead from 0-0-2, Assassin for R40/R60. Fails: no camo without Radar, Boomerang arcs need curves, Bomb needs sharp partner at R20 blacks (the Boomerangs provide), no real answer to a fast ZOMG-free Medium but BFB R60 needs the Assassin ability fired. [medium]
2. Sharp Shooter Dart battery: Village 3-2-0 ($6,150) + 3x Dart 0-2-4 ($10,215) + Bomb 0-3-0 ($2,025). About $18,400. Strengths: all camo and blimp chip from darts, crits scale with Drums, Bomb for lead. Fails: Sharp Shooter gets worse with flat damage buffs (no brew), lead before Bomb is up, R63 ceramics (not on Medium). [medium]
3. Tack bend cluster: Village 3-2-0 ($6,150) + 2x Tack 4-2-0 ($10,110) + 2x Tack 3-2-0 ($3,110) + Bomb 0-4-0 ($5,475). About $24,900. Strengths: PT's pierce doubles Hot Shots and boosts Sprayer; cheap lead; strong on twisty tracks. Fails: range 23 means it only works on bends; Ring of Fire cannot pop purple; no blimp damage on 4-2-0 so Bomb/Dart/Boomerang for R40/R60. Not good on open maps. [medium]
4. Bomb core 2-4-0: Village 2-2-0 ($5,350) + 2x Bomb 2-4-0 ($12,750) + 2x Dart 0-2-3 ($2,710) + Boomerang 0-2-2 ($1,140). About $22,000. Strengths: huge MOAB/ceramic damage, Heavy Bombs add pierce, Assassin for R40/R60. Fails: R20 blacks and R25-R35 zebras if Dart/Boomerang are not on the lane; wiki says skip 2-4-0 unless Primary Expertise-like help is bought in some versions (repo Bomb section v50.2). Prefer 0-4-2 ($5,975) per v54.1 text. [medium]
5. Glue control: Village 3-2-0 ($6,150) + Glue 0-2-3 MOAB Glue ($5,255) + Glue 3-2-0 ($3,475) + 2x Boomerang 4-0-2 ($7,590) + Bomb 0-4-0 ($5,475). About $27,900. Strengths: Glue slows lead, ceramics and MOAB; PT +1 pierce is large for glue. Fails: glue adds no damage, expensive build, Glue wears off after 3 layers, MOAB Glue does not slow BAD/boss (not on Medium). [medium]
6. Ice support: Village 3-2-0 ($6,150) + Ice 4-2-0 ($5,200) + Bomb 0-4-0 ($5,475) + Glue 0-2-3 ($5,255) + 1-2 Bombs 2-3-0 ($2,925 each). About $27,400. No sharp towers adjacent unless Embrittlement is up. Strengths: Embrittlement debuff for lead and frozen, stalls dense groups. Fails: Ice adds little damage, white/zebra can't be popped by cold, expensive for a support slot; wiki says Ice is not worth it in pure Primary-Only before R40. [medium]
7. Boomerang special: Village 4-2-0 ($8,650) + Boomerang 0-2-4 Press ($5,140) + Boomerang 2-4-0 Turbo ($6,670) + Dart 0-2-3 ($1,355) + Bomb 0-3-0 ($2,025). About $23,800. Strengths: Mentoring cooldown cut on Turbo Charge, Press pushes MOABs back. Fails: Turbo has downtime, Press ignores BAD, camo only from Radar, Mentoring is expensive for what it buys on Medium. [medium/low]
8. Alchemist mixed hex: Village 3-2-0 ($6,150) + Alchemist 3-2-0 ($3,275) + Boomerang 4-2-0 ($3,820) + Bomb 0-4-0 ($5,475) + Glue 3-2-0 ($3,475) + Dart 0-2-4 ($3,405). About $25,600. Alchemist hits the closest un-brewed tower, so keep the carry (Boomerang) touching it. Strengths: strongest damage per dollar, Jack's rule "Alchemist top path is overpowered". Fails: Brew worsens Sharp Shooter, Brew needs adjacency, Alchemist itself is not a Primary (outside the Primary Training buff but still inside Drums). [medium]

Honorable mentions: Dart 0-2-5 Crossbow Master ($24,905) as a late single-lane carry (not worth it on Medium before R50); Boomerang 5-2-0 / 5-0-2 ($36k+) is a Hard-mode purchase.

Round gates the builds must clear [core note + repo]: R20 blacks (Bomb alone fails), R24 first camo, R28 lead (Boomerang 0-0-2, Bomb, Tack 3-x-x, Ice 2-0-0), R33 camo test, R38-R39 multi-hit ceramics, R40 first MOAB, R60 BFB (Medium ends at R60, so BFB is the last threat).

## 8. What the Village does not buff, and other caveats

[Facts about what the Primary buff targets]
- Primary Training/Mentoring/Expertise apply only to "Primary Monkeys" (Dart, Boomerang, Bomb, Tack, Ice, Glue, Desperado); verified by the upgrade descriptions and the wiki Primary page [high]. Steam Jan 2020 confirms: blue-background towers only [low].
- Heroes: no Primary buff. Whether heroes get Jungle Drums/Radar is not stated by any source I could read; the wiki text is generic ("all Monkeys in the radius") and update history shows an old bugfix involving Sub commanders [medium for subs, low for heroes, unverified v57]. Test in game: click the hero after placing the Village and look for a buff icon.
- Boats (Sub, Buccaneer): not Primary; get the generic buffs (Drums, range, Radar) when inside the circle, per the v14.0 Sub Admiral/Sub Commander note [medium]. The Village is land only, so boats can only be buffed when they are within the radius from shore; most maps with water leave the boat outside the circle.
- Military, Magic, Support (including Alchemist): no Primary buff. Alchemist still gets Drums and range.
- Abilities: Drums/PT speed buffs do not change ability cooldowns (Mentoring does, 15%). Primary Training does not buff Banana Farm income (v2.0 fix) [high].
- Attack speed buff is a cooldown multiplier; attacks with extra delays (Desperado pistol, Enforcer) get less than +17.6% [medium].
- Another note: Monkey Knowledge "Come On Everybody!" gives Primary towers +5% attack speed if all are below tier 3, and 5% discount if all are tier 3 or 4 [high, wiki Primary page]; not realistic in these mixed builds.
- Artifacts (Rogue Legends) like Primary Inspiration/Quickening are not in the standard game.

## 9. Open items and low-confidence claims

- I could not read Reddit directly (blocked/offline). Only search summaries of r/btd6 threads were available: [low].
- Medium-specific, round-by-round Primary-only guides were not found; the wiki Strategy:Primary Only page is flagged outdated (v49.3) and covers Easy 40-round Primary Only; recommended there: Crossbow 0-2-3, M.O.A.R Glaives, MOAB Assassin, Cryo Cannon, Bloon Dissolver [medium].
- No source states how the game measures "in radius" (centre vs edge); use placement highlight.
- No v57.x change specific to the Village was found in the update history I read (history ends at v17.0, v39.0, v48.0, v51.0, v54.0, v54.1 entries on Primary Mentoring). v57.0 patch notes for Glue (Splatter $650, Strike $4,500, shorter glue) and Bomb (frag nerfs) apply to the crosspaths above.
- Costs of builds are my sums; verify in the upgrade panel before buying.
- Start cash ($650 Medium) and the "farm last buy" rounds are from memory/repo, not re-verified in this session.

## Source list

- https://www.bloonswiki.com/Monkey_Village_(BTD6) [high]
- https://www.bloonswiki.com/Primary_Training_(BTD6) [high]
- https://www.bloonswiki.com/Primary_Mentoring_(BTD6) [high]
- https://www.bloonswiki.com/Jungle_Drums_(BTD6) [high]
- https://www.bloonswiki.com/Radar_Scanner_(BTD6) [high]
- https://www.bloonswiki.com/Stats:Monkey_Village_(BTD6) [high, range stats last updated v46.2]
- https://www.bloonswiki.com/Primary [high]
- https://www.bloonswiki.com/Strategy:Primary_Only [medium, outdated flag v49.3]
- https://steamcommunity.com/app/960090/discussions/0/2666627242540925454 [low, 2020]
- https://steamcommunity.com/app/960090/discussions/0/3011179244454283658 [low, 2020 tower opinions, partly outdated]
- Repo files: memory/semantic/towers-primary.md, towers-core.md, towers-support.md, towers-magic.md (Alchemist), towers.json [medium, wiki-derived]

# Support towers: Banana Farm, Spike Factory, Monkey Village, Engineer Monkey, Beast Handler (v57.4)

Purpose: why and when players build each support tower (Banana Farm, Spike Factory, Village, Engineer, Beast Handler), the crosspaths they pick and why, strengths, weaknesses, ranges, buffs, ratings and recent patch changes, for game v57.4. Researched 2026-11-02 from bloonswiki (tower, stats, upgrade and update-history pages, patch notes v54.0-v57.4) plus community sources; see knowledge/2026-11-02-tower-guides-research.md. Reference notes: your own confirmed lessons outrank them. Cross-tower ratings, patch summary and threat answers are in towers-meta.md; prices per upgrade in towers.json.

Account build: the Apple Arcade account (BTD6+) shows v57.0 features (the Insta Store tab and round-100 Insta Monkey challenges), so the v56 and v57 changes below apply to it. If something does not match, the game wins; Jack can read the exact version in Settings (the agent changes nothing there).

Support towers win games indirectly: they make money (Farm, Engineer Bloon Trap, Village Monkey Town/City), make other towers stronger (Village, Engineer Overclock), catch what the main defense leaks (Spike Factory), or control the Bloons' position (Beast Handler). None of them is excluded by being weak; they are excluded by mode rules (all five are banned in Primary Only, Military Only and Magic Only) and by CHIMPS rules (no income, so farms cannot be placed and traps earn nothing). Prices are Medium; facts come from bloonswiki pages checked against patch notes through v57.4 (22 Oct 2026) unless tagged otherwise.

| Tower | Role | Built for | Go-to builds (codes) | When it comes out | Overall verdict |
|---|---|---|---|---|---|
| Banana Farm | economy | turning calm rounds into cash; hands-off income | 2-0-0, 2-0-3 / 0-2-3 Marketplace, 2-3-0 Bank, 4-2-0 BRF, 5-2-0 Banana Central | after the defense holds (often R10-R25), stop when rounds left < payback | core of every long or boss game; worthless in the last ~15 rounds of a game; no clicking needed only on path 3 |
| Spike Factory | end-of-track cleanup, blimp burst | leak catching, camo cleanup, DDT/BAD late | 2-0-0, 1-0-2, 0-3-2, 2-4-0, 2-5-0 / 0-5-2, 1-0-5 / 0-2-5 | low tiers early as backup; T4/T5 from mid to late | weak as a main early tower; one of the best T5 safety nets (Perma-Spike) |
| Monkey Village | buffs and discounts | camo for a cluster, attack speed, discounts, pop income | 2-2-0, 0-2-2, 2-3-0 / 0-3-2, 3-2-0, 1-0-4, 2-5-0 | 0-0-2 early-mid for discounts; Radar village from about R42; MIB/Homeland late | almost always worth one; no attack of its own |
| Engineer Monkey | utility and support | cheap start, camo/lead/regrow foam, trap income, Overclock | 0-0-3, 3-0-2, 0-3-2, 0-1-4, 0-4-0, 0-5-0, 5-0-1 | base early; trap R34-R60 in income modes; Overclock late | flexible role-player; Overclock and Ultraboost are its real power |
| Beast Handler | beast carry and crowd control | strong cheap early beasts, blimp grabbing and stalling, big T4/T5 | 2-2-0 (merged), 0-0-2, Orca/T-Rex/Condor at Power 64 or 17, Pouakai | early through late; T5 needs four T4 handlers | very strong (wiki: top tier, especially CHIMPS) but micro-heavy |

## Banana Farm (Support, $1,250, key H, range 40, land)

**In one line**: income tower; converts spare cash into more cash over the following rounds, at the cost of defense now.

**Why and when people build it**
- Buy farms once the current defense comfortably holds the next few rounds; the wiki's rule is "farms bought early will profit later on", but over-farming loses the game [wiki farm Strategy, unversioned] [trust: medium]. Never buy a farm instead of a missing camo, lead or MOAB answer (existing note, still right).
- Farming only pays if rounds left exceed payback. Payback is about 14-16 rounds on Medium, 12-13 on Easy, 15-17 on Hard (table below; farm income does not scale with difficulty, only price does: the wiki gives one income table and per-difficulty prices) [trust: medium]. So the last sensible buy is about **R27-R28 on Easy (ends R40), R45 on Medium (R60), R64 on Hard (R80)** [synthesized from wiki prices and income].
- A farm you will SELL later costs only 30% of its price (20% for any farm with Banana Salvage, i.e. x-x-2 and every Marketplace) [wiki sell table] [trust: high]. Example: 2-0-3 costs $5,700 and sells for $4,560, so it earns back its $1,140 net cost in about 3 rounds at $400/round. This is why people place Marketplaces early and sell them before a big purchase or a dangerous round [v55.2 Marketplace strategy] [trust: medium].
- Early efficient order (wiki): upgrade the first farm to 1-0-0 then 2-0-0 before buying a second farm, because 1-0-0 (+$40 for $500, 12.5 rounds) and 2-0-0 (+$40 for $600, 15 rounds) beat a new base farm ($80 for $1,250, 15.6 rounds); 3-0-0 Plantation is less cost-efficient than 2-0-0 [wiki farm Strategy] [trust: medium].
- Mid game: tier 3 choice is Marketplace (auto, sells for 80%) or Monkey Bank (more money if withdrawn near the cap); Plantation is only a stepping stone to BRF [v50.2, v55.2] [trust: medium]. Late and boss games: BRF 4-2-0 and Banana Central 5-2-0, buffed by Overclock (+80%), Monkey City (+20%) and Geraldo's Fertilizer [v51.1] [trust: medium].
- Not allowed or useless: CHIMPS and Deflation (income disabled), Primary/Military/Magic Only (Support class) [wiki] [trust: high]. In boss events farming is central (Monkeyopolis, Overclocked BRFs) [v54.0] [trust: medium].
- For this project: Marketplace path is the agent-friendly default because it needs no collecting; the account's own lesson L045 already says build it early on Hard instead of banking cash.

**Strengths**: compounding cash; 70-80% sell value makes farms a cash reserve; path 3 needs zero clicks. **Weaknesses**: no defense at all; huge footprint (XXL 30x30 per stat sheet in towers.json); path 1/2 bananas and crates must be collected or they rot (15 s, 30 s with Long Life); Bank cash is locked until withdrawn; dead money near the end of a game.

**Paths at a glance**
- Path 1 Production: 1-0-0 $500 (6 bunches, $120/round), 2-0-0 $600 (8, $160), 3-0-0 Banana Plantation $3,000 (16, $320), 4-0-0 Banana Research Facility $19,000 (5 crates x $300 = $1,500), 5-0-0 Banana Central $115,000 (5 crates x $1,200 = $6,000, plus +25% to every BRF on the map) [wiki] [trust: high].
- Path 2 Value/Bank: 0-1-0 Long Life $300 (bananas last 30 s), 0-2-0 Valuable Bananas $800 (+25% per bunch, +30% with MK), 0-3-0 Monkey Bank $3,650 ($225/round into an internal balance, +15% interest each round end, cap $7,000, $9,500 with Bigger Banks MK; stops producing when full), 0-4-0 IMF Loan $7,200 (cap $10,000; ability: $9,000 now plus equal debt repaid from income, 85 s cooldown, max 2 per round, not between rounds), 0-5-0 Monkey-Nomics $100,000 ($9,000 debt-free per use, 60 s cooldown, 2 per round) [wiki] [trust: high].
- Path 3 Automation: 0-0-1 EZ Collect $250 (pointer pickup radius 50 -> 75; expired bananas pay 50%; full Bank glows), 0-0-2 Banana Salvage $400 (expired bananas pay 85%; Bank auto-withdraws when full; +10% sell value), 0-0-3 Marketplace $2,700 (16 x $20 = $320/round paid straight to cash, no bananas), 0-0-4 Central Market $15,000 (16 x $70 = $1,120; each gives Merchantmen +10% income, max +100%), 0-0-5 Monkey Wall Street $70,000 (+$4,000 and 15 lives at each round end, range 40 -> 75, auto-collects bananas, crates, Bloon Traps and Supply Drops in range) [wiki] [trust: high].

**Crosspaths that matter** (payback = total / income per round, Medium, no MK)

| Build | Medium total | What the side path adds | When / why | Rating |
|---|---|---|---|---|
| 2-0-0 | $2,350 | n/a | best early snowball; $160/round, 14.7 rounds; must collect | wiki: preferred early step |
| 2-0-2 | $3,000 | sells for 80% ($2,400), uncollected pay 85% | farms you plan to sell; wiki early route upgrades 2-0-0 to 2-0-2 before selling | niche, good |
| 2-0-3 Marketplace | $5,700 | +4 packets: $400/round, 14.25 rounds | hands-off default; preferred while saving up and when sold or near a Monkey City [v55.2] | best agent farm |
| 0-2-3 Marketplace | $5,700 | $25 packets: $400/round ($416 with MK) | slightly better only with MK, revenue over $500/round, never sold, no City nearby [v55.2] | situational |
| 2-3-0 Monkey Bank | $7,100 | $325/round into bank | about $700/round average if withdrawn when it reaches the $7,000 cap (~10 rounds; ~$860 with MK) [synthesized sim, matches wiki's MK figure v50.2] | high value, needs timing |
| 0-3-2 Bank | $6,650 | auto-withdraws when full | hands-off Bank, still beats Marketplace on average [v50.2] | ok for agents |
| 4-2-0 BRF | $25,450 | $375 crates: $1,875/round, 13.6 rounds | long games; the BRF to keep or sacrifice to Monkeyopolis [BRF page, unversioned; Monkeyopolis v54.0] | strong |
| 5-2-0 Banana Central | $140,450 | $1,500 crates: $7,500/round | wiki: always 5-2-0; get it ~R50-60 in long games by selling Marketplaces | late/boss core |
| 2-0-4 Central Market | $20,700 | $1,400/round, 14.8 rounds | set-and-forget, more space-efficient; 10 of them for Trade Empire setups [v49.3] | ok |
| 2-4-0 / 0-4-2 IMF | $14,300 / $13,850 | top for income; bottom for Bank Deposits MK | advanced; mainly boss events [v54.0] | niche |

Payback by difficulty (rounds): base 13.3 Easy / 15.6 Medium / 16.9 Hard; 2-0-0 12.5 / 14.7 / 15.9; 0-0-3 12.2 / 14.4 / 15.5; 2-0-3 12.1 / 14.3 / 15.4 [computed from wiki totals: e.g. Hard 2-0-3 $6,155 / 400] [trust: medium].

**Range and key numbers**: range 40 (banana spawn area), Wall Street 75. Bananas spawn at each quarter of the round (short rounds like R40/R60/R80 dump them almost at once) [wiki]. Overclock raises banana/crate count: base 4 -> 7, 2-0-0 8 -> 14, tier 3 16 -> 27, BRF/Central 5 -> 9 crates (+80%), 2-0-3 20 -> 34 [v55.2 Overclock table] [trust: high].

**Buffs it wants / buffs it gives**: wants Monkey City (+20%, additive with Valuable Bananas), Overclock on BRF (one Overclock = full uptime on a tier 4) and Banana Central (tier 5: two Overclocks for full uptime) [v51.1, v55.2], Ultraboost stacks (permanent), Geraldo Fertilizer, a 0-0-2 discount Village (farm placement and tiers 1-3 15% cheaper), Benjamin (Bank income) [wiki] [trust: high]. Gives: Banana Central +25% to all BRFs; Central Market +10% Merchantman income each; Wall Street auto-collect. MK: More Valuable Bananas, Bigger Banks (+$2,500 cap), Farm Subsidy (first farm -$100), Backroom Deals (IMF +$1,000, repay 40%), Healthy Bananas (Marketplace +1 life, Central Market +3), Bank Deposits [wiki] [trust: high].

**Rating** (synthesized, no versioned source gives letters): Early n/a (not defense); Mid A on Easy/Medium/Hard standard (Marketplace/Bank pay back well before R45/R64); Late A in Hard/long games, D in the last ~15 rounds of any game; Bosses S (wiki: farming and Monkeyopolis central to boss events, v54.0); CHIMPS not allowed.

**Recent patch changes (v54.0 to v57.4)**: none to farm stats or prices. v54.0: Monkey City and Monkeyopolis now buff IMF Loan and Monkey-Nomics ability cash [high]. v57.0: Farm Subsidy MK discount now calculated correctly outside Medium (bug fix) [high]. v57.2: Monkeyopolis farm sacrifice ordering fix with Skywarden Aerial Attunement [high]. Prices in towers.json still correct.

**Agent notes**
- Collecting: bananas magnetize to the pointer within 50 units (75 with EZ Collect) [wiki EZ Collect] [trust: high]; the account's lesson L004 confirms hovering collects on BTD6+. BRF/Central crates are collectibles too. Sweep the cursor over a tight farm cluster every ~10 s in long rounds.
- Needs clicking: path 1 (all tiers, including crates) and path 2 tiers 1-2 (bananas); Bank tiers need a manual withdraw from the farm panel (exact button unverified) unless 0-3-2 (auto-withdraws when full); 0-3-1 only makes the full Bank glow, it still needs the manual withdraw; IMF/Nomics are abilities. Zero clicks: path 3 tier 3+ (Marketplace, Central Market, Wall Street), and Wall Street collects for farms in its 75 range.
- Footprint is huge (XXL 30x30); place farms in a corner away from the best track spots, and inside a discount Village's circle if one exists.
- XP: tier 3 needs 3,000-3,500 XP, tier 4 20,000, tier 5 50,000 [wiki] [trust: high].

## Spike Factory (Support, $1,000, key J, range 34, land)

**In one line**: drops spike piles on the track inside its range; the classic last line of defense that stockpiles during quiet moments.

**Why and when people build it**
- Placed at the end of the track so piles build up and catch whatever the main defense leaks [v55.2 tower Strategy] [trust: medium]. Low tiers help with early camo cleanup: spikes hit Camo, so it can tank all Camos up to about R37 on single-lane maps [v55.2] [trust: medium].
- Lead needs 2-0-0 White Hot Spikes ($2,400 total); wiki says do not use it as the only early lead answer because cheaper lead poppers exist, but it is useful later against DDTs [v51.2] [trust: medium].
- Mid game: 4-x-x Spiked Mines is the mid-game carry against Ceramic rushes on single-exit maps (Dark Castle) [v51.2]; 0-3-2 MOAB SHREDR with Set Target placed just off the track hits only blimp layers [v54.0] [trust: medium].
- Late and CHIMPS: Perma-Spike is "a very versatile T5": consistent cleanup, leak catcher and a CHIMPS win condition that handles every DDT through R100 and trivialises the R100 BAD [v56.3] [trust: medium]. Spike Storm (0-4-0) is a CHIMPS R100 BAD answer on short or waterless maps; Carpet of Spikes beats low-density DDT/BAD rounds and fights bosses [v51.2, v56.3] [trust: medium].
- Map fit: loves maps where it covers every exit (Glacial Trail, Workshop) and short tracks where Spike Storm piles concentrate (Blons); weak where exits are spread out (Muddy Puddles); alternating-lane maps want the 0-x-2 Smart Spikes crosspath [v56.3] [trust: medium]. It ignores line of sight (drops spikes behind blockers) [wiki] [trust: high].
- When NOT: as the main early damage ($1,000 for 5 pierce every 1.75 s); next to freezing towers without White Hot Spikes (frozen Bloons destroy piles without being damaged); when retrying/loading (piles are lost except Perma-Spike's) [wiki] [trust: high].

**Strengths**: hits Camo with no detection upgrade; stockpiles; ignores walls; huge blimp burst (abilities); Perma-Spike cleans DDTs and BAD. **Weaknesses**: cannot pop Lead or frozen Bloons until 2-x-x; spikes land randomly until Smart Spikes; empty at the start of a round; spikes vanish when a Boss spawns; path 2 weak to dense Ceramics; its "camo hits" are not camo detection (Sub Advanced Intel cannot use it) [wiki] [trust: high].

**Paths at a glance**
- Path 1 Pierce: 1-0-0 Bigger Stacks $800 (pierce 5 -> 10), 2-0-0 White Hot Spikes $600 (Normal damage: lead and frozen), 3-0-0 Spiked Balls $2,300, 4-0-0 Spiked Mines $9,500 (mines explode, burn), 5-0-0 Super Mines $125,000 [wiki] [trust: high].
- Path 2 Speed/blimp: 0-1-0 Faster Production $600 (1.75 s -> 1.4 s), 0-2-0 Even Faster Production $800 (1.05 s), 0-3-0 MOAB SHREDR $2,500 (+7 MOAB damage per spike), 0-4-0 Spike Storm $8,000 since v58.0 (ability: ~204 piles over the whole track, 50 s cooldown), 0-5-0 Carpet of Spikes $45,000 since v58.0 (free Spike Storm every 15 s, main attack 0.525 s, range 50) [wiki] [trust: high].
- Path 3 Utility: 0-0-1 Long Reach $150 (range 34 -> 42, piles last 100 s), 0-0-2 Smart Spikes $400 (targeting modes, 4x speed for 3 s at round start), 0-0-3 Long Life Spikes $1,300 (piles last 140 s and carry over 1 round), 0-0-4 Deadly Spikes $3,600 (3 damage per spike, carry 2 rounds), 0-0-5 Perma-Spike $30,000 [wiki] [trust: high].
- Note: "Spike-ocalypse" is a BTD5 upgrade name; it does not exist in BTD6 [wiki navbox] [trust: high].

**Crosspaths that matter**

| Build | Medium total | What the side path adds | When / why | Rating |
|---|---|---|---|---|
| 2-0-0 White Hot Spikes | $2,400 | lead/frozen popping | DDT lead, freeze teams; not as the only early lead answer [v51.2] | situational |
| 1-0-2 | $2,350 | targeting + start-of-round boost | cheap stray-Bloon catcher [v52.1] | good budget backup |
| 0-3-2 MOAB SHREDR | $5,450 | Set Target off-track, start boost | mid-game blimp layers; feeds Bloon Trap; preferred over 1-3-0 [v54.0] | good mid |
| 4-2-0 / 4-0-2 Spiked Mines | $15,600 / $14,750 | speed / targeting | 4-2-0 general and overlapping lanes; 4-0-2 split lanes and short exits [v51.2] | mid carry on single exits |
| 2-4-0 / 1-4-0 Spike Storm | $13,300 / $12,700 | double pierce, DDT lead | preferred in most cases; R100 BAD in CHIMPS [v51.2] | strong late |
| 0-4-2 | $12,450 | storm only on active lanes | alternating-lane maps [v51.2] | niche |
| 2-5-0 / 1-5-0 Carpet | $54,300 / $53,700 | pierce (and lead) | top crosspath optimal in most cases [v56.3] | solid T5 |
| 0-5-2 Carpet | $53,450 | active-lane targeting | alternating lanes (Bazaar, Muddy Puddles, Erosion), bosses [v56.3] | situational |
| 1-0-3 Long Life Spikes | $3,650 | pierce, cheaper | stepping stone; blocks R36/R40 and camos to R50 with stalling [v54.3] | good value with Brew |
| 1-0-4 / 2-0-4 Deadly Spikes | $7,250 / $7,850 | pierce (+lead) | 1-0-4 preferred, add White Hot only if needed [v52.2] | transition |
| 1-0-5 / 0-2-5 Perma-Spike | $37,250 / $37,850 | pierce / speed | nearly equal; 1-0-5 cheaper, 0-2-5 better with flat pierce buffs and Stronger Stimulant; 2-0-5 vs frozen [v56.3] | top cleanup T5 |
| 5-2-0 Super Mines | $140,600 | speed | bosses and freeplay; 5-0-2 for Boss Rush [v52.2] | boss tool |

**Range and key numbers**: range 34 (42 Long Reach, 50 Carpet main attack); footprint radius 8 [v55.1 stats] [trust: high]. Base pile: 5 pierce, 1 damage, every 1.75 s, lasts 50 s. MOAB SHREDR pile: 40 damage to blimps (80 with Bigger Stacks). Spike Storm: piles last 9-11 s (doubled by Long Reach), not sped up by attack-speed buffs. Carpet: spikes 3 damage (+7 MOAB), 10 pierce, storm every 15 s. Perma-Spike: 10 damage, 50 pierce (85 with 1-0-5), 6.06 s cooldown, lasts 300 s and carries 3 rounds, 10 s start-of-round boost. Spiked Mines: 18 pierce, 2 damage (+6 Ceramic), 30-radius explosion of 10 damage plus burn [wiki] [trust: high].

**Buffs it wants / buffs it gives**: Alchemist Berserker Brew is "very important" (quadruples Long Life Spikes output with both buffs) [v54.3]; Perma-Spike wants Stronger Stimulant, Abyssal Warrior and Jungle Drums, Overclock as a pricier option, plus stall towers (Horned Owl, MOAB Shove) [v56.3]; Spike Storm wants flat pierce buffs (Striker Jones L8+, Abyss Dweller) not Alchemist [v51.2]; Call to Arms helps its main attack, not its abilities [v52.2] [trust: medium]. Gives: nothing directly; 0-3-2 lets a Bloon Trap catch blimp contents. MK: One More Spike (+1), First Last Line of Defense (first factory -$150), Very Shreddy, Hi-Value Mines (-$1,500 on Spiked Mines).

**Rating** (synthesized from wiki strategy text): Early C (backup only, expensive); Mid B (Mines/SHREDR good, need support); Late A (Perma-Spike, Spike Storm); Bosses A (Carpet, SHREDR in Boss Rush, Super Mines); CHIMPS A (Perma-Spike as win condition, v56.3). One SEO tier list (vintagevinylnews, "July 2026") puts it S [trust: low].

**Recent patch changes (v54.0 to v57.4)**: no changes to tiers 1-5 or prices (the v54/v55/v56/v57 Perma-Spike entries are jokes). v55.0: Boss entrance no longer lets destroyed projectiles spawn sub-projectiles (nerf to the Paragon in boss events). v57.0: Paragon mini-spike MOAB bonus +100 -> +200; First Last Line of Defense and Hi-Value Mines discounts now correct outside Medium [high].

**Agent notes**: no aiming needed at base; place so the range circle barely touches the last stretch of track before the exit (minimises random spread) [wiki tip]. Smart Spikes adds targeting modes (Normal, Close, Smart, Set Target, Automatic); Set Target needs a click on a point. Spike Storm is an ability to save for blimps/DDTs/the BAD. Main-attack piles only persist across rounds from Long Life Spikes up; Spike Storm and Carpet of Spikes storm spikes also carry over 1 round [wiki Spike Storm stats, Carpet page]. XP: T3 2,100-2,500, T4 9,000-15,000, T5 29,500-35,000.

## Monkey Village (Support, $1,200, key K, range 40, land)

**In one line**: no attack; buffs every tower in its circle (range, attack speed, camo, damage type), discounts purchases, or multiplies income.

**Why and when people build it**
- Camo for a whole cluster: 0-2-0 Radar Scanner ($3,450 total) gives Camo detection to every tower in range with guaranteed uptime; the wiki recommends buying it from about R42 onward in normal play, with cheaper early camo before that [v55.2] [trust: medium]. One Radar village beats buying camo upgrades on 5+ towers (existing note, still right).
- Jungle Drums (2-x-x) is "one of the Village's best upgrades in most situations" and supports any strategy all game, best value once several strong towers are in range [v55.2] [trust: medium]. 2-2-0 (Drums + Radar) is the common general-purpose village [wikiHow guide 2023, Sarah's site, undated] [trust: medium].
- Discounts: Monkey Commerce (0-0-2) is powerful in CHIMPS, boss events and Deflation; two neighbouring Commerce villages is the usual most; buy it early but not right before a dangerous round like R40 [v56.1] [trust: medium]. On Medium a single 0-0-2 pays for itself (if sold later) once you buy $4,400 of tier 1-3 items in range; two $6,105; three $6,995 [v56.1] [trust: high].
- MIB (0-3-0) when several towers need to pop Lead/Black/Purple/frozen at once, mainly DDTs or freeze anti-synergy; cheaper debuffs (Glue Strike, Embrittlement) are more cost-efficient [v57.3] [trust: medium]. In games that end at R60 it is rarely needed [synthesized].
- Homeland Defense is "one of the strongest support towers", essential in freeplay and boss events, overkill or too expensive elsewhere; Call to Arms is usually enough [v57.0] [trust: medium].
- Primary path (3-0-0 Primary Training) for Primary-heavy defenses (Tack Zone, Perma Charge, MOAB Glue); 4-0-0 only if Primaries have abilities [v55.2, v57.0] [trust: medium].
- When NOT: before you have 3+ worthwhile towers to cover; when the plan is one or two towers far apart; Grow Blocker as a regrow answer (too small and weak) [v55.0] [trust: medium].

**Strengths**: one purchase fixes camo or damage type for many towers; multiplicative attack speed; discounts compound; income path. **Weaknesses**: no damage; XL footprint; buffs only inside a 40-58 circle; same-type buffs from a second village add nothing.

**Paths at a glance**
- Path 1: 1-0-0 Bigger Radius $400 (40 -> 48), 2-0-0 Jungle Drums $1,500 (cooldown x0.85 = ~17.6% faster), 3-0-0 Primary Training $800 (Primaries: +1 pierce, +10% range, +25% projectile speed), 4-0-0 Primary Mentoring $2,500 (village radius 55; Primaries +5 range, free tier 1 upgrades, -15% ability cooldowns), 5-0-0 Primary Expertise $25,000 (+3 pierce, free tiers 1-2, -25% ability cooldowns, Mega Ballista) [wiki] [trust: high].
- Path 2: 0-1-0 Grow Blocker $250, 0-2-0 Radar Scanner $2,000 (camo for all in range and for the village), 0-3-0 Monkey Intelligence Bureau $7,500 (all damage becomes Normal type), 0-4-0 Call to Arms $20,000 (ability: every tower on screen +50% attack speed and pierce for 15 s, 45 s cooldown, usable between rounds), 0-5-0 Homeland Defense $40,000 (+100% for 20 s) [wiki] [trust: high].
- Path 3: 0-0-1 Monkey Business $500 (10% off towers placed and upgrades up to tier 3 bought in range; 12% with Insider Trades), 0-0-2 Monkey Commerce $500 (+5%, stacks with up to 2 other Commerce villages), 0-0-3 Monkey Town $10,000 (+50% cash per pop for towers in range, +60% with MK), 0-0-4 Monkey City $3,000 (+20% to income towers in range, +10 radius, free Dart Monkey each round), 0-0-5 Monkeyopolis $5,000 per farm in range (absorbs tier 4-or-lower farms and pays out by their value; price ignores difficulty) [wiki] [trust: high].

**Stacking rules (important)**
- Different buff sources multiply: cooldown = base x every multiplier, so Jungle Drums, Overclock, Alchemist brews and Call to Arms all combine [wiki cooldown multiplier list] [trust: high].
- The same Village buff from two villages does not add (two Jungle Drums or two Radars = one); the documented exception is Monkey Commerce, which stacks 3 times [wiki Commerce page] [trust: medium: no wiki page states the non-stacking rule outright].
- Discount ceiling: Business 10% (once) + Commerce 5% x3 = 25% (27% with Insider Trades); never applies to tier 4-5 upgrades, hero levels or Geraldo's shop [wiki] [trust: high].
- Call to Arms and Homeland Defense do not stack: since v57.0 CTA cannot activate while CTA or HD is active; HD can overwrite CTA but not an active HD [v57.0] [trust: high].
- Coverage: towers count if they are inside the circle; when you place a village the game highlights the towers it will buff (since v17.0) [trust: high]. Big towers (farms) at the edge are fiddly [v49.3].

**Crosspaths that matter**

| Build | Medium total | What the side path adds | When / why | Rating |
|---|---|---|---|---|
| 0-2-0 Radar | $3,450 | n/a | camo for a cluster | essential mid |
| 2-2-0 | $5,350 | Jungle Drums | the standard general village | consensus pick |
| 1-2-0 | $3,850 | radius 48 | cheaper, reaches more towers | budget |
| 0-2-2 | $4,450 | 15% discount | camo plus discounts in CHIMPS/budget games | strong value |
| 2-0-2 | $4,100 | Drums + discount | discount village next to a Radar village | good |
| 2-3-0 / 0-3-2 MIB | $12,850 / $11,950 | Drums / cheaper MIB via 2 Commerces | DDTs, freeze teams; CHIMPS uses discounts [v56.1] | late situational |
| 3-2-0 Primary Training | $6,150 | camo | Primary-heavy defenses [v55.2] | good |
| 4-2-0 Primary Mentoring | $8,650 | camo | Primaries with abilities [v57.0] | niche |
| 2-4-0 Call to Arms | $32,850 | Drums | budget Homeland, boss events, CHIMPS [v52.2] | strong |
| 2-5-0 Homeland | $72,850 | Drums | freeplay, bosses; no optimal crosspath [v57.0] | top late support |
| 2-0-3 Monkey Town | $14,100 | Drums | Bloon Trap income setups [v53.0] | income niche |
| 1-0-4 Monkey City | $15,600 | radius 58 | farm clusters; 1-0-4 preferred for range [v54.3] | farming core |
| Monkeyopolis | from $15,200 + $5,000 per farm | n/a | "Miniopolis" in boss events around R30 [v54.0] | boss niche |

**Range and key numbers**: range 40, 48 (1-x-x), 55 (4-x-x/5-x-x), 50 (0-x-4), 58 (1-x-4) [wiki stats, v46.2 page plus v51.0 notes] [trust: high]. Base buff +10% range. Footprint XL (r11) per towers.json stat sheet. Mega Ballista: 100 pierce, 10 damage +270 Ceramic/MOAB, cooldown 3 s (stats page and v46.0 notes; the main page text still says 2.5 s) [trust: high for 3 s].

**Buffs it wants / buffs it gives**: wants range buffs to cover more towers: Overclock (+10% village range), Ultraboost (+1.5% per stack), Bounty Hunter's Take Aim, another village's range buff [v54.3, v55.2] [trust: medium]. Gives everything above; Drums helps fast attackers and double-dippers (Engineer sentries) most and is weak for ability-based damage [v55.2]. MK: Flat Pack Buildings (-2%), Insider Trades, Inland Revenue Streams, To ARMS! (+3 s).

**Rating** (synthesized): Early D (no attack, $1,200); Mid S (Radar/Drums/discounts); Late S (MIB, CTA, Homeland); Bosses S (Homeland, Monkeyopolis, Monkey City); CHIMPS A (discounts, MIB, CTA). SEO tier list puts it S [trust: low].

**Recent patch changes (v54.0 to v57.4)**: no price or stat changes. v54.0: Monkey City/Monkeyopolis buff IMF and Monkey-Nomics ability cash; v54.0 bug removed free tiers from Mentoring/Expertise, fixed in v54.1. **v57.0**: CTA/Homeland activation rule above. **v57.1**: Primary Expertise panel shows pops again. **v57.2**: Monkeyopolis sacrifice ordering bug fix [high].

**Agent notes**: no aim; choose a spot where the circle covers 3+ planned attack towers, before placing them if it is a discount village (discount applies at purchase time). XL footprint: plan it early. CTA/Homeland are abilities to press before a hard wave. XP: Radar Scanner needs 2,500 XP (high for a tier 2), MIB 3,500, Jungle Drums 1,000, Monkey City 15,500 [wiki] [trust: high].

## Engineer Monkey (Support, $350, key L, range 40, land)

**In one line**: cheap nail-gun starter that becomes sentries, a foam utility, a trap income source, or the Overclock support.

**Why and when people build it**
- Early: base Engineer is "a stronger Dart Monkey" (faster, more pierce, pricier); Engineer + Dart starts work on single-lane maps (Blons) [v52.0] [trust: medium]. 0-0-3 Double Gun holds single-lane maps into the 20s and saves cash for an early hero like Churchill [v52.1] [trust: medium].
- Utility: 0-3-x Cleansing Foam removes Camo and Regrow and strips Lead layers in an aimed zone; good early-mid, too little pierce for dense camo rounds like R78 [v55.2] [trust: medium]. With Pin (0-3-2) the foam also slows non-blimps 50% for 2 s [wiki Pin] [trust: high].
- Income: Bloon Trap (0-x-4) is "excellent" from about R34 to R60 outside CHIMPS/Deflation, then falls off because pop cash drops sharply from R61 [v49.3] [trust: medium]. That window matches Medium games exactly [synthesized].
- Late: Overclock is its main use: +66.7% attack speed for one tower, full uptime on tier 4 (and lower) towers, ~44% average on tier 5; best for "few strong towers", and a pillar of farming (BRF/Central +80%) [v55.2] [trust: medium]. Ultraboost is mostly freeplay/boss tech [v52.2].
- Sentry path is "high power, low consistency" (random sentry spots) [v52.0]; Sentry Champion is weak unless buffed by CTA plus Jungle Drums [v56.3] [trust: medium].
- When NOT: Bloon Trap in CHIMPS (no income; weak defense); Overclock when the defense is many cheap towers; buff-heavy Engineers against Lych (it steals buffs) [wiki] [trust: medium].

**Strengths**: cheap, flexible; foam covers camo, regrow and lead at once; Overclock multiplies any carry; trap income. **Weaknesses**: base cannot hit Lead, frozen or Camo; sentries place randomly; foam pierce falls off; Overclock and trap need constant clicks.

**Paths at a glance**
- Path 1 Sentries: 1-0-0 Sentry Gun $500 (a sentry every 10 s, lasts 25 s, 2 pierce, range 45), 2-0-0 Faster Engineering $400 (every 5 s; also halves foam and trap cooldowns), 3-0-0 Sprockets $575 (doubles Engineer and sentry attack speed), 4-0-0 Sentry Expert $2,500 (Crushing, Boom, Cold, Energy sentries), 5-0-0 Sentry Champion $32,000 (0.06 s plasma sentries that explode on expiry) [wiki] [trust: high].
- Path 2 Support: 0-1-0 Larger Service Area $250 (range 40 -> 60; trap gets a target point), 0-2-0 Deconstruction $350 (+1 MOAB and Fortified damage), 0-3-0 Cleansing Foam $900, 0-4-0 Overclock $13,500 (ability, 45 s cooldown: target tower cooldown x0.6 for 60 s if tier 3 or lower, 45 s tier 4, 30 s tier 5 or a hero; Village +10% range; farms make more), 0-5-0 Ultraboost $72,000 (Overclock lasting 60 s on anything, plus permanent -4% cooldown per use, max 10 stacks (+66.7%), 35 s cooldown, 10 uses per round) [wiki] [trust: high].
- Path 3 Nails/Trap: 0-0-1 Oversize Nails $450 (+5 pierce, Shatter: pops frozen), 0-0-2 Pin $220 (1 s stun on non-blimps; the Pin and Strategy pages say it does not stun Ceramics, the mechanics text does not say so [unverified]), 0-0-3 Double Gun $450 (0.35 s attack), 0-0-4 Bloon Trap $3,600 (trap kills up to 500 RBE of non-blimp Bloons, +100% cash on collection), 0-0-5 XXXL Trap $45,000 (10,000 RBE, catches blimps except BAD and bosses, +200% cash) [wiki] [trust: high].

**Crosspaths that matter**

| Build | Medium total | What the side path adds | When / why | Rating |
|---|---|---|---|---|
| 0-0-3 Double Gun | $1,470 | n/a | cheapest early save-up on single lanes [v52.1] | good early |
| 1-0-1 | $1,300 | pierce for gun and sentries | efficient early sentry [v51.2] | ok |
| 3-0-2 Sprockets | $2,495 | sentries pin | better early group control than 2-0-3 [v52.2] | good early-mid |
| 4-0-2 / 4-2-0 Sentry Expert | $4,995 / $4,925 | pierce + pin / blimp damage | 4-0-2 mid-game; 4-2-0 if going Champion [v52.2] | mid ok |
| 5-0-1 Sentry Champion | $36,775 | pierce | needs CTA + Drums, Glue Strike [v56.3] | weak alone |
| 0-3-2 Cleansing Foam | $2,520 | slow via Pin | standard foam build, also late Super Ceramic slow [v55.2] | best utility build |
| 2-3-0 | $2,750 | faster foam, sentries | more reliable regrow removal [v55.2] | situational |
| 0-4-0 Overclock | $15,350 | none needed | crosspaths do not affect the ability [v55.2] | strong late |
| 0-5-0 Ultraboost | $87,350 | none needed | freeplay, bosses [v52.2]; Least Tiers boss events [Strategy page v51.2] | boss S |
| 0-1-4 Bloon Trap | $5,320 | movable trap, auto-collect | standard income build; aim near the entrance [v49.3] | best income build |
| 2-0-4 | $5,970 | faster traps | only if Engineer is behind an obstacle (sentries steal pops) [v49.3] | niche |
| 0-1-5 / 0-2-5 XXXL | $50,320 / $50,670 | reposition / fortified | after about R78 [wiki strategy v51.2] | late income |

**Range and key numbers**: range 40 (60 with Larger Service Area); footprint radius 7; base nails 3 pierce, 1 Sharp damage, 0.7 s [v55.1 stats] [trust: high]. Sentries: 0.95 s, 2 pierce, range 45 (49 with LSA); Champion sentries range 50. Cleansing Foam: 4x attack speed for 1 s at round start; pierce 14 with Overclock, 24 with Ultraboost. Overclock on farms: BRF 5 -> 9 crates [v55.2] [trust: high].

**Buffs it wants / buffs it gives**: sentry builds double-dip attack speed (faster deployment and faster sentries): Jungle Drums, Call to Arms, Homeland; debuffs Embrittlement and Glue Strike for Champion [v56.3, v55.2] [trust: medium]. Bloon Trap wants Monkey Town/City and Rubber to Gold placed before the trap; avoid infinite-range towers that pop Bloons first [v49.3]. Gives: Overclock/Ultraboost to carries (T-Rex, Orca, MOAB Domination in CHIMPS), farms and Monkey City; foam decamos for everyone downstream. MK: Vigilant Sentries, Thicker Foams (+3), Big Traps (+30 RBE).

**Rating** (synthesized): Early B (good starter on single lanes); Mid B (trap income R34-R60, foam utility); Late A (Overclock); Bosses S (Ultraboost/Overclock, traps; wiki v52.2 calls Ultraboost vital); CHIMPS B (Overclock on T4 carries; trap weak).

**Recent patch changes (v54.0 to v57.4)**
- v54.0: Overclock on heroes 60 s -> 30 s at all levels (Ultraboost still 60 s); Bloon Trap target point now survives loading; XXXL cash counting fix [high].
- v55.0: Paragon (Master Builder) $650,000 -> $600,000 and toned down [high].
- **v57.0: Bloon Trap rework**: trapped Bloons now pay normal pop cash immediately; collecting the full trap only pays the Engineer's bonus (+100%, or +200% XXXL). Same total for an unbuffed trap with half the cash earlier; it now gains less from income buffs than before, so the old "about 68% more under Monkey City" [v49.3] is outdated [high].
- **v57.1**: fixes so traps earn no bonus in Deflation and nothing from regrown Regrow Bloons [high]. No price changes.

**Agent notes**: Cleansing Foam needs a target point (aim it at the track just before your defense; off-track to save pierce for DDTs). Overclock: press the ability, then click the target tower, every 45 s; budget the clicks. Bloon Trap: click the full trap to collect unless 0-1-4 (auto after its cooldown); 0-1-4 needs Set Target near the entrance. Trap ignores Camo unless the Engineer had camo detection (e.g. Radar village) when it deployed. XP: Cleansing Foam 2,000, Bloon Trap 11,000, Overclock 14,000, Ultraboost 35,000, XXXL 40,000.

## Beast Handler (Support, $250, key I, range 20 (60 positioning range once upgraded), land; water beasts need water within 60)

**In one line**: handler that commands one or two beasts (fish, dinosaur, bird); beasts grow by merging other handlers' beasts into them.

**Why and when people build it**
- Wiki overall view: "performs exceptionally well in most stages of the game", many upgrades fill niches nothing else does, "top tier, especially in CHIMPS", at the cost of complexity and space [v55.2] [trust: medium]. Community opinion is split: some Steam players call it not worth the hassle versus simpler towers [Steam, undated] [trust: low].
- Early: Piranha + Microraptor (1-1-0, $585) is a solid opener [v52.2]. A Power 6 Barracuda (merged) wipes everything before MOABs except Lead and Camo, usually paired with a Power 6 Adasaurus (lead popping) [v50.0, v54.0] [trust: medium].
- Camo and stalling: 0-0-2 Horned Owl ($1,300) sees Camo and stalls Ceramics (picks up 3 at Power 6, useful vs the R40 MOAB's contents); its camo popping is weak, pair it with something reliable [wiki] [trust: medium].
- Mid: Giant Condor (0-0-4) is "one of the most potent support towers", above all on multi-lane maps (moves blimps into one lane); Power 17 (one merged Gyrfalcon) picks a second BFB [v52.2] [trust: medium]. Great White at Power 24 slows/kills blue MOABs (R40) [v57.4].
- Late: Power 64 T-Rex (Stomp stuns up to ZOMG/DDT, skips blimp layers) and Power 64 Orca (drags ZOMG/DDT); Pouakai at Power 84 "can hold its own up to R100 on most maps" with DDT slow and BAD damage support [v54.0, v48.0, v52.2] [trust: medium]. Megalodon outperforms M.A.D. vs bosses [v57.4].
- Map fit: water path needs water next to the track (Lotus Island, Bloody Puddles); land beasts want a bend; birds shine on multiple simultaneous lanes and crossing lanes [wiki] [trust: medium].
- When NOT: no water for path 1; little spare space (merging eats placement spots); when you cannot spare clicks for repositioning; Alchemist-centred builds (it cannot receive Alchemist buffs, and Chinooks cannot move it) [wiki] [trust: high].

**Strengths**: cheap strong early beasts; lead, camo and blimp grabbing in one tower family; T4/T5 beasts are among the most cost-efficient late towers; ignores line of sight. **Weaknesses**: micro (reposition, reticles, merges); water/land/track requirements; Great White/Orca/Megalodon downtime between grabs; T5 needs four tier 4 handlers; birds chase and leak fast DDTs without slows.

**Mechanics: merging, carrying, dragging**
- Beast Power: each tier has a base and max (T2 3-6, T3 8-24, T4 16-64, T5 36-132); merging a beast of the same path and same or lower tier adds its power to the target; irreversible except that selling the target returns contributors, and selling a contributor removes its power. Tier 5 requires a Power 64 tier 4 (three extra merged T4s) [wiki] [trust: high].
- T3 beasts are the most cost-efficient power source; T4 merges are inefficient except near a T5 save-up [v55.2] [trust: medium].
- One handler can hold two beasts by crosspathing (e.g. 2-2-0 Barracuda + Adasaurus); both share one targeting priority [wiki] [trust: high].
- Carry: birds grab Bloons past the drop-off reticle and fly them back to it (Bloons before the reticle are only scratched); Gyrfalcon cannot grab Ceramics, Owl grabs up to 3, Eagle many, Condor MOAB/BFB (DDT if lead is handled), Pouakai up to ZOMG. Drag: Great White drags what it one-shots into the water, Orca drags MOAB/BFB (ZOMG/DDT at Power 64), Megalodon even the BAD (30 s max) [wiki] [trust: high].

**Paths at a glance**
- Path 1 Water: 1-0-0 Piranha $160 (water within 60 required; 1 pierce, 0.6 s, range 25), 2-0-0 Barracuda $810 (4-12 pierce, knockback, range 35), 3-0-0 Great White $2,010 (latch and thrash, pops Lead), 4-0-0 Orca $12,500, 5-0-0 Megalodon $45,000 [wiki] [trust: high].
- Path 2 Land: 0-1-0 Microraptor $175 (5 pierce, range 20), 0-2-0 Adasaurus $830 (Normal damage: pops Lead), 0-3-0 Velociraptor $2,065 (1.5x damage to stunned, +4 Ceramic), 0-4-0 Tyrannosaurus Rex $9,500 (Stomp: 100-radius stun incl. blimps up to ZOMG/DDT, 40 s cooldown, 19 s at max power), 0-5-0 Giganotosaurus $60,000 (screen-wide Stomp) [wiki] [trust: high].
- Path 3 Air: 0-0-1 Gyrfalcon $190 (track in range 60 required), 0-0-2 Horned Owl $860 (Camo), 0-0-3 Golden Eagle $2,120 (30-90 pierce; grabs a MOAB at Power 24), 0-0-4 Giant Condor $9,000 (+11 MOAB damage), 0-0-5 Pouakai $30,000 (Normal damage, grabs ZOMG) [wiki] [trust: high].

**Crosspaths and merge builds that matter**

| Build | Medium total | What the side path adds | When / why | Rating |
|---|---|---|---|---|
| 1-1-0 | $585 | second beast | opener with water nearby [v52.2] | good start |
| 2-2-0 (merge to Power 6) | $2,225 per handler | Adasaurus lead | early-mid carry pair [v50.0] | strong early |
| 0-0-2 Horned Owl | $1,300 | n/a | camo plus Ceramic stall [wiki] | good utility |
| 0-2-2 | $2,305 | lead beast plus camo bird | covers lead and camo in one tower [synthesized from wiki crosspath note] | budget utility |
| Great White Power 24 | $3,230 + 2 more GWs | n/a | R40 MOAB, blue MOAB kills [v57.4] | ok |
| Condor Power 17 | $12,420 + $440 Gyrfalcon = $12,860 | n/a | multi-lane blimp control [v52.2] | top support |
| T-Rex Power 64 | $12,820 + 6 Velociraptors ($19,920) = $32,740 | n/a | late Super Ceramics, layer skip [v54.0] | strong late |
| Orca Power 64 | $15,730 + 6 Great Whites ($19,380) = $35,110 | n/a | water maps; full-uptime Overclock target [v48.0, outdated] | strong late |
| Pouakai Power 84 | $42,420 + 3 Condors ($37,260) = $79,680 | n/a | trivialises pre-BAD rounds [v52.2] | top T5 |
| Megalodon Power 84 | $60,730 + 3 Orcas ($47,190) = $107,920 | n/a | bosses, freeplay; not CHIMPS [v57.4] | boss S |
| Giganotosaurus Power 84 | $72,820 + 3 T-Rexes ($38,460) = $111,280 | n/a | CHIMPS layer skipping; outclassed by Megalodon on bosses [v53.1] | ok |

Crosspaths rarely matter for a single beast; they buy a second, independent beast [v55.2] [trust: medium].

**Range and key numbers**: handler 20 at base, 60 once upgraded (where beasts can be placed); beast ranges 25/35/40/50/60 (water), 20/20/24/30/50 (land); footprint handler r7, beasts r2 [v55.2 stats] [trust: high]. Piranha range: main text 25, stats table 30 (conflict; 25 matches v54.0 notes). Reposition cooldown 2 s (fish and dino independent) [wiki update history] [trust: high]. T-Rex Power 64: 60 damage, 45 pierce, bites 0.66 s; Giganotosaurus 500-2,000 damage.

**Buffs it wants / buffs it gives**: Overclock (full uptime on T4 Orca/T-Rex) and Jungle Drums; stun supports (Relentless Glue, Pin-style stuns) for raptor/T-Rex 1.5x stunned bonus; slows for birds vs DDTs (Relentless Glue, Bloon Sabotage); cleanup behind Orca/Megalodon downtime (Perma-Spike, Symphonic Resonance) [wiki strategies] [trust: medium]. No Alchemist buffs. Gives: crowd control (stun, knockback, grabbing, lane-changing) that lets other towers hit more. No beast-specific MK.

**Rating** (synthesized from wiki v55.2 "top tier especially in CHIMPS" and per-upgrade text): Early A; Mid A (Condor, T-Rex); Late A; Bosses A (Megalodon S); CHIMPS S. Community split [low].

**Recent patch changes (v54.0 to v57.4)**
- v54.0: Piranha range 20 -> 25, Barracuda 30 -> 35; land path nerfs: Adasaurus max damage 6 -> 4 (+1 Ceramic), Velociraptor max damage 24 -> 12 (+4 Ceramic), T-Rex max damage 78 -> 60 and max pierce 55 -> 45 (+5 Ceramic). v54.1: Velociraptor max damage back up to 16. v54.2: Barracuda crosspath range bug fixed [high].
- v56.0: stunned bonus is now 1.5x base damage for Velociraptor, T-Rex and Giganotosaurus; Giganotosaurus base damage 750 -> 500 but merge scaling up (mid power 1,150 -> 1,250), pierce down (33-83); buying T5 no longer shortens the Stomp cooldown [high].
- v57.0-v57.4: none found (only a joke note about dinos). No price changes.

**Agent notes**: already unlocked on the Apple Arcade account (low tower XP, so high tiers may still be locked); on a new account it unlocks through the Gift Box at 3,000,000 pops, never through the paid Shop pack [wiki] [trust: high]. Each beast is auto-placed on purchase; moving it means selecting the handler and clicking a point within 60 (2 s cooldown). Birds need a drop-off reticle placed on the track near a lane start. Merging means choosing a target handler (exact UI unverified). Piranha cannot be bought without water within 60; Gyrfalcon needs track within 60. XP: T4 4,250-5,500 (cheap), T5 90,000-110,000 (likely locked for a new account).

## Sources (all retrieved 2026-11-02)

- https://www.bloonswiki.com/Banana_Farm_(BTD6) : mechanics, income tables with and without MK, all prices, sell table, Strategy (unversioned).
- https://www.bloonswiki.com/Spike_Factory_(BTD6) and https://www.bloonswiki.com/Stats:Spike_Factory_(BTD6) : mechanics, prices, Strategy v55.2, stats v55.1.
- https://www.bloonswiki.com/Monkey_Village_(BTD6) and https://www.bloonswiki.com/Stats:Monkey_Village_(BTD6) : mechanics, prices, ranges (stats v46.2).
- https://www.bloonswiki.com/Engineer_Monkey_(BTD6), https://www.bloonswiki.com/Stats:Engineer_Monkey_(BTD6), https://www.bloonswiki.com/Strategy:Engineer_Monkey_(BTD6) : mechanics, stats v55.1, in-depth strategy v51.2.
- https://www.bloonswiki.com/Beast_Handler_(BTD6) and https://www.bloonswiki.com/Stats:Beast_Handler_(BTD6) : Beast Power, merging, upgrades, Strategy v55.2, stats v55.2, unlock method.
- Update_history pages for all five towers (https://www.bloonswiki.com/Update_history:<Tower>_(BTD6)) : changes v54.0 to v57.1.
- https://www.bloonswiki.com/Version_54.0 through Version_57.4 : patch notes (Bloon Trap rework v57.0, CTA rule v57.0, MK discount fix v57.0, Monkeyopolis fix v57.2).
- Upgrade pages for every tier 3-5 (local digest of their Strategy sections, versions 48.0 to 57.4 as tagged), e.g. https://www.bloonswiki.com/Overclock_(BTD6) (duration by tier, farm tables v55.2), https://www.bloonswiki.com/Perma-Spike_(BTD6) (v56.3), https://www.bloonswiki.com/Monkey_Bank_(BTD6) (v50.2), https://www.bloonswiki.com/Marketplace_(BTD6) (v55.2).
- https://www.bloonswiki.com/Jungle_Drums_(BTD6) (v55.2), https://www.bloonswiki.com/Radar_Scanner_(BTD6) (v55.2, buy from R42), https://www.bloonswiki.com/Monkey_Commerce_(BTD6) (v56.1, break-even table), https://www.bloonswiki.com/Monkey_Business_(BTD6), https://www.bloonswiki.com/Bigger_Radius_(BTD6), https://www.bloonswiki.com/Grow_Blocker_(BTD6) : village details and highlight-on-place (v17.0).
- https://www.bloonswiki.com/EZ_Collect_(BTD6) (pointer radius 50/75, v56.3), https://www.bloonswiki.com/Banana_Salvage_(BTD6), https://www.bloonswiki.com/Valuable_Bananas_(BTD6), https://www.bloonswiki.com/Greater_Production_(BTD6) (v56.3) : farm low tiers.
- https://www.bloonswiki.com/White_Hot_Spikes_(BTD6) (v51.2), https://www.bloonswiki.com/Smart_Spikes_(BTD6) (v52.1, targeting modes), https://www.bloonswiki.com/Sentry_Gun_(BTD6) (v51.2), https://www.bloonswiki.com/Pin_(BTD6) : low-tier strategy.
- https://www.bloonswiki.com/Horned_Owl, /Adasaurus, /Barracuda, /Gyrfalcon, /Microraptor, /Piranha : Beast Handler low tiers (v50.0 to v54.0).
- https://www.bloonswiki.com/List_of_attack_cooldown_multipliers_in_BTD6 : buffs multiply.
- /home/user/assisted-btd6/memory/semantic/towers.json : Medium prices (~v56; all matched the wiki for these five towers), footprints (Farm XXL 30x30, Village r11).
- /home/user/assisted-btd6/memory/semantic/lessons.md L004 (hover collects on BTD6+), L045 (Marketplace early on Hard).
- https://kiwix.lema.org/wikihow_en_maxi_2023-03/Bloons-TD-6-Strategy (2023) and https://sarahs-btd6-site.onrender.com/docs/towers/village (undated, "under construction") : 2-2-0 as the general village [trust: medium/low].
- https://steamcommunity.com/app/960090/discussions/0/5796736618332385421 (undated) : Beast Handler "not worth it" opinions [trust: low].
- https://vintagevinylnews.com/bloons-td-6-tier-list/ ("July 2026", claims v51.2): Spike and Village in S tier; SEO filler [trust: low].

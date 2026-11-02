Purpose: every Monkey Knowledge (MK) point in BTD6 - what it does, where it sits in its tree, what it needs - and which ones change what the agent sees, pays and keeps (cash, prices, free towers, lives, extra buttons), so it reads the screen correctly instead of being surprised.

Note: these are reference notes to check against real play. The agent's own confirmed lessons (lessons.md) outrank anything here. Tags: [version or date the source states, or "version unstated"] and [trust: high / medium / low]. High = Ninja Kiwi text (the in-game description, or patch notes as transcribed on the Bloons Wiki) or seen in this account's own game; medium = Bloons Wiki mechanic pages (numbers measured by wiki editors, not in the in-game text); low = computed here, or one unchecked claim. Current game is about v57 (Steam 57.0 came out 2026-10-06). BTD6+ (this account, Apple Arcade) gets updates later and sometimes skips them; the wiki's BTD6+ page lists 55.1 as its latest update (that page may be stale), so v56-v57 changes below may not be in this account's build yet.

Which nodes this account owns: `accounts/apple-arcade-plus/profile.md` (counts per tree; individual nodes are read off the game screen separately). Section 3 lists only effects seen in play.

Sources (retrieved 2026-11-01):
- https://www.bloonswiki.com/Monkey_Knowledge_(BTD6) (raw wikitext; strategy section marked v57.0)
- Bloons Wiki Cargo table `btd6_mk` via https://www.bloonswiki.com/Special:CargoExport (all 134 points: name, in-game description, tree, Monkey Money cost, points gate, prerequisites, version added)
- Bloons Wiki Cargo table `btd6_changes` (per-point patch history transcribed from Ninja Kiwi patch notes, v1.7 to v57.0)
- The 134 individual point pages, e.g. https://www.bloonswiki.com/More_Cash , https://www.bloonswiki.com/Military_Conscription , https://www.bloonswiki.com/Advanced_Logistics , https://www.bloonswiki.com/Mana_Shield_(BTD6) (raw wikitext; exact numbers and price tables)
- https://www.bloonswiki.com/Monkey_Knowledge_Point and the `btd6_achievements` Cargo table (how points are earned)
- https://www.bloonswiki.com/Update_history:Bloons_TD_6/Version_57.0 (2026-10-06) and https://www.bloonswiki.com/Update_history:Bloons_TD_6/Version_56.0 (2026-08-04)
- https://www.bloonswiki.com/Bloons_TD_6%2B (BTD6+ differences), https://www.bloonswiki.com/Military_Only , https://www.bloonswiki.com/Heli_Pilot_(BTD6) , and the Desperado, Skywarden, Mermonkey and Beast Handler pages
- `towers.json` in this folder (CyberQuincy costs.json, ~v56) for base prices and upgrade codes
- This account's game 1 screenshots: `memory/episodic/2026-11-01-180606-monkey-meadow-medium/moments/01-*.jpg` (round 1 tower panel) and `04-*.jpg` (round 52 panel), plus that game's journal.md
- Not used: bloons.fandom.com (older wiki) refused the fetch (HTTP 402/403), so nothing here is cross-checked against it.

Code reading: `a-b-c` = upgrade tiers on paths 1-2-3. Prices are Medium unless an Easy price is given. "->" means before -> after.

## 1. How Monkey Knowledge works

- **What it is**: permanent account upgrades bought in the Monkey Knowledge menu from the home screen. 134 points in six trees: Primary 32, Military 30, Magic 22, Support 22, Heroes 13, Powers 15. Most buff one tower or upgrade; a few change the game itself (starting cash, MOAB health, free towers, a lives shield). [v57] [trust: high]
- **Earning points**: one Knowledge Point per player level from level 30 (wiki: except levels 33 and 36), plus 15 from achievements: 2TC 2, Bloons Master 1, Superior Bloons Master 2, Ultimate Bloons Master 4, Sapper 1, Monkey Philanthropist 1, All for one and one for one 1, Rising star 1, Mid Season 1, A year in the making 1. 138 can be earned without paying, 4 more than the 134 points. The shop's "Knowledge Unlocked" purchase does not exist in BTD6+ (no shop). Several of those achievements need CHIMPS, races or co-op; races are off-limits for this agent. [version unstated] [trust: medium]
- **Cost**: each point costs 1 Knowledge Point. Tier 4 and deeper also cost Monkey Money the first time (since v15). All 134 together cost 33,750 MM (Primary 7,750, Military 9,250, Magic 4,500, Support 6,250, Heroes 3,250, Powers 2,750). The agent never spends MM; Jack unlocks points. [v15] [trust: high]
- **Tiers and gates**: each tree has six tiers, top to bottom. Tiers 1-2 need only the arrow(s) into them. Tier 3 and deeper also need a number of points already invested in that same tree (the older fandom wiki words it as points invested "above the requirement line"):

| Tier | Primary | Military | Magic | Support | Heroes | Powers |
|---|---|---|---|---|---|---|
| 3 | 5 pts | 4 | 4 | 3 | 3 | 3 |
| 4 | 8 pts + 250 MM | 8 + 250 | 4 + 250 | 3 + 250 | 3 + 250 | 3 + 250 |
| 5 | 10 + 500 | 8 + 500 | 8 + 500 | 8 + 500 | 8 + 500 | 3 + 500 |
| 6 | 10 + 1,000 | 14 + 1,000 | 8 + 1,000 | 14 + 1,000 | 8 + 1,000 | 10 + 1,000 |

  [v57] [trust: high]
- **Prerequisites**: arrows from earlier points. Some points have two or three arrows in (More Cash, Mega Mauler, Big Bloon Sabotage, Tiny Tornadoes and others); whether one arrow is enough or all are needed is not confirmed. [trust: low]
- **Respec**: 2,000 MM per use (Jack's call, never the agent's). Refunds every Knowledge Point in all six trees; MM already paid stays invested, so re-buying a tier 4+ point later costs only the Knowledge Point. Respec exists since v4. [v15] [trust: high]
- **Toggling**: the MK menu has a free switch that turns all MK off and on (since v2). Since v57 each point can also be toggled on its own, and the home-screen MK indicator can show "partly on". The MK set is locked into a game when that game is created (v32), so toggling later does not change a saved game. v57 also put quick MK toggles on the Boss Challenge menu. Toggling is a settings change: the agent does not do it, Jack does. [v57] [trust: high]
- **Where MK is off or reduced**: all MK is off in CHIMPS (including Mo' Monkey Money) and under some challenge rules. Mana Shield is off on Impoppable. More Cash is halved in Half Cash. [version unstated] [trust: high]
- **Co-op**: More Cash is split evenly between players if at least one player has it on. Come On Everybody! and Emergency Unlock work per player, on that player's own towers. `coop.md`'s claim that one player's MK applies to everyone is still unverified. [version unstated] [trust: medium]
- **Newer towers**: no point is specific to Beast Handler (Support, v36), Mermonkey (Magic, v44), Desperado (Primary, v49) or Skywarden (Magic, v56); each gets its class-wide and all-tower points. Desperado gets Increased Lifespan (not in the in-game text) but lost Extra Dart Pops in v54 (bug fix). Skywarden gained Lingering Magic in v56 and gets Hot Magic. Big Bloon Sabotage raises the rounds where path 1 Beast Handlers can still instakill blimps; Door Gunner cannot carry Beast Handlers. [v56] [trust: medium]

## 2. The trees, point by point

Legend: Tier "1-2" = no points gate. Needs = the arrow(s) into the point ("-" = a starting point with no arrow). Flat dollar discounts apply after the difficulty multiplier (wiki), so they are the same dollars on Easy and Medium; v57 fixed a bug in how these were calculated outside Medium (the patch note does not say how they were wrong).

### Primary (32 points)

| Point | Tier | Needs | Effect | Tags |
|---|---|---|---|---|
| Extra Dart Pops | 1-2 | - | Dart Monkey +1 pierce on all attacks. v54: no longer applies to Desperado (bug fix) | [v54] [trust: high] |
| Crossbow Reach | 1-2 | Extra Dart Pops | Crossbow (0-0-3), Sharp Shooter, Crossbow Master +3 range; not the Apex Plasma Master paragon | [version unstated] [trust: medium] |
| Increased Lifespan | 1-2 | - | +15% projectile lifespan for Dart, Bomb, Tack, Glue and (not in the text) Desperado | [version unstated] [trust: medium] |
| Cheap 'Rangs | 1-2 | Increased Lifespan | Boomerang Monkey placement -$50: Easy $270 -> $220, Medium $315 -> $265 | [v57 fix] [trust: high] |
| Fraggy Frags | 1-2 | Increased Lifespan | Frag Bombs (0-0-2) +2 frags per shot; not Cluster Bombs' clusters | [version unstated] [trust: high] |
| Fast Tack Attacks | 1-2 | - | Tack Shooter attack cooldown -8% (~8.7% faster) | [version unstated] [trust: high] |
| Hard Tacks | 1-2 | Fast Tack Attacks | Tack Shooter attacks can pop Frozen bloons (damage type unchanged) | [version unstated] [trust: high] |
| Fast Glue | 1-2 | Fast Tack Attacks | Glue Gunner attack cooldown -10% (~11% faster) | [version unstated] [trust: high] |
| Poppy Blades | 1-2 | Hard Tacks | Blade Shooter (0-3-0) main blades +2 pierce; not the Maelstrom ability blades | [version unstated] [trust: high] |
| 4 and 4 | 3 | Crossbow Reach | Triple Shot (0-3-0), Super / Plasma Monkey Fan Club and Apex Plasma Master fire 4 darts instead of 3 every 4th shot | [v38] [trust: high] |
| Force vs Force | 3 | Crossbow Reach | Juggernaut (4-0-0), Ultra-Juggernaut, Apex Plasma Master +2 damage to MOAB-class | [version unstated] [trust: high] |
| Big Inferno | 3 | Poppy Blades | Inferno Ring (5-0-0) range and burst radius +3 | [version unstated] [trust: medium] |
| Icy Chill | 3 | Hard Tacks | Ice Monkey range and freeze radius +3 | [version unstated] [trust: medium] |
| More Splatty Glue | 3 | Fast Glue | Glue Splatter (0-2-0) hits 2 more bloons per shot | [v45 text] [trust: high] |
| Budget Clusters | 3 | Fraggy Frags | Cluster Bombs (0-0-3) -$100. The base price has been $700 Medium since v47.0 (the wiki MK table still says $800), so about $600 Medium and $495 Easy with it; check the upgrade panel | [corrected 2026-11-02 from Bomb update history] [trust: medium] |
| Extra Bounce | 3 | Cheap 'Rangs | Glaive Ricochet (3-0-0) and up +30 pierce (15 -> 45; M.O.A.R. Glaives 60 -> 90). v57: no longer on the Glaive Dominus orbit glaives | [v57] [trust: high] |
| Recurring 'Rangs | 3 | Extra Bounce | Boomerangs that come back fly a second loop (same projectile, same pierce, no re-hits); not Glaive Ricochet and up. Replaced Ambidextrous 'Rangs in v22 | [v22] [trust: high] |
| Master Double Cross | 4 | 4 and 4 | Allows two Crossbow Masters (0-0-5) at once | [v53] [trust: high] |
| Aviation Grade Glue | 4 | More Splatty Glue | MOAB Glue (0-0-3) and up slow MOAB-class by 45% instead of 37.5% | [version unstated] [trust: medium] |
| Hard Press | 4 | Extra Bounce | MOAB Press (0-0-4) and up push MOAB-class back 30% further | [version unstated] [trust: high] |
| So... Cold... | 4 | Icy Chill | Permafrost (1-0-0) slow becomes 60% (bloons move at 40% speed) | [version unstated] [trust: high] |
| Mega Mauler | 4 | Aviation Grade Glue, Hard Press | MOAB Mauler (0-3-0) and up +2 MOAB damage; not frags, the Assassin / Eliminator abilities or the paragon | [version unstated] [trust: medium] |
| Come On Everybody! | 5 | Master Double Cross | If all your Primary towers are below tier 3, they attack ~5% faster. If all are tier 3-4, their upgrades cost 5% less. Mixed tiers or any Primary tier 5: no bonus | [added v15] [trust: high] |
| Long Turbo | 5 | Hard Press | Turbo Charge (0-4-0) ability 10s -> 15s; Perma Charge 15s -> 20s | [version unstated] [trust: high] |
| Bionic Augmentation | 5 | Long Turbo | Boomerangs detect camo while the Turbo / Perma Charge ability is running | [added v30] [trust: high] |
| Cheaper Solution | 5 | Aviation Grade Glue | Bloon Liquefier (4-0-0) -$1,000: Easy $4,250 -> $3,250, Medium $5,000 -> $4,000 | [v57 fix] [trust: high] |
| Hypothermia | 5 | So... Cold... | Snowstorm (0-4-0) ability freeze 6s -> 7s; Absolute Zero 10s -> 11s | [v25] [trust: high] |
| Big Cryo Blast | 5 | So... Cold... | Cryo Cannon (0-0-3) and up blast radius +12% | [version unstated] [trust: medium] |
| Violent Impact | 5 | Budget Clusters | Bloon Impact (4-0-0) stun 1.4s -> 1.75s | [version unstated] [trust: high] |
| Bonus Monkey! | 6 | Come On Everybody! | 1 free Dart Monkey each game. Only one free tower per game: placing it removes the free Glue Gunner | [seen 2026-11-01] [trust: high] |
| Bonus Glue Gunner | 6 | Cheaper Solution | 1 free Glue Gunner each game, same one-free-tower rule (saves $225 on Medium vs $200 for the Dart) | [added v30] [trust: high] |
| More Cash | 6 | Bonus Glue Gunner, Bonus Monkey! | Starting cash +$200 on every difficulty ($650 -> $850); Half Cash $325 -> $425; Deflation $20,200 | [seen 2026-11-01] [trust: high] |

### Military (30 points)

| Point | Tier | Needs | Effect | Tags |
|---|---|---|---|---|
| Elite Military Training | 1-2 | - | One-off +1,000 tower XP to every Military tower on first unlock; Military towers earn XP 5% faster | [version unstated] [trust: medium] |
| Ceramic Shock | 1-2 | Elite Military Training | Sniper hits slow Ceramic bloons by 70% for 0.6s; does not slow MOAB-class (v1.7 fix) | [version unstated] [trust: medium] |
| Emergency Unlock | 1-2 | - | Ability button: snaps all your Dartling Gunners to Normal targeting and +50% swivel speed for 15s; 15s cooldown. The button shows only while one of your Dartlings is not on Normal | [added v22] [trust: medium] |
| Naval Upgrades | 1-2 | - | Buccaneer and Sub +1 pierce on every attack, including Grape Shot grapes and Airburst Darts splits | [v4] [trust: high] |
| Big Bunch | 1-2 | Naval Upgrades | Grape Shot (0-1-0) fires 6 grapes instead of 5 (7 with Double Shot); not the Carrier planes | [version unstated] [trust: high] |
| Airforce Upgrades | 1-2 | - | Ace and Heli at tier 3 or higher +1 pierce. Before v49 it applied at every tier (text changed v41, nerf live v49) | [v49] [trust: high] |
| Accelerated Aerodarts | 1-2 | Airforce Upgrades | Ace darts fly 50% faster; Neva-Miss, Spectre and Flying Fortress darts turn 20% faster (v9). v57: also Goliath Doomship front darts | [v57] [trust: medium] |
| Extra Burny Stuff | 3 | - | Mortar Burny Stuff (0-0-2) and Blooncineration burn ticks 0.25s faster (v28: was 0.5s) | [added v6] [trust: high] |
| Breaking Ballistic | 3 | Naval Upgrades | Ballistic Missile (0-3-0) and up +1 Ceramic damage | [version unstated] [trust: medium] |
| Faster Takedowns | 3 | Big Bunch | Monkey Pirates (0-4-0), Pirate Lord, Navarch ability cooldown -5s | [version unstated] [trust: high] |
| Cheaper Maiming | 3 | Ceramic Shock | Maim MOAB (4-0-0) -$1,000 on Medium: $6,300 -> $5,300 (seen in game in the Ezili Medium game). Easy is $5,355 without it, so about $4,355-$4,505 with it (unverified whether the discount scales) | [corrected 2026-11-02] [trust: high for Medium] |
| Gorgon Storm | 3 | Emergency Unlock | Rocket Storm (0-4-0) ability rockets stun bloons 0.5s and MOAB-class 0.1s (v29: was 0.5s); never BADs (v56 fix) | [added v22] [trust: high] |
| Rapid Razors | 3 | Airforce Upgrades | Razor Rotors (3-0-0) attack cooldown 0.45s -> 0.3s | [version unstated] [trust: medium] |
| Targeted Pineapples | 3 | Accelerated Aerodarts | Exploding Pineapple (0-1-0) drops only over the track; the wiki says this can mean fewer pineapples on maps with little track | [version unstated] [trust: high] |
| Quad Burst | 4 | Breaking Ballistic | Airburst Darts (0-0-2) split into 4 instead of 3 | [version unstated] [trust: high] |
| Trade Agreements | 4 | Faster Takedowns | Merchantman (0-0-3) and up, including Navarch, +$20 per round | [version unstated] [trust: high] |
| Paint Stripper | 4 | Extra Burny Stuff | Shattering Shells (0-0-4) strip Fortification from DDTs (v33) | [added v6] [trust: high] |
| Gun Coolant | 4 | Targeted Pineapples | Ace attack cooldown -10% (~11% faster) | [version unstated] [trust: high] |
| Cross the Streams | 4 | Gorgon Storm | Where Plasma Accelerator (4-0-0) / Ray of Doom beams cross: plasma pools, 3 damage, 8 pierce, hit every bloon type including camo, plus a 1-per-2s burn; last up to 7s (v44 buff). Wiki: adds lag in freeplay | [added v22] [trust: medium] |
| Flanking Maneuvers | 5 | Quad Burst, Trade Agreements | Sniper, Sub and Buccaneer (and their paragons) attack ~11% faster (cooldown -10%) while set to Last targeting; not Carrier planes | [added v22] [trust: high] |
| Charged Chinooks | 5 | Rapid Razors | Support Chinook (0-4-0) and Special Poperations crates +25%: Chinook 10 lives / $1,550 -> 12 / $1,938; Spec Ops 25 / $4,500 -> 31 / $5,625 | [version unstated] [trust: medium] |
| Budget Battery | 5 | Paint Stripper | Artillery Battery (0-4-0) -$600 | [v57 fix] [trust: high] |
| Master Defender | 5 | Cheaper Maiming | Elite Defender (0-0-5) passive cooldown 10s -> 5s (the in-game text says "no cooldown"; see Source conflicts) | [version unstated] [trust: medium] |
| Aeronautic Subsidy | 5 | Gun Coolant | Ace tier 5s (Sky Shredder, Tsar Bomba, Flying Fortress) cost 10% less | [version unstated] [trust: high] |
| Wingmonkey | 5 | Aeronautic Subsidy | Adds an Ace targeting option "Wingmonkey": Aces chase the bloons nearest the exit in groups of three, flight speed capped at 60 | [added v15] [trust: medium] |
| Military Conscription | 6 | Trade Agreements | The first Military tower placed each game costs 33% less (in-game text: "two thirds the normal"). Adds to Advanced Logistics for 38% off. First unlock also gives Military towers +1,000 XP. v17: was 50% | [seen 2026-11-01] [trust: high] |
| Door Gunner | 6 | Charged Chinooks | Special Poperations (0-5-0) ability: pick up one tier 4-or-lower tower and carry it while it keeps attacking; shares the Redeploy cooldown. Cannot carry tier 5s, heroes, Aces, Helis, Farms, Villages, Beast Handlers | [added v17] [trust: medium] |
| Sub Admiral | 6 | Flanking Maneuvers | Sub Commander (0-0-5) buff reaches every Sub on the map | [v51.2] [trust: high] |
| Advanced Logistics | 6 | Aeronautic Subsidy, Door Gunner | Every Military tower's placement price -5% (upgrades unchanged). Medium: Sniper $330, Sub $310, Buccaneer $380, Ace $760, Heli $1,425, Mortar $570, Dartling $810. Easy: $285, $260, $325, $645, $1,210, $485, $685 | [version unstated] [trust: high; Heli prices computed, trust: low] |
| Big Bloon Sabotage | 6 | Sub Admiral, Master Defender | Every MOAB-class bloon (children too) spawns with 10% less health; Boss Bloons excluded | [version unstated] [trust: medium] |

### Magic (22 points)

| Point | Tier | Needs | Effect | Tags |
|---|---|---|---|---|
| Magic Tricks | 1-2 | - | Guided Magic (1-0-0) and Intense Magic (0-0-1) -$25 each: Medium $150 -> $125 and $300 -> $275 | [v57 fix] [trust: high] |
| Speedy Brewing | 1-2 | Magic Tricks | Alchemist attack and potion cooldown -5% (~5.3% faster) | [version unstated] [trust: high] |
| Mo' Monkey Money | 1-2 | Speedy Brewing | +10% Monkey Money from game wins (solo and co-op, rounded down) and Daily Challenges; not other events | [version unstated] [trust: high] |
| Lingering Magic | 1-2 | - | +20% projectile lifespan for Wizard, Super Monkey, Skywarden, Druid. v56: Skywarden added, Ninja removed | [v56] [trust: high] |
| Hot Magic | 1-2 | Lingering Magic | Magic towers can pop Frozen bloons (Super Monkeys outside path 1 (Laser Blasts and up), Tech Terror and Dark Champion, Ninjas, Druids without Hard Thorns, Skywardens without Storm's Pulse) | [v39] [trust: medium] |
| SUPER Range | 1-2 | - | Super Range (0-1-0) and up +3 range | [version unstated] [trust: medium] |
| Heavy Knockback | 1-2 | SUPER Range | Knockback (0-0-1) pushes 5% harder | [version unstated] [trust: medium] |
| Cheaper Doubles | 1-2 | SUPER Range | Ninja Double Shot (3-0-0) -$100 | [v57 fix] [trust: high] |
| Diversion Tactics | 3 | Cheaper Doubles | Distraction (0-1-0) chance +2.5 points (shuriken 15% -> 17.5%) | [version unstated] [trust: medium] |
| Flame Jet | 3 | Magic Tricks, Hot Magic | Dragon's Breath (0-3-0) flames fly 50% faster | [version unstated] [trust: medium] |
| Strike Down the False | 3 | Heavy Knockback | Sun Avatar (3-0-0) and up can pop Purple bloons | [version unstated] [trust: high] |
| Strong Tonic | 3 | Speedy Brewing | Transforming Tonic (0-4-0) and Total Transformation abilities 20s -> 24s | [version unstated] [trust: high] |
| Warm Oak | 3 | Hot Magic | Heart of Oak (0-2-0) -$100 | [v57 fix] [trust: high] |
| Acid Stability | 4 | Strong Tonic | Acid Pool (0-0-2) pools last 5s longer; the wiki says they can steal Rubber to Gold income | [version unstated] [trust: high] |
| Arcane Impale | 4 | Flame Jet | Arcane Spike (4-0-0) and Archmage +1 Ceramic and +1 MOAB damage | [version unstated] [trust: medium] |
| Cold Front | 4 | Warm Oak | Ball Lightning (4-0-0) forked bolts also freeze (v39 rework) | [v39] [trust: high] |
| X-ray Ultra | 4 | Strike Down the False | Ultravision (0-0-2) Supers see and shoot through line-of-sight blockers (this is not camo detection) | [added v30] [trust: high] |
| Deadly Tranquility | 5 | Diversion Tactics | One more projectile per multi-shot: Bloonjitsu (4-0-0) 6 shurikens, Grandmaster Ninja 9, Ascended Shadow 9 | [version unstated] [trust: high] |
| There Can Be Only One | 5 | X-ray Ultra | Allows the Vengeful True Sun God | [added v3] [trust: high] |
| Vine Rupture | 5 | Cold Front | Spirit of the Forest (0-5-0) ability bursts its track vines: 150 damage, 60 pierce, stun 7s (MOAB-class 3s), no Lead without Hard Thorns; 60s cooldown | [added v17] [trust: medium] |
| Mana Shield | 6 | Arcane Impale | A shield that soaks up to 25 leaked lives; it refills (wiki: 5 per round, up to 25) after a round with no lives lost. Off on Impoppable | [seen 2026-11-01] [trust: high for 25; medium for the refill rate] |
| Tiny Tornadoes | 6 | Deadly Tranquility, Cold Front, Vine Rupture | Druid of the Storm (3-0-0) tornadoes leave 3 small tornadoes (5 pierce, blowback, not White or Purple). v57: they skip Frigid-immune bloons | [added v15] [trust: medium] |

### Support (22 points)

| Point | Tier | Needs | Effect | Tags |
|---|---|---|---|---|
| Flat Pack Buildings | 1-2 | - | Banana Farm and Monkey Village cost 2% less and sell for 2% more: Farm Medium $1,225, Easy $1,040; Village Medium $1,175, Easy $1,000 | [version unstated] [trust: high] |
| Insider Trades | 1-2 | Flat Pack Buildings | Monkey Business (Village 0-0-1) discount 10% -> 12% | [version unstated] [trust: high] |
| More Valuable Bananas | 1-2 | Flat Pack Buildings | Valuable Bananas (Farm 0-2-0) bonus +25% -> +30%; also raises Monkey Bank in-round income (not its interest) | [version unstated] [trust: medium] |
| One More Spike | 1-2 | - | Spike Factory piles +1 pierce | [version unstated] [trust: high] |
| First Last Line of Defense | 1-2 | One More Spike | First Spike Factory each game -$150 | [added v22; v57 fix] [trust: high] |
| Monkey Education | 3 | - | Towers and heroes +8% end-of-round XP | [version unstated] [trust: high] |
| Bigger Banks | 3 | Insider Trades | Monkey Bank (Farm 0-3-0) cap $7,000 -> $9,500; IMF Loan and Monkey-Nomics $10,000 -> $12,500 | [version unstated] [trust: high] |
| Farm Subsidy | 3 | More Valuable Bananas | First Banana Farm each game -$100 (with Flat Pack too: Medium $1,125, Easy $945) | [v57 fix] [trust: high] |
| Vigilant Sentries | 3 | One More Spike | Engineer sentries last 30s instead of 25s | [added v12] [trust: high] |
| Backroom Deals | 4 | Bigger Banks | IMF Loan (Farm 0-4-0) / Monkey-Nomics ability pays $10,000 instead of $9,000; the loan is repaid from 40% of income instead of 50% (v35: bonus cut from $2,000 to $1,000) | [v35] [trust: high] |
| Inland Revenue Streams | 4 | Farm Subsidy | Monkey Town (Village 0-0-3) pop-cash bonus +50% -> +60% | [version unstated] [trust: high] |
| Thicker Foams | 4 | Vigilant Sentries | Cleansing Foam (Engineer 0-3-0) +3 pierce | [added v12] [trust: high] |
| To ARMS! | 4 | Monkey Education | Call to Arms (Village 0-4-0) 15s -> 18s; Homeland Defense 20s -> 23s | [version unstated] [trust: high] |
| Very Shreddy | 4 | First Last Line of Defense | MOAB SHREDR (Spike 0-3-0) and up +1 MOAB damage | [version unstated] [trust: high] |
| Better Sell Deals | 5 | Backroom Deals | Every tower sells for 5 points more: 70% -> 75% of what was spent (cap 95%) | [version unstated] [trust: high] |
| Big Traps | 5 | Thicker Foams | Bloon Trap (Engineer 0-0-4) holds 30 more RBE (6 ceramics instead of 5) | [added v12] [trust: high] |
| Global Ability Cooldowns | 5 | To ARMS! | Every tower ability cooldown -3% | [version unstated] [trust: high] |
| Healthy Bananas | 5 | Inland Revenue Streams | Marketplace (Farm 0-0-3) +1 life per round, Central Market +3; not Monkey Wall Street | [added v15] [trust: high] |
| Hi-Value Mines | 5 | Very Shreddy | Spiked Mines (Spike 4-0-0) -$1,500 | [v57 fix] [trust: high] |
| Veteran Monkey Training | 5 | To ARMS! | Every tower, paragons included, attack cooldown -3% (~3.1% faster) | [version unstated] [trust: high] |
| Bank Deposits | 6 | Better Sell Deals | IMF Loan and Monkey-Nomics get a "Deposit" button: each click puts in half the remaining capacity (or all your cash if less); deposits earn interest only after 2 rounds. v27: removed from the plain Monkey Bank | [added v18; v27] [trust: high] |
| Paragon of Power | 6 | Veteran Monkey Training | Paragons attack ~20% faster (cooldown x0.833) while no tier 5 of the same tower is on the map | [added v39] [trust: medium] |

### Heroes (13 points)

| Point | Tier | Needs | Effect | Tags |
|---|---|---|---|---|
| Ability Discipline | 1-2 | - | Hero level 10 ability cooldowns -10% | [version unstated] [trust: high] |
| Heroic Reach | 1-2 | - | All heroes +2 range | [version unstated] [trust: medium] |
| Heroic Velocity | 1-2 | Heroic Reach | Hero projectiles fly 15% faster | [version unstated] [trust: medium] |
| More 'Splody | 1-2 | - | Hero explosive projectiles +2 pierce (Quincy exploding arrows, Striker Jones, Churchill, Brickell mines, Etienne UCAV, Geraldo, Corvus, Rosalia, Dan). v57: no longer Brickell's pistol | [v57] [trust: high] |
| Scholarships | 1-2 | More 'Splody | Buying hero levels costs 10% less | [version unstated] [trust: high] |
| Ability Mastery | 3 | Ability Discipline | At hero level 20, the level 3 ability cooldown -30% (v22: was 40%; v56: the starting cooldown is no longer cut at once) | [v56] [trust: high] |
| Quick Hands | 3 | Heroic Velocity | Heroes attack 4% faster (cooldown -4%) | [version unstated] [trust: high] |
| Self Taught Heroes | 3 | Scholarships | Heroes earn 10% more XP | [version unstated] [trust: high] |
| Hero Favors | 4 | Self Taught Heroes, Quick Hands | Hero placement price -10% (Silas $850 -> $765 on Medium) | [seen 2026-11-01] [trust: high] |
| Big Bloon Blueprints | 5 | Ability Mastery | Heroes +1 MOAB damage on their base attacks (includes Silas's main attack, Quincy, Striker shells, Rosalia lasers). v57: no longer Rosalia's Scatter Missile | [v57] [trust: high] |
| Empowered Heroes | 5 | Hero Favors | Heroes start at level 3 when first placed (level 4 with Heroic Start / Extra Empowered). v45: not again after selling and re-placing | [v45] [trust: high] |
| Monkeys Together Strong | 6 | Empowered Heroes | Heroes +5% XP per hero placed, counting the first (so +5% solo) | [added v22] [trust: medium] |
| Weak Point | 6 | Monkeys Together Strong, Big Bloon Blueprints | Hero projectiles +1 damage to Ceramic and +1 to Fortified (+2 on fortified ceramics) | [added v15] [trust: high] |

### Powers (15 points)

Powers cost Monkey Money and the agent never uses them, so only Pre-game Prep matters in play.

| Point | Tier | Needs | Effect | Tags |
|---|---|---|---|---|
| Bigger Camo Trap | 1-2 | - | Camo Trap catches 600 bloons instead of 500 | [version unstated] [trust: high] |
| Mauling MOAB Mines | 1-2 | Bigger Camo Trap | MOAB Mine damage 5,000 -> 6,250 (v46 buff; bosses 500 -> 625 since v46.2) | [v46.2] [trust: high] |
| Cheaper Lakes | 1-2 | - | Portable Lake 50 -> 40 Monkey Money | [version unstated] [trust: high] |
| Budget Pontoons | 1-2 | Cheaper Lakes | Pontoon 50 -> 40 Monkey Money | [version unstated] [trust: high] |
| Just One More | 1-2 | - | Road Spikes piles 20 -> 21 spikes (not Pre-game Prep's pile) | [version unstated] [trust: high] |
| Longer Time Stop | 1-2 | Just One More | Time Stop 10s -> 15s (v46: was +2s) | [v46] [trust: high] |
| Supersize Glue Trap | 3 | Mauling MOAB Mines | Glue Trap can slow MOAB-class; uses 10 pierce per MOAB, 20 per BFB or DDT, 50 per ZOMG | [version unstated] [trust: medium] |
| Longer Boosts | 3 | Longer Time Stop | Monkey Boost 15s -> 20s (v46: was +3s) | [v46] [trust: high] |
| Powerful Monkey Storm | 3 | Budget Pontoons, Longer Boosts | Super Monkey Storm damage 4,000 -> 5,000 (v46: was +300) | [v46] [trust: high] |
| Ambush Tech | 4 | Supersize Glue Trap | Tech Bot gets a targeting option that fires the linked ability only when bloons reach a chosen track spot | [added v17] [trust: high] |
| Fit Farmers | 4 | Powerful Monkey Storm | Banana Farmer power collection radius +20% (not Banana Farmer Pro) | [version unstated] [trust: medium] |
| Pre-game Prep | 4 | Longer Boosts | Every game starts with a pile of 20 permanent Road Spikes at each track exit (the reversed exit in Reverse); uses no power. v55.1: not at secret exits | [v55.1] [trust: high] |
| Budget Cash Drops | 5 | Fit Farmers | Cash Drop 200 -> 180 Monkey Money | [version unstated] [trust: high] |
| Supa-Thrive | 5 | Fit Farmers | Thrive bonus +25% -> +30% | [version unstated] [trust: high] |
| Grand Prix Spree | 6 | Budget Cash Drops | Race entry -10% Monkey Money (races are off-limits for this agent) | [added v22] [trust: high] |

## 3. What matters for this agent

### Seen on this account (game 1, 2026-11-01, Monkey Meadow, Medium Standard)

These are effects in screenshots and the journal, not a reading of the tree. [2026-11-01] [trust: high]

| Seen | Matches |
|---|---|
| $850 starting cash on Medium | More Cash |
| "+25" under the lives heart (150 lives) at round 1 and round 52 | Mana Shield |
| Round 1 panel: Dart Monkey and Glue Gunner tiles say **FREE**. By round 52, after the free Glue Gunner was placed by mistake, they showed $200 and $225, and that Glue Gunner's panel showed sell $0 | Bonus Monkey! + Bonus Glue Gunner |
| Round 1 panel (before any Military tower): Sniper $235, Sub $220, Buccaneer $270, Ace $535. Round 52: $350, $325, $400, $800 | Military Conscription (33% off, rounded to $5; the 0.67 factor fits Sub $220, an exact 2/3 would give $215) |
| Silas $765 (base $850) | Hero Favors |
| Not seen: Sniper was $350, not $330, at round 52; Boomerang $315, not $265 | Advanced Logistics and Cheap 'Rangs were not active in that game |

### Starting cash and prices

- **Start cash** = $650 + $200 (More Cash) = $850 on Easy, Medium and Hard alike. Half Cash $425. [trust: high]
- **Military Conscription** shows the discount on every Military tile until the first Military tower is placed; then all Military tiles jump back to full price. That is not a price change mid-game. The discount is a percentage, so it saves most on an expensive first tower. Medium: Sniper $235, Sub $220, Buccaneer $270, Ace $535 (seen); Mortar ~$400, Dartling ~$570, Heli ~$1,005 (computed, trust: low). Easy (computed, trust: low): Sniper ~$200, Sub ~$185, Buccaneer ~$230, Ace ~$455, Mortar ~$340, Dartling ~$485, Heli ~$855.
- **Advanced Logistics** (if it is ever on): -5% on every Military placement, stacking with Conscription to 38% off the first. Second-tower check: Sniper $330 on Medium means it is on, $350 means off.
- **Hero prices**: Hero Favors -10% placement; Scholarships -10% on bought hero levels.
- **Upgrades with a changed price** (towers.json does not include these): Cluster Bombs -$100, Bloon Liquefier -$1,000, Maim MOAB -$1,000, Artillery Battery -$600, Guided Magic and Intense Magic -$25, Double Shot -$100, Heart of Oak -$100, Spiked Mines -$1,500, Ace tier 5s -10%, Primary upgrades -5% while every Primary tower you own is tier 3-4 (Come On Everybody!; in practice tier 4 buys and one tier 5). Placement: Boomerang -$50, first Spike Factory -$150, first Banana Farm -$100, Farm and Village -2%. Always read the price on the button; BTD6+ may not have the v57 fix for these discounts outside Medium.
- **Selling**: Better Sell Deals makes sells 75% instead of 70%; Flat Pack adds 2% on Farms and Villages. A free MK tower sells for $0 (seen).

### Free towers

- Bonus Monkey! and Bonus Glue Gunner put **FREE** on the Dart Monkey and Glue Gunner tiles at the start of every game. Only one can be taken: placing either removes the other's free offer, and both tiles go back to normal prices. [trust: high]
- Both are Primary towers. In any Military-only game they are a trap (lesson L007). The official Military Only mode is played on Medium and needs a Medium Standard win on that map first, so a Military-only game on **Easy** means Easy Standard with a self-imposed rule, and the FREE tiles will be there. Whether the official Military Only mode still offers them is not confirmed.

### Income

- Banana Farm / Bank: Flat Pack Buildings, More Valuable Bananas (+30%, also bank in-round income), Farm Subsidy, Bigger Banks (Bank cap $9,500, IMF Loan $12,500), Backroom Deals, Bank Deposits ("Deposit" button on IMF Loan and up), Inland Revenue Streams (Monkey Town), Healthy Bananas (Marketplace lives).
- Military income: Trade Agreements (Merchantman 0-0-3 +$20 per round), Charged Chinooks (Chinook and Spec Ops crates +25% cash and lives).
- Supply Drop (Sniper 0-4-0): no MK point changes its crates.
- Banana and crate collection: no MK point auto-collects anything (agrees with combos-and-theory.md). Fit Farmers is for the Banana Farmer power, which the agent never uses.
- Mo' Monkey Money: +10% MM from wins, if owned. Not in CHIMPS.

### Lives

- Mana Shield: the "+25" under the lives heart is a shield. Leaks drain it before real lives; it refills after rounds with no lives lost (wiki: 5 per round, up to 25). Off on Impoppable. Losing shield lives still triggers Elite Defender's and Bomb Blitz's leak passives. [trust: medium]
- Healthy Bananas: Marketplace +1 life per round, Central Market +3.
- Charged Chinooks: Chinook crates give 12 lives instead of 10, Spec Ops 31 instead of 25.

### Camo, lead and other properties

- No MK point gives camo detection to a Military tower. Only Bionic Augmentation (Boomerang, while its ability runs) grants camo; X-ray Ultra is line of sight, not camo. Cross the Streams plasma pools hit camo.
- No MK point gives lead popping. Frozen: Hard Tacks (Tack), Hot Magic (Magic towers). Fortified DDT: Paint Stripper. Purple: Strike Down the False (Sun Avatar).
- MOAB-class: Big Bloon Sabotage (-10% health), Force vs Force, Mega Mauler, Very Shreddy, Big Bloon Blueprints. Ceramic: Ceramic Shock (Sniper slow), Breaking Ballistic, Arcane Impale, Weak Point.

### Screen elements MK adds (could be misread)

- **FREE** labels on the Dart Monkey and Glue Gunner tiles (see Free towers).
- **Discounted Military prices** at round 1 that jump back to full after the first Military tower.
- **"+25" under the lives** (Mana Shield). Lives can sit at the full count while the shield number drops.
- **Hero at level 3 right after placing** (Empowered Heroes), and a lower hero price (Hero Favors).
- **Extra buttons and options**: Emergency Unlock ability button whenever a Dartling is not on Normal targeting (the wiki says it can take over ability hotkeys); a "Wingmonkey" targeting option on Aces; a pickup / deploy ability on Special Poperations (Door Gunner); a Vine Rupture ability on Spirit of the Forest; a "Deposit" button on IMF Loan and Monkey-Nomics; an Ambush Tech option on Tech Bots.
- **Road Spikes pile at each exit at round 1** (Pre-game Prep). The agent did not place them; they cost nothing.
- **Buff icons**: Come On Everybody! (Primary rate or price), Paragon of Power.

### Military-only win on Easy: points that matter

1. **More Cash**: $850 start. Primary tree, but it is cash, not a tower, so it is fine.
2. **Military Conscription**: one Military tower at 33% off. Usually the opener (Sub ~$185 or Sniper ~$200 on Easy, computed); worth more if the first Military tower must be an expensive one.
3. **Bonus Monkey! / Bonus Glue Gunner**: do not take the FREE Primary tiles.
4. **Mana Shield**: 25 spare lives on top of Easy's 200.
5. **Hero points** (heroes are allowed in Military-only): Hero Favors, Empowered Heroes (level 3 from round 1), Heroic Reach, Quick Hands, Big Bloon Blueprints (Silas main attack +1 MOAB), Weak Point, More 'Splody (Striker Jones shells).
6. **Sniper**: Ceramic Shock (slows ceramics), Flanking Maneuvers (~11% faster on Last targeting, also Sub and Buccaneer), Cheaper Maiming (Maim MOAB about $4,355-$4,505 on Easy, $5,300 on Medium), Master Defender.
7. **Sub / Buccaneer**: Naval Upgrades, Big Bunch, Breaking Ballistic, Quad Burst, Sub Admiral, Trade Agreements (Merchantman income), Faster Takedowns.
8. **Ace / Heli / Mortar / Dartling**: Airforce Upgrades (tier 3+), Accelerated Aerodarts, Gun Coolant, Targeted Pineapples, Rapid Razors, Charged Chinooks, Extra Burny Stuff, Budget Battery, Gorgon Storm.
9. **All towers**: Veteran Monkey Training (+3% attack speed), Global Ability Cooldowns (-3%), Big Bloon Sabotage (MOAB-class -10% health), Better Sell Deals (75% back when repositioning).
10. Advanced Logistics would add -5% on every Military tower, but it was not active in game 1.

## Source conflicts

- **Heli Pilot base price**: the wiki's Advanced Logistics table uses $1,600 (Medium); the wiki Heli page and CyberQuincy say $1,500 (the price went up to $1,600 in v17 and later came back down). Trusted: $1,500, two newer sources. The Heli prices with Advanced Logistics above are computed from $1,500.
- **Military Conscription size**: in-game text says "two thirds the normal", the wiki says 33% off. The round 1 prices fit 0.67 (Sub $220), not 2/3 ($215). Trusted: 33% off, because the screen agrees.
- **Master Defender**: in-game text says Elite Defender gets no cooldown; the wiki shows a test where 5s remains. Trusted: the wiki test (it describes how it was checked); trust medium.
- **Mana Shield refill**: the in-game text was changed in v17 from "Recharges up to 5 lives at the start of each round" to "Recharges slowly each round if no Bloons leak"; the wiki still says 5 per clean round. Kept 5 per round, trust medium.
- **Increased Lifespan**: the in-game text lists Dart, Bomb, Tack and Glue; the wiki says Desperado is included too. Trust medium.
- **Airforce Upgrades**: the text changed to "Tier 3 or higher" in v41, but the nerf only took effect in v49 (bug fix). Current: tier 3+ only.
- **Points gate wording**: Bloons Wiki says points invested in the tree; the fandom wiki (not fetched, seen only in a search summary) says points invested above the requirement line. Both read the same in practice when you buy top-down.

## Could not confirm

- Whether a point with two or three arrows needs one of them or all of them (More Cash, Mega Mauler, Flanking Maneuvers, Advanced Logistics, Big Bloon Sabotage, Hero Favors, Weak Point, Powerful Monkey Storm, Tiny Tornadoes, Flame Jet).
- What the v57 "cost reduction not calculated correctly outside of Medium" fix changed, and whether BTD6+ has it. Easy prices for flat discounts could differ from the wiki tables in this build.
- Which game version BTD6+ is on for this account (the wiki page says 55.1 and may be stale), so whether v56-v57 changes (per-point toggles, Lingering Magic on Skywarden, Ability Mastery change, discount fix) apply.
- Whether the official Military Only mode still offers the FREE Dart Monkey / Glue Gunner.
- Easy prices with Military Conscription: computed from base x 0.67 x 0.85 rounded to $5, not seen. The rounding order is a guess.
- Where the per-game MK quick toggle sits outside the Boss Challenge menu (v57 mentions quick toggles there).
- Big Bloon Sabotage's 10%, Ceramic Shock's 70% / 0.6s, and the +3 range figures come only from the wiki (no stat dump checked).
- Whether co-op MK is per player or shared beyond More Cash, Come On Everybody! and Emergency Unlock.
- MK unlocking at player level 30 and the "except 33 and 36" rule come from the wiki only; not checked in BTD6+.
- Which individual points this account owns (read separately from the game screen).

Purpose: every BTD6 tower (as of ~v56-v57) with category, Medium price, default PC hotkey, placement, the few upgrades that matter for a beginner-to-intermediate player, a role matrix, heroes, and the control keys.

Going deeper: `towers-primary`, `towers-military`, `towers-magic` and `towers-support` say why and when players build each monkey, which crosspaths they pick and why, ranges, buffs, ratings and v54-v57.4 patch changes; `towers-meta` has the patch summary, community tier lists and the answer to each bloon threat. Recall one tower's section by name (`recall Sniper`, or `towers-military#Heli`). Corrections from that research (2026-11-02, v57.4) are applied below.

Sources (retrieved 2026-11-01):
- https://github.com/hemisemidemipresent/cyberquincy/blob/master/jsons/costs.json (all base and upgrade prices on Medium; auto-fetched from game data 2026-08-30, ~v56; Mermonkey price change July 2026)
- https://github.com/hemisemidemipresent/cyberquincy/tree/master/aliases/towers (tower categories and upgrade names)
- https://github.com/hemisemidemipresent/cyberquincy/blob/master/jsons/heroes.json (hero prices)
- Bloonology stat sheets linked from https://github.com/hemisemidemipresent/cyberquincy/blob/master/helpers/bloonology.js, e.g. https://pastebin.com/raw/FK4a9ZSi (dart), https://pastebin.com/raw/XaR4JafN (bomb), https://pastebin.com/raw/F9i5vPX9 (sub), https://pastebin.com/raw/e2QHaQSD (village), https://pastebin.com/raw/Es0nVqt1 (farm) - range, footprint, damage type, camo per upgrade; sheet versions 45.3-55.2
- https://www.magicgameworld.com/bloons-td-6-hotkeys/ (default hotkeys, 2018 article)
- https://qnnit.com/bloons-td-6-hotkeys-steam-controls/ (default hotkeys, updated Jul 2022)
- https://steamcommunity.com/app/960090/discussions/0/6853996208325911780/ (upgrade keys , . /, Jun 2024)
- https://www.bloonswiki.com/Beast_Handler_(BTD6), https://www.bloonswiki.com/Dartling_Gunner_(BTD6), https://www.bloonswiki.com/Bloons_TD_6, https://www.bloonswiki.com/Desperado_(BTD6), https://www.bloonswiki.com/Mermonkey_(BTD6), https://www.bloonswiki.com/Skywarden (via search summaries; direct fetch blocked)
- https://steamdb.info/patchnotes/15192119 (new towers get no default hotkey)
- https://basicallyaverage.com/what-pops-bloons/ (counters, Oct 2023); https://www.dexerto.com/gaming/bloon-td6-best-heroes-1767215/ (heroes, Jan 2023)
- https://mobilegamemaster.com/btd6-best-towers-for-beginners-early-game/ (Nov 2025); https://steamcommunity.com/app/960090/discussions/0/596272651478029114 (Apr 2025)

Numbers per upgrade (all 15 per tower, Medium price, what each solves) are in `towers.json`. Prices on other difficulties: x0.85 Easy, x1.08 Hard, x1.2 Impoppable, rounded to $5. The in-game upgrade panel always shows the live price - trust it over these files.

## Controls (default PC keys)

| Action | Key | Confidence |
|---|---|---|
| Place tower | tower hotkey (table below), then click the spot | confirmed (2 sources) |
| Place several of the same tower | hold Shift while placing | confirmed (2 sources) |
| Hero | U | confirmed |
| Upgrade path 1 / 2 / 3 of selected tower | `,` `.` `/` | confirmed (3 sources) |
| Sell selected tower | Backspace | confirmed (2 sources) |
| Cycle targeting (First, Last, Close, Strong) | Tab; Shift+Tab backwards | Tab confirmed; Shift+Tab one source |
| Start round / toggle fast forward | Space | confirmed (2 sources) |
| Pause / deselect | Esc | one source |
| Activated abilities (hero and towers) | 1-9, 0, -, = | one source (2022) |
| Powers | Shift+number (2022 source); a 2018 source said plain 1-9 | unverified - and this project never uses powers |

- Towers added recently have NO default hotkey: Desperado, Mermonkey, Skywarden. `place_tower` picks towers by hotkey, so it cannot place these; dragging the tower's card from the panel works instead (see procedural/skills/placing-towers.md). Binding a key in Settings > Hotkeys is Jack's call; the agent never changes settings. Ninja Kiwi stopped assigning defaults to new towers from Mermonkey (v44.0) onward; Beast Handler (v36.0) still has one.
- A 2022 guide says placement hotkeys need the "click and drop" placement style; current behavior unverified. Settings > Hotkeys can restore defaults.
- Placement feel (general knowledge, verify in game): after choosing a tower, its range circle follows the cursor; an invalid spot shows the tower red; click to place; Esc cancels.

## Towers

Range is in game units from the stat sheets (dart 32 for scale). Footprint: small r6, medium r7, large r8, XL r11, plus rectangular Ace/Heli/Farm.

| Tower | Category | Medium $ | Key | Placement | Range | Base damage |
|---|---|---|---|---|---|---|
| Dart Monkey | Primary | 200 | Q | land | 32 | sharp |
| Boomerang Monkey | Primary | 315 | W | land | 43 | sharp |
| Bomb Shooter | Primary | 375 | E | land | 40 | explosive |
| Tack Shooter | Primary | 260 | R | land | 23 | sharp (8 tacks) |
| Ice Monkey | Primary | 400 | T | land | 20 (zone) | cold |
| Glue Gunner | Primary | 225 | Y | land | 46 | glue (slows, no damage) |
| Desperado | Primary | 300 | none | land | 60 | sharp |
| Sniper Monkey | Military | 350 | Z | land | whole map | sharp, 2 dmg |
| Monkey Sub | Military | 325 | X | **water only** | 42 | sharp (seeking) |
| Monkey Buccaneer | Military | 400 | C | **water only** | 60 | sharp |
| Monkey Ace | Military | 800 | V | land (big runway) | whole map (flies a pattern) | sharp |
| Heli Pilot | Military | 1,500 | B | land (big heliport) | 42 around the moving heli | sharp |
| Mortar Monkey | Military | 600 | N | land (XL) | whole map, at a target point you set | explosive |
| Dartling Gunner | Military | 850 | M | land | whole map, fires toward the cursor by default (or a Locked aim point) | sharp |
| Wizard Monkey | Magic | 250 | A | land | 40 | energy |
| Super Monkey | Magic | 2,500 | S | land (XL) | 50 | sharp, very fast |
| Ninja Monkey | Magic | 400 | D | land | 40 | sharp, **sees camo** |
| Alchemist | Magic | 550 | F | land | 45 | acid (pops every type incl. lead and purple; no camo) |
| Druid | Magic | 400 | G | land | 35 | sharp (5 thorns) |
| Mermonkey | Magic | 300 | none | **land or water** (+35% range in water) | 28 | shatter |
| Skywarden | Magic | 205 | none | land | 48 | sharp (no lead, no frozen) |
| Banana Farm | Support | 1,250 | H | land (very big) | collects in 40 | none (income) |
| Spike Factory | Support | 1,000 | J | land | 34, puts spikes on track | sharp, **sees camo** |
| Monkey Village | Support | 1,200 | K | land (XL) | buff radius 40 | none (buffs) |
| Engineer Monkey | Support | 350 | L | land | 40 | sharp |
| Beast Handler | Support | 250 | I | land; water-path beasts need water in range | 20 | energy |

Hotkey notes: Q-Y, Z-M, A-G, H-L and U from two hotkey guides; M (Dartling) and I (Beast Handler) from wiki tower pages; L (Engineer) from the wiki hotkey table only. Skywarden: new in v56.0 (4 Aug 2026), reworked v57.0; stats and prices checked on bloonswiki 2026-11-02 (see `towers-magic`).

## Key upgrades by tower (beginner-to-intermediate)

Format: `path code` Name ($ for that tier) - what it solves. "Total" = tower + all upgrades to reach it, Medium.

- **Dart**: 0-0-2 Enhanced Eyesight ($200) - camo, total $490. 0-3-0 Triple Shot ($450) - cheap early DPS. 0-2-3 Crossbow line - single target. 4-0-0 Juggernaut ($1,800) - pops lead and ceramics, total $2,660. Common opener: 2-3 darts, later 0-3-2 or 0-2-4.
- **Boomerang**: 0-0-2 Red Hot Rangs ($300) - pops lead, total $715; 0-2-2 total $1,140 is a standard R28 answer. 0-3-0 Bionic Boomerang - fast single target. 4-0-0 M.O.A.R Glaives - crowd + ceramics. 0-0-4 MOAB Press - pushes blimps back.
- **Bomb**: pops lead natively; never pops black/zebra/DDT until 5-0-0. 2-0-0 Heavy Bombs. 0-3-0 MOAB Mauler ($1,000) - +15 dmg to blimps, total $2,025. 0-4-0 MOAB Assassin ($3,450) - 750-damage ability on a blimp (30 s cooldown); 2-4-0 total $6,375. 0-0-2 Frag Bombs - sharp frags can hit blacks.
- **Tack**: tiny range, put it on a bend or crossing. 3-0-0 Hot Shots - lead, total $1,230. 0-0-3 Tack Sprayer / 2-0-3 - crowd.
- **Ice**: base cannot hurt whites/zebras or blimps. 2-0-0 Cold Snap ($350) - camo + Glacier damage (pops lead, still not white/zebra), total $900. 3-0-0 Ice Shards - removes camo and regrow, total $2,400. 0-3-0 Arctic Wind - 40% slow aura (radius 25) on non-blimps it can affect (blimps only slowed at 0-5-0). 0-2-4 Icicles was the community answer for R63 next to a radar village (advice predates the v54.0 Icicles rework; unverified now, see `towers-primary`).
- **Glue**: slow only. 0-2-0/0-3-0 Glue Splatter/Hose for crowds; 0-0-3 MOAB Glue ($3,600) slows MOABs to 62.5%; 2-0-0 Corrosive adds damage over time.
- **Desperado**: 0-1-0 Eagle Eye - camo, total $450. 3-0-0 Big Iron - normal damage since v56.0 (lead), total $1,900. 0-3-0 Deadeye - normal damage (lead), long rifle, total $3,800. 0-0-3 Enforcer - shotgun crowd.
- **Sniper**: 1-0-0 Full Metal Jacket - lead, total $700. 0-1-0 Night Vision Goggles - camo, total $600. 3-0-0 Deadly Precision - ceramic/MOAB damage. 4-0-0 Maim MOAB - stuns blimps, total $10,500. 0-0-4 Full Auto Rifle - DPS. Since v57.1 the 0-4-0/0-5-0 bullets are sharp (no lead) unless the sniper also has 1-x-x.
- **Sub**: no camo and no lead at base. 0-2-0 Heat-Tipped - lead, total $1,075. 2-0-0 Advanced Intel - shoots anything other towers can reach (camo only if they see it). 3-0-0 Submerge - removes camo. 2-0-3 Triple Guns (total $3,505) is the classic sub-spam unit; 0-3-0 Ballistic Missile for MOAB/ceramic.
- **Buccaneer**: 0-2-0 Hot Shot - lead. 0-0-2 Crow's Nest - camo. 0-0-3 Merchantman - income ($2,400 tier). 4-0-0 Aircraft Carrier / 0-4-0 Monkey Pirates (hooks blimps) later.
- **Ace**: 0-2-0 Spy Plane - camo, total $1,350. 0-1-0 pineapples (explosive). 3-0-0 Fighter Plane - blimp missiles. 0-0-3 Neva-Miss - homing darts.
- **Heli**: on PC it defaults to Follow Mouse and chases the cursor, so set Lock in Place or Patrol Points right after placing. 2-0-0 Pursuit - chases bloons by itself (less clicking). 0-2-0 IFR - camo. 3-0-0 Razor Rotors - lead. Community: 3-0-0 then 3-2-0 then 4-2-0 can solo many single-lane maps to R60; the wiki says 3-0-2/4-0-2 does more damage and 4-2-0 is only worth it when the heli itself needs camo. 0-0-3 MOAB Shove no longer moves ZOMGs (v57.0).
- **Mortar**: must be aimed at a target point after placement. Pops lead natively. 0-0-1 Increased Accuracy - camo since v56.0, total $800. 0-0-3 Signal Flare - strips camo for every tower, total $2,300. 0-2-0 Rapid Reload, 0-3-0 Heavy Shells (normal damage) for ceramics.
- **Dartling**: 0-1-0 Advanced Targeting - camo, total $1,100. 0-3-0 Hydra Rocket Pods - lead + crowd. 4-0-0 Plasma Accelerator - blimps. Aims at the cursor by default; the Locked targeting option holds a fixed aim point from 0-0-0. 0-0-4 BADS gives Target Independent targeting (range 130, no cursor dependence).
- **Wizard**: base bolt cannot pop lead or purple. 0-1-0 Fireball - lead via explosion, total $550. 0-2-0 Wall of Fire - lead + crowd, total $1,350. 0-0-2 Monkey Sense - camo, total $850. 0-2-2/0-3-2 common mid build; 0-0-3 Shimmer removes camo; 0-0-4 Necromancer.
- **Super**: 2-0-0 Plasma Blasts - lead (not purple), total $7,000. 3-0-0 Sun Avatar - big crowd/ceramic damage, total $27,000. 0-0-2 Ultravision - camo.
- **Ninja**: sees camo at base. 2-0-1 (total $1,400) is a cheap all-rounder for rounds 10-30; 4-0-1 Bloonjitsu (total $5,050) / 4-0-2 carries early-mid game (community). 0-2-0 Counter-Espionage strips camo; 0-0-3 Flash Bomb - lead + stun; 0-0-4 Sticky Bomb - blimp damage.
- **Alchemist**: its own potions are acid: they pop every type including lead and purple, but it cannot see camo (cheapest lead popper at $550). 2-0-0 Acidic Mixture Dip - gives lead popping + ceramic/MOAB damage to towers in range; 3-0-0/4-0-0 Berserker Brew/Stronger Stimulant buff the best nearby tower (4-2-0 total $6,125 is a community favorite). 0-2-0 Perishing Potions - MOAB damage, strips fortified. 0-0-3 Lead to Gold - +$50 per lead.
- **Druid**: 1-0-0 Hard Thorns - lead, total $750. 2-0-0 Heart of Thunder (plasma lightning, not purple). 0-2-0 Heart of Oak - removes regrow. 0-4-0 Jungle's Bounty - income. 4-0-0 Ball Lightning - camo on all attacks since v54.0, total $7,800.
- **Mermonkey**: 0-0-1 Echosense Precision - camo, total $500. Shatter base cannot pop lead. Place in water when possible for range.
- **Skywarden**: 2-0-0 Zephyr Sense - camo, total $520; 1-0-0 Aerial Attunement - own range 58 and +3 range to nearby towers (stacks 3); 0-2-0 Thundering Arc - plasma blast over walls (pops lead, not purple), total $655. Attack speed ramps up while it keeps hitting.
- **Banana Farm**: base $80/round (4 x $20 bananas that must be collected within 15 s). 2-0-0 $160/round (total $2,350). 0-0-3 Marketplace $320/round paid automatically, no clicking (total $4,600). 0-3-0 Monkey Bank $225/round + 15% interest, cap $7,000, withdraw manually. Disabled in CHIMPS.
- **Spike Factory**: spikes hit camo (but the tower has no camo detection to share, e.g. with Sub Advanced Intel). 2-0-0 White Hot Spikes - lead, total $2,400. 0-3-0 MOAB SHREDR - blimps, total $4,900. Best near the exit as a leak catcher.
- **Village**: 0-2-0 Radar Scanner - camo for every tower in radius, total $3,450. 2-0-0 Jungle Drums - 15% shorter cooldown (about 17.6% faster attacks) for towers in range. 0-3-0 MIB - all towers in range deal normal damage (pop lead/black/white/purple), total $10,950. 0-0-1 Monkey Business - towers placed and tier 1-3 upgrades in range 10% cheaper (never hero levels). 0-0-3 Monkey Town - +50% pop cash.
- **Engineer**: 1-0-0 Sentry Gun - extra sentries early. 0-3-0 Cleansing Foam - removes camo, regrow and lead layers, total $1,850. 0-2-0 Deconstruction - +1 MOAB/fortified damage. 0-0-4 Bloon Trap - income.
- **Beast Handler**: place beasts after buying a path. 0-0-2 Horned Owl - camo, carries bloons back, total $1,300. 0-2-0 Adasaurus - lead, total $1,255. 0-4-0 T-Rex - stomp ability. Water path (Piranha line) needs water in range.

## What each monkey is good at (role matrix)

Cells give the cheapest upgrade that adds the role ("base" = from purchase, "-" = no practical option below tier 5). Throughput = theoretical max layers popped per second per $100 at 0-0-0 (damage x pierce x projectiles / cooldown / price); it ignores range, misses and overkill, so use it only to compare cheap openers.

| Tower | Early | Crowd | Single/ceramic | Camo | Lead | MOAB | Support/Econ | Base throughput per $100 |
|---|---|---|---|---|---|---|---|---|
| Dart | base | 0-3-0 | 0-0-3 | 0-0-2 | 4-0-0 | 0-0-4 | - | 1.05 |
| Boomerang | base | 2-0-0 | 0-3-0 | - | 0-0-2 | 0-0-4 | - | 1.06 |
| Bomb | base | base | 2-0-0 | - | base | 0-3-0 | - | 3.9 (needs clumps) |
| Tack | base | base | - | - | 3-0-0 | - | - | 2.75 (range 23) |
| Ice | - | base (zone) | - | 2-0-0 | 2-0-0? | 4-0-0? | slows | 4.2 (range 20) |
| Glue | - | 0-2-0 | 2-0-0 | tier 4 | - | 0-0-3 (slow) | slows | 0 (no damage) |
| Desperado | base | 0-0-3 | 3-0-0 | 0-1-0 | 3-0-0 | ? | - | 0.56 |
| Sniper | - | 0-2-0 | base | 0-1-0 | 1-0-0 | 3-0-0/4-0-0 | 0-4-0 cash drops | 0.36 (whole map) |
| Sub | base | 0-0-2 | base | 3-0-0 | 0-2-0 | 0-3-0 | 3-0-0 | 0.82 |
| Buccaneer | base | 0-1-0 | - | 0-0-2 | 0-2-0 | 0-4-0 | 0-0-3 income | 1.0-2.0 (two sides) |
| Ace | - | base | - | 0-2-0 | 0-1-0 (partial) | 3-0-0 | - | 3.0 (random coverage) |
| Heli | - | base | - | 0-2-0 | 3-0-0 | 0-0-3 | 0-4-0 | 0.70 |
| Mortar | - | base | 0-3-0 | 0-0-1 | base | 0-0-4 | 0-0-3 decamo | 4.2 (needs aiming) |
| Dartling | - | 0-3-0 | base | 0-1-0 | 0-3-0 | 4-0-0 | - | 0.59 |
| Wizard | base | 0-2-0 | 3-0-0 | 0-0-2 | 0-1-0 | 4-0-0 | 0-0-3 decamo | 1.09 |
| Super | - | base | base | 0-0-2 | 2-0-0 | 3-0-0+ | - | 0.89 (but huge raw DPS) |
| Ninja | base | 3-0-0 | - | base | 0-0-3 | 0-0-4 | 0-2-0 decamo | 0.81 |
| Alchemist | - | base | 0-2-0 | - | base | 0-2-0 | 2-0-0+ buffs, 0-0-3 income | 1.36 |
| Druid | base | 2-0-0 | 0-3-0 | 4-0-0 | 1-0-0 | - | 0-4-0 income | 1.14 |
| Mermonkey | base | ? | ? | 0-0-1 | ? | ? | - | 1.67 |
| Skywarden | base | 0-2-0 | ? | 2-0-0 | 0-2-0 | 0-3-0 stuns | 1-0-0 range buff | unknown |
| Banana Farm | - | - | - | - | - | - | base income | n/a |
| Spike Factory | - | base | 3-0-0 | base | 2-0-0 | 0-3-0 | - | 0.29 (always on track) |
| Village | - | - | - | 0-2-0 (all in radius) | 0-3-0 (all in radius) | - | base +range; 0-0-1 discount; 0-0-3 income | n/a |
| Engineer | base | 1-0-0 | - | 0-3-0 | 0-3-0 | 0-2-0 | 0-0-4 income | 1.22 |
| Beast Handler | base | 0-4-0 | 3-0-0 | 0-0-2 | 0-2-0 | 0-4-0 / 0-0-4 | - | 1.14 |

Cost-efficiency takeaways (derived from the table and prices, not from a single source):
- Cheapest camo: Ninja base $400 (also a damage tower), Desperado 0-1-0 $450, Dart 0-0-2 $490, Mermonkey 0-0-1 $500, Skywarden 2-0-0 $520, Sniper 0-1-0 $600, Mortar 0-0-1 $800.
- Cheapest lead: Bomb $375 (not black), Alchemist $550, Wizard 0-1-0 $550, Sniper 1-0-0 $700, Boomerang 0-0-2 $715, Druid 1-0-0 $750.
- One Village 0-2-0 ($3,450) is cheaper than adding camo to 5+ separate towers, and also extends their range.
- Splash towers (Bomb, Mortar, Ice) have the highest theoretical throughput but only reach it on dense groups; single-file early rounds favor darts/ninja.
- Farms: base pays back in ~16 rounds, 2-0-0 ~15, Marketplace 0-0-3 ~14 (auto). Selling refunds 70%, so a farm is also a cash reserve that can be sold in an emergency.

## Heroes (one per game, key U)

Medium prices from CyberQuincy `heroes.json`. Heroes level up during the game; abilities unlock with levels and use the number keys.

| Hero | $ | Beginner notes |
|---|---|---|
| Quincy | 540 | free starter; simple, consistent damage - default first pick |
| Ezili | 550 | only hero with camo detection from level 1 (2023 guide) |
| Sauda | 600 | strong early melee, "place and forget" on single-lane maps; reportedly sees camo; community warns against over-reliance |
| Obyn Greenfoot | 650 | supports magic/druids; abilities Brambles and Wall of Trees; attacks pass walls |
| Etienne | 650 | gives all towers camo detection at a mid level (sources say 8, one says 5) |
| Dan D'Monke | 650 | newest hero (v55.0, Jun 2026); no verified notes |
| Striker Jones | 700 | explosive; buffs bombs/mortars (details unverified) |
| Gwendolin | 725 | fire attacks pop lead; cannot pop purple until level 16 (2023 guide) |
| Geraldo | 750 | shop-item hero (details unverified) |
| Pat Fusty | 800 | can be placed in water; holds back low/mid blimps (community) |
| Silas | 850 | no verified notes |
| Rosalia | 875 | no verified notes |
| Admiral Brickell | 900 | water hero (unverified) |
| Adora | 1,000 | strong mid/late; main attack cannot pop purple (2023 guide) |
| Psi | 1,000 | strong crowd control (2023 guide) |
| Benjamin | 1,200 | economy: generates cash and lives, little damage |
| Corvus | 1,325 | spellbook hero (details unverified) |
| Captain Churchill | 2,000 | very strong but expensive |

Why pick which (beginner view): Quincy if nothing else is unlocked; Sauda or Obyn for an easier early game; Ezili/Etienne when camo is the worry; Gwendolin when an early lead answer is needed; Benjamin only when the defense is already safe (pure economy). Heroes must be owned on the account; this project never buys them.

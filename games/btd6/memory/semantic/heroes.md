Purpose: every BTD6 hero with Medium cost, what it is good at, the levels that matter and good tower pairings, with a full entry for Silas (the hero this account uses) and Ezili.

Note: these are reference notes to check against real play. The agent's own confirmed lessons (lessons.md) outrank anything here. Tags: [version or date the source states, or "version unstated"] and [trust: high / medium / low]. High = Ninja Kiwi or stat sheets taken from game data; medium = established guides and wiki pages; low = one forum post, a tier-list opinion, or not cross-checked. Hero stat sheets are v44-v52; the game is about v57 and BTD6+ builds may differ, so re-check numbers in the hero's in-game info panel.

Sources (retrieved 2026-11-01):
- https://github.com/hemisemidemipresent/cyberquincy/blob/master/jsons/heroes.json (Medium cost and XP curve per hero; last commit 2026-07-19 "Update costs")
- Bloonology hero stat sheets, indexed by https://github.com/hemisemidemipresent/cyberquincy/blob/master/helpers/bloonology.js : Silas https://pastebin.com/raw/YzUizHHx (v50.2), Ezili https://pastebin.com/raw/dYu1B9bp (v45.3), Quincy https://pastebin.com/raw/ASpHNduS (v52.2), Gwendolin https://pastebin.com/raw/rZYjbEhX (v52.2), Striker Jones https://pastebin.com/raw/hrH8q0bd (v52.2), Obyn https://pastebin.com/raw/x2WiKEWi (v52.2), Churchill https://pastebin.com/raw/cqaHnhgB (v44.1), Benjamin https://pastebin.com/raw/j6X3mazy (version unstated), Pat Fusty https://pastebin.com/raw/2YRMFjPG (v45.3), Adora https://pastebin.com/raw/WnsgkWRc (v45.3), Brickell https://pastebin.com/raw/amw39T29 (v45.3), Etienne https://pastebin.com/raw/UxN2Wx1F (version unstated), Sauda https://pastebin.com/raw/8E2TSndk (v45.3), Psi https://pastebin.com/raw/9h9aAPUm (version unstated), Geraldo https://pastebin.com/raw/rksZWhTV (v44.1), Corvus https://pastebin.com/raw/JVnXdsqZ (v45.3), Rosalia https://pastebin.com/raw/CbXjwva7 (v44.1)
- https://www.bloonswiki.com/Silas_(BTD6) and https://steamdb.info/patchnotes/19732232 (via search summaries; Silas added in v50.0; direct fetch blocked)
- https://www.bloonswiki.com/Dan_D'Monke_(BTD6) and https://www.bloonswiki.com/Bloons_TD_6_v55.0 (via search summaries; page is a stub)
- https://www.pocketgamer.com/bloons-td-6/tier-list-best-heroes (updated 2026-11-01, v57.4; opinions; it also lists a paragon and a skin as heroes, so low trust)
- https://bloon.games/complete-guide-to-all-heroes-in-btd6 (2025-05-24, "as of late April 2025")
- https://www.bloonswiki.com/Strategy:Military_Only (via search summary, v46.3: which heroes buff military towers)

General rules: one hero per game, hotkey U, abilities on number keys. Heroes level from XP each round; a higher XP curve (1.425x, 1.5x, 1.71x) means slower levels. Place early (R3-R8) so the hero levels. Heroes must be owned; this project never buys them.

## All heroes

Cost = Medium, from heroes.json (2026-07). Where an older stat sheet shows a different price it is noted; the in-game price wins.

| Hero | $ | XP | Good at | Levels that matter | Pairs with |
|---|---|---|---|---|---|
| Quincy | 540 | 1x | simple bouncing arrows, early crowd | L3 Rapid Shot; L5 camo; L7 explosions every 3 shots; L10 Storm of Arrows; L11+ faster [v52.2] [trust: high] | anything; free starter |
| Gwendolin | 725 (sheet v52.2 says 900) | 1x | fire: pops lead early, burns crowds | L3 Cocktail of Fire; L4 heatwave; L5 "pyrotechnic" buff (who it buffs is unverified); L10 Firestorm; L16 all attacks normal (purples finally) [v52.2] [trust: high] | crowd lanes; add a purple answer before L16 |
| Striker Jones | 700 | 1x | explosive support | L4 bombs/mortars 90% cooldown (81% at L18); L5 bloons lose black immunity (always at L19); L7 mortar blast +10%, Target Focus; L8 +25% pierce +5% range nearby; L10 Artillery Command [v52.2] [trust: high] | Bomb Shooter, Mortar (good in Military Only) |
| Obyn Greenfoot | 650 | 1x | magic support, slow zone, walls | L2 druid/magic buff (camo at L8); L3 Brambles; L4 totem slow zone; L10 Wall of Trees; L16 brambles normal [v52.2] [trust: high] | Druids, Wizards |
| Captain Churchill | 2,000 | 1.71x | raw DPS, MOAB burst | L3 Armor Piercing Shells; L5 machine gun; L6 camo; L10 MOAB Barrage; L20 big barrage [v44.1] [trust: high] | anything that needs DPS; very expensive |
| Benjamin | 1,200 | 1.5x | economy: $100/round L1 up to $800 at L17; lives L6; Biohack L3 buffs 4 towers; Syphon Funding L10 [version unstated] [trust: high] | Banana Farms (bank buff L5/L9); only when defense is already safe |
| Ezili | 550 (sheet v45.3 says 600) | 1.425x | camo from L1, curses, anti-MOAB | see full entry below | Wizards (totem bonus, zombie buff), any tower cluster |
| Pat Fusty | 800 | 1.425x | melee stalling, stuns | L3 Rallying Roar (team buff); L6 impact stuns; L10 Big Squeeze (grabs a blimp); L13 stuns blimps; L20 squeezes 4 blimps [v45.3] [trust: high]. Normal damage from L1 [trust: high] | close to a bend; stalls blimps for snipers |
| Adora | 1,000 | 1.71x | long-range plasma bolts, late game | L3 Long Arm of Light; L7 Blood Sacrifice (details unverified); L10 Ball of Light; L20 True Form, ball turns normal [v45.3] [trust: high] | Super Monkeys; plasma cannot pop purple |
| Admiral Brickell | 900 (sheet v45.3 says 750) | 1.425x | water only; mines | L3 Naval Tactics (water towers +1p, 50% cooldown, normal, camo for 12 s); L7 camo; L8 water towers +1 pierce; L10 Mega Mine; L15 mines remove camo [v45.3] [trust: high] | Subs, Buccaneers |
| Etienne | 650 (another sheet says 850) | 1x | drones; global camo | L3 Drone Swarm; L5 drones get camo; L8 UAV gives every tower camo; L10 UCAV; L20 UCAV normal [version unstated] [trust: high] | camo-blind compositions |
| Sauda | 600 | 1.425x | short-range melee, camo from L1 | L3 Leaping Sword; L7 sword shatter; L10 Sword Charge; L13 sword normal (lead) [v45.3] [trust: high] | put on a tight bend; Villages, Alchemists (Pocket Gamer 2026) [trust: low] |
| Psi | 1,000 | 1.5x | instant kills of single bloons, global | L3 Psychic Blast; L6 can target ceramics; L7 plasma; L10 Psionic Scream; L13 purples; L14 MOABs; L16 BFBs; L20 ZOMG/DDT [version unstated] [trust: high] | crowd-heavy rounds; weak on blimps until L14 |
| Geraldo | 750 (sheet v44.1 says 700) | 1x | shop of items bought with cash | L1 turret, nails (camo), idol, pickles; L3 See Invisibility Potion (camo for a tower); L4 glue; L5 sharpening stone; L10 bunny; L15 blade trap normal; L20 Paragon Power Totem [v44.1] [trust: high] | any; items need clicks and cash |
| Corvus | 1,325 (sheet v45.3 says 1,000) | 1.425x | mana spellbook, crowd | L1 Spear/Repel/Nourishment; L3 Soul Harvest; L5 Vision (camo removal 15 s); L7 Spirit Walk; L10 Dark Ritual [v45.3] [trust: high] | Wizards (L12 mana from x-x-4 wizards); many clicks |
| Rosalia | 875 | 1.425x | jetpack laser/grenade, repositions in her workshop | L2 grenade switch; L3 Scatter Missile; L6 aces and helis in workshop range cost 90%; L7 Flight Boost, shoots over obstacles; L10 Kinetic Charge; L13 laser plasma [v44.1] [trust: high] | Aces, Heli Pilots (Military Only) |
| Silas | 850 | 1.5x | freeze and slow, ice support | see full entry below | Ice Monkeys; normal-damage towers |
| Dan D'Monke | 650 | 1.425x | sword hero who transforms into the Masqued Macaque (lightning) | added v55.0 (Jun 2026); base sword cannot hit camo; L3 transform (lightning blast); L5 Ethereal shield (not purple/lead/MOAB); L8 taunt (Dan) or stomp (Macaque); L16 stomp 40 dmg [v55.0] [trust: medium, wiki stub] | unverified |

Opinions (Pocket Gamer, 2026-11-01, v57.4) [trust: low]: top tier Adora, Sauda, Psi, Geraldo, Rosalia; A tier Obyn, Benjamin, Dan, Corvus, Silas; low tier Quincy, Ezili (situational, strong only late).

## Silas (full entry)

Ice Shaper hero, added in v50.0 [trust: medium]. Cost $850 Medium ($720 Easy, $920 Hard, $1,020 Impoppable). XP curve 1.5x, so he levels slower than Quincy-style 1x heroes. Small footprint (radius 6), range 55. All numbers below are from the v50.2 stat sheet [v50.2] [trust: high] unless tagged otherwise; no later Silas balance change was found, but none was ruled out either (unverified for v57 and BTD6+).

### What his attacks do

- **Ice-ball** (L1): 0 damage, 10 pierce, every 1.4 s, frigid, sees camo, jumps to a nearby target. Applies "rimed": non-blimps move at 50% speed, blimps at 95%, and rimed bloons take +1 from cold, frigid, shatter and glacier damage. Rimed bloons get frozen 2.5 s (top 3 layers). On contact it makes a small explosion: 1 damage (2 to frozen), 3 pierce, glacier type, camo. The explosion grows: 5 at L12, 10 at L16, 20 at L18.
- Play check 2026-11-01 (BTD6+, account apple-arcade-plus): Silas alone cleared round 1 on Medium with no leaks, consistent with the 1-damage contact explosion. The 0 damage above is the ice-ball itself, not the explosion. See lessons.md.
- **Slow aura** (L1): non-blimps within 30 move at 85% (80% at L11, 70% at L18). Blimps join at L11 (90%, then 85% at L18). Cannot affect whites until L13.
- **Ice platform** (L1): land towers can be placed on water within 30.
- **Ice-wall** (L4): every 10 s a wall appears at a random track spot within 45; lasts 15 s, 15 pierce, freezes 3 s (blimps 1 s, top 10 layers) with a short knockback. A blimp uses 30 pierce. Cannot affect white, lead or BAD. L12 +15 pierce +5 s; L19 +30 pierce +10 s; L20 walls twice as often.

### What he can pop (reading of the sheet; check in game)

| Bloon | Silas alone | Why |
|---|---|---|
| Camo | yes, sees camo from L1 | every attack has camo |
| Lead | mostly no | explosion is glacier, wall skips lead; Frozen Burial (L10, metal glacier freeze) and Frostbite (normal for 8 s) can hit lead [trust: medium]; plain glacier vs lead is unverified |
| White | no until L5 (50% chance), fully from L13 | cold/frigid immunity; L13 cold-buff removes all white immunity for every tower [trust: high] |
| Zebra | unverified | zebra has cold immunity too; whether L13 covers zebras is not stated |
| Purple | unverified; the wiki immunity page lists purple as frigid-immune [trust: low] | |
| Black | yes (glacier pops black per wiki) [trust: medium] | |
| Frozen bloons | yes, glacier explosion | and he deals bonus damage to frozen bloons |
| MOAB-class | very little damage; slows 95% / stuns 1 s with walls, 3 s with Frozen Burial | he is control, not blimp DPS |

Practical meaning: Silas is a slow/freeze support with small splash damage. He does not replace a lead popper or a MOAB answer. Freezing makes bloons immune to sharp damage, so towers next to him should deal normal, explosive, glacier or shatter damage (Sniper with Full Metal Jacket, Mortar 0-3-0, Bomb, Ice) [trust: medium].

### Level milestones

| Lvl | Gain | Matters in Military Only? |
|---|---|---|
| 1 | ice-ball, slow aura, ice platform | yes |
| 2 | Ice Monkeys in range get orbiting ice fragments (1 dmg, 6 pierce, up to 3) | no |
| 3 | **Frostbite** (ability, 30 s cooldown, first ready 10 s in): his attacks become normal type for 8 s, and ice-ball deals +10 per second of freeze left on the bloon (+15 at L9, +25 at L15, +50 at L20). Whether "all attacks" includes other towers is unverified; the sheet lists it under Silas | yes: use on lead/white-heavy rounds and on ceramics |
| 4 | ice-wall | yes |
| 5 | other towers' freezes last 150%; whites 50% hittable by immune attacks | partly |
| 6 | ice-ball can be fired from any Ice Monkey | no |
| 7 | **Frozen Cascade** (60 s, first 20 s; 45 s at L15): Silas and the 9 nearest Ice Monkeys blast 20 damage (40 to frozen; +30 more at L15), 45 pierce, shatter, camo, radius 40, freezes non-blimps 9 s | yes (Silas alone still blasts) |
| 8 | +5% hero XP per tier 3+ Ice Monkey (max +50%); Ice Monkeys +5 range | no |
| 10 | **Frozen Burial** (90 s, first 30 s; 75 s at L15): every bloon on screen takes 1 damage (81 if already frozen; +220 more at L15), metal glacier freeze, camo; freezes 6 s, blimps 3 s; then ice walls spaced along the whole track | yes: the panic button for MOAB/BFB rounds and big rushes |
| 11 | slow aura hits blimps (90%) | yes |
| 12 | explosion 5 dmg; walls +15 pierce, +5 s | yes |
| 13 | white immunity removed for all attacks; tier 5 Ice upgrades 75% cost, two allowed | the white part, yes |
| 14, 17 | more fragments on tier 2+/3+ Ice Monkeys | no |
| 15 | stronger, shorter-cooldown abilities | yes |
| 16 | explosion 10 dmg | yes |
| 18 | explosion 20 dmg, rimed +4 dmg, aura 70% (blimps 85%) | yes |
| 19-20 | big walls, walls twice as often, freezes from other towers 300% | yes |

### Pairings

- **Ice Monkeys** (his whole kit is built around them; Pocket Gamer 2026 and the v50.0 notes say the same) [trust: medium]. 0-2-4 Icicles / 4-x-x Embrittlement benefit from his longer freezes.
- **Normal-damage single target**: Sniper 1-0-0+ (any sniper with Full Metal Jacket is normal type) [v53.1] [trust: high]. Snipers hit frozen and slowed bloons anywhere on the map; Silas makes the bloons slow enough for them. This account won Monkey Meadow Medium with Silas + Sniper 2-5-0 + Sniper 4-0-2 [coordinator report 2026-11-01] [trust: high for this account].
- **Splash at his aura**: Mortar 0-3-0 aimed into his slow zone; Bomb Shooter in non-military games.
- **Avoid** pairing him mainly with plain sharp towers (base darts, Heli darts, Sub darts without Heat-Tipped): frozen bloons shrug off sharp [trust: medium].
- **Placement**: at the bend where the most track passes inside 30 (aura) and 55 (attack), before the main damage, so bloons arrive slowed.
- **Abilities**: Frozen Burial on the MOAB/BFB as it enters (blimps freeze 3 s while snipers fire); Frostbite on lead or ceramic waves; Frozen Cascade on dense rushes.

## Ezili (full entry)

Voodoo hero, $550 Medium per heroes.json 2026-07 (v45.3 sheet: $600, Hard $650). XP curve 1.425x. Range 40 (47 by L15). Kit below is from the v45.3 sheet [v45.3] [trust: high].

- **Curse** (L1): 1 damage plasma, sees camo, 1.2 s. Plasma means no purples (use Heartstopper) but leads are fine [trust: medium].
- L3 **Heartstopper** (45 s, 40 s at L12): for 15 s purple and regrow bloons lose purple immunity and cannot regrow.
- L4 pulses apply a cursed damage-over-time status; L6 faster ticks.
- L7 **Sacrificial Totem** (90 s, costs 1 life): 60 s totem, towers within 78 get 85% cooldown, +1 pierce, +20% range and camo; Wizards get extra speed and pierce.
- L8 +19 MOAB damage on curse and pulse (29 at L12, 49 at L20).
- L9 curse and pulse remove camo, regrow and fortified (L16 also strips camo from blimps).
- L10 **MOAB Hex** (60 s; 40 s at L20): a blimp takes 4% of max HP + 1 every 0.95 s for 25 s (5% at L20) and spawns no children if it dies; can target BADs at L20.
- Good at: camo from L1, purples/regrow on demand, fortified stripping, MOAB-class damage late. Weak early (low damage).
- Pairings: Wizards (totem bonus, L11 zombie buff for x-x-4 Necromancers), any tight tower cluster for the totem; with MOAB Hex she suits Sniper/Mortar blimp setups in Military Only [composed] [trust: low].
- **Sources disagree**: a 2025-05 guide (bloon.games, newer by date) lists L3 totem, L7 Hex and L10 "MOAB Domination" (instant kill of the strongest blimp). The v45.3 stat sheet lists L3 Heartstopper, L7 Totem, L10 MOAB Hex. The sheet comes from game data and Pocket Gamer 2026 agrees that she can hit BADs at L20, which matches the sheet, so trust the sheet; the guide likely describes her older kit [trust: medium for this judgment]. Check her in-game info panel.

## Heroes for Military Only

Wiki strategy page [v46.3] [trust: medium]: Striker Jones (Mortars), Admiral Brickell (Subs, Buccaneers) and Rosalia (Aces, Helis) buff military towers. Silas does not buff military towers; he helps by slowing and freezing, and pairs with normal-damage Snipers and Mortars.

## Heroes that help economy

- **Benjamin** ($1,200, 1.5x XP) is the only real economy hero [stat sheet, version unstated] [trust: high]:
  - Income per round: $100 at L1, $150 at L2, $250 at L8, $300 at L11, $500 at L15, $800 at L17.
  - L4 "skimming": +$1 for every new bloon that spawns ($2 at L12).
  - L5 Banana Farm banks earn +5% (+12% at L9).
  - L6 +5 lives per round (+10 at L14; can go 100 over the starting lives).
  - L10 Syphon Funding: 2x cash for 10 s (3x for 20 s at L20).
  - At $100-$250 per round he takes roughly 6-10 rounds to repay his price (estimate), and he barely attacks (camo only at L18). Best when the defense is already safe. He is allowed in Military-only games, which have no Banana Farms. In co-op his income goes only to his owner (`coop.md`).
- **Rosalia** L6: Aces and Helis in her workshop range cost 90% to place and upgrade [v44.1] [trust: high]. That is a saving, not income, and useful in Military-only Ace/Heli builds. Her L20 "anti-discount" effect is unexplained in the sheet (unverified).
- **Corvus** L20: his Nourishment spell gives cash instead of XP [v45.3] [trust: high]. Too late to matter on Easy or Medium.
- **Geraldo**: his shop items cost cash and give none back (as far as the sheet shows) [v44.1] [trust: medium].
- No income effect was found for Silas, Ezili or the other heroes. For Military-only income, use Buccaneer Merchantman or Sniper Supply Drop instead (`combos-and-theory.md` section 8).

## Could not confirm

- Any Silas balance change after v50.2 (none found; the v57 / BTD6+ numbers may differ).
- Whether Silas's glacier explosion pops lead, zebra or purple; whether Frostbite affects other towers.
- Dan D'Monke details beyond the stub wiki page.
- Current prices where heroes.json and older sheets disagree (Gwendolin, Ezili, Brickell, Etienne, Geraldo, Corvus).

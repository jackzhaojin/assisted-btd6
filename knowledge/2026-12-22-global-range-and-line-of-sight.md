# Global range and line of sight, research, 2026-12-22

Jack asked which towers, upgrades, abilities and heroes reach the whole map, and which attacks ignore line of
sight (walls, buildings). He thinks the Buccaneer's Aircraft Carrier has global range because its planes fly
everywhere. The game on this account was v58.2 on this date.

## Short answer

- **Aircraft Carrier: partly right. True for the planes, not for the boat's own guns.** From 4-0-0 the three planes have infinite
  range in the stat sheet and chase bloons anywhere, over walls. They do not stay in a circle around the boat.
  The boat's own guns still reach only 60 (71 with 4-0-1 or 4-0-2). Destroyer (3-0-0) has no planes.
- **Limits of the planes:** no camo without x-x-2, no lead except with 4-2-0 fire grapes, and they miss a lot when
  bloons use several lanes at once.
- **Whole map and ignores walls, always on:** Mortar (you aim it), Ace (follows its flight path), Druid x-3-x vines,
  Carrier planes, and the hero Psi. The Corvus spirit also belongs here, with medium trust.
- **Whole map but blocked by walls:** Sniper and Dartling.
- **Ignores walls but normal range:** Wizard 1-x-x, Boomerang 3-x-x, Druid 2-x-x lightning, Alchemist, Spike Factory,
  Sub 0-3-x missiles, Obyn.
- **Doubt about our own notes:** a Sub with Advanced Intel next to a Sniper is probably NOT global. Intel uses the
  small circle drawn around the other tower, and the Sniper's drawn circle is tiny. See "Conflicts" below.

## The Carrier in detail

| Question | Answer | Source and trust |
|---|---|---|
| Do the planes stay near the boat? | No. The sheet gives the 3 planes infinite range at 4-0-0 and 5-0-0 | [S v55.2] high |
| Do walls stop them? | No. The wiki says they see over obstacles | [W] medium |
| Whom do they chase? | The bloon that the boat's targeting setting picks (First, Strong and so on) | [W], missiles also [N v37] medium |
| Do the boat's guns gain range? | No. 60, or 71 with Long Range | [S v55.2] high |
| Are they reliable? | Best with one active lane per round. They overshoot and turn. v49 and v54 both made them steadier | [N v49, v54] high, lane advice [W] medium |
| Camo | Only with 4-0-2 or 5-0-2, or outside help | [S v55.2] high for x-x-2, outside help not confirmed |
| Lead | Plane darts are sharp and cannot pop it. 4-2-0 gives the planes fire grapes that can | [S v55.2] high |
| Blimps | Each plane also fires a homing missile that targets blimps only: 15 damage, explosive, so not DDTs. At 5-0-0 it does 30 normal damage | [S v55.2] high |
| Which crosspath? | 4-0-2 when the water is far from the lanes, 4-2-0 when the boat's guns reach the lanes | [R] medium |

## Table

How to read it:

- **Whole map** means it can hit a bloon anywhere. The words after it say how: by itself, aimed, on a flight path, or
  as an ability.
- A tower or upgrade that is not listed has normal range in the sheets. Assume walls block it.
- **Needs line of sight?** "not confirmed" means no source said either way. Assume walls block it until tested.
- **Cost** is the Medium total for the tower plus upgrades, summed from `memory/semantic/towers.json`, which already has
  the v58.0 prices. Hero prices are from `memory/semantic/heroes.md`.
- **Sources:** [S] Bloonology stat sheet and its version. [N] official Steam patch notes. [W] wiki text seen only
  through search summaries. [R] this repo's guides. [G] in-game text or Jack.

### Towers: attacks that are always on

| Tower and upgrade | Reach | Needs line of sight? | What it cannot hit | Cost on Medium | Source and trust |
|---|---|---|---|---|---|
| Sniper 0-0-0 | whole map, by itself | yes | lead until 1-0-0, camo until 0-1-0 | $350; 1-0-0 $700; 0-1-0 $600 | [S v53.1] [G] high |
| Mortar 0-0-0 | whole map, aimed at a spot you pick | no | camo until 0-0-1, black until 0-3-0 | $600; 0-0-1 $800; 0-0-3 $2,300 | [S v53.2] [N v14] high |
| Dartling 0-0-0 | whole map along the aim line | yes | lead (0-3-0 fixes it), camo until 0-1-0 | $850; 0-1-0 $1,100; 0-3-0 $6,550 | range [S v52.1] high; walls [N v30] medium |
| Dartling 0-0-4 BADS | huge: 130, not whole map | partly: taller, sees over some obstacles | camo without x-1-x, lead | $17,200 | [S v52.1] high; height [W] low |
| Ace, all paths | whole map, but hits only near its flight path (circle radius 80) | no | camo until 0-2-0, lead until 0-1-0 | $800; 0-1-0 $1,000; 0-2-0 $1,350 | [S v52.0] high; walls [W] [R] medium |
| Ace 3-0-0 Fighter Plane | homing missiles from the plane | no | missiles hit blimps only, not DDTs | $2,800 | [S v52.0] high |
| Ace 0-0-3 / 0-0-4 / 0-0-5 | flight path with a centre you can move, homing shots | no | camo without x-2-x; darts not lead before 0-0-5 | 0-0-3 $4,400; 0-0-5 $117,800 | [S v52.0] high |
| Ace 5-0-0 Sky Shredder | flight path, more darts and missiles | no | camo without x-2-x | $48,600 | [S v52.0] high |
| Heli 0-0-0 | flies anywhere, hits within 42 of itself | no for flying | lead until 3-0-0, camo until 0-2-0 | $1,500; 0-2-0 $2,400 | [S v52.1] high; walls [R] [W] medium |
| Heli 2-0-0 Pursuit / 3-0-0 Razor Rotors | follows bloons by itself over the whole map | no for flying | camo without x-2-x | $2,800; $4,250 | [S v52.1] [R] high |
| Heli 0-0-3 MOAB Shove missile | whole map, by itself, weak | not confirmed | camo without x-2-x; explosive, so not black | $5,500 | [S v52.1] high |
| Heli 4-0-0 Apache rockets | huge: 84 around the heli | not confirmed | camo without x-2-x; rockets not black | $24,250 | [S v52.1] high |
| **Buccaneer 3-0-0 Destroyer** | normal: 60, no planes | yes by default | lead, camo | $4,450 | [S v55.2] high |
| **Buccaneer 4-0-0 Aircraft Carrier** | planes whole map, by themselves; guns 60 | planes no, guns yes by default | see the Carrier section | $12,450; 4-0-2 $13,000; 4-2-0 $13,500 | [S v55.2] high; walls [W] medium |
| **Buccaneer 5-0-0 Carrier Flagship** | same, stronger; also speeds up all water towers and Aces everywhere | same | camo without x-x-2 | $38,450; 5-0-2 $39,000 | [S v55.2] high |
| Sub 2-0-0 Advanced Intel | its own 52 plus the drawn circles of your other towers | not confirmed: the wiki wording seen is unclear | lead until x-2-x or better; camo needs a camo-seeing tower | $955; 2-0-3 $3,505; 2-0-4 $6,005 | [S v55.2] high; drawn circles [W] medium |
| Sub 0-3-0 Ballistic Missile | normal: 50 (joins Advanced Intel at 2-3-0) | no; v49.0 broke this by mistake and v49.3 restored it | camo without Intel help, black and zebra | $2,425 | [S v55.2] high; restore [W] medium |
| Druid 0-3-0 / 1-3-0 vines | whole map, by itself, one bloon at a time | no | camo, MOAB-class; lead without 1-x-x | $2,050; $2,400 | [G] [R] [N v53] high |
| Druid 0-5-0 brambles | grows 6 every 2 s until it covers the map; hits camo and blimps | no sign that it does | lead without 1-x-x | 1-5-0 $42,300 | [S v52.2 or 44.1] medium |
| Druid 2-0-0 lightning, 4-0-0, 5-0-0 storm | normal: starts within 35, then forks | no | purple; camo until 4-0-0 | $1,600; $7,800; $67,800 | [S] [N v54] high |
| Druid x-x-3+ Wrath | normal | yes by default | - | - | no global or wall note in [S]; medium |
| Wizard 1-0-0 Guided Magic | normal: 40 (60 at 3-0-0) | no | purple, lead; camo until x-x-2 | $425; 3-0-2 $2,925 | [S v45.3] [G] high |
| Wizard 0-0-3 Shimmer | normal: strips camo within 75 | no | it does no damage | $2,150 | [S v45.3] high |
| Wizard 0-0-4 Necromancer | not global: collects pops within 60, undead walk the track for 7 s | no for the undead | undead hit camo and purple | $5,150; 1-0-4 $5,325 | [S v45.3] high |
| Wizard 0-5-0 permanent phoenix | whole map, by itself | not confirmed (it flies) | purple; camo without x-x-2 | $60,650 | [S v45.3] high |
| Boomerang 3-0-0 Glaive Ricochet | normal 43, then jumps up to 80 (180 at 4-0-0) | no since v36 | lead without x-x-2, camo | 3-0-2 $1,795; 4-0-2 $3,795 | [S v55.2] [N v36] high |
| Boomerang 0-0-4 MOAB Press | normal: 57 | yes by default | its heavy shot hits blimps only, not the BAD | $4,715 | [S v55.2] high |
| Boomerang 0-0-5 MOAB Domination | huge: 100 for the heavy shot | no for the heavy shot | camo | $54,715 | [S v55.2] high |
| Alchemist, base | normal: 45 | no | camo | $550 | [N v37] [R] high |
| Alchemist 0-0-5 red potion | whole map, by itself, every 10 s | no sign that it does | BAD | $45,400 | [S v53.2] high |
| Ice 0-5-0 Absolute Zero | short freeze on the whole map, but only triggers with a bloon in its own range | no sign that it does | camo, lead and white unless buffed; blimps | $29,400 | [S v53.1] [N v47, v51] high |
| Ninja 0-0-1 Seeking Shuriken | normal: 47, homing | yes by default | lead | $700 | [S unstated version] medium |
| Ninja 0-0-5 Master Bomber | sticky bombs whole map, strongest blimp first | not confirmed | sticky bombs are for blimps only [R] | $48,400 | [S unstated version] [N v38] high |
| Spike Factory | normal: 34 (42 at 0-0-5) | no | lead until 2-x-x; does hit camo | $1,000; 0-0-5 $36,450 | [S v53.2] [R] high |
| Super Monkey 0-0-0 to 3-0-0 | normal: 50 | yes; 0-0-2 sees over walls only with the X-ray Ultra knowledge | camo until 0-0-2 | 0-0-2 $6,700 | [S v52.2] [R] high |
| Super 4-0-0 Sun Temple | normal: 65 | main blast no, mini avatars yes | camo without help | $127,000 | [S v52.2] [N v49] high |
| Tack 5-0-0 Inferno Ring | meteor whole map, every 4 s; the ring is short range | not confirmed | purple, camo | $50,230 | [S v52.2] high |
| Village 5-0-0 Primary Expertise | catapult whole map, every 2.5 s, hits camo | not confirmed | - | $31,400 | [S v52.2] high |
| Engineer and sentries | normal: engineer 40, sentries 45 to 50 from where they land | yes by default | sentries: lead, camo | 1-0-0 $850 | [S v54] medium |
| Beast Handler, all paths | normal: beasts stay inside a 50 to 60 circle | no | Eagle: blimps until stronger | 0-0-1 $440; 3-0-0 $3,230; 0-0-3 $3,420 | [S unstated version] high; walls [R] medium |
| Skywarden 0-2-0 (locked) | normal: 48 | no | purple; camo without 2-x-x | $655 | [N v56] [R] high |
| Mermonkey 0-0-5 (locked) | places its trance circle anywhere on the map | not confirmed | - | $35,380 | [S v55.2] high |
| Bloonscrapper 0-0-3 | drives itself after bloons over a large area | not confirmed | camo and blimps at base | about $2,750 | [N v58] high; price low |
| Bloonscrapper 0-0-4 | roams the whole map | not confirmed | not confirmed | about $5,750 | [N v58] high; price and name (Red-Activated Grind Engine) from one fan site, low |

### Towers: abilities (you press them)

| Ability | Reach | Needs line of sight? | What it cannot hit | Cost on Medium | Source and trust |
|---|---|---|---|---|---|
| Bomb 0-4-0 MOAB Assassin | whole map, one blimp, 750 damage, 30 s | no | non-blimps; DDTs without black popping | $5,475; 2-4-0 $6,375 | [S v53.1] high; walls [W] medium |
| Druid 0-4-0 Vine Crush | whole map, up to 10 bloons, 30 s | no sign that it does | camo and blimps not confirmed | 1-4-0 $7,300 | [N v53] high |
| Ninja 0-4-0 Sabotage | everything on screen at half speed for 15 s, 60 s | no | a slow only, no damage | $7,450 | [S unstated version] [R] high |
| Ice 0-4-0 Snowstorm | whole screen, freezes 6 s (3 s for camo, white, blimps) | no | lead | $8,400 | [S v53.1] high, price [N v56] |
| Glue 0-4-0 Glue Strike | whole screen, slows, +2 damage taken, 40 s | no | a debuff, no damage; does reach camo and blimps | $8,925 | [S v52.0] [N v55, v58] high |
| Glue 0-5-0 Glue Storm | same, repeats each second for 10 s | no | same | $24,925 | [S v52.0] high |
| Wizard 0-4-0 Summon Phoenix | whole map for 20 s, 45 s | not confirmed (it flies) | purple; camo without 0-4-2 | $10,650; 0-4-2 $11,250 | [S v45.3] [N v38] high |
| Spike Factory 0-4-0 Spike Storm | spikes over the whole track, 50 s | no | lead until 2-x-x | $12,900 | [S v53.2] [N v58] high |
| Sub 0-4-0 First Strike | strongest bloon on screen, 10,000 damage, 60 s | no | nothing named; hits camo | $15,425 | [S v55.2] high; walls [W] medium |
| Engineer 0-4-0 Overclock | buffs one tower you pick | does not apply | - | $15,350 | [S v54] high; whether the tower must be near is not confirmed |
| Ace 0-4-0 Ground Zero | whole screen, 700 damage, 35 s | no | nothing named; hits camo | $18,250 | [S v52.0] [R] high |
| Village 0-4-0 / 0-5-0 Call to Arms | buffs every tower on screen | does not apply | - | $30,950; $70,950 | [S v52.2] [R] high |
| Mortar 0-5-0 Pop and Awe | whole screen, 60 s | no | nothing named; hits camo | $46,900 | [S v53.2] high |
| Bomb 0-0-5 Bomb Blitz | passive, not pressed: whole screen when a life is lost, once per round since v57 | no | nothing named; hits camo | $34,075 | [S v53.1] high, once per round [R] |
| Super 0-0-4 Darkshift | moves the tower anywhere; its attack stays 57 | does not apply | - | $67,855 | [S v52.2] high |
| Mermonkey 0-4-0 Ice Jet (locked) | whole map for 3 s, 45 s | bounces off walls, so they do stop it | white | $10,725 | [S v55.2] high |
| Desperado 0-4-0 Marked to Pop (locked) | whole map, 45 s | not confirmed | - | $9,800 | [S v49.3] high |

### Heroes

| Hero and level | Reach | Needs line of sight? | What it cannot hit | Cost on Medium | Source and trust |
|---|---|---|---|---|---|
| **Psi L1** | whole map, by himself, one bloon at a time, sees camo | no | lead until L6, ceramic until L7, purple until about L11, MOAB until L14 | $1,000 | [G] [S unstated version] high |
| **Corvus L1 spirit** | spirit whole map; Corvus himself 50 | spirit no (it flies) | spirit punch: purple and lead | $1,325 | [N v40] [S v45.3] high; walls [W] medium |
| Etienne L1 | **not global:** drones stay inside his circle, 55 to 60 | no, they fly over walls | camo until L5 | $650 | [S unstated version] [W] medium |
| Etienne L8 / L10 | L8 camo sight for every tower on the map; L10 UCAV missiles whole map for 18 s | not confirmed for missiles | missiles are explosive: black | $650 | [G] [S unstated version] high |
| Rosalia L1 / L7 | near her workshop (radius 50); L7 ability chases over the whole map | not confirmed since the v58 rework | camo not checked | $875 | [N v58] high |
| Silas L6 | can attack from any Ice Monkey, wherever it stands | not confirmed | lead without Frostbite | $850 | [G] [S v50.2] [N v52] high |
| Silas L10 Frozen Burial | whole screen | no | - | $850 | [G] [S v50.2] high |
| Obyn L1 | normal: 43 | no | purple; camo without help | $650 | [G] [S v52.2] high |
| Adora L1 / L10 | normal: 45 to 54, doubled for 10 s by L3; L10 Ball of Light whole map for 12 s | not confirmed; one fan page says she sees past walls, low | purple | $1,000 | [S v45.3] high |
| Benjamin L7 Trojan | picks a random bloon; no range given | not confirmed | below pink, above MOAB | $1,200 | [S unstated version] medium |
| Striker Jones L3 | shell at the strongest bloon on screen, 16 s | not confirmed | cannot target the BAD | $700 | [S v52.2] high |
| Sauda L3 / L10 | L3 leap whole map; L10 runs down every track | not confirmed | - | $600 | [S v45.3] high |
| Gwendolin L10 Firestorm | whole map | no sign that it does | purple until L16 | $725 | [S v52.2] high |
| Ezili L10 MOAB Hex | whole map, one blimp | not confirmed | non-blimps; BAD until L20 | $550 | [S v45.3] [G] high |
| Churchill L10 MOAB Barrage | the 10 strongest blimps on screen | not confirmed | non-blimps | $2,000 | [S v44.1] high |
| Brickell L10 / L19 | Mega Mine goes on any water you pick; L19 Naval Tactics reaches every water tower | Mega Mine blast no since v33 | Mega Mine triggers on blimps | $900 | [G] [N v33] high |
| Geraldo L1 / L8 | normal: 40 to 45, but turrets, idols and nails can be placed anywhere; L8 Hot Sauce goes through walls | Hot Sauce no | - | $750 | [S v44.1] high |
| Quincy | normal: 50, arrows jump 50; L10 storm 100, not whole map | yes by default | lead; camo until L5 | $540 | [S v52.2] high |
| Pat Fusty | short: 24 to 30; L3 roar matches his circle | yes by default | - | $800 | [S v45.3] [N v54, v55] high |

### Easy to mistake for global or wall-ignoring

- Super 0-4-0 Tech Terror: its ability is a 70 circle, not the screen (0-5-0 is 120) [S v52.2] high.
- Village 0-0-4 Monkey City: its income boost works in its range only [R] high.
- Quincy's Storm of Arrows (100), MOAB Press (57), BADS (130), Apache rockets (84), Etienne's drones (his circle).
- Dart 3-0-0 Spike-o-pult and up: the balls bounce off walls, they do not pass through [S v53.1] high.
- Dartling 0-4-0 Rocket Storm: fired through walls until v30, not since [N v30] high.

## Useful on this account

Desperado, Mermonkey and Skywarden are locked. Whether Bloonscrapper is unlocked was not checked. One fan site says
it comes from the 3,500,000-pop Gift Box.

1. **Druid 1-3-0 ($2,400).** No aiming, no walls, any lane. Pair it with camo and blimp damage.
2. **Mortar 0-0-1 ($800).** Cheapest whole-map tower that ignores walls. Handles lead and camo. Must be aimed at a bend.
3. **Psi ($1,000).** Whole map, no walls, camo from level 1. Weak on crowds and cannot touch MOABs until level 14.
4. **Ace 3-0-0 ($2,800).** Blimp missiles for round 40 on maps full of walls.
5. **Bomb 2-4-0 ($6,375).** One button for 750 damage to a blimp anywhere.
6. **Buccaneer 4-0-2 ($13,000).** Whole-map planes with camo, when there is water. Late for Medium.
7. **Walls but short distance:** Boomerang 3-0-2 ($1,795), Wizard 3-0-2 ($2,925), Spike Factory at the exit ($1,000).

## Conflicts found

- **Advanced Intel plus Sniper.** `towers-military.md` (the Advanced Intel bullet and the agent note about pairing with a
  Sniper) and lesson L012 say this pair covers the whole map. Search summaries of both wikis say Intel only uses the
  drawn circle of the other tower, so Sniper, Mortar, Dartling and Ace add almost nothing. The stat sheets do list a
  small "dummy" circle for each of them: 20 for Sniper and Dartling, 30 for Mortar, 22 for Ace. The In The Loop win does
  not settle it, because nobody checked which bloons the Sub reached through the Sniper alone. Trust in the correction:
  medium until tested.
- **Advanced Intel in general still holds.** It covers the track wherever the circles of your other towers do, as
  `towers-core.md` and L179 now say (both were reworded on 2026-12-22 and call the Sniper case untested).
- **Etienne.** `heroes-in-game.md` says his drone chases bloons anywhere. The sheet and the wiki say inside his circle.
- **Rosalia.** Her old sheet says she shoots over walls from L7. The v58.0 rework lists only both weapons, faster
  pursuit and whole-map pursuit for that ability.
- **Ballistic Missile.** The v49.0 notes say it stopped ignoring walls. The wiki says that was a mistake, undone in v49.3,
  and the v55.2 sheet agrees.

## Not confirmed

- Advanced Intel with a Sniper. Test: Sub 2-0-0 with one Sniper and nothing else near a far lane; see if the Sub fires
  there. Two search summaries also disagree on whether a Heli shares its flying position or only its pad.
- Whether Advanced Intel lets the Sub fire past a wall that stands between it and the bloon.
- Whether walls stop the Phoenix, the Heli missiles, the Inferno Ring meteor, the Village catapult, Master Bomber,
  Etienne's UCAV missiles, or the hero abilities marked "not confirmed" above. Test: hold or select the tower and look for
  red shading. That works for towers, not for abilities.
- Whether Vine Crush can take camo or blimps.
- Whether Village Radar gives Carrier planes camo sight.
- Whether Overclock can target a tower far from the Engineer.
- Line of sight, camo and prices for Bloonscrapper beyond one fan site and the official text.
- Dan D'Monke was not researched.
- Anything changed in v58.1 or v58.2, since no notes were found. Many sheets are older than v58, and some hero sheets
  date from v44 and v45, so exact numbers may have moved.

## Method and sources (read 2026-12-22)

- Repo guides under `memory/semantic/`: towers-core, towers-primary, towers-military, towers-magic, towers-support,
  towers-meta, heroes, heroes-in-game, strategies, and `towers.json` for prices.
- Bloonology stat sheets, 25 towers and 17 heroes, found through
  https://github.com/hemisemidemipresent/cyberquincy/blob/HEAD/helpers/bloonology.ts (the old `.js` path is gone).
  Buccaneer: https://pastebin.com/raw/EuiGUBWs (v55.2). Sub: https://pastebin.com/raw/F9i5vPX9 (v55.2). There is no
  sheet for Skywarden, Bloonscrapper or Dan D'Monke.
- Official Steam notes, v8.1 to v58.0:
  https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=960090&count=400&maxlength=0
- Search summaries that quote bloonswiki.com and bloons.fandom.com. Those pages were not opened.
- Bloonscrapper names and prices: https://bloxodes.com/articles/btd6-bloonscrapper-upgrade-paths (one fan site, low).

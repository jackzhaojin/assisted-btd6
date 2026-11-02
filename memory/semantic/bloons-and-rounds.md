Purpose: what each bloon is, what it is immune to, and which rounds (1-100, standard round set) bring new threats - so the agent can prepare before they arrive.

Sources (retrieved 2026-11-01):
- https://github.com/hemisemidemipresent/cyberquincy/blob/master/helpers/enemies.js (speeds, layer health, children)
- https://github.com/hemisemidemipresent/cyberquincy/blob/master/jsons/round_sets/round_contents.json and .../regular.json (round contents, RBE, cash)
- https://basicallyaverage.com/what-pops-bloons/ (immunities and counters, updated Oct 2023)
- https://www.dexerto.com/gaming/bloons-td-6-pop-purple-bloons-btd6-1765576/ (purple immunities, Nov 2023)
- https://www.bloonswiki.com/Damage_type (via search summary: cold type can pop lead, glacier type merged in v25.0); superseded 2026-11-02 by the damage-type table on https://www.bloonswiki.com/Damage_types (cold cannot pop lead or white; glacier pops lead)
- https://www.bloonswiki.com/Ceramic_(BTD6) and https://www.bloonswiki.com/Lives (via search summaries)
- https://www.bloonswiki.com/Camo_detection (via search summary)
- Bloonology stat sheets linked from CyberQuincy, e.g. https://pastebin.com/raw/FK4a9ZSi (damage type of each upgrade)
- https://steamcommunity.com/app/960090/discussions/0/596272651478029114 (community "problem rounds" list, Apr 2025)

Version note: the standard round set has been stable for years; CyberQuincy round data last updated 2026-02-25. Alternate Bloons Rounds (ABR) is a different set and is NOT covered here.

## Bloon types

Speed is relative to a red bloon (CyberQuincy `enemies.js`, rounds <= 80). RBE = total layers to pop it completely.

| Bloon | RBE | Layer HP | Pops into | Speed | Special |
|---|---|---|---|---|---|
| Red | 1 | 1 | - | 1.0 | - |
| Blue | 2 | 1 | Red | 1.4 | - |
| Green | 3 | 1 | Blue | 1.8 | - |
| Yellow | 4 | 1 | Green | 3.2 | fast |
| Pink | 5 | 1 | Yellow | 3.5 | fastest small bloon |
| Black | 11 | 1 | 2 Pink | 1.8 | immune to explosions; small - splash can miss it |
| White | 11 | 1 | 2 Pink | 2.0 | immune to freezing/cold |
| Purple | 11 | 1 | 2 Pink | 3.0 | immune to energy, fire and plasma (most magic) |
| Lead | 23 | 1 | 2 Black | 1.0 | immune to sharp (and shatter, energy) - needs explosive, fire, normal or plasma damage |
| Zebra | 23 | 1 | Black + White | 1.8 | immune to explosions AND freezing |
| Rainbow | 47 | 1 | 2 Zebra | 2.2 | - |
| Ceramic | 104 | 10 | 2 Rainbow | 2.5 | tanky shell; needs damage, not just pierce |
| MOAB | 616 | 200 | 4 Ceramic | 1.0 | blimp: immune to many freezes/knockbacks |
| BFB | 3,164 | 700 | 4 MOAB | 0.25 | slow but huge |
| ZOMG | 16,656 | 4,000 | 4 BFB | 0.18 | |
| DDT | 816 | 400 | 4 camo regrow Ceramics | 2.64 | always camo; has lead and black properties (immune to sharp AND explosion); very fast |
| BAD | 55,760 | 20,000 | 2 ZOMG + 3 DDT | 0.18 | final boss blimp at R100; immune to all tower slowdowns (bloonswiki CHIMPS page, v55.1) |

### Properties (can be added to most bloons)
- **Camo**: invisible to towers without camo detection. Fix: a camo tower (Ninja natively; see `towers.md` for cheapest per tower) or a camo-removal effect (Ninja 0-2-0, Sub 3-0-0, Wizard 0-0-3, Engineer 0-3-0, Mortar 0-0-3). Village 0-2-0 gives camo detection to every tower in its radius.
- **Regrow**: regains popped layers over time up to its original type. Pop fast, or block it (Village 0-1-0 pauses regrow, Druid 0-2-0 and Engineer 0-3-0 remove it).
- **Fortified**: doubles layer health of leads, ceramics and blimps (fortified ceramic 20 HP, fortified MOAB 400 HP). First appears R45. Alchemist 0-2-0 strips it from leads/ceramics.
- From R81 ceramics become "super ceramics" (RBE 68, one rainbow child) and bloon health/speed ramp up (freeplay scaling).

## Damage types vs immunities

| Damage type | Cannot damage | Typical sources |
|---|---|---|
| Normal | nothing | Juggernaut, Red Hot Rangs, Full Metal Jacket, Heat-Tipped Darts, Hot Shots (tack), any tower buffed by Village 0-3-0 (MIB) |
| Sharp | Lead, frozen bloons | darts, tacks, boomerangs, shurikens, thorns, most base towers |
| Shatter | Lead (can hit frozen) | Spike-o-pult, Oversize Nails, Mermonkey trident, Buckshot - partially verified |
| Explosion | Black, Zebra, DDT | Bomb Shooter, Mortar, Wizard Fireball, Ace pineapples |
| Fire | Purple | Wall of Fire, Ring of Fire, Hot Shot (Buccaneer) |
| Energy | Lead, Purple | Wizard base bolt, Super Monkey Laser Blasts, Dartling Laser Cannon |
| Plasma | Purple | Super Monkey Plasma Blasts, Druid lightning |
| Cold | White and Lead (so Zebra too); Black is fine. Ice 2-0-0 Cold Snap switches to Glacier, which pops Lead but still not White (bloonswiki damage-type table, 2026-11-02) | Ice Monkey |
| Acid | nothing in standard play (only Frontier Legends Glass); pops lead and purple | Alchemist |
| Frigid | White and Zebra (passes through them) | Mermonkey Riptide line, Silas ice |

Rule of thumb: every defense needs, at the spot where bloons pass, (1) something that sees camo, (2) something that pops lead, (3) something that is not explosion-only (for black/zebra) and not magic-only (for purple), and (4) from R38 enough raw damage for ceramics.

## First appearances (standard rounds)

| Threat | First round | Next notable |
|---|---|---|
| Regrow | 17 (regrow yellows) | 25, 29, 36 |
| Black | 20 | 23, 31, 41 |
| White | 22 | 23, 31 |
| **Camo** | **24** (1 camo green) | 33 (33 camo), 36, 37, 42, 45, 47 |
| Purple | 25 | 32, 45 (camo), 48 |
| Zebra | 26 | 31, 41, 44 |
| **Lead** | **28** (6 leads) | 30, 37, 38, 45 (fortified) |
| Rainbow | 35 | 39, 42 (camo), 49 |
| **Ceramic** | **38** (2) | 43, 46 (fortified), 47, 49, 51 (camo) |
| **MOAB** | **40** | 50, 52-58 |
| Fortified | 45 (leads), 46 (ceramics), 62 (MOABs) | |
| Regrow ceramic | 59 | 67 (fortified camo), 72, 74, 76, 83 (per `rounds.json`; R63 is 75 leads + 122 plain ceramics) |
| Camo lead | 59 | 90, 95 (fortified camo regrow leads) |
| **BFB** | **60** | 65, 68, 72-79 |
| **ZOMG** | **80** | 85, 87, 88 |
| **DDT** | **90** | 93, 95, 99 |
| **BAD** | **100** | - |

## Danger rounds and what they need

Difficulty end points: Easy stops after R40, Medium after R60, Hard after R80, Impoppable/CHIMPS after R100.

| Round | What comes | What you need by then |
|---|---|---|
| 20 | 6 blacks | something that is not explosion-only (a bomb alone fails) |
| 22 | 16 whites | not freeze-only |
| 24 | 1 camo green | camo detection near the track; on Medium a leak is only 3 lives, but treat it as the camo deadline |
| 25 | 10 purples + regrow yellows | non-magic damage (darts, bombs, ninja are fine) |
| 28 | 6 leads | a lead popper (bomb, Red Hot Rangs, Full Metal Jacket, Wall of Fire, Heat-Tipped, Alchemist...) |
| 33 | 20 camo reds + 13 camo yellows | camo detection with enough attack speed - the first real camo test |
| 36-37 | camo regrow greens; leads + camo whites | camo and lead coverage at the same spot |
| 38 | first 2 ceramics + 14 leads | multi-damage attacks (ceramic has 10 HP) |
| 40 | first MOAB (616 RBE) | dedicated MOAB damage: Bomb 0-3-0 MOAB Mauler, Sniper 3-0-0+, Sub 0-3-0, abilities. A leak = game over on Medium |
| 45-49 | camo purples, fortified leads/ceramics, R49 = 4,771 RBE | scaled crowd + ceramic damage; camo everywhere it matters |
| 50 | 2 MOABs + 20 ceramics | MOAB DPS plus ceramic cleanup |
| 51 | 15 camo ceramics | camo + ceramic damage together; pop cash halves from here |
| 59 | 50 camo leads + regrow ceramics | camo AND lead at one spot, plus ceramic damage |
| 60 | first BFB (700 HP shell + 4 MOABs) | strong blimp DPS or MOAB Assassin-type abilities; Medium final round |
| 63 | 75 leads + 122 ceramics (14k RBE) | famous ceramic rush; ice/slow + heavy ceramic damage (community: 0-2-4 Ice near a radar village) |
| 76 | 60 regrow ceramics in ~1.8 s | burst ceramic damage at the entrance |
| 78-80 | 72 camo ceramics; 500 regrow rainbows; first ZOMG | late-game DPS; Hard final round is R80 |
| 90 | first DDTs | camo + lead + not-explosion damage that is fast enough |
| 95 | 30 DDTs + 500 camo regrow purples + fortified camo regrow leads | strongest mixed-property round before 100 |
| 98 | 8 ZOMGs + 30 fortified BFBs (327k RBE) | maximum blimp DPS |
| 100 | BAD | everything |

Per-round contents, RBE, cash and a `danger` flag for 1-100 are in `rounds.json`.

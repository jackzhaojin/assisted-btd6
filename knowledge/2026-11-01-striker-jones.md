# Striker Jones (Artillery Commander): research, 2026-11-01

Research note. Game facts for the agent belong in `memory/semantic/` once confirmed in play.

## Method and limits

bloonswiki.com returned 403 and bloons.fandom.com returned 402 to direct fetches, so I did not get the
full level 1-20 table. I did not try to get around either. Sources are web search result summaries
(which quote those wiki pages), plus two third-party pages that loaded. Level effects below are
partial: levels 2, 6, 9, 11-14, 16, 17 are not confirmed here. Read them from the in-game hero
info panel and write them into memory when seen.

Trust labels:
- HIGH: two independent sources agree, or it is a number named on a wiki page.
- MED: one wiki-derived summary, possibly out of date (the wiki said it was last updated for v52.2).
- LOW: single third-party page, inference, or sources disagree.

Source keys: [BW] bloonswiki.com Striker_Jones_(BTD6), Stats:Striker_Jones_(BTD6), Module:BTD6_stats/Striker_Jones
(via search summaries); [FW] bloons.fandom.com Striker_Jones_(BTD6) (via search summaries); [SB]
sarahs-btd6-site.onrender.com/docs/heroes/striker (fetched); [BG] bloon.games complete-guide-to-all-heroes-in-btd6
(fetched); [MT] metatierlist.com BTD6 tier list Oct 2025 (search summary).

## Basics

| Claim | Trust | Source |
|---|---|---|
| Cost by difficulty: Easy 595, Medium 700, Hard 755, Impoppable 840 (with Hero Favors 535 / 630 / 680) | MED | [BW]. [SB] lists 645/750/810/900, which conflicts; it may be an older version. Check the shop price in game |
| Hero shop unlock price 1500 Monkey Money (a Monkey Money cost, not to be spent) | LOW | [BG]. Do not spend; project rule |
| Primary attack: bazooka shell that explodes bloons and knocks them back | MED | [FW] |
| Base stats (older): pierce 10, damage 1, attack speed 1.2s; attack cooldown 1s to 0.8s at level 11; range 55 to 58 at level 12 | LOW | [SB], [BW] stats page summary, mutually inconsistent |
| No camo detection upgrade for him | LOW | [SB] |
| Tier: C in an Oct 2025 tier list; A in [SB] ("very useful abilities, otherwise limited") | LOW | [MT], [SB] |
| Levels at normal leveling speed (100%); reaches 20 before round 100 | LOW | [SB] |

## Abilities

| Ability | Unlock | Cooldown | Effect | Trust |
|---|---|---|---|---|
| Concussive Shell | level 3 | 16 s per [BW] stats module and [SB]; 45 s per one [BW] snippet; 11 s after level 15 | Guided shell that stuns whatever bloon it hits; was changed to follow target priority; stuns runaway MOABs and ceramics | MED; cooldown figures conflict, so read it in game |
| Artillery Command | level 10 | 80 s ([BW] stats module) | Resets ability cooldowns on all Bomb Shooters and Mortar Monkeys; at level 20 also gives them double damage and double pierce for 10 s | MED |

Keys: no source gave a hero-specific key. Per `knowledge/2026-11-01-hotkeys-and-abilities.md`, PC
abilities are on 1-0 in purchase order (hero abilities included), but the Apple Arcade Mac build may map 1 2 3 to
upgrades instead. Confirm in play which key fires which ability, and keep clicking the ability icon as a fallback.
Trust LOW for any key claim.

## Level effects found (partial)

| Level | Effect | Trust | Source |
|---|---|---|---|
| 1 | Bazooka shell with knockback | MED | [FW] |
| 3 | Concussive Shell unlocked | HIGH | [BW], [FW], [SB], [BG] |
| 4 | All Bomb Shooters and Mortar Monkeys on screen attack about 10-11% faster | MED | [FW], [BW] |
| 5 | Explosives get a 50% chance to pop Black bloon properties (black bloons are normally immune to explosions) | MED | [FW] |
| 7 | Conflict: "pops 2 layers per shot" vs "Target Focus ability from 7+" | LOW | [FW] vs activated-abilities page |
| 8 | Bomb Shooters near Jones: +5% range, +25% pierce, a further 10% attack speed | MED | [FW] |
| 9 | More attack speed, plus stronger Concussive Shell pierce, damage and stun | LOW | [BW] summary |
| 10 | Artillery Command unlocked (cooldown reset on Bomb/Mortar) | HIGH | [BW], [FW], [BG] |
| 15 | Concussive Shell cooldown 11 s | MED | [FW] |
| 18 | Bomb Shooters and Mortar Monkeys +10% attack speed | MED | [FW] |
| 19 | All explosives can pop Black bloon properties; one source says local and global buffs become permanent | LOW to MED | [FW] summary |
| 20 | Artillery Command also doubles damage and pierce of all Bomb Shooters and Mortar Monkeys for 10 s | MED | [FW] |

Unconfirmed: levels 2, 6, 9 (exact), 11, 12, 13, 14, 16, 17. Likely small stat steps (range, attack
speed, damage) given 11 and 12 above, but that is a guess.

Buff scope: the global buffs name Bomb Shooters and Mortar Monkeys. Whether Dartling Gunner, Cannon
type towers, or other explosive towers get them is not stated in any source I read, so assume they
do not. The task prompt's guess that Dartling counts is not supported. LOW.

## Placement and towers

- Local buffs (level 8 range/pierce/speed) apply to towers near him, so place Jones next to the
  Bomb Shooters and Mortars. [FW] says "near Jones"; the radius was not given. MED.
- Hero is a ground unit with a modest range; put him near a lane bend or entrance where bloons
  pass close, on a ground spot (not water). Common sense, LOW; no Striker-specific placement guide
  was found.
- Cheap, no-micro pair on an Easy beginner map: Bomb Shooter and Mortar Monkey are exactly his
  buffed towers [SB], [BG]. Add some Dart or Boomerang Monkeys for camo-free early pops, and a
  Monkey Sub or Ace only if the map suits. LOW to MED (the pairing is HIGH, the specific
  extras are my inference).
- A [MT]/wiki note says Destroyer plus Jones with stun bonuses can trivialize late game; not
  relevant for Easy. LOW.

## Biker Bones skin

Cosmetic hero skin for Striker Jones in BTD6, added in v9.0, costs 2,500 Monkey Money, no gameplay
change (distinct from Hero Alts, which in Battles 2 do change abilities). MED, bloonswiki
Biker_Bones_(BTD6) via search summary. Do not buy it; project rule against spending currency.
A shapes.inc page gave a different version (3.0); ignore it, it is a fan profile.

## Simple plan for Easy (40 rounds, 200 lives)

This is my synthesis, not a sourced guide. LOW trust, to be tested.

1. Round 1: place Jones (595 cash on Easy per [BW]; if the shop shows another price, use that)
   near the first lane curve, or a dart monkey first if cash is tight.
2. Next cash: a Bomb Shooter beside him, then a Mortar Monkey, then more Bomb Shooters. Upgrade
   Bomb Shooters toward Bigger Bombs / Heavy Bombs, and Mortar toward Bigger Blast.
3. Level 3 (about round 6-10): Concussive Shell becomes available. Fire it when a MOAB or ceramic
   cluster is about to leak.
4. Level 10: Artillery Command. Fire it on ceramic / MOAB rounds to reset Bomb and Mortar abilities
   and, at level 20, double their damage.
5. Camo: Bomb Shooter and Mortar do not see camo by default and he has no camo upgrade [SB]. Easy
   camo shows up around rounds 24+, so buy at least one camo answer: a Dart Monkey with Camo/
   Lead sight path, or a Monkey Village with Camo Detection, or a Ninja. LOW.
6. Lead: explosives pop lead, so no extra tower needed. HIGH (general BTD6 fact).
7. MOABs: Bomb Shooter 2-x and Mortar upgrades plus Concussive Shell; 40 rounds on Easy has
   modest MOAB count (first MOAB round 12 on standard track, BFB later by 39-40). MED (from
   general knowledge, unverified here).
8. Weakness: black bloons need level 5/19 explosive upgrade, otherwise bombs ignore them; keep a
   non-explosive tower on lanes.

## Open questions to settle in play

- Exact price on the Apple Arcade Easy shop.
- Cooldown shown for Concussive Shell and Artillery Command; which key fires each.
- Radius of the "near Jones" local buff.
- Whether Dartling or Cannon towers get any of his buffs.

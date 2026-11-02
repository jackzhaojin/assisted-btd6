# Corvus (Spirit Walker): spellbook and mana, 2026-11-01

Research note. Game facts for the agent belong in `memory/semantic/` once confirmed in play.

## Method and limits

bloonswiki.com returned 403, bloons.fandom.com returned 402, and the breezewiki mirror sits behind
an Anubis bot wall. I did not try to get around any of these. Everything below comes from web
search result snippets plus two Steam forum threads that did load. No page gave a full
level 1-20 table or a full spell cost table, so the cost mapping at the bottom is partly inferred.

Trust labels:
- HIGH: stated on a wiki page snippet that names the number, matches a second source or the game.
- MED: one wiki or fan table, possibly out of date (Corvus was released in v40.0, Dec 2023, and
  rebalanced in v40.1 and later; some figures predate that).
- LOW: single forum post, inference, or my guess.

## Basics

| Claim | Trust | Source |
|---|---|---|
| Corvus, the Spirit Walker, is a hero released in BTD6 v40.0, balance changes in v40.1 | MED | bloonswiki update history v40.0 / v40.1 (snippet titles) |
| Mana pool is 800 | MED | bloonswiki Corvus (BTD6) snippet |
| Starts with Spear, Repel, Nourishment; unlocks more and enhances old ones by level; full set is 16 spells, last one by level 13 | MED | bloonswiki Corvus (BTD6) / Spellbook snippets |
| Passive mana regen is 2 per second, only while bloons are still spawning in the round | MED | bloonswiki Corvus snippet |
| Main mana income is popping or hitting Haunted bloons, which explode and give mana on death | MED | bloonswiki Corvus snippet |
| Soul Harvest (level 3): blast on up to 20 bloons in range, restores 100 mana plus 1 per damage dealt; gain depends on bloon type hit, best on ceramics and MOABs | MED / LOW for the best-target tip | bloonswiki snippet; Steam thread 4034725629420085314 |
| Spirit Walk (level 7): teleport Corvus to any placeable spot | MED | bloonswiki snippet |
| Dark Ritual (level 10): damage aura that makes mana from damage dealt; duration raised 6s to 12s in v40.1 | MED | bloonswiki v40.1 notes snippet |
| Spiritual Attunement (level 11): Spirit gets up to +150% damage and +20% speed with a full mana pool | MED | bloonswiki snippet |
| Level 9: Soul Barrier scales with max mana | LOW | Steam thread |
| Level 19: Haunted bloons can target MOAB-class; Haunted explosion damage rises at a higher tier | LOW | bloonswiki snippet, unclear tiers |

The Spirit is a second unit that Corvus sends along the track (he "walks" it), and spells mostly
change how the Spirit behaves. Mana is spent per cast, and some toggle spells also drain mana per
second until dismissed. I could not confirm a level-by-level list of all 20 levels beyond the
unlocks above; treat the level 1-20 table as not found.

## Spells found

Channel (toggle) spells have a cast cost plus a per-second drain.

| Spell | Cost | Level | Effect | Trust |
|---|---|---|---|---|
| Spear | 100 + 10/s | 1 | Spirit throws high-pierce bouncing spears; great vs hordes, weak vs a single target | MED |
| Repel | 150 | 1 | Forcefield pushes bloons back toward the entrance; hits MOABs from level 12 | MED |
| Nourishment | all mana | 1 | Converts all mana to hero XP (a later patch/level 20 adds cash); 60s cooldown | MED |
| Echo | 300 | 3 | Duplicates the Spirit; 25s duration, 55s cooldown. Core of the kit, pairs with Ancestral Might and Overload | MED |
| Haste | 75 (older), maybe 50 now | 3 | Spirit moves and turns much faster | LOW |
| Soul Barrier | 40 or 50 (sources conflict; 75 to 50 cut noted) | 4 | Temporary bonus lives from current mana; 10s duration, 60s cooldown | LOW |
| Trample | 180 | 4 | Spirit charges forward along the track; strong vs ceramics, one-shots fortified at 10+ | MED |
| Aggression | 50 + 5/s (cut from 80) | 5 | Spirit attack speed up | MED |
| Vision | 170 | 5 | Removes camo from what the Spirit hits; 15s duration, 30s cooldown | MED |
| Frostbound | 220 (was 190), 60s cooldown | 5 | Freezes or slows bloons, no pierce cap; slows MOABs at 9+ | MED |
| Ember | not found (guess 150) | 6 | Spirit drops fire droplets on the track | LOW |
| Malevolence | 60 + 6/s | 7 | Corvus himself fires (80 pierce), bound to the Spirit | MED |
| Ancestral Might | 550 | 7 | 15s duration, 90s cooldown; Spirit damage 50 / 150 / 270 by level band (7, 13, 20); disables most other spells while active | MED |
| Storm | 120 + 12/s (was 15/s) | 8 | Single-target and anti-MOAB damage | MED |
| Recovery | not found | 10 | Stops all spells and the Spirit's attacks, cools spells 2x faster | MED effect, no cost |
| Overload | 620 per wiki (was 520) | 13 | Big explosion; 10s duration, 90s cooldown; one-shots fortified MOABs with Echo | MED |

## Mapping the in-game costs

In-game costs seen: 100, 50, 60, 120, 150, 300, 50, 180, 220, 150, 550, 800, 40, 170.

| Cost | Best match | Confidence |
|---|---|---|
| 100 | Spear | HIGH |
| 50 | Aggression | HIGH |
| 60 | Malevolence | HIGH |
| 120 | Storm | HIGH |
| 150 | Repel | MED |
| 300 | Echo | HIGH |
| 50 (second) | Haste or Soul Barrier | LOW |
| 180 | Trample | MED |
| 220 | Frostbound | MED |
| 150 (second) | Ember (guess) | LOW |
| 550 | Ancestral Might | HIGH |
| 800 | Overload? Wiki says 620, so unexplained; could be a newer patch or Recovery | LOW |
| 40 | Soul Barrier | LOW |
| 170 | Vision | HIGH |

Check by reading each spell's tooltip in game; use this table only as a prior.

## What matters most for a beginner on Medium maps

All LOW (my synthesis plus forum opinion): Corvus is top-heavy, weak before roughly level 7-10.
- Early: Nourishment (spend mana as XP to level faster), Spear to clear bloon groups, Repel to buy time.
- Mid: Echo (best value), Trample vs ceramics, Soul Harvest for mana, Frostbound/Vision when camo or MOABs appear.
- Late: Ancestral Might with Echo, Overload from level 13. Watch the 800 mana cap and cooldowns.
- Soul Barrier is an emergency leak buffer, not a plan.

## Sources

- bloonswiki.com Corvus_(BTD6), Spellbook, Ancestral_Might, Malevolence, Overload_(BTD6), Update_history Version_40.1 (search snippets only; pages 403)
- bloons.fandom.com Corvus_(BTD6), User_blog:Redybird/Corvus'_Spellbook, Frostbound, Vision, Echo (search snippets only; pages 402)
- https://steamcommunity.com/app/960090/discussions/0/4034725629420085314 (loaded, single player opinion)
- https://steamcommunity.com/app/960090/discussions/0/4692280123603305508 (loaded, no costs)

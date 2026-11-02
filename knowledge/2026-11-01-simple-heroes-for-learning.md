# Simple heroes for a learning agent: place-and-forget vs fiddly

Date: 2026-11-01. Web search only. bloonswiki.com returned 403 and the fandom page 402 to
direct fetch, so everything below comes from search snippets, mostly low-quality or dated
tier-list sites. Trust labels: HIGH = official wiki snippet, MED = two or more independent
snippets agree, LOW = single snippet, memory or inference. Verify LOW items in game and
record results in `memory/semantic/` (not touched by this note).

Question: on Medium maps, which owned heroes are simplest (no spells, mana, aiming or micro)
and which are complicated?

## Findings, with trust

- Quincy and Gwendolin are the usual beginner picks because of simple abilities. MED
  (progameguides / bloon.games snippets). Quincy is said to fall off after round 60. LOW
  (community comment, irrelevant for Medium, which ends at round 60).
- Obyn is rated highly, is "the best free hero" by one list, and buffs attack speed and pierce
  of nearby towers. MED. He works best next to magic monkeys. LOW.
- Benjamin is "fairly passive" (earns money while you do other things). LOW. Fits an agent
  that forgets to micro; earlier in-repo notes also cover Benjamin runs.
- Pat Fusty is rated great for beginners by one guide, C tier by another. LOW (mixed).
- Ezili is D tier in one list; gets a late MOAB-killing ability. LOW.
- Etienne gives global camo detection (drones, UCAV). MED. Rated A tier by one list, D tier
  by a 2024 list. LOW (disagreement).
- Geraldo has no abilities but a shop of limited-quantity items bought with cash, some
  consumable, some placeable. MED (wiki panel text via snippet). Top tier in several lists.
  The shop is a UI step per purchase, not place-and-forget.
- Corvus has an inventory panel called the Spellbook (wiki). HIGH on the name. That spells
  use mana and need manual casting is LOW (memory, no snippet said so). No source rated him.
- Adora's main draw is the Long Arm of Light, a ranged ability on one target; she cannot see
  camo without help. MED. S tier (Pocket Gamer, version 56.3) vs A tier (Gamertweak). LOW.
- Psi sees camo, needs constant upgrades, strong when Psionic Scream is maxed. LOW to MED.
- Striker Jones: A tier on two lists, no snippet on targeting. Targeting claim is LOW
  (inference from the task statement).
- Churchill: B tier on one list only. LOW. Needs ability use (memory, LOW).
- Admiral Brickell: low tier but "very very good on water maps". LOW. Water only.
- Dan D'Monke: not found in any source. Unverified, may not exist under that name.

## Beginner ranking, simplest first

1. Obyn - place near Druids or the main killers; his buff is automatic. Shines early to mid game on any map.
2. Quincy - place near the first choke and forget; ability is optional. Shines rounds 1-30.
3. Gwendolin - place on the path with fast-firing towers; fire is automatic, Heat It Up is optional. Shines mid game.
4. Benjamin - place anywhere safe for income; skip Biohack. Shines when a long game needs cash.
5. Pat Fusty - place on the path; rally ability optional. Shines against groups of weak bloons.
6. Ezili - place on the path; ignore Sacrifice until late. Weak early, shines late vs MOABs.
7. Etienne - place and let drones run; he is worth it for camo cover, not damage.
8. Admiral Brickell - water maps only; otherwise skip.
9. Captain Churchill - ability and positioning matter; skip until the agent handles abilities.
10. Striker Jones - targeting and bomb placement; skip for now.
11. Adora - ability and sacrifice management; skip for now.
12. Psi - constant upgrading and camo reliance; skip for now.
13. Geraldo - shop purchases per round; strong but the agent must manage items.
14. Corvus - spellbook and mana; hardest of the set.

Rank 1-6 is MED for order within the group and LOW for exact positions (no source ranks
ease of use directly). Rank 7-14 is mostly inference from ability type.

## Sources (search snippets)

- https://progameguides.com/bloons-td/best-heroes-in-bloons-td-6/
- https://bloon.games/btd6-heroes-for-beginners-which-hero-should-you-start-with
- https://www.pocketgamer.com/bloons-td-6/tier-list/
- https://commonsensegamer.com/bloons-td-6-hero-tier-list-nkfe/
- https://gamertweak.com/bloons-td-6-tier-list
- https://www.dexerto.com/gaming/bloon-td6-best-heroes-1767215/
- https://nerdlodge.com/btd6-adora-guide
- https://www.bloonswiki.com/Heroes_(BTD6) (snippet only)
- https://bloon.games/who-is-the-best-hero-in-btd6-full-comparison

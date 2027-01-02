# Tower guides: why and when each monkey is built, research, 2026-11-02

Jack asked for grounded, current-patch research on every monkey: crosspaths, usage, ratings, strengths,
buffs, ranges, strategies, and above all the general consensus on why and when each one gets built. The
result is tower knowledge in two layers: a short core (`towers-core.md`) loaded into the agent's
instructions every game, and five detailed guides it reads with `recall`. Plus corrections to the older
reference files, and a change so the agent can recall one tower instead of a 70 KB file.

## What changed

| File | What |
|---|---|
| `memory/semantic/towers-core.md` | the fundamental layer, always loaded: one line per monkey (why and when, go-to builds, the catch), patch facts that change play, agent gotchas; about 10 KB |
| `memory/semantic/towers-primary.md` | Dart, Boomerang, Bomb, Tack, Ice, Glue, Desperado |
| `memory/semantic/towers-military.md` | Sniper, Sub, Buccaneer, Ace, Heli, Mortar, Dartling, plus Military Only coverage |
| `memory/semantic/towers-magic.md` | Wizard, Super, Ninja, Alchemist, Druid, Mermonkey, Skywarden |
| `memory/semantic/towers-support.md` | Banana Farm, Spike Factory, Village, Engineer, Beast Handler |
| `memory/semantic/towers-meta.md` | patch state and v54.0-v57.4 balance table, tier lists compared, carries by stage, how to pick a crosspath, threat answers |
| `memory/semantic/towers.json` | v57 prices (earlier commit), `xp_to_unlock` per upgrade, corrected notes and camo/lead fields |
| `towers.md`, `combos-and-theory.md`, `bloons-and-rounds.md`, `strategies.md`, `monkey-knowledge.md`, `lessons.*` | corrections listed below |
| `src/assisted_btd6/memory/semantic.py` | `recall` takes `file#section` or a bare tower name and returns one `## ` section |
| `agent/prompts.py`, `agent/brain.py` | `towers-core.md` is appended to the player and reviewer system prompts (read per call, constant within a game, so the prompt still caches) |
| `agent/tools.py` | the `recall` description names the guides and the section syntax |
| `AGENTS.md` | working agreement: tower knowledge is core memory; update guides, core, `towers.json` and `[game] version` after a patch |

Every tower section follows one template: why and when people build it (the core), strengths and weaknesses,
paths at a glance, a crosspath table (Medium totals, what the side path adds, when, rating), range and key
numbers, buffs it wants and gives, ratings per stage, patch changes v54.0-v57.4, and agent notes (aiming,
abilities, water, footprint, tower XP, clicking).

## Method

- **bloonswiki.com fetched directly** with curl (earlier notes in this folder say it returned 403; on
  2026-11-02 it served 200). Downloaded and converted to text: 26 tower pages, 24 Stats pages, 25 Update
  history pages, 6 Strategy pages (only Dart, Sniper, Ninja, Engineer, Buccaneer and Alchemist have one),
  234 tier 3-5 upgrade pages, and the patch pages for v54.0, v55.0, v56.0-56.3 and v57.0-57.4.
- **Crosspath advice comes mainly from the upgrade pages.** Each tier 3-5 page has a Strategy section that
  names the preferred crosspath and why, with a "last updated for" version (mostly v49-v57). These were
  extracted into one digest per tower and are the backbone of the crosspath tables.
- **Community consensus** from web search: Steam discussions, guide sites, crowd-voted lists (unduel), and a
  community CHIMPS-by-path list (v43.x, May 2024, the newest path-level list retrievable). Reddit and
  bloons.fandom.com (402/403) could not be fetched; Reddit mirrors were down.
- **Five research agents in parallel** (one per category plus one for cross-tower meta) worked from the same
  brief and local sources, then each section was spot-checked against the patch pages before it went in.
- **Prices checked by script**: every Medium price in `towers.json` against the wiki tower pages and the
  v56/v57 patch notes. Build totals in the guides were computed, not typed.

## Decisions

- **Split by category, plus a meta file**, instead of growing `towers.md`. The guides run 47-70 KB each, so
  `recall` now returns one section on request: `recall Sniper` finds the `## Sniper Monkey` section, and
  `towers-military#Heli` picks a section in one file. Exact title beats a whole-word prefix, then any prefix,
  then a whole word inside the title ("Village" finds "Monkey Village"); tower guides win ties ("Ninja" is the
  monkey, not the Ninja Kiwi rules in `coop.md`). A tower section is 6-12 KB.
- **Two layers, and the core is always loaded.** Jack asked for this research to be fundamental, not
  something the agent has to remember to look up. `towers-core.md` distils the guides into about 10 KB
  (26 rows plus patch facts and gotchas) and goes into the system prompt of every play and review call.
  It sits after the fixed instructions and only changes between games, so caching still works. Its prices
  were checked by script (30 totals) and a test fails if a guide gains a tower the core lacks. The
  detailed guides stay behind `recall` because all five together are about 300 KB.
- **`towers.md` stays** as the quick table (prices, hotkeys, controls, role matrix, heroes) and now points to
  the guides.
- **Ratings are labelled by source.** No trustworthy 2025-26 tier list exists: most "2026 tier list" pages
  are SEO copies with factual errors. Letter grades in the guides are either from a named source with its
  version or marked "synthesized" (trust low). The reasons matter more than the letters.
- **Knowledge, not scripts.** The guides say why players build something and when it pays off. No build
  orders by round, per the project's first non-negotiable.
- **The account counts as v57.x.** The wiki lists BTD6+ (Apple Arcade) at v55.1, but that page was last
  edited in June. The account's own screens show Skywarden in the Gift Box (v56.0) and the Insta Store tab
  and round-100 "pick one of three Insta Monkeys" challenges that arrived in v57.0. So the v56/v57 changes are
  treated as live. `[game] version` in `config/btd6.toml` is still empty; set it from Settings on the laptop.

## Findings that change play

- **Sniper (v57.1)**: 0-4-0 / 0-5-0 / 0-5-2 bullets are sharp again, so they do not pop lead unless the sniper
  has 1-x-x (or an active ammo crate). The account's 2-5-0 is fine.
- **Supply Drop (v57.0)**: an Ammo Swap toggle switches between the cash crate and an ammo crate on a shared
  cooldown. For income, check it is on the cash crate. The wiki's v57 mechanics text says firing one still
  fires the other ready cash drops, though the in-game description no longer says so.
- **Heli Pilot defaults to Follow Mouse on PC** and would chase the agent's cursor. Set Lock in Place or
  Patrol Points after placing, or buy 2-0-0 Pursuit.
- **Dartling** has a Locked aim option from 0-0-0, so it is usable without BADS.
- **Mortar 0-0-1 sees camo** since v56.0 ($800 total); Signal Flare (0-0-3) is still the team decamo.
- **Druid 4-0-0 Ball Lightning** has camo on all attacks since v54.0 ($7,800).
- **Desperado 3-0-0 Big Iron** pops lead since v56.0 ($1,900).
- **Ice 3-0-0 Ice Shards** already removes camo and regrow ($2,400); base Cold cannot pop lead or white,
  Cold Snap's Glacier pops lead.
- **Alchemist potions are acid**: they pop every type including lead and purple, but it has no camo.
  The lead-giving buff is 2-0-0 Acidic Mixture Dip, not 1-0-0.
- **Glue (v57.0)**: Glue Splatter cheaper, Glue Strike pricier, glue durations cut (MOAB Glue holds blimps
  6.75 s, Stickier Glue 18 s).
- **Heli MOAB Shove** no longer moves ZOMGs (v57.0).
- **Consensus picks** (meta file): support carries the value in every serious list (Alchemist top path,
  Village 2-2-0 with Jungle Drums, MOAB Glue, Perma-Spike). Standard-mode carries most sources agree on: early
  Darts, Ninja 4-0-1/4-0-2 with an Alchemist 4-2-0, Sniper (needs no careful placement), Sub 2-0-3 and
  Buccaneer on water, Druid 1-3-0 and Heli on single-lane maps, Bomb 2-3-0 for the first MOAB.

## Review pass (fresh fact-checkers, 2026-11-02)

Because these files are core memory, each guide got a second, independent agent that did not write it and
was told not to trust it. Each checked prices and build totals by script against the wiki, patch claims
against the update histories and v54.0-v57.4 notes, mechanics against the tower and stats pages, crosspath
picks against the upgrade strategy sections, and policy (no dashes, no scripted build orders, no settings or
currency advice). They fixed only what a source showed wrong, in place.

| Guide | Claims checked | Prices and totals | Fixes |
|---|---|---|---|
| towers-primary | about 350 | all correct except the Fan Club headcount (itself plus 9 others) | 12 |
| towers-military | about 450 | all correct | 13 |
| towers-magic | about 400 | all correct | 15 |
| towers-support | about 350 | all correct | 8 |
| towers-meta | about 200 | all correct except the Condor cell and the side-path cost range | 18 |

Typical fixes: an impossible upgrade sequence in a summary (2-3-0 to 0-4-1), wrong version tags on quotes,
the Elite Sniper's targeting rule, Ice's blimp interactions (Snowstorm), Skywarden being the second-cheapest
tower (after the Dart), and Icicles R63 advice predating its v54.0 rework. They also found advice in
`towers.md` and `towers.json` to bind hotkeys in Settings, which the agent must never do; reworded to say
the agent places towers only by hotkey and Jack decides about binding keys. Other cross-file fixes: Monkey
Bank pays $225 per round, no Glue or Bomb path sees camo, Sub footprint radius 7, and the account profile's
camo-removal options. Conflicts the wiki itself cannot settle are tagged [unverified] in place.

## Corrections to older notes (all verified against bloonswiki pages or patch notes)

- `towers.md`, `towers.json`: Mortar camo and Heavy Shells code; Ice Cold Snap, Arctic Wind, Embrittlement;
  Desperado lead; Alchemist damage type; Druid camo; Skywarden facts (range 48, sharp, plasma 0-2-0, v57 prices);
  Spike camo caveat; Jungle Drums (15% cooldown, about 17.6% faster); Monkey Business also discounts placement;
  Heli movement; Dartling Locked; Sniper v57.1; Buccaneer works as an opener; Engineer Bloon Trap (v57.0);
  Beast Handler birds carry bloons to a drop-off point you set.
- `combos-and-theory.md`: cold vs lead settled; camo and decamo lists; Acidic Mixture Dip is 2-0-0; glue
  durations; Dartling and Heli cursor traps; Military Only ends at R60 (confirmed); Brickell's v57.0 rework;
  Supply Drop toggle; farm Bank, IMF Loan, Wall Street and banana pickup radius numbers.
- `bloons-and-rounds.md`: cold, acid and frigid immunities; BAD is immune to tower slowdowns.
- `strategies.md`: last useful farm buy is about R27-28 on Easy and about R64 on Hard.
- `monkey-knowledge.md`: Cheaper Maiming (Maim MOAB is $6,300, so $5,300 with it, as seen in game) and Budget
  Clusters (Cluster Bombs has been $700 since v47.0).
- `lessons` L045: the dollar amount had been lost to shell quoting; repaired through the lesson store's
  `rewrite`, which keeps the old text as a "was:" note.

## Open questions (verify in play)

- The exact game version on the Apple Arcade build (Settings). Set `[game] version` once known.
- Whether one Supply Drop still fires the others after v57.0 (the wiki says yes; confirm in a game with two).
- Whether Ice 0-2-4 Icicles is still the R63 answer after its v54.0 rework.
- Skywarden has almost no community consensus yet and is locked on the account; its section is provisional.
- `rounds.json` (CyberQuincy, from game data, ~v52-53) and the wiki strategy prose disagree on R75 (7 vs 6
  BFBs), R76 (60 vs 75 regrow ceramics) and R90 (50 vs 500 fortified camo regrow leads). `rounds.json` stays
  the reference; watch those rounds in play.
- v58 is due at the end of 2026 with a new Support tower; redo the affected sections when it lands.

## Sources

Each guide ends with its own source list. The main ones, all retrieved 2026-11-02:

- https://www.bloonswiki.com/Update_history:Bloons_TD_6 and the per-version pages (v54.0-v57.4)
- https://www.bloonswiki.com/<Tower>_(BTD6), https://www.bloonswiki.com/Stats:<Tower>_(BTD6),
  https://www.bloonswiki.com/Update_history:<Tower>_(BTD6), https://www.bloonswiki.com/Strategy:<Tower>_(BTD6)
- https://www.bloonswiki.com/<Upgrade>_(BTD6) for all 234 tier 3-5 upgrades (Strategy sections)
- https://www.bloonswiki.com/Bloons_TD_6%2B (BTD6+ update lag)
- https://www.bloonswiki.com/Damage_types, https://www.bloonswiki.com/Strategy:Military_Only,
  https://www.bloonswiki.com/Strategy:CHIMPS
- Community and tier lists, with trust notes: see `towers-meta.md` section 2

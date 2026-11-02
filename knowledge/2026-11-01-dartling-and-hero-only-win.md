# Dartling-only plus one hero: paths, aiming, XP, heroes, maps, Dark Magic Club goals

Date: 2026-11-01. Web search only. bloonswiki.com returned 403 to direct fetch and the
fandom mirror was blocked, so everything comes from search snippets. Trust labels: HIGH =
quoted by a wiki snippet, MED = several snippets agree, LOW = memory or inference. Verify
LOW items in game and record results in `memory/semantic/` (not touched by this note).
Game version the wiki was last checked against: 55.1.

## 1. Dartling Gunner

### Upgrade tree and XP

Tree as the snippets give it (tier numbers inferred from order). Paths 2 and 3 are the
ones that matter for a bot.

| Path | T1 | T2 | T3 | T4 | T5 |
|---|---|---|---|---|---|
| 1 | Focused Firing (150 XP, $300 Med) | Laser Shock | Laser Cannon | Plasma Accelerator (12,500 XP) | Ray of Doom |
| 2 | Advanced Targeting (130 XP) | Faster Barrel Spin (700 XP) | Hydra Rocket Pods (2,700 XP, ~$4,500 Med) | Rocket Storm | M.A.D. |
| 3 | Faster Swivel (110 XP) | Powerful Darts (650 XP, $1,200 Med) | Buckshot (3,000 XP) | Bloon Area Denial System, BADS (15,000 XP) | Bloon Exclusion Zone |

- XP costs: HIGH for the ones listed (bloonswiki upgrade pages, fandom upgrade list).
  Plasma Accelerator 12,500 and Hydra 2,700 are fandom-only, MED. Laser Shock, Laser Cannon,
  Rocket Storm and all tier 5 XP costs were not found. LOW: tier 5 is much more than tier 4.
- Cash: the Hydra price disagrees by source, $4,500 (bloonswiki, v55.1) vs $4,800 (undated
  fandom). Use $4,500 and read the real price in game. Focused Firing $300 and Powerful
  Darts $1,200 are Medium, HIGH. All other Medium costs not found.
- XP gating: HIGH that these upgrades have an XP cost per tower type (a per-tower unlock
  you pay once with that tower's XP). At about 57,000 Dartling XP the account can unlock
  every path 2 upgrade to tier 3 (cumulative 3,530) and path 3 to tier 4 (cumulative
  18,760) and path 1 to tier 4. Whether tier 5 is reachable is unknown (LOW: probably no).
  Check the tier 5 XP in the in-game upgrade screen before planning around it.

### What each path does

- 0-3-0 Hydra Rocket Pods: the cheapest Dartling that naturally pops Lead (it also has
  Advanced Targeting, which gives camo detection). HIGH for lead; MED for camo
  (Advanced Targeting "allows hitting Camo", one snippet). Rockets also hit MOAB-class
  better than darts. This is the best value pick for round 20-60 on Medium.
- 0-2-0 / x-2-0 Faster Barrel Spin: +33% attack speed (HIGH). Cheap filler, no lead pops.
- 0-0-x: Powerful Darts +2 pierce, bigger projectile, Shatter damage (HIGH). Buckshot
  and BADS are shotgun style: BADS fires 6 buckshots instead of 4 and adds Independent
  Targeting (HIGH). Bloon Exclusion Zone is +50% speed with 12 buckshots of 8 damage
  (HIGH). BADS 0-0-4 is the one that solves aiming (below), at 15,000 XP, which fits.
- 4-0-0 Plasma Accelerator: strong single lane DPS, but no camo until path 2 tier 1
  crosspath. Cross 4-1-0 if used. LOW on exact numbers.
- Tier 5 Ray of Doom is $68,000 (one guide, MED). M.A.D. is the MOAB killer: one
  guide says it fires a missile every 0.4 s per arm (MED). Likely out of XP range.
- Typical number needed: not found. LOW guess: 4 to 6 x-3-0 Hydras with a 0-0-4 BADS or
  two for the first MOAB-class pressure, plus hero. Treat as a hypothesis, tune from play.

### Aiming and what it means for the bot

- Default targeting is "Normal": it fires at the mouse cursor, "Aims wherever you point on
  the screen". The alternative is "Locked": a fixed direction/point. Switching to Locked
  by hotkey sets it to where the mouse currently points. HIGH (bloonswiki stats, M.A.D.
  page, fandom tagline).
- The BTD6 Dartling does NOT detect camo by default (HIGH). Needs Advanced Targeting.
- BADS (path 3 tier 4) adds an Independent Targeting option (HIGH). Before that a
  Dartling is cursor controlled. Pathing for a bot that parks the cursor off the track:
  Normal mode shoots at wherever the cursor was, so towers would fire at nothing.
- Implication: set each Dartling to Locked while the cursor is over a track point inside
  its range, right after placement and after each upgrade (upgrades may reset the
  setting, LOW). Or hover the cursor over the middle of the lane and leave it there
  (the bot must not move it back to a corner during rounds; fail-safe corner is the
  exception). Best: buy BADS on at least a few towers so they free-aim. Verify in game
  that Locked actually holds a point, then record it.

## 2. Heroes to pair

Hero facts are mostly LOW (from memory; searches returned no reliable pairing guide, only
spam). Hero level and XP matter: heroes level during a game, not across games.

| Hero | Fit | Notes |
|---|---|---|
| Benjamin | Best economy pick | Gives income (Skimming / Bloon Trade / Biohack on towers). Land placeable, no attack of his own that matters. Weak at pops, so Dartlings must carry. Matches the "income like Benjamin" goal. |
| Quincy | Cheap, strong early | About $540 on Medium. Good for rounds 1-15 while Dartlings are unaffordable. Low scaling. |
| Gwendolin | Strong early and mid | About $900. Fire damage, buffs towers in range (Heat It Up buffs tower attack speed, camo help is not confirmed). Good second pick if the bot needs to survive early leaks. |
| Obyn Greenfoot | Good support | Boosts primary/magic. Not Military, so no Dartling buff. Brambles and totems help but cost more attention. |
| Adora | Strong late, risky | Needs sacrifice management, a chore for a bot. Avoid. |
| Etienne | Drone hero | Good camo and cheap, but drone behaviour is awkward and nothing for Dartling. Low priority. |
| Pat Fusty / Churchill / Silas | Avoid | Lower synergy or hard to place without map knowledge. LOW. |
| Corvus / Psi / Ezili | Avoid | Spell management and positioning too complex for this plan. |

Recommended: Benjamin first (income funds the Hydras), Quincy as the cheap fallback.
Avoid heroes whose benefit depends on actively using abilities during rounds.

## 3. Maps

Not researched online; list from memory and BTD6 map knowledge, LOW.

Pick maps with long straight track segments, an open center and no line of sight
obstacles. Candidates: Monkey Meadow, Tree Stump, Town Center (Beginner); Cubism,
Four Circles, Hedge (Beginner/Intermediate). Dartling has no LoS blocking confirmed
(LOW, see placement note), so place just inside the bend where all lanes cross, in range
of 2 to 3 segments.

Typical danger rounds on Medium Standard (LOW): 24-28 camo/lead/ceramic mix, 39-40
first BFB, 50ish ZOMG waves from round 60 on Hard variations. On Medium the first
real threat is round 40 (BFB + DDTs after 63 on higher modes). Expect to lose lives on
27 (camo lead) if Advanced Targeting is missing.

## 4. Dark Magic Club goals

- The wiki has no entry for a "Dark Magic Club" season, "Mixed Bag", or either goal
  text. Searches found only the Social Season framework (HIGH):
  - Team goals are tiered, 5 tiers x 5 categories x 2 phases = 50 per season.
  - Progress counts only from games that were WON. Freeplay, Advanced Challenges,
    Deflation, Content Browser games, Quests, Legends and Race events do not count.
  - A goal must be fully completed in one go to count; cannot be partially banked.
- "Survive 20 damage from Bloons in a single game and win": reading the words, you must
  take (leak) at least 20 lives of damage total in one won game. Shield damage probably
  counts as it comes off before the lives (LOW). Easiest way: play Medium Standard with
  the 150 lives plus 25 shield and deliberately let early rounds leak (rounds 2 to 6 are
  safe) until about 25 or more leaked total, then win. Does not need to be in one round.
  Whether early leaks count towards "damage" before any attack is LOW. Confirm the in-game
  counter after the first leak.
- "Generate 50 lives across completed games": LOW. No tower or hero I can confirm
  generates lives. The search results gave no source for what generates them. In the
  game, extra lives come from Benjamin-style items? Not confirmed. Check the goal text in
  game for a tooltip. If no life source exists on the Dartling plan, this goal is not
  achievable with Dartlings only and should be skipped.

## 5. Recommended plan

1. Pick a Beginner map with a long straight (Monkey Meadow or similar), Medium Standard.
2. Hero: Benjamin at start. Quincy as backup. Place hero near the entrance.
3. Rounds 1-10: hero only plus one 0-1-0 Dartling set to Locked on the lane.
4. Buy Advanced Targeting early on every Dartling (camo), then Hydra for Lead.
5. Add 4-6 x-3-0 Dartlings in a cluster, then 1 to 2 with BADS (15,000 XP, fits the 57k).
6. Before every round: confirm Locked holds a point on the lane. Do not move the
   cursor back to a corner mid-round.
7. For the "survive 20 damage" goal, a game may be played with an early deliberate leak
   if the bot agrees. Remember a win is required.
8. Record the real Hydra cost, tier 5 XP and Locked behaviour in memory after the game.

## Sources

- https://www.bloonswiki.com/Dartling_Gunner_(BTD6) (stats, targeting, v55.1)
- https://www.bloonswiki.com/Focused_Firing_(BTD6)
- https://www.bloonswiki.com/Advanced_Targeting_(BTD6)
- https://www.bloonswiki.com/Faster_Barrel_Spin_(BTD6)
- https://www.bloonswiki.com/Powerful_Darts_(BTD6)
- https://www.bloonswiki.com/Buckshot_(BTD6)
- https://www.bloonswiki.com/Bloon_Area_Denial_System_(BTD6)
- https://www.bloonswiki.com/Hydra_Rocket_Pods_(BTD6)
- https://www.bloonswiki.com/Social_Season_Event and https://www.bloonswiki.com/Social_Goal
- https://nerdlodge.com/best-dartling-gunner-path-in-btd6/
- https://bloons.fandom.com/wiki/Bloon_Exclusion_Zone

# Knowledge

Research and decisions behind the code, dated, with sources. Update a note when facts change
rather than starting a new one. BTD6 game facts for the agent go in `memory/semantic/`.

- [2026-11-01-design.md](2026-11-01-design.md) - how the agent plays and learns, why, and what to verify on the first real game
- [2026-11-01-game-state-capture.md](2026-11-01-game-state-capture.md) - better ways to see the game: local OCR, cash arithmetic to verify actions, map geometry, the Open Data API (not for Apple Arcade)
- [2026-11-01-mac-input-recovery.md](../../../knowledge/2026-11-01-mac-input-recovery.md) - verified Mac Accessibility and logical-coordinate input recovery, with limits
- [2026-11-02-tower-guides-research.md](2026-11-02-tower-guides-research.md) - why and when each monkey is built: tower knowledge as core memory (always-loaded core plus per-category guides), v57.4 patch state, fact-check pass, corrections to older notes, section recall
- [2026-11-02-btd6-drag-and-drop-placement.md](2026-11-02-btd6-drag-and-drop-placement.md) - drag and drop, Nudge Mode, Tower Placement Snapping, why our towers had gaps, the tilted camera, and the snug placement built and tested 2026-12-22
- [2026-11-03-control-failure-analysis.md](../../../knowledge/2026-11-03-control-failure-analysis.md) - why the agent could not click: 43 control failures over two nights, the 271 pt misclick after a monitor unplug, harness defects, root causes
- [2026-11-03-control-engine-redesign.md](../../../knowledge/2026-11-03-control-engine-redesign.md) - the control engine built 2026-11-03 (gate, window-only capture, verified actions, placement by the ghost's outline), measurements, tests, what is left
- [2026-11-03-control-engine-v2-design.md](../../../knowledge/2026-11-03-control-engine-v2-design.md) - the fuller v2 design from a three-proposal judge panel and adversarial review: phases, experiments, risks
- [2026-12-22-global-range-and-line-of-sight.md](2026-12-22-global-range-and-line-of-sight.md) - what reaches the whole map and what shoots over walls: towers, abilities and heroes, with costs, trust and what is unconfirmed
- [2026-12-21-real-time-control-skydive-freefall-claude.md](../../../knowledge/2026-12-21-real-time-control-skydive-freefall-claude.md) - OpenAI Skydive, the open source Freefall family, and measured Claude reaction times on a Max plan (about 1 to 2 s with one open session); the live player built from it on 2026-12-22 and its first two wins
- [2026-12-25-expert-easy-map-guides.md](2026-12-25-expert-easy-map-guides.md) - Ravine, Flooded Valley, Quad, Glacial Trail and Blons on Easy: lanes, spots on our picture, sight and water, what to have by which round, with trust marks and sources; none of it played yet when written
- [2026-12-25-expert-easy-map-guides-2.md](2026-12-25-expert-easy-map-guides-2.md) - Workshop, Muddy Puddles, Dark Dungeons, Tricky Tracks and #Ouch on Easy: which lane in which round, where the round-40 MOAB comes in, spots, sight and water, with trust marks and sources
- [2026-12-25-agents-roles-and-coop-design.md](2026-12-25-agents-roles-and-coop-design.md) - decision: two agents (main session, live player) and five loadable roles; what is built for co-op and what has never been tried
- [2026-12-25-game-agent-landscape.md](../../../knowledge/2026-12-25-game-agent-landscape.md) - popular and new open source projects where AI plays games, with stars, how they work, and eight ideas to borrow
- [2026-12-25-agents-skills-coop-research.md](../../../knowledge/2026-12-25-agents-skills-coop-research.md) - one agent or several, what people like in an AI partner, and other BTD6 bots
- [2026-12-31-goal-remove-fortified.md](2026-12-31-goal-remove-fortified.md) - season goal Property Sweeper: what strips the Fortified armour (Alchemist 0-2-0 first), fortified bloons per round and mode, a plan
- [2026-12-31-goal-remove-obstacles.md](2026-12-31-goal-remove-obstacles.md) - season goal obstacles: every map with things to pay away, prices, places; Cornfield on Easy first
- [2026-12-31-goal-pops-abilities-presents.md](2026-12-31-goal-pops-abilities-presents.md) - pops per win by difficulty (Hard about 260,000), presents per win in the collection event, abilities per game, a plan for solo Hard
- [2026-12-31-goal-mixed-bag.md](2026-12-31-goal-mixed-bag.md) - season goal Mixed Bag: Scrapyard, Monkey Teams rules and timetable, Golden Bloons (by round, what guides and setup pictures agree on: an Ice 2-0-3 alone), CHIMPS without tier 4 (no known route)
- [2027-01-01-chimps-tier3-published.md](2027-01-01-chimps-tier3-published.md) - CHIMPS with nothing above tier 3: who has won it (Captain Churchill at level 20 plus one cheap tower, on Logs), rules, Retry Last Round
- [2027-01-01-chimps-beginner-maps.md](2027-01-01-chimps-beginner-maps.md) - which Beginner map for it: Logs in detail, a tier 3 board with Robo Monkeys from an Impoppable picture, openings, ABR
- [2027-01-01-chimps-tier3-math.md](2027-01-01-chimps-tier3-math.md) - the same goal in numbers: cash per round, what the hard rounds demand, damage per dollar at tier 3, the price of Churchill's levels, two full plans with margins
- [2027-01-01-solo-farming.md](2027-01-01-solo-farming.md) - farming alone on Hard and Impoppable: cash per round without farms, what a farm adds by the round it is bought in, bananas and the mouse, boats, Banks; distilled in `memory/semantic/economy.md`
- [2027-01-01-luminous-cove.md](2027-01-01-luminous-cove.md) - Luminous Cove: the two routes by odd and even rounds, water, what won there, abilities and income that float
- [2027-01-01-boss-farming.md](2027-01-01-boss-farming.md) - how boss players farm ($60,000 by round 40), why it is so fast, and what a solo Hard or Impoppable game can take over (Bloon Trap, selling farms to pay for a wall)
- [2027-01-01-farming-partners.md](2027-01-01-farming-partners.md) - discount Village, Monkey Town, Banks against Marketplaces in a simulation, Benjamin against Striker Jones, Spike Factory as insurance
- [2027-01-01-farming-video.md](2027-01-01-farming-video.md) - the farming video Jack sent (Dollar $ign, November 2026): Bank and Marketplace openings compared, loans and Monkeyopolis, Jungle's Bounty Druids, and what a solo Hard or Impoppable game can use
- [2027-01-01-chimps-economy.md](2027-01-01-chimps-economy.md) - money in CHIMPS: what is off, the discount Villages with break-even sums, when to place one, other habits
- [2027-01-02-game-agent-architectures.md](../../../knowledge/2027-01-02-game-agent-architectures.md) - how other projects structure games, engines, agents and benchmarks, with their interfaces, statistics and regrets
- [2027-01-02-agent-harnesses.md](../../../knowledge/2027-01-02-agent-harnesses.md) - Codex, Gemini through Antigravity and OpenCode as players: exact messages, speed, terms
- [2027-01-02-engines.md](../../../knowledge/2027-01-02-engines.md) - Mac window, Android, browser and simulator behind one contract; how to play while a person uses the laptop

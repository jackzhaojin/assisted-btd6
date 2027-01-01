Purpose: core BTD6 rules an agent needs before its first game - difficulties, cash, lives, round flow, selling and what a leak costs.

Sources (retrieved 2026-11-01):
- https://github.com/hemisemidemipresent/cyberquincy (CyberQuincy, a BTD6 Discord bot; `helpers/rounds.js`, `jsons/round_sets/regular.json`, `jsons/costs.json`, `helpers/enemies.js`)
- https://www.bloonswiki.com/Easy , https://www.bloonswiki.com/Medium , https://www.bloonswiki.com/Hard (via search summaries; direct fetch blocked)
- https://www.bloonswiki.com/Impoppable_(BTD6) , https://www.bloonswiki.com/CHIMPS (via search summaries)
- https://www.bloonswiki.com/Dart_Monkey_(BTD6) and https://www.bloonswiki.com/Desperado_(BTD6) (price per difficulty, via search summaries)
- https://www.bloonswiki.com/Better_Sell_Deals (sell rate, via search summary)
- https://www.bloonswiki.com/Lives and https://www.bloonswiki.com/Ceramic_(BTD6) (leak cost, via search summaries)
- https://www.bloonswiki.com/Double_Cash_Mode_(BTD6) and https://bloons.fandom.com/wiki/Rounds_(BTD6) (pop-cash cuts, via search summaries)
- https://kosgames.com/bloons-td-6-every-difficulty-and-game-mode-15977/ (modes, Jan 2022)
- https://www.bloonswiki.com/Rounds and https://www.bloonswiki.com/User:Overclockbtd/Auto-Start (play button, auto start; via search summaries)
- https://en.wikipedia.org/wiki/Bloons_TD_6 (crosspath limit, co-op size, update count)
- https://www.bloonswiki.com/Update_history:Bloons_TD_6/Version_56.0 and .../Version_57.0 (version context, via search summaries)
- https://steamcommunity.com/app/960090/discussions/0/596272651478029114 (tower XP / unlock behavior, Apr 2025)

Version context: v56.0 (4 Aug 2026) added the Skywarden tower; v57.0 (5th major update of 2026, Sniper Paragon, map Ship Capture, Insta Monkey rework) is the latest named on the wiki. Treat every number below as "true for ~v52-v56 data" and re-check in game after updates.

## Difficulties (standard mode)

| Difficulty | Start cash | Lives | Price multiplier | Rounds to win | Notes |
|---|---|---|---|---|---|
| Easy | $650 | 200 | x0.85 | 1-40 | bloons somewhat slower (exact % unverified) |
| Medium | $650 | 150 | x1.00 | 1-60 | baseline for all prices in these files |
| Hard | $650 | 100 | x1.08 | 3-80 | starts at round 3; bloons somewhat faster (exact % unverified) |
| Impoppable | $650 (inferred) | 1 | x1.20 | 6-100 | one leak of any kind = loss |
| CHIMPS | $650 | 1 | x1.08 (Hard prices; corrected 2027-01-01, two sites) | 6-100 | Hard-tier mode with extra restrictions, see below |

- Round ranges come from CyberQuincy `rounds.js` (EASY 1-40, MEDIUM 1-60, HARD 3-80, IMPOPPABLE 6-100) and match the wiki/guide text.
- Prices round to the nearest $5. Confirmed examples: Dart Monkey $170 / $200 / $215 / $240 and Desperado $255 / $300 / $325 / $360 (Easy / Medium / Hard / Impoppable). Monkey Knowledge discounts are not included.
- Hero prices scale the same way (version-sensitive).

### Other modes (unlock after beating the base difficulty on a map)
- Easy: Primary Only, Deflation (fixed starting cash, no income; commonly $20,000 from round 31 - unverified).
- Medium: Military Only, Apopalypse (rounds keep coming without pause), Reverse (bloons run the track backwards).
- Hard: Magic Only, Double HP MOABs, Half Cash (halves all income including starting cash), Alternate Bloons Rounds (different round set), Impoppable, CHIMPS.

### CHIMPS rules
Letters = what is removed: No Continues, Hearts lost (no life gain), Income (no farms or other bonus income; pop cash and, per CyberQuincy's CHIMPS income math, the end-of-round bonus remain - partially verified), Monkey Knowledge, Powers, Selling. Forcibly removed towers return $0. Completing without leaving to the menu gives the black CHIMPS medal. After a defeat **Retry Last Round** is free (no price on the button, Monkey Money unchanged, 2027-01-01): the lost round starts again with the board and cash it began with, as often as wanted; a win after it still counted for a season goal. Leaving to Home keeps the game saved at that round.

## Economy

- Selling returns **70%** of total cash spent on the tower. Monkey Knowledge "Better Sell Deals" adds 5% (75%); stacked bonuses cap at 95%. Not available in CHIMPS.
- **End-of-round bonus = $100 + round number** (derived from round data: R1 total cash 121 = 20 pops + 101; R2 137 = 35 + 102; R4 175 = 71 + 104).
- **Pop cash**: $1 per bloon layer popped through round 50, then x0.5 (R51-60), x0.2 (R61-85), x0.1 (R86-100). For R101-120 sources disagree (5% vs 8%). MOAB-class layers pay less per RBE than small bloons.
- Cumulative cash if every bloon is popped and nothing else earns money (start $650 included; Medium/standard):

| After round | Cumulative cash | | After round | Cumulative cash |
|---|---|---|---|---|
| start | 650 | | 30 | 8,283 |
| 5 | 1,385 | | 35 | 11,714 |
| 10 | 2,443 | | 39 | 16,985 |
| 15 | 3,631 | | 40 | 17,506 |
| 19 | 4,682 | | 45 | 25,340 |
| 23 | 5,794 | | 50 | 38,310 |
| 27 | 7,291 | | 59 | 54,212 |

For Hard (starts R3) subtract $258; for Impoppable/CHIMPS (starts R6) subtract $735. Per-round values for 1-100 are in `rounds.json`.

## How rounds start and run

- Between rounds you can place, upgrade and sell freely; nothing moves until you start the next round.
- Start a round with the Play button (bottom-right) or **Space**. Pressing Play/Space again during a round toggles fast forward. Fast-forward speed is commonly said to be 3x - unverified.
- **Auto Start** is a settings-menu option; when on, the next round starts automatically when the previous one ends, leaving no pause to think. Community advice is to turn it on once comfortable (Steam thread, Apr 2025). This project does not change game settings, so check which way it is set before relying on a pause between rounds.
- Upgrades: one path can go to tier 5, a second path to tier 2, the third stays at 0 (for example 5-2-0 or 2-0-4).
- Account progression matters: upgrade tiers are unlocked by tower XP earned in past games, so a new account may see higher tiers locked. Heroes must also be unlocked/owned.
- Win = survive the last round of the difficulty; the game then offers Freeplay. Lose = lives reach 0. Outside CHIMPS a Continue may be offered; it can cost account currency (exact cost unverified), and this project never buys Continues.

## What a leak costs

A bloon that reaches the exit removes lives equal to its RBE (red bloon equivalent: its own layer health plus all children). Values for rounds up to 80:

| Bloon | Lives lost | Fortified |
|---|---|---|
| Red / Blue / Green / Yellow / Pink | 1 / 2 / 3 / 4 / 5 | - |
| Black, White, Purple | 11 | - |
| Lead | 23 | 26 |
| Zebra | 23 | - |
| Rainbow | 47 | - |
| Ceramic | 104 | 114 |
| MOAB | 616 | 856 |
| BFB | 3,164 | 4,824 |
| ZOMG | 16,656 | 27,296 |
| DDT | 816 | 1,256 |
| BAD | 55,760 | 98,360 |

- MOAB-class values follow from layer health + children (MOAB 200 HP + 4 ceramics x 104 = 616) and match the wiki's fortified table.
- Exceptions: from R81, ceramics are "super ceramics" (RBE 68) and leak 65 lives (75 fortified). The wiki also lists purple leaks as 11 lives (6 on rounds 95-132).
- Whether a damaged blimp leaks fewer lives than a fresh one is unverified - plan as if any blimp leak costs its full RBE.
- **Practical meaning on Medium (150 lives): one ceramic leak costs 104 lives; one MOAB leak (616) ends the game. On Impoppable/CHIMPS any leak ends the game.**

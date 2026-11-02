# Farming and round structure (2026-11-01)

Research for the agent's economy and pacing decisions on Medium. Trust labels: **[3rd-party]** a fan or guide site read this session, **[wiki-snippet]** BloonsWiki or Fandom text seen only as a search-result snippet (the wiki pages returned 402/403 to fetches, so no full tables), **[memory]** recalled from model knowledge, not checked this session. Confirm **[memory]** numbers with the in-game round preview and tower info panel before relying on them. Game facts for the agent itself belong in `memory/semantic/`, not here.

## 1. Banana Farm economics (Medium)

Sources: bloon.games farm guides (comparison articles), bloonswiki.com snippets for Marketplace, Monkey Bank, Banana Plantation, a Steam thread and a blog (bloonstowerdefensestrategy.blogspot.com) via search snippets.

| Claim | Trust |
|---|---|
| 2-0-3 Marketplace costs about $2,700 on Medium and pays 16 bunches of $20 per round, about $320 per round, with no collecting needed (it auto-collects), so it is the standard reliable farm and the only farm style that works in CHIMPS-like no-micro runs | [wiki-snippet] + [3rd-party] (bloon.games comparison) |
| 0-2-3 (Valuable Bananas path) pays slightly more with Monkey Knowledge and wins once income passes about $500 per round, but only if you collect by hand or have a Monkey Village/Marketplace support. Otherwise 2-0-3 is preferred | [3rd-party] |
| 0-3-0 Monkey Bank stores cash and earns interest each round, capacity $7,000 ($9,500 with Monkey Knowledge). It must be emptied by hand, so it needs a collect action. Cost on Medium around $3,800 (the price has changed across patches) | [wiki-snippet] |
| 3-0-0 Banana Plantation is usually a poor choice next to the other tier 3 farms | [wiki-snippet] |
| 5-2-0 Banana Central is the best late-game income ("thousands per round"), high upfront cost, slow before tier 5. Alternatives named by guides: 0-2-5 Monkey Wall Street (space efficient, lazy) and 0-5-2 Monkeyopolis style paths | [3rd-party] |
| Hybrid advice: on big open maps start with spread tier 3 farms (2-0-3 or 0-2-3), consolidate into Banana Central when cash allows. No guide gave a round number for "when cash allows" | [3rd-party] |
| Payback is roughly 10 rounds for a basic farm (from a BTD5 forum post, so only a rough guide) | [3rd-party], weak |
| Stop farming and convert to defense when a MOAB-class wave arrives that the current towers cannot handle, and sell farms if needed (one blog's view, "farms are a second health bar") | [3rd-party], single source |
| Start farming early while keeping only the minimum defence needed (Steam forum advice) | [3rd-party], single source |
| Farms are disabled in CHIMPS mode (no income towers / no selling in CHIMPS rules) | [memory], not confirmed this session. Irrelevant for normal Medium |
| Collecting: non-Marketplace farms drop banana crates that must be clicked or hovered over, and uncollected crates expire after a short time. Hover-to-collect is already an action in this repo | [memory] (hover action is in the code from commit 51fbcc9) |

Cost-vs-payback worked from the numbers above: a 2-0-3 at $2,700 earning about $320 per round pays back in roughly 8 to 9 rounds from the moment it is fully built, plus the rounds it takes to build up. This is my own arithmetic from [wiki-snippet] figures, trust: low-medium. A 2-0-0 farm (Increased Production, cheap tier 2) is the usual first purchase [wiki-snippet "crucial for early economy"]. Exact 2-0-0 and 0-2-0 costs are not confirmed this session ([memory]: roughly $1,000 and $1,500 on Medium, check in game).

### Principle: spend on towers, not on banking

- Idle cash earns nothing. A tower bought now pops bloons now, and each pop returns cash, so early defense compounds as well. This is the general stance in the guides above (keep the minimum defense, then farm), and it matches ordinary TD play. [3rd-party] + [memory]
- Banking is right in two cases: (a) saving a few rounds for one high-impact upgrade the next dangerous round needs (for example camo detection before round 24, or a MOAB answer before the first MOAB), where the alternative is several weak purchases that do not solve it; (b) investing in a farm early enough that payback lands well before the late rounds. [memory], reasoning not a cited rule.
- Farm value drops with every round left in the game: a farm bought after roughly the mid-40s on Medium has too few rounds to pay back before the hard late rounds, so cash should go to defense. [memory/derived], low trust.
- Monkey Bank is the one "saving" tower: it stores cash itself (interest), so its balance is a bank, not idle money, but it needs a collect action.

## 2. Round structure

Standard rounds are fixed every game (same bloons each round, with the "alternate bloons rounds" mode as the exception, which has a different list). Medium runs rounds 1 to 100 with 100 starting lives and $650 starting cash [memory]. A hero is available from the start.

Key rounds on the standard list:

| Event | Round | Needs | Trust |
|---|---|---|---|
| First camo | about 24 | camo detection (Ninja, Village camo upgrade, Sub, Radar Scanner, etc.) | [memory] |
| First lead | about 15 to 23 depending on source memory | lead-popping damage (not sharp-only, such as darts) | [memory], uncertain |
| First regrow | about 28 | enough sustained damage so regrown layers do not outheal | [memory] |
| First fortified | about 40 (fortified lead/ceramic) | damage that beats extra layer HP | [memory] |
| First MOAB | about 40 | 20-damage-class towers or MOAB focus | [memory] |
| Camo Lead | 59 (round is 20 ceramic, 50 camo lead, 10 regrow ceramic) | camo-capable lead popper | [wiki-snippet] confirmed |
| First BFB | about 60 | high-damage single target | [memory] |
| Round 63 | 6 BFBs in three packs plus fortified MOABs and lead. Candidate for hardest mid-game round | [wiki-snippet] |
| First ZOMG | about 80 | very strong sustained damage | [memory] |
| First DDT | 90 | camo plus lead plus MOAB-class damage, fast | [wiki-snippet] confirmed |
| Round 95 | very many DDTs plus fortified MOABs | [wiki-snippet] |
| Round 98 | 30 fortified BFB and 8 ZOMG, highest RBE of any pre-freeplay round | [wiki-snippet] |
| Round 99 | MOAB x30 (or 60), fortified DDT x9, a BAD per one table; tables disagree | [wiki-snippet], conflicting |
| First BAD | about 100 (the final round in standard play) | everything | [memory]/[wiki-snippet] |

Because wiki pages are blocked, the early-round numbers are weaker than the late ones. Next step if needed: read bloons.fandom.com Rounds_(BTD6) via a browser tool or a mirrored list and replace [memory] rows.

### Cash per round

- Pop income is by layer popped. On top of that, each round pays a completion bonus. [memory]: bonus about $100 plus the round number through the early and mid game (roughly $101 at round 1, about $150 near round 50), then flat-ish after the mid game. Low trust, not verified.
- Medium has no income penalty relative to Easy for the bonus; the cost multiplier (towers cost 1.0 on Medium versus 0.85 on Easy) is what changes. [memory]
- The practical curve: low single-digit hundreds per round at the start, thousands per round by the 60s from pops alone, which is why farm income matters most in rounds 10 to 50 and defense spending dominates after. [memory], low trust.

## 3. Implications for the agent (suggestions, not hardcoded rules)

Per project rule, none of this becomes a build order or round table in code. Candidates for `memory/semantic/` as lessons for the agent to reason with: the 2-0-3 farm as the no-micro default; farm payback of roughly 8 to 10 rounds, so stop farming around the mid game; plan camo detection before the camo round and a MOAB answer before the first MOAB; round 59 camo lead and round 63 as known mid-game walls.

# Golden Bloon strategies: research, 2026-11-01

Supersedes the Golden Bloons section (section 1) of `2026-11-01-golden-bloons-and-monkey-teams.md`, which is
weaker and partly wrong about warping. Game facts for the agent belong in `memory/semantic/` once confirmed in play.

## Method and limits

bloonswiki.com and steamdb.info returned 403 on direct fetch; I did not try to get around that. Wiki and
Reddit claims below come from web search summaries that quote those pages, so they are not read in full.
Only touchtapplay.com was fetched in full. Jack's hint (Ice Monkey about 0-2-2, placed away from the lane)
is treated as a user claim.

Trust labels: HIGH = two independent sources agree; MED = one source; LOW = inference or sources conflict;
UNKNOWN = nothing found, verify in game.

Source keys: [BW] bloonswiki.com Golden_Bloon_(BTD6) via search summary; [TTP] touchtapplay.com
how-to-pop-the-golden-bloon-in-btd6 (fetched); [DE] dotesports.com how-to-pop-golden-bloons-in-btd6 via
summary; [ST] Steam community discussions via summary; [SD] steamdb.info patchnotes 6537293 via summary;
[RD] Reddit thread via summary; [JACK] Jack's hint.

## What it is and how it appears

| Claim | Trust | Source |
|---|---|---|
| Golden Bloon is a standard-game special bloon, not a Social Season mechanic. It spawns on a random round in each block of 10 rounds, starting at round 21 up to the mode's default last round. Not in Deflation, CHIMPS or Sandbox | MED | [BW] |
| Older guide says it spawns on selected maps every ten rounds (the weekly Golden Bloon event) | MED | [TTP] |
| Every tower deals exactly 1 damage to it per hit, so heavy hitters and insta-kills gain nothing | HIGH | [TTP], [BW] |
| After taking damage it becomes briefly invincible and warps to a random spot on the map. So each hit moves it | MED | [TTP]; [RD] says it also moves slowly until dead |
| Freezing it in place stops it warping away | MED | [DE], [TTP] |
| Glue slows it and its damage-over-time keeps ticking during the invincible state | MED | [TTP], [RD] |
| It can carry Camo and Lead on higher difficulties, so plan camo detection by about round 30 and lead pop by about round 40 | MED | [TTP], [ST] |
| Escaped Golden Bloons cost no lives. Pops give bonus Monkey Money (more on harder maps, fortified) | MED | [TTP] |
| Exact HP, exact warp timer, and "hits to kill" | UNKNOWN | no source gave a number. The 1-damage rule implies hits equal HP |
| Wording of a "Pop Golden Bloons" Social Season / Dark Magic Club goal, and whether standard games count | UNKNOWN | search found no goal with that text; only Golden Bloon achievements (Magical Gold: 50 pops, Magic-only; Pop 100) |

## Towers and builds

| Claim | Trust | Source |
|---|---|---|
| Ice Monkey is the standard answer. 0-2-2 (the 2-2 crosspath gives the attack speed and re-freeze) placed late or at the back of the track | MED | [DE], [ST], [JACK] |
| A 0-2-2 Ice Monkey needs camo support (village or Etienne) by round 30 and lead support (200 Alch is easiest) by round 40 | MED | [ST] |
| Other Ice builds players report: 4-1-0 or 4-0-2 late on the track with a village nearby; make sure nothing else can hit the bloon | LOW | [ST] |
| Village with Monkey Intelligence Bureau and Jungle Drums buffs the Ice Monkey | MED | [DE] |
| Glue Gunner: 2-0-2 or better with buffs, or 3-1-0 alongside a 0-2-2 Ice early on. Needs room behind it because the bloon keeps drifting | MED | [DE], [RD] |
| Flash Bomb (Ninja Shinobi Tactics) can stun it permanently with several Shinobi; high Bloon Dissolver with camo support melts it | MED | [BW] |
| Stun/slow/knockback heroes work; hard-hit heroes do not | MED | [TTP] |
| Avoid rapid-fire towers (repeated warps) and global/long range ones such as Sniper and Heli (scatter it). Sniper and Mortar are therefore poor | MED | [TTP] |
| Patch note: basic Ice damage can no longer hurt Golden Bloons without the right upgrades or buffs; Permafrost can now apply to MOABs from any T5 Ice. Version not identified, so the plain 0-2-2 advice may need a buff or upgrade check | LOW | [SD] |
| Permafrost or Metal Freeze specifically on Golden Bloons | UNKNOWN | not found |

## Why placement away from the lane

| Claim | Trust | Source |
|---|---|---|
| Keep the main defense near the start so only the Golden Bloon reaches the Ice Monkey | MED | [ST] |
| Reason 1: other bloons would soak the Ice tower's attacks and freeze, wasting its cycle, and the freeze would have to hit the gold one | LOW | inference |
| Reason 2: a warp-on-damage target is easier to catch if few towers reach it, since each extra hit scatters it again | LOW | inference from [TTP] |
| Place the Ice tower where the bloon is likely to land, not aimed at the lane at all: it is not clear a tower out of lane range can reach a bloon that warps to a random map spot, so range coverage of open ground matters more than lane coverage | LOW | inference, matches [JACK] |

## Plan for the agent (suggestion, not a script)

1. Read the goal text on the Social Season screen first (UNKNOWN items above).
2. Put one Ice Monkey (0-2-2 to start), a camo-capable village, and nothing rapid-fire reaching it.
3. After the first Golden Bloon, record in episodic memory how many hits it took and where it warped, so the
   UNKNOWN rows get filled with observed facts.

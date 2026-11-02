# Golden Bloons, Monkey Teams and "Survive Bloon Damage": research, 2026-11-01

Research note. Game facts for the agent belong in `memory/semantic/` once confirmed in play.

## Correction from this account, 2026-11-01 evening

The Beginner map selector simultaneously displayed a Monkey Teams badge on Frozen Over and
a Golden Bloon icon on Cubism. The claims below that the events never overlap, or that
Monkey Teams is unavailable on Sunday, do not describe this observed BTD6+ state. Preserve
the old research as context, but rely on the live map markers for this account.

## Method and limits

bloonswiki.com returned 403 on every direct fetch, and dotesports.com also returned 403. I did not try
to get around either. Everything below comes from web search result summaries (which quote those
pages), so no claim has been read in full on its source page. No page I could reach covers the Monkey
Teams healing rule, the easiest Monkey Teams map, or the Dark Magic Club "Survive Bloon Damage" goal,
so those are marked unknown rather than guessed.

Trust labels:
- HIGH: two independent sources agree.
- MED: one source (wiki or guide, via search summary), possibly out of date.
- LOW: inference, or sources disagree.
- UNKNOWN: nothing found; verify in game.

Source keys: [BW-GB] bloonswiki.com Golden_Bloon_(BTD6); [BW-MT] bloonswiki.com Monkey_Teams_(BTD6);
[BW-SS] bloonswiki.com Social_Season_Event; [DE] dotesports.com "How to pop Golden Bloons in BTD6";
[SD] steamdb.info patch notes (the 6537293 page and neighbours); [ST] Steam achievements list
(steamcommunity.com/stats/960090/achievements); [GT] gameplay.tips Monkey Teams guide (search snippet only,
fetch 404).

## 1. Golden Bloons

| Claim | Trust | Source |
|---|---|---|
| Golden Bloons are a weekly rotating event on random maps, not a Social Season mechanic. Window is Friday to Sunday (wiki gives Friday 08:00 UTC to Monday 08:00 UTC) | MED | [BW-GB], [DE] |
| Golden Bloons and Monkey Teams alternate and never run at the same time: Monkey Teams Monday to Thursday, Golden Bloons Friday to Sunday | MED | [BW-GB], [DE] |
| A Golden Bloon takes only 1 damage per hit, even from insta-kill style effects (Bomb Blitz, Druid of the Jungle) | MED | [BW-GB] |
| Older guide: Ice Monkey was the most reliable pop, buffed by a Monkey Village with Monkey Intelligence Bureau and Jungle Drums. Alternative was a Glue Gunner at 2-0-2 or better with the same buffs | MED (may be stale) | [DE] |
| A patch note says basic Ice damage can no longer damage Golden Bloons without the correct upgrades or buffs (part of a damage-types rework), and a Blowback bug that left a Golden Bloon immune forever was fixed. Version not identified, so the Ice Monkey advice above may be wrong now | LOW | [SD] |
| Why Ice helps: freezing/slowing keeps the bloon inside tower range long enough for a 1-damage-per-hit pop. This is my inference from the 1-damage rule plus the guide, not a stated reason | LOW | inference |
| Steam achievement "Pop 100 Golden Bloons" exists (a player achievement) | MED | [ST] |
| Golden Bloons are NOT confirmed as counting toward a Social Season "Pop Golden Bloons" goal in standard games. No source I reached lists that goal. Seasons seen so far use goals like "pop Bloons with Monkeys" | UNKNOWN | [BW-SS] summary |

How to pop reliably (best current guess, LOW): find out whether it is a Golden Bloon weekend at all
(the map list marks the event); use a slow/freeze or glue tower with village buffs near the exit, plus
cheap many-hit damage (darts, tacks) that does not rely on insta-kills; read the in-game tooltip for
current immunity rules before spending cash.

Practical consequence: if today is Saturday or Sunday (2026-11-01 is a Sunday), the event is likely
live until Monday 08:00 UTC. Check the map selection screen for the Golden Bloon marker.

## 2. Monkey Teams ("Win with Monkey Teams")

| Claim | Trust | Source |
|---|---|---|
| Monkey Teams is active on one map per difficulty at a time, marked by a Monkey Teams icon showing the 3 allowed towers on that map | HIGH | [BW-MT], search summaries x2 |
| Allowed towers rotate on all difficulties at 2, 5, 8 and 11 AM/PM UTC (every 3 hours) | MED | [BW-MT] |
| Playing with only the Hero and the allowed towers earns extra Monkey Money (scales with map and difficulty). It is opt-in per game | MED | [BW-MT] |
| Placing any non-team tower breaks the icon, so the game stops counting as Monkey Teams | MED | [GT] |
| Heroes work in Monkey Teams | MED | [GT] |
| Disabled automatically in Freeplay | MED | [BW-MT] |
| Steam achievement "Win 25 times with Monkey Teams" exists | MED | [ST] |
| Event runs Monday to Thursday, so it is off on a Sunday (alternates with Golden Bloons) | MED | [BW-GB] |
| Menu path to start: not found. Likely the map list, picking the map that shows the three-monkey icon, then a normal difficulty and mode. Verify in game | UNKNOWN | - |
| Team healing rule: not found. Do not assume it exists | UNKNOWN | - |
| Easiest map/win recipe: not found. Pick whatever map the icon is on; use the Hero plus the best of the 3 listed towers on Easy | UNKNOWN | - |

Note the conflict with the task framing: a Social Season goal "Win with Monkey Teams" would need a
Monkey Teams game, which only exists Monday to Thursday if the schedule above is right.

## 3. Dark Magic Club "Survive Bloon Damage"

No source found for the goal text, the club, or any fast way to take 100 damage. Nothing in my results
mentions Ezili's Sacrificial Totem or Benjamin in this context. Treat all of it as UNKNOWN.

Reasoning only (LOW, untested): "Bloon damage" most plausibly means lives lost to leaked bloons while
still winning. The cheapest way would be to let early bloons leak on Easy or Medium (Medium starts at
150 lives, Easy 200) and then stabilise; that conflicts with the project rule against scripted play,
so it should be a decision the agent makes by reasoning, not harness logic. Verify whether the goal
counts lives lost, damage dealt to the player, or something else by reading the goal text in the
Social Season screen.

## Gaps worth closing in game

1. Read the Social Season screen: exact goal text for Pop Golden Bloons, Win with Monkey Teams,
   Survive Bloon Damage, and whether a standard game counts.
2. Check the map list for the Golden Bloon marker or the three-monkey icon.
3. Try the wiki pages in a normal browser; they were not reachable by fetch.

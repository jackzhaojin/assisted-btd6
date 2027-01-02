# Collection event farming: expert and advanced bonus maps with Benjamin

## The loop that works best: the live player (2026-12-25)

Sixteen games on 2026-12-25, all Easy Standard, all won on the first try at 200/200, about 8 minutes each and 12 presents per win: Bloody Puddles three times, Infernal, Ravine (never
played before), Sanctuary, #Ouch and Dark Dungeons twice each, Dark Castle, Quad and Workshop. Results: `memory/episodic/maps-beaten.md`.

0. First thing in a session: `uv run btd6e startup` (starting-the-game.md). The menu clicks below are in `games/btd6/scripts/event.py`: `bonus`, `open X Y`, `next`, `crate`.
1. Game in a window at Screen Size 1920 x 1200, not full screen; Auto Start off; Benjamin selected; `btd6e serve` running (engine-control.md).
2. Home > the event icon on the right > Play: the list shows one Expert map with BONUS REWARDS. **It changes after every win on it** (and a map can come back: Ravine was up twice in four wins), so look again each time.
   The list shows four bonus maps, one of each class. Check the presents on the difficulty page before you play: 1, 2 and 4 (Jack: "a clear sign") means it is NOT a bonus map. Going back from a map, or from Perks, drops the
   filter and shows the ordinary maps in the same places: for another bonus map always go Home and in through the event again. Bonus presents for Easy, Medium, Hard, seen on 2026-12-31: beginner 6, 9, 16; expert Easy 12.
   **Only the class you win in gets a new map** (2027-01-02: Dark Castle became Bloody Puddles, the other three stayed), so a map you want to keep stays until you win it. Another difficulty: `open X Y hard`.
   Jack, 2027-01-02: prefer the longer games on the Beginner and Intermediate bonus maps, Hard first, then Alternate Bloons Rounds, then Impoppable: more presents, more cash, more ability uses for the time.
3. Read that map's section in `memory/semantic/maps.md`. New map: research it first (Fandom wiki, videos on Easy; bloonswiki asks for a human check, leave that), open the map,
   and write its lanes and spots into maps.md as pixels off our own picture. That is what the player plays from; 20 minutes of reading won Ravine first try.
4. Map > Easy > Standard. A saved game or an overwrite question on the map: stop and ask Jack.
5. `btd6e stop`, then `uv run btd6 live --map "NAME" --difficulty easy`. It buys, places and starts rounds by itself. Tell it things with `btd6 tell "..."`.
6. After a win it has saved its build and pictures (`memory/procedural/builds/`), the episode and its lessons. Next > Home. At 20 presents (30 once the event total has passed 100) the event page opens by itself:
   Collect, turn the cards one by one, Continue. First choose the featured Insta: Banana Farm or Super Monkey if offered, else any (rewards-and-crates.md).
7. Add the row to maps-beaten.md, correct the map's section if the game showed something new, commit.
   Leaks are fine as long as the level is beaten and the play keeps getting better (Jack, 2026-12-25): do not restart a game that is winning only to save lives.
8. After a defeat: Restart is free, never pay for Continue. Read the log first: was it the play, or a placement the engine got wrong?

What the wins had in common: Benjamin first; attackers where every lane passes; two or three Druids of the Jungle (1-3-0 by rounds 9 to 21, then 2-3-0); Darts 0-2-3 and a Sniper with
Night Vision for camo before round 33 on every side; the MOAB of round 40 fell to a Bomb 2-4-0, or to Sharp Shooter Darts and Snipers without one; never more than about $1,000 lying idle.

The rest of this page is the older routine, played by hand with the engine. Its numbers and builds still hold.

Primary guide (Jack, 2026-11-02): the BTD6 Fenix video breakdown in
knowledge/2026-11-02-fenix-collection-event-expert-impoppable.md and its frames in
knowledge/2026-11-02-fenix-collection-frames/. On 2026-11-02 I won 16 bonus-map games on Easy with the
build below; results and builds are in memory/episodic/maps-beaten.md.

## Before each game
- Run preflight: `uv run python games/btd6/scripts/preflight.py collection druid sniper` (prints towers-core, maps.md and this skill).
- Read the map's section in memory/semantic/maps.md: track route, valid spots, and what failed. If the map is new, read its bloonswiki page (map layout, lanes, line of sight, recommended towers) in the in-app browser. WebFetch gets 403.
- Watch the route before trusting a note: in rounds 1-2 take two or three looks a few seconds apart and see where the bloons actually run. Some maps change route mid-game (Infernal switched to the top-left ramp at about round 33).
- Pick the map with the BONUS REWARDS badge. Easy is the best candy rate for me: 12 candies on Easy expert (40 rounds, about 10 minutes) vs 15 on Medium advanced (60 rounds, about 25 minutes, and I lost Cargo Medium at round 59). On 2026-11-08 the mode screens paid Easy Standard 12, Medium Standard 9 and Hard Standard 16 on Infernal (the difficulty card said 18 and 33): stay on Easy Standard. Bonus maps rotate; go Home and reopen the event to see the current list. Overwriting a saved game on the bonus map is allowed (Jack).
- Control: use the engine (engine-control.md). Coordinates are game points on the 1440x900 frame; window position and monitors do not matter.

## Settings while playing (Jack)
- Speed x3 almost always. The button cycles speeds; check the icon after starting.
- Auto Start ON by default. Turn it OFF whenever I am struggling (placements failing, lives dropping, a lot of unspent cash), place and upgrade, then turn it back on.
- Fire abilities on cooldown (hotkeys 1-3).
- Close tower panels with Escape, not the X (the X spot is the pause gear when no panel is open). Click on the game first so key presses reach it.

## Round-by-round play (2026-11-08, worked on Sanctuary and Bloody Puddles)
- Auto Start off; each round: start at x3, fire abilities, wait for the round to end, look, spend, repeat. One round per step: batching rounds is how lives and the Maim MOAB timing slipped.

## The build that worked (Easy, Benjamin)
1. Ben FIRST (that was with last season's discount, $665; since 2026-12-29 he costs $920 on Easy, more than the starting $850, so the free Dart and a cheap tower come first and he follows in round 3), then the free Dart RIGHT NEXT TO the track (Jack: Darts must be close; check the range circle covers lane).
2. Water map: Sub in the water early (2-0-2 by r8, 2-0-4 by r24-33; Advanced Intel gives camo coverage).
3. Druid of the Jungle 1-3-0 (Hard Thorns, Thorn Swarm, Heart of Oak, Druid of the Jungle; about $1,400 on Easy) by round 7-13, and a SECOND one by round 14-20 (Jack: "build more 1-3 druids"; global vine range, lead with Hard Thorns). Then Heart of Thunder (2-3-0, $725) on each. This carried Dark Castle, Muddy Puddles, Sanctuary and Dark Dungeons.
4. Camo by round 24 on EVERY lane: Druids cannot hit camo. Use Dart 0-0-2 / 2-0-4 Sharp Shooter, Sniper 0-1-0 / 4-2-0, or Sub Advanced Intel.
5. Lead before rounds 28 and 37: Hard Thorns, Red Hot Rangs, White Hot spikes, Bomb.
6. Boomerang 4-0-2 M.O.A.R Glaives is a good second carry on bends and crossings.
7. Spike Factory near the EXIT (single-exit maps especially; 3-0-2 Spiked Balls, later Spiked Mines). Not on high spots: those are for Snipers.
8. Round-40 MOAB: Bomb 2-4-0 MOAB Assassin (or Sniper Maim MOAB) bought by round 35-38. Spend the bank before the last MOAB rounds; never sit on more than about $3k after round 35 (Easy) or round 50 (Medium).

## After each game
- Write the episode summary (result, map route, build with coordinates, what leaked and why), add a row to maps-beaten.md, update the map's section in maps.md, and add lessons for anything new.
- Restart is free (time only); never pay a Continue.

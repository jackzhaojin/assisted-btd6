# Sanctuary, Easy, Standard, Benjamin (collection event bonus map, 2026-11-08)

Result: WON round 40 at 124/200 lives (lowest 64 after round 28), first try, all input through the engine.
Reward: 12 candies and 99 Monkey Money; the 40/40 chest gave a Dart Monkey 0-2-3 and a new Monkey Village 1-0-2 Insta.
End card: 8 towers, 11,363 pops, Ben cash 6,986, 11 abilities, $23,110 spent, $935 left. Monkey Star: Druid 2-3-0 (4,513 pops).
Files: victory.png (end card), r38-board.png (board at round 38).

## What the map does
- Bloons enter top-left and top-right, merge down the central braid, and fan out to four exits (left, two bottom, right).
- Five stone pillars carry the towers and MOVE during rounds (measured about 8 px/s at x3); between rounds with
  Auto Start off they stood still (0-2 px/s). Towers ride their pillar, so every upgrade needs a fresh look first.
- The top basin showed water but refused a Sub at all 49 probe points.

## Build (order, where, tiers by round)
1. Ben on the upper-right pillar, r1 (healed lives all game: +5 per level-up, 64 -> 124 from r28 to r40).
2. Free Dart on the upper-left pillar by the left vine, r1: 0-0-2 r31, 2-0-3 r36.
3. Druid 1, lower-centre pillar, r2: 0-2-0 r4, 0-3-0 r7, 2-3-0 by r28. Monkey Star.
4. Druid 2, lower-right pillar, r25 (late, see below): 2-3-0 by r28.
5. Sniper, lower-left pillar, r28: 3-2-0 r28 (camo, lead, shrapnel), 4-2-0 Maim MOAB r36 ($4,355 on Easy).
6. Druid 3, upper-left pillar beside the Dart, r28: 1-3-0 r29, 2-3-0 r30.
7. Druid 4, on the Sniper's pillar, r37: 2-3-0 by r38.
8. Sniper 2, right side of Ben's pillar, r39: 2-2-0 for the round-40 MOAB.
Rounds 29-40: Auto Start off, one round at a time at x3, spend between rounds. No leaks in that stretch,
including round 33 (camo) and round 37 (lead plus camo).

## What went wrong
- Rounds 13-25: I stopped to build the platform-placement tool while the game ran at x3 with Auto Start on.
  Lives fell 189 -> 113 by r25 and 64 by r28, with $2,000 to $7,800 unspent. Pause or turn Auto Start off before
  any long think or coding.
- `near` (49 probes, about 10 s) and `place` from an older look both missed: the pillar moved away. The new
  `btd6e plat` (find the pillar by colour, measure its speed, click where it will be) placed first try every time.
- Upgrades sent to a tower's old position found "no tower there" until I looked again between rounds.
- A bare Escape after a failed upgrade opened the pause menu (the panel was already closed). The CLI now refuses it.

## Next time on Sanctuary
- Auto Start off from round 1; place and upgrade between rounds when the pillars stand still.
- Druid of the Jungle 1-3-0 by r7 and a second by r13 (Jack: 1-3-0, the 1 gives lead popping), Sniper camo by r20.

# Infernal, Easy, Standard, Benjamin (collection event bonus map, 2026-11-08)

Result: WON round 40 at 200/200 lives, first try, all input through the engine (`btd6e`), x3 most of the game.
Reward: 12 candies (bonus map) and 99 Monkey Money. End card: 8 towers, 11,365 pops, Ben cash 6,986,
$20,715 spent, 8 abilities, Monkey Star the 2-3-0 Druid (6,228 pops). $3,815 left unspent at the end.
Victory card: victory.png.

## The route (this corrects the 2026-11-02 note)
- Rounds 1 to about 30: in up the bottom-left ramp, along the left lava stream to the centre, a U around the
  lower rock (down its left side about x 455, across the bottom about y 780, up its right side about x 780),
  out along the right lava stream and down the bottom-right ramp.
- From about round 33: bloons also come down the top-left ramp past the left cliff (camo among them).
- Found by three looks a few seconds apart in round 2, not by memory. The motion-mask tool (`btd6e track`)
  was too noisy here: the lava sparkles move all the time and an 8 s baseline did not cover them.

## Valid spots (validity probes, game points 1440x900)
- Inside the U only the lower central rock accepts a land tower (620,580 to 620,620).
- Left cliff: (40,410), (40-70,530), (40,560), plus Ben at (55,480).
- Right cliff by the exit: 1160-1190 x 420-560 (Spike Factory fits at 1180,545). The bottom-right ramp area refuses everything.
- Pads: top-left land, bottom-left water, bottom-right land, top-right water.

## Build (order, spot, tiers by round)
1. Ben, left cliff (55,480), r1.
2. Free Dart, top-left pad (335,230), r1. Useless until the route switched; 0-0-3 at r34 (camo), 2-0-3 at r38.
3. Sub, bottom-left pool (335,690), r3: 1-0-0 r5, 2-0-0 r12, 2-0-2 r18, 2-0-3 r36.
4. Dart, bottom-right pad (880,680), r3: 0-0-2 r27, 0-0-3 r30.
5. Druid, left cliff (70,530), r7: 0-3-0 r8, 1-3-0 r12, 2-3-0 r36. Monkey Star.
6. Spike Factory, right cliff by the exit (1180,545), r18: 2-0-0 r18 (White Hot), 3-0-2 r38.
7. Druid, left cliff (40,410), r18: 1-3-0 by r20, 2-3-0 r36.
8. Bomb, central rock (620,600), r27: 0-2-0, 2-3-0 r30, 2-4-0 MOAB Assassin r34.

## What leaked and why
- Round 2: 9 bonus lives. The free Dart was on the top-left pad from the old note; the early route runs along the bottom.
- Rounds 3-7: 13 real lives (down to 183). Only Ben, Sub and a base Dart until the first Druid at r7; the Druid was
  late because the engine paused the game (its arm check gave up too early and pressed Escape as the ghost arrived; fixed).
- Rounds 33-34: 16 lives. The route moved to the top-left, where only the Druids stood, and Druids cannot see camo.
  The top-left Dart got camo at r34 and Ben's heals brought lives back to 200 by r38.

## Next time on Infernal
- First Druid of the Jungle by round 5 on the left cliff (cash was there at r4-5).
- Give the top-left Dart camo (0-0-2) by round 30, before the route switch.
- Spend everything by round 38; the game ends the moment round 40 clears (L011).

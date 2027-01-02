# CHIMPS with nothing above tier 3 on Logs: the arithmetic (2027-01-01)

Goal: win CHIMPS (rounds 6 to 100, one life, $650, no selling) on Logs with no tower above tier 3, hero allowed. Calculated, **not played by us**. Game 58.2; the attack numbers are from stat sheets of versions 44 to 55.
Goes with [2027-01-01-chimps-tier3-published.md](2027-01-01-chimps-tier3-published.md) (who has done it) and [2027-01-01-chimps-beginner-maps.md](2027-01-01-chimps-beginner-maps.md) (the map, the Robo board).
This is knowledge for a player that thinks: principles, prices and deadlines. It holds no spots and must not become a script.

Marks: **[sheet]** stat sheets made from game data, **[own]** our `rounds.json`, `towers.json`, **[read]** page read directly, **[snippet]** a search summary only, **[memory]** the writer's memory, **[calc]** our calculation, **[guess]** opinion.

## Answer

1. **Yes, it fits the cash.** About $155,000 buys a board that puts out roughly twice what the worst rounds need in our calculation. By round 98 $164,893 has come in.
2. **Plan A: Captain Churchill as the hero, his levels bought only to 6** (about $3,000), then towers. Level 10 comes free by round 69, 13 by 89, 15 by 98.
   The reason is timing, not proof that his levels are bad: **the tower board holds rounds 95 to 100 even without him** (1.76 to 2.20), so nothing depends on when an ability is pressed. Whether levels past 6 beat towers per dollar is **open**: our model underrates him.
3. **The proven way is the other one: nearly all cash into him.** Level 20 then comes only before round 97 to 99, for $158,000 to $163,000 in all. Nine real wins on Logs, but by players who time Armor Piercing.
   Pressed blindly when ready, he is without it 12.5 to 17.5 s of every 30 s, and DDTs cross all of Logs in 14 to 17 s.
4. **The work is done by many cheap, normal-damage towers inside two small Villages**: Boomerang 0-3-2 (Bionic), Sniper 3-0-2, Bomb 3-2-0, a few Robo Monkeys 2-3-0, MOAB Glue, spikes at the end.
5. **No all-types Village (0-3-x).** These towers already pop everything. The radar tier is enough, and $7,000 to $8,000 stays free.
6. **No Sun Avatar, no Alchemist.** Sun Avatar: half the blimp damage per dollar of the other two Supers. Berserker Brew lasts 40 shots, which a Robo fires in about one second.
7. The binding rounds are **98 (most health), 95 (30 DDTs), 100**, then 99 and 94. Early on, **9 and 10, 19 to 21, 34 and 40** are the thin ones.
8. How sure: that the money and the damage are enough: about 75% [guess]. Our most pessimistic mix (no shot reaches more than 2 blimps, 18% cover) still leaves 1.26 in round 98, and no Village at all 1.08 in round 95. It rests on one comparison with a real win. That our live player wins with it on one try without a retry: 25 to 35% [guess]. One life over 95 rounds and the placement are the risk, not the tier limit.

## What checks the calculation

- **Cash and levels: they fit the real wins.** With our cash table, $1 per hero experience point and the 1.71 curve, "everything into Churchill" comes out at $157,800 to $163,100 spent, level 20 before round 97 or 98.
  The three Logs victory pictures show $157,000, $159,090 and $164,435 spent.
- **Open: does the Hard factor apply to levels?** With x1.08 it would be $162,600 to $163,800 and level 20 before 99, which the pictures do not rule out. The first price tag tells: the whole of level 2 is $308 without the factor, about $333 with it.
- **Towers: on the careful side.** The Robo board that won Impoppable on Logs (with Monkey Knowledge) gets margins of only 0.83 to 0.97 in rounds 95, 98, 99 and 100. So a real win looks like 0.8 to 1.0 here, and plan A has about twice that. One comparison only, and it had Monkey Knowledge.
- **Churchill himself: clearly too careful.** The nine real wins come out as losses (0.4 in round 98). Use his numbers only to compare orders, not as a forecast. It means plan A has more in hand than shown.

**Margin** = how many times more output the board has than the least that lets nothing through. 1.0 is just enough; 2.0 means half the shots may miss.

## 1. Cash in hand before each round [own, calc]

All cash so far, nothing spent. The last income that helps against round 100 is round 99's.

| Round | +0 | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 | +9 |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 |  |  |  |  |  |  | 650 | 813 | 995 | 1,195 |
| 10 | 1,394 | 1,708 | 1,897 | 2,089 | 2,371 | 2,630 | 2,896 | 3,164 | 3,329 | 3,687 |
| 20 | 3,947 | 4,133 | 4,484 | 4,782 | 5,059 | 5,226 | 5,561 | 5,894 | 6,556 | 6,822 |
| 30 | 7,211 | 7,548 | 8,085 | 8,712 | 8,917 | 9,829 | 10,979 | 11,875 | 13,214 | 14,491 |
| 40 | 16,250 | 16,771 | 18,952 | 19,611 | 20,889 | 22,183 | 24,605 | 25,321 | 26,958 | 29,801 |
| 50 | 34,559 | 37,575 | 38,674 | 40,269 | 41,194 | 43,391 | 45,874 | 47,160 | 49,020 | 51,318 |
| 60 | 53,476 | 54,399 | 55,631 | 57,017 | 59,843 | 60,693 | 63,765 | 64,769 | 65,793 | 66,570 |
| 70 | 67,961 | 70,580 | 72,083 | 73,587 | 74,980 | 78,024 | 80,691 | 82,007 | 84,547 | 89,409 |
| 80 | 96,118 | 97,519 | 102,885 | 107,642 | 112,391 | 119,435 | 122,060 | 123,008 | 125,636 | 128,950 |
| 90 | 131,121 | 131,460 | 135,651 | 140,189 | 142,135 | 149,802 | 153,520 | 163,476 | 164,893 | 174,547 |
| 100 | 177,375 |  |  |  |  |  |  |  |  |  |

Milestones: 40 $16,250, 63 $57,017, 76 $80,691, 90 $131,121, 95 $149,802, 98 $164,893, 100 $177,375. After round 50 a pop pays half, after 60 a fifth, after 85 a tenth, so half of all the cash comes only after round 78.

**Prices are Hard prices, Medium x1.08** [read by the other two notes; a wiki-like page agrees, snippet]. `rounds.json` and `game-basics.md` say x1.20 and are wrong for CHIMPS.

## 2. What the danger rounds ask for

Blimp health grows 2% of the base per round after 80: x1.30 in 95, x1.36 in 98, x1.40 in 100 [snippet; and it reproduces our `rbe` column exactly]. Speed grows the same way. So the BAD has 28,000 in round 100, a ZOMG 5,600, a DDT 560.
Ceramics after 80 are super ceramics: 68 in all, fortified 128. Logs is 53 s long for a red bloon on Hard [snippet].
"Needed" = all blimp and ceramic health divided by (spawn time + the 27% of the road one tower group covers). It counts hits on all targets together, so splash and pierce count fully.

| Round | What comes | Blimp health, all layers | Ceramic health | Growth | Time on the whole road | Spawns in | Needed per second |
|---|---|---|---|---|---|---|---|
| 28 | 6 Leads | 0 | 0 | 1.00 | lead 53 s, lead 53 s | 5 s | 7 |
| 40 | 1 MOAB | 200 | 416 | 1.00 | moab 53 s, moab 53 s | 1 s | 40 |
| 49 | 343 Greens, 20 Rainbows, 18 Ceramics, 20 Zebras, 10 Regrow Rainbows | 0 | 1,872 | 1.00 | ceramic 21 s, green 29 s | 50 s | 82 |
| 63 | 75 Leads, 122 Ceramics | 0 | 12,688 | 1.00 | ceramic 21 s, lead 53 s | 42 s | 255 |
| 76 | 60 Regrow Ceramics | 0 | 6,240 | 1.00 | ceramic 21 s, ceramic 21 s | 2 s | 834 |
| 78 | 150 Rainbows, 75 Ceramics, 1 BFB, 80 Purples, 72 Camo Ceramics | 1,500 | 16,952 | 1.00 | purple 18 s, bfb 211 s | 90 s | 179 |
| 81 | 17 BFBs | 26,010 | 18,496 | 1.02 | bfb 207 s, bfb 207 s | 26 s | 540 |
| 82 | 10 BFBs, 5 Fortified BFBs | 31,200 | 21,120 | 1.04 | bfb 203 s, bfb 203 s | 36 s | 578 |
| 90 | 50 Fortified Camo Regrow Leads, 3 DDTs | 1,440 | 816 | 1.20 | ddt 17 s, lead 44 s | 12 s | 95 |
| 92 | 50 Fortified MOABs, 4 ZOMGs | 74,400 | 43,008 | 1.24 | moab 43 s, zomg 237 s | 35 s | 1,187 |
| 93 | 10 Fortified BFBs, 6 DDTs | 40,824 | 22,112 | 1.26 | ddt 16 s, bfb 168 s | 20 s | 964 |
| 94 | 25 BFBs, 6 ZOMGs | 124,800 | 53,312 | 1.28 | bfb 165 s, zomg 229 s | 15 s | 2,317 |
| 95 | 500 Camo Regrow Purples, 250 Fortified Camo Regrow Leads, 50 Fortified MOABs, 30 DDTs | 41,600 | 33,760 | 1.30 | purple 14 s, lead 41 s | 20 s | 2,433 |
| 96 | 30 BFBs, 40 Fortified MOABs, 6 ZOMGs | 159,720 | 79,232 | 1.32 | moab 40 s, zomg 222 s | 32 s | 2,594 |
| 98 | 8 ZOMGs, 30 Fortified BFBs | 231,200 | 96,256 | 1.36 | bfb 155 s, zomg 216 s | 30 s | 3,711 |
| 99 | 60 MOABs, 9 Fortified DDTs | 26,496 | 18,768 | 1.38 | ddt 14 s, moab 38 s | 12 s | 2,027 |
| 100 | 1 BAD | 57,680 | 9,520 | 1.40 | bad 210 s, bad 210 s | 0 s | 1,186 |

Properties that decide the choice of towers:

| Round | Trap | What fails |
|---|---|---|
| 20, 31, 41 | blacks, zebras | bombs, Churchill without his ability |
| 24, 33, 36, 42, 45, 59 | camo; 59 also lead | everything outside a radar Village, except spikes, Wizard 0-x-2, Dart 0-0-2, Churchill from level 6 |
| 28, 30, 37 | leads | darts, engineers, sharp things |
| 45, 48, 62, 78, 95 | purples (camo in 45, 48, 95) | Robo and Wizard (plasma, fire). In 95 they are 500 but together only some 3,000 health: bombs and boomerangs with radar |
| 63 | three bursts of 40 ceramics, each within 0.2 s, at about 4, 20 and 36 s | single-target towers |
| 76 | 60 ceramics in 1.8 s | the same |
| 90, 93, 95, 99 | DDTs: camo, no sharp, **no explosion** | Mauler, Bombs, Churchill without his ability, every tower outside the radar circle |
| 100 | the BAD cannot be slowed. 2 ZOMGs and 3 DDTs come out of it | nothing special: 28,000 over more than 200 s is modest |

**Round 98 is the real test, not the BAD**: 327,000 health against 67,000. The BAD's shell alone needs about 490 damage per second while in reach.

## 3. What a dollar buys at tier 3 or lower

Price x1.08, no discount. Damage includes a guess for misses and short reach. "Bunch" = four blimps close together, which is normal after 80 (BFBs of round 98 enter one second apart and move about 10 units a second). "Crowd" = 30 ceramics.

| Tower | Price | One blimp, per s | Fortified blimp | Per $1,000, one blimp | Per $1,000, bunch of 4 | Per $1,000, 30 ceramics | Brew adds |
|---|---|---|---|---|---|---|---|
| Boomerang 0-3-2 | 2,585 | 16 | 16 | 6.2 | 24.8 | 16.5 | +64% |
| Bomb 0-3-1 | 2,400 | 16 | 16 | 6.7 | 26.9 | 9.3 | +19% |
| Bomb 2-3-0 | 3,155 | 17 | 17 | 5.4 | 21.8 | 19.2 | +18% |
| Super 2-3-0 | 19,330 | 94 | 94 | 4.9 | 19.5 | 29.2 | +12% |
| Super 2-0-3 | 18,145 | 85 | 85 | 4.7 | 18.7 | 7.8 | +13% |
| Super 3-0-2 | 33,695 | 85 | 85 | 2.5 | 10.1 | 15.1 | +12% |
| Engineer 3-2-0 | 2,620 | 20 | 30 | 7.5 | 16.6 | 8.3 | - |
| Spike 2-3-0 | 6,810 | 47 | 47 | 6.8 | 6.8 | 0.9 | +50% |
| Wizard 0-3-2 | 5,675 | 20 | 20 | 3.5 | 14.0 | 45.7 | - |
| Sniper 3-0-2 | 5,510 | 19 | 19 | 3.5 | 3.5 | 12.2 | +17% |
| Sniper 2-0-3 | 6,050 | 20 | 20 | 3.3 | 3.3 | 3.3 | +32% |
| Bomb 3-2-0 | 3,265 | 4 | 4 | 1.1 | 4.4 | 33.3 | +50% |
| Mortar 2-3-0 | 3,455 | 2 | 3 | 0.7 | 2.9 | 32.2 | +50% |
| Sub 2-3-0 | 3,300 | 7 | 7 | 2.0 | 8.0 | 50.9 | - |
| Spike 3-2-0 | 6,595 | 13 | 19 | 1.9 | 1.9 | 4.9 | - |
| Dartling 3-0-2 | 6,910 | 12 | 12 | 1.8 | 7.2 | 9.8 | - |
| Dartling 2-0-3 | 6,910 | 7 | 7 | 1.0 | 3.9 | 3.9 | - |
| Mermonkey 3-0-2 | 3,215 | 8 | 8 | 2.4 | 8.4 | 20.9 | - |
| Ace 3-0-2 | 4,160 | 11 | 11 | 2.6 | 10.2 | 4.3 | - |
| Heli 3-0-2 | 5,240 | 12 | 12 | 2.3 | 7.9 | 13.3 | - |
| Buccaneer 3-2-0 | 6,045 | 23 | 23 | 3.8 | 9.1 | 9.1 | - |
| Sub 2-0-3 | 3,785 | 11 | 11 | 2.9 | 5.0 | 5.0 | - |
| Ninja 2-0-3 | 4,430 | 3 | 3 | 0.8 | 3.1 | 12.5 | - |
| Wizard 3-0-2 | 3,160 | 6 | 6 | 1.8 | 7.2 | 21.6 | - |
| Tack 3-2-0 | 1,685 | 5 | 5 | 3.1 | 12.2 | 12.2 | +92% |
| Tack 2-3-0 | 1,630 | 4 | 4 | 2.4 | 9.7 | 19.4 | - |
| Boomerang 3-0-2 | 1,940 | 2 | 2 | 0.8 | 3.1 | 11.6 | - |
| Dart 0-3-2 | 1,325 | 4 | 4 | 3.0 | 6.1 | 6.1 | +175% |
| Alchemist 0-2-1 | 2,080 | 3 | 10 | 1.2 | 4.9 | 3.7 | - |

"Brew adds" is for one blimp with its own Alchemist 3-2-0 ($3,540) on it; a dash means not worked out well enough. A Village 2-x-x adds 18% to everything in its circle.
**Against DDTs take the one-blimp column for the towers in the first two lines below, and 0 for the third line without an all-types Village.** So per $1,000: Boomerang 6.2, Robo 4.9, Knight 4.7, Spike 6.8, Sniper 3.5, Wizard 3.5.

DDTs, by property:

| Hurts DDTs | How |
|---|---|
| with a radar Village only | Boomerang x-x-2, Sniper from 1-0-0, Tack 3-x-x, Super 2-x-x (plasma is allowed on DDTs), Mortar x-3-x |
| alone | Super 2-0-3, Wizard 0-3-2 (fire, sees camo), Spike Factory 2-x-x |
| only with a Village x-3-x | Bomb, Engineer, Dart, Ninja, Sub darts, Buccaneer, Ace, Mermonkey, Dartling 3-0-2 and 2-0-3 |

What it says:
- **Bionic Boomerang 0-3-2 ($2,585) is the best all-round buy**: 3 to blimps and 2 to the rest every 0.15 s, normal damage, 4 targets a throw, reach 57 [sheet].
- **Bomb 0-3-1 / 2-3-0** is as good against bunched blimps, but useless against DDTs. One is right for round 40, a dozen is not.
- **Robo 2-3-0 or Dark Knight 2-0-3 are equal on blimps; Robo is almost four times better on ceramics**, the Knight slows blimps to 70% in his reach and sees camo himself. They give most damage per square of ground: take them when the good ground is full.
- **Sun Avatar 3-0-2**: the same 100 a second on a blimp as the two above, for $15,000 more. Drop it from all older plans.
- **Spike Factory 2-3-0**: 10 spikes of 8 per pile, 80 per pile on a blimp [sheet; 80 confirmed by snippet]. Blimps really use up whole piles [snippet, a rehit time of 0.001 s]. Hits DDTs, needs no radar. Two are enough: they are the last net and the answer to the BAD.
- **Sniper 3-0-2**: weak per dollar, but reaches nearly the whole map, 70 to a ceramic, and never idles while a blimp crawls. Needs the radar circle for camo and a free line of sight (the six logs).
- **Engineer 3-2-0** has the best single numbers on fortified blimps (five sentries alive at once), but is sharp, and sentries land at random. Good early, not a late carry.
- **Crowds**: Bomb 3-2-0 (80 pierce, 4 damage, pushes back) and Wizard 0-3-2. Sub 2-3-0 in the pond is a cheap third.
- Not worth it here: Ninja, Ace 2-0-3, Dartling (must be aimed along a line), Druid (no blimps), Heli, Mermonkey against blimps.

### Support

| Support | Price | Effect | Worth it? |
|---|---|---|---|
| **Village 2-0-2**, the first one | $4,425 | 15% faster firing in its circle, and **15% off every purchase there** (Commerce covers tiers 0 to 3, so here it covers everything) | **Yes, by 42.** Without discounts round 95 loses a fifth of its margin (plan B: 1.76 to 1.35) |
| **Village 0-2-2**, the second | $4,805 | radar, and 20% off in total | **Yes**, radar by 46, the rest by 54. Overlap the circles: a tower should stand in both |
| Village 0-3-2 | $12,905 | all types as well | No with this board: 2.12 against 2.29 in round 95. Yes only if Churchill, bombs and engineers carry alone |
| Village 2-3-0 | $13,875 | all types and speed, no discount | No |
| **Glue 0-2-3** | $5,675 | blimps at 62.5% speed for about 7 s, five a shot, not the BAD | **Yes, two.** Without: 95 falls 2.29 to 1.63, 98 2.20 to 1.57 |
| Alchemist 3-2-0 | $3,540 | +1 damage, 10% faster, for 40 shots or 6 s, one tower every 8 s | No. Robo +12%, Knight +13%, one Boomerang +64% (that is +10 a second; another Boomerang gives +16 for $1,000 less). On Churchill under 5%: his machine gun eats the shots and his pierce cannot be raised |
| Alchemist 0-2-0 | | takes the armour off leads and ceramics | optional |

## 4. Captain Churchill: what the levels cost

Cash price of a level = the experience still missing, $1 a point [snippet, and confirmed by the spent money above]. Experience a level needs: a basic table [memory, its shape confirmed by a snippet] x 1.71 [sheet].
Experience per round on a Beginner map: 20 x round + 20 up to round 20, then 40 x (round - 20) + 420 up to 50, then 90 x (round - 50) + 1,620 [memory]. Harder map classes give more.

| Level | Step | Total from 1 | Free before round, placed by 16 / by 20 | New |
|---|---|---|---|---|
| 2 | 308 | 308 | 17 / 21 | |
| 3 | 787 | 1,095 | 20 / 23 | Armor Piercing Shells, 9 s of 30 |
| 4 | 1,710 | 2,805 | 23 / 26 | |
| 5 | 3,181 | 5,986 | 29 / 30 | machine gun |
| 6 | 5,609 | 11,595 | 35 / 37 | **sees camo** |
| 7 | 8,858 | 20,453 | 43 / 44 | double damage |
| 8 | 14,227 | 34,680 | 52 / 53 | |
| 9 | 16,040 | 50,720 | 60 / 61 | |
| 10 | 23,290 | 74,010 | 68 / 69 | MOAB Barrage: 3,200 to each of the 10 strongest blimps, every 60 s |
| 11 | 28,010 | 102,020 | 76 / 77 | |
| 12 | 24,624 | 126,644 | 82 / 83 | |
| 13 | 28,472 | 155,116 | 88 / 89 | Armor Piercing much stronger |
| 14 | 25,547 | 180,663 | 93 / 93 | |
| 15 | 28,010 | 208,673 | 98 / 98 | |
| 16 | 30,472 | 239,145 | not in this game | shells 1.7 times as fast |
| 17, 18, 19 | 32,935, 35,397, 28,164 | 335,641 | | |
| 20 | 29,549 | 365,190 | | **Barrage 8,000 to each of ten, every 30 s** |

Cash to reach a level if bought right after a round (he stands since 16):

| Right after | He has | to 6 | to 10 | to 16 | to 20 | Next step alone |
|---|---|---|---|---|---|---|
| 20 | level 3 | $9,695 | $72,110 | $237,245 | $363,290 | $905 |
| 30 | level 5 | $3,295 | $65,710 | $230,845 | $356,890 | $3,295 |
| 40 | level 6 | 0 | $55,310 | $220,445 | $346,490 | $1,753 |
| 50 | level 7 | 0 | $40,910 | $206,045 | $332,090 | $1,580 |
| 60 | level 9 | 0 | $19,760 | $184,895 | $310,940 | $19,760 |
| 70 | level 10 | 0 | 0 | $154,745 | $280,790 | $17,620 |

- Experience earned and cash paid simply add up. **Buying early costs no extra, it only brings the level sooner**, until he is at 20, where later experience is wasted.
- Earliest dates if nearly all cash goes to him: 6 before 30, 10 before 53, 13 before 72, 16 before 84, 18 before 92, **20 before 97**.
- Cheapest sensible schedule: 3 comes by itself; 5 and 6 bought, **$1,500 each, before 28 and 33**; the rest free. If a level is nearly full, finishing it for under $2,000 is fine.

## 5. Comparison of the orders (margins) [calc]

Abilities pressed the moment they are ready, worst of three timings.

| Order | 40 | 49 | 63 | 76 | 82 | 95 | 98 | 99 | 100 |
|---|---|---|---|---|---|---|---|---|---|
| **A. Churchill to 6, then the mixed board** | 1.97 | 4.65 | 6.51 | 11.41 | 3.20 | **2.29** | **2.04** | 2.29 | 2.12 |
| Churchill bought to 10, then the same board | 1.76 | 2.12 | 2.65 | 7.85 | 2.20 | 1.76 | 1.83 | 2.12 | 1.97 |
| Churchill to 6, then five Robos, Village 2-3-0, 2 Glue | 1.41 | 1.90 | 6.04 | 12.30 | 2.86 | 1.97 | 1.76 | 1.57 | 1.21 |
| All cash into Churchill | 1.26 | 1.76 | 0.97 | 2.97 | 0.69 | 0.00 | 0.38 | 0.00 | 0.00 |
| The Robo board of the Impoppable picture, CHIMPS prices | 2.20 | 7.02 | 8.78 | 9.83 | 1.90 | 0.83 | 0.97 | 0.90 | 0.83 |
| **B. Sauda, Boomerangs, two Dark Knights** | 2.86 | 5.20 | 6.51 | 9.12 | 3.32 | 1.76 | 1.83 | 2.56 | 2.04 |
| Etienne, Snipers, three Robos, no radar needed | 3.72 | 3.58 | 4.00 | 8.78 | 3.32 | 1.69 | 1.57 | 2.12 | 1.83 |

- The Robo board is the strongest in the middle and the weakest at the end: $15,000 in Alchemists and $28,000 in all-types Villages do little.
- Read his rows only against each other: the model underrates him, more than it underrates towers.
- **The best mix for a player that cannot time abilities: Churchill first, Boomerangs and Bombs from 39, the first Robo only about 71, the second about 85, the third before 95.** A Robo by 50 leaves 45 to 49 thin.
- In the all-in order his Barrage clears the blimps of 98 but frees hundreds of ceramics at once. That is where it breaks in our model, so crowd towers are the best company for him.

## 6. Plan A: Captain Churchill and the mixed board

"By" = bought before that round starts, at the earliest the cash allows. Discounts are counted.

| By | Buy | Price | Why now |
|---|---|---|---|
| 6, 8 | 3 Darts, a 4th | $215 each | 9 and 10 are the thinnest rounds of the opening; no hero fits at the start except Sauda |
| 12 | Engineer 1-0-0 | $920 | lifts 12 to 20 |
| **20** | **Churchill** | $2,160 | pops leads from level 1 |
| 22 | Dart 0-0-2 | $525 | camo in 24 |
| 28, 33 | his levels 5 and 6 | $1,506, $1,509 | machine gun, camo |
| **36** | **Bomb 2-3-0** | $3,155 | the MOAB in 40 |
| 39 | Boomerang 0-3-2 | $2,585 | second answer for 40 |
| 40, 42 | Village 0-0-2, then 2-0-2 | $2,375, $2,050 | discount first, then speed. Everything later goes into its circle (corrected 2027-01-01: a Village does not discount itself, so not $1,740) |
| 44 | Bomb 3-2-0 | $2,775 | crowds |
| **46** | Village 0-2-0 | $3,165 | camo leads in 59, camo purples in 48 |
| 48, 49 | 2 Boomerangs 0-3-2 | $2,195 each | 49 |
| 50 | Glue 0-2-3 | $4,815 | slows every blimp from here |
| 51, 53, 54 | Bomb 3-2-0; Wizard 0-3-2; second Village to 0-2-2 | $2,775; $4,820; $920 | 63, and another 5% off |
| 55 to 62 | 4 Boomerangs, Spike Factory 3-2-0 at the exit | $2,060 each, $5,270 | 63 |
| **71** | Robo 2-3-0 | $15,465 | 76, 78 |
| 72 to 80 | 5 Boomerangs, Sniper 3-0-2, Spike 2-3-0, **second Glue** | $2,060, $4,405, $5,445, $4,535 | 82 |
| 82 to 86 | Sniper, **second Robo (85)**, Spike 2-3-0 | | 90, 92 |
| **88** | **a second radar Village 0-2-2** over the towers the first circle misses | $3,840 | DDTs from 90. Required, not optional |
| 89 | Sniper | $4,135 | |
| **95** | third Robo | $14,500 | 95, 98 |
| 95 to 97 | Sniper, 3 Boomerangs, Sniper | | 95, 98; about $7,000 left over |

- Board before round 95: Churchill, 14 Boomerangs, 3 Robos, 4 Snipers, 3 Bombs, 2 Glue, 1 Wizard, 3 Spike Factories, 3 Villages, the starters. Total about $156,500 at the end.
- Margins: 9 1.35, 10 1.17, 19 1.63, 21 1.76, 28 5.40, 34 1.90, 38 1.76, 40 1.97, 49 4.65, 63 6.51, 76 11.4, 78 7.3, 82 3.20, 90 7.29, 92 2.97, 93 3.20, 94 2.37, 95 2.29, 96 3.20, **98 2.04**, 99 2.29, 100 2.12.
- Without Churchill the same board still has 1.83, 1.76, 2.20 and 1.76 in 95, 98, 99, 100. **So no round depends on when his abilities are pressed.** Put both on automatic.
- Deadlines that must not slip: Bomb 2-3-0 by 40, radar by 48, two Bombs 3-2-0 and the Wizard by 63, second Glue by 82, second radar by 90, third Robo by 95.

How much may go wrong (order without the second radar Village, margins for 95, 98, 100; with it the line "both" is 1.35, 1.26, 1.51):

| If | 95 | 98 | 100 |
|---|---|---|---|
| as calculated | 2.29 | 2.20 | 2.04 |
| the group covers only 18% of the road instead of 27% | 2.04 | 1.83 | 1.76 |
| no shot reaches more than 2 blimps | 1.83 | 1.41 | 1.90 |
| both | 1.41 | 1.12 | 1.51 |
| Boomerangs do half | 2.12 | 1.97 | 1.90 |
| Robos do half | 1.97 | 1.76 | 1.83 |
| prices x1.20 after all | 1.90 | 2.04 | 2.04 |

With everything bought two rounds late, 95, 98 and 100 hold (2.20, 2.04, 2.12), but 40 falls to 1.26.

## 7. Plan B: Sauda, Boomerangs and two Dark Knights

Take it if Churchill cannot be used, or if the first 20 rounds with Darts go wrong: Sauda is the one good hero for exactly $650, sees camo at once, and has 2.4 to 5 in rounds 6 to 22.

| By | Buy |
|---|---|
| 6 | Sauda $650, on a spot where the road passes her several times (reach only 23) |
| 8, 9 | 2 Darts |
| 13, 20 | Engineer 1-0-0, then 3-2-0 |
| 25, 27, 31 | Bomb 2-0-0 (leads in 28), Dart 0-0-2, Bomb to 2-3-0 |
| 36 | Boomerang 0-3-2 |
| 38, 39, 42 | Village 0-0-2, then 2-0-2; second Village 0-2-0 |
| 44 to 49 | Bomb 3-2-0, 2 Boomerangs, Bomb 3-2-0, Engineer 3-2-0 |
| 50 to 56 | Glue 0-2-3, 2 Boomerangs, Wizard 0-3-2, second Village to 0-2-2 |
| 59 to 61 | Spike 3-2-0, 2 Boomerangs |
| 71 | **Dark Knight 2-0-3** |
| 71 to 80 | 5 or 6 Boomerangs, Sniper 3-0-2, Spike 2-3-0, second Glue, third Bomb 3-2-0 |
| 82 to 90 | 2 Snipers, **second Dark Knight (86)**, 2 Spikes 2-3-0 |
| 92 to 97 | 3 Boomerangs, 3 Snipers, Spike 2-3-0 |

Margins: 19 2.37, 30 2.20, 40 2.86, 49 5.20, 63 6.51, 76 9.12, 82 3.32, 90 8.15, 92 2.56, **95 1.76, 98 1.83**, 99 2.56, 100 2.04. With 18% cover 1.63, 1.57 and 1.69 in 95, 98 and 100.
The Knights bring their own camo sight and do not need the radar circle.

**The proven alternative**, if the tower board fails or the player learns to time abilities: all cash into Churchill after a starter of about $900, level 20 before 97 to 99, abilities pressed by hand, and Retry Last Round. Pressed blindly it needs an all-types Village beside him before 90, and even then our model does not trust it.

## 8. The same plan on Impoppable as rehearsal

| | Impoppable | Against CHIMPS |
|---|---|---|
| Prices | x1.20 | about 11% dearer. The same order runs one to four rounds later |
| Start | $650: two Darts ($240 each), the third by 7. The free Dart from Monkey Knowledge saves the first | |
| Churchill | $2,400, $2,160 with Hero Favors (seen on our account), by 22 | 2 rounds later |
| His levels | 10% cheaper with Scholarships, 10% more experience with Self Taught Heroes, level 3 at once with Empowered Heroes: look whether we own them | |
| Bomb 2-3-0 / Boomerang | 38 / 40 | still in time |
| Radar | 48; the second one by 93 | watch 42 and 45, and buy it before the third Sniper so that it stands by 90 |
| Robos | 76, 89, 97 | the third comes after 95 |
| Margins 40, 49, 63, 76, 95, 98, 100 | 1.97, 3.58, 6.27, 11.4, 1.90, 1.97, 2.12 | nearly the same, Monkey Knowledge not counted |

- So it can be won with the same board, and then CHIMPS is the slightly easier one on money.
- **The rehearsal flatters in two ways:** our season perk gives towers 15% and heroes 25% more reach (not in CHIMPS, and it ends about 2027-01-11), and Monkey Knowledge adds damage. Choose spots that still work with the smaller circles. If a round is close in the rehearsal, it is too close.
- Play it by CHIMPS rules: no selling, no farm, no tier 4, nothing above the plan's prices. Farms would help, but then it tests nothing.
- Write down: lowest safe moment in 9, 34, 40, 82, 95, 98; whether snipers and boomerangs hit the DDTs (radar circle); how far the last blimp got.

## 9. Principles to keep

1. First ask what a tower does to a **bunch**, not to one blimp.
2. Camo sight is the DDT question. **Look at the radar icon on every Boomerang, Sniper and Robo before round 90.** One radar circle is small (reach 40, or 46 on a season perk): so the third Village (the second with radar, $3,840) is part of the plan, and adds 5% discount.
3. Discount Village before the big spending, and big spending inside the circle.
4. Ground is scarce: about 20 middle-sized towers fit into one Village circle beside the road [guess]. Snipers, Spike Factories and the Wizard may stand elsewhere; Boomerangs, Glue and Robos get the crossings.
5. Two groups on two crossings are better than one: what comes free at the first is caught at the second.
6. Unspent cash over $3,000 before 95 is a mistake; over $5,000 before 98 too.
7. Never press a fourth tier. It cannot be sold.

## 10. Assumptions and trust

| Assumption | Trust |
|---|---|
| Round contents and timing | CyberQuincy data, [own] file; no change known |
| Attack values | [sheet], versions 44.1 (Churchill) to 55.2 (Boomerang). v58 notes name no change to these towers except glue times and Mauler fragments; 58.1 and 58.2 notes were not found |
| Upgrade prices | [own] `towers.json`; Robo and Dark Knight prices agree with a wiki's Easy prices [snippet] |
| Commerce 10%, 15% with the second tier, 5% more for each further Village | [sheet]. **Whether two Villages really add up to 20% here: read the first price tag** |
| Every tower stands in both Village circles (speed, radar), the spikes too | **optimistic**: about 25 attackers do not fit into one pair, so plan A has a second radar circle. With no Village at all the order still has 1.08, 1.63 and 1.41 in 95, 98 and 100, so the truth lies between. The DDT killers come first |
| One tower group covers 27% of the road, in five passes | [guess] from the map note (four to five passes at a middle square) and reach 45 to 65; 18% and 36% were tried |
| Hit rate 75 to 95% by tower, snipers 75% for the logs, short reach counted down | [guess] |
| How many bunched blimps a shot reaches: limited by pierce and a window of 35 to 50 units | [guess], the softest number; see "no shot reaches more than 2 blimps" |
| A Glue keeps about half of all blimps slowed, two Glues all | [guess] |
| Spare damage goes on into the next layer for ordinary bloons, not for blimps | [memory] |
| Regrow, knockback and stun are not modelled | regrow makes it harder, the other two easier |
| Hero experience table and round formula | [memory], checked against three victory pictures |
| Towers' experience: all named upgrades are open on our account | told by Jack's task; check 2-3-0 Super, 0-3-2 Boomerang and 3-0-2 Sniper in MONKEYS first |
| A hero does not break "no higher than tier 3" | see the published note: read the goal's info button |

## 11. After the first real try (Logs, 2027-01-01): what the model got right and what the player got wrong

- **Held 6 to 97 without a leak, lost 98**: 30 Boomerangs 0-3-2, five Bombs 2-3-0, one Glue 0-2-3, four Spike Factories, five Villages, Churchill. What got out was one damaged ceramic (the card says -65, the health of a single super ceramic).
- **Retry Last Round is real and free.** No price on the button or in its popup, Monkey Money the same before and after ($33,866). It loads the start of the lost round, with the cash and the board of that moment, as often as you like.
  Two more goes at 98 from $1,831: MOAB Glue saved for in the round was ready after 53 of about 75 seconds (too late), two Subs 2-3-0 in the pond were ready after about 60. Lost at about the same second each time. So a board that is short cannot be saved by what the round itself pays.
- **The money was the mistake, not the idea.** All 30 Boomerangs cost the full $2,585 (one got a small discount), because no Village 0-0-2 stood there before they were bought. 15% off would have saved about $11,600 on the Boomerangs alone.
- Same model, towers at 15% off, three radar Villages:

| Board | Towers | 95 | 98 | 99 | 100 |
|---|---|---|---|---|---|
| **The board that lost** | $130,300 | 1.26 | **1.35** | 1.30 | 1.46 |
| The Impoppable win (its Monkey Knowledge and range perk not counted) | $128,900 | 1.21 | 1.26 | | 1.30 |
| 14 Boomerangs, 3 Robos, 2 Glues, Wizard | $128,800 | 1.63 | 1.51 | 1.41 | 1.30 |
| 29 Boomerangs, 2 Robos, 2 Glues | $146,200 | 1.51 | 1.63 | 1.63 | 1.51 |
| 15 Boomerangs, 4 Robos, 2 Glues | $148,300 | 1.90 | 1.76 | 1.69 | 1.51 |
| **15 Boomerangs, 3 Robos, 1 Dark Knight 2-0-3, 2 Glues** | $147,300 | 2.04 | **1.76** | 2.04 | 1.57 |
| 11 Boomerangs, 1 Robo, **2 Sun Avatars 3-0-2**, 2 Glues | $147,600 | 1.21 | 1.41 | 1.35 | 1.26 |

- So the model is too kind: **1.35 was a loss.** Aim for 1.7 and more in round 98. It treats every tower as if it stood in the best place, and the last 13 Boomerangs stood in the right block, which the blimps reach late.
- Sun Avatars (Jack's idea): the third upgrade costs 20,000 on Medium against 7,500 for the Robo, for about the same damage. Good when money is no question, not here.
- Searched again after the loss: nobody has published a win for this exact rule with towers as the carriers. General advice for 98 is the same as ours: much damage early on the road, because blimps that break open near the exit leave no room for the ceramics, and slows help
  ([theclick.gg on round 98](https://www.theclick.gg/btd6-round-98-fortified-bfbs-and-zomgs-guide/)). Only as search summaries: cluster bombs (Bomb x-x-3) are too weak for super ceramics ([wiki](https://bloons.fandom.com/wiki/Super_Ceramic_Bloon)), a 3-2-0 Sun Avatar has been used in four-tower CHIMPS wins
  ([wiki](https://www.bloonswiki.com/Sun_Avatar_(BTD6))). Both wikis refuse automated reading and were left alone.

## 12. After the second try: better, and lost in the same round

- Board: 22 Boomerangs 0-3-2, 8 Bombs 2-3-0, **2 Robos 2-3-0, 2 Glues 0-2-3**, Spike Factories 3-2-0 and 2-3-0, three Villages 0-2-2, Churchill with levels bought only early. 6 to 97 without a leak, 98 lost to one ceramic (-75).
- It was closer: about $7,300 were earned in round 98 before the leak, $5,700 in try 1 (the whole round pays 9,654). $6,300 of it was unspent: fast speed, and one Boomerang placed among the blimps took 11 seconds.
- **The model said 1.57, and it was a loss.** Together with 1.35 before, its scale for round 98 is at least a third too kind. For the money of CHIMPS no tower board in it gets above 1.76, so towers alone may not be enough for this player.
- Still bought at the full price: 15 of the 22 finished Boomerangs, all Bombs, the second Glue.
- **What has really won is the other way** (see the published note): all cash into Captain Churchill, level 20 before round 97 or 98, one or two cheap towers, abilities pressed by hand, and Retry Last Round when a press was late. Our model calls that a loss too, so it is no judge of him.
  In our sandbox (Monkey Knowledge and range perk on) level 20 alone held 95 twice, level 16 did not. Rounds 98, 99 and 100 with level 20 were not tested.
- Plan for a third try: test level 20 in 98, 99 and 100 in the sandbox first. If he holds, a starter of about $900, Churchill at about round 16, a camo Dart by 22, then every dollar into his levels: 6 by 30, 10 by 53, 13 by 72, 16 by 84, 20 by 97.

## 13. Won: an Ice Monkey, a cheap hero level, and the money spent in time

- Same game as section 12, round 98 repeated (free), board of try 2. Changed: **Ice Monkey** at (824,591) between rows 2 and 3, 0-1-0 at the start, 0-3-0 after about 40 s, 0-3-2 after 50 s; **Churchill level 15 for $773** (extra damage to Fortified, and the round is 30 fortified BFBs); Boomerang 22 finished; `speed normal` and only upgrades until late.
  Round 98 held, 99 and 100 held at the first go. The goal page showed "Completed", +800 stars and +80 trophies.
- **Several things changed at once, so none is proven alone.** What speaks for the Ice: 98 was lost four times in the two games, the three defeat cards that were read all show one single super ceramic, and nothing on the board ever stopped one.
- Why Ice 0-3-2 [sheet, v53.1]: freezes up to 45 bloons every 1.8 s for 2.2 s, ceramics too (without the third tier only 1.1 s for ceramics), reach 27; the wind slows all but blimps, whites and leads to 60% within 32. A frozen ceramic stays frozen until it is popped. $4,320 at CHIMPS prices, 15% less beside a discount Village.
  Boomerangs with Red Hot Rangs, Robos, Bombs and white-hot spikes pop frozen bloons; plain sharp shots do not.
- Where the idea came from: a forum post of 2021 that names weak Ice towers (0-2-2) against super ceramics ([Steam](https://steamcommunity.com/app/960090/discussions/0/4677521348364191435)), and a search summary of the [wiki on Arctic Wind](https://www.bloonswiki.com/Arctic_Wind_(BTD6)) ("perma-stall").
- **The model never showed it, because freezing was not in it** ("Regrow, knockback and stun are not modelled"). So counting damage only ever asked for more of the same. Read what others do against the thing that leaks before computing again.
- **Hero levels also come free, and then the next one is cheap for a moment.** The player saw "level 9: $15,080" from round 53 to round 98 while he was level 14 and the next level cost $773. Fixed: his panel is read every few rounds.
- For a cleaner win next time: the Ice at 0-3-2 by about round 90, a second one before 98, the discount before every Boomerang.

## Corrections to section 4 of [2026-12-31-goal-mixed-bag.md](2026-12-31-goal-mixed-bag.md)

- "Two or three brewed Sun Avatars": wrong tower and wrong buff, see section 3.
- "Village 0-3-2 for the DDTs": not needed when the carriers deal normal damage, radar is enough.
- "Great White for the BAD": not needed. The sheet gives no damage for it against blimps, and the BAD is not the hardest round.
- "98 has the most health": right, and it is the round to build for.
- "5% or less per try" was for an untested crowd and is too low.

## Sources

- Bloonology stat sheets, one per tower and hero (links in `memory/semantic/heroes.md` and in [CyberQuincy's index](https://github.com/hemisemidemipresent/cyberquincy/blob/master/helpers/bloonology.js)), read from our saved copies
- [CyberQuincy round data](https://github.com/hemisemidemipresent/cyberquincy/tree/master/jsons/round_sets), with spawn times
- Only as search summaries, 2027-01-01: [growth after round 80](https://bloons.fandom.com/wiki/Late_Game_and_Freeplay_(BTD6)), [BAD](https://www.bloonswiki.com/BAD_(BTD6)), [$1 per experience point](https://www.bloonswiki.com/Heroes_(BTD6)), [spike rehit](https://www.bloonswiki.com/Stats:Spike_Factory_(BTD6)),
  [MOAB SHREDR, 80 per pile](https://www.bloonswiki.com/MOAB_SHREDR_(BTD6)), [Engineer 3-2-0](https://bloons.fandom.com/wiki/Crosspathing/Engineer_Monkey), [Hard prices in CHIMPS](https://tvtropes.org/pmwiki/pmwiki.php/ThatOneLevel/BloonsTowerDefense),
  [red bloon speed](https://www.bloonswiki.com/Red_Bloon_(BTD6)), [Robo price](https://www.bloonswiki.com/Robo_Monkey_(BTD6))
- One page (gamerjournalist.com) refused automated reading and was left alone. Both wikis were used only through search summaries.
- The calculation was a small Python simulation of every round from 6 to 100 (0.1 s steps, one line of road, spawn times as above). It was scratch work, not in the repo, and may vanish: `/private/tmp/claude-501/s/101802524957/scratchpad/chimps/` (`calc.py` model, `tab.py` tables, `final.py` plan B, `c_run.py` orders, `d_run.py` what goes wrong, `e_run.py` levels and plan A, `g_run.py` final plan A; each under 40 s).

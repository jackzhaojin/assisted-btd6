# Farming alone on Hard and Impoppable (research, 2027-01-01)

Question: how do good players make money alone on Hard (rounds 3 to 80) and Impoppable (rounds 6 to 100, one life), on beginner and intermediate maps, without Powers, double cash or Monkey Money?

What we already knew is not repeated: `memory/semantic/towers-support.md` (Banana Farm) and `memory/semantic/combos-and-theory.md` (section 8).
This is knowledge, not a build order. "At round N he bought X" is a report of what one named player did.

Trust: **high** = game data or a recorded run read by me, **medium** = a credible source or a strong inference, **low** = one opinion, old, or a guess. **[own]** = our arithmetic.
"Game data" = a public dump of the game's files, **version 56.3** [S1]. Versions 57 and 58 were not checked against it; our own notes list no farm price or income change up to 57.4.

## Short answer

1. **Cash without farms**: Hard $17,248 by round 40, $38,052 by 50, $97,996 by 80. Impoppable $16,771 by 40, $37,575 by 50, $97,519 by 80, $178,909 by 100. A recorded
   no-farm win matches that total.
   One Marketplace 2-0-3 ($400) pays more than a whole round pays before round 30, about 40% of one in the 30s, 15 to 25% from 41 to 80, and 8 to 12% after that.
2. **Timing**: one full solo Impoppable run with round numbers was found (Monkey Meadow). Two farms only: the first after round 29, the second after 41, a Bank at 45, a Marketplace at 48, a
   Central Market at 74.
   No sale is mentioned. Another Impoppable win (The Cabin) had no farm at all. So farming helps, but it is not needed. No such run was found for Hard.
3. **Bananas**: 15 seconds, very likely game time (inferred, no test found), so about 5 real seconds at fast forward.
   The pointer pulls from 50 units (about 208 px across, 181 px up and down on our picture), 75 with EZ Collect.
4. **Boats**: $200 (0-0-3) and $500 (0-0-4) a round. The crosspaths 0-2-3 and 2-0-3 add **no income**. Per dollar a boat is a little worse than a Marketplace, but it shoots.
5. **Bank 0-3-2 does pay out by itself when full.** About $540 to $585 a round on average against $400 for a Marketplace, but in lumps of $7,000, the first after 12 or 13 rounds. With money going
   back into farms it is no better.

## 1. Cash from pops and round bonuses

Start cash $650 included, every bloon popped, no farm. From `memory/semantic/rounds.json`, checked today.

| After round | Hard, total | Impoppable, total | Average per round in the ten rounds before | One 2-0-3 ($400) compared with that average |
|---|---|---|---|---|
| 20 | $4,610 | $4,133 | $242 | 165% |
| 30 | $8,025 | $7,548 | $342 | 117% |
| 40 | $17,248 | $16,771 | $922 | 43% |
| 50 | $38,052 | $37,575 | $2,080 | 19% |
| 60 | $54,876 | $54,399 | $1,682 | 24% |
| 70 | $71,057 | $70,580 | $1,618 | 25% |
| 80 | $97,996 | $97,519 | $2,694 | 15% |
| 90 | - | $131,460 | $3,394 | 12% |
| 100 | - | $178,909 | $4,745 | 8% |

How sure is this?
- Recomputed from the 56.3 round lists and the cash of each bloon: **98 of 100 rounds agree** [S1, own]. Trust: high.
- Rounds 90 and 95 come out $80 and $650 higher that way. The gap is exactly what you get if leads and purples split into one child instead of two from round 81 on. So the lower figures in our
  table stand. Trust: medium.
- A recorded Impoppable win without farms and without Monkey Knowledge (The Cabin, patch 38) spent $173,750 and kept $5,174: **$178,924**, $15 from our total [S3]. Trust: high.
- Cash per pop: full to round 50, half in 51 to 60, 20% in 61 to 85, 10% in 86 to 100 [S1]. The bonus at the end of each round is $100 plus the round number [S1]. Trust: high.
- Hard and Impoppable both start with $650. Prices: Hard x1.08, Impoppable x1.08 x 1.111 = x1.20 [S1]. Trust: high.
- One website says Hard pays only 90% income. The game data has no such rule [S1]. Trust that it is wrong: high.
- **Farm and boat income is not cut after round 50**: the Bank in S2 filled in the same 11 rounds before and after round 60, and our boats paid their full $572 each late in the game. Trust: high.

What one 2-0-3 adds, if it is finished after round N and sold (80%) at the end [own, trust: medium]:

| Finished after round | Hard to round 80 | Impoppable to round 100 |
|---|---|---|
| 20 | +$22,800 (23% of all pop cash) | +$30,600 (17%) |
| 30 | +$18,800 (19%) | +$26,600 (15%) |
| 40 | +$14,800 (15%) | +$22,600 (13%) |
| 50 | +$10,800 (11%) | +$18,600 (10%) |
| 60 | +$6,800 (7%) | +$14,600 (8%) |

## 2. Timing in real games

### What was found, with its difficulty

| Source | Difficulty | What they did or advise | Trust |
|---|---|---|---|
| GameSteed, Monkey Meadow [S2], July 2023, patch 37 | **Impoppable, solo, beginner map** | Two farms, see below. No sale mentioned | high for this run |
| GameSteed, The Cabin [S3], patch 38 | **Impoppable, solo** | No farm, nothing sold, won | high for this run |
| bloon.games, Lost Crevasse [S4] | Impoppable, solo | Four farms to 2-2-0, then 3-2-0, only **after** the main attackers stood (Druid 2-4-0, Sniper 0-2-5). No rounds given | medium |
| Steam, Oct 2023, one player [S5] | any game of 80 rounds or more | Basic defense first; three 2-0-0 one by one; camo by 24, lead by 28; then 2-0-3. 40 rounds: no farm. 60: rarely | medium |
| Steam, Oct 2023, another player [S5] | not stated | A 2-0-0 and a 2-2-0; the first is sold as 2-0-2 to turn the second into a Bank; defense once the hero cannot keep up | low |
| MackanRules, Nov 2023, v39.2 [S6], AI summary | **Medium prices, boss events** | Four 2-0-0, then Marketplaces; camo at 24, lead by 28; sells at 40, because the boss comes | medium, other goal |
| Steam, Jan 2021 [S7] | Hard and Impoppable | One: the bottom path is best there, steady without work; Banks for very long games. Another: markets and ships | low, old |
| Steam, Feb 2021 [S8] | Hard, Impoppable | One: four Banks 2-3-0 with Benjamin, three on tight maps. Others: another hero, Banks still fine | low, old |
| Blooncyclopedia [S9], search summary | Impoppable | Farming helps a lot over 100 rounds; "good but not excessive"; greed early loses the one life | medium |

### The Monkey Meadow run in money [own, from the purchases in S2; trust: medium]
- Farm 1: 1-0-0 after round 29, 2-0-0 after 30, Bank 2-3-0 after 45, IMF Loan 2-4-0 after 69. Farm 2: 2-0-0 after 41, 2-0-3 after 48, 2-0-4 after 74. Quincy, no Monkey Knowledge [S2, high].
- By round 40 he had put about $2,820 of $16,771 into farms (17%). By round 50 about $15,400 of $37,575 (41%). **The big farm money came in rounds 41 to 48**, after the first MOAB was beaten.
- Two farms cost about $42,000 in all and brought about $71,000 by round 100 (loan not counted). That is about $29,000 more, 16% on top of the pop cash, without selling them.
- He bought the Central Market (+$1,000 a round for $18,000) after round 74, with 26 rounds to go.

### Defense that stood meanwhile (both Impoppable, one life, both won) [S2, S3; trust: high for these runs]

| Round | Monkey Meadow, two farms | The Cabin, no farm |
|---|---|---|
| 24 to 28 | Quincy, Wizard 0-2-0, Sniper 0-2-2 | Quincy, Druid 2-0-0, Spike Factory 0-0-0 |
| 40 | plus Wizard 0-2-4 and Super Monkey 0-1-0 | Druid 3-2-0, Spike Factory 0-2-0, Village 0-2-0, Bomb 0-3-2 on Strong |
| 63 | Wizard 0-2-4, Sniper 0-2-4, Super 2-3-0, Heli 3-0-2, Village 2-2-0 | Druid, Spikes, Village 4-2-0, Bomb 0-4-2, Dart 0-2-4, Ice 2-0-3 |
| 78 | plus Alchemist 4-0-2 | Dart is 0-2-5 |
| 90, 95 | Wizard 0-2-5, Sniper 0-2-5, Heli 4-0-2, Village 2-3-0 | plus Alchemist 4-2-0, Ice 2-0-5 |
| 98 | plus Ninja 0-2-5 (after round 97) | Village 5-2-0 (after round 96) |
| 100 | plus a second Super 2-2-0 and Bomb 0-3-2 (after round 99) | plus Wizard 4-2-0 (after round 99) |

The no-farm run had about $15,700 in defense by round 40, nearly all the cash there was.

### How early can it be done at all? [own, trust: medium as a ceiling, not a plan]
Assumed: list prices, no Monkey Knowledge, every banana collected, all farm income goes back into farms, room for all of them, nothing leaks.

| Share of pop cash that goes to farms | Hard: Marketplaces 1, 2, 3 finished in round | Impoppable |
|---|---|---|
| all (no defense, impossible in practice) | 21, 28, 33 | 24, 32, 37 |
| half | 31, 38, 42 | 35, 41, 46 |
| 30% | 38, 45, 49 | 40, 48, 52 |

- **This conflicts with our lesson L287** ("2-0-3 together, before round 20"). A 2-0-3 costs $6,155 on Hard and $6,840 on Impoppable; all cash up to round 20 is $4,610 and $4,133.
  Before round 20 only a 2-0-0 ($2,540 / $2,820) is possible beside any defense, and it has to be collected with the mouse. Monkey Knowledge discounts move this by a few rounds at most.
- Half the cash to farms until round 50, then none, ends near 2.0 times the normal cash on Hard and 1.6 times on Impoppable, on paper (farms sold at the end). But the defense then has only about
  $8,600 by round 40 on Hard.

### When to stop and sell
- **No source gives a round for selling in solo standard games.** The round-40 sale of MackanRules belongs to boss events.
- From prices alone: money put into a 2-0-3 that is sold later is back after 3 to 4 rounds; a 2-0-0 or a boat after 5 to 7 [own, trust: high].
- Our own games (co-op, Impoppable, Infernal): boats sold in rounds 94 to 96 for about $17,400 and $18,000, and the cash went into the last defense. Both were won. Trust: high for these games.

## 3. Bananas: time and reach

- Life: 15.0 seconds; 30.0 for Long Life (0-1-0), and so also for the crates of a 4-2-0 [S1]. Trust: high.
- **Game time or real time?** The record has one kind of timer for bananas, spikes and other things that lie around, in the same seconds as attack speed. Towers shoot faster at fast forward, so
  this timer should run faster too:
  about 5 real seconds at x3, 10 with Long Life. Trust: medium. **No player statement and no test was found.** One look at a farm at fast forward settles it.
- Spikes and caltrops carry the mark "round time", bananas do not [S1]. I read it so: **bananas go on rotting between rounds**, they do not wait for the next one. Trust: medium.
- Pointer reach: 50 units, 75 with EZ Collect (0-0-1) [S1]. Trust: high. With the scale in `src/assisted_btd6/engine/snug.py` (4.17 px across, 3.63 up and down):
  **208 x 181 px, and 313 x 272 px with EZ Collect** [own, trust: medium].
- Bananas land 20 to 40 units from the middle of the farm [S1] (83 to 167 px across, 73 to 145 up and down). Trust: high.
  - One farm: a pointer resting on its middle reaches all of them.
  - Two farms side by side (30 units apart), pointer between them: nearly all; the farthest lie at 55 units.
  - Four farms in a square, pointer in the middle: the outer ones are missed (up to 61 units) unless the farms have EZ Collect. [own, trust: medium]
- Not collected: 50% is still paid with 0-0-1, 85% with 0-0-2, nothing without [S1]. Trust: high.

## 4. Boats as income

| Boat | Medium / Hard / Impoppable | Pays at round end | Per price, Hard / Impoppable | Earned back | If sold later (70%) |
|---|---|---|---|---|---|
| 0-0-3 Merchantman | $3,350 / $3,615 / $4,020 | $200 | 5.5% / 5.0% | 18 / 20 rounds | 5 to 6 rounds |
| 2-0-3 | $4,050 / $4,370 / $4,860 | $200 | 4.6% / 4.1% | 22 / 24 | 7 |
| 0-2-3 | $4,400 / $4,750 / $5,280 | $200 | 4.2% / 3.8% | 24 / 26 | 7 to 8 |
| 0-0-4 Favored Trades | $8,850 / $9,555 / $10,620 | $500 | 5.2% / 4.7% | 19 / 21 | 6 |
| *Marketplace 2-0-3, to compare* | $5,700 / $6,155 / $6,840 | $400 | 6.5% / 5.8% | 15 / 17 | 3 to 4 (80%) |

- Income and tier prices: [S1], trust: high. Totals and percentages: [own], trust: high.
- **The side paths add shooting, not money**: 0-2-3 costs $1,135 more than 0-0-3 on Hard for lead popping. Buy it for defense, not as income. Camo sight is already in 0-0-2.
- With the Monkey Knowledge Trade Agreements each boat pays $20 more [S1, high]. That fits the $220 our Merchantman paid on Luminous Cove.
- Each Central Market gives boats +10%, at most +100% [S6 and our guide, high]. Our $572 per Favored Trades on Infernal = (500 + 20) x 1.1, so probably one Central Market of the partner helped
  [own, low].
- **Sell bonus of 0-0-4**: towers in its range sell for 4% more, up to three boats stack (12%), never above 95% in all [S1]. Trust: high. MackanRules says 10%; that was version 39.2.
  Farms placed inside that circle profit too: he puts them there on purpose [S6]. Trust: medium.
- Damage doubles while you hold $10,000 or more; the 0-0-4 triples at $50,000 [S1]. Trust: high. So a boat shoots best while you are saving.
- **Limits**: no limit on the number of Merchantmen was found. Trade Empire 0-0-5 ($23,000 Medium) pays $800, plus $10 per Merchantman and $20 per Favored Trades, counting at most 20 boats [S1].
  Trust: high.
  The wiki calls it worth it only from about 16 Merchantmen on [S10, search summary]. Trust: medium. That is a boss or freeplay size, not a Hard game.
- How many boats people build in a normal solo game: **not found**. The full plan of 20 boats and 10 Central Markets comes from boss events [S6, S10].
- Our own co-op games: four Merchantmen from round 51 to 79 (one became 0-0-4), and two Favored Trades that made $27,566 by round 96.

## 5. Monkey Bank without clicking

- **Yes, 0-3-2 empties itself when full.** The record says auto-collect on for 0-3-2, off for 0-3-1 and 2-3-0 [S1]; the game's own text for Banana Salvage says "Banks auto-collect when full"
  [S1]. Trust: high.
- Not seen in our own game yet. One wiki (v48) words it as "at the end of the round", also when the limit is reached in the middle of it [S11]. Trust: low.
- 0-3-2: $225 a round goes in, +15% at the end of each round, limit $7,000 [S1]. **Full after 12 or 13 rounds**, so $540 to $585 a round on average [own, medium].
- 2-3-0, emptied by hand: $325 a round, full after 10 or 11 rounds, $640 to $700 a round [own, medium]. The Monkey Meadow run emptied it after rounds 56, 67 and 78: **every 11 rounds**, $7,000
  each of the first two times [S2, high].
- The range exists because it is not settled whether interest counts the money of the same round. A 2021 test (0-3-0 with Monkey Knowledge, $5,370 after ten rounds [S7]) speaks for yes, the 11
  rounds for no.

Against the Marketplace:

| | 0-3-2 Bank | 2-0-3 Marketplace |
|---|---|---|
| Hard / Impoppable | $7,180 / $7,980 | $6,155 / $6,840 |
| Average per round | $540 to $585 | $400 |
| Per price, Hard | 7.5 to 8.1% | 6.5% |
| First money | after 12 to 13 rounds, $7,000 at once | next round |
| If all income goes back into farms, growth per round [own, medium] | 5.4 to 5.8% | 6.5% |
| Sells for | 80% | 80% |

- So the Bank gives more cash in total, the Marketplace gives it sooner. Early, while money is put back into farms, the Marketplace is at least as good. Later, with 13 or more calm rounds ahead,
  the Bank earns more.
- The last filling is lost time if the game ends or the farm is sold in the middle of it. Count in whole fillings: 13, 26, 39 rounds.
- On Impoppable the locked money cannot answer a surprise unless it is withdrawn by hand first. Trust: medium.

## What stayed unknown

1. A solo **Hard** game with round numbers for farms. Nothing was found; the Impoppable run is the nearest thing.
2. When good players sell farms before round 80 or 100 in standard games.
3. A direct test or a player statement on banana life at fast forward.
4. Whether selling a Bank pays out what is inside. Withdraw first.
5. The exact order of deposit and interest in the Bank (12 or 13 rounds).
6. How many boats people build in a normal solo game.
7. Videos: no transcript could be read directly. MackanRules was read as an AI summary of its captions, so its numbers may be wrong.
8. bloonswiki.com and the Fandom wiki were used only through search summaries.

## Sources

- S1: game data 56.3, https://github.com/KyleDerZweite/btd6-atlas (Towers/BananaFarm, Towers/MonkeyBuccaneer, Upgrades, Mods/Hard and Impoppable, IncomeSets, Rounds/DefaultRoundSet, Bloons,
  Knowledge, textTable), read 2027-01-01
- S2: https://www.gamesteed.org/guide/btd6-monkey-meadow-impoppable-guide
- S3: https://www.gamesteed.org/guide/btd6-the-cabin-impoppable-guide
- S4: https://bloon.games/how-to-beat-impoppable-on-lost-crevasse
- S5: https://steamcommunity.com/app/960090/discussions/0/3887226396796027847
- S6: https://opentools.ai/youtube-summary/the-ultimate-btd6-farming-guide
- S7: https://steamcommunity.com/app/960090/discussions/0/3001052356448476714
- S8: https://steamcommunity.com/app/960090/discussions/0/4677521348355129050/
- S9: https://www.bloonswiki.com/Strategy:Impoppable_(BTD6) and https://www.bloonswiki.com/Impoppable_(BTD6) (search summary)
- S10: https://www.bloonswiki.com/Trade_Empire_(BTD6) (search summary)
- S11: https://wiki.biligame.com/btd6/%E9%A6%99%E8%95%89%E5%86%9C%E5%9C%BA (Chinese wiki, v48)
- Our own: `memory/semantic/rounds.json`, `memory/semantic/lessons.md` (L287, L324), `memory/episodic/2026-12-25-190013-infernal-impoppable/`,
  `memory/episodic/2026-12-29-215452-infernal-impoppable/`

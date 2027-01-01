# Farming: money that makes money (solo games)

Written 2027-01-01, when Jack asked for a set of farming skills for solo games ("right now, when you play solo, you build defense"). Research with sources: [../../knowledge/2027-01-01-solo-farming.md](../../knowledge/2027-01-01-solo-farming.md).
Prices are Hard / Impoppable. What our own games show stands at the end of this file and outranks the rest. All tiers: `towers-support.md`, section Banana Farm.

**Think of a farm as a savings account that pays about 6% a round and gives 70 to 80% back when sold.** Cash in the wallet pays nothing. So the question is not "is there time to earn the price back" but
"when do I need this money again": cash that is not needed in the next 4 to 6 rounds is better off in a farm, nearly to the end of the game.

| Farm | Hard | Impoppable | pays a round | earned back | earned back if sold later | mouse |
|---|---|---|---|---|---|---|
| 0-0-0 | $1,350 | $1,500 | $80 | 17 to 19 rounds | 5 to 6 rounds | yes |
| 2-0-0 | $2,540 | $2,820 | $160 | 16 to 18 | 5 | yes |
| **2-0-3 Marketplace** | $6,155 | $6,840 | $400 | 15 to 17 | **3 to 4 (sells for 80%)** | **no** |
| 0-3-2 Bank | $7,180 | $7,980 | about $550, as $7,000 every 12 or 13 rounds | 13 to 14 | count whole fillings | no, it empties itself when full |
| 4-2-0 Banana Research Facility | $27,490 | $30,540 | $1,875 (crates) | 15 to 16 | 5 | yes, and what rots here is big |
| 2-0-4 Central Market | $22,355 | $24,840 | $1,400 | 16 to 18 | 3 to 4 | no |

## Where the money of a game is (no farms, everything popped)

| After round | 20 | 30 | 40 | 50 | 60 | 70 | 80 | 90 | 100 |
|---|---|---|---|---|---|---|---|---|---|
| All cash so far, Hard | $4,610 | $8,025 | $17,248 | $38,052 | $54,876 | $71,057 | $97,996 | | |
| Impoppable | $4,133 | $7,548 | $16,771 | $37,575 | $54,399 | $70,580 | $97,519 | $131,460 | $178,909 |

- **Up to round 20 there is no money for a Marketplace** ($6,155 on Hard): at most one 2-0-0 beside the defense, collected with the mouse. Where a lesson says "2-0-3 before round 20", that is Easy or Medium talk.
- **Rounds 41 to 50 bring about $20,800, more than all the rounds before together.** The wall before it is the MOAB of round 40. Who beats it cheaply can farm the rounds after it; the one solo Impoppable run we have numbers of put 17% of its
  cash into farms by round 40 and 41% by round 50.
- One Marketplace finished after round 40 and sold at the end adds about $14,800 to a Hard game (15%) and $22,600 to an Impoppable one; after round 50 $10,800 and $18,600. Three of them are half a game's money more.
- Farm income is not cut after round 50, while bloons pay half from 51 and a fifth from 61 on. So late farms still pay in full.

## How to think about it
- **It grows only if the income goes back in**: at 6% a round, money always put back doubles in about 12 rounds.
- **The price of farming is the defense you do not have meanwhile.** Before each farm ask: does the defense hold the next 5 rounds without this money? Known walls: 28 (lead), 33 (camo), 38 to 40 (ceramics, the first MOAB),
  60, 63, 76, 78, 80, and on Impoppable 90, 95, 98, 100. Have the answer to a wall ready before it comes, then farm on. On Impoppable one leak ends the game: defense first, always.
- **Project the leak (Jack, 2027-01-01).** While you farm you do not defend, so picture the next rounds before you buy: what comes, what stands on the road, how much would get through? On Hard there are 100 lives and a shield of 25 on top, so a few leaked bloons for an earlier farm are a fair price.
  Impoppable has one life: there the answer must be none.
- **Experience goes by cash, and farms take their part**: every round's tower XP is shared out by the cash that stands in each kind of tower (coop.md). Alone all of it is ours, but money in farms feeds the Banana Farm, which has plenty. To level a monkey, put the farm money into that monkey later.
- **Not more than needed:** farms are for what the cash would not have bought in time. When the next big things are paid anyway, build them.
- **A farm is also the emergency fund**: a Marketplace gives 80% of everything paid for it back at once. Your tower list shows what each farm sells for.
- **Getting out:** sell when the rounds left times the income are less than what the money can do as defense now. Jack sells what only makes money about 5 rounds before the last one (our co-op wins: in rounds 94 to 96).
  Do it between rounds, a few at a time, with the spot for the new tower already known.
- **Farms do nothing for the defense and are very big.** Put them side by side in a corner that no attacker wants, far from the road.
- **Water maps:** Merchantmen (Buccaneer 0-0-3, $3,615 / $4,020) pay $200 each ($220 on this account) at the end of every round without the mouse, and still shoot. The second path (0-2-3) adds lead popping, not money.
- Not in CHIMPS.

## Collecting bananas
- Farms that are not Marketplaces or Banks throw bananas on the ground 20 to 40 range units away (up to 165 px), spread over the round. They rot after 15 seconds, most likely of game time: about 5 on the clock at fast forward. Long Life (0-1-0) doubles it.
- **No click: the mouse only has to be near them**, about 200 px across and 180 up and down (half as far again with 0-0-1). A mouse that rests on the middle of a farm gets all of it; between two farms side by side nearly all of both.
- Order `collect farm1 farm2` once, and it goes on by itself whenever the hands are free. **Every `place` and `up` takes the mouse away for 5 to 10 seconds**, so buy between rounds. Abilities are fired by keys and do not disturb it.
- 2-0-2 is the half-automatic step on the way to a Marketplace: what nobody collects still pays 85%.

## What our games showed
- **Collecting works without loss** (Lotus Island, Hard, 2027-01-01, measured to the dollar with `scripts/income.py`): one farm with the mouse resting on it brought $80 a round at 0-0-0, $120 at 1-0-0, $160 at 2-0-0, in rounds 13 to 19, at fast forward and while towers were bought.
  So `collect farm1` is enough, and nothing needs to be bought only because of rotting.
- The first farm of a game costs less here: $1,225 on Hard instead of $1,350 (Monkey Knowledge: Farm Subsidy and Flat Pack Buildings).
- **First farming game won: Lotus Island, Hard, 100 lives never touched, 239 at the end** (each Marketplace also gives a life a round here), 19 minutes, first try. Cash generated by farms: **$64,240**; $187,490 spent (with what the farms sold for) against $99,610 in the game before without farms, and
  **393 abilities** against 118 and the old record of 272.
  | By round | 37 | 43 | 50 | 56 | 70 | 80 |
  |---|---|---|---|---|---|---|
  | All cash in | $20,971 | $33,046 | $56,774 | $77,274 | $124,147 | $156,768 |
  | of it from farms | $7,930 | $12,330 | $19,372 | $30,286 | $53,740 | $59,422 |
  What it did: one 0-0-0 in round 13 behind a hero, a Dart and a Tack 0-3-0; 2-0-0 by 18; a second and third farm by 24 and 29; Tack 2-4-0 (round 32) and MOAB Assassin (37) before the MOAB; the three became Marketplaces in 39, 41 and 43, a fourth and fifth in 50 and 54;
  from 56 on everything into attackers; farms sold one by one in rounds 71 to 75.
  What to do better: the defense was far stronger than needed from round 56 on, and **the farms could have been sold a few rounds earlier**, since a tower bought for its ability needs rounds to use it in. Between 30 and 56 the same money could carry one or two farms more.


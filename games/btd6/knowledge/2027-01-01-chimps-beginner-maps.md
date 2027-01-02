# CHIMPS on a Beginner map with nothing above tier 3: Logs, the other maps, ABR and the openings (research, 2027-01-01)

Question: where and how do we win CHIMPS with no tower above tier 3, and what wins Alternate Bloons Rounds (ABR) and Impoppable on the same map first?
Follows section 4 of [2026-12-31-goal-mixed-bag.md](2026-12-31-goal-mixed-bag.md) and replaces the ranking in [2026-11-02-easiest-beginner-maps.md](2026-11-02-easiest-beginner-maps.md).

Trust: [read] page or picture opened by me, [snippet] only a search summary, [own] our files or arithmetic on them, [guess] my inference.

## Answer in short

1. **Logs.** One lane, second longest Beginner map, no square far from the road, a pond in the middle.
2. **There is proof that tier 3 is enough on Logs in Impoppable.** A Steam guide shows round 100 on Logs, Impoppable, 1 life, with nothing above tier 3: Sauda, one Wizard, two equal groups
   (two Robo Monkeys, a Village 2-3-0, two Alchemists 3-0-2) and two Dark Knights [read, text and picture].
   It is **not** a CHIMPS game: Monkey Knowledge was allowed, and the guide gives no rounds.
   For CHIMPS itself see the parallel note [2027-01-01-chimps-tier3-published.md](2027-01-01-chimps-tier3-published.md): hero-carried wins with one cheap tower, also on Logs and Resort.
3. **The same board is affordable in CHIMPS**: about $158,900, and $177,400 has come in by the start of round 100 [own]. Impoppable has the same rounds and dearer towers ($176,500).
   So **Impoppable on Logs, played with tier 3 only, is the dress rehearsal** for the goal game.
4. It is two compact groups, each around its own Village, not one. One group costs about $60,400 and is complete around round 66. Nobody was found who held rounds 80 to 100 with one.
5. **Unlock chain confirmed**: Hard Standard, ABR, Impoppable, CHIMPS, per map [read, two sites].
6. **CHIMPS uses Hard prices (x1.08), not x1.20** [read, two sites]. Our `game-basics.md` and `rounds.json` say x1.20 and should be corrected.
7. Opening: the hero alone holds the first rounds. Recorded runs on much shorter maps bought nothing after Quincy until round 8 to 12 [read].
8. The tier 3 limit belongs only to the goal game. ABR may use tier 4, farms and Monkey Knowledge.

## 1. Logs

### Layout
Read off a picture with arrows [read], in words. It is not our 1440x900 frame, so take no coordinates from it.

The road is a grid of **four columns and three rows**, and the turns lie under or inside six logs. In order:
1. In at the **top left**, then **down column 1**.
2. Under the bottom left log, **up column 2**.
3. Under the top log, **down column 3**.
4. Under the bottom right log, **up column 4**.
5. Through the upper right log, **row 1 to the left**, across all four columns.
6. Through the left log, **row 2 to the right**.
7. Through the lower right log, **row 3 to the left**, and out at the **left, below the middle** (the "bottom left" of other sources).

- So there are 12 crossings, and each is passed twice: once on the columns, once on the rows.
- Length: 53.1 seconds for a red bloon at Hard speed [snippet, wiki], 60.3 at Medium speed [read]. Only Scrapyard is longer, by 0.3.
- The columns are roughly the first half of the trip, the rows the second half [own, measured on the picture]. What slips past the columns comes back to the same squares on the rows.

| Square | Road around it |
|---|---|
| Left square between rows 1 and 2 | columns 1 and 2, rows 1 and 2, row 3 a little further: five passes |
| **Pond**, middle square between rows 1 and 2 | columns 2 and 3, rows 1 and 2, row 3 a little further: five passes |
| Right square between rows 1 and 2 | columns 3 and 4, rows 1 and 2, row 3 a little further: five passes |
| The three squares between rows 2 and 3 | two columns, rows 2 and 3: four passes |

- **Water**: only the pond. Room for 5 Subs or Mermonkeys, or 4 Buccaneers [snippet].
- **Sight**: the six logs block it; they are hollow, so one can see in at the open ends [read]. Bloons under a log can still be hit by towers that ignore sight [snippet]. The middle squares have no log between them.
- **Nothing removable**, no high ground [read].

### The tier 3 board from the picture (Impoppable, round 100, 1 life)
Places are from the picture, upgrades from the guide's text [read].

| Group | Where | What |
|---|---|---|
| 1 | middle square between rows 2 and 3, just below the pond | Sauda |
| 2 | above row 1, between columns 1 and 2 | Wizard 0-2-3 (Shimmer), on Strong |
| 3 | left squares | two Super Monkeys 2-3-0 (Robo), the Village 2-3-0 between them at the upper edge, two Alchemists 3-0-2 just below |
| 4 | right squares | the same again |
| 5 | above row 1, between columns 3 and 4 | two Super Monkeys 0-2-3 (Dark Knight), in reach of the right Village |

- Guide's order: Sauda, Wizard 0-2-0 then 0-2-3, first Super 0-2-0, 2-2-0, 2-3-0, then the groups, the Dark Knights last "for safety".
- Guide's warnings: every Super must stand in a Village's radius, or rounds 95 and later (purples, DDTs) go wrong; one Alchemist per Super; Alchemists as high up as possible, so the Village reaches them.
- The picture shows $2,624 left and no farm. The board costs nearly all the cash the rounds pay, so it was probably won without much farm income [guess; farms could have been sold].
- The wiki's advice for that season's goal (10 Impoppable wins with at most tier 3) agrees: Robo Monkey carries the middle game, then more of them, with Berserker Brew, MOAB Glue and Villages [snippet].

### When each piece is affordable in CHIMPS
[own: our `towers.json` at x1.08, `rounds.json`, every dollar spent in this order. The rounds are arithmetic, not a tested plan.]

| Bought | Spent in all | Ready before round | Impoppable x1.20 |
|---|---|---|---|
| Sauda | $650 | 6 | 6, only with the hero discount |
| Wizard 0-1-0, 0-2-0 | $2,110 | 10, 14 | 10, 14 |
| Wizard 0-2-3 | $4,165 | 22 | 23 |
| Super 0-2-0 | $10,535 | 36 | 37 |
| Super 2-2-0 | $15,395 | 40 | 42 |
| Super 2-3-0 | $23,495 | 46 | 48 |
| Village 0-2-0, then 2-3-0 | $37,370 | 49, 51 | 50, 55 |
| Two Alchemists 3-0-2 | $45,250 | 55, 56 | 56, 59 |
| Second Super 2-2-0, then 2-3-0 (**first group done**) | $64,580 | 63, 67 | 66, 72 |
| Third Super 2-3-0 | $83,910 | 78 | 80 |
| Second Village 2-3-0, third Alchemist | $101,725 | 82 | 84, 85 |
| Fourth Super 2-3-0, fourth Alchemist | $124,995 | 86, 88 | 92, 93 |
| Two Dark Knights | $158,905 | 94, 97 | 97, 100 |

About $18,500 is left before round 100 in CHIMPS: room for Glue 0-2-3 ($5,675) and a Spike Factory 0-3-2 ($5,885).

Holes to close, all from our own tables [own]:
- **Purples.** A Super with Plasma (2-x-x) cannot pop them until the Village has Monkey Intelligence Bureau (x-3-x), and the Wizard's magic cannot either. Purples come in 25, 32, 45 (camo), 48 (30 camo regrow), **62 (250)**,
  78 and 95. So that Village must stand before 62. Until then something sharp is needed beside Sauda; a Super still at 0-2-0 is sharp.
- **Camo before the Village** rests on Sauda and the Wizard's Shimmer, before round 24 and again in 33 and 36.
- **Leads in 28 and 30**: the Wizard's Fireball, and Sauda's ability from level 3.
- **Round 63** comes with one Robo and one 2-2-0 Super. This is the thinnest moment of the order; a Glue or Bomb before it may be worth more than the second Alchemist [guess].

### Other Logs plans (they break the tier limit, useful for Impoppable)
- Boat: Buccaneer on the left side of the pond to Carrier Flagship 5-2-0, Etienne, Village to 5-0-2, Boomerang 5-0-2 standing on the ship. No abilities used [read, bloon.games].
- Sauda, Ninja 4-0-1, Alchemist, Spike Factory 0-2-5 at the exit [read, mobilegamemaster]. Low trust: it calls the track "mostly straight", which the picture refutes.

### ABR on Logs
- A 2020 Steam thread: easy for this mode because the road is long. Free Dart to 0-2-2, Sub 2-2-0 in the pond, Benjamin, second Sub 2-0-2, Bomb 2-3-0, about three farms. Another voice: Alchemist with Ninjas; the Alchemist covers the leads [read, old].
- Plan for us: section 3.

## 2. Ranking for one compact group

Length in seconds for a red bloon at **Hard** speed (the speed that counts here). [snippet] = wiki list. "calc" = a Medium figure x0.88, the ratio that fits every map where I have both. "calc?" = the page does not say which speed it means.
As far as the pages say, every Beginner map has one entrance and one exit in normal play.

| # | Map | Length | Why, for one group | Water | Sight |
|---|---|---|---|---|---|
| 1 | **Logs** | 53.1 [snippet] | five passes around each middle square; tier 3 Impoppable proven | pond in the centre | six logs, not between the middle squares |
| 2 | **Resort** | 47.8 [snippet] | three nested rings, smallest first; all pass the same corner at the top right, where "a handful of towers" is enough [read] | pool on the right | two umbrellas, one palm |
| 3 | **Cubism** | 43.3 [snippet] | loops around a dense centre; second choice of the two-tower players after Logs [read] | small lake at the top, big one bottom right | nothing blocks |
| 4 | Candy Falls | 42.4 [snippet] | crosses itself in a small space, two or three chances per bloon [read] | river | one house near the middle |
| 5 | In The Loop | 39.1 [snippet] | three loops; entrance and exit close together, so one group sees start and end [read] | pond in the top right loop | wheelbarrow top right |
| 6 | Four Circles | 36.4 [snippet] | the top right circle is used on the way in and out; very easy early rounds (Wizard or Sub start) [read] | pool bottom right | practically none |
| 7 | Spa Pits | 50 calc? | road touches the central pool several times, first pool circled twice [read]; much water, land for a big group doubtful [guess] | everywhere | rocks at the edge |
| 8 | Skull Tweak | 36 calc? | the nest sees the start twice and the end, but Village and main tower hardly fit there together [read] | pond, four pools | the skull |
| 9 | Monkey Meadow | 29.2 [snippet] | short, but two crossings in the centre, and the best documented: step by step runs for all modes [read] | none | only corner trees |
| 10 | Three Mines 'Round | 42 calc? | three laps round the middle [read] | small spots | crystals, until paid away |

After these, without a fixed order:
- Crossings or double passes: Frozen Over 35.5 (central floe, water beside it), Carved 39.3 (the mouth sees two passes), Winter Park 36 calc (four loops, returns to the same tower less often), Tree Stump 38.9 (spiral, no water),
  Middle of the Road 40.2 (buildings block), Park Path 35.4 (wide curves, river), Skates 37.9.
- Weaker for one group: **Scrapyard** 53.4 (longest of all, but spread out, no water, sight blocked), Tinkerton 39.0 (group at the end of the pipes), Hedge 38.5 (hedges, no water), One Two Tree 38 calc? (building plots limited by round).
- Short: Lotus Island 32.3, Alpine Run 32.2, The Cabin 30.5 calc, Town Center 30.5 calc, End of the Road 26.5 (the shortest).

Places 1 to 3 are backed by several sources. From 4 on the order is my weighing of length, passes and room [guess].
**New maps in 55 to 58**: I found only Scrapyard Derby (version 58), and it is Intermediate [read]. The Beginner list still has 26 maps [read].

## 3. Alternate Bloons Rounds

Hard prices, rounds 3 to 80, 100 lives, $650. Knowledge, farms, selling and tiers 4 and 5 are allowed [read].
The full list is in `memory/semantic/rounds-abr.json`. I compared it with CyberQuincy's ABR data: **the bloons agree in all 78 rounds** [own]. Two remarks on its cash:
- From round 51 on it pays about $76 to $144 less per round than CyberQuincy's file. The latter keeps the full end-of-round bonus. I cannot say which is right.
- Its running total stands at $853 before round 3. A Hard game starts there with $650, so real cash is about **$203 lower** than `cumulative_cash`.

| Round | What is different | Needed |
|---|---|---|
| 5, 7 | 12 camo reds and a camo regrow; 15 camo blues, 2 blacks | camo sight by round 5: Sauda or a Ninja |
| 10 | first 2 leads (standard: 28) | Alchemist, Sniper 1-0-0 or Wizard 0-1-0 |
| 15, 22 | 3 purples; 16 purples | something sharp, not only Wizards |
| 23, 24 | 4 leads; one **camo lead** | camo and lead on the same tower, or Shimmer |
| 27 | 250 camos (100 red, 60 blue, 45 green, 45 yellow) | Shimmer or a Village with radar |
| 28, 30 | 6 regrow leads; **9 camo leads** | as in 24, but more of it |
| 32, 35, 38 | first ceramics; 30 camo blacks and 25 purples; 42 purples and 14 leads | brewed main tower |
| 40 | the first MOAB is fortified | single-target damage |
| 43, 47, 50 | 2 MOABs; 3 MOABs; 6 MOABs, 2 of them fortified | as above |
| 51 | 28 **camo fortified ceramics** | camo for everybody |
| 54, 57, 60 | first BFB (standard: 60); BFB and 25 ceramics; **fortified** BFB | |
| 59 | 50 camo regrow leads, 20 camo fortified ceramics | camo and lead for everybody |
| 62, 63 | 250 purples with 2 BFBs; 110 ceramics (40 camo, 30 fortified) with 5 MOABs | |
| 65, 75 | 50 fortified ceramics with 3 BFBs; 8 BFBs (2 fortified) | |
| **76, 77** | **10 BFBs** (standard: 60 regrow ceramics); 11 fortified MOABs, 5 fortified BFBs | real blimp damage |
| 78 | 72 camo and 60 fortified ceramics, 80 purples | |
| **79, 80** | 500 camo rainbows, 4 fortified BFBs, a ZOMG; **2 ZOMGs** | the end boss is double |

Rounds 21, 33, 36, 39 and 74 are weaker than in the standard set: good rounds to save in.

**Recorded openings** (no Monkey Knowledge, 2023 and 2024 versions) [read]:
- Monkey Meadow: Quincy in round 3, Ninja after 5, Alchemist after 9 (for the leads), Ninja 3-0-1 by 17, Alchemist 2-1-0 by 21 (its dip lets the Ninja pop the camo lead), 3-2-0 by 27. The run lost 14 lives to round 5 and won.
- The Cabin: Ninja in 3, Sniper in 4 and 1-0-0 by 9, Wizard in 12, 0-2-2 by 20 and 0-2-3 by 26, no hero. It fell from 100 to 64 lives in rounds 3 to 9 and still won.

**For us on Logs** [guess, from the above]: Sauda first (sees camo from level 1, so round 5 is covered; $650 on Hard, $585 with our hero discount), Ninja by about 6 to 8, **Alchemist by 9**, Wizard to 0-2-3 before 27, the Alchemist to 3-2-0 by about 30,
Village with radar by 45. Money goes to blimp damage from 60 on, for 76 to 80. Leaks are not fatal here: 100 lives absorb rounds 5 to 9. Fandom players also name Sauda as the best ABR hero [snippet].

## 4. Openings for $650 in Impoppable and CHIMPS

Both start at round 6 with one life and use the standard rounds. Camo first comes in 24, leads in 28, a MOAB in 40.

| First buy | CHIMPS (x1.08) | Impoppable (x1.20) |
|---|---|---|
| Quincy | $585, $65 left | $650, nothing left |
| Sauda | $650, nothing left | $720, **not affordable** without the hero discount (then about $650) |
| Sub and Dart | $565 | $630 |
| Three Darts | $645 | two Darts $480, three do not fit |

So "hero and a Dart before round 6", as several guides write, does not work in either mode without Monkey Knowledge. Check the live price of the hero before the game.

**What recorded runs did** [read, gamesteed, versions 37 and 38, no Monkey Knowledge; both maps are only about 30 seconds long, Logs is 53]:

| Run | Rounds 6 to 30 | Up to 40 |
|---|---|---|
| The Cabin CHIMPS | Quincy 6; Dart 0-1-3 at 11 (camo); Dart 0-2-3 and Boomerang 0-0-2 at 15 (leads); then tier 4 at 25 | Boomerang 4-0-2 at 35, Alchemist 3-2-0 and Village at 39 |
| Monkey Meadow CHIMPS | Quincy 6; Ninja 1-0-0 at 12, 1-0-2 at 15; Wizard 0-2-1 at 22 | Wizard 0-2-3 at 32, 0-2-4 at 35, Super 1-1-0 at 39 |
| The Cabin Impoppable | Quincy 6; Druid at 8, 2-0-0 at 14 (leads); Spike Factory at the exit at 19 | Village 0-2-0 at 31, Druid 3-2-0 at 35, **Bomb 0-3-2 at 39** for the MOAB |
| Monkey Meadow Impoppable | Quincy 6; Wizard 0-1-0 at 10, 0-2-0 at 14; Sniper 0-0-1 at 18, 0-2-2 by 23; a farm at 29 | Wizard 0-2-3 at 35, 0-2-4 at 37, Super at 39 |

Common to all four: **hero first, nothing for two to six rounds, then one cheap tower about every four rounds.** None needs an ability pressed at an exact moment before round 40.
The Cabin Impoppable run stays at tier 3 or lower through round 41, so a tier 3 start is proven there.

**For us on Logs** [guess, built from these]:
1. **Sauda** (CHIMPS, or Impoppable with the discount) in the middle square below the pond, where the winning picture has her: columns 2 and 3 and rows 2 and 3 pass her. She handles camo from the start. Quincy if she is too dear.
2. Wizard 0-1-0 by 10 (leads), 0-2-0 by 14, 0-2-3 by 22. If rounds 6 to 9 look thin, a Dart first: it delays the Wizard by about one round.
3. A safety net costs little and needs no timing: Spike Factory 0-0-0 near the exit ($1,080 in CHIMPS) about round 19, as in the Cabin run.
4. A Bomb 0-3-2 ($2,725) by 39 if the Super is not at 2-2-0 in time.

Another water start: Sub and Dart, the one nearer the entrance on Strong, called a common start [snippet].

## Not found

- By my own searches, a CHIMPS win with nothing above tier 3. The parallel note [2027-01-01-chimps-tier3-published.md](2027-01-01-chimps-tier3-published.md) has them from the two-tower lists; I did not check them. A Ninja Kiwi channel video shows round 100 Impoppable with at most tier 3 (about 2018); its towers are not in the text.
- The rounds and the order inside the tier 3 Logs game, its version (May, year not shown; the goal it names is from the 2026 season) and its Monkey Knowledge.
- A recorded ABR or Impoppable run on Logs with rounds. The step by step site has none for Logs or Resort.
- Exact length of Skull Tweak, Spa Pits, Three Mines 'Round and One Two Tree at Hard speed.
- bloonswiki.com (refused before), Fandom (402) and NamuWiki (403) could not be read directly. One Steam guide ("Easy CHIMPS guide") answered 429 and was left alone.

## Sources

Read on 2026-12-31 and 2027-01-01:
- https://steamcommunity.com/sharedfiles/filedetails/?id=3721133785 (Logs Impoppable, max tier 3; text and picture)
- https://sarahs-btd6-site.onrender.com/guides/maps/easy-maps/logs (picture of the route with arrows)
- https://wiki.biligame.com/btd6/%E5%9C%B0%E5%9B%BE (all 26 Beginner maps: route, water, sight, removable things)
- https://bloon.games/btd6-wiki/maps/logs/ and the pages there for Resort, Cubism, Four Circles, In The Loop, Skull Tweak, Three Mines 'Round, Candy Falls, Carved, Spa Pits, Frozen Over, Park Path, Tree Stump, One Two Tree, Winter Park, Tinkerton,
  Monkey Meadow, Hedge. Used for layout and length only: their CHIMPS outlines are one template with the names changed
- https://bloon.games/btd6-wiki/topics/game-modes/chimps/ , https://bloon.games/btd6-wiki/topics/game-modes/alternate-bloons-rounds/ (rules, prices, unlock chain)
- https://bloon.games/how-to-beat-chimps-on-logs/ , https://bloon.games/top-5-easiest-maps-for-chimps-beginners , https://mobilegamemaster.com/btd6-first-black-border-guide-chimps-logs/
- https://www.gamesteed.org/guide/btd6-the-cabin-chimps-guide , -impoppable-guide , -alternate-bloons-rounds-guide ; the same three for https://www.gamesteed.org/guide/btd6-monkey-meadow-chimps-guide
- https://docs.google.com/spreadsheets/d/1ncUDCUTV_rVcYAr5N6xnRoV0hq15Xgx7pFimqotUxgY/edit (two-tower CHIMPS notes: Logs first, then Cubism)
- https://www.thegamer.com/bloons-tower-defence-6-easiest-maps-chimps/
- https://steamcommunity.com/app/960090/discussions/0/3148519094653103755/ (Logs in ABR, 2020)
- https://github.com/hemisemidemipresent/cyberquincy (`jsons/round_sets/abr.json`, `rounds_topper.json`)

Only as search summaries:
- https://www.bloonswiki.com/List_of_maps_in_BTD6 (Hard lengths), /Logs , /Strategy:Social_Season_Event , /Social_Season_Event , /Strategy:Alternate_Bloons_Rounds
- https://bloons.fandom.com/wiki/Red_Bloon_Seconds , /wiki/Logs , /wiki/Alternate_Bloons_Rounds/Strategies , /wiki/C.H.I.M.P.S./Strategies
- https://www.youtube.com/watch?v=LfuptBH6oHs (Impoppable without tier 4 and 5)

Own data: `memory/semantic/rounds.json`, `rounds-abr.json`, `towers.json`, `lessons.jsonl` (L049, hero price on our account).

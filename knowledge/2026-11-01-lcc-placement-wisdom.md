# Placement reasoning from expert and Least Cash CHIMPS play

Date: 2026-11-01. Web search only. Purpose: extract the reasoning behind good placement,
never builds or tables (AGENTS.md rule 1). Overlaps with `2026-11-01-placement-and-naval-play.md`
and `2026-11-01-map-start-placements.md`; read those too.

## 0. Honest coverage report

Source access was poor. bloonswiki.com (403), bloons.fandom.com (402), breezewiki (bot wall),
naguide.com (403), Steam guides (429) and the Reddit mirror (DNS failure) could not be
fetched. What I have is search-engine summaries of those pages plus two readable pages. No
Least Cost CHIMPS (LCC) text for any named map was found. Most hero-placement hits were
scraped spam sites. So large parts below are LOW (reasoned from game mechanics, to be
verified in play) and are labeled so. Do not treat LOW items as facts.

Trust labels: HIGH = stated by a wiki or guide in a snippet or page I read; MED = one
community source, or consistent across weak sources; LOW = my own inference or memory.

Sources used:
- S1 Blooncyclopedia CHIMPS strategy, via search summary: https://www.bloonswiki.com/Strategy:CHIMPS
- S2 Fandom CHIMPS strategies, via search summary: https://bloons.fandom.com/wiki/C.H.I.M.P.S./Strategies
- S3 naguide.com placement analysis (track coverage vs opportunities of attack), via summary: https://naguide.com/?p=87842
- S4 r/btd6 CHIMPS "zones" beginner guide, via summary: https://r.darklab.sh/r/btd6/s/ADJmNwXAhI
- S5 Steam guide "How TO Beat Any CHIMPS map", via summary: https://steamcommunity.com/sharedfiles/filedetails/?id=2831702780
- S6 Monkey Meadow CHIMPS strat page (read in full): https://sarahs-btd6-site.onrender.com/guides/maps/easy-maps/monkey-meadow
- S7 Logs page on the same site (read; strat section empty): https://sarahs-btd6-site.onrender.com/guides/maps/easy-maps/logs
- S8 bloonswiki map pages, via summary (Cracked, Downstream): https://www.bloonswiki.com/Cracked
- S9 Generic hero-placement listicles (spam-grade, treat as weak): https://prod.eaglehills.com/?p=9578

## 1. What makes a placement good

1. Track coverage and opportunities of attack. S3 measures both: how much track is in range,
   and how many separate times a bloon enters range. Slow-firing towers gain more from extra
   opportunities; fast-firing towers gain more from raw coverage. MED.
2. Zones. S4 defines a zone as a stretch of track one tower can see; the best spots touch
   two or three zones even if each is small. A single-target tower wastes spare coverage and
   gets no second chance, so add coverage further down the track to catch leakers. MED.
3. Curves beat straight lines. A tower on a bend can hit two sections of track, a tower on a
   straight gets one pass. MED (S4).
4. Pierce alignment. A dart tower close to a straight stretch throws along the line of
   bloons and tends to hit two per shot. MED (S4). Range edge alignment otherwise: LOW.
5. Line of sight. Trees, bushes and rocks block sight; long-range towers (Sniper, Intel) can
   have vision blocked; removing the obstacle can open new spots; on Cracked, long-range
   towers do best on one particular side of the central rock to see several track sectors.
   HIGH for the blocking, MED for the Cracked example (S8).
6. Entrances vs exits. Early rounds are won near the entrance (bloons are slow and few, and
   you get the longest time to shoot); leaks are caught near the exit. LOW, inferred, but it
   matches S4's advice to add late coverage.
7. Crossings and intersections: a spot seeing several track passes gives repeat attempts.
   Logs is called easiest partly for its many intersections (existing note). LOW for
   general rule.
8. Water and elevation: water towers need water; elevation matters to a few heroes (Sauda,
   Obyn, Ezili are said to like high ground, S9, LOW because the source is spam and no
   mechanic confirms it). Treat "elevated" as unverified.
9. Buff overlap. Place key attackers as close as possible to Village and Alchemist (S5,
   MED); S2 says to weigh which towers sit near each other, and how each placement affects
   Alchemist buffs and range-based buffs (HIGH). Range buffs (Village, Obyn's totem areas)
   only reach towers whose centers fall inside the radius, so the buff source goes between
   its recipients. LOW inference.
10. Selling: in CHIMPS you cannot sell; towers are removed only by Support Chinook, Adora
    sacrifice or a map mechanic (S2, HIGH). So placement must be right the first time. In
    normal play, sell-and-rebuy to relocate loses part of the cost; use it only in the first
    seconds after placing (LOW).
11. Camera and cursor aiming: not found in any readable source. Only the existing repo note
    covers it. UNKNOWN.

## 2. Per map

Almost nothing map-specific was readable. What exists:

- Monkey Meadow (S6, one CHIMPS strat, HIGH for what it says): the hero (Gwendolin) is put
  next to the tack shooter, and the strat then keeps adding support (Alchemist, Village)
  as close to that tack as possible, plus a spike factory near the end. The reasoning
  principle is a single clustered kill zone, with buffs inside it. The page itself gives no
  reasons; the cluster-for-buffs reading is mine. It also says many rounds are lax, so
  upgrades need not happen the instant cash allows, and the run ended with a large unspent
  surplus (about 91k). Another forum comment says Sauda with a central position would
  probably beat Quincy there (MED, weak).
- Logs (S7): one entrance, one exit, longest map (a red bloon takes about a minute). The
  CHIMPS strat is "coming soon", so no placement text. Existing note covers the many
  intersections.
- In The Loop, Resort, Cubism, Four Circles, Three Mines 'Round, Tinkerton, Tree Stump, Hedge,
  Town Center: no usable text found. UNKNOWN. Map shape suggests (LOW): on loop and circle
  maps a center position sees several lap segments; on winding single paths a position at the
  inside of a bend sees the most track.

## 3. Per hero

No reliable source. Only weak claims:
- Benjamin: central so buffs reach many towers (S9, LOW; also follows from his mechanic).
- Gwendolin: one spam list says behind an obstacle near an exit (LOW). S6 puts her beside a
  tack shooter, so her fire and the tack's fire overlap.
- Obyn: strong grouped with magic/Druid towers (one forum comment, LOW).
- Sauda: central or elevated (S9, LOW); a forum remark calls her great on early maps with
  a single winding path (S1 search summary, MED).
- Quincy: strong early, no placement advice found.
- General rule repeated across weak lists: place the hero where he reaches the most bloons,
  not hugging the path (fragile heroes like Ben, Adora can die), close to useful synergy
  towers (S9, LOW).
- Striker Jones, Ezili, Adora, Etienne, Brickell, Psi, Corvus: nothing found. See
  `2026-11-01-striker-jones.md` and `2026-11-01-corvus-spells.md` for what exists.

## 4. Early-game logic

- S1 (HIGH, via snippet): the early game is rounds 6-40, with the round 40 MOAB as its
  hardest test. Get the hero by roughly rounds 15-30 at the latest. Use hero abilities
  during the save-up. Place early towers that can grow into strong later options; avoid
  many low-tier towers, favor few strong towers with support.
- CHIMPS removes most farm income (MED), so "economy first" there means a very small, well
  placed early set and saving, not farms. Farm timing in LCC: not found. UNKNOWN.
- One easy-CHIMPS plan (MED): three dart monkeys clustered near the start, then a hero
  and a ninja around round 9 or 10.
- S6 shows long gaps between purchases on a Beginner map, with big cash left over: little is
  needed on easy maps; the failure mode is overbuying, not underbuying. MED.
- Easy/Medium difficulty specifics for CHIMPS: not found.

## 5. How an agent could judge a placement from a screenshot

All LOW (my design, to test), but concrete:
1. Track mask: segment the path color once per map, store a binary mask (path pixels only,
   excluding decor).
2. Range score: for a candidate point, draw the range circle (radius from the placement
   preview, which the game shows) and count mask pixels inside. Higher is better.
3. Opportunity score: count entries, meaning the number of separate connected track runs
   inside the circle; a bend or crossing gives 2 or more.
4. Line of sight: sample the line from the candidate to a few in-range track points and check
   for tree, rock or building pixels on it (matters for Sniper, Intel, Dart-type
   projectiles do not need it).
5. Early vs late: weight pixels by track distance from the entrance (early towers want
   near-entrance, last-line towers want near-exit).
6. Overlap with existing towers: compute the intersection of this circle's track pixels with
   others; some overlap is good (kill zone, buffs), total overlap is wasted unless the
   target is pierce-limited or a buff target.
7. Buff reach: check that Village and Alchemist circles contain the centers of intended
   recipients.
8. Validity: the game's red preview circle means invalid; read it before clicking.
9. Pierce alignment: compare the track direction at the nearest point with the aim; a
   straight run close to the tower is better than a perpendicular crossing for darts.

## 6. Ten reusable principles

1. Count track length and number of separate entries into range, not just proximity.
2. Bends and crossings give repeat chances; straight edges give one.
3. Slow, strong towers want opportunity count; fast towers want coverage length.
4. Put the first attackers where bloons spend longest in range, usually near the entrance.
5. Keep a late backstop that covers the exit for leaks.
6. Cluster the real damage dealers, then put Village or Alchemist so they are all in the buff
   circle, closer is better.
7. Check sight: obstacles block long-range and some global towers; clear them or move.
8. Hero goes where his own radius or buff touches the most useful towers and bloons, not
   hugging the path if fragile.
9. Where selling is impossible, decide placement once; where possible, relocate only right
   after placing.
10. Early rounds on easy maps need little; save cash and place few strong towers rather than
    many weak ones.

## Changes to make

- Verify all LOW items in play (especially elevation and hero position claims) and record
  results in `memory/semantic/`.
- Next research attempt: try a browser (Playwright) on bloonswiki and the r/btd6 zones post,
  since fetch is blocked.

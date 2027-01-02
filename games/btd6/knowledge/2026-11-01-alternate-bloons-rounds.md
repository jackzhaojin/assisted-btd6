# Alternate Bloons Rounds (ABR) on Hard - research note

Date: 2026-11-01. Trust labels: HIGH (wiki text seen via search snippets, consistent across
sources), MED (single secondary source), LOW (inference or training memory, unverified),
GAP (not found). The bloonswiki.com and fandom pages returned 403/402 to direct fetch, so most
wiki claims come from search-result summaries, not full page reads. Re-verify in game.

## How ABR works

- Redesigns the first 140 rounds to be much harder: strong bloon types arrive earlier and more
  rounds carry mods (camo etc). Not a reversed order (that is the separate Reverse mode).
  HIGH. Source: https://www.bloonswiki.com/Alternate_Bloons_Rounds
- Plays on Hard difficulty rules (80 rounds to win, round 3 start, 100 lives). MED, sources
  conflict slightly on wording. https://www.bloonswiki.com/ABR
- Arrival examples: camo first at round 5 (standard: 24); ceramic at round 32 (standard: 38);
  blue from round 3. HIGH. Source: bloonswiki ABR page.
- Round 5 ABR: 12 camo reds at the start, then green and regrow blue shortly after. So camo
  detection is needed in the opening. HIGH.
  https://breezewiki.discard.no/bloons/wiki/Round_5/ABR
- Not uniformly harder: round 76 ABR is several BFBs (slow, no regrow) instead of standard's
  regrow ceramics, so some late rounds are easier. MED. https://bloons.fandom.com/wiki/Round_76
- Round 95 ABR: DDTs start spawning sooner; no camo regrow fortified leads between camo regrow
  purples. MED (snippet only).
- Mid-game "hardest" candidate: a round with 14 fortified lead, 3 fortified MOAB, 6 BFB in 3
  packs (round number not captured). MED, source: Blooncyclopedia strategy page.
- GAP: no full round-by-round list of when ZOMG/BAD/DDT/fortified/regrow first appear in ABR.
  Fetch the per-round pages (Round_N/ABR) from a real browser to fill this in.

## Strategy and towers

- A 4-year-old guide recommends Ninja Monkey 4-0-2 plus Alchemist 4-0-1 as the core, with
  Sniper, Wizard, Dart, Mortar, Ace as gap fillers. LOW-MED (old, possibly outdated patch).
  https://www.touchtapplay.com/how-to-beat-alternate-bloons-rounds-in-btd6/
- Economy-first guide (Monkey Meadow, to round 100): Sauda hero first (leap on early leads),
  Banana Farm 2-3-0 bank, two Villages 0-0-2 (Monkey Commerce discount), early Tack Shooter in
  the first loop, extra farms 2-4-0 for IMF Loans, Sniper 4-0-2 for MOABs, Tack 5-0-2, Village
  5-0-2, late Wizard 2-0-5. MED (single author, version unknown).
  https://bloon.games/how-to-beat-round-100-in-alternate-bloons-rounds-mode-on-monkey-meadow
- Common advice: re-plan placements and upgrades for the early camo and lead rather than
  reusing Standard Hard builds. MED.
- Income early vs late, hardest-round ranking, common mistakes: GAP (no sourced numbers). LOW
  inference: early income is tight, so cheap camo-capable damage before round ~10 matters more
  than farms; scale economy once camo/lead is covered.
- Things likely to fail (LOW, inference from arrival data, unverified): builds with no camo
  detection or no lead-popping before round 5-10; relying on regrow-pop-only damage late.

## Minimal-monkeys angle ("no more than 4 monkeys")

- No BTD6 achievement for "ABR with 4 monkeys or fewer" was found. Related: "Indie"/"Four
  times the fun" (win 25 ABR games, no limit), "So Spiiicey Ninja Kiwi" (ABR Spice Islands,
  land towers only), "2TC" (CHIMPS with 2 towers). HIGH that these exist, per
  https://www.bloonswiki.com/List_of_achievements_in_BTD6 search snippets; GAP on a 4-tower one.
  Treat the 4-monkey goal as a self-set or community challenge, not a game rule.
- Whether a hero counts: GAP. LOW from memory: community challenge rules vary; 2TC-style
  counts exclude the hero in some definitions and include it in others. Decide the house rule
  explicitly (suggest: hero does NOT count as a monkey, farms DO count, since farms are
  towers), and record it in memory/semantic.
- Which 4 are strong enough: GAP for ABR specifically. LOW candidate set from general BTD6
  knowledge: Super Monkey (fully upgraded, camo-capable via Dark Knight/Sun Temple lines),
  Alchemist or Village for buffs/camo, Sniper (elite) for MOAB class and camo, Ace/Banana Farm
  only if economy is needed. Early game with so few towers is the main risk given camo at
  round 5; hero plus an early camo-capable tower is the likely opener. Unverified.

## Open items

Fill the arrival table from per-round ABR pages; test whether 4-tower runs stall on rounds
with fortified lead plus camo regrow (rounds ~60-95); confirm hero-counting convention.

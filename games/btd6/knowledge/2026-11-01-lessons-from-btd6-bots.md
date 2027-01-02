# Lessons from other people's BTD6 bots (2026-11-01)

Study note, not a plan to copy. Our rule stays: no scripted play. These bots are
replay scripts; we use them only to learn what a good player's reasoning has to cover.
Quotes are avoided; everything is paraphrased from READMEs and a few source files.

Trust labels: [README] = read on GitHub 2026-11-01, [SRC] = source file read,
[WIKI] = search snippet only, [GENERAL] = common BTD6 knowledge, not verified here.

## Sources actually read

- linus-jansson/btd6farmer (archived Jan 2025) [README]
- piweiblen/BloonsPlayer [README]
- GraemeIBB/BloonPlayer, incl. placer.py and money_detector.py [README, SRC]
- EliteCreature/BloonBot (Dark Castle easy and Impoppable scripts) [README]
- m00rex/btd6-ahk [README]
- Bloons wiki snippets for Dark Castle and Bloody Puddles [WIKI]
- Not retrievable: Schnurzel700/BTD6bot (404), Dark Castle wiki page (403/402), Paddle
  Thumbz AFK farm video summaries (empty). Py_AutoBloons and other repos were not found by
  search. So questions 2 and 3 are thinner than asked; gaps are marked.

## 1. Maps, heroes, towers the bots favor

- Dark Castle is the clear favorite: two of the four bots hard-target it (BloonBot,
  btd6-ahk default when no event) [README]. Community consensus puts it as the second
  easiest Expert map, with a short track and a ledge that holds small towers [WIKI].
  Reasons: short path, so coverage is cheap; few obstacles; Expert maps pay more XP/cash.
- btd6farmer and BloonsPlayer are generic engines with long lists of maps; the user
  supplies the plan per map. Heroes in the lists: Quincy, Obyn, Churchill, Benjamin,
  Adora, Brickell, and others [README].
- BloonBot uses Obyn plus a Sub and a Ninja on easy; the Impoppable variant adds Dart,
  Banana Farm, Alchemist, Village, Spike Factory, Glue [README]. btd6-ahk upgrades Dart,
  Sniper, Sub, Buccaneer, Wizard, Druid, Spike Factory [README].
- GraemeIBB's best run reached round 104 on Monkey Meadow, mostly Wizards [README].
- Pattern: a hero (free, strong early), one or two long-range or global towers (Sniper,
  Sub, Ace), area clearers (Wizard, Spike Factory, Druid), an economy tower, and a support
  (Village, Alchemist). Few distinct tower types means few UI paths to get wrong.
- Bloody Puddles is called the hardest map, so it is a bad AFK pick [WIKI].
- Why these picks, in plain terms: cheap to place, forgiving geometry, towers whose
  range covers most of the path, nothing that needs micro-management.

## 2. Placement reasoning (principles only)

The bots store raw spots, so the reasoning is mostly implicit. What the choices imply
[GENERAL unless noted]:

- Put damage where the path is long inside range: bends, loops, and straights that
  curve back, so one tower sees the same bloon several times.
- Put towers early on the path for pop-everything-first coverage, and long-range ones
  (Sniper, Ace, Sub) anywhere with sight lines because range is not the limit.
- Water towers (Sub, Buccaneer) need water; on Dark Castle the sub is the answer because
  land is scarce [README: sub used there].
- Small-footprint towers fit on ledges and tight land; large ones need open ground
  [WIKI].
- Support (Village, Alchemist) goes where several damage towers overlap its radius.
- Economy (Banana Farm) goes off the main fight area, away from where bloons leak.
- BloonBot mentions road spikes needing manual placement on multi-track maps after a
  game update, so a path-aware spot (on the road) is a real separate concept [README
  btd6-ahk].
- GraemeIBB fills a numbered list of spots in order; the spot is chosen by a counter, not
  by looking at the map [SRC]. This is exactly the scripted behavior we avoid.

## 3. Upgrade order and threat handling

Published detail is thin; the READMEs say the order lives in user plans, not in the code.
- Both generic bots just wait until cash covers the next action, then fire it
  [README]. Cash gating is the core loop.
- BloonBot relies on Monkey Knowledge for the plan to work: extra starting cash, weaker
  big bloons, bigger banks. Without them the run fails or times out [README]. Lesson: a
  plan is tuned to account state, so an agent must check what it actually has.
- Abilities: BloonBot's Impoppable script binds abilities to keys 4 to 6 [README].
  Nothing documented about timing logic.
- Camo, lead, MOAB, ceramic: not documented by any bot read. [GENERAL] The common human
  reasoning: need camo detection before camo rounds arrive, need sharp or explosive
  damage for lead, need a strong single-target or a MOAB-class answer before the first
  MOAB, and area damage plus support for ceramics. Treat as hypotheses for the agent to
  test, not facts.

## 4. How the bots see the game and recover

- btd6farmer: screen grabs with mss, OCR through pytesseract, OpenCV template matching
  for menus and buttons [README].
- GraemeIBB: reads cash by template matching one image per digit 0-9 in a fixed region,
  threshold 0.8, then sorts left to right [SRC]. It reads cash twice and requires both
  reads to agree before spending [SRC]. Weaknesses found in the source: depends on font
  and scale, fixed region, and an unbounded retry when the region reads blank.
- Verification: GraemeIBB does not check on screen that a tower exists; it just records
  it internally after the click, so a blocked or missed click desyncs its model [SRC].
  This is the biggest design gap to avoid.
- Failure modes reported [README]: Tesseract path hard-coded; fixed 1920x1080 fullscreen
  needed (BloonBot, btd6-ahk); keybinds and settings must match exactly (default
  hotkeys, auto start, drag-and-drop placement); level-up popups are the top reason
  btd6-ahk gets stuck; a game update (v37) broke multi-track path order; no recovery
  beyond restart/auto-restart flags.
- Safety: mouse-to-corner fail-safe is used by BloonsPlayer [README]. btd6-ahk warns
  that botting can get an account flagged, even in private games [README] - matches our
  non-negotiable 4.

## 5. Lessons for semantic memory and the Mac Retina window

Candidate lessons (phrase as hypotheses; confirm or contradict in play):
- An easy, short-track Expert map is a good learning map; compare coverage per cost.
- Count how much path each tower sees, not just where it is pretty.
- Check Monkey Knowledge and hero before trusting any remembered plan.
- Level-up and reward popups block input; look for them before every action.
- After every placement or upgrade, confirm by cash change and the tower panel, never
  assume success.
- If cash did not drop by the expected cost, the action failed; retry once, then rethink.

Watching ideas for Retina (we already have game-state-capture.md; these add to it):
- Use relative coordinates against the window rect and convert with the backing scale
  factor, since Retina doubles pixel counts; bots that skip this break on resolution.
- Prefer reading cash and round by local OCR with a double-read agreement rule (borrowed
  idea), bounded retries, and a fallback to the model looking at a crop.
- Detect popups with a cheap "known screen" check (a few anchor crops) before acting.
- Keep an internal tower list, but reconcile it against the screen each round.

## Reusable principles

1. Never assume an action worked; verify by cash delta or UI state.
2. Read numbers twice and require agreement before spending.
3. Bound every retry; a blank read must fall back, not loop.
4. Gate purchases on affordability, then on need.
5. Resolve coordinates relative to the window and its scale factor.
6. Check account state (knowledge, hero, unlocks) before relying on a remembered plan.
7. Expect interrupting popups; recognise them before acting.
8. Pick maps and towers that keep the decision space small while learning.
9. Value a placement by path covered, not by location alone.
10. Reconcile the internal model with the screen regularly.
11. Keep a hard human stop and stay in private/solo play.
12. Treat any tower-order advice (camo, lead, MOAB) as a hypothesis to test.

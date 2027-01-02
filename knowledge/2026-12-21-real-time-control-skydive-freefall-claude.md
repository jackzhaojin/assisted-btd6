# Real-time control: OpenAI Skydive, Freefall, and what Claude can do on a plan

2026-12-21. Research after Jack watched ChatGPT's Skydive win Tree Stump Easy on 2026-12-15
([episode](../games/btd6/memory/episodic/2026-12-15-tree-stump-easy-skydive/summary.md)). Question: can a Claude
plan play at that pace? Nothing was installed; the games came the next day.

## Short answer

- Skydive's core (live video into the model) is an OpenAI service with no announced API. No wrapper gives Claude that.
- The open source clones get close with four tricks that work with any model, listed below.
- Claude on the Max plan answered a BTD6 picture with a first command in about 1 to 2 s when one session
  stayed open (about 1.6 s with the tower knowledge loaded), against about 3 to 4 s when a new process started for every look.
- Recommended: keep our engine as hands and safety gate, and feed it from one open Claude session.
  Do not hand the mouse to a clone: its raw clicks would skip the gate. **Built on 2026-12-22; it won its first two games** (see below).

## OpenAI Skydive

- Announced 2026-12-14 in the ChatGPT desktop app for Mac, Windows added 2026-12-18 [1].
- The old loop was picture, act, picture. Skydive sends a live video feed of the desktop, so the model keeps
  seeing while its actions run, and voice goes in as audio tokens [1].
- OpenAI's numbers: response time 17x faster on Default and 26x on Fastest than ChatGPT's earlier computer use;
  OSWorld 2.1 tasks about 2 minutes instead of 11 at "similar" accuracy [1]. No milliseconds, frame rate,
  sample size or accuracy figure is published. No independent test was found.
- It runs on GPT-6.1 Terra according to a summary of the system card appendix [2]; the announcement does not name the model.
- If the whole allowance went to Skydive: Pro 100 5 h a week, Pro 200 10 h, Pro 500 25 h (2.7 h on Fastest),
  Business Premium 5 h [1]. A forum post quotes a trial of up to 1 h a week for Plus and Business Standard until January 2 [3].
- OpenAI says nothing about games on either page.

## Open source versions

| Project | Claude plan? | Notes |
|---|---|---|
| walidboulanouar/freefall (MIT, v0.3.0) [4] | Not as its own brain: that takes an API key, OpenRouter, or a ChatGPT plan through the Codex CLI. Claude Code can drive it over MCP (`claude mcp add freefall -- freefall mcp`) | Most popular (38,817 stars on 2026-12-21). A request that would cover Claude Code is open: issue 829. Issue 2294 reports 0 of 5 simple tasks finished with Haiku 5.5 in Background mode |
| Anil-matcha/open-skydive (MIT) [5] | Yes, `claudecode:` runs the signed-in Claude Code | Built from Freefall: 91 of its 98 source files share a path, and its license credits Freefall. Starts a new `claude -p` for every turn |
| Mars-CRM-Agent/OpenSkydive (MIT) [6] | As an MCP server for Claude Code | One `act` call carries a whole plan |

What makes them quick, all usable with any model:

1. Send a picture only when the screen changed.
2. The model writes one command per line and each line runs while the next is still being written.
3. A small fast model answers yes/no questions (done? risky?) and the big model only plans.
4. Simple commands skip the model.

They work from pictures plus the accessibility tree. BTD6 is a Unity game whose canvas has no accessibility elements
([failure analysis](2026-11-03-control-failure-analysis.md)), so a clone would fall back to coordinates guessed by the
model. `near` exists because that was our weak point.
All of these apps are about a week old. Freefall and open-skydive are not signed by Apple, and all need
Screen Recording and Accessibility.

## Claude on a plan

- Anthropic's support page says the Agent SDK and `claude -p` signed in with a plan draw from the plan's limits [7].
  Its legal page does not let third-party developers offer Claude login or route plan credentials for users [8].
  Neither page speaks to an app that starts your own Claude Code, so open-skydive's position is unclear.
  Our own code on `src/assisted_btd6/agent/sdk.py` is the plainer case.
- Fast mode does not help: it bills usage credits even with plan usage left and does not cover Opus 5.6 yet [9].
- Claude Code's built-in computer use is described as "the broadest and slowest" option and does not run with `-p` [10].
- Nothing was found from Anthropic that streams video into Claude.

### Measured on this Mac, Max login

Saved Bloody Puddles frames at 1152x720 plus one line of state; the reply is one to three engine commands.
Seconds until the first complete command line, median (min-max):

| Setup | Haiku 5.5 | Sonnet 5.6 | Opus 5.6 |
|---|---|---|---|
| New process per look, picture, low effort (n=5) | 3.93 (2.50-4.89) | 3.06 (2.72-3.56) | 3.24 (1.03-3.97) |
| One open session, picture, low effort (n=5) | 1.99 (1.33-2.87) | 2.27 (1.73-3.81) | 2.32 (0.83-2.40) |
| One open session, text state only, low effort (n=5) | 1.08 (0.97-1.75) | 1.12 (0.81-2.09) | 1.53 (1.21-1.93) |
| One open session, picture, thinking off requested (n=10) | 1.80 (0.73-3.60) | not run | 0.95 (0.78-3.97), see below |

- Opus 5.6 at medium effort, picture, open session: 0.97 (0.83-3.68), n=5.
- The rows above used a three-sentence prompt. With `towers-core.md` loaded, as rule 7 requires, low effort, picture, open
  session, n=8: Opus 5.6 1.57 (0.90-6.33), Sonnet 5.6 2.56 (1.50-4.17). This is the closest to real play.
- Opus 5.6 and Sonnet 5.6 cannot turn thinking off [11]. The Opus run above still answered, so Claude Code must not have
  passed the setting on. Treat that cell as an ordinary run. Effort is the control.
- Small samples: read this table as "about 1 to 3 s, sometimes 4 to 6". The next section is the fair comparison.

### Sonnet 5.6 or Opus 5.6 (2026-12-21, late evening)

Both models at the same time, low effort, `towers-core.md` loaded, 12 different saved frames at 1440x900 (Bloody Puddles, Infernal,
Sanctuary), two open sessions each. Run through the Claude Agent SDK on the Max login, no API key.

| | Opus 5.6 | Sonnet 5.6 |
|---|---|---|
| First command, median of 24 | 1.02 s | 2.01 s |
| 90th percentile / slowest | 1.33 / 1.93 s | 2.51 / 3.09 s |
| Tokens written per reply, median | 19 | 160 |
| Same, with Anthropic's "Use zero thinking" line [12] | 0.90 s, slowest 1.14 | 1.35 s, slowest 2.25 |
| Replies in the right format and within cash (of 48) | 48 | 46 (two overspent) |
| Placed towers found on two boards, three tries each | 33 of 33, median 12 px off | 33 of 33, median 8 px off |

- Anthropic rates Sonnet "Fast" and Opus "Moderate" [11]. Here Opus is quicker because at low effort it mostly answers straight
  away, while Sonnet thinks first. Anthropic's own note says latency depends on thinking effort.
- On four frames checked by eye, two Sonnet picks were clearly illegal (on the jeep, over lava) and no Opus pick was. Whether the
  buys were good strategy was not judged.
- Sonnet costs half as much per token ($2/$10 against $4/$20 per million). How fast each uses up the Max plan was not measured.
- Pick: Opus 5.6 at low effort for live play. Keep the model a setting and retest, since both came out that day.
- The API reported the requested model as the one that answered (checked for all three), although the CLI logged "unrecognized_model".
- Haiku sometimes wrote the placeholder word TOWER instead of a tower. Whether any reply was a good move was not judged.
- Each picture turn adds about 1,300 tokens to the session, so a long game needs a fresh session every few rounds.
  The share of the plan's limits this uses was not measured.

### Found on the way: about 103,000 extra tokens per turn

A session with the same options as `sdk.py` (`setting_sources=[]`, no MCP servers) carried 797 tokens on turn 1 and
about 103,000 to 106,000 from turn 2, mostly cached. With `extra_args={"strict-mcp-config": None, ...}` it stayed under
2,500. Cause: the account's claude.ai connectors attach after the first turn. The session went from 0 tools on turn 1 to 108 on
turn 2, including Gmail, Slack, Google Drive and Calendar; locked down it stayed at 0. `sdk.py` runs with `dontAsk` and an
allow list, which should refuse those tools, but the player still sees them (refusal not tested). Tested with the installed
CLI 2.1.353 and not yet with a real `btd6 play` run. `sdk.py` is unchanged.

## What a Claude version would look like

1. Look: the engine already captures in about 20 ms and reads cash, lives and round locally. Send text every time and a picture only on change.
2. Think: one open Opus 5.6 session with a short prompt, started fresh every few rounds.
3. Act: run each command line as it streams, through the engine's gate and checks.
4. Deeper thinking stays between rounds.

Limits: a 1 to 3 s reaction at x3 is 3 to 9 s of game time. That suits buying, upgrading and abilities, not frame-exact timing.
`near` can take 10 s on a hard spot, so after this change the probing would be the slowest step, not Claude.

The Skydive evidence is one Easy game on a beginner map with gaps between checks. The engine had already won the same map
on Easy ([2026-11-03](../games/btd6/memory/episodic/2026-11-03-4130-tree-stump-easy-engine-fullscreen/summary.md)), so what Skydive showed is pace and
simplicity, not stronger play.

## Update 2026-12-22: the live player design, checked

Visual explainer for Jack (private): https://claude.ai/artifact/4wxJJgHtZFG9f8WrKuAuan. Written before the build; results are in the next section.

**What the November engine player did** (Claude Code session on Opus 5.5, six games on 2026-11-08, from the session log): 10.0 to
13.5 minutes a game, 21 to 81 steps, median gap of about 5 s between steps. In the two quickest games a step averaged 24 s, because
rounds ran inside it, and 8.5 of 10 minutes was the game itself. So the gain to expect is acting mid-round, not shorter games.

**New measurements, Opus 5.6, low effort, `towers-core.md` loaded, plan login, saved frames:**
- One open session on its own, 36 looks: 0.79, 0.73 and 0.76 s median to the first command for each third, slowest 1.07 s. It did not slow
  down as the session grew to 75,000 tokens. The 13 frames repeated.
- 160 looks, a game's worth, in 8 sessions of 20 with other tests running (about ten sessions at once): 1.55 s median, 2.12 s 90th percentile, 5.90 s slowest.
- Those 160 looks cost $3.30 at list prices (294,476 new, 4,380,694 cached and 3,165 written tokens, 1 hour cache writes). The weekly
  plan meter read 34% before and after. It moves in whole percents, so this is a coarse check.
- Plain command lines beat tool calls: about 1 s to the first order against 2.0 and 2.6 s in two runs of 8, whole turn 5 to 6 s.
- `interrupt()` works mid-answer: three tests stopped at once (`error_during_execution`) and began the next answer in 0.64 to 0.86 s.

**Design that follows:** one open Opus 5.6 session; text state on every look, a picture on change; one to three command lines per
reply, run through the engine's gate as they stream; interrupt for urgent events; deeper thinking between rounds in the same session.
Tower snapping is a separate module in the engine and works with any player.

**Supporting research:**
- Anthropic's Project EVE [13]: a scaffold handled actions too fast for the model, the model kept planning. Teams on a scaffold written by
  Fable 5 never lost a ship in the tutorial, and scaffolds were reliable only in situations seen while they were built. No latency figures.
- RealtimeBench [14]: on a live clock a 0.52 s model averaged 13.51 points and an 18.97 s model 1.51; with games paused the
  slower one won in five of six game types.
- No source showed live video going into Claude. Gemini Live takes at most 1 frame a second [15].
- The app shows the plan as Ultra. Ultra includes $200 of API credits a month if claimed [16], usable only with an API key, which project
  rule 5 rules out. Those credits would open the API's computer toolset (several actions per reply) and message threads.
- One blog quotes 0.18 and 0.28 s per response for Skydive, third-party and unconfirmed [17].

**Open at the time:** whether fast orders are good orders, behaviour in a live game, and how much the engine may repeat on its own. Limit kept:
safety checks and repeating an order Claude already gave, never choosing what to build (rule 1).

## Built and played, 2026-12-22

`src/assisted_btd6/live/`, started with `btd6 live --map NAME --difficulty LEVEL` once the map is on screen.

- `mind.py` keeps one Claude conversation open in its own thread and hands over each line as soon as it is written. `player.py` keeps
  looking meanwhile, carries lines out one by one through the engine's gate, and cuts a slow answer off when lives are lost.
- `orders.py` is the language: place, peek, up, sell, ability, auto, start, speed, wake cash, plan, wait. A line that is not an order is
  never carried out; it is reported back.
- `board.py` is the engine's own list of towers with exact places and tiers, sent as text with every look, so Claude never has to
  guess a tower's place from a picture. This is the "good frame of the state of the game" Jack asked for.
- The conversation is replaced by a fresh one between rounds once it passes 150,000 tokens, with the plan, leaks and tower list handed
  over. It happened once in the first game (after 5 minutes) and play carried on without a visible change.
- `btd6 tell "..."` passes a person's words to the running player with its next look. `--resume` picks a stopped game up in the same episode.
- What it does unasked: safety, repeating abilities Claude put on auto, and starting a round after four questions without an answer (never
  needed so far). A test plays a whole game to check that it adds no build of its own (rule 1).

| | Tree Stump, Easy | Middle of the Road, Medium |
|---|---|---|
| Result | Won, 200 of 200 lives, round 40 | Won, nothing leaked, 172 lives (Druids add some), round 60 |
| Playing time | 7.9 min | 11.6 min, plus a pause after round 17 to add coaching |
| Looks at the game | 101 | 165 |
| First order after a look: median, 90th percentile, slowest | 0.77, 1.09, 2.15 s | 0.65, 1.03, 2.27 s |
| Orders carried out, failed | 98, 6 (three were the Ninja fault) | 141, 2 |
| Towers placed: touching two things, one, none | 0, 9, 1 | 7, 4, 2 |
| Time to place a tower | 3.7 to 7.2 s | 2.3 to 7.0 s |
| Tokens at list prices (covered by the plan) | $3.23 | $5.48 |
| Powers, Instas, Continues used | none | none |

The November engine player took 10.0 to 13.5 minutes for 40-round Easy games. Two games on two beginner maps are a good start, not proof:
harder maps, leaks under pressure and co-op are untested, and no slow answer has had to be cut off in a real game yet.

**What broke, and the fix:**
- The Ninja was refused three times on open ground: its red suit read as the game's red outline. Each tower's own colours are now taken off
  first (Ninja, Ice, Spike Factory, Boomerang), measured on 16 towers. Claude noticed by itself ("may be broken") and bought a Sniper.
- The second win came while Claude was still answering, and asking for its review crashed the program after the game. The result is now
  saved first, and the review waits for the old answer to end.
- A level-up card covered the first victory screen, so the player reported "stuck". It now clicks such cards away.
- Towers landed snug against one thing, not two, until the instructions gave the distances at which two towers touch.
- About one answer in thirty has a chatty line. It costs nothing: it is not an order, so nothing happens.

**Jack's pointer.** Skydive shows its own pointer. Bloons ignored mouse moves sent only to its process (four variants), and an
earlier test found it ignores background clicks from the computer-use tool too. So the engine moves the real pointer and stands
back whenever a person touches the mouse or keyboard. Two always-on-top layers had to go before any click was allowed: Magnet's and Skydive's.

## Sources

Read 2026-12-21. Web pages were read through a fetch agent; repositories through the GitHub API.

1. https://openai.com/index/meet-skydive/
2. https://deploymentsafety.openai.com/gpt-6-1-terra/skydive (the Skydive part reached us as a summary, not full text)
3. https://community.openai.com/t/meet-skydive-use-your-computer-at-the-speed-of-thought/1431315
4. https://github.com/walidboulanouar/freefall (README, BENCHMARKS.md, issues 829 and 2294)
5. https://github.com/Anil-matcha/open-skydive (README, LICENSE, `src/openskydive/providers/claude_code.py`)
6. https://github.com/Mars-CRM-Agent/OpenSkydive
7. https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan
8. https://code.claude.com/docs/en/legal-and-compliance
9. https://code.claude.com/docs/en/fast-mode
10. https://code.claude.com/docs/en/computer-use
11. https://platform.claude.com/docs/en/models/overview
12. Anthropic's Sonnet 5.6 migration guidance, read from the `claude-api` skill bundled with Claude Code
13. https://www.anthropic.com/research/project-eve-claude-plays-mmorpgs (read 2026-12-22, as are the rest)
14. https://arxiv.org/abs/2610.20665
15. https://aistudio.google.com/docs/live-api/capabilities
16. https://support.claude.com/en/articles/17154008
17. https://tokenstrom.com/posts/skydive-for-free-the-open-source-clones-compared-and-where-local-hits/

## Six Expert maps in a row, 2026-12-25

Jack asked for up to six Expert maps on Easy Standard for the collection event. All six were won on the first try with 200 of 200 lives. The
life counter never fell. That is not the same as nothing getting through: the account has a shield of 25 bonus lives that takes the first leaks and fills
up again, five a round. Read off every saved picture: Ravine lost 10 of it in round 5 and 2 in round 7, Ravine again 1 in round 5, Sanctuary 3 in round 6; the other three nothing.
(Corrected the same day: the first count, with a weaker reader, had Sanctuary at round 7 and missed the two small Ravine leaks.)

| | Infernal | Bloody Puddles | Ravine | Sanctuary | Dark Castle | Ravine again |
|---|---|---|---|---|---|---|
| Best before | 200 | 200 | never played | 193, on the third try | 200 | (the win before) |
| Lowest lives in earlier wins | 66 | 115 | - | 64 | 134 | 200 |
| Playing time, min | 9.7 | 8.2 | 8.3 | 7.9 | 7.9 | 7.7 |
| First order after a look, median / 90th pct / slowest, s | 1.05 / 2.14 / 6.68 | 0.89 / 1.94 / 4.33 | 0.85 / 1.28 / 3.11 | 1.09 / 2.29 / 5.34 | 0.93 / 1.56 / 3.32 | 0.89 / 1.32 / 2.38 |
| Orders carried out, failed | 113, 5 | 100, 1 | 101, 2 | 84, 2 | 103, 2 | 118, 1 |
| Towers touching two / one / none | 4 / 10 / 0 | 3 / 6 / 2 | 3 / 8 / 0 | 3 / 4 / 0 | 5 / 2 / 2 | 6 / 5 / 0 |
| Tokens at list prices (covered by the plan) | $3.71 | $3.75 | $3.61 | $2.86 | $3.43 | $3.23 |

Infernal was interrupted after round 1 and Sanctuary at rounds 4 and 5 to fix the engine; the playing time leaves those pauses out. Sanctuary's round 5 was
started by a measuring script, not by the player; nothing was bought in it.

What changed since the first two games:
- **It reads its own wins.** Before, the November wins were invisible to it ("No finished games on this map yet"). Now every win is written to `memory/procedural/builds/`
  and read back. On the second Ravine it opened on the same spots within a second, and had its third Druid of the Jungle at round 22 instead of 35, which was its own advice.
- **Map notes with pixels off our own picture.** Ravine had none; a helper read guides and videos for 20 minutes, the spots were corrected on the real map, and it won first try.
- **Arrows.** Between rounds the maps show where the next round enters. The player read the pattern by itself (Infernal every other round, Bloody Puddles a cycle of four).
- **Sanctuary's pillars** step once per round on a fixed walk (`live/ride.py`). The November note said they drift; a player that believes that clicks the empty floor.
- **Real prices.** The account's Monkey Knowledge takes $1,000 off Maim MOAB and $100 off Heart of Oak; the price list did not know, and the player dropped a good plan because of it.
- **Waits that end on time** (`engine/pause.py`): with the game in full screen macOS naps the hidden Claude app and everything it started, and placements took 20 s instead of 5.

### Five more the same afternoon

Jack asked for five more to make sure it was not luck. All five won on the first try, 200 of 200 lives; eleven in a row that day.

| | #Ouch | Quad | Bloody Puddles | Dark Dungeons | #Ouch again |
|---|---|---|---|---|---|
| Best before | 200 | never played by the agent | 200 | 126 | (the win before) |
| Bonus lives lost | 0 | 0 | 0 | 15 in round 4 | 0 |
| Playing time, min | 7.6 | 8.1 | 7.8 | 8.3 | 7.3 |
| First order after a look, median / 90th pct / slowest, s | 0.88 / 1.42 / 4.09 | 1.00 / 1.76 / 3.55 | 0.83 / 1.12 / 1.90 | 0.99 / 1.85 / 4.18 | 0.81 / 1.16 / 2.65 |
| Orders carried out, failed | 85, 0 | 94, 1 | 99, 0 | 99, 2 | 85, 0 |
| Tokens at list prices (covered by the plan) | $3.09 | $3.41 | $3.40 | $3.34 | $3.14 |

- **It adapts to the map.** Quad needs a tower at every corner in round 1, so it skipped Benjamin and won without a hero. On Dark Dungeons, where walls split the lanes, it built one camo Dart and one Druid per lane.
- **Memory can carry a mistake forward.** On Bloody Puddles it copied the Sub behind the truck from its own saved build, although the map notes warned about it. It was told in round 3 and put no more money there.
  Since then corrections are written into the build file itself, and the prompt says that notes overrule a build. Not tested in a game yet.
- **The player now sees the bonus shield.** Its first reader reported the Dark Dungeons leak a round late; the one that replaced it that afternoon read 949 of 950 saved pictures, and has not played a game yet.

### And five more: does it learn from its own games?

Same day, same rules, all won on the first try with 200 of 200 lives; sixteen in a row.

| | Workshop | Bloody Puddles | Sanctuary | Infernal | Dark Dungeons |
|---|---|---|---|---|---|
| Bonus lives lost (earlier that day) | 0 (not played) | 2 in round 7 (0) | 0 (3) | 0 seen (0) | 0 (15) |
| Playing time, min | 7.5 | 7.7 | 7.7 | 8.2 | 7.9 |
| First order after a look, median / 90th pct / slowest, s | 0.90 / 1.29 / 3.16 | 0.85 / 1.21 / 3.06 | 0.98 / 1.36 / 3.32 | 1.03 / 1.36 / 1.86 | 1.04 / 1.42 / 2.72 |
| Orders carried out, failed | 88, 2 | 94, 0 | 86, 1 | 111, 4 | 97, 1 |
| Tokens at list prices (covered by the plan) | $3.15 | $3.42 | $3.16 | $3.50 | $3.44 |

- **Dark Dungeons is close to a controlled test.** Up to round 5 both games bought the same things in the same order, except that the second put the first Druid on the middle lane instead of the left. Round 4 then cost 0 bonus
  lives instead of 15. The build file carried "Taken by the bonus shield: R4 15"; whether that line made it swap was not asked.
- **A correction in the build file was obeyed.** On Bloody Puddles it left out the blocked Sub without being told. That also cost it something small: two bloons in round 7.
- Jack's tip on Workshop (a Spike Factory by the exit) went into its plan within one look, by name.
- The first shield reader of the afternoon read nothing on Workshop, whose blue barrels lie behind the number; fixed after that game.
- A live player overwrote a lesson that had been corrected while it played; the lesson file is now read again before every change.

### Regression: five more after the refactoring

After version 0.1 the player got roles, new orders and about a third of the lessons it had before (255 live ones cut to 75). Jack asked for five solo games to see whether that
broke anything. All five won on the first try with 200 of 200 lives; twenty-one in a row that day.

| | Tricky Tracks | #Ouch | Dark Dungeons | Infernal | Glacial Trail |
|---|---|---|---|---|---|
| Bonus lives lost | 0 | 0 | 0 | 0 seen | 0 |
| Playing time, min (same map before the change) | 8.0 | 7.6 (7.3) | 7.9 (7.9) | 8.2 (8.2) | 10.7 |
| First order after a look, median / 90th pct / slowest, s | 1.12 / 1.54 / 2.21 | 0.95 / 1.23 / 2.08 | 0.95 / 1.33 / 3.03 | 0.91 / 1.26 / 2.14 | 1.28 / 2.14 / 2.95 |
| Median before the change, s | - | 0.81 | 1.04 | 1.03 | - |
| Orders carried out, failed (failed before) | 92, 1 | 90, 1 (0) | 96, 1 (1) | 104, 0 (4) | 132, 30 |
| Tokens at list prices (covered by the plan) | $3.09 | $3.10 | $3.37 | $3.49 | $3.43 |

- **No regression seen.** On #Ouch the cash after the round was the same to the dollar as in the game before the change in 23 of 40 rounds, among them rounds 1 to 11 and 18 to 26. It is one game per map, with a saved build to
  read on three of the five, so it shows that nothing broke, not that the shorter memory plays better.
- **The new review judges what it was given.** Over the five games it marked lessons as held 36 times, never as wrong, and added three new ones, all on the new map. That it never says "wrong" is worth watching.
- **Glacial Trail was never played before**, and went by research alone. Towers there freeze for two rounds in ten. The guides' rule was right; our list of sleepers was one round early for every tower placed after round 1 had begun,
  because the board noted the round that was over, not the next one. The player saw the ice on the pictures, distrusted the list and said so in its review. Fixed the same day; the fix has tests but no game yet.
- 27 of the 30 failed orders there were spots the game refused (16 placements, 11 peeks): little of the snow can be built on. In round 14 the player suspected a misreading, tried the ice floes in the canal instead and put its second Druid there.
- The bonus shield could not be read on 67 of that game's 84 pictures while it played, because the snow is nearly as blue as the number. A stricter test for blue reads 73 of them and changes nothing on the other maps; seen by eye, the shield was full in all 84.

Not shown yet: a game in which it has to recover from large leaks, Medium or harder on an Expert map, the other Expert maps with this player, co-op. Twenty-one wins on Easy say little about those.

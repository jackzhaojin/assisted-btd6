# Other AI game players on GitHub, and what to borrow (2026-12-25)

Question: which open source projects let an AI play video games, and what do they do that our live player should copy?
OpenAI Skydive and the Freefall family are in [the real-time note](2026-12-21-real-time-control-skydive-freefall-claude.md);
how others read the screen is in [the capture note](../games/btd6/knowledge/2026-11-01-game-state-capture.md); one agent or several, partners for people, and BTD6
bots are covered in depth in [the co-op note](2026-12-25-agents-skills-coop-research.md) of the same day. None of that is repeated here.

Trust marks: **[S]** read in the source (README, doc or code, fetched raw). **[P]** from the paper, read through a tool that
summarizes pages, some of them cut off near the end. **[R]** only reported by someone. **[O]** our own code or logs, checked today.
Ideas only: nothing was cloned, run or copied.

## Short answer

- **The famous ones are mostly asleep.** Voyager, Cradle, GamingAgent, Orak and the Claude Plays Pokemon starter have had no push for
  over a year. The activity in the second half of 2026 is in trained models that press keys (Gamer, GameScaling), real-time
  benchmarks (GameDojo, skydive-game-bench) and mods or MCP servers that hand the game state to a chat model.
- **One other project lets Claude play BTD6, by a different road.** [btd6-mcp](https://github.com/corwinfontaine-creator/btd6-mcp) (created 2026-12-19, 0 stars) reads and
  commands the game through a mod with 32 tools, on Steam for Windows [S]; no results found. No project found plays Bloons live from the screen with a language
  model, as we do. The other Bloons repos seen are scripts and small learning experiments. The nearest benchmark game is Plants vs Zombies, in GameVerse.
- **Our weak spot is not speed, it is what happens to lessons.** The live player has written 72 lessons and never judged one [O].
  AgenticSTS, COS-PLAY and Continual Harness each have a step for exactly that.
- **Agents or skills?** The evidence favours one player with short skills loaded when they apply, and a second agent only after the game.

## The twelve most relevant

Stars, last push and license read with `gh api` on 2026-12-25. "none" = no license file; "custom" = GitHub could not name it.

| Project | Stars | Last push | License | Plays |
|---|---|---|---|---|
| [MineDojo/Voyager](https://github.com/MineDojo/Voyager) | 7,397 | 2024-04-03 | MIT | Minecraft |
| [mindcraft-bots/mindcraft](https://github.com/mindcraft-bots/mindcraft) | 6,153 | 2026-12-14 | MIT | Minecraft, beside people |
| [BAAI-Agents/Cradle](https://github.com/BAAI-Agents/Cradle) | 2,619 | 2024-11-07 | MIT | Red Dead 2, Stardew, Cities: Skylines, Dealer's Life 2 |
| [RainBowLuoCS/Gamer](https://github.com/RainBowLuoCS/Gamer) | 1,693 | 2026-11-16 | Apache-2.0 | many 2D and 3D games |
| [lmgame-org/GamingAgent](https://github.com/lmgame-org/GamingAgent) | 1,016 | 2025-11-16 | MIT | Sokoban, Tetris, 2048, Candy Crush and others |
| [sethkarten/continual-harness](https://github.com/sethkarten/continual-harness) | 357 | 2026-11-23 | MIT | Pokemon Red, Emerald |
| [balrog-ai/BALROG](https://github.com/balrog-ai/BALROG) | 280 | 2026-04-09 | MIT | reinforcement learning games |
| [lmwilki/civ6-mcp](https://github.com/lmwilki/civ6-mcp) | 270 | 2026-12-05 | MIT | Civilization VI |
| [davidhershey/ClaudePlaysPokemonStarter](https://github.com/davidhershey/ClaudePlaysPokemonStarter) | 212 | 2025-04-03 | none | Pokemon Red |
| [krafton-ai/Orak](https://github.com/krafton-ai/Orak) | 176 | 2025-06-17 | MIT | 12 commercial games |
| [AlayaLab/AgenticSTS](https://github.com/AlayaLab/AgenticSTS) | 114 | 2026-07-03 | custom (agent Apache-2.0, mod AGPL-3.0) | Slay the Spire 2 |
| [THUSI-Lab/GameDojo](https://github.com/THUSI-Lab/GameDojo) | 31 | 2026-12-18 | custom, non-commercial | 120 boss fights in 20 games |

How each one works. "Not found" means it was not in what was read, not that it does not exist.

- **Voyager** [S]. Sees game state through an API, acts by writing code. Memory: a library of code skills. Four roles in separate files
  (curriculum, action, critic, skill). Judged by items found, distance and tech milestones. Speed: not found.
- **Mindcraft** [S]. Game state through Mineflayer, optional vision model. Acts by commands, optionally by code. A list of reflexes in `modes.js`
  runs every tick without the model, in priority order, each with an on/off switch and a list of what it may interrupt. Several bots possible.
  Its cooperation benchmark was taken out of the main version. Model speed and long-term memory: not found.
- **Cradle** [S]. Screenshots in, keyboard and mouse out, like us. One pipeline of gather, reflect, infer task, plan. After every action it asks whether
  the action worked and why not. Short-term and vector memory. Speed and judging: not found in the README.
- **Gamer** [S]. A trained model: screen in, keys and mouse out, about 200 ms per decision; it reasons only at key moments and writes memory
  summaries. 65 ms per request on NVIDIA H200 hardware. One model. Judged on game tasks.
- **GamingAgent** [S]. Runs the same model with and without its helper modules, so the helpers can be measured. Also plays live on a PC. Speed: not found.
- **Continual Harness** [S]. Frames plus a text map in, buttons out. Every N steps (50 in its example) a second role reads the recent moves and edits the prompt,
  sub-agents, skills and memory. Judged by milestones against cost. Speed: not found. It also holds the harness behind Gemini Plays Pokemon.
- **BALROG** [S]. Text or images in, one action per step. History length is a setting. One agent. Judged by a public leaderboard. Not real time.
- **civ6-mcp** [S]. No pictures: 76 tools read and command the game. Turn based. Memory is a diary with five required fields per turn.
  The end of each turn pushes warnings the agent did not ask for. One agent. Judged by game results and written post-mortems.
- **Claude Plays Pokemon starter** [S]. Screenshot plus emulator memory in; button presses and an optional walk-to tool out. After 60 messages the
  history is replaced by a summary. One agent. Speed and judging: not found. The real stream's harness is not public. A LessWrong post dated 2026-05-16 says Opus 4.7
  finished the game that month [R].
- **Orak** [S]. Text, image or both, through MCP. Swappable strategies. Judged by a score per game and a leaderboard. Speed: not found.
- **AgenticSTS** [S]. State and actions through a game mod. Every decision gets a fresh, bounded prompt built from five layers: rules, state format, game facts,
  past runs, skills with triggers. Four model sizes by difficulty of the decision. Turn based, about 2.3 minutes per floor. Judged by win rate with each layer switched on or off.
- **GameDojo** [S, numbers P]. Tests the same fight with the game paused and in real time, by raw input and by named actions. Judged by win rate and by
  share of boss health removed.

Also looked at (stars, last push): [PokemonRedExperiments](https://github.com/PWhiddy/PokemonRedExperiments) 7,952, 2026-12-02 (reinforcement learning, no language model);
[airi](https://github.com/moeru-ai/airi) 52,594, 2026-12-25 (a companion character; by far the most stars, README not read);
[NitroGen](https://github.com/MineDojo/NitroGen) 2,281, 2026-01-25 (trained model); [GameScaling](https://github.com/THUSI-Lab/GameScaling) 658, 2026-12-18 (trained model); [factorio-learning-environment](https://github.com/JackHopkins/factorio-learning-environment) 1,240, 2026-09-18;
[pokemon-agent](https://github.com/NousResearch/pokemon-agent) 202, 2026-06-02; [Codex-Minecraft-Gameplay](https://github.com/wz1119/Codex-Minecraft-Gameplay) 183, 2026-09-07 (pixels and mouse, no model inside);
[gpt-play-pokemon-firered](https://github.com/Clad3815/gpt-play-pokemon-firered) 87, 2026-02-15; [jevfire](https://github.com/kikoncuo/jevfire) 78, 2026-12-19; [GameVerse](https://github.com/THUSI-Lab/GameVerse) 54, 2026-10-07;
[skydive-game-bench](https://github.com/waple0820/skydive-game-bench) 40, 2026-12-24; [gemini-plays-pokemon-public](https://github.com/waylaidwanderer/gemini-plays-pokemon-public) 38, 2026-12-25 (notes committed turn by turn);
[COS-PLAY](https://github.com/wuxiyang1996/COS-PLAY) 31, 2026-07-11; [SpireMate](https://github.com/SupaNeko/SpireMate) 2, 2026-12-24 (co-op partner run by small trained models, not a language model).

## What the evidence says

- **Real time breaks chat models that wait their turn.** In GameDojo every frontier model tested won 0% in real time and made less progress than random input;
  Opus 5.5 went from about 229 decisions per fight to about 5 [P]. Those are reflex fights with two frames of history, not tower defence. It supports what we already do:
  orders streamed as they are written, aim and clicks left to the engine.
- **Faster is not better by itself.** jevfire's racing demo made 56% more decisions a second with a new scheduler and got worse results [S].
- **Short triggered skills are the most promising memory, not yet proven.** AgenticSTS won 3 of 10 bare, 4 of 10 with better prompts, 6 of 10 with skills, and still
  6 of 10 when past runs were added. Its authors say this is not statistically significant [S].
- **Agents write more than they use.** In Continual Harness most self-written skills were never called, and memory was rarely read back [P].
- **Letting the agent edit its own prompt mostly fails.** AgenticSTS removed that feature after 33 of 33 proposed edits failed their test [S].
  Continual Harness gained with the strongest model (all milestones for $130 instead of 98% for $215) and lost with the smallest [P].

## Ideas to copy, best first

**1. Judge the old lessons after every game.** From COS-PLAY (skills are refined, merged, split or retired after each episode, README [S]) and AgenticSTS
(new skills start on probation with a confidence number, `docs/reference/SELF_EVOLUTION.md` [S]).
Our gap [O]: of 255 lessons, 13 were ever confirmed, 1 contradicted, none retired. All 72 from the live player stand at zero. The store has `judge`, `rewrite`
and `retire`, but only the older `agent/` player calls them. There is room for 70 lessons in a game; for Dark Dungeons about 195 compete, and with
almost nothing judged `relevant()` falls back to the date, so new lessons push out good old ones.
Change: `brief.standing` prints the lesson id, `brief.REVIEW` also accepts `confirm L012 | why` and `contradict L044 | why`, `run._review` calls `judge`.
How sure: high that it closes a real hole and serves rule 2; medium that games get better.

**2. Let a review say "nothing new".** From gpt-play-pokemon-firered, `server/prompts/self_criticism.txt`: a stretch without mistakes is normal, do not invent
any, and judge a decision by what was known then, not by how it turned out [S]. And from AgenticSTS's write gate: each new lesson is added, merged, used as an update or rejected [S].
Our gap [O]: we ask for "up to four" lessons, and all 18 live games gave exactly four, including the flawless ones.
Change: `REVIEW` says none is a fine answer and shows the lessons that already cover the same ground, so the player can confirm one instead of adding a near copy.
How sure: high. It is a prompt change and a few lines.

**3. Test a change on saved looks before trusting it.** From AgenticSTS, `src/skills/prewrite_ab.py`: a proposed skill is put into the original prompt of the moment
that went wrong, the decision is asked again several times, and it is kept only if it helps in two thirds and never harms [S].
We already save what this needs [O]: `system.md`, the text of every look and about 85 pictures per game in `.btd6-engine/live/`.
Change: a script that asks a saved look N times with and without a lesson, skill or role, and shows the orders side by side. No game and no mouse needed.
Limit: a look late in the conversation depends on what came before, so only the first looks and those right after a renewal are fair tests.
How sure: medium to high. It is also the cheap way to test the split into skills.

**4. Climb a ladder and change one thing at a time.** From AgenticSTS (difficulty rises after a win; one layer switched per run), GameDojo (progress, not only wins) and
GamingAgent (helpers on and off) [S]. Sixteen wins with 200 lives cannot show an improvement: Easy is full.
Change: write the settings (role, model, lessons on or off) into the episode, and score rounds reached, lives and bonus lives on Medium, then Hard.
How sure: high as a method. A handful of games per setting will still be a hint, not proof.

**5. Tell the player what it did not ask about.** From civ6-mcp, `AGENTS.md` and `docs/cross-game-analysis.md`: the agent only knows what it queries. One game was lost to a rival's
religion over 112 turns because it never looked, so `end_turn` now pushes warnings [S].
Change: up to two factual lines in `look_text` between rounds, worked out by code: camo comes in 2 rounds and no tower on the left lane sees camo; $2,400 unspent for 3 rounds;
an ability ready and unused. Facts only, never what to buy (rule 1). Today the look lists the threats and the towers but does not join them [O].
How sure: medium to high, most of all for harder modes.

**6. Skills that load when they apply.** From AgenticSTS: each skill carries a trigger and a few hundred tokens of prose [S].
Our standing prompt is about 50,000 characters in every game [O]. Change: files in `memory/procedural/skills/` with a line such as `when: moab within 5 rounds`, added to the look when it
comes true. Adding to the look leaves the cached prompt alone. `towers-core.md` stays in every game (rule 7), and skills hold reasoning, not spots or build orders.
How sure: medium. The gain in the source is within chance; test it with idea 3.

**7. Co-op: one partner with standing orders and a pause for the person.** From Mindcraft `modes.js` (reflexes with a priority, a switch and a say in what they interrupt) and SpireMate
(the person clicks their own character to pause every AI; the host decides when the AI meets a card it does not know) [S].
`live/roles.py`, new today, already limits which orders a role has and leaves starting rounds to the person [O]. Change: add a "hold" the person can give at any time that stops new
orders, and let Claude set its own standing orders beyond `auto`, for example "after every round send what is above $2,000" (today `send` is one order
at a time). The engine carries them out; it never picks them.
How sure: medium. Studies of partners for people are in [the co-op note](2026-12-25-agents-skills-coop-research.md); they favour one that is predictable and does what it said. Here, a research prototype that pairs a slow and a fast model reports better cooperation and quicker
replies than either alone in tests with people [P, abstract only]; its latency figures were not found.

**8. Write the expectation next to the plan, then show what happened.** From civ6-mcp: a required `hypothesis` field each turn. Its essay on a lost game warns that the diary said "dominant" while the
numbers said last place [S]. Our think mode compares expectation and outcome; the live player has only `plan` [O].
Change: an optional `expect` order between rounds; the engine adds the real result to a later look, and the review uses it for idea 1.
How sure: medium to low. It costs tokens, and it must never delay an order during a round.

## Splitting into agents

Keep one player during the game: every hand-over costs time, and the co-op and Pokemon evidence for several live agents is weak or slow-paced. A second agent earns its place after the
game, as a reviewer with a fresh conversation that reads the log, judges lessons (1, 2) and runs replays (3). Roles as small files (`live/roles.py`) fit better than more live agents.

## Popular, but not for us

- **Game state through an API, mod or emulator memory** (Voyager, Mindcraft, civ6-mcp, AgenticSTS, btd6-mcp, most Pokemon projects). We play through the window a person sees,
  and btd6-mcp itself warns that a modded, AI-played account can be flagged [S].
- **Skills as code the agent runs** (Voyager, Continual Harness). In a tower defence game that turns into a build script, which rule 1 forbids.
- **The agent rewriting its own prompt during play** (Continual Harness). Mixed results above, and it would overwrite beliefs silently (rule 2).
- **A fresh prompt for every decision** (AgenticSTS). Good for turn-based games. Our speed comes from one open, cached conversation; we already renew it when it gets long.
  The authors leave open whether their way beats a fair version of ours.
- **Trained key-pressing models** (Gamer, NitroGen, GameScaling). They need GPUs and training, and reflexes are not what limits us.
- **Reflexes that decide alone** (Mindcraft's self-defence). For us only as standing orders Claude wrote.
- **Learning from video of failures** (GameVerse). In Plants vs Zombies by mouse it ranged from +17.9 to -5.2 points over seven models [P]. Worth another look once we lose games.
- **[coop-anything](https://github.com/cranebeaker/coop-anything)** (2,363 stars, 2026-12-14). The name fits, the content does not: coding agents build co-op mods for people. It does not play.

## Limits of this survey

- "Trending" means GitHub search by stars with creation and push dates, not GitHub's trending page. The topics `ai-plays` and `llm-game` hold almost nothing relevant.
- Paper numbers marked [P] were not checked against the PDF. For Orak the tool noticed that text and table disagree, so its numbers are left out.
- The Gemini run's public branch had an empty agent list, so its sub-agents are known only from the README. Its notes file had grown to 275 KB, a warning about notes nobody trims [S].

## Sources

- Repositories: linked above, read 2026-12-25 through `gh api`.
- AgenticSTS: [self-evolution](https://github.com/AlayaLab/AgenticSTS/blob/main/AgenticSTS/docs/reference/SELF_EVOLUTION.md), [A/B check](https://github.com/AlayaLab/AgenticSTS/blob/main/AgenticSTS/src/skills/prewrite_ab.py)
- civ6-mcp: [AGENTS.md](https://github.com/lmwilki/civ6-mcp/blob/main/AGENTS.md), [cross-game analysis](https://github.com/lmwilki/civ6-mcp/blob/main/docs/cross-game-analysis.md), [essay](https://github.com/lmwilki/civ6-mcp/blob/main/docs/agent-essays/the-hallucination-of-competence.md)
- Continual Harness: [harness_evolver.py](https://github.com/sethkarten/continual-harness/blob/main/agents/utils/harness_evolver.py), [paper](https://arxiv.org/abs/2605.09998)
- Papers: [GameDojo](https://arxiv.org/abs/2611.30771), [GameVerse](https://arxiv.org/abs/2603.06656), [Orak](https://arxiv.org/abs/2506.03610), [slow and fast co-op agent](https://arxiv.org/abs/2312.15224)
- Claude and Pokemon: [LessWrong, 2026-05-16](https://www.lesswrong.com/posts/sehJYg5Yny9fvpbpt/a-year-late-claude-finally-beats-pokemon)

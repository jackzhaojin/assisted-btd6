# How other projects structure games, engines, agents and benchmarks (2027-01-02)

Question: what should `assisted-gaming` copy from open projects that run many games with many models?
Builds on [the landscape note](2026-12-25-game-agent-landscape.md), which covers who exists, memory and real-time play.

Trust: **high** = code or config read; **medium** = docs, changelog, issue, or a paper read through a summarizing tool; **low** = search snippet.

## Short answer

- **One folder per game**. Projects that spread a game over several trees pay for it with every new game.
- **Two seams are enough**: engine (see and act) and mind (model plus its loop). Our `Mind` protocol and the engine's MCP server already are these seams.
- **Two separate comparisons**: same loop with another model, and each product in its own harness.
- **Memory is our biggest unfairness.** Claude's games wrote it. Freeze it by commit; report each model with and without what play taught.
- **Write a run record first.** Our `game.json` names no model, effort, commit, game version or memory state.

## 1. Folder layout

| Project | Where a game lives | Trust |
|---|---|---|
| [Game Arena](https://github.com/google-deepmind/game_arena/tree/6ddcc7dac0/game_arena/harness/games) | one folder: state, parser, prompts, agents | high |
| [GamingAgent](https://github.com/lmgame-org/GamingAgent/blob/996d848ae5/gamingagent/Development.md) | `envs/<game>` and `configs/<game>` (settings, prompts); results in `cache/` | medium |
| [Orak](https://github.com/krafton-ai/Orak/tree/c14e5a01f9/src), [GameVerse](https://github.com/THUSI-Lab/GameVerse/tree/2c2201c74e/src) | three trees: game server, prompts, config | high |
| [Cradle](https://github.com/BAAI-Agents/Cradle/tree/d7752fccf8) | `conf/`, `res/<game>`, `environment/<game>`, plus a runner per game | high |
| [AgenticSTS](https://github.com/AlayaLab/AgenticSTS/tree/e93a7b166b) | one game; code, data (memory, skills, runs) and game mod side by side | high |

What they regret or rebuilt:

- **GamingAgent** was [refactored](https://github.com/lmgame-org/GamingAgent/issues/33) into modules, agents, environments and one adapter. Its live-screen players stayed apart in [`computer_use/`](https://github.com/lmgame-org/GamingAgent/tree/996d848ae5/computer_use); the benchmark's "UI-only interface" is still "Coming Soon" (medium).
- **Game Arena** has a [TODO](https://github.com/google-deepmind/game_arena/blob/6ddcc7dac0/game_arena/harness/base_agents.py) that agents should need no game-specific logic; today they need the game library's state (high).
- **BALROG**'s shared wrapper is an [`if env_name ==` chain](https://github.com/balrog-ai/BALROG/blob/b7afe79e3e/balrog/environments/env_wrapper.py) over all games (high).
- **AgenticSTS** [moved memory and runs out of the code repo](https://github.com/AlayaLab/AgenticSTS/blob/e93a7b166b/AgenticSTS/docs/reference/CHANGELOG.md) once several machines wrote at once (medium).
- **civ6-mcp** ([changelog](https://github.com/lmwilki/civ6-mcp/blob/fdad414fa7/CHANGELOG.md)) added preflight checks after silent failures wasted 15-hour slots, and stopped automatic repairs that "caused more damage than it prevented" (medium).

## 2. Interface between game and agent

| Project | Signature | Time | Bad action | Trust |
|---|---|---|---|---|
| [Gymnasium](https://github.com/Farama-Foundation/Gymnasium/blob/289e35fe08/gymnasium/core.py) | `step(action) -> (obs, reward, terminated, truncated, info)` | steps | up to the game | high |
| [PettingZoo](https://github.com/Farama-Foundation/PettingZoo/blob/1f174bbbe9/pettingzoo/utils/env.py) | `agent_iter()`, `last()`, `step(action)` | turns | up to the game | high |
| [TextArena](https://github.com/TextArena/TextArena/blob/1e3160dea6/textarena/core.py) | `get_observation()`, `step(action: str) -> (done, info)` | turns | flagged per player | high |
| [Game Arena](https://github.com/google-deepmind/game_arena/blob/6ddcc7dac0/game_arena/harness/base_game.py) (on OpenSpiel) | `get_readable_state()`, `string_to_action(str)` | turns | [asks again](https://github.com/google-deepmind/game_arena/blob/6ddcc7dac0/game_arena/harness/rethink.py), limited times | high |
| [BALROG](https://github.com/balrog-ai/BALROG/blob/b7afe79e3e/balrog/evaluator.py) | `agent.act(obs)` | steps | default action, and the next look says so | high |
| [VideoGameBench](https://github.com/alexzhang13/videogamebench/blob/faab53179c/src/emulators/interface_base.py) | `async step()`, `get_observation()` | real time; `--lite` pauses | not read | high |
| [Cradle](https://github.com/BAAI-Agents/Cradle/blob/d7752fccf8/cradle/environment/ui_control.py) | `pause_game()`, `unpause_game()`, `take_screenshot()` | pauses real-time games | not read | high |
| [GameVerse](https://github.com/THUSI-Lab/GameVerse/blob/2c2201c74e/src/game_servers/base_gui_env.py) | `parse_action(text)`, `step(action)` on a window title | fixed delays | silently becomes no action | high |
| [Continual Harness](https://github.com/sethkarten/continual-harness/blob/3cf048511c/System-Design/architecture/cli_agents/external_mcp_agents.md) | MCP tools `get_game_state`, `press_buttons` | agent's pace | not read | medium |

GameVerse is our nearest relative: commercial games in a window, by raw clicks or named actions.

Pausing decides results. In [Orak](https://arxiv.org/abs/2506.03610) one decision took 20 to 99 seconds, and every model scored 0 in real-time StarCraft II on hard (medium).

Limits seen: BALROG 60 s per call and 5 retries ([config](https://github.com/balrog-ai/BALROG/blob/b7afe79e3e/balrog/config/config.yaml), high); CivBench 10 minutes per call, one game at a time ([runner](https://github.com/lmwilki/civ6-mcp/blob/fdad414fa7/evals/runner.py), high).

## 3. Swapping models and harnesses

- **Model behind one function.** Game Arena: `generate_with_text_input(input)` returns text, tokens and seconds. But its [registry](https://github.com/google-deepmind/game_arena/blob/6ddcc7dac0/game_arena/harness/model_registry.py) gives Sonnet 4 a 32,000 and Opus 4 a 24,000 token thinking budget, so "same harness" is not "same budget" (high).
- **Whole agent behind one function.** [Harbor](https://github.com/harbor-framework/harbor/blob/47efc98545/src/harbor/agents/base.py), successor of the Terminal-Bench harness: `run(instruction, environment, context)`, with MCP servers and skills handed in. About 50 agents are wrapped, Codex and Gemini CLI included (high). [Inspect](https://github.com/UKGovernmentBEIS/inspect_ai/blob/95a422acd3/docs/agent-bridge.qmd) redirects an agent's model calls instead (medium).
- **Closest to our plan: Continual Harness.** One [`CliAgentBackend`](https://github.com/sethkarten/continual-harness/blob/3cf048511c/utils/agent_infrastructure/cli_agent_backends.py) class per product (launch, read events, count tokens, resume, log in); same two tools and same directive for all (high). Claude and Codex run on a login; Gemini only with an API key (medium).
- **Two tracks.** [CivBench](https://github.com/lmwilki/civ6-mcp/blob/fdad414fa7/evals/civbench.py) "standard" fixes loop and playbook and varies the model; "open" allows any agent (high).
- **Helpers on or off.** GamingAgent runs both with `--harness_mode` (medium). AgenticSTS switches one memory layer at a time and freezes the stores. Its Gemini-trained memory moved Qwen's score +84.5% and DeepSeek's -18.1%, five games per cell, no wins ([README](https://github.com/AlayaLab/AgenticSTS/blob/e93a7b166b/README.md), medium).
- **Warning from Pokemon.** The Gemini stream's author said not to compare it with Claude's: different tools and information (low). [PokeAgent](https://arxiv.org/abs/2603.15563) put five models in one harness, and found that CLI agents lose the thread over long games (medium).

## 4. Scoring and statistics

| Project | Score | Runs | Trust |
|---|---|---|---|
| BALROG | progress 0 to 100, averaged per game, then over games; standard error | 3 to 10 per task | high |
| [VideoGameBench](https://arxiv.org/abs/2505.18134) | furthest checkpoint (image match) as share of a walkthrough | 1 | medium |
| Orak | share of a maximum; three human novices | 3 to 20 | medium |
| [lmgame-Bench](https://arxiv.org/abs/2505.15146) | raw scores; distance from random play | 3 | medium |
| AgenticSTS | win rate with Wilson interval, floors reached, difficulty ladder | 10 | medium |
| [skydive-game-bench](https://github.com/waple0820/skydive-game-bench/blob/31672f38d1/check_results.py) | 2 per game passed, up to 1 for progress | 1, first one counts | high |
| [Terminal-Bench 2.1](https://github.com/harbor-framework/terminal-bench-2-1/blob/12b7565679/leaderboard/SUBMIT.md) | success rate and standard error | at least 5 per task | medium |

- **Few games prove little.** Even 6 wins of 10 against 3 of 10, AgenticSTS's widest gap, gives p = 0.37 (our calculation). One BALROG user got 0.00% with one seed, 5.61% with [the next](https://github.com/balrog-ai/BALROG/issues/59) (medium).
- **Scorers have bugs.** In BALROG a win can [score 0](https://github.com/balrog-ai/BALROG/issues/68), because the reward was 0.99 and the test wanted 1.0 (medium).
- **Crashes need a rule.** AgenticSTS leaves them out; Terminal-Bench counts them as 0; Harbor [decides by error type](https://github.com/harbor-framework/harbor/blob/47efc98545/src/harbor/models/trial/error_policy.py): rate limits are void and retried, agent timeouts count (high).
- **Ratings are for head-to-head play.** PokeAgent uses Bradley-Terry (medium), TextArena's MindGames TrueSkill (low). Kaggle [shows Elo](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/kaggle-game-arena-updates/) (medium); how it is computed: not found. civ6-mcp lists Elo too, method not read.
- **Luck.** CivBench plays [one fixed save per scenario](https://github.com/lmwilki/civ6-mcp/blob/fdad414fa7/evals/scenarios.py) (high).
- **Contamination.** lmgame-Bench shuffles frames and masks names; VideoGameBench keeps three games secret (medium).

## 5. Results

| Record | Fields worth copying | Trust |
|---|---|---|
| AgenticSTS [`history.jsonl`](https://github.com/AlayaLab/AgenticSTS/blob/e93a7b166b/AgenticSTS/src/runs/history.py), a line per run | model profile and hash, outcome, end reason, experiment tag, memory commit, machine, game and schema version | high |
| Harbor [`result.json`](https://github.com/harbor-framework/harbor/blob/47efc98545/src/harbor/models/trial/result.py) | schema version, task checksum, full config, agent version, tokens, cost, exception, times per phase | high |
| Inspect [log](https://github.com/UKGovernmentBEIS/inspect_ai/blob/95a422acd3/src/inspect_ai/log/_log.py) | git commit with a "dirty" flag, package versions, model settings | high |
| civ6-mcp [JSONL](https://github.com/lmwilki/civ6-mcp/blob/fdad414fa7/docs/observability.md) | a line per tool call: parameters, result, milliseconds, success | medium |

I saw no field named prompt hash. Replays: GamingAgent rebuilds video from its step logs, skydive-game-bench wants a link to a full recording, Terminal-Bench a trajectory for every rewarded run (medium). skydive-game-bench is our size: one JSON file per run, one script that checks it, one that builds the page (high).

## 6. For our repo

Copy:

```
games/<game>/    rules, orders, screen reading, prompts, memory, scenarios, tests
engines/<name>/  look, act, verify; no game words
minds/<name>.py  claude, codex, gemini
bench/           run, score, report
runs/<id>/       run.json, steps.jsonl, shots/
```

1. Move code when the second game needs it. `engine/` still mentions BTD6 or Bloons on 53 lines.
2. Track A swaps the `Mind`: same look, orders, pause rule and retries. Track B gives each CLI the same MCP tools. Start with A.
3. `run.json`: scenario, track, model, effort, SDK or CLI version, commit and dirty flag, prompt hash, game version, memory commit, clock rule, result, end reason, tokens, calls, seconds.
4. Scenario = map, difficulty, mode, hero, perks and game version, in a file. We cannot seed a live game.
5. Game knowledge loads in every run (rule 7). Only what play wrote (lessons, builds, past games) is switched: `learned: off | frozen@commit | live`. A benchmark writes nothing back and searches no web.
6. Score the share of rounds survived, plus wins with a Wilson interval. 5 wins of 5 only shows more than 57%; 10 of 10 more than 72% (our calculation).
7. Void, but listed: engine, login or rate-limit failures. Counts: slow answers, unreadable orders, bad play.
8. Alternate the models on the same evening. Two models, three scenarios, five games each: 30 games, about 10 hours at the 21 minutes of our last Hard game.

Over-engineering here: containers, a fleet runner, Gymnasium rewards, a plugin registry, a database, MCP between our own modules, Elo, AI judges, a public leaderboard, dollar costs (subscriptions show no real bill). Scripted bots as a baseline would break rule 1; an empty player as a floor is fine.

Open: Gemini on a login instead of an API key (rule 5).

## Sources

Linked above; code pinned to the commits read on 2027-01-02. Papers were read partly cut off. Snippets only: [Gemini and Claude on Pokemon](https://www.lesswrong.com/posts/7mqp8uRnnPdbBzJZE/is-gemini-now-better-than-claude-at-pokemon), [MindGames](https://arxiv.org/abs/2605.29512).

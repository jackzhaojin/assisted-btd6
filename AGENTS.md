# AGENTS.md - assisted-gaming

Working agreements for AI sessions in this repository. [README.md](README.md) says how it works and how to run it. Working on one game? Its own rules come on top, for example [games/btd6/AGENTS.md](games/btd6/AGENTS.md).

## What this project is for

Exploring how an AI learns a game the way a person does: look, plan, act, feel the result, reflect, remember, look things up when stuck, lose, try again. And finding out which model does that best, in a fair contest.
Botting a game is easy without AI; that is not the point.

## Where things are

| Folder | What lives there |
|---|---|
| `games/<id>/` | one game, whole: its code, rules, memory, knowledge, tests. Deleting the folder removes the game |
| `src/assisted_gaming/engines/` | how a game is seen and touched, with the gate |
| `src/assisted_gaming/minds/` | who is thinking: one file for each harness |
| `src/assisted_gaming/play/`, `bench/` | the loop for games that wait, the records, scores and the page |
| `skills/` | how-to for any game: researching one, adding one, an engine or a mind, holding a contest, dreaming ([list](skills/README.md)) |
| `bench/` | the published results, drawn by `gaming publish` |
| `knowledge/` | dated research about engines, harnesses and agents. Research about one game lies with the game |
| `tests/` | the shared parts, end to end |
| `config/minds.toml` | who can play, and which harness is switched off and why |
| `data/` | this machine only, never committed: pictures, logs, running games |

## Non-negotiables

1. **No scripted play.** The harness never decides what to do in a game. Moves come from the agent thinking, or from habits it formed from its own earlier games. No hardcoded build orders, placement tables or "in round 24 buy X".
   Put knowledge in memory and let the agent reason with it. (A scripted mind in a test is a test, never a contestant.)
2. **Memory is plain, readable files** in the game's folder. Lessons are confirmed or contradicted by later play, never silently overwritten.
3. **Never spend money or account currency**, by the agent or by code, in any game. Each game lists its own words for that, and the engine refuses clicks on them.
4. **Respect the game and its people.** Private play with Jack's own accounts only: no ranked, competitive or public modes. Read a game's terms before the first run and write down what they say. Nothing here hides that it is automated.
5. **Plan logins, not API keys.** Every mind removes API keys from its environment and runs on the login of its own tool, as far as that vendor's terms allow it; a mind whose terms are not settled stays off until Jack decides.
6. **A person can always stop it.** The file `data/STOP` stops every engine at once. An engine that shares the person's mouse and keyboard also waits whenever the person uses them, and acts only on the game's own window.
7. **Load the knowledge before you play, every run.** The models have little training on these games, so starting blind plays badly. What a game needs is named in one place and a missing piece stops the start.

## How the parts fit

- **Nothing shared knows a game.** No game's name or words under `src/`; a game brings them (its `Surface`, its orders, its notes). A test checks it. Code moves into the shared part when a second game needs it, not before.
- **Nobody gets raw hands.** Agents and games receive an engine from `engines.build`, and every input passes its gate. A new engine must pass `tests/test_engines.py` as it is.
- **A new harness is one file** that keeps to `minds.Mind`, and must pass `tests/test_minds.py`.
- **A contest changes nothing.** Runs for the table read frozen memory and write none back; each has a full record (model, effort, versions, commit, memory). Failures of the machinery are void and listed, never counted as a loss.

## Practice

- Tests here are mostly whole runs: a pretend game played from start to end through the real loop, a pretend Codex speaking the real protocol. Prefer one of those to many small ones (Jack).
- `uv run pytest` before committing.
- Research and decisions go in `knowledge/`, dated, with sources and trust, in the same change as the code they shaped.
- No em or en dashes in anything written (docs, prompts, memory). Plain hyphens.
- Git is for text and a few small pictures: no video, no file above 1 MB without a reason. Raw pictures stay in `data/`. Limits and to-dos: [storage](knowledge/2027-01-02-storage.md).
- Conventional Commits. Commit and push finished work without asking; never force-push. This repository is public: no account names, lobby codes or personal data in files or pictures.

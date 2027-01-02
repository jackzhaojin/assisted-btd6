# assisted-gaming

AI that learns games the way a person does: look, plan, act, feel the result, reflect, remember, try again. Any game, through interchangeable eyes and hands; any model, through interchangeable harnesses; and a fair contest to see which one plays best.

It started as an AI that plays Bloons TD 6 with Jack. That player lives on in [games/btd6](games/btd6/README.md).

```
   a game                     an engine                 a mind
   games/btd6        <--->    mac      (a window)       claude       (Claude Agent SDK)
   games/twenty48             browser  (a page)         codex        (ChatGPT's models)
   games/tinytowers           sim      (in program)     antigravity  (Gemini, switched off)
        |                                                    |
        +------------------ bench: runs, scores, charts -----+
```

- **A game** is one folder: its code, rules, memory, research and tests. Nothing shared knows any game.
- **An engine** sees and touches one target. Every press passes a gate: nothing that costs money, nothing outside the game, nothing while a person uses the mouse, and `data/STOP` stops everything.
- **A mind** gets words and a picture and answers with lines of text. It runs on the plan login of its own tool, never on an API key.
- **The bench** lets minds play the same games and says how sure one can be of the result: [who plays best so far](bench/README.md).

## Try it

You need [uv](https://docs.astral.sh/uv/) and, for the models, [Claude Code](https://code.claude.com) or Codex, signed in.

```bash
uv sync
uv run gaming list
uv run gaming play tinytowers hill --mind opus
uv run gaming play twenty48 one --mind terra --engine browser
uv run gaming bench tinytowers --minds opus,sonnet,terra --runs 2 --series my-first-contest
uv run gaming table --series my-first-contest
```

Every game is kept in `data/bench/<run>/`: who played on which commit, every look, every order and what came of it. `twenty48` reads its score off the picture with Apple Vision, so it needs a Mac; `tinytowers` runs anywhere.

## The games

| Game | What it is | Engines |
|---|---|---|
| [tinytowers](games/tinytowers/game.toml) | A small tower defense of our own, the same for everybody by its seed. No model has read about it | sim |
| [twenty48](games/twenty48/game.toml) | 2048, pictures in and arrow keys out | sim, browser |
| [btd6](games/btd6/README.md) | Bloons TD 6 in real time, with a memory that grows | mac |

## More

- Add something: [a game](skills/adding-a-game.md), [an engine](skills/adding-an-engine.md), [a mind](skills/adding-a-mind.md)
- Do something: [research a game](skills/researching-a-game.md), [hold a contest](skills/running-a-contest.md), [put a memory in order](skills/dreaming.md)
- Why it is built this way: [knowledge/](knowledge/README.md)
- Working agreements for AI sessions: [AGENTS.md](AGENTS.md)

`uv run pytest` plays whole games through the real loop with pretend models and pretend windows. `uv run pytest -m live` asks the real models a few words.

## Ground rules

Private play with own accounts, never ranked or public. Never money or account currency. No hiding that it is automated. Many games forbid automation in their terms: each `game.toml` says what its game's terms are, and Ninja Kiwi's forbid it for Bloons TD 6 without their written consent. Ask them before using this on an account you care about.

# assisted-btd6

An AI that plays Bloons TD 6 while you watch, and learns from it the way a person does.
Not a bot and not machine learning: between rounds it looks at the board, thinks about
what is coming, places and upgrades monkeys, says what it expects, then compares that with
what happened. Clean rounds feel good, leaks sting, and the gap between expectation and
outcome becomes lessons. Moves that keep working become habits it can play without
thinking. When it loses, it reviews the game, looks things up, restarts and tries again.

## How it learns

```
            +--------------------- memory/ ---------------------+
            | semantic: towers, costs, rounds, strategies,       |
            |           lessons (confirmed / contradicted),       |
            |           research notes with sources               |
            | procedural: every move from every game + outcome   |
            | episodic: round log, journal, kept screenshots     |
            +-----------+---------------------------+-----------+
                        | brief                     ^ record
                        v                           |
 between rounds:  habit proven for this board?  ----+
                    yes -> replay it (auto mode)    |
                    no  -> think: look, recall, act, expect
                        |                           |
 round plays:     watch until the play button returns
                        |                           |
 after:           read HUD -> feeling (popped all? leaked?) -> next brief
 after the game:  review ("sleep"): merge lessons, research the loss, restart
```

- **Think mode** (`--mode think`): one agent run per round, between rounds, with the game
  paused. It sees a screenshot with a labeled grid and points at cells (`F12`).
- **Auto mode** (`--mode auto`, default): plays a habit without calling the big model when
  the same board has gone clean on this round before, and thinks otherwise. Danger rounds
  (first camo, lead, MOABs...) need more proof. Any surprise sends it back to thinking.
- **Research**: when memory has no answer it may search the web between rounds, and after a
  defeat the review always may. Findings land in `memory/semantic/research/` with sources.
- **Co-op**: one agent per account and machine, talking through a small coordinator. Cash
  moves in game through the co-op share button; you can join from a browser.

See [memory/README.md](games/btd6/memory/README.md) for the memory layout and
[knowledge/2026-11-01-design.md](games/btd6/knowledge/2026-11-01-design.md) for the design choices.

## Run it on the gaming laptop (Windows)

1. Install [uv](https://docs.astral.sh/uv/), git, and [Claude Code](https://code.claude.com),
   then run `claude` once and `/login`. The agent runs on that login, not an API key.
2. Clone and install:
   ```powershell
   git clone https://github.com/jackzhaojin/assisted-btd6.git
   cd assisted-btd6
   uv sync
   ```
3. Start BTD6 (windowed or borderless is easiest), open a map and stay before round 1.
   Check Settings > Hotkeys against `[keys.towers]` in `config/btd6.toml`.
4. Check the machine, then calibrate (captures the play button and a grid preview):
   ```powershell
   uv run btd6 doctor --login
   uv run btd6 calibrate
   ```
   Open `data/calibration/grid-preview.png` and check the grid lines up with the map.
5. Play. Start small and watch the terminal:
   ```powershell
   uv run btd6 play --map "Monkey Meadow" --difficulty easy --mode think --rounds 5
   uv run btd6 play --map "Monkey Meadow" --difficulty medium --games 3
   ```
   It brings BTD6 to the front before every action. **Fling the mouse into a screen corner
   to stop it.** Read along in `memory/episodic/<game>/journal.md`.

## Test mode (any machine, no game)

```bash
uv run btd6 play --test --map "Test Map" --rounds 3 --mode think
uv run btd6 look --test --out data/look-test.png
```

A fake game window (a flat map, a HUD, towers drawn where they land) so the eyes, hands,
memory and loop can be exercised. It uses the real Claude agent and keeps its memory under
`data/test-memory/`. `uv run pytest` runs the same loop with a scripted brain, no model.

## Co-op

On one machine (or any machine on the network):

```bash
uv run btd6 coop-server --port 8765
```

On each player's machine, in a private co-op lobby on its own account:

```bash
uv run btd6 play --map "Monkey Meadow" --coop http://<host-ip>:8765 --player laptop
```

Open `http://<host-ip>:8765` in a browser to see the team and ask an agent for cash.

## Commands

| Command | What it does |
|---|---|
| `btd6 doctor [--login]` | Checks the Claude CLI and login, screen permission, the game window, calibration and memory |
| `btd6 calibrate [--rect l,t,w,h]` | Captures the idle play button and a grid preview (run between rounds) |
| `btd6 look` / `btd6 hud` | Saves what the agent sees / reads the HUD once |
| `btd6 play` | Plays (`--mode think\|auto`, `--games`, `--rounds`, `--coop`, `--test`) |
| `btd6 live` | Plays the game on screen with one open Claude conversation, acting mid-round (Mac engine; `--map`, `--difficulty`, `--watch`, `--resume`, `--rounds`, `--model`, `--effort`) |
| `btd6 memory [--map]` | Lessons, games and playbook history |
| `btd6 coop-server` | Hosts the co-op coordinator |

## Ground rules

It never spends Monkey Money, Trophies, Insta Monkeys, powers or real money, never buys
anything and never changes settings. Solo play and private co-op with your own accounts
only: no races, leaderboards or public matchmaking. See [AGENTS.md](AGENTS.md).

Ninja Kiwi's Terms prohibit autoplaying and botting without their written consent, and this
plausibly counts. Try it on a secondary account first, and ask Ninja Kiwi before using it on
an account you care about.

# Bloons TD 6

An AI that plays Bloons TD 6 alone or with Jack, and learns from it. Not a bot and not machine learning: it looks at the board, thinks about what is coming, places and upgrades monkeys, says what it expects, and compares that with what happened. What it concludes becomes lessons that later games confirm or contradict.

## The live player (Mac, BTD6+ from Apple Arcade)

One open conversation for a whole game, in real time: a look about every second, orders carried out while the rest of the answer is still being written.

```bash
uv run btd6 brief --map "Tree Stump" --difficulty hard     # what the player will read, and why
uv run btd6 live --map "Tree Stump" --difficulty hard      # the map has to be open, before its first round
uv run btd6 live --map "Tree Stump" --difficulty hard --mind sonnet --learned frozen   # somebody else plays, the memory stays as it is
```

Menus, maps and co-op lobbies are opened by a session with `btd6e` ([engine-control.md](memory/procedural/skills/engine-control.md)). Jack can talk to the player at any time: `uv run btd6 tell "save for the Super Monkey"`.

## How it learns

| Memory | What it holds |
|---|---|
| [semantic](memory/semantic) | towers, prices, rounds, modes, economy, maps, and lessons with the number of times play confirmed or contradicted them |
| [procedural](memory/procedural) | skills, winning builds, every move with its outcome |
| [episodic](memory/episodic) | a folder for each game: journal, rounds, result |
| [accounts](memory/accounts) | what one account has unlocked, and its goals |

[memory/loading.md](memory/loading.md) decides by rule which game reads what, so a game without farms reads nothing about farms. After many games the memory is put in order: [dreaming](../../skills/dreaming.md). The layout: [memory/README.md](memory/README.md).

## Commands

| Command | What it does |
|---|---|
| `btd6 live` | Plays the game on screen (`--map`, `--difficulty`, `--mode`, `--role`, `--mind`, `--learned`, `--watch`, `--resume`, `--rounds`) |
| `btd6 tell` | Says something to the live player |
| `btd6 brief` | Shows what a game would read and what is left out, with the reason |
| `btd6 dream` | What the memory needs before and after it is put in order |
| `btd6 memory [--map]` | Lessons, games and playbook history |
| `btd6 doctor [--login]` | Checks login, screen permission, game window and memory |
| `btd6e ...` | The Mac engine by hand: look, click, place, stop |
| `btd6 play`, `calibrate`, `look`, `hud`, `coop-server` | The first generation, below |

## The first generation (also Windows)

Thinks between rounds with the game paused, one agent run for each round; plays proven moves without thinking (`--mode auto`). Design: [knowledge/2026-11-01-design.md](knowledge/2026-11-01-design.md).

### Run it on the gaming laptop (Windows)

1. Install [uv](https://docs.astral.sh/uv/), git, and [Claude Code](https://code.claude.com),
   then run `claude` once and `/login`. The agent runs on that login, not an API key.
2. Clone and install:
   ```powershell
   git clone https://github.com/jackzhaojin/assisted-gaming.git
   cd assisted-gaming
   uv sync
   ```
3. Start BTD6 (windowed or borderless is easiest), open a map and stay before round 1.
   Check Settings > Hotkeys against `[keys.towers]` in [config/btd6.toml](config/btd6.toml).
4. Check the machine, then calibrate (captures the play button and a grid preview):
   ```powershell
   uv run btd6 doctor --login
   uv run btd6 calibrate
   ```
   Open `data/btd6/calibration/grid-preview.png` and check the grid lines up with the map.
5. Play. Start small and watch the terminal:
   ```powershell
   uv run btd6 play --map "Monkey Meadow" --difficulty easy --mode think --rounds 5
   uv run btd6 play --map "Monkey Meadow" --difficulty medium --games 3
   ```
   It brings BTD6 to the front before every action. **Fling the mouse into a screen corner
   to stop it.** Read along in `memory/episodic/<game>/journal.md`.

### Test mode (any machine, no game)

```bash
uv run btd6 play --test --map "Test Map" --rounds 3 --mode think
uv run btd6 look --test --out data/look-test.png
```

A fake game window (a flat map, a HUD, towers drawn where they land) so the eyes, hands,
memory and loop can be exercised. It uses the real Claude agent and keeps its memory under
`data/btd6/test-memory/`. `uv run pytest` runs the same loop with a scripted brain, no model.

### Co-op between two machines

```bash
uv run btd6 coop-server --port 8765                                                        # on one of them
uv run btd6 play --map "Monkey Meadow" --coop http://<host-ip>:8765 --player laptop       # on each, in a private lobby
```

## Ground rules

It never spends Monkey Money, Trophies, Insta Monkeys, powers or real money, never buys anything and never changes settings. Solo play and private co-op with own accounts only: no races, leaderboards or public matchmaking. All of it: [AGENTS.md](AGENTS.md).

Ninja Kiwi's terms prohibit autoplaying and botting without their written consent, and this plausibly counts. Use a secondary account, and ask them before using it on one you care about.

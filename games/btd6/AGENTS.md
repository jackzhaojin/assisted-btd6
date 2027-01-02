# Bloons TD 6

The first game here and the one everything else grew from. Read the rules for every game first: [../../AGENTS.md](../../AGENTS.md). Paths on this page and in this game's notes (`memory/`, `knowledge/`)
mean this folder; commands run from the top of the repository. How the memory is laid out: [memory/README.md](memory/README.md).

## Rules of this game

- **Never spend account currency:** no Monkey Money, Trophies, Insta Monkeys, Powers, real money, store purchases, paid Continues or settings changes, by the agent or by code. One exception (Jack, 2026-12-31): Insta Monkeys earned in
  events may be used on the retry of a map that was just lost, by a switch that is off by default.
- **Stay out of competitive and public modes.** Solo play and private co-op lobbies with Jack's own accounts only. No races, boss leaderboards, contested territory or public matchmaking. Ninja Kiwi's Terms (5 April 2024) prohibit
  "autoplaying, botting" without their written consent, with segregation or suspension as the penalty, so this carries account risk even in solo play. See `memory/semantic/coop.md` for the details and sources.
- **Load the knowledge before you play, every run.** `memory/loading.md` says what each kind of game reads (mode, difficulty, role); `btd6 live` follows it by itself and does not start when something is missing.
  New knowledge gets its row there in the same change (a test fails otherwise). Before playing by hand run `uv run python games/btd6/scripts/preflight.py --map M --difficulty D --mode X <towers you plan to use>`,
  and before menu work `uv run btd6 brief --role session`. Choose each tower's path by its job (camo, lead, blimps, crowds) from that text, not from memory of other games.

## Practice

- The game runs on this Mac (BTD6+ from Apple Arcade), in a window (Jack, 2026-12-25), not full screen: any 16:10 size, on whatever monitor there is.
- Interactive sessions control it through the engine (`btd6e`, in `src/btd6/control/`), not raw computer-use clicks: read `memory/procedural/skills/engine-control.md` before the first click. The engine re-reads the
  window and monitors before every input, gates every event, and verifies every action. If it blocks, stop and read the reason; never work around the gate.
- Every session that opens the game starts with `uv run btd6e startup` (daily present, monkey being unlocked): `memory/procedural/skills/starting-the-game.md`.
- `btd6 live` (`src/btd6/live/`) is the live player: one open conversation for the whole game, short order lines carried out as they are written. It must never add a build of its own (a test checks this). Keep `hands` and
  `mind` injectable: the tests play whole games on a simulated one.
- One live player, several roles (`--role`, files in `memory/procedural/roles/`): solo, and bank, farmer, defender, teammate for co-op. A role decides the orders; it holds no spots or build orders, and what it reads stands in
  `memory/loading.md`. Co-op records stay apart from solo ones. Try a change of instructions on saved moments first: `games/btd6/scripts/ask_again.py`.
- Every win of the live player is kept as text and a picture in `memory/procedural/builds/`, and read back before that map is played again. That is memory, not a script: it reaches the player as a report of a past game. Do not turn it into code that buys.
- `src/btd6/classic/` is the first generation: one agent run per round, also on Windows (`btd6 play`). Nothing new is built on it.
- Research and decisions go in [knowledge/](knowledge/README.md), dated, with sources, in the same change as the code they shaped. Game facts for the agent go in `memory/semantic/` instead.
- Putting the memory in order without playing ("dreaming", Jack) has its own skill and command: [../../skills/dreaming.md](../../skills/dreaming.md), `uv run btd6 dream`. Only on Jack's word, never while a game runs.
- Tower knowledge is core memory: `memory/semantic/towers-core.md` is loaded into every game's instructions, and the `towers-<category>.md` guides under it hold the detail (see `knowledge/2026-11-02-tower-guides-research.md`).
  When BTD6 patches, re-check the guides against the patch notes, then update `towers-core.md`, `towers.json` and `[game] version`.

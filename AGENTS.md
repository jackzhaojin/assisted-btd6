# AGENTS.md - assisted-btd6

Working agreements for AI sessions in this repo. Read [README.md](README.md) for how it
works and [memory/README.md](memory/README.md) for the memory layout.

## What this project is for

Exploring how an AI learns a game the way a person does: look, plan, act, feel the result,
reflect, remember, look things up when stuck, lose, try again. Bloons TD 6 is the testbed.
Botting BTD6 is easy without AI; that is not the point.

## Non-negotiables

1. **No scripted play.** The harness never decides what to build. Moves come from the agent
   thinking, or from habits it formed from its own earlier games (procedural memory). Do
   not add hardcoded build orders, placement tables or "if round == 24 buy X" logic. Put
   knowledge in semantic memory and let the agent reason with it.
2. **Memory is plain, readable files** under `memory/`. Semantic, procedural and episodic
   stay separate. Lessons are confirmed or contradicted by later play, never silently
   overwritten.
3. **Never spend account currency.** No Monkey Money, Trophies, Insta Monkeys, powers, real
   money, store purchases, paid Continues or settings changes, by the agent or by code. The
   prompts say so; keep it that way. One exception (Jack, 2026-12-31): Insta Monkeys earned in
   events may be used on the retry of a map that was just lost, by a switch that is off by default.
4. **Stay out of competitive and public modes.** Solo play and private co-op lobbies with
   Jack's own accounts only. No races, boss leaderboards, contested territory or public
   matchmaking. Ninja Kiwi's Terms (5 April 2024) prohibit "autoplaying, botting" without
   their written consent, with segregation or suspension as the penalty, so this carries
   account risk even in solo play. See `memory/semantic/coop.md` for the details and sources.
5. **Subscription, not API key.** Every model call goes through the Claude Agent SDK
   (`src/assisted_btd6/agent/sdk.py`), which drops `ANTHROPIC_API_KEY` so the run uses the
   Claude login on that machine.
6. **A person can always stop it.** pyautogui's fail-safe stays on (mouse into a screen
   corner). Hotkeys go only to the BTD6 window, which is brought to the front first.
7. **Load the knowledge before you play, every run.** The base model has no BTD6 training, so
   starting a game blind plays badly. `memory/loading.md` says what each kind of game reads (mode,
   difficulty, role); `btd6 live` follows it by itself and does not start when something is missing.
   New knowledge gets its row there in the same change (a test fails otherwise). Before playing by
   hand run `uv run python scripts/preflight.py --map M --difficulty D --mode X <towers you plan to use>`,
   and before menu work `uv run btd6 brief --role session`. Choose each tower's path by its job (camo,
   lead, blimps, crowds) from that text, not from memory of other games.

## Practice

- Runs on Jack's gaming laptop (Windows) against the real game; this Mac is for research
  and test mode (`btd6 play --test`, a fake window, memory under `data/test-memory/`).
- On the Mac, interactive sessions control the game through the engine (`btd6e`, in
  `src/assisted_btd6/engine/`), not raw computer-use clicks: read
  `memory/procedural/skills/engine-control.md` before the first click. The engine re-reads the
  window and monitors before every input, gates every event, and verifies every action. If it
  blocks, stop and read the reason; never work around the gate.
- Every session that opens the game starts with `uv run btd6e startup` (daily present, monkey being unlocked): `memory/procedural/skills/starting-the-game.md`.
- `btd6 live` (`src/assisted_btd6/live/`) is the live player: one open Claude conversation for the whole game, short order
  lines carried out as they are written. It must never add a build of its own (rule 1; a test checks this). Keep `hands` and
  `mind` injectable: the tests play whole games on a simulated one.
- One live player, several roles (`--role`, files in `memory/procedural/roles/`): solo, and bank, farmer, defender, teammate for co-op. A role decides the orders and the
  reading; it holds no spots or build orders, and what it reads stands in `memory/loading.md`. Co-op records stay apart from solo ones. Try a change of instructions on saved moments first: `scripts/ask_again.py`.
- Every win of the live player is kept as text and a picture in `memory/procedural/builds/`, and read back before that map is played
  again. That is memory, not a script: it reaches the player as a report of a past game. Do not turn it into code that buys.
- Play the game in a window (Jack, 2026-12-25), not full screen: any 16:10 size, on whatever monitor there is.
- `uv run pytest` before committing. The session test drives the real loop with a fake
  window and a scripted brain, so keep `Brain` and `HudReader` injectable.
- Research and decisions go in [knowledge/](knowledge/README.md), dated, with sources, in
  the same change as the code they shaped. Game facts for the agent go in
  `memory/semantic/` instead.
- Putting the memory in order without playing ("dreaming", Jack) has its own skill and command: `memory/procedural/skills/dreaming.md`, `uv run btd6 dream`. Only on Jack's word, never while a game runs.
- Tower knowledge is core memory: `memory/semantic/towers-core.md` is loaded into every game's
  instructions, and the `towers-<category>.md` guides under it hold the detail (see
  `knowledge/2026-11-02-tower-guides-research.md`). When BTD6 patches, re-check the guides
  against the patch notes, then update `towers-core.md`, `towers.json` and `[game] version`.
- No em or en dashes in anything written (docs, prompts, memory). Plain hyphens.
- Conventional Commits. Commit and push finished work without asking; never force-push.

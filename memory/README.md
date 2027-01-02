# Memory

Everything the agent knows about Bloons TD 6 lives here as plain files, so you can read
along, correct it, or wipe a part and watch it relearn. Three kinds, as in people:

| Kind | Question it answers | Where | Written by |
|---|---|---|---|
| Semantic | What do I know? | `semantic/` | Seeded from online guides; grows with lessons and research |
| Procedural | How do I do it? | `procedural/playbooks/` | Recorded automatically from every round played |
| Episodic | What happened? | `episodic/<game>/` | Recorded automatically, plus moments the agent chooses to keep |
| Account | What is true of this account? | `accounts/<name>/` | Unlocks, Monkey Knowledge, currencies, goals, per-account settings |

**[loading.md](loading.md) decides who reads what.** Every file stands there, with the kind of game that loads it (mode, difficulty, role) or the moment it is looked up. The code keeps to that page and a
game does not start when something on it is missing. `uv run btd6 brief --map Cubism --mode chimps` shows the result. Putting all this in order again is a skill of its own: [dreaming](procedural/skills/dreaming.md), with a record of each time in `dreams/`.

## Semantic

- `game-basics.md`, `bloons-and-rounds.md`, `towers.md`, `strategies.md`, `coop.md`: the
  reference shelf, researched from the Bloons Wiki, Ninja Kiwi and community guides, with
  sources and dates. The agent reads them with `recall`.
- `modes.md` (what is different on Easy, Hard, Impoppable, in CHIMPS and so on) and `economy.md` (buying cheaper, farms, Monkey Town): read by section, each by the games it holds for.
- **Tower knowledge, in two layers (core memory).** `towers-core.md` is the fundamental layer: one
  line per monkey (why and when it is built, go-to builds, the catch), the patch facts that change
  play, and the gotchas for an agent. It is loaded into the player's and reviewer's instructions every
  game, so it never depends on a `recall`. Underneath it, `towers-primary.md`, `towers-military.md`,
  `towers-magic.md` and `towers-support.md` give each monkey in depth: the crosspaths players pick and
  why, ranges, buffs, ratings and patch changes (v57.4); `towers-meta.md` covers patch state, tier
  lists, carries by stage, crosspath principles and threat answers. `recall Sniper` or
  `recall towers-military#Heli` returns one tower's section. When a patch lands, update the guides
  and then the core, in the same change.
- `heroes-in-game.md`: every owned hero's levels in the game's own words, read off the Heroes screen of
  this build (outranks `heroes.md` where they differ). `monkey-knowledge.md`: all 134 Monkey Knowledge
  points and which ones change prices, cash and what the agent sees.
- `towers.json`, `rounds.json`: the numbers (costs, tower XP to unlock, roles, round danger and cash) it reasons
  with. `rounds.json` also decides which rounds count as "danger rounds", where it thinks
  harder and trusts habits less.
- `lessons.jsonl` (source of truth) and `lessons.md` (readable): what it concluded from its
  own games. Each lesson counts how often later play confirmed or contradicted it. Lessons
  that keep being wrong fade out of the brief. `when` says in which kind of game a lesson holds ("easy", "long, not chimps"). Dreaming merges and retires them; a retired one keeps its number, its words and the reason.
- `research/`: notes from web lookups it made when stuck, with sources.

## Procedural

`skills/` holds how-to notes (UI safety, placing towers, upgrades, game flow, rewards, team goals) written by hand from play and Jack's coaching; read `skills/README.md`.

`builds/` holds every winning build: steps by round, what leaked and a picture of the board. The live player writes one
after each win and reads the two newest for a map before playing it again; see [builds/README.md](procedural/builds/README.md).

`playbooks/<map>__<difficulty>.json` holds every game as a run of steps: the board before
the round, the moves made, whether the round went clean. A **habit** is a move from a past
game that started from the exact same board on the same round. In `auto` mode the agent
replays a habit without thinking only when it has gone clean often enough
(`[autoplay]` in `config/btd6.toml`), and danger rounds need more proof. Any surprise sends
it back to thinking.

## Episodic

One folder per game: `game.json`, `rounds.jsonl` (plan, expectation, result, reward for
every round), `journal.md` (the story, good for reading along), `summary.md` (the post-game
review), `moments/` (screenshots it chose to keep, committed) and `shots/` (every
screenshot, kept local only).

## Trust and aging

The agent learns the way a player does: it reads guides, but its own experience counts more,
and both go stale when the game is patched.

- **Reference vs organic.** Files from research are reference notes, tagged with the game
  version and how much to trust the source. `lessons.*` is organic: learned from play.
  Confirmed organic lessons outrank reference notes; a reference claim that play contradicts
  becomes a lesson that says so.
- **Version and recency.** Every lesson records the game version it was learned on
  (`[game] version` in `config/btd6.toml`) and when play last confirmed or contradicted it.
  The brief shows both, and newer, confirmed lessons come first. After a patch, old lessons
  are kept but trusted less until play confirms them again.
- **Accounts.** `accounts/<name>/` holds what is true of one account only: unlocks, Monkey
  Knowledge, currencies, goals, settings. Account bonuses change cash and prices, so results
  on one account do not transfer one to one to another.

## Resetting

Delete `procedural/playbooks/` to make it forget its habits, `semantic/lessons.*` to make it
forget what it learned, or an `episodic/<game>/` folder to forget one game. The reference
files can be regenerated by asking an agent to redo the research.

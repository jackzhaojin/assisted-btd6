# One player with roles, and how co-op will work (2026-12-25)

Jack asked how to split things now that the solo player works (v0.1.0): a menu agent, a solo player and a co-op support player, or one agent with skills? He left the decision open ("just make a decision").
This is the decision, why, what is built and what is not. Research behind it: [other game agents](../../../knowledge/2026-12-25-game-agent-landscape.md), [splits and co-op partners](../../../knowledge/2026-12-25-agents-skills-coop-research.md).

## Decision

**Two agents, five roles.**

| Who | Does | Knows |
|---|---|---|
| Main session (Claude Code) | Start-up, menus, joining a match, choosing the role, research, records, code | `memory/procedural/skills/`, everything on demand |
| Live player (`btd6 live --role NAME`) | Plays one game in one open conversation | Only what its role reads: solo, bank, farmer, defender, teammate |

Why not one agent for everything: the main session's context is full of code, pictures and talk, and the player must answer in about a second. Why not a player per mode:
- Eyes, hands, pace and records are the same in every mode. On 2026-12-25 alone several faults were fixed in that shared part (life count, shield reading, waits, lesson saving).
- Both reports say the same: start with one agent and loadable knowledge; split by context, not by job title. Our 48,000 characters are far below the limits they name.
- Two roles that read alike are the known trap. Ours differ in what they may do and what they read: the bank reads 12,000 characters, the farmer 23,000, solo 42,000 (49,000 before the clean-up below).

A second agent may earn its place *after* a game, as a reviewer with fresh eyes. Not built; see below.

## What a role is

A file in [memory/procedural/roles/](../memory/procedural/roles/README.md): the orders it may give, what it reads, which lessons, and its job in plain words. It holds no spots and no build orders (rule 1; a test checks it).
The loop asks the role, so these are facts and not requests: a support role has no `start` and no `speed`; the engine never starts a round for it; its wins, lessons and episodes are stored apart from the solo ones.

New orders: `collect` (the mouse rests on farms and keeps moving a little), `send` (a fifth of the cash per press), `share above N` (a standing order: after every round pass on the rest).
New for the person: `btd6 tell hold` stops everything until `btd6 tell go`. Cash that arrives from the partner between rounds is noticed and told to the player.

## What we took from others

| Idea | From | Here |
|---|---|---|
| Judge old lessons after each game | COS-PLAY, AgenticSTS | Done. 72 lessons from 18 live games, exactly four each, and none ever judged. The review now says which lessons held or were wrong, and may add nothing |
| This map's lessons first | our own check | Done. About 195 lessons compete for 70 places; new ones pushed older map lessons out |
| Try a change on saved moments | AgenticSTS | Done: `scripts/ask_again.py` |
| Standing orders and a pause for the person | Mindcraft, SpireMate | Done: `share`, `collect`, `hold` |
| Be predictable, do what you said, give a taken spot up | Hanabi studies, PUBG Ally, BetterBTD | In the text of every co-op role |
| Never guess the partner | BetterBTD | Done: with several partners `send` wants a name |
| Agree on the job before round 1; few emojis, "yes" only after it is done; rate the partner | Hanabi, shared-kitchen study, PUBG Ally | In the [co-op checklist](../memory/procedural/skills/coop-session.md) |

Left for later: facts joined up in the look ("camo in two rounds, nothing on the left sees camo"), skills with a trigger, writing down an expectation, a reviewer agent.
Not for us: game state through a mod, skills as code, an agent that rewrites its own rules during play.

## The solo memory, cleaned up

The same day the lessons went from 255 to 75: many said the same thing after one game after another. Merged lessons carry the number of games behind them; the 238 old ones are retired with a reason, none deleted. `towers-core.md` went from
24,700 to 18,400 characters, with Jack's rules in one place and every tower line unchanged. Menu and event lessons got the scope `ui:...`, which the live player does not load.

Checked with `scripts/ask_again.py`'s method on eight saved moments of four won games (first look, and the look at round 27 or 28 after the conversation was renewed), old and new memory, two answers each: every answer was valid, the openings
were the same towers on the same spots, and the next purchase was the same in all eight. That says nothing broke at those moments; it does not say the player got better. No full game has been played with it yet.
Before the clean-up: tag `v0.1.0`.

## Tested, and not

- On a pretend game: a partner who starts rounds late and sends cash; sharing, holding, collecting, refused orders, separate records.
- With Claude, no game: one made-up co-op moment ("here is 5000, I hold the lanes, I need 4000 back before 28"), four roles, two answers each. All 36 orders were valid. The farmer bought a Marketplace and planned the
  repayment; the bank saw that it cannot farm and sent the money back; defender and teammate farmed and wrote the debt into their plan. One moment is a smoke test, not proof.
- **Never tried in a real co-op game:** all of it. Reading the co-op screen, whose ground is whose, the send button, closing the panel, whether a guest's Space does anything, joining by code (the engine cannot type one yet), emojis.

## Order from here

1. First evening: the bank role, `--watch` first, then for real. The checklist lists what to find out.
2. Farmer, once one send has worked both ways.
3. Emojis: open the tab on the agent's account and see what is there. The research says only emotes the account owns are shown; the agent never buys any.
4. Defender and teammate. For solo: Medium on Expert maps, because Easy cannot show progress any more.

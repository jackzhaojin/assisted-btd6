# Roles: what the live player is this time

There is one live player (`btd6 live`). A role tells it which job it has. Start one with `--role NAME`; without it the player is `solo`.

| Role | Job |
|---|---|
| [solo](solo.md) | Plays the whole game alone |
| [bank](bank.md) | Benjamin, nothing else; hands the money over |
| [farmer](farmer.md) | Turns cash into Marketplaces and sends the income back |
| [defender](defender.md) | Builds the defense with the partner's cash |
| [teammate](teammate.md) | Plays normally on half the income |

What each of them reads before a game stands in [../../loading.md](../../loading.md). From easy to hard, in the order to try them (Jack, 2026-12-25); bank, farmer and teammate have played with him since.

A role file has a header and a text:

- `about`: one line for people.
- `orders`: the orders this role may give. An order that is not listed is refused, whatever the player writes. A role without `start` never starts a round; that is the partner's.
- `lessons`: which lessons, by scope: `general`, `map`, `coop`, `tower:farm`. Left out, it gets what a solo game gets.
- The text: what the job is and how to judge it. **Never spots, build orders or "at round N buy X"** (AGENTS.md rule 1; a test checks this).

Co-op games keep their own records: builds as `coop-ROLE-...`, lessons with the scope `coop` or `coop:MAP`, episodes marked `live co-op ROLE`. The solo player never sees them.

What is not a role: menus, joining a match, the daily present, records and research. Those belong to the main session and its skills ([../skills/README.md](../skills/README.md)).

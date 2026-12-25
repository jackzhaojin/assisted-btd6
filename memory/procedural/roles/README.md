# Roles: what the live player is this time

There is one live player (`btd6 live`). A role tells it which job it has. Start one with `--role NAME`; without it the player is `solo`.

| Role | Job | Reads before the game |
|---|---|---|
| [solo](solo.md) | Plays the whole game alone | map notes, winning builds, past games, lessons, tower core |

A role file has a header and a text:

- `about`: one line for people.
- `orders`: the orders this role may give. An order that is not listed is refused, whatever the player writes. A role without `start` never starts a round; that is the partner's.
- `reads`: what it reads, in this order. `map`, `builds` (this role's own wins), `solo-builds`, `past`, `lessons`, `towers-core`, or a section of semantic memory as `file#Section` (write a space as `_`).
- `lessons`: which lessons, by scope: `general`, `map`, `coop`, `tower:farm`. Left out, it gets what a solo game gets.
- The text: what the job is and how to judge it. **Never spots, build orders or "at round N buy X"** (AGENTS.md rule 1; a test checks this).

Co-op games keep their own records: builds as `coop-ROLE-...`, lessons with the scope `coop` or `coop:MAP`, episodes marked `live co-op ROLE`. The solo player never sees them.

What is not a role: menus, joining a match, the daily present, records and research. Those belong to the main session and its skills ([../skills/README.md](../skills/README.md)).

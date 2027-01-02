# Loading: who reads what, and when

This page decides what is read before a game. The code reads these tables (`src/assisted_btd6/live/loading.py`) and stops the start of a game when something here does not exist. So it is the one place to change.
See what a game would get, and what is left out and why: `uv run btd6 brief --map Cubism --mode chimps` (add `--text` for every word).

## What is true in which game

| Game | Facts |
|---|---|
| easy | short, income, selling, knowledge, perks, normal rounds |
| medium | short, income, selling, knowledge, perks, normal rounds |
| hard | long, income, selling, knowledge, perks, normal rounds |
| impoppable | long, to 100, one life, income, selling, knowledge, perks, normal rounds |
| abr | long, income, selling, knowledge, perks |
| chimps | long, to 100, one life, normal rounds |

The name of the game is a fact too. So are the role (solo, bank, farmer, defender, teammate; `coop` for all but solo) and `capped` (a highest tier is set for this game).
`income`: farms, Monkey Town and the like work. `selling`: towers can be sold. `knowledge`: this account's Monkey Knowledge counts (prices, bonus cash, the shield of 25). `perks`: the season's perks are on.

## What a game reads, in this order

All conditions of a row must hold. `not X` and `X or Y` work too. `always` means every game.

| Shelf | Reads | When |
|---|---|---|
| This kind of game | modes#Easy | easy |
| This kind of game | modes#Medium | medium |
| This kind of game | modes#Hard | hard |
| This kind of game | modes#Impoppable | impoppable |
| This kind of game | modes#Alternate Bloons Rounds | abr |
| This kind of game | modes#CHIMPS | chimps |
| This account | perks#On now | perks |
| This account | goals#Abilities | solo or defender or teammate |
| This account | goals#Mermonkey | defender or teammate |
| This map | map | always |
| This map | builds | solo |
| This map | own builds | bank or farmer |
| This map | solo builds | defender or teammate |
| This map | past games | solo or teammate |
| Co-op | coop#Cash | coop |
| Co-op | coop#Ways to play together | coop |
| Co-op | coop#Map split | farmer or defender or teammate |
| Economy | economy#Cash by round | long, solo or farmer or teammate |
| Economy | economy#Cheaper | long, solo or defender or teammate |
| Economy | economy#Farms | long, income, solo or farmer |
| Economy | economy#Monkey Town | long, income, solo |
| Economy | economy#Collecting | income, not easy, solo or farmer |
| Economy | economy#Still to try | long, income, solo |
| Economy | economy#What our games showed | long, income, solo |
| Economy | towers-support#Banana Farm | farmer |
| Lessons | lessons | always |
| Towers | towers-core | solo or defender or teammate |

Lessons have conditions of their own (`when` in `semantic/lessons.jsonl`), in the same words.

## What the session reads (Claude at the menus, outside a game)

Shown by `uv run btd6 brief --role session`; the lessons about menus, goals and events come with it.

| Shelf | Reads | When |
|---|---|---|
| Starting | skills/starting-the-game | always |
| Menus | skills/ui-safety | always |
| Menus | skills/game-flow | always |
| Goals | goals | always |
| Goals | perks#About perks | always |
| Rewards | skills/rewards-and-crates | always |

## On the shelf, read when it is needed

Nothing here is loaded by itself. Every file of the memory must stand on this page, so that nothing is forgotten without a decision.

| File | Read it when |
|---|---|
| skills/README | looking for a skill |
| skills/engine-control | driving the game with single `btd6e` orders |
| skills/placing-towers | placing by hand, without the live player |
| skills/upgrades-and-abilities | upgrading by hand, without the live player |
| skills/coop-session | a co-op evening with Jack |
| skills/collection-event-expert-impoppable | Expert maps on Impoppable, or a round of event games |
| skills/team-goals | a new season or new goals |
| skills/unlocking-upgrades | a monkey is being leveled |
| skills/dreaming | putting the memory in order |
| roles/README | a role is changed or added |
| towers-primary, towers-military, towers-magic, towers-support | one tower in depth: `uv run python scripts/preflight.py bomb village` |
| towers-meta | tier lists and patch history |
| towers | the older overview of all towers |
| combos-and-theory | planning a build for a mode not played yet |
| heroes, heroes-in-game | choosing another hero |
| monkey-knowledge | a knowledge point is to be spent (Jack decides), or a price looks wrong |
| bloons-and-rounds, game-basics, strategies | a rule of the game is unclear |
| maps | another map than the one being played (that one's section is `map` above) |
| coop | a co-op question the sections above do not answer |
| profile | the account: what is unlocked, its history |

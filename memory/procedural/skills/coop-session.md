# Skill: a co-op session with Jack

The main session does this: it gets into Jack's match, starts the live player in a role, and keeps the records. Facts about co-op: [../../semantic/coop.md](../../semantic/coop.md).
Roles: [../roles/README.md](../roles/README.md). Private matches with Jack's own accounts only; never Quick Match (AGENTS.md rule 4).

**Status 2026-12-25: not done yet with the live player.** What is marked [not seen] has no picture. Look at each such screen first, one click at a time, and save a picture before building anything on it.

## Getting in
1. `uv run btd6e startup`. Both sides need the same game version.
2. Jack hosts a private match on the main account and gives the code in chat. The code goes into the game only: not into files, logs, episodes or commits (this repo is public).
3. Home > Play Social > Co-Op > Join Match > type the code > lobby: choose Benjamin, ready [not seen]. The engine has no way to type a code yet; Jack may have to do this step the first time.
4. Agree on the role before the first round.

## First evening: find these out, in this order, each with a picture
1. Does the reading still work: lives, cash, round, the green UPGRADES button, play state? Start with `btd6 live --role bank --watch`: it writes orders and carries none out.
2. Whose ground is it: the round signs with a letter or a player's colour, and what a refused spot looks like.
3. Who starts rounds and sets the speed. Do not press Space to find out while Jack is setting up; ask.
4. The coins tab: one `btd6e send --times 1 --keep 200`, then check both wallets. The button places are from one picture of 2026-11-02; the X that closes the panel has never been clicked.
5. Is Benjamin's round income his owner's alone? Read both wallets before and after a round's end.
6. The speech bubble tab: which emojis are there (one report says only those the account owns; the agent's account buys none), how long one stays on the other screen, where it appears. Then agree with Jack what five or six of them mean and write it into coop.md.

## During the game
- `btd6 tell "..."` passes Jack's words to the player. Until emojis work, that is how he talks to it: by chat to the main session.
- `btd6 tell hold` makes the player stop everything; `btd6 tell go` lets it go on.
- Few emojis, mostly answers: a yes only after the thing is done, one early warning, silence in hard rounds.
- Never press anything public in the lobby. Popups (level-up, event, reconnect) can cover the game in the middle of a round.
- The player says when cash arrives from the partner. It never starts a round and never changes the speed.

## Afterwards
- Ask Jack to rate the partner, 1 to 5: I could tell what it would do next. It did what it said. It left me something to do. I would play with it again.
- Win or lose: what the role was good for, what got in the way, how much cash moved each way. Lessons get the scope `coop` by themselves.

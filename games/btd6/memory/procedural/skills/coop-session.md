# Skill: a co-op session with Jack

The main session does this: it gets into Jack's match, starts the live player in a role, and keeps the records. Facts about co-op: [../../semantic/coop.md](../../semantic/coop.md).
Roles: [../roles/README.md](../roles/README.md). Private matches with Jack's own accounts only; never Quick Match (AGENTS.md rule 4).

**Status 2026-12-29: three Impoppable games won with Jack** (Infernal twice, Ship Capture). On the same wifi no code is needed: Home > Play Social > Join Match lists his lobby with GO.
What is marked [not seen] below was written before the first evening.

**Order of an evening:** `btd6e startup`, the season's goals and perks (starting-the-game.md), Join Match, in the lobby ask Jack for map, hero and role (he may change map and difficulty there until the last second), close the notices on the board,
start the player. **It then waits for Jack's word** (his emoji, or `btd6 tell` with words he said for THIS game; never a plan of the main session: on 2026-12-29 the player built from such words and bought a boat he did not want).

## Getting in
1. `uv run btd6e startup`. Both sides need the same game version.
2. Jack hosts a private match on the main account and gives the code in chat. The code goes into the game only: not into files, logs, episodes or commits (this repo is public).
3. `uv run python games/btd6/scripts/coop.py code CODE` goes Home > Play Social > Join Match (605,300) and types the code; "verified" means it read the same code back; else compare the field with the code
   on the picture. Then `games/btd6/scripts/coop.py go`. Tried on 2026-12-25 with made-up codes up to the filled field, four times, twice of them from the home screen with the final version; **GO has never been pressed**.
   A second code replaces the first. A wrong letter among O and 0, or I, 1 and L, passes the check: these look alike in the game's font. The Join Match screen also has "Show games on your local network" (82,828): when Jack hosts on the same network that may do without a code [not seen].
   The lobby after it: choose Benjamin, ready [not seen]. The engine opens only the Join Match tile on Play Social; Quick Match, Create Match and the events stay refused.
4. Agree on the role before the first round.

**Quick way, used on 2027-01-01:** Join Match lists his lobby below the code field; its GO! is at (951,537), the upper GO! (951,411) belongs to the code field. Nothing else to click: the game starts when the host is ready.
Then close the notice (718,632), `btd6e stop`, `btd6 live ... --role teammate`. After the win: Next (718,755), Home (511,692), and the join screen again; his next lobby was listed at once.
Ask for his plan in every new game ("same plan?"), he answers in chat. He may use the Mac himself at the same time: on that evening he changed the hero and placed him by hand.

## Hosting, and the week's Co-op Challenge (2026-12-31, worked at the first try)
1. Home > Play Social. CREATE MATCH makes a private lobby. The small CO-OP tile under it is the week's Co-op Challenge (new ones come Wednesday and Sunday); behind it RULES, CREATE MATCH, JOIN MATCH. QUICK MATCH is public and stays closed in the engine.
2. In the lobby the code stands in the middle (never write it down), the partner joins by himself on the same network. **PUBLIC opens the lobby to strangers: never press it.** READY is at (850,838); the game loads when both are ready.
3. The challenge sets map, mode, hero and limits for both: read RULES first and give them to the player with `--told` (that week: Lotus Island, Medium, rounds 3 to 60, hero Psi, middle paths only to tier 3, $2,300 each).
4. Player 1, the host, had the top half there. Close the "share cash" notice, then start the player with `--role teammate` and his words for this game.
5. The tile said "Complete" before the game although the season's goal stood at 0 of 1. **The win counted all the same.**
6. As the one who joins, no READY button showed: when the host is ready, the game starts by itself. Choose the hero before that (CHANGE HERO, (86,825)).

## First evening: find these out, in this order, each with a picture
1. Does the reading still work: lives, cash, round, the green UPGRADES button, play state? Start with `btd6 live --role bank --watch`: it writes orders and carries none out.
2. Whose ground is it: the round signs with a letter or a player's colour, and what a refused spot looks like.
3. Who starts rounds and sets the speed. Do not press Space to find out while Jack is setting up; ask.
4. The coins tab: one `btd6e send --times 1 --keep 200`, then check both wallets. The button places are from one picture of 2026-11-02; the X that closes the panel has never been clicked.
5. Is Benjamin's round income his owner's alone? Read both wallets before and after a round's end.
6. The speech bubble tab: which emojis are there (one report says only those the account owns; the agent's account buys none), how long one stays on the other screen, where it appears. Then agree with Jack what five or six of them mean and write it into coop.md.
7. How to stay together for the next game (what is known: "Several games in a row" in [coop.md](../../semantic/coop.md)). Jack thinks the two accounts are friends in the game (2026-12-25, not checked). So try an invite from Jack's lobby first: does it reach BTD6+? If not, the code.
   At the end of a game, a picture of both screens before anybody clicks: is there a Restart, and does it keep both in? Is the second lobby's code the same as the first? Never press Continue: it costs Monkey Money.

8. **New emojis (Jack may buy some, 2026-12-25): open the emoji tab first and compare it with the list in `engine/coop.py` (`EMOJIS`).** The player finds them by their place in the list, so one new emoji shifts others, and it would send the wrong ones.
   Then agree with Jack on what the new ones mean and write it into coop.md.

## During the game
- `btd6 tell "..."` passes Jack's words to the player. Until emojis work, that is how he talks to it: by chat to the main session.
- `btd6 tell hold` makes the player stop everything; `btd6 tell go` lets it go on.
- Few emojis, mostly answers: a yes only after the thing is done, one early warning, silence in hard rounds.
- Never press anything public in the lobby. Popups (level-up, event, reconnect) can cover the game in the middle of a round.
- The player says when cash arrives from the partner. It never starts a round and never changes the speed.

## Afterwards
- Ask Jack to rate the partner, 1 to 5: I could tell what it would do next. It did what it said. It left me something to do. I would play with it again.
- Win or lose: what the role was good for, what got in the way, how much cash moved each way. Lessons get the scope `coop` by themselves.

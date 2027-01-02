# Skill: unlocking a monkey's upgrades with experience

**Load this only when a monkey is being leveled** (Jack, 2026-12-29: "a completely different skill set ... we don't even need to load this unless we need to upgrade monkeys"). For a normal game with towers whose upgrades are all open it is not needed.
The live player does not do this; the main session does, with `games/btd6/scripts/unlock.py`.

## How it works
- A monkey that is new on the account can only be placed. Every upgrade must first be unlocked once, with tower experience (XP) that this monkey has earned in games. XP is no money: unlocking is free.
- After that the upgrade can be bought in every game with in-game cash as usual. So: unlock, then upgrade the ones that stand already (Jack: "so you can spend more money on this").
- **The sign: a flashing green arrow on the monkey's card in the shop** means that something can be unlocked. A greyed out upgrade in the panel means that it is still locked.
- XP comes at the end of every round, also while the page is open: a fixed pot per round, shared by the cash in each kind of tower, of both players in co-op (see [coop.md](../../semantic/coop.md)). So put as much of the money as possible into the one monkey, early,
  and late rounds pay most.

## Doing it in a running game
1. In a shop where the monkey was the last one chosen, the green UPGRADES button at the top right opens her page. The page: name and XP at the top, three rows (paths 1 to 3) of five upgrades. Green = can be unlocked now, blue = unlocked, dark or red = not yet, tier 5 looks like a coin.
2. Stop the live player (and `evening.py`), start `btd6e serve`.
3. `uv run python games/btd6/scripts/unlock.py open`, then `take 0-0-2 1-0-0 ...` in the order wanted (it reads price and XP, and presses only "Unlock for N XP"), then `close`.
4. `uv run btd6e stop`, start the live player with `--resume --told "..."` and say which upgrades are open now, and that the standing ones come first.
   The whole detour takes about 30 to 40 seconds. On Easy the rounds can run on meanwhile; on harder games do it between rounds with Auto Start off.
5. Again after about every seven or eight rounds, or when the green arrow shows.

From the menus: Home > MONKEYS > the class (Primary, Military, Magic, Support) > the monkey opens the same page.

**Which first:** all three tier 1 (about 150 XP each) at once. Then tier 2 of the path that suits the game, then its tier 3. For many of the same monkey, take what helps all of them (Mermonkey: 0-0-2, each gives the others range).

## Prices (XP)
From the page itself, and from towers.json where not seen: Mermonkey 1-0-0 160, 2-0-0 580, 3-0-0 2,800, 4-0-0 11,000; 0-1-0 150, 0-2-0 700, 0-3-0 2,500, 0-4-0 16,000; 0-0-1 150, 0-0-2 670, 0-0-3 3,000, 0-0-4 14,500. Tier 5: 52,000 to 70,000.

## First time (2026-12-29, co-op with Jack, Another Brick, Easy)
One quick game took the Mermonkey from 4 XP to all of tier 3 and Abyssal Warrior (4-0-0): 160 + 150 + 150 + 670 + 700 + 2,500 + 580 + 2,800 + 3,000 + 11,000 = 21,710 XP spent, 1,223 left. She had about $7,000 of the $9,200 both players spent.
XP on the page over the game: 794 in round 13, 1,659 around round 17, 6,232 around round 28, about 14,700 in round 38, 12,223 at the end after 6,380 more were spent. Jack's gold ($5,506) made it go that fast.
An order for a locked upgrade (`up mermonkey6 3` at 0-0-2) makes the game open this page by itself; the player was stuck on it once and goes back by itself since that evening.
Open next: 0-4-0 Arctic Knight 16,000, 0-0-4 Symphonic Resonance 14,500, 5-0-0 Lord of the Abyss 68,000. Jack wants more of this in solo games.

Purpose: how BTD6 co-op works (lobbies, map split, cash, lives, gifting) and what Ninja Kiwi's rules say about mods, bots, automation and multiple accounts.

Sources (retrieved 2026-11-01):
- https://www.bloonswiki.com/Co-op_(BTD6) (via search summaries; direct fetch blocked) - players, unlock, starting cash, income split, cash sending
- https://bloons.fandom.com/wiki/Co-Op_Mode_(BTD6) (via search summaries; older notes)
- https://www.bloonswiki.com/Monkey_Philanthropist and https://www.trueachievements.com/a325174/bill-greates-achievement (gifting achievements, via search summaries)
- https://steamcommunity.com/app/960090/discussions/0/4364628673432470010/ ("How to play Co-Op", May 2024)
- https://gamertweak.com/how-play-friends-btd6/amp/ (create/join private match with a code, via search summary)
- https://support.ninjakiwi.com/hc/en-us/articles/4429135549329-If-I-m-playing-Bloons-TD-6-can-I-play-co-op-with-someone-on-the-normal-version-of-the-game (official, via search summary)
- https://support.ninjakiwi.com/hc/en-us/articles/13527646104722-If-I-m-playing-Bloons-TD-6-on-console-can-I-play-co-op-with-someone-on-the-normal-version-of-the-game (official, via search summary)
- https://support.ninjakiwi.com/hc/en-us/articles/8174850681745-Account-Flagged-for-Hacking (official, via search summary; direct fetch returned 403)
- https://store.steampowered.com/eula/2876550_eula_0 (Ninja Kiwi Terms of Service, last updated 5 April 2024, fetched in full); older versions https://store.steampowered.com/eula/1276390_eula_0 (1 Sep 2021) and https://store.steampowered.com/eula/979060_eula_0 (15 Aug 2018); canonical page https://ninjakiwi.com/terms (did not render for the fetcher)
- https://www.bloonswiki.com/Hacker_flag and https://breezewiki.discard.no/bloons/wiki/Hacking (hacker flag details, via search summaries)
- https://en.wikipedia.org/wiki/Bloons_TD_6 (up to four players)
- https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=960090 (Ninja Kiwi's update notes in full, 89 posts from 2019 to 2026-12-01, retrieved 2026-12-25)
- https://btd6apk.com/btd6-coop-guide/ (third-party APK site, May 2026 - used only where it agrees with others; low confidence)

## Lobbies

- **2 to 4 players** per game. Co-op unlocks at player level 20 (added in v11.0). Players are numbered P1-P4 in join order.
- **Quick Match** = public matchmaking. **Private Match** = invite-only by code. Host flow (2023 guide): Play Social -> Co-Op box -> Create Match -> pick map and mode -> set Private -> copy the code and send it. Joiners: Join Match -> enter the code -> wait in the lobby. Code length/format unverified. This project only uses private lobbies with Jack's own accounts.
- **Cross-platform**: Ninja Kiwi support says BTD6+ and standard BTD6 can play quick and private co-op together when both run the latest version. BTD6 on console uses a separate system and cannot co-op with other platforms. PC and mobile play together per several guides.
- All players must be on the same game version (update both machines before a session).
- **Several games in a row, without a new code each time?** (researched 2026-12-25; "notes" = Ninja Kiwi's update notes, searched by keyword in Steam's news feed, 48.0 and small patches missing; not tried by us)
  - **A lobby still ends with its game.** No rematch, lasting lobby or fixed code in any notes up to 58.0; those of 58.0 (2026-12-01) still list "a proper co-op lobby system" as something they are thinking about. So a new lobby for each new map.
  - **But typing a code is not the only way in:** the host can invite friends straight from the lobby (notes 40.0, December 2023); a share link opens the lobby (25.0); "codeless" local matches for players on the same wifi (18.0, 2020).
    The two accounts must be friends in the game for an invite. Whether invites, links and the wifi list work between BTD6+ (Apple Arcade) and the normal game: not found.
  - **The end screens of co-op have Freeplay, Restart and Continue buttons** (notes 30.0, February 2022: a timer was added to them). After a loss, Restart may keep the group together on the same map; a wiki summary says that
    only those who press it move on [low]. By another wiki summary there is no Restart from the pause menu in co-op [medium]. Continue costs Monkey Money: the agent never presses it (rule 3).
  - Whether a code works twice: no source.
  - **Tried by us on 2026-12-25, BTD6+ on the Mac with the normal game on Jack's iPad, both on one wifi:** Join Match listed Jack's lobby by name with a GO! button, no code typed. After a defeat the host pressed Restart
    and both were back on the same map in the same game; the guest only gets a notice "Game restarted" with OK (718,608). So a lost game needs no new lobby. After a victory there is only Home, Review Map and Freeplay: a new game needs a new lobby. The two accounts are friends in the game (sign on the end screen).
- Community etiquette (Steam 2024): host waits for everyone to pick a hero; avoid powers and Insta Monkeys.

**Tower experience in co-op: one pot per round, shared by the cash of BOTH players** (asked by Jack, 2026-12-29). Every round gives a fixed amount of XP; a tower type gets the part of it that its cash is of all cash both players have in towers, and it goes
to the account of the player who owns the tower. Source: Blooncyclopedia's Co-op and Experience pages, read through search summaries [medium] (https://www.bloonswiki.com/Co-op_(BTD6), https://www.bloonswiki.com/Experience). Per round r: 20r+20 up to 20, 40(r-20)+420 up to 50,
90(r-50)+1620 after that; times 1.1, 1.2, 1.3 on Intermediate, Advanced, Expert maps.
Our own numbers fit [high]: rank XP rose by exactly 288,795 on Muddy Puddles = rounds 29 to 100 by this rule, times 1.3 (each player gets the whole rank XP). One Mermonkey ($360) placed in round 100 on Off the Coast got 4 XP: shared by both players' $765,315 the rule says 3.5, by the
agent's own $106,430 alone it would be 25.
**So a new tower levels far better alone:** a solo Easy game (rounds 1 to 40) holds 21,400 XP, 27,820 on an Expert map, and all of it goes to the towers of one player, by cash. In co-op it only pays with a large part of the money of both.

## Map split

- The map is divided into **per-player territories**; each map has its own boundaries. Usually only the owning player can place towers in an area, though some sections are shared (Steam 2024). Exact boundaries per map are unverified - the agent must read its own zone from the screen (placement is refused outside it).
- All players defend **one shared track**.

## Lives

- **Shared pool**: everyone loses lives together on a leak. One player's weak zone can lose the game for all.

## Cash

- **Separate wallets.** Each player has their own cash and buys their own towers.
- **Starting cash**: the mode's default minus $50 per player per the current wiki; older Fandom notes say -$100 for two players and -$50 per extra player. Sources disagree - read the HUD at game start. In Deflation, boss events and co-op daily challenges the starting cash is instead split evenly.
- **Income split**: cash from popping bloons and the end-of-round bonus are **split evenly** among players (a Steam comment describes 2-player income as alternating one dollar each). Income from your own Banana Farms, hero, Benjamin, Druid/Engineer income upgrades and similar goes **only to the owner**.
- **Double Cash** applies only to players who own it, after the split.
- **Leaving**: if a player leaves, their towers are handed to the remaining players.

### Sending and requesting cash
- Open the Co-op communication menu (button on the right side of the screen), then the cash/coin tab; each partner's name shows the amount that will be sent.
- Amount is not chosen freely (wiki): with **$500 or more you send 20% of your current cash** (rounded down); with **less than $100 you send everything**. For $100-$499 an older changelog says the lesser of your balance or $100 - unverified for current versions.
- You can also **request** cash from a partner. Sending is not available in Deflation.
- No cooldown or cap is documented beyond the 20% rule (unverified). Because only 20% goes per click, a big transfer takes several clicks (the "Bill Greates" achievement for sending $500,000 at once implies holding $2.5M).
- Achievement "Monkey Philanthropist": give $1,000,000 in total across co-op games.
- Unverified community claim: Monkey Knowledge activated by any player applies to everyone; hero XP is split between the heroes on screen.

### Seen in our own games (2026-12-25, Infernal on Impoppable)
- Two players on Fast Track started at round 29 with $3,650 each. The hero placed first comes with levels; sold and placed again he starts at level 1 and costs more.
- The send button gives 20% from $500 up, $100 from $499 to $100, and the whole rest below $100 (nine presses in a row, both wallets read). It takes quick taps: 13 in under two seconds emptied $2,715.
- The panel opens on the tab that was used last. After an emoji it shuts by itself.
- The other wallet follows about a second later; so does our own cash after buying something.
- The map split of Infernal is one shared zone (the four-coloured "A"): both may build everywhere.

### Three players (first time 2027-01-01, #Ouch and Sanctuary on Easy)
- The coin tab shows one row per partner, P1 above P2, each with the wallet and a send button of its own. We were P3 (yellow).
- **Share evenly when asked** (Jack: "give both of us equal money"): one press is a fifth of what is left, so the first press is worth more than the second. `pour above 0` does it by itself: every press goes to the one who has got least so far
  ($742 and $746 after six rounds). `send` does not work with two partners; use `pour`.
- Starting cash on Easy with Fast Track (round 10): $900 each. Pops pay each player a third, so about $50 to $90 a round comes in during rounds 10 to 25.
- Only the red P1 sign is watched for emojis; what P2 shows is not noticed.
- On Sanctuary a hero can stand on the stone ring in front of the basin at the top, about (620,230); it shifts sideways between rounds, but stays above the merge (Jack put him there).
- `say weapons` showed Benjamin on 2027-01-01: the emoji list has probably shifted. Open the tab and compare it with `EMOJIS` in `engine/coop.py` before the next game.
- Jack's tip: the abilities are on the keys 1 to 9 and 0, the first ten (`auto 1 2 10` works, 10 is the key 0).

### Emojis on the agent's account (seen 2026-12-25)
The speech bubble tab holds 30, three in a row, and scrolls. `say NAME`: fine more hi / ready well-done good-job / thanks sorry slow / afk gg freeplay / stop yes cool / think laugh happy / giggle dizzy cry /
camo lead ceramic / moab weapons money / farm dj benjamin. The bubble stands on the map beside a P2 sign for a few seconds. Agreed so far: `money` = I just sent you cash; `camo` `lead` `ceramic` `moab` = coming in a round or two;
`sorry` = I cannot. Jack on the first camo warning: "very good warning"; and he likes the positive ones. The agent sees Jack's emojis since that evening
(a bubble above the red P1 sign). **What Jack's mean** (proposed that evening, in use since the second game): **the skull (Jack, 2026-12-29) or `weapons`** = stop pouring, build defense and attack where it is weakest; `camo` `lead` `moab` = build against that; `farm` = build a farm;
`money` or `more` = send everything again; `stop` = stop building, only send money; `fine` = carry on; `thanks` `hi` `gg` = one back.

### Perks (seen 2026-12-25)
What the agent's account has is in [perks.md](../accounts/apple-arcade-plus/perks.md), which every player reads. In co-op the two players' perks add up. A tap on a perk may switch it off.

## Ways to play together (Jack, 2026-12-25)

Jack plays on the main account; the agent joins from its own. Four ways, from easy to hard:

**In a game to round 100, sell what only makes money by about round 95 or 96** (Jack, 2026-12-25), so that the cash is defense for the last rounds. In our first win the agent sold its four boats in rounds 94 to 96: $17,399.

**The agent spends nothing in a new game before Jack has said what he wants, by emoji or in words** (Jack, 2026-12-29, after a boat he had not asked for): no tower, no hero, no free Dart, no sending. The player gets this at its first look, and the engine refuses it too.

**Jack's Sub Energizer strategy (2026-12-29):** both heroes stand near the water and beside the track with room for a Submarine between them, and later that Sub, 5-0-0 (Energizer), gives both half as much experience again, so both can reach high levels, even 20. It is an expensive
tower (about $38,000 on Impoppable with the lower tiers), so its place must also be good for the game, not only for the experience. Best on Advanced maps, not Expert ones. Heroes: Etienne (camo sight for every tower on the map) and Obyn (always strong) together.
Jack places his hero first; the agent waits for it, then goes CLOSE to it.
**Rule (Jack, 2026-12-29): the two heroes stand close together, at most about 100 px apart; being in the Energizer's reach comes before seeing more track.** On Off the Coast Obyn stood 160 px from Etienne (765,345) and (893,440), and was barely in reach.

**Auto Start stays off on the agent's side in every co-op game** (Jack: so that he can switch his own off when he needs to). Jack starts the rounds.

1. **Bank:** place Benjamin and nothing else. By the wiki notes above, Benjamin's income goes only to his owner, so this only helps Jack if the cash is sent on (not checked in play).
2. **Farmer:** Jack sends cash, the agent turns it into Marketplaces and sends the income back.
3. **Defender:** Jack sends cash, the agent builds the defense. Harder: it has to fit what a person is doing.
4. **Teammate:** both play naturally. Each gets half of the shared income, which makes the game a lot harder without a common plan.

- **Sending cash is one of the strongest tools in co-op**, because cash can multiply in farms. Not in CHIMPS (Jack).
- Jack wants to talk with emojis in the game, both ways. Some emojis are bought with Trophies; Jack buys those, never the agent.
  On 2026-12-25 Jack bought some for the agent's account, and gave it a picture (green monkey with a jungle hat) and a banner of its own, so that he finds it at once. His plan for the first game:
  the agent hands over all its money, opens the emoji menu, learns which emojis it has, and then talks to him with them.
- The co-op panel (picture of 2026-11-02): a coins tab (each partner's cash, a send button, Request $) and a speech bubble tab beside it, which should hold the emojis (not opened yet).
- A round sign with a letter shows whose ground it is. On Tricky Tracks one four-coloured "A" stood in the middle: most likely everyone may build everywhere (read off a picture, not tried).
- One press sends 20%: three presses hand over 49% of the cash, five 67%, ten 89%.

## What can and cannot move between accounts

- **Only in-match cash** can be shared, and only during a co-op game.
- **Cannot be transferred**: Monkey Money, Trophies, Insta Monkeys, Powers, Monkey Knowledge, tower/hero unlocks, progress, or the account itself. Ninja Kiwi's Terms say virtual currency and items are usable only where obtained, have no cash value, and selling, exchanging or attempting to transfer them (or progress) can lead to suspension. Sharing, gifting, trading or selling a Ninja Kiwi login or game data is also prohibited.

## Ninja Kiwi rules: mods, bots, automation, multiple accounts

The game's own Steam terms page (app 960090) is dated 4 March 2025, seen on 2026-12-25 through a tool that summarizes; it still forbids autoplaying and botting. The quotes below are from the page read in November.

Terms of Service (5 April 2024 version):
- **Prohibited without Ninja Kiwi's written consent**: modifying, hacking, cheating, **autoplaying, botting**, data sniffing/capture, scraping, cloning accounts or characters. Doing so ends the license and can bring automated or manual **segregation** (separate matchmaking) or **suspension**. Promoting these activities in videos/streams is also prohibited.
- **Multiplayer, leaderboards and player-vs-player** must use legitimate, unmodified clients; modified activity there leads to segregation or suspension.
- Modified clients: the Terms say "use of modified clients is tolerated for private single player use" (and private co-op), but such use may still lead to automated segregation or suspension; appeals go through Ninja Kiwi's community management support request form.
- **Alternate accounts** must not be used to tamper with multiplayer (for example joining clans, parties or teams to block players or weaken their scores).
- No separate rule names "macros"; the closest wording is autoplaying/botting. A 2018 Battles-era forum thread asked about macros but did not load for verification.

Official support article "Account Flagged for Hacking" (summary via search):
- The anti-cheat can flag an account for third-party programs that edit the game, **any** mods (even cosmetic or speed mods such as 4x speed), or a pirated client.
- A flagged account loses Contested Territory, public co-op lobbies, online boss leaderboards and online race leaderboards. The article suggests a separate account for modding.

Community wiki on the flag ("hacker pool"):
- Flagged players are matched in co-op only with other flagged players, cannot enter competitive events, have profile stats reset and event scores removed. The flag is stored per game save. Only Ninja Kiwi support can remove it; false flags happen (often after extreme legitimate scores in races/boss events).

What this means for this project (interpretation, not legal advice):
- The agent does not modify the game client, so the anti-cheat flag (which targets modified/pirated clients) is not the main risk. The Terms still list **autoplaying and botting** as prohibited without written consent, and an AI that plays through screenshots and clicks plausibly falls under that wording.
- The project's own rules already keep it to solo play and private co-op with Jack's accounts, away from races, boss leaderboards, Contested Territory and public matchmaking - the areas Ninja Kiwi polices hardest. Asking Ninja Kiwi for written consent would remove the remaining ambiguity.

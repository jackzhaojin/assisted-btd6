# Capturing BTD6 game state (2026-11-01)

Research on how the agent can see the game more reliably than "Claude looks at a downscaled
screenshot". Written after the first real game on BTD6+ (Apple Arcade, macOS, window
1280x752, game area 1280x720 after the title bar) and with the Windows Steam build as the
other target. Today's mistakes, from `memory/episodic/2026-11-01-180606-monkey-meadow-medium/`:
a Glue Gunner placed instead of an Ace after the tower panel shifted, a misread upgrade
price, no way to tell whether a placement landed, a Supply Drop crate nearly lost, and no
idea of track geometry or tower range.

## Summary

Most of what went wrong today is perception that a model does not need to do. Cash, lives,
round, upgrade prices and the selected tower's name are fixed-font text in fixed places, so
local OCR (Apple Vision on the Mac, Windows.Media.Ocr on Windows, RapidOCR as a portable
fallback) plus a few calibrated templates can read them in tens to low hundreds of
milliseconds, deterministically, and every action can then be checked by arithmetic: a
placement or upgrade landed if cash dropped by the expected price, and the right tower
landed if the upgrade panel names it. Map geometry is the second big gap and it is already
solved by someone else: btd6-atlas (MIT, September 2026, patch 56.3) publishes every
map's track polylines, land, water, track and blocked polygons in game units, so after a
one-time pixel calibration the harness can draw the track and range circles for the agent
and compute coverage. The Ninja Kiwi Open Data API is the right source for account state
(unlocked towers and upgrades, Monkey Knowledge, heroes, insta monkeys, medals), but it says
nothing about a live match, and it does not cover the BTD6+ Apple Arcade save: Ninja Kiwi
says OAK tokens cannot be generated on Apple Arcade, and BTD6+ has no Ninja Kiwi account to
generate one elsewhere. Reading the game process through MelonLoader and BTD Mod Helper
would give exact state (cash, lives, towers with tiers and positions, bloons) on the Steam
build, but any mod can get the account flagged, so it belongs on an alt account at most,
ideally as a test oracle for the vision pipeline rather than as the agent's eyes. Other
game-playing agents point the same way: harnesses that turn pixels into text state, keep
their own registry of what was built, and verify every action beat ones that hand the model
raw frames.

## How to read the trust notes

- **high**: official docs (Ninja Kiwi, Apple, Anthropic), or code and endpoints read or
  probed directly on 2026-11-01.
- **medium**: a maintained open-source project, a paper, or a wiki page backed by game data;
  also official pages that blocked my fetcher and were read through search summaries.
- **low**: a one-person fan project, a forum or blog post, or an unconfirmed summary.
- **unverified**: not confirmed anywhere I could read; check on the real game.

## Ranked recommendations

| # | Option | What it gives | Effort | Reliability | Terms risk | BTD6+ Mac | Steam Windows |
|---|---|---|---|---|---|---|---|
| 1 | Local HUD and panel reading (OCR + templates) with arithmetic action checks | Cash, lives, round, upgrade prices, selected tower name as text; "did it land" by cash delta; wrong-tower detection | Medium (2-3 days) | High once calibrated per resolution | None (reads pixels like a person) | Yes (Apple Vision) | Yes (Windows.Media.Ocr or RapidOCR) |
| 2 | Map geometry layer: btd6-atlas export + pixel calibration + range math + placement probe | Track polyline with distance along track, water and blocked areas, range circles in pixels, coverage per candidate spot | Medium | High for map shape; pixel mapping needs one calibration per window size | None for the agent (data was exported by a third party with a mod) | Yes | Yes |
| 3 | Agent-facing state block + better image budget + marks on placed towers | Text state before each screenshot, numbered labels on placed towers, full-res crops of panels; uses Opus 5.5's high-res tier | Low (1 day) | High | None | Yes | Yes |
| 4 | Faster capture + mid-round watcher | ScreenCaptureKit / DXcam capture; reflex to hover crates (15 s lifetime), detect auto-started rounds and leaks as they happen | Medium | Medium (crate detection needs tuning) | None | Yes | Yes |
| 5 | Ninja Kiwi Open Data API (OAK) | Official account state: towers, upgrades, Monkey Knowledge, heroes, insta monkeys, powers, Monkey Money, map medals | Low (half a day) | High | None (official, intended use) | **No** (no OAK on Apple Arcade) | Yes |
| 6 | MelonLoader + BTD Mod Helper state bridge (local HTTP) | Exact cash, lives, towers with tiers and positions, bloons, round events | Medium-high, breaks on game updates | Very high while it works | **High**: any mod can flag the account; alt account only | **No** (App Store build cannot be modded) | Yes, on an alt account |
| 7 | Not recommended: generic UI parsers (OmniParser), external memory reading, decrypting the local save | Little beyond 1-3, or fragile and against the Terms | High | Low to medium | Medium to high | - | - |

Options 1 to 3 fix today's failures directly and work on both targets. Option 5 is small
and independent: do it as soon as the Steam account is in play. Option 6 is a research tool,
not the agent's eyes, and it should never run on Jack's main account.

## 1. Ninja Kiwi Open Data API

**What it is.** A public JSON API at `https://data.ninjakiwi.com` for BTD6 and Battles 2.
The live documentation page sits behind a Cloudflare browser check that my tools could not
pass, so the endpoint list below comes from the Wayback Machine snapshot of 2025-10-04, and
I probed the live endpoints with plain requests on 2026-11-01. [trust: high for the probes,
medium for the docs snapshot, which is a year old]

**BTD6 endpoints** (docs snapshot 2025-10-04):

- Events: `/btd6/events` (current boss, odyssey, CT and race events), `/btd6/races`,
  `/btd6/races/:raceID/leaderboard|metadata`, `/btd6/bosses`,
  `/btd6/bosses/:bossID/leaderboard/:type/:teamSize`, `/btd6/bosses/:bossID/metadata/:difficulty`,
  `/btd6/ct`, `/btd6/ct/:ctID/tiles`, `/btd6/ct/:ctID/leaderboard/player|team`,
  `/btd6/ct/:ctID/leaderboard/group/:groupID`, `/btd6/odyssey`,
  `/btd6/odyssey/:odysseyID/:difficulty[/maps]`.
- Challenges and user-made maps: `/btd6/challenges/filter/:filter`,
  `/btd6/challenges/challenge/:id`, `/btd6/maps/filter/:filter`, `/btd6/maps/map/:id`. The
  "maps" here are user-generated custom maps, not official map geometry.
- Players and teams: `/btd6/users/:userID`, `/btd6/save/:oakID`, `/btd6/guild/:guildID`.

**Account data** (the part that matters for assisted-btd6):

- `/btd6/save/:oakID` needs the player's OAK. Fields include `towerXP`, `acquiredUpgrades`
  (which upgrades are unlocked, so the agent never plans an XP-locked upgrade),
  `acquiredKnowledge` (each Monkey Knowledge node), `knowledgePoints`, `unlockedTowers`,
  `unlockedHeroes`, `unlockedSkins`, `primaryHero`, `instaTowers` (tier and count),
  `powers`, `powersPro`, `monkeyMoney`, `xp`, `rank`, `veteranXp`, `veteranRank`,
  `trophies`, `lifetimeTrophies`, `lifetimeTeamTrophies`, `achievementsClaimed`,
  `highestSeenRound`, `gamesPlayed`, `continuesUsed`, `collectionEventCratesOpened`,
  `trophyStoreItems`, `mapProgress` (completions per map, single and co-op, per difficulty
  and mode), `rogueLegends`, `quests`, plus daily challenge, race and odyssey counters.
  [trust: high, docs field list matches the field names parsed by the bloonspy library's
  `UserSave` model, read in its source]
- `/btd6/users/:userID` accepts an OAK or an encrypted player ID taken from a leaderboard.
  A live profile fetched 2026-11-01 had: `displayName`, `rank`, `veteranRank`,
  `achievements`, `followers`, `avatar`, `banner`, `mostExperiencedMonkey`, `bloonsPopped`,
  `gameplay` (games played and won, highest round including CHIMPS and Deflation, cash
  earned, co-op cash given, monkeys placed, abilities and powers used, insta collection and
  more), `stats` (abilities by name, heroes by name, paragons by name, upgrades by tier,
  towers sold, CT tiles), `heroesPlaced`, `towersPlaced`, boss badges, all medal maps
  (`_medalsSinglePlayer`, `_medalsMultiplayer`, `_medalsBoss`, `_medalsBossElite`,
  `_medalsRace`, `_medalsCTLocal`, `_medalsCTGlobal`) and an undocumented `seasonBadges`.
  [trust: high]
- `/btd6/guild/:guildID` returns a team's name, owner, member count, status and icons.
  Nothing in the docs covers social season or team event progress (today's "Dark Magic
  Club" goal). `seasonBadges` on the profile might relate; unverified.
- Nothing about a live match: no cash, lives, round, towers on the board or bloons. The API
  is account and event data only. [trust: high]

**OAK tokens.** Generated in game under profile management, "Open Data API". Valid 90
days; after a refresh or delete the old token stops working within about 15 minutes. Ninja
Kiwi says apps using an OAK get no extra private information beyond what other players can
already see in game. [trust: medium, the official support article "Open Data API" blocked
my fetcher and was read through search summaries]

**BTD6+ (Apple Arcade).** The same support article says OAK tokens cannot be generated on
Epic Games PC or Apple Arcade, and suggests generating one by logging into the Ninja Kiwi
account on another platform. That workaround does not help BTD6+: Ninja Kiwi's BTD6+ pages
say it has no cross-platform account syncing, the Ninja Kiwi account system is replaced by
iCloud saves (up to three local save slots), and the game data is completely separate from
the standard version. So the BTD6+ save behind `memory/accounts/apple-arcade-plus/` cannot be
read through `/btd6/save`. [trust: medium, two official statements combined; the inference
is mine] Unverified: whether BTD6+ hides the "Open Data API" button entirely (a 30-second
look in its profile screen settles it), and whether a BTD6+ player's public profile can be
reached through `/btd6/users/:id` from a leaderboard entry (and the project stays off
leaderboards anyway).

**Rate limits and caching.** The docs publish no numbers. Responses carry
`cache-control: public, max-age=300` (probed 2026-11-01), so data can be up to 5 minutes
stale. Third-party clients handle a rate-limit response as HTTP 403 with `Retry-After`
(bloonspy) or JSON `"reason": "Rate limit"` (BTD6-API-Explorer); bloonspy caps itself at
20 concurrent calls. One save fetch per game is far below any plausible limit. [trust:
medium for the client behavior, unverified for actual limits] Also unverified: how soon the
save endpoint reflects a just-finished game (it depends on when the game syncs to the cloud).

**Terms.** The docs page requires agreeing to the Ninja Kiwi Terms of Service and Privacy
Policy, says the API is still under development and may change, and invites people
building apps and bots to get in touch. The changelog shows steady additions (quests in the
save on 2025-09-01, Powers Pro on 2025-08-29, Rogue Legends on 2025-02-04) and warns that
newer keys can appear in the response body before the docs list them. Reading your own
account through your own OAK is exactly the intended use. [trust: high for the text in the
2025-10-04 snapshot]

## 2. Screen reading improvements

### Local OCR for the HUD and panels

Today the HUD is read by a small model (`hud.py`, `claude-haiku-5-5`) from a 1100-px
screenshot, and prices are read by the big model from a 1456-px view. Both lose small
digits. The HUD and upgrade panel are fixed-font white text with a dark outline in fixed
places, which is the easy case for OCR once the region is cropped at native resolution.

- **macOS: Apple Vision** (`VNRecognizeTextRequest`) through `pyobjc-framework-Vision`
  (13.0, 2026-10-30), or the `ocrmac` wrapper (1.0.1, 2026-01-08), which also exposes the
  LiveText engine on macOS 14+. ocrmac's README reports 131 ms (fast), 207 ms (accurate) and
  174 ms (LiveText) on its sample image; HUD crops are much smaller, so expect less
  (unverified). Useful knobs: recognition level, turning language correction off for
  numbers, region of interest. Returns text, confidence and bounding boxes. [trust: high
  for availability, medium for timings]
- **Windows: Windows.Media.Ocr** through PyWinRT (`winrt-Windows.Media.Ocr`, updated
  2026-10-31) or the small `winocr` wrapper (2024). Built into Windows 10 and 11, offline,
  uses installed language packs. [trust: high for availability; speed unverified]
- **Portable: RapidOCR** (3.10.0, 2026-10-08): PaddleOCR models converted to ONNX, runs on
  CPU on both platforms with `pip install rapidocr onnxruntime`. PaddleOCR itself (3.7.0,
  2026-06) is heavier. EasyOCR is what BloonsBench uses for the BTD5 HUD. [trust: high]
- **Tesseract is the weak choice for this font.** btd6farmer reads the round number with
  Tesseract only after a chain of preprocessing (gain division against a local maximum,
  3x upscale, Otsu threshold, flood-filling letter holes), read in its `ocr.py`. Griznah's
  btd6-auto also uses pytesseract for money. [trust: high that they needed it; whether
  Vision or WinRT need less on BTD6's font is unverified]
- **Digit templates as a fallback.** The HUD digits are one font at one size per
  resolution. Cutting the glyphs 0-9, `$` and `,` out of a calibration frame and matching
  them is deterministic, needs no OCR engine, and takes about a millisecond. Good as the
  cross-check when OCR confidence is low. [own design, unverified]

Plausibility checks make OCR safe to trust: cash between rounds only goes down by known
prices or up by known income; lives only go down (or up by known sources); the round goes
up by one. A reading that breaks these goes to the small model, and both readings get logged
so agreement can be measured over a few games.

### Template matching for buttons, icons and panels

OpenCV `matchTemplate` with `TM_CCOEFF_NORMED` and a threshold around 0.9 is what btd6farmer
uses for every menu and button (read in `recognition.py`). The lesson from JSpeleers'
BloonsTD6Bot (deprecated 2023) is that shipped template images go stale after game
updates. So capture templates locally during `btd6 calibrate` (as the play-button template
already is), keep them per machine and per game version, and match at the calibrated
resolution instead of multi-scale. [trust: high]

Targets worth a template: the idle play button (done), fast-forward state, the upgrade
panel frame (open or not, left or right side), the tier pips per path (current tiers
without OCR), the sell button, the defeat and victory dialogs, the round-100-style popups,
and the Supply Drop crate and banana sprites.

### Reading which tower is which

The Glue-for-Ace mistake came from clicking a tower icon in a panel that had scrolled. Two
fixes, both cheap:

- Place only through hotkeys (the harness already does; computer use by hand did not).
- After every placement, select the new tower and OCR the name at the top of its upgrade
  panel. A mismatch is reported to the agent immediately, before it builds on a wrong
  assumption. Reading the hovered shop icon's label would also work if the PC build shows
  one on hover (unverified).

### Did the action land?

The current check compares pixel change at the target and at the cursor rest point
(`game.place`), which cannot tell a tower from a projectile or a sparkle. Between rounds,
cash is a clean signal: OCR cash before and after; a placement landed if cash dropped by the
tower price (Medium price times the difficulty multiplier, rounded to $5, minus known
discounts, all in `memory/semantic/towers.json`); an upgrade landed if cash dropped by the
price shown on the panel, which also checks that price read. This needs the game paused
between rounds; today the account auto-started rounds, so Jack should turn Auto Start off
in settings (the agent never changes settings). [own design]

### Detecting the crate and other transient things

The Sniper's Supply Drop crate is worth $1,100 and lasts up to 15 seconds (Bloons wiki,
medium); on PC it is collected by moving the cursor over it (Jack's tip, high), which the
existing `sweep` action does. The problem is timing: the agent acts between rounds. A
watcher during the round (see option 4) can find the crate by frame differencing (a new
compact blob that did not move for half a second) confirmed by a template, and pass the
cursor over it. Monkey Farmers collect crates automatically too, which is a strategy
choice for the agent, not the harness.

### Frame differencing

Already used for round end. Worth extending to: round running vs paused (any motion on the
track), leak moments (lives digits changed), a crate appearing, and building a track
heatmap during early rounds (section 3). Compare color, not brightness, as `vision.py`
already does.

### Fast capture

- **macOS.** The harness shells out to `screencapture` for every frame. `mss` on macOS calls
  `CGWindowListCreateImage` (read in its `darwin.py`), which Apple marked obsoleted in the
  macOS 15 SDK in favor of ScreenCaptureKit. `SCScreenshotManager` (macOS 14+) captures a
  single window as an image; a persistent `SCStream` is the better fit for a 5-10 fps
  watcher (an Apple forums thread reports per-call screenshots lag when called very often).
  Python bindings: `pyobjc-framework-ScreenCaptureKit` 13.0 (2026-10-30). ScreenCaptureKit
  can also capture the game window while it is covered, which helps watching but not
  input, since BTD6+ ignores input unless frontmost. [trust: high for the API status,
  timings unverified]
- **Windows.** `mss` (GDI) is fine for between-round frames. For the watcher, DXcam
  (Desktop Duplication, 0.3.0 in 2026-03; its README benchmark shows about 239 fps against
  about 76 for mss on a 240 Hz screen, counting only new frames) or `windows-capture`
  (Windows Graphics Capture, 2.0.1 in 2026-08, captures one window). BetterCam has not had
  a release since 2023. Borderless or windowed mode avoids black frames from exclusive
  fullscreen (common knowledge, unverified for BTD6). [trust: medium]

### Overlays and how much image to send

- Claude works best when asked for absolute pixel coordinates on an image it receives
  unresized; small elements lose precision when the image is downscaled, and the fix is to
  crop the region of interest. Instructions placed before the screenshot improve click
  accuracy. [trust: high, Anthropic vision and computer-use docs]
- Opus 5.5 is on the high-resolution tier: up to 2,576 px on the long edge and 4,784 visual
  tokens (the standard tier is 1,568 and 1,568). The BTD6+ game area at Retina scale is
  2560x1440, which is exactly 4,784 tokens, so it fits without resizing. `view_width =
  1456` sends a standard-tier image to a high-res model. Sending full resolution costs about
  three times the tokens, so the better trade is a 1456-px overview plus native-resolution
  crops of the upgrade panel and HUD, or full resolution only for placement decisions.
  [trust: high, numbers computed with Anthropic's published resize rule]
- The labeled grid is the same idea as the coordinate overlay in the Claude Plays Pokemon
  harness, which returns a plain screenshot and an overlaid one together. Set-of-Mark
  prompting (Microsoft, 2023) numbers detected regions instead of using a grid; the useful
  version here is numbering the towers already placed (T1, T2...) from the harness's own
  board registry, so "upgrade T3 path 2" replaces "click F12 and hope". OmniParser
  (Microsoft, V2 in 2025) detects generic UI elements and is trained on apps and web pages,
  not game UIs; its fit for BTD6 is unverified and probably poor. [trust: medium]

## 3. Map geometry

### The data exists: btd6-atlas

`KyleDerZweite/btd6-atlas` (MIT, created 2026-09-25, last push 2026-10-28) publishes map
geometry for all 89 maps of patch 56.3 (Steam build 24829026), exported from real matches by
its own MelonLoader + Mod Helper mod, alongside Mod Helper's full "Export Game Data" catalog
(towers, upgrades, bloons, rounds). Each `atlas-maps/atlas-<MapId>-<time>.json` has, in game
units: `routes` (track polylines with ordered points; Dark Castle has 7 routes, the first
with 121 points), `entrances` and `exits`, `areas` with a `kind` (`land`, `track`, `water`,
`unplaceable`) and polygon rings, `blockers` (props that block placement) and `bounds`.
Monkey Meadow's internal id is `Tutorial` (confirmed in the game data's `MapDetails`, whose
sprite is `MapSelectMonkeyMeadowButton`); its export has one route of 682 points plus 5
track, 5 unplaceable and 1 land areas. [trust: medium, read directly, but a one-person,
one-star project; spot-check against a screenshot, and note the game is now about v57, so
reworked maps may drift]

Placement rules to model on top: track, water and unplaceable zones; a tower's footprint
(mostly circles) cannot overlap another tower or terrain it cannot stand on; land towers go
on water only via Pontoon-style upgrades. [trust: medium, Bloons wiki]

### Other sources, weaker

- **Wiki map images**: top-down art per map on the Bloons wiki. Good for a human, no
  geometry.
- **Color segmentation of the track**: tracks differ per map (dirt, stone, water, snow,
  seasonal skins), so a color mask is a per-map hand-tuned job. Not worth it given the
  atlas.
- **Learning the track by watching**: accumulate motion over the first rounds, threshold
  and thin it. The result is the real track in screen pixels, with direction from where
  bloons appear first. It needs no outside data and fits the "learn like a person" goal; it
  is also a good cross-check of the atlas calibration. [own design, unverified]
- **Placement probing**: while a tower is held on the cursor, its range circle turns red
  over spots where it cannot go (third-party guide on Nudge Mode, low). Hovering a candidate
  spot, reading the circle color, then clicking avoids refused placements, and a one-time
  sweep of the grid with a land tower and a water tower gives a placeability mask without
  any data. Moving a held tower places nothing; Esc drops it. Unverified on BTD6+.

### From game units to pixels

- Ranges are in game units: Dart Monkey base range 32 (Bloons wiki, medium), and the
  project already stores ranges in `memory/semantic/towers.json`.
- The visible playfield is roughly x in [-148, 148] and y in [-115, 115] game units,
  judging by the full-map land polygon in a custom-map mod (`Timotheeee/btd6_mods`, medium
  to low). Off-screen entrances and exits sit outside that, which is why the atlas bounds
  are larger (about 440 by 350 on average).
- The mapping to screen pixels is a scale and an offset per window size (plus a y flip if
  the game's y axis points up; unverified). Calibrate once instead of trusting constants:
  select a Dart Monkey, find its range circle (Hough circle or color mask), divide its
  radius in pixels by 32 to get the scale; then fit the offset by matching the atlas route
  to the motion heatmap or to a few clicked track points. Store it with the other
  calibration in `config/local.toml`.
- With that, the harness can draw what a person sees in their head: the track with distance
  markers (bloons enter at 0%, exit at 100%), blocked and water areas tinted, and range
  circles of placed towers and of a candidate placement, and it can answer "what share of
  the track is inside this tower's range from here" with simple geometry. That is
  information, not a decision, so it stays within "no scripted play".

## 4. Reading state from the game process (Steam Windows only, with risk)

**What is reachable.** BTD Mod Helper (`gurrenm3/BTD-Mod-Helper`, 3.6.10 on 2026-10-19,
"Updated for BTD6 v57.2") runs on MelonLoader (0.7.3 on 2026-05-14; Mod Helper's guide
asks for 0.6.1 or newer). Its `InGameExt` extensions, read in source, include
`IsInGame`, `GetMap`, `GetSimulation`, `GetGameModel`, `GetTowers(name)`,
`GetAllTowerToSim`, `GetBloons`, `GetAllBloonToSim`, `GetProjectiles`, `GetTowerManager`,
`GetAbilities`, `GetCash`, `GetHealth`, `GetMaxHealth`, `GetPoppedBloons` and
`GetTowerInventory`, alongside setters like `AddCash`, `SetCash`, `SetRound` and
`SpawnBloons` that a bridge must never expose. Mod Helper patches `Simulation.RoundStart`
and `RoundEnd`, which gives round events. Tower positions, tiers and targeting live on the
`Tower` objects; exact member names are unverified. [trust: high for the listed methods]

**The bridge pattern.** A small Mod Helper mod snapshots read-only state each frame or on
round events and serves it as JSON on `127.0.0.1` (an `HttpListener`), or writes a JSON file
the harness polls. Prior art: `Matthew-Zy/BTD6Machina` (C++ genetic algorithm, 2025-2026)
feeds its AI from JSON files written periodically by its own MelonLoader mod;
`Marenthyu/SCPI` (2021) runs `HttpListener` and a WebSocket client inside a BTD6 mod for a
Twitch integration; the btd6-atlas mod reads map geometry from a loaded match. I found no
maintained open-source "BTD6 state over HTTP for bots" mod (GitHub search, 2026-11-01).
[trust: medium]

**Terms and risk.** The Ninja Kiwi Terms of Service (5 April 2024) prohibit modifying the
game and autoplaying or botting without written consent (see `2026-11-01-design.md`).
Ninja Kiwi's support article "Account Flagged for Hacking" says the anti-cheat flags
accounts that use third-party programs that edit the game, pirated clients, or any mods,
even ones that do not change gameplay such as 4x speed; flagged accounts lose Contested
Territory, public co-op lobbies and online boss and race leaderboards, and Ninja Kiwi
suggests an alt account for mods. [trust: medium, official page read through search
summaries; the article date is not shown] Modded single-player use is commonly described as
tolerated, but that is fan wiki and forum talk (low), and a flag can still land.
Unverified: whether a flagged account can still join a private co-op lobby with Jack's
other accounts, which the co-op design depends on.

**BTD6+ cannot be modded.** It is a signed App Store app with iCloud saves; MelonLoader has
some macOS support in 0.7.x, but only for games you can modify on disk, which means the
Steam build. [trust: high for the App Store point; MelonLoader on the Steam Mac build of
BTD6 is unverified]

**Where it could still help.** On a Steam alt account, offline, the bridge is a perfect
oracle for testing options 1 to 3: record what the mod says next to what OCR and the agent
read, and measure the vision pipeline's error rate. That uses the mod to build the eyes,
not as the eyes, and keeps the main experiment honest. Still an option with risk, not a
recommendation.

**Not recommended.** External memory reading (Cheat Engine style) is a third-party program
touching the game, breaks every IL2CPP update and is arguably the same Terms problem.
Decrypting the local `Profile.save` (e.g. hemisemidemipresent's NKsku, last touched 2022)
gives only account data the Open Data API already provides officially.

## 5. How other LLM game agents capture state

- **Claude Plays Pokemon** (David Hershey, described on Latent Space, March 2025): game
  state read from memory into a short text description in every tool result; each action
  returns two screenshots, plain and with a coordinate overlay; a Navigator tool walks to
  a coordinate visible on screen; a knowledge base capped at about 8,000 tokens; history
  summarized about every 30 steps. Without explicit location text, Claude sometimes
  invented successful transitions; it misread screens (a doormat taken for a dialog box for
  hours) and struggled with relative positions. [trust: medium]
- **Gemini Plays Pokemon** (summary of the Gemini 2.5 report, June 2025): text extracted
  from RAM into context; the model played roughly as well without vision; a pathfinder
  tool; beyond about 100k tokens it repeated old actions; hallucinated goals persisted in
  its scratchpad and poisoned later play. [trust: medium]
- **Voyager** (Minecraft, 2023): no pixels at all; text state from the Mineflayer API, code
  as actions, a skill library and a self-verification step. [trust: high, well-known paper,
  not re-read for this note]
- **Cradle** (2024, ICML 2025): screenshots in, keyboard and mouse out, with information
  gathering, self-reflection, task inference and skill curation modules; it completed real
  missions in Red Dead Redemption 2. Shows screenshot-only can work, with heavy scaffolding.
  [trust: medium]
- **BALROG** (ICLR 2025): many models scored worse with image observations than with text
  descriptions of the same state; Claude 3.5 Sonnet held steady. [trust: medium]
- **VideoGameBench** (May 2025): raw frames only, no parsed state; the best model completed
  under 2% even with the game paused while thinking; failures included believing an
  interaction happened when it had not, which is today's "did the placement land" problem.
  [trust: medium]
- **lmgame-Bench** (May 2025, ICLR 2026): perception modules that turn the screen into
  symbolic or text state, plus memory and reflection modules, gave consistent gains over
  raw prompting. [trust: medium]
- **TowerMind** (January 2026): a tower defense benchmark offering pixel, text and
  structured observations; LLM agents trail human experts and are weak at checking their
  own plans. [trust: medium]
- **BloonsBench** (`cnqso/bloonsbench`, February to September 2026, BTD5 in Ruffle):
  screenshot plus EasyOCR for cash, lives and round; the harness keeps a registry of tower
  positions and upgrades and hands it to the model through a `status` tool "to avoid
  desyncs"; visual checks for round end and game over; OCR disagreement is a warning unless
  a sale makes the registry unknowable. Best run reached round 71; Claude Sonnet 4.6 reached
  59. The closest prior art to this project. [trust: high, read the README]

**Lessons that transfer.** Turn every deterministic part of the screen into text and give it
to the model next to the image. Keep a harness-owned registry of what was built and
reconcile it with what is seen, rather than asking the model to re-derive it each round.
Verify actions with checks the model cannot talk itself out of. Give coordinate overlays
and local tools (grid, zoom, a future coverage tool). Pause while thinking (BTD6 allows it,
so turn Auto Start off). Guard memory against hallucinated entries, which the
confirm-or-contradict lessons already do.

## 6. Existing BTD6 automation and AI projects

| Project | Last push | Vision | Placement | Round detection |
|---|---|---|---|---|
| `linus-jansson/btd6farmer` (33 stars) | 2024-02 | mss capture, OpenCV template matching at 0.9, Tesseract with heavy preprocessing | Gameplan JSON keyed by round, normalized coordinates | OCR of the round counter |
| `Griznah/btd6-auto` | 2026-01 | BetterCam capture, OpenCV, pytesseract for money | pyautogui; requires 1920x1080 fullscreen | Not stated |
| `JSpeleers/BloonsTD6Bot` (24 stars, deprecated) | 2023-10 | Fuzzy image matching | Scripted for one map | Image matching; templates broke on every game update |
| `piweiblen/BloonsPlayer` (13 stars) | 2024-07 | Screen scraping with OpenCV and scipy | TAS scripts; needs default hotkeys, Auto Start on, drag-and-drop placement | Script timing |
| `mosscomet/BTD6-Automation-Template` | 2026-03 | None to speak of | Ratio-scaled coordinates; dictionaries track placed towers and upgrade levels | Script timing |
| `Matthew-Zy/BTD6Machina` | 2026-08 | None: reads JSON from its own MelonLoader mod | Genetic algorithm | From the mod |
| `AntoineBrossard/BTD6-AI` | 2026-01 | Screen capture planned | PPO trained on a home-made simulation | Early stage |

[trust: high for what each README and source says; none were run]

What they share: all are scripted or search-based, none uses an LLM, and all that read the
screen depend on a fixed resolution, hand-cut templates and Tesseract. The useful bits are
btd6farmer's OCR preprocessing (if Tesseract is ever used), normalized coordinates (already
done via the grid), and the warning that templates must be re-captured after updates. No
BTD6-specific LLM agent turned up in searches; BloonsBench (BTD5) is the closest.

## Suggested next steps for assisted-btd6

1. **Local HUD and panel reader, with arithmetic action checks.** Add a `perception.py`
   (or `ocr.py`) with one backend per platform: Apple Vision via `pyobjc-framework-Vision`
   on macOS, `winrt-Windows.Media.Ocr` on Windows, RapidOCR as the fallback, and digit
   templates cut during `btd6 calibrate`. Add normalized regions to `config/btd6.toml` for
   cash, lives, round, the upgrade panel's tower name and the three path prices. Make a
   `LocalHudReader` the default `HudReader` and fall back to the Haiku reader only when OCR
   confidence is low or a value breaks the plausibility rules; log both readings to
   `rounds.jsonl` for the first few games. In `game.place` and `game.upgrade`, read cash
   before and after and report "landed" only when it dropped by the expected price; after a
   placement, select the tower and OCR its name, and report a mismatch as a failure with the
   name seen. Keep placement hotkey-only. Test with saved real frames under `tests/`.
2. **Map layer from btd6-atlas plus a calibration.** Pin a btd6-atlas commit and copy the
   map JSON for the maps in play (Monkey Meadow is `Tutorial`) into
   `memory/semantic/maps/` with source, patch and date. Extend `btd6 calibrate` to fit the
   game-units-to-pixels scale and offset (Dart Monkey range circle for scale, track points
   for offset) and save it in `config/local.toml`. Give the agent a `map` view (track with
   percent markers, water and blocked areas tinted, existing range circles) and a
   `coverage(tower, cell)` tool that returns the share of track length in range using the
   ranges in `towers.json`. Before clicking in `place`, hover the held tower and check the
   range circle is not red; verify that color on the real game first.
3. **A text state block, numbered towers, and the right image sizes.** Before each
   screenshot, give the agent a short text block: round, cash, lives, the board registry
   with ids (T1..Tn), tower type, tiers, cell and targeting, and the last action results.
   Draw the ids on the view. Keep the 1456-px overview but attach native-resolution crops
   of the upgrade panel whenever one is open, and allow a full 2560x1440 view (fits Opus
   5.5's high-res tier unresized) for placement decisions. Put instruction text before
   images.
4. **Capture that can watch, and a mid-round watcher.** On macOS, replace the
   `screencapture` subprocess with ScreenCaptureKit (`SCScreenshotManager` for single
   frames, an `SCStream` for watching); on Windows keep mss for single frames and add DXcam
   or windows-capture for the watcher. During `wait_round`, run at about 5 fps: detect a
   round that started on its own, record leak moments when lives change, and when a crate
   appears (motion blob confirmed by a crate template), pass the cursor over it with the
   existing `sweep`. Make crate collecting a reflex the agent switches on in its plan and
   log each pickup as a moment, so it stays the agent's choice. Ask Jack to turn Auto Start
   off on both accounts.
5. **Open Data API sync for the Steam account.** Add `btd6 account sync`: read the OAK from
   `config/local.toml` (git-ignored, never logged), fetch `/btd6/save/:oak` and
   `/btd6/users/:oak`, and write `memory/accounts/<account>/profile.md` plus a raw JSON
   copy: unlocked towers and upgrades, Monkey Knowledge nodes, heroes, insta monkeys,
   powers, Monkey Money, map medals. Run it before each session; remind Jack to refresh the
   OAK every 90 days. The BTD6+ account stays on the hand-read profile; confirm once in its
   profile screen that there is no Open Data API button.

Not done here: `knowledge/README.md` does not list this note yet.

## Sources

All accessed 2026-11-01 unless noted.

Ninja Kiwi and BTD6+

- Open Data API docs, Wayback snapshot of 2025-10-04: https://web.archive.org/web/20251004202836/https://data.ninjakiwi.com/ (live page behind a browser check)
- Live endpoints probed: https://data.ninjakiwi.com/btd6/races, /btd6/events, /btd6/bosses, /btd6/ct, /btd6/odyssey, /btd6/users/:id, /btd6/save/:oak
- Ninja Kiwi support, "Open Data API": https://support.ninjakiwi.com/hc/en-us/articles/13438499873937-Open-Data-API (via search summaries)
- Ninja Kiwi support, "Can I sync game data between the normal version of the game and Bloons TD 6+?": https://support.ninjakiwi.com/hc/en-us/articles/4429116405521
- Ninja Kiwi support, "What's the difference between Bloons TD 6+ and the normal version?": https://support.ninjakiwi.com/hc/en-us/articles/4429114666513
- Ninja Kiwi support, "Account Flagged for Hacking": https://support.ninjakiwi.com/hc/en-us/articles/8174850681745-Account-Flagged-for-Hacking (via search summaries)
- Bloons wiki, Bloons TD 6+: https://www.bloonswiki.com/Bloons_TD_6%2B
- Ninja Kiwi Terms of Service (5 April 2024): see `2026-11-01-design.md`
- bloonspy (Python client, 0.11.0 on 2026-04-14): https://github.com/SartoRiccardo/bloonspy
- BTD6-API-Explorer: https://github.com/HalfHydra/BTD6-API-Explorer

Screen reading and capture

- ocrmac: https://github.com/straussmaximilian/ocrmac
- PyObjC (Vision, ScreenCaptureKit 13.0): https://github.com/ronaldoussoren/pyobjc
- PyWinRT, winrt-Windows.Media.Ocr: https://github.com/pywinrt/pywinrt
- RapidOCR: https://github.com/RapidAI/RapidOCR
- PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- python-mss (`darwin.py` uses CGWindowListCreateImage): https://github.com/BoboTiG/python-mss
- CGWindowListCreateImage obsoleted in macOS 15: https://trac.macports.org/ticket/71136 and https://developer.apple.com/forums/thread/740493
- DXcam: https://github.com/ra1nty/DXcam
- windows-capture: https://github.com/NiiightmareXD/windows-capture
- Anthropic, vision and coordinates: https://platform.claude.com/docs/en/build-with-claude/vision and https://platform.claude.com/docs/en/build-with-claude/vision-coordinates
- Anthropic, computer use tool: https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool
- Set-of-Mark prompting: https://github.com/microsoft/SoM (arXiv 2310.11441)
- OmniParser: https://github.com/microsoft/OmniParser

Map geometry

- btd6-atlas (patch 56.3 exports, 2026-09-25): https://github.com/KyleDerZweite/btd6-atlas
- Custom map mod with map polygons: https://github.com/Timotheeee/btd6_mods
- Bloons wiki, Maps and Footprint: https://www.bloonswiki.com/Maps and https://www.bloonswiki.com/Footprint
- Bloons wiki, Dart Monkey stats: https://www.bloonswiki.com/Stats:Dart_Monkey_(BTD6)
- Bloons wiki, Supply Drop: https://www.bloonswiki.com/Supply_Drop_(BTD6)
- Nudge Mode guide (red range circle): https://bloon.games/what-is-nudge-mode-in-btd6-and-how-does-it-work

Modding

- BTD Mod Helper (3.6.10, 2026-10-19), `Extensions/InGameExt.cs`: https://github.com/gurrenm3/BTD-Mod-Helper
- Mod Helper wiki, BTD6 internal structure: https://doombubbles.github.io/BTD-Mod-Helper/wiki/BTD6-Internal-Structure
- MelonLoader releases: https://github.com/LavaGang/MelonLoader/releases
- SCPI: https://github.com/Marenthyu/SCPI
- BTD6Machina: https://github.com/Matthew-Zy/BTD6Machina
- NKsku: https://github.com/hemisemidemipresent/NKsku

Other agents

- Claude Plays Pokemon on Latent Space (March 2025): https://latent.space/reading/claude-plays-pokemon/
- Gemini Plays Pokemon case study (2025-06-17): https://www.dbreunig.com/2025/06/17/an-agentic-case-study-playing-pokémon-with-gemini.html
- Voyager: arXiv 2305.16291
- Cradle: https://arxiv.org/abs/2403.03186
- BALROG: https://arxiv.org/abs/2411.13543
- VideoGameBench: https://arxiv.org/abs/2505.18134
- lmgame-Bench: https://arxiv.org/abs/2505.15146
- TowerMind: https://arxiv.org/abs/2601.05899
- BloonsBench: https://github.com/cnqso/bloonsbench

BTD6 automation

- https://github.com/linus-jansson/btd6farmer
- https://github.com/Griznah/btd6-auto
- https://github.com/JSpeleers/BloonsTD6Bot
- https://github.com/piweiblen/BloonsPlayer
- https://github.com/mosscomet/BTD6-Automation-Template
- https://github.com/AntoineBrossard/BTD6-AI

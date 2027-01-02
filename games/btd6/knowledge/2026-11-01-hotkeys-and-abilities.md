# Hotkeys and abilities (2026-11-01)

Research for driving BTD6 by keyboard. Trust labels: **[3rd-party]** a fan or guide site read this session, **[wiki-snippet]** BloonsWiki text seen only as a search snippet (the wiki pages returned 402/403 to fetches, so no full tables), **[memory]** recalled from model knowledge, not checked this session. Treat **[memory]** numbers as a starting point and confirm in the in-game info panel. None of this was tested on the Apple Arcade Mac build yet.

## 1. Default keyboard shortcuts

Sources: magicgameworld.com/bloons-td-6-hotkeys (PC table), qnnit.com/bloons-td-6-hotkeys-steam-controls (PC list, says "October 2026"), BloonsWiki BTD6 page snippets, a Steam guide marked outdated.

| Action | Key | Source / trust |
|---|---|---|
| Hero | U | both 3rd-party sites agree |
| Dart, Boomerang, Bomb Shooter, Tack, Ice, Glue | Q W E R T Y | both agree |
| Sniper, Sub, Buccaneer, Ace, Heli, Mortar | Z X C V B N | both agree |
| Wizard, Super, Ninja, Alchemist, Druid | A S D F G | both agree |
| Banana Farm, Spike Factory, Village | H J K | both agree |
| Desperado, Mermonkey, Skywarden (newer towers) | no default key, bind yourself | [wiki-snippet]; any tower added after the lists were written is probably unbound too |
| Upgrade path 1 / 2 / 3 | , . / (also Numpad 1 2 3) | qnnit; magicgameworld prints them as `< > ?` which is the shifted form of the same keys |
| Sell selected | Backspace | both agree |
| Cycle target priority | Tab; Shift+Tab goes backwards | qnnit. Tab does not work for Mortar; Tab sets the Mortar target instead |
| Start round / toggle fast forward | Space | both agree |
| Pause or deselect tower | Escape | qnnit only (one source) |
| Place another of same tower | hold Shift while placing | both agree |
| Abilities 1 to 12 | 1 2 3 4 5 6 7 8 9 0 - = | qnnit + [wiki-snippet] |
| Powers | Shift+1 to Shift+= (qnnit) | magicgameworld lists powers on bare 1-9, which clashes with abilities. qnnit's Shift version is the consistent one. Irrelevant anyway: we never use powers |
| Cancel placement | not listed anywhere; assume Escape or right click, test it | unverified |

Notes that matter for us:
- qnnit says tower hotkeys only work if "click and drop" placement is selected in the pause menu (a setting; it is a mode choice, not a purchase, but check the project rule on settings changes before touching it).
- **Apple Arcade / mobile build difference [3rd-party, qnnit "Mobile Hotkeys (External Keyboard)"]:** on mobile with an external keyboard, 1 2 3 upgrade paths 1/2/3 (1 also upgrades the hero), and Backspace sells. That conflicts with the PC mapping where 1-0 are abilities. The Mac build is the iOS-derived BloonsTD6+, so it may follow the mobile table. This is the biggest open question: test first whether `,` `.` `/` or `1` `2` `3` upgrades, and whether 1-0 fire abilities.
- Rebinding: BloonsWiki says most hotkeys can be remapped in settings and the settings screen has a top-right button to restore defaults [wiki-snippet]. qnnit says all keys can be changed in the "Controls" tab under Options on the main menu. On Mac the tab name may differ; look for it in Settings.
- Hotkeys sometimes stop working after updates or focus loss; one fix reported is switching away and back to the game window [3rd-party, gosunoob]. Our harness already brings the window to the front first.
- No Mac-specific differences were found in any source. The Command key is not mentioned. Assume the same letter keys.

## 2. Activated abilities

Rules (BloonsWiki snippets [wiki-snippet]):
- Most abilities start with an initial cooldown of about 1/3 of the full cooldown. Income-only abilities and all Paragon abilities start with the full cooldown (income-only change in v8.0).
- Heroes unlock abilities at levels 3, 7 (some heroes) and 10. Tower abilities usually come from a tier 4 upgrade on path 2, upgraded at tier 5.
- Cooldown reducers: Global Ability Cooldowns (-3%), the 5xx Sub (anecdotal, about -20%), Monkey Knowledge (Ability Discipline -10% at hero level 10; Ability Mastery -30% on level 3 abilities at hero level 20), and hero level itself. Blastapopoulos slows ability cooldown rate in boss fights.
- Tech Bot is a paid power that auto-fires abilities. Do not use it.

### Heroes (names and levels from bloon.games, 2025-04, [3rd-party]; cooldowns mostly not found)

| Hero | Level 3 | Level 7 | Level 10 / other | Best use |
|---|---|---|---|---|
| Quincy | Rapid Shot (attack speed) | - | Arrow Storm | Storm clears dense mid-game waves |
| Gwendolin | Cocktail of Fire | - | Firestorm | Fire patch early; Firestorm for area denial and a fire buff |
| Striker Jones | Concussive Shell (stuns MOAB class) | - | Artillery Command (buffs Bomb Shooters and Mortars) | Stun a MOAB before it reaches the exit. 15 s duration, 45 s cooldown for Target Focus [wiki-snippet] |
| Obyn | Brambles | - | Wall of Trees | Brambles on a lane early; Wall to block and buff Druids |
| Churchill | Armor Piercing Shells | - | MOAB Barrage | Barrage on MOAB-class clumps |
| Benjamin | Biohack | - | Syphon Funding (income) | Syphon between rounds for cash (not in CHIMPS) |
| Ezili | Sacrificial Totem | Hex | - | Hex on a MOAB-class bloon |
| Pat Fusty | Rallying Roar (global buff, 8 s, 10 s at lvl 14) | - | Big Squeeze (not on BADs) | Roar when the lane is full; Squeeze one MOAB-class |
| Adora | Long Arm of Light | - | Ball of Light | Ball is aimable, strong vs big targets |
| Brickell | Naval Tactics | - | Mega Mine | Mega Mine on grouped high-HP bloons or bosses, best on water maps. "Blast Chain" was in the brief but not found in any source; not confirmed |
| Sauda | Leaping Sword | - | Sword Charge | Lane control, lead popping |
| Psi | Psychic Blast (area stun) | - | Psionic Scream | Scream locks down MOAB class |
| Etienne | Drone Swarm | - | UCAV | UCAV global damage vs clumps |
| Rosalia | Aerial Maneuvers | Kinetic Burst | Orbital Drop | Drop for area denial or buffing |
| Corvus | Contain (lvl 1), Pierce (lvl 4) | Consume (also listed Soul Harvest, 40 s at lvl 3, -0.5 s per level) | Redirect | Consume is single-target damage and mana |
| Geraldo | shop items, not cooldown abilities | | | Spend on his items, not account currency |

### Tower abilities [memory, cooldowns approximate, confirm in game]

| Tower | Ability (tier) | Approx cooldown | Effect and when to use |
|---|---|---|---|
| Monkey Village | Call to Arms (tier 4 on its first path, unverified) | 45 s, 15 s initial (v22 [wiki-snippet]) | Temporary attack speed boost to all towers in range; usable between rounds. Fire it when a big wave or MOAB arrives |
| Village | Homeland Defense (5xx path 3) | about 90 s | Boosts all towers globally. Use on hard rounds |
| Monkey Sub | Submerge (bought on sub path, 2xx-ish), Pre-Emptive Strike (4xx) | varies | Pre-Emptive Strike is a screen-wide strike on all-water maps |
| Buccaneer | Pirate Lord hook "Pirates MOAB takedown" | 30 s [wiki-snippet] | Hooks a MOAB-class bloon; does not affect BADs. Use on the strongest MOAB-class on screen |
| Monkey Ace | Spectre Bomb Run (x-x-4?), Carpet of Spikes | 20-60 s | Burst damage and pops. Use on dense blimp waves |
| Heli Pilot | Support Chinook Supply Crate (cash, 90 s [wiki-snippet]), Apache Prime Targeting | varies | Chinook crate is income: collect it. |
| Mortar | Shell Shock, Artillery Battery | 30-ish s | Stuns or damages in an area; use on clumped lanes |
| Dartling Gunner | Ray of Doom, BADS (Bloon Area Denial System) | 20-ish s | Kills lines of bloons; use on ceramic/MOAB lanes |
| Super Monkey | Sun Temple / Dark Knight / Legend of the Night ability | long | Temporary strong boost; save for rounds with high threat |
| Alchemist | Stronger Stimulant / Permanent Brew | about 20-40 s | Big attack speed buff on nearby towers. Use before MOAB waves |
| Banana Farm | Monkeyopolis (5xx), Banana Central | n/a | Mostly passive income; check for collect actions |
| Spike Factory | Spiked Mines / MOAB Shredder | short | Mine strike on lane; use when blimps leak |
| Engineer | Overclock, Ultraboost, Sentry Paragon | 30-ish s | Overclock buffs another tower; use on a strong tower during a hard wave |
| Wizard | Wizard Lord Phoenix ability, Archmage Wall of Fire, Prince of Darkness | | Fire/summon: use when a lane is clogged |
| Ninja | Sticky Bomb, Bloon Sabotage (5xx), Grandmaster Ninja | long | Bloon Sabotage slows all bloons: emergency use |
| Druid | Spirit of the Forest / Heart of Vengeance | long | Damage and heal; use when lives are dropping |
| Sniper | Supply Drop (cash), Elite Defender, Deadly Precision | Supply Drop is an income ability | Spam to collect cash when it is up |
| Ice Monkey | Absolute Zero (5xx) | | Freeze all bloons on screen briefly |
| Glue Gunner | Glue Strike | | Slows and corrodes all bloons on screen |
| Bomb Shooter | Pop and Awe | | Stuns blimps in an area |
| Tack Shooter | Super Maelstrom | | Short high-damage burst |
| Boomerang | Turbo Charge | | Attack speed boost for 10 s-ish |
| Dart | Super Monkey Fan Club | | Turns darts into super monkeys briefly |
| Mermonkey, Desperado, Engineer, Beast Handler | newer: various | | not researched |

The tower table is memory. Several tier paths above are guessed and flagged with "?": do not code anything from them. The reliable way to enumerate abilities is at runtime: abilities show as icons at the bottom left of the screen, and the harness can read them with vision.

### Paid powers (never used)
Road Spikes, MOAB Mine, Glue Trap, Camo Trap, Banana Farmer, Tech Bot, Energizing Totem, Pontoon, Portable Lake. Powers cost Monkey Money or earned power stock. The project rule is: do not use.

## 3. Number-key order and spamming

- Abilities are numbered from the bottom left of the screen, in the order the abilities appear in the bar [wiki-snippet]. A Steam guide (outdated) says "in the order you got the tower". So the order follows acquisition order (when the ability was unlocked), not tower placement coordinates. If you sell a tower, its icon disappears and the later ones shift down by one. That means the key for a given ability is not stable. Do not hardcode ability keys; read the bar or click the icon.
- Only 12 keys (1 to =). If more than 12 abilities exist, the extras are only reachable by clicking.
- Spamming: a Steam post says the key must be tapped repeatedly, not held [3rd-party]. Pressing an ability key while it is on cooldown does nothing, so it does not waste it; the risk is firing when it is not needed (for example a MOAB takedown on a lone red bloon). Strong abilities should wait for a target. Income abilities (Supply Drop, Syphon Funding, Chinook crate) are safe to fire every time they are ready. Some abilities (Bloon Solver-type, hooks) need a target on screen to be useful.
- Habit for the agent: after a round starts, check each ability icon for the ready state, fire income abilities when ready, and hold damage abilities for rounds that bring MOAB class or ceramic rushes.

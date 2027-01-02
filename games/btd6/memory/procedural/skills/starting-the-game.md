# Skill: starting the game (before the first game of a session)

Jack, 2026-12-25: every time we start, open the daily present and make sure a monkey is being unlocked. This is the session's job, not the live player's.

**One command does it:** `uv run btd6e startup`. It opens the game if it is closed, waits out the logos and the title, and then:

1. **Left present on Home, about (400,540): the daily reward. Always click it.** It glows when a gift is waiting and stands open once collected. Clicking it again does no harm: the
   panel then says CLAIMED and "Return in ... to claim your next reward" (it turns over about 7 pm US Eastern). In the holidays it is wrapped in gold with a red ribbon; at other times it is a chest.
2. **Middle present, about (690,610): the monkeys still to unlock.** The screen says "Select a monkey so pops go towards unlocking it!". The big one with SELECTED under it gets the pops; the
   others stand in a column on the left. The back arrow is at (65,48). Selecting is free. Never use a shop offer to unlock one.
3. It answers with what it collected, when the next gift comes, which monkey is selected and how many pops are left.

Read the answer:
- `selected: false`: no monkey is being unlocked. Pick one on that screen (the one with the most progress; if all are at zero, ask Jack), look, and check that it says SELECTED.
- `blocked`: a screen it does not know, for example news, an update or a new kind of gift. It has clicked nothing there. Look at the picture and decide.
- `locked`: the Mac's screen is locked. Nothing can be seen or pressed behind it, and only a person opens it, so the routine does not even open the game (met 2027-01-02, when Jack asked for a game from a phone).
  For games while Jack is away the screen has to stay on and unlocked from the start, and that is Jack's decision each time.

**While a Social Season runs, read its goals too, every time** (Jack, 2026-12-29: "always look for objectives, how you can accomplish"): `uv run python games/btd6/scripts/event.py goals` reads them (Home > the season's banner (850,60) > GOALS (720,720), back by the arrow (65,48)). It stops when a reward waits ("Team goal reached!", OK at (720,820)): look, then go on by hand; PERKS at (1331,805).
Write the open goals with their counters into the account's goals.md, which every player that builds reads, and choose map, role and towers so that the next goal gets done. A goal opens only after tier 1 of the one before,
and nothing counts toward a locked one. After a game read the counters again.

`startup` stops with "Expected the title" when a window lies over the START button; ChatGPT's Skydive launcher did that on 2026-12-29. Ask Jack to close it, or quit it when he says so.

Then: Auto Start off, Benjamin selected, game in a window at 1920 x 1200, `btd6e serve` running (engine-control.md), and on to the map
(collection-event-expert-impoppable.md while an event is on).

Tested 2026-12-25 from a closed game: 33 seconds, with the gift already collected. That day's gift itself (165 Monkey Money) was opened step by step with the same clicks; the command has not met a fresh gift yet.

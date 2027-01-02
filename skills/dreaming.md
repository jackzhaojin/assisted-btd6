# Skill: dreaming (putting a game's memory in order)

For any game: `memory/` below is `games/<id>/memory/`. The commands are those of BTD6, the first game that has needed it.

Jack, 2027-01-01: some memory compaction without playing, "like dreaming", so that the right things are remembered and loaded, and as "a more formal thing". Done without the game, at a quiet moment, on his word. About every 30 games, after a patch, or when a season ends.

## The steps

1. **Freeze what is there**, before the first change: commit, and keep what every kind of game reads now (`uv run btd6 brief --map M --difficulty D --mode X --text`, one file each, outside the repository). Without it nobody can tell later whether the dream helped.
2. **Look:** `uv run btd6 dream`. It lists faults (must be none), lessons new since the last dream, lessons that play contradicted, pairs that say nearly the same, and how much each kind of game reads.
3. **Read everything that is loaded**, all of it, with these questions:
   - Is it still true? A patch, a new season or a perk that ended can turn a well confirmed lesson into a wrong one. "Confirmed" says only that the game was won, not why.
   - Where does it hold? Easy prices do not belong in Impoppable, farms not in CHIMPS. Give it a condition (`when`) instead of a caveat.
   - Is it said twice, or does it contradict something else? Our own measured games win over sums, sums over guides. Settle it in one place and write down how.
   - Is something useful lying where nobody reads it?
4. **Change the lessons only through the store** (`LessonStore` in `games/btd6/src/btd6/memory/semantic.py`): `rewrite` keeps the old words in the notes, `limit` sets the condition, `retire` needs a reason that names where the knowledge went. Never delete a line and never reuse a number; the counts of a merged lesson go to the one that stays.
5. **Put a thing on the shelf it belongs to:** what is different in this kind of game: `semantic/modes.md`; cash: `semantic/economy.md`; one tower: its guide, and one line in `towers-core.md`; one map: `semantic/maps.md`; this account: `accounts/`; a belief play can confirm or contradict: a lesson; menus and the session's own work: a skill.
6. **Every file and section gets its row in [../../loading.md](../games/btd6/memory/loading.md)**, with its condition, or a place on the shelf list.
7. **Check:** `uv run btd6 dream` shows no faults, `uv run pytest` passes (`tests/test_loading.py` holds what each kind of game must and must not read).
8. **Regression** before anything else is changed: saved moments with the old and the new instructions (`games/btd6/scripts/ask_again.py --games ... --then`), then real games of kinds that were won before, compared with their old numbers.
9. **Write the dream down** in `memory/dreams/YYYY-MM-DD.md`: before and after in numbers, what was wrong, what was settled and how, what stays open.

## What not to do

- Do not shorten a reference guide only because it is long: what no game loads costs nothing.
- Do not change a lesson because of one game that went differently; that is what the counts are for.
- No dream while a game runs: the live player writes to the same lessons.

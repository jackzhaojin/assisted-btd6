# Skill: adding a game

A game is one folder. Deleting it removes the game; nothing outside needs to change.

```
games/<id>/
  game.toml        name, what it is, terms, engines, scenarios
  AGENTS.md        its own rules (and CLAUDE.md, a link to it); a small game needs none
  src/<id>/        its code; pack.py holds the PACK that game.toml names
  tests/           whole games on a pretend screen, mostly
  memory/          what a player reads, what it has learned (if it learns)
  knowledge/       research, dated
```

1. **Read its terms first** and write into `game.toml` what they say about automation and what follows from that here. Private play on own accounts only. If the answer is no, stop and ask Jack.
2. **Choose the engine:** a window on this Mac (`mac`), a web page (`browser`), or the game as an object in this program (`sim`). Something else: [adding-an-engine.md](adding-an-engine.md).
3. **Write its `Surface`** (`assisted_gaming.engines.Surface`): the size all points are given in, the keys that may be pressed, and `forbidden(frame, x, y)`, which names the word on screen that makes a press there cost money or enter a public mode.
   Test that one first, on real pictures of its shop, its defeat screen and its menus: it must refuse those and let every press of the player through ([example](../games/btd6/tests/test_surface.py)).
   **Words are not enough: a price may stand there as a bare number.** BTD6's hero page sells skins that way, and the first real game of 1.0 took that page for a running game (2027-01-02). Every game has to open each page with a price itself, keep a real picture of it as a test, and there allow
   only the few presses that are known to be free, instead of looking for words that cost money.
4. **Decide how it is played.** A game that waits for the player: give `play.turns.TurnPack` an object with `rules`, `look`, `do`, `over` and `outcome` ([example](../games/tinytowers/src/tinytowers/pack.py), about 150 lines). A game that runs on while the player thinks needs a loop of its own ([example](../games/btd6/src/btd6/live/player.py)).
5. **Orders are single short lines** that are either carried out or refused with a reason. The rules say what orders there are, never what to do with them: no build orders, no "in round 24 buy X".
6. **Measure the floor:** what random orders reach (`random_play` in `game.toml`), and that the game can be won at all.
7. **Research it** ([researching-a-game.md](researching-a-game.md)) and give each kind of game only what it can use.
8. Add its package to `pyproject.toml` (`[tool.hatch.build.targets.wheel]`), then `uv sync` and `uv run gaming list`.

When a second game needs something the first one has, move that piece to `src/assisted_gaming/`, not earlier.

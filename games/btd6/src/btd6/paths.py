"""The folders of this game."""

from assisted_gaming.paths import GAMES, data

GAME = GAMES / "btd6"
MEMORY = GAME / "memory"
RUNTIME = data("btd6")  # pictures, logs, the state of a running game: of this machine only
LIVE = RUNTIME / "live"

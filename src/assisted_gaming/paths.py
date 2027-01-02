"""Where things are. Everything that belongs to a machine and not to the repository lies under data/ (not committed)."""

from __future__ import annotations

from pathlib import Path


def _repo() -> Path:
    for folder in Path(__file__).resolve().parents:
        if (folder / "games").is_dir() and (folder / "pyproject.toml").is_file():
            return folder
    raise RuntimeError("assisted-gaming runs from its own checkout: no folder above this file has games/ and pyproject.toml")


REPO = _repo()
GAMES = REPO / "games"
DATA = REPO / "data"
STOP_FILE = DATA / "STOP"  # while this file exists, no engine sends any input


def data(*parts: str) -> Path:
    """A folder for what a run leaves behind, for example data("<game>", "live")."""
    return DATA.joinpath(*parts)

"""A small memory for tests: a loading page that asks only for what is put together for each game."""

from pathlib import Path


def small(root: Path) -> Path:
    root.mkdir(parents=True, exist_ok=True)
    (root / "loading.md").write_text("""# Loading

## What is true in which game

| Game | Facts |
|---|---|
| easy | short, income, selling, knowledge |
| hard | long, income, selling, knowledge |
| impoppable | long, income, selling, knowledge |
| chimps | long |

## What a game reads, in this order

| Shelf | Reads | When |
|---|---|---|
| This map | builds | solo |
| This map | past games | solo |
| Lessons | lessons | always |
""")
    return root

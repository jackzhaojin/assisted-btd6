# Skill: running a contest between models

```bash
uv run gaming bench tinytowers --minds opus,sonnet,terra --runs 2 --series 2027-01-02-first
```

plays every scenario twice with every mind, prints the table and keeps every game in `data/bench/`. `uv run gaming table --series NAME` shows it again; `uv run gaming publish --series NAME` adds the runs to [bench/results.jsonl](../bench/results.jsonl) and draws [bench/](../bench/README.md).

## What makes it fair

- **The same for everybody:** the same words, the same picture, the same seed, the same number of looks and orders, the same time for an answer. Only the mind changes. With a plan login the vendor's own harness comes along with the model, so a row is "this model in this harness at this effort", not the model alone.
- **They take turns** on every scenario, so a slow hour hits all of them.
- **Memory:** `--learned off` gives everybody the rules and the guides; `frozen` also what earlier games taught (lessons, builds, past games, map notes), read and never changed. In BTD6 that memory was written by Claude's games, so `frozen` favours Claude: say so, or show both. Even the guides have a few sentences that our play corrected.
- **Nobody plays under a false name:** the record keeps the model that was asked for and the one the server says answered (`player.answering`). If they differ, the run does not count for either.
- **One state of the code for a series:** commit first, then play, and change nothing until it is over. `commit` and `changed` in every record show it.
- **Void is not zero.** A login, a usage limit, an engine that could not act: the run is listed as void and not counted. A slow or senseless answer counts, because that is play.

## What the numbers can say

- The score is the share of a game that was done. It is never averaged over different games.
- **Few games prove little.** Five wins of five mean "more than 57 %", and ten of ten "more than 72 %". Where two ranges overlap, nobody has won yet; say that and not who was ahead. Play more games before a claim, not more scenarios after one.
- Decide the minds, scenarios and number of games before the first one, and publish all of a series or nothing of it. Every series has its own name.
- When the best ones all score near 100 %, the game is too easy to tell them apart. Say that, and make a harder scenario for a new series.
- A model may know a famous game from reading; Tiny Towers is ours and nobody has read about it. When its rules change, old runs cannot be compared with new ones: start a new series and say so.

## Real games

BTD6 takes part (`uv run gaming bench btd6 ...`), one game at a time, with the map opened by a session first. A scenario costs 5 to 25 minutes and the terms of the game ask for restraint: a handful of games for a question worth asking, not a ladder that runs every night.

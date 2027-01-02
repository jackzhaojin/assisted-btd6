# Skill: adding a mind (another harness)

A mind answers words and pictures with lines of text. It sees neither the game nor the engine, so a new one is one file in [src/assisted_gaming/minds/](../src/assisted_gaming/minds/base.py) and works with every game.

1. **Read the vendor's terms**: may a program drive this tool on a personal plan? Quote the sentence in `knowledge/`. Unclear means `allowed = false` and a `why` in [config/minds.toml](../config/minds.toml) until Jack decides.
2. **Find the open conversation.** One process or session for a whole game, text streamed as it is written, a picture with a question, a way to cut an answer off. Starting a program for every question costs two to three seconds each.
3. **Take its tools away:** no shell, no files, no web, no connectors, its own instructions replaced by ours, an empty folder to sit in. Otherwise it plays with help the others do not have, and reads 100,000 tokens of tools.
4. Fill in `Conversation` (`_send`, `_stop`, `_restart`, `_end`), or `ProcessMind` when the tool speaks JSON lines over its input and output. Report tokens as `new`, `cached` and `out`.
5. Write a pretend server with the same messages in `tests/stubs/`, add it to the `mind` fixture in [tests/test_minds.py](../tests/test_minds.py), and run that file; then once for real: `uv run pytest -m live`.
6. Names for its models go into `config/minds.toml`. Always ask for the normal speed; a faster tier that uses up more of a plan is Jack's to choose.

API keys never reach a mind (`plan_environment`); each runs on the login of its own tool.

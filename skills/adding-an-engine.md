# Skill: adding an engine

An engine is a pair of eyes and a pair of hands for one target, put together by `engines.build`, with the gate between them and whoever plays ([contract.py](../src/assisted_gaming/engines/contract.py)).

| Engine | Eyes | Hands | Can a person use the computer meanwhile? |
|---|---|---|---|
| [mac](../src/assisted_gaming/engines/mac/core.py) | the game's window, also when covered | the real mouse and keyboard | no: it waits whenever somebody touches them |
| [browser](../src/assisted_gaming/engines/browser.py) | the page | the page's own mouse and keys | yes |
| [sim](../src/assisted_gaming/engines/sim.py) | the game draws itself | method calls | yes |

1. Write one file with a class for `Eyes` and one for `Hands`, both with the same `target`, and a function `open_...(surface)` that ends in `build(...)`.
2. Hands that share the person's pointer or focus need their own gate on top: the person has been quiet, the game is in front and not covered, no modifier is held ([mac/gate.py](../src/assisted_gaming/engines/mac/gate.py)). Hands with a channel of their own do not.
3. Add it to the `device` fixture in [tests/test_engines.py](../tests/test_engines.py) with a pretend device and run that file. It must pass unchanged: what is done arrives where it was meant, nothing passes that may not, `data/STOP` stops everything.
4. Look at the parts already here: eyes and hands can be mixed (the picture from one tool, the taps through another) as long as they belong to the same target.

**Next in line** (research: [engines](../knowledge/2027-01-02-engines.md)): Android through the official emulator, with its own screen and touch, so the laptop stays free. Things to settle then: touch has no hover, so placing something by feeling for a legal spot needs a finger that is held down; a picture stream that sends nothing when nothing changes is not broken;
BTD6+ from Apple Arcade does not share its progress with the Android version.

Not wanted: anything that hides from a game that it is automated, or that makes input look human on purpose.

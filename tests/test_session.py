"""The whole loop with a scripted brain: think, play, feel, remember, then play from habit."""

from assisted_btd6.agent.brain import Thought
from assisted_btd6.console import Console
from assisted_btd6.models import Hud
from assisted_btd6.session import Session
from assisted_btd6.testing import WorldHud


class ScriptedBrain:
    def __init__(self, world, script):
        self.world = world
        self.script = script
        self.thought_rounds = []
        self.reviews = 0

    async def think(self, brief, images, hands, careful):
        self.thought_rounds.append(hands.round_no)
        hands.look()
        for step in self.script.get(hands.round_no, []):
            step(hands)
        hud = self.world.hud()
        return Thought(hud=hud, reflection="", plan="scripted", expectation="clean", confidence=0.8, start_round=True)

    async def review(self, record, hands, research):
        self.reviews += 1
        hands.remember("One dart at H4 holds the first rounds.", "map:test-map", "do")
        return {"story": "Short test game.", "worked": ["dart"], "failed": [], "next_time": ["more darts"]}

    async def restart(self, hands):
        self.world.reset()
        return {"ready": True, "round": 1, "note": ""}


def make(settings, game, world, memory, brain, mode, **kw):
    return Session(settings, game, brain, WorldHud(world), memory, Console(quiet=True),
                   map_name="Test Map", difficulty="medium", mode=mode, **kw)


async def test_think_then_habit(settings, game, world, memory):
    brain = ScriptedBrain(world, {1: [lambda h: h.place("dart", "H4")]})
    results = await make(settings, game, world, memory, brain, "think", max_rounds=3).run()
    assert results == ["stopped"]
    assert brain.thought_rounds == [1, 2, 3] and brain.reviews == 1

    ep_dir = next(memory.episodic.dir.iterdir())
    rounds = [r for r in (ep_dir / "rounds.jsonl").read_text().splitlines()]
    assert len(rounds) == 3
    journal = (ep_dir / "journal.md").read_text()
    assert "Round 1 (thinking)" in journal and "place dart@H4" in journal
    assert "Leaked 1 lives" in journal  # round 3 outgrew one dart
    assert (ep_dir / "summary.md").exists()
    assert len(list((ep_dir / "shots").glob("*.jpg"))) >= 7
    assert memory.semantic.lessons.items[0].text.startswith("One dart")

    # Second game from the same board: rounds 1 and 2 went clean before, so they are habits.
    world.reset()
    brain2 = ScriptedBrain(world, {})
    await make(settings, game, world, memory, brain2, "auto", max_rounds=3).run()
    assert brain2.thought_rounds == [3]  # round 3 leaked last time, so it thinks again
    assert len(world.towers) == 1


async def test_defeat_reviews_and_restarts(settings, game, world, memory):
    world.lives = 1
    brain = ScriptedBrain(world, {})
    results = await make(settings, game, world, memory, brain, "think", games=2, max_rounds=1).run()
    assert results[0] == "defeat"
    assert brain.reviews == 2
    games = memory.episodic.games()
    assert games[0]["result"] == "defeat"

"""A play session: rounds of deliberate thinking or habit, feeling the result of each, and a
review after every game. Several games in a row is how it learns: lose, review, restart."""

from __future__ import annotations

import asyncio
from dataclasses import dataclass, field
from typing import Any

from PIL import Image

from .agent.brain import Brain, Thought
from .agent.hands import Hands
from .config import AutoplayCfg, Settings
from .console import Console
from .game import Btd6
from .hud import HudReader
from .memory import Episode, Habit, Memory, slug
from .models import Board, Hud
from .rewards import Feeling, feel


@dataclass
class LastRound:
    round_no: int
    mode: str
    expectation: str
    feeling: Feeling
    before: Hud
    after: Hud
    frames: list[Image.Image] = field(default_factory=list)


def should_autoplay(mode: str, habit: Habit | None, danger: bool, last: LastRound | None,
                    cfg: AutoplayCfg, team_waiting: bool = False) -> tuple[bool, str]:
    """Play from habit only when confident it goes well; anything unusual means think."""
    if mode != "auto":
        return False, "think mode"
    if team_waiting:
        return False, "a teammate is waiting on an answer"
    if habit is None:
        return False, "no habit from this board and round, new territory"
    if last is not None and not last.feeling.clean:
        return False, "last round was not clean"
    need = cfg.min_clean_danger if danger else cfg.min_clean
    if habit.clean < need:
        return False, f"this move went clean {habit.clean}x, {'a danger round ' if danger else ''}needs {need}"
    if habit.confidence < cfg.min_confidence:
        return False, f"confidence {habit.confidence:.2f} is below {cfg.min_confidence}"
    return True, f"went clean {habit.clean}/{habit.attempts} before"


class Session:
    def __init__(self, settings: Settings, game: Btd6, brain: Brain, hud: HudReader, memory: Memory,
                 console: Console, *, map_name: str, difficulty: str, mode: str = "think",
                 games: int = 1, max_rounds: int | None = None, coop=None, player: str | None = None):
        self.s = settings
        self.game = game
        self.brain = brain
        self.hud = hud
        self.memory = memory
        self.console = console
        self.map = map_name
        self.difficulty = difficulty
        self.mode = mode
        self.games = games
        self.max_rounds = max_rounds
        self.coop = coop
        self.player = player

    async def run(self) -> list[str]:
        results = []
        for n in range(self.games):
            result, hands = await self.play_game()
            results.append(result)
            if result not in ("victory", "defeat") or n == self.games - 1:
                break
            self.console.say("Back to round 1 for another try.")
            answer = await self.brain.restart(hands)
            if not answer.get("ready"):
                self.console.warn(f"Could not restart: {answer.get('note')}")
                break
        return results

    async def play_game(self) -> tuple[str, Hands]:
        ep = Episode.start(self.memory.episodic.dir, self.map, self.difficulty, self.mode, self.player)
        board = Board()
        hands = Hands(self.game, self.memory, board, map_name=self.map, difficulty=self.difficulty,
                      episode=ep, coop=self.coop, on_action=self.console.action)
        frame = await asyncio.to_thread(self.game.frame)
        ep.shot("r000-start", frame)
        hud = await self.hud.read(frame)
        self.console.game_start(self.map, self.difficulty, self.mode, hud)
        round_no = hud.round or 1
        prev_after = hud
        last: LastRound | None = None
        result, played = "stopped", 0

        if hud.screen != "between_rounds":
            self.console.warn(f"Expected a game between rounds, saw {hud.screen}; stopping before acting.")
            ep.journal(f"Stopped before acting: initial screen was {hud.screen}.")
            ep.finish("stuck", hud.round)
            return "stuck", hands

        while True:
            semantic = self.memory.semantic
            board_before = board.signature()
            danger = semantic.is_danger(round_no)
            hands.begin_round(round_no)
            habit = self.memory.procedural.habit(self.map, self.difficulty, round_no, board_before, exclude_game=ep.id)
            team_waiting = bool(self.coop and self.coop.waiting_on(self.player))
            auto, why = should_autoplay(self.mode, habit, danger, last, self.s.autoplay, team_waiting)
            mode_used, thought, auto_note = "think", None, ""

            if auto and habit:
                self.console.round_header(round_no, danger, "habit", why)
                if await self._autoplay(habit, hands):
                    mode_used = "auto"
                else:
                    auto_note = "Autoplay tried the usual move and it did not go as planned: " + "; ".join(hands.failures)
                    self.console.warn("Habit broke, switching to thinking.")
            if mode_used == "think":
                if not auto:
                    self.console.round_header(round_no, danger, "think", why)
                brief = self._brief(round_no, board, habit, last, auto_note, ep)
                careful = danger or (last is not None and not last.feeling.clean)
                images = last.frames[-2:] if last and not last.feeling.clean else []
                thought = await self.brain.think(brief, images, hands, careful)
                self.console.thought(thought)
                if thought.hud.screen in ("victory", "defeat"):
                    result = thought.hud.screen
                    break
                if not thought.start_round:
                    result = "stopped"
                    if thought.note_to_human:
                        self.console.warn(thought.note_to_human)
                    break

            before = Hud(
                screen="between_rounds",
                round=round_no,
                cash=(thought.hud.cash if thought and thought.hud.cash is not None else prev_after.cash),
                lives=prev_after.lives if prev_after.lives is not None else (thought.hud.lives if thought else None),
            )
            ready_frame = await asyncio.to_thread(self.game.frame)
            ep.shot(f"r{round_no:03d}-ready", ready_frame)
            ready = await self.hud.read(ready_frame)
            idle = self.game.is_idle(ready_frame)
            if ready.screen != "between_rounds" or idle is not True:
                result = "stuck"
                reason = f"screen={ready.screen}, idle button={idle}"
                self.console.warn(f"Cannot verify that the game is ready ({reason}); not pressing play.")
                ep.journal(f"Stopped before round {round_no}: cannot verify readiness ({reason}).")
                break
            self.game.start_round()
            watch = await asyncio.to_thread(self.game.wait_round)
            if not watch.started:
                result = "stuck"
                self.console.warn("The round did not start; stopping rather than retrying an uncertain board.")
                ep.journal(f"Stopped during round {round_no}: play did not start ({watch.how}).")
                break
            end = await asyncio.to_thread(self.game.frame)
            for i, f in enumerate(watch.frames):
                ep.shot(f"r{round_no:03d}-mid{i + 1}", f)
            ep.shot(f"r{round_no:03d}-end", end)
            after = await self.hud.read(end)
            if not watch.ended or after.screen not in ("between_rounds", "victory", "defeat"):
                result = "stuck"
                reason = f"watch={watch.how}, screen={after.screen}"
                self.console.warn(f"Round outcome is uncertain ({reason}); stopping without learning a habit.")
                ep.journal(f"Stopped during round {round_no}: outcome uncertain ({reason}).")
                break
            feeling = feel(before, after)
            self.console.feeling(round_no, feeling, watch.seconds)

            self.memory.procedural.record(
                ep.id, self.map, self.difficulty, round_no=round_no, board_before=board_before,
                actions=hands.actions, clean=feeling.clean, lives_lost=feeling.lives_lost, mode=mode_used,
            )
            ep.log_round({
                "round": round_no,
                "mode": mode_used,
                "danger": danger,
                "board_before": board_before,
                "actions": [a.signature() for a in hands.actions],
                "failed_actions": hands.failures,
                "habit": habit.describe() if habit else None,
                "reflection": thought.reflection if thought else "",
                "plan": thought.plan if thought else f"habit: {habit.describe() if habit else ''}",
                "expectation": thought.expectation if thought else "same as the last times: clean",
                "confidence": thought.confidence if thought else (habit.confidence if habit else None),
                "before": before.__dict__,
                "after": after.__dict__,
                "outcome": feeling.outcome,
                "reward": feeling.reward,
                "feeling": feeling.line,
                "seconds": round(watch.seconds, 1),
                "round_end": watch.how,
                "cost_usd": thought.cost_usd if thought else None,
            })
            ep.journal(self._journal(round_no, mode_used, thought, habit, hands, feeling))
            if self.coop:
                await asyncio.to_thread(self.coop.report, round_no, after, board.describe())

            last = LastRound(round_no, mode_used, thought.expectation if thought else "clean, like before",
                             feeling, before, after, watch.frames if not feeling.clean else [])
            prev_after = after
            played += 1
            if feeling.outcome in ("victory", "defeat"):
                result = feeling.outcome
                break
            if self.max_rounds and played >= self.max_rounds:
                break
            round_no += 1

        self.memory.procedural.finish(ep.id, self.map, self.difficulty, result, round_no)
        summary = None
        if played:
            research = result == "defeat" or self.s.agent.research_during_play
            self.console.say("Thinking the game over...")
            review = await self.brain.review(self._record(ep, result, round_no), hands, research)
            summary = _summary_md(review)
            self.console.review(review)
        ep.finish(result, round_no, summary)
        self.console.game_end(result, round_no, ep.dir)
        return result, hands

    async def _autoplay(self, habit: Habit, hands: Hands) -> bool:
        for action in habit.actions:
            r = await asyncio.to_thread(hands.replay, action)
            if not r.ok:
                return False
        return True

    def _brief(self, round_no: int, board: Board, habit: Habit | None, last: LastRound | None,
               auto_note: str, ep: Episode) -> str:
        sem = self.memory.semantic
        towers = {t.tower for t in board.towers.values()}
        lines = [
            f"Game: {self.map}, {self.difficulty}. You are about to play round {round_no} "
            "(the harness's count; trust the HUD if it clearly differs).",
            "",
            "## Last round",
        ]
        if last is None:
            lines.append("- This is the first round you play in this game.")
        else:
            lines += [
                f"- Round {last.round_no} ({'habit' if last.mode == 'auto' else 'thought through'}): {last.feeling.line}",
                f"- You expected: {last.expectation}",
                f"- HUD before: {last.before.line()}; after: {last.after.line()}",
            ]
            if last.frames:
                lines.append("- Screenshots from late in that round are attached. Look at where bloons got through.")
        if auto_note:
            lines += ["", auto_note]
        lines += ["", "## Your board (from your own actions)"] + [f"- {d}" for d in board.describe()]
        threats = sem.threats_ahead(round_no)
        lines += ["", "## Coming up"] + ([f"- {t}" for t in threats] or ["- Nothing flagged in memory for the next few rounds. `recall` bloons-and-rounds if unsure."])
        lines += ["", "## Habit for this round"]
        lines.append(f"- From this exact board: {habit.describe()}" if habit else "- None. Nobody has played this board on this round before.")
        lessons = sem.lessons.relevant(slug(self.map), round_no, towers)
        lines += ["", "## Lessons that apply"] + ([f"- {l.line()}" for l in lessons] or ["- None yet."])
        lines += ["", "## Towers you can place (place_tower ids)", sem.tower_card(sorted(self.s.keys.towers))]
        if round_no <= 2 or last is None:
            lines += ["", "## Past games on this map", self.memory.episodic.recollection(self.map)]
            lines += ["", "## Your playbook history here", self.memory.procedural.summary(self.map, self.difficulty)]
        if self.coop:
            lines += ["", "## Co-op team", self.coop.describe(),
                      "Share cash in game with the co-op share button when a teammate asks and you can spare it, "
                      "then mark the request with `answer_request`."]
        lines += ["", "Start with `look`. Then decide and act. Finish with your structured answer."]
        return "\n".join(lines)

    def _journal(self, round_no: int, mode: str, thought: Thought | None, habit: Habit | None,
                 hands: Hands, feeling: Feeling) -> str:
        head = f"## Round {round_no} ({'habit' if mode == 'auto' else 'thinking'})"
        body = []
        if thought:
            if thought.reflection:
                body.append(f"Looking back: {thought.reflection}")
            body.append(f"Plan: {thought.plan}")
            body.append(f"Expecting: {thought.expectation} (confidence {thought.confidence:.0%})")
        elif habit:
            body.append(f"Played from habit: {habit.describe()}")
        if hands.actions:
            body.append("Did: " + "; ".join(a.signature() for a in hands.actions))
        if hands.failures:
            body.append("Fumbled: " + "; ".join(hands.failures))
        body.append(f"Result: {feeling.line}")
        return head + "\n\n" + "\n\n".join(body)

    def _record(self, ep: Episode, result: str, last_round: int) -> str:
        lines = [f"Game {ep.id}: {self.map}, {self.difficulty}. Result: {result} at round {last_round}.", "", "## Rounds"]
        for r in ep.rounds():
            lines.append(
                f"- R{r['round']} [{r['mode']}{', danger' if r.get('danger') else ''}] "
                f"did: {'; '.join(r['actions']) or 'nothing'}. Expected: {r['expectation']}. "
                f"Got: {r['feeling']}" + (f" Fumbles: {'; '.join(r['failed_actions'])}." if r.get("failed_actions") else "")
                + (f" Reflection after: {r['reflection']}" if r.get("reflection") else "")
            )
        lessons = [l for l in self.memory.semantic.lessons.items if not l.retired]
        lines += ["", "## All your lessons"] + ([f"- {l.line()}" for l in lessons] or ["- None yet."])
        lines += ["", "## Earlier games on this map", self.memory.episodic.recollection(self.map)]
        return "\n".join(lines)


def _summary_md(review: dict[str, Any]) -> str:
    def items(xs: list[str]) -> str:
        return "\n".join(f"- {x}" for x in xs) or "- (none)"

    return (
        f"{review.get('story', '')}\n\n## What worked\n\n{items(review.get('worked', []))}\n\n"
        f"## What failed\n\n{items(review.get('failed', []))}\n\n## Next time\n\n{items(review.get('next_time', []))}"
    )

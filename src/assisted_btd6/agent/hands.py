"""Everything the agent can do during one game: act on the board and use its memory.

The MCP tools in tools.py are thin wrappers over these methods, so tests and autoplay can
drive the same code without a model in the loop.
"""

from __future__ import annotations

from collections.abc import Callable

from PIL import Image

from ..game import ActionResult, Btd6
from ..memory import Episode, Memory, slug
from ..models import Action, Board


class Hands:
    def __init__(
        self,
        game: Btd6,
        memory: Memory,
        board: Board,
        *,
        map_name: str,
        difficulty: str,
        episode: Episode | None = None,
        coop=None,
        on_action: Callable[[ActionResult], None] | None = None,
    ):
        self.game = game
        self.memory = memory
        self.board = board
        self.map_name = map_name
        self.difficulty = difficulty
        self.episode = episode
        self.coop = coop
        self.on_action = on_action
        self.round_no: int | None = None
        self.actions: list[Action] = []
        self.failures: list[str] = []
        self.last_frame: Image.Image | None = None
        self.moments = 0

    def begin_round(self, round_no: int | None) -> None:
        self.round_no = round_no
        self.actions = []
        self.failures = []

    # -- eyes and hands -----------------------------------------------------

    def look(self) -> Image.Image:
        self.last_frame = self.game.frame()
        return self.game.view(self.last_frame)

    def zoom(self, cell: str, radius: int = 3) -> Image.Image:
        return self.game.zoom(cell, radius)

    def _done(self, result: ActionResult) -> ActionResult:
        if result.ok:
            self.actions.append(result.action)
            self.board.apply(result.action)
        else:
            self.failures.append(f"{result.action.signature()}: {result.note}")
        if self.game.last_frame is not None:
            self.last_frame = self.game.last_frame
        if self.on_action:
            self.on_action(result)
        return result

    def place(self, tower: str, cell: str, dx: float = 0.0, dy: float = 0.0) -> ActionResult:
        return self._done(self.game.place(tower, cell, dx, dy))

    def upgrade(self, cell: str, path: int, times: int = 1) -> ActionResult:
        return self._done(self.game.upgrade(cell, path, times))

    def sell(self, cell: str) -> ActionResult:
        return self._done(self.game.sell(cell))

    def target(self, cell: str, times: int = 1) -> ActionResult:
        return self._done(self.game.target(cell, times))

    def click(self, cell: str, dx: float = 0.0, dy: float = 0.0) -> ActionResult:
        return self._done(self.game.click(cell, dx, dy))

    def sweep(self, cells: list[str]) -> ActionResult:
        return self._done(self.game.sweep(cells))

    def press(self, key: str) -> ActionResult:
        return self._done(self.game.press(key))

    def replay(self, action: Action) -> ActionResult:
        return self._done(self.game.replay(action))

    # -- memory -------------------------------------------------------------

    @property
    def game_id(self) -> str | None:
        return self.episode.id if self.episode else None

    def recall(self, topic: str) -> str:
        return self.memory.semantic.read(topic)

    def remember(self, text: str, scope: str, kind: str, evidence: str = "") -> str:
        evidence = evidence or (f"{self.game_id} round {self.round_no}" if self.game_id else "")
        lesson, new = self.memory.semantic.lessons.add(text, scope, kind, evidence, self.game_id, self.game.s.game.version)
        return f"{'Learned' if new else 'Already knew this; counted it as confirmed'}: {lesson.line()}"

    def judge(self, lesson_id: str, confirmed: bool, note: str = "") -> str:
        lesson = self.memory.semantic.lessons.judge(lesson_id, confirmed, note)
        return lesson.line() if lesson else f"No lesson {lesson_id}."

    def rewrite(self, lesson_id: str, text: str) -> str:
        lesson = self.memory.semantic.lessons.rewrite(lesson_id, text)
        return lesson.line() if lesson else f"No lesson {lesson_id}."

    def retire(self, lesson_id: str, reason: str) -> str:
        lesson = self.memory.semantic.lessons.retire(lesson_id, reason)
        return f"Retired {lesson_id}." if lesson else f"No lesson {lesson_id}."

    def save_research(self, topic: str, notes: str, sources: list[str]) -> str:
        path = self.memory.semantic.save_research(topic, notes, sources, self.game_id)
        return f"Saved to memory/semantic/research/{path.name}"

    def keep_moment(self, caption: str) -> str:
        if not self.episode:
            return "No game in progress to keep a moment from."
        if self.moments >= 12:
            return "Already kept 12 moments this game; keep only the ones that matter."
        frame = self.last_frame or self.game.frame()
        path = self.episode.moment(frame, caption, self.round_no)
        self.moments += 1
        return f"Kept as {path.name}"

    # -- co-op --------------------------------------------------------------

    def team_status(self) -> str:
        if not self.coop:
            return "Not in a co-op game."
        return self.coop.describe()

    def answer_request(self, request_id: str, status: str, note: str = "") -> str:
        if not self.coop:
            return "Not in a co-op game."
        return self.coop.resolve(request_id, status, note)

    def team_note(self, text: str) -> str:
        if not self.coop:
            return "Not in a co-op game."
        return self.coop.note(text)

    @property
    def map_slug(self) -> str:
        return slug(self.map_name)

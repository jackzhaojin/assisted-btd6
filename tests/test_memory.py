from assisted_btd6.memory import Episode
from assisted_btd6.models import Action, Board, Hud
from assisted_btd6.rewards import feel
from assisted_btd6.session import LastRound, should_autoplay


def test_lessons_dedupe_and_strength(memory):
    lessons = memory.semantic.lessons
    a, new = lessons.add("Place camo detection before round 24.", "map:monkey-meadow", "do")
    assert new and a.id == "L001"
    b, new = lessons.add("place camo detection before round 24", "map:monkey-meadow", "do")
    assert not new and b.id == "L001" and b.confirmed == 1
    lessons.judge("L001", False, "leaked camo anyway")
    lessons.judge("L001", False, "again")
    assert lessons.get("L001").strength < 0
    assert lessons.relevant("monkey-meadow", 22, set()) == []  # contradicted lessons fade


def test_relevant_lessons_by_scope(memory):
    ls = memory.semantic.lessons
    ls.add("General thing", "general", "fact")
    ls.add("Meadow thing", "map:monkey-meadow", "do")
    ls.add("Logs thing", "map:logs", "do")
    ls.add("Round 28 lead", "round:28", "fact")
    ls.add("Ninja thing", "tower:ninja", "fact")
    texts = {l.text for l in ls.relevant("monkey-meadow", 25, {"ninja"})}
    assert texts == {"General thing", "Meadow thing", "Round 28 lead", "Ninja thing"}
    assert (memory.semantic.dir / "lessons.md").read_text().startswith("# Lessons learned")


def test_habits_match_board_not_history(memory):
    p = memory.procedural
    board = Board()
    place = Action("place", cell="H4", tower="dart")
    p.record("g1", "Monkey Meadow", "medium", round_no=1, board_before="", actions=[place], clean=True, lives_lost=0, mode="think")
    board.apply(place)
    p.record("g1", "Monkey Meadow", "medium", round_no=2, board_before=board.signature(), actions=[], clean=True, lives_lost=0, mode="think")
    h = p.habit("Monkey Meadow", "medium", 1, "")
    assert h and [a.signature() for a in h.actions] == ["place dart@H4"] and h.confidence > 0.65
    assert p.habit("Monkey Meadow", "medium", 2, "something-else") is None
    assert p.habit("Monkey Meadow", "medium", 1, "", exclude_game="g1") is None


def test_autoplay_needs_confidence(memory, settings):
    p = memory.procedural
    p.record("g1", "M", "medium", round_no=5, board_before="b", actions=[], clean=True, lives_lost=0, mode="think")
    habit = p.habit("M", "medium", 5, "b")
    cfg = settings.autoplay
    assert should_autoplay("auto", habit, False, None, cfg)[0]
    assert not should_autoplay("think", habit, False, None, cfg)[0]
    assert not should_autoplay("auto", habit, True, None, cfg)[0]  # danger round wants 2 clean
    leaked = LastRound(4, "think", "", feel(Hud(lives=100), Hud(lives=90)), Hud(), Hud())
    assert not should_autoplay("auto", habit, False, leaked, cfg)[0]
    assert not should_autoplay("auto", habit, False, None, cfg, team_waiting=True)[0]


def test_feelings():
    assert feel(Hud(lives=150, cash=500), Hud(lives=150, cash=800)).outcome == "cleared"
    hurt = feel(Hud(lives=150), Hud(lives=140))
    assert hurt.outcome == "leaked" and hurt.lives_lost == 10 and hurt.reward < 0
    assert feel(Hud(lives=3), Hud(lives=0, screen="defeat")).outcome == "defeat"


def test_episode_files(memory):
    from PIL import Image

    ep = Episode.start(memory.episodic.dir, "Monkey Meadow", "medium", "think")
    ep.log_round({"round": 1, "outcome": "cleared"})
    ep.moment(Image.new("RGB", (200, 100)), "first leak", 7)
    ep.finish("defeat", 7, "Lost to camo.")
    games = memory.episodic.games("monkey meadow")
    assert games[0]["result"] == "defeat" and games[0]["summary"].startswith("Lost")
    assert len((ep.dir / "moments.md").read_text().splitlines()) == 1
    assert "defeat at round 7" in memory.episodic.recollection("Monkey Meadow")


def test_lessons_carry_version_and_last_seen(memory):
    ls = memory.semantic.lessons
    old, _ = ls.add("Old patch trick", "general", "do", version="v48")
    new, _ = ls.add("New patch trick", "general", "do", version="v52")
    old.last_seen, new.last_seen = "2026-01-01T00:00:00", "2026-11-01T00:00:00"
    assert [l.text for l in ls.relevant(None, None, set())][:2] == ["New patch trick", "Old patch trick"]
    assert "v48" in old.line() and "seen 2026-01-01" in old.line()
    ls.judge(old.id, True, "still works")
    assert old.last_seen > "2026-11-01"


def test_recall_one_section(memory):
    sem = memory.semantic
    sem.dir.mkdir(parents=True, exist_ok=True)
    (sem.dir / "towers-primary.md").write_text("# Primary\n\nintro\n\n## Dart Monkey (Primary, $200)\n\ndart text\n\n## Tack Shooter (Primary)\n\ntack text\n")
    (sem.dir / "towers-military.md").write_text("# Military\n\n## Dartling Gunner (Military)\n\ndartling text\n\n## Monkey Sub (Military)\n\nsub text\n")
    assert sem.read("towers-primary").startswith("# Primary")
    one = sem.read("towers-primary#tack")
    assert "tack text" in one and "dart text" not in one
    assert "dart text" in sem.read("Dart") and "dartling" not in sem.read("Dart")  # exact title wins
    assert "dartling text" in sem.read("dartling") and "dartling text" in sem.read("#Dartling")
    assert "sub text" in sem.read("sub")  # a whole word inside the title
    (sem.dir / "coop.md").write_text("# Co-op\n\n## Ninja Kiwi rules\n\nrules text\n")
    (sem.dir / "towers-magic.md").write_text("# Magic\n\n## Ninja Monkey (Magic)\n\nninja text\n")
    assert "ninja text" in sem.read("ninja")  # tower guides win ties
    assert "Sections: Dart Monkey, Tack Shooter" in sem.read("towers-primary#ninja")
    assert sem.read("nothing-like-this").startswith("No topic")


def test_core_tower_knowledge_is_always_in_the_instructions(memory):
    from assisted_btd6.agent import prompts

    sem = memory.semantic
    assert sem.core() == ""  # nothing to load yet
    assert "What you always know about towers" not in prompts.player_system(False, sem.core())
    sem.dir.mkdir(parents=True, exist_ok=True)
    (sem.dir / "towers-core.md").write_text("# Tower core\n\n| Ninja | sees camo {braces stay} |\n")
    for system in (prompts.player_system(False, sem.core()), prompts.reviewer_system(True, sem.core())):
        assert "What you always know about towers" in system and "sees camo {braces stay}" in system
    assert "towers-core" in sem.topics()  # still recallable like any topic


def test_shipped_core_matches_the_guides():
    """towers-core.md is the distilled layer: every tower in the guides has a row, and no dashes."""
    from pathlib import Path

    sem_dir = Path(__file__).resolve().parents[1] / "memory" / "semantic"
    core = (sem_dir / "towers-core.md").read_text()
    for guide in ("towers-primary", "towers-military", "towers-magic", "towers-support"):
        for line in (sem_dir / f"{guide}.md").read_text().splitlines():
            if line.startswith("## ") and "$" in line:  # tower sections: "## Monkey Sub (Military, $325, ..."
                word = next(w for w in line[3:].split(" (")[0].split() if w != "Monkey")
                assert word in core, f"{line[3:40]} from {guide} has no row in towers-core.md"
    assert chr(0x2013) not in core and chr(0x2014) not in core  # en and em dash

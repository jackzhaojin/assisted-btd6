from assisted_btd6.memory.semantic import LessonStore


def test_a_store_held_open_does_not_undo_an_edit_made_meanwhile(tmp_path):
    files = tmp_path / "lessons.jsonl", tmp_path / "lessons.md"
    held = LessonStore(*files)  # the live player's, open for the whole game
    first, _ = held.add("nothing leaked", "general", "fact")
    LessonStore(*files).rewrite(first.id, "only round 7 leaked")
    second, new = held.add("a second lesson", "general", "fact")
    assert new and second.id == "L002"
    assert [l.text for l in LessonStore(*files).items] == ["only round 7 leaked", "a second lesson"]


def test_the_review_judges_only_lessons_the_player_was_given(tmp_path):
    from assisted_btd6.live.roles import SOLO, Role
    from assisted_btd6.live.run import _judge
    from assisted_btd6.memory import Episode, Memory

    m = Memory.open(tmp_path)
    s = m.semantic.lessons
    a, b, c = (s.add(t, scope, "fact")[0] for t, scope in (("camo by 24", "general"), ("the left lane is weak", "map:quad"), ("send early", "coop")))
    e = Episode.start(m.episodic.dir, "Quad", "easy", "live")
    _judge(m, a.id, True, "round 24 leaked nothing", e, SOLO, {a.id, b.id})
    _judge(m, b.id, False, "the left lane held", e, SOLO, {a.id, b.id})
    _judge(m, c.id, False, "never shown to it", e, SOLO, {a.id, b.id})
    _judge(m, "L999", True, "does not exist", e, SOLO, set())
    _judge(m, a.id, False, "a co-op game", e, Role("farmer"), {a.id})
    assert [(l.confirmed, l.contradicted) for l in LessonStore(s.jsonl, s.markdown).items] == [(1, 0), (0, 1), (0, 0)]
    assert e.id in s.get(a.id).notes[0]


def test_this_maps_lessons_come_first_and_two_contradictions_end_a_lesson(tmp_path):
    s = LessonStore(tmp_path / "l.jsonl", tmp_path / "l.md")
    here, _ = s.add("the middle lane first", "map:quad", "do")
    for i in range(5):
        l, _ = s.add(f"general {i}", "general", "fact")
        s.judge(l.id, True)
    assert s.relevant("quad", None, set(), limit=3)[0].id == here.id
    s.judge(here.id, False)
    assert here.id in [l.id for l in s.relevant("quad", None, set())]  # one doubt does not remove it
    s.judge(here.id, False)
    assert here.id not in [l.id for l in s.relevant("quad", None, set())]

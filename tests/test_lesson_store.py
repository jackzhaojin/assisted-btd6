from assisted_btd6.memory.semantic import LessonStore


def test_a_store_held_open_does_not_undo_an_edit_made_meanwhile(tmp_path):
    files = tmp_path / "lessons.jsonl", tmp_path / "lessons.md"
    held = LessonStore(*files)  # the live player's, open for the whole game
    first, _ = held.add("nothing leaked", "general", "fact")
    LessonStore(*files).rewrite(first.id, "only round 7 leaked")
    second, new = held.add("a second lesson", "general", "fact")
    assert new and second.id == "L002"
    assert [l.text for l in LessonStore(*files).items] == ["only round 7 leaked", "a second lesson"]

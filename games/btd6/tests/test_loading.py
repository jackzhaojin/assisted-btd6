"""What every kind of game reads, and what it must not. Until 2027-01-01 a CHIMPS game read all about farms, and what does work
there (the discount Villages) stood in a file no game opened. memory/loading.md is the page; this holds the memory to it."""

import json
import subprocess
from pathlib import Path

import pytest
from pages import small

from btd6.live import brief, loading, roles
from btd6.live.loading import BadLoading, unmet
from btd6.memory import Memory, dream

MEMORY = Path(__file__).resolve().parents[1] / "memory"
GAMES = [("easy", "standard"), ("medium", "standard"), ("hard", "standard"), ("impoppable", "standard"), ("hard abr", "abr"), ("hard chimps", "chimps")]

# A sentence, or the start of one, that stands for its piece of knowledge.
FARMS, TOWN, COLLECT = "Think of a farm as a savings account", "every pop of the towers in its circle pays 60% more", "the mouse only has to rest on the middle"
CHEAPER, PERK, KEYS, CORE = "0-0-1 10%, 0-0-2 15%", "Range Enhancer", "Put every ability on auto", "# Tower core"
INCOME = (FARMS, TOWN, COLLECT)
MUST = {"easy": (PERK, KEYS, CORE, "EASY: rounds 1 to 40", "- **No farms.**"), "medium": (PERK, KEYS, CORE, COLLECT, "MEDIUM: rounds 1 to 60"),
        "hard": (*INCOME, CHEAPER, PERK, KEYS, CORE, "HARD: rounds 3 to 80"), "impoppable": (*INCOME, CHEAPER, PERK, KEYS, CORE, "IMPOPPABLE: rounds 6 to 100"),
        "hard abr": (*INCOME, CHEAPER, PERK, KEYS, CORE, "ALTERNATE BLOONS ROUNDS"), "hard chimps": (CHEAPER, KEYS, CORE, "CHIMPS: rounds 6 to 100 with one life", "What is left of the economy")}
MUST_NOT = {"easy": (*INCOME, CHEAPER), "medium": (FARMS, TOWN, CHEAPER), "hard": ("- **No farms.**",), "impoppable": ("- **No farms.**",), "hard abr": ("- **No farms.**",),
            "hard chimps": (*INCOME, PERK, "sell NAME", "collect NAME")}


def given(difficulty: str, mode: str, role: str = "solo", top: int = 5, on: str = "Cubism"):
    return brief.load(Memory.open(MEMORY), MEMORY, on, difficulty, roles.load(MEMORY, role), mode, top)


@pytest.mark.parametrize("difficulty,mode", GAMES)
def test_a_solo_game_reads_what_it_can_use_and_nothing_else(difficulty, mode):
    text = given(difficulty, mode).text
    assert [m for m in MUST[difficulty] if m not in text] == [] and [m for m in MUST_NOT[difficulty] if m in text] == []
    for other in MUST:  # the page of one mode only
        if other != difficulty:
            assert MUST[other][-1 if other not in ("easy", "hard chimps") else -2] not in text
    assert len(text.split()) < 11_000


@pytest.mark.parametrize("role", [r for r in roles.names(MEMORY) if r != "solo"])
def test_a_coop_role_reads_its_own_shelf(role):
    text = given("hard", "standard", role).text
    assert f"YOUR ROLE: {role}" in text and "Separate wallets" in text
    assert (FARMS in text) == (role == "farmer") and (CORE in text) == (role in ("defender", "teammate")) and "What our games showed" not in text


def test_nothing_in_the_memory_is_forgotten_or_leads_nowhere():
    assert dream.faults(MEMORY) == []


def test_lessons_come_only_where_they_hold():
    easy, chimps = given("easy", "standard"), given("hard chimps", "chimps")
    store = {l.id: l for l in Memory.open(MEMORY).semantic.lessons.items}
    assert {"L259", "L274"} <= set(easy.lessons) and not {"L259", "L274", "L270", "L287"} & set(chimps.lessons) and "L364" in chimps.lessons and "L364" not in easy.lessons
    for g in (easy, chimps, given("hard", "standard", "teammate")):
        assert not any(store[i].retired for i in g.lessons) and len(g.lessons) < brief.LESSONS  # a full list means some were cut without a word
    assert "L357" in given("hard chimps", "chimps", top=3, on="Logs").lessons and "L357" not in given("hard chimps", "chimps", on="Logs").lessons


def test_a_lesson_leaves_only_with_a_reason():
    """Compare with what is committed: a number never vanishes and never changes its meaning unnoticed."""
    git = subprocess.run(["git", "show", "HEAD:games/btd6/memory/semantic/lessons.jsonl"], cwd=MEMORY.parent, capture_output=True, text=True)
    if git.returncode:
        pytest.skip("no git history here: " + git.stderr.strip())
    now = {l.id: l for l in Memory.open(MEMORY).semantic.lessons.items}
    for was in (json.loads(x) for x in git.stdout.splitlines() if x.strip()):
        l = now[was["id"]]
        assert l.text == was["text"] or f"was: {was['text']}" in l.notes, f"{l.id} was changed without keeping the old words"
        assert not l.retired or was["retired"] or any(n.startswith("retired: ") for n in l.notes)


def test_conditions():
    known = frozenset({"always", "long", "chimps", "one life", "solo", "teammate"})
    ok = lambda when, *true: not unmet(when, frozenset(true), known)
    assert ok("", "long") and ok("always") and ok("long, solo or teammate", "long", "teammate") and ok("one life", "one life") and ok("not chimps", "long")
    assert not ok("long, solo", "long") and not ok("not chimps", "chimps") and unmet("long, solo", frozenset({"long"}), known) == "solo"
    with pytest.raises(BadLoading, match="lnog"):
        ok("lnog")


def test_a_start_stops_when_something_is_missing(tmp_path):
    with pytest.raises(BadLoading, match="missing"):
        brief.load(Memory.open(tmp_path), tmp_path, "Cubism", "hard")
    small(tmp_path)
    brief.load(Memory.open(tmp_path), tmp_path, "Cubism", "hard")
    page = tmp_path / "loading.md"
    whole = page.read_text()
    page.write_text(whole + "| Economy | economy#Farms | always |\n")
    with pytest.raises(BadLoading, match="no such file"):
        brief.load(Memory.open(tmp_path), tmp_path, "Cubism", "hard")
    (tmp_path / "semantic").mkdir()
    (tmp_path / "semantic/economy.md").write_text("# Economy\n\n## Town\n\nText.\n")
    with pytest.raises(BadLoading, match="no section 'Farms'"):
        brief.load(Memory.open(tmp_path), tmp_path, "Cubism", "hard")
    page.write_text(whole.replace("| always |", "| lnog |"))
    with pytest.raises(BadLoading, match="lnog"):
        brief.load(Memory.open(tmp_path), tmp_path, "Cubism", "hard")
    page.write_text(whole)
    with pytest.raises(BadLoading, match="says nothing about 'medium'"):
        brief.load(Memory.open(tmp_path), tmp_path, "Cubism", "medium")


GUIDES = {"modes", "perks", "goals", "coop", "economy", "towers-support", "towers-core"}


def test_without_memory_nothing_our_games_taught_is_read():
    """Every row of the real page is either a guide or own play; a new one has to be sorted before a contest can use it."""
    rows = {r.what for r in loading.rules(MEMORY).rows}
    own = rows & set(brief.LEARNED)
    assert own == set(brief.LEARNED) and {r.partition("#")[0] for r in rows - own} == GUIDES
    memory = Memory.open(MEMORY)
    for name, level, mode in (("Cubism", "hard", "chimps"), ("Tree Stump", "hard", "standard"), ("#Ouch", "easy", "standard")):
        given = brief.load(memory, MEMORY, name, level, mode=mode, learned=False)
        assert not {what for _, what, _ in given.read} & own and not given.lessons and "Every monkey in one line" in given.text
        for words in ("BUILDS THAT WON HERE", "LESSONS FROM EARLIER", "PAST GAMES HERE", "What our games showed"):
            assert words not in given.text and (words in brief.load(memory, MEMORY, name, level, mode=mode).text or words == "What our games showed")


def test_the_session_has_a_page_too():
    text = brief.session(Memory.open(MEMORY), MEMORY)
    assert "UI safety" in text and "rewards and crates" in text and "LESSONS ABOUT MENUS" in text and "L305" in text and CORE not in text

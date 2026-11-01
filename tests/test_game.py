"""The hands against the fake window: actions are checked by looking, failures are explained."""


def test_place_off_track_lands(game, world):
    r = game.place("dart", "H4")
    assert r.ok, r.note
    assert len(world.towers) == 1 and world.cash == 450


def test_place_on_track_is_refused_and_dropped(game, world):
    r = game.place("dart", "J4")
    assert not r.ok
    assert "would not take" in r.note
    assert world.held is None and world.towers == []


def test_place_without_cash_says_so(game, world):
    world.cash = 50
    r = game.place("dart", "H4")
    assert not r.ok and "Nothing appeared" in r.note


def test_upgrade_and_sell(game, world):
    assert game.place("dart", "H4").ok
    r = game.upgrade("H4", 1)
    assert r.ok, r.note
    assert world.towers[0]["up"] == [1, 0, 0] and world.selected is None
    assert game.sell("H4").ok
    assert world.towers == []


def test_upgrade_empty_cell_fails(game):
    r = game.upgrade("B2", 2)
    assert not r.ok and "no tower" in r.note


def test_round_ends_on_idle_button(game, world):
    game.start_round()
    watch = game.wait_round()
    assert watch.started and watch.ended and watch.how == "idle"
    assert world.round == 2


def test_free_keys_exclude_space(game):
    assert not game.press("space").ok


def test_sweep_moves_over_cells(game, world):
    r = game.sweep(["H4", "H5", "H6"])
    assert r.ok and r.action.signature() == "hover H4,H5,H6"
    assert world.cursor == game.s.game.neutral_point  # rests afterwards

"""What only karate has: its mat, its tags, resets and bouts."""
from test_duel import QUICK, SLOW, fight, kinds

from duel import LIVE, OVER, READY, SET_TIME, SHOW
from game import Game, Rules


def test_the_mat_and_the_match():
    assert (Game.SPORT.columns, Game.SPORT.rows) == (9, 5)
    assert (Rules().rounds, Rules().seconds, Rules().target) == (3, 90., 5)
    assert (QUICK.near, QUICK.far, QUICK.points) == (1, 1, 1)
    assert (SLOW.near, SLOW.far, SLOW.points) == (1, 2, 2)


def test_after_a_point_both_go_back():
    game = fight(gap=2)
    game.act(0, 1)
    game.update(game.windup_time(SLOW) + 0.05)
    assert game.score == [2, 0] and game.state == SHOW
    before = game.clock
    game.update(3.5)
    assert game.state == LIVE
    assert [f.place for f in game.fighters] == list(Game.SPORT.starts)
    assert game.clock > before - 0.6         # it stood still between


def test_both_at_once_is_no_point_but_goes_back_too():
    game = fight(gap=1)
    game.act(0, 0)
    game.act(1, 0)
    game.update(game.windup_time(QUICK) + 0.05)
    assert game.score == [0, 0] and game.state == SHOW
    assert ("pause", "clash") in game.events


def test_five_points_win_a_bout_and_two_bouts_the_match():
    game = fight(gap=2)
    for bout in (1, 2):
        game.score = [4, 3]
        game.fighters[0].place, game.fighters[1].place = (3, 2), (5, 2)
        game.act(0, 1)
        game.update(6)
        assert game.rounds == [bout, 0]
        if bout == 1:
            assert game.state == READY and game.score == [0, 0]
            game.begin()
            game.update(SET_TIME)
    assert game.state == OVER and game.winner == 0


def test_a_tied_bout_goes_on_until_a_point():
    game = fight(gap=1)
    game.score, game.clock = [3, 3], 0.0
    game.update(0.02)
    assert game.extra and game.rounds == [0, 0]
    game.begin()
    game.update(SET_TIME)
    game.fighters[0].place, game.fighters[1].place = (3, 2), (4, 2)
    game.act(0, 0)
    game.update(6)
    assert game.rounds == [1, 0]


def test_a_feint_changes_nothing():
    game = fight(gap=1, advanced=True)
    game.act(0, 2)
    game.update(1)
    assert game.score == [0, 0] and "touch" not in kinds(game)

"""The rules that all duels share, with no window, sound or real clock."""
import random

import pytest
from helpers import ROOT                                       # noqa: F401

from duel import (DOWN, FULL, GUARD, IDLE, LEFT, LIVE, OVER, READY, RECOVERY,
                  RIGHT, SET, SET_TIME, SHOW, STAGGER, STRIKE, UP, WINDUP)
from engine import TICK
from game import Game, Rules

SPORT = Game.SPORT
QUICK, SLOW = SPORT.actions[:2]
ROW = SPORT.rows // 2


class Still:
    """An opponent who does nothing."""

    def tick(self): ...
    def rest(self): ...


def fight(gap=None, seed=1, **rules):
    """A fight that is on, against someone who does nothing."""
    game = Game(Rules(**rules), seed)
    game.rival = Still()
    game.begin()
    game.update(SET_TIME)
    assert game.state == LIVE
    if gap is not None:
        apart(game, gap)
    game.take_events()
    return game


def apart(game, gap):
    left = (SPORT.columns - gap) // 2
    game.fighters[0].place = left, ROW
    game.fighters[1].place = left + gap, ROW


def kinds(game):
    return [event[0] for event in game.events]


def time_of(game, action):
    return game.windup_time(action)


# ---- moving --------------------------------------------------------------
def test_one_square_for_each_step_and_a_tap_waits():
    game = fight()
    x, y = game.fighters[0].place
    for _ in range(2):
        game.hold(RIGHT)
        game.hold(None)
    assert game.fighters[0].place == (x + 1, y)
    game.update(1)
    assert game.fighters[0].place == (x + 2, y)


def test_nobody_walks_through_the_other_or_off_the_field():
    game = fight(gap=1)
    before = game.fighters[0].place
    game.hold(RIGHT)
    assert game.fighters[0].place == before and ("bump", 0) in game.events
    game.hold(None)
    apart(game, SPORT.columns - 1)
    game.fighters[0].place = 1, ROW
    game.update(1)
    game.hold(LEFT)                          # held, so it stops at the edge
    game.update(2)
    assert game.fighters[0].place == (0, ROW) and game.state == LIVE
    assert ("edge", 0) in game.events


def test_leaving_the_field():
    game = fight()
    game.fighters[0].place = 0, ROW
    game.hold(LEFT)
    if not SPORT.exits:
        assert game.state == LIVE and ("edge", 0) in game.events
        return
    assert ("exit", 0, False) in game.events and game.score == [0, 0]
    assert game.state == SHOW
    game.update(4)
    assert game.state == LIVE and game.fighters[0].place == SPORT.starts[0]
    game.fighters[0].place = 0, ROW
    game.hold(LEFT)
    assert game.score == [0, 1]


def test_a_quick_step_goes_away_from_the_other_and_has_to_wait():
    game = fight(gap=1)
    game.dash(0)
    assert game.gap == 2 and ("dash", 0, game.fighters[0].place) in \
        game.events
    game.take_events()
    game.dash(0)
    assert kinds(game) == ["locked"] and game.gap == 2
    game.update(SPORT.dash_wait)
    game.dash(0)
    assert game.gap == 3


# ---- actions -------------------------------------------------------------
@pytest.mark.parametrize("number", [0, 1])
def test_an_action_scores_only_at_its_distances(number):
    action = SPORT.actions[number]
    for gap in range(1, SPORT.columns):
        game = fight(gap=gap)
        assert game.act(0, number)
        game.update(time_of(game, action) + action.active + 2 * TICK)
        hit = action.near <= gap <= action.far
        assert ("touch" in kinds(game)) == hit, gap
        assert ("miss" in kinds(game)) != hit
        assert game.tally[0].points == (action.points if hit else 0)


@pytest.mark.parametrize("number", [0, 1])
def test_every_part_of_an_action_takes_its_time(number):
    action = SPORT.actions[number]
    game = fight(gap=SPORT.columns - 1)
    game.act(0, number)
    you = game.fighters[0]
    game.update(time_of(game, action) - 2 * TICK)
    assert you.phase == WINDUP
    game.update(3 * TICK)
    assert you.phase == STRIKE
    game.update(action.active)
    assert you.phase == RECOVERY
    game.update(action.recovery - 3 * TICK)
    assert you.phase == RECOVERY and not game.act(0, 0)
    game.update(6 * TICK)
    assert you.phase == IDLE and game.act(0, 0)


def test_you_can_step_in_while_the_touch_is_out():
    """It may score during its whole moment, not only at the start."""
    game = fight(gap=QUICK.far + 1)
    game.act(0, 0)
    game.update(time_of(game, QUICK) + 3 * TICK)
    assert game.fighters[0].phase == STRIKE
    x, y = game.fighters[1].place
    game.fighters[1].place = x - 1, y
    game.update(2 * TICK)
    assert "touch" in kinds(game)


def test_a_touch_counts_only_once():
    game = fight(gap=QUICK.far)
    game.act(0, 0)
    game.update(0.95)
    assert game.tally[0].scored == 1


def test_a_touch_stops_the_others_windup():
    game = fight(gap=QUICK.far, level="easy")
    game.act(0, 0)
    game.update(0.1)
    game.act(1, 1)
    game.update(time_of(game, QUICK))
    assert game.tally[0].scored == 1 and game.fighters[1].phase != WINDUP
    game.update(1.5)
    assert game.tally[1].scored == 0
    assert STAGGER < QUICK.recovery + QUICK.windup


def test_two_touches_at_the_same_moment():
    game = fight(gap=QUICK.far)
    game.act(0, 0)
    game.act(1, 0)
    game.update(time_of(game, QUICK) + 2 * TICK)
    points = QUICK.points if SPORT.double else 0
    assert [t.points for t in game.tally] == [points, points]
    assert ("clash" in kinds(game)) != SPORT.double


# ---- energy --------------------------------------------------------------
def test_actions_cost_energy_and_rest_brings_it_back():
    game = fight(gap=SPORT.columns - 1)
    you = game.fighters[0]
    game.act(0, 1)
    assert you.energy == FULL - SLOW.cost
    game.update(3)
    assert FULL - SLOW.cost < you.energy <= FULL
    game.update(20)
    assert you.energy == FULL
    you.energy = SLOW.cost - 1
    game.take_events()
    assert not game.act(0, 1) and kinds(game) == ["tired"]
    assert you.energy == SLOW.cost - 1 and you.phase == IDLE


def test_a_guard_costs_energy_and_never_below_nothing():
    game = fight()
    you = game.fighters[0]
    you.energy = 6
    game.guard(0)
    game.update(SPORT.guard_time + 1)
    assert 0 <= you.energy < FULL and you.phase == IDLE


# ---- guards --------------------------------------------------------------
def block_at(early, **rules):
    """The rival touches. Guard this long before it lands."""
    game = fight(gap=QUICK.far, **rules)
    game.act(1, 0)
    game.update(time_of(game, QUICK) - early)
    game.set_guard(True)
    game.update(early + 3 * TICK)
    return game


def test_a_guard_in_time_stops_a_touch():
    for early in (SPORT.guard_rise + 0.02, SPORT.guard_time - 0.05):
        game = block_at(early, level="easy")
        assert ("blocked", 1) in game.events and game.score == [0, 0]
        assert game.tally[0].blocked == 1


def test_a_guard_too_early_or_too_late_does_not():
    level = "easy"
    if time_of(Game(Rules(level)), QUICK) > SPORT.guard_time:
        early = block_at(SPORT.guard_time + 0.05, level=level)
        assert early.tally[1].scored == 1
    if SPORT.guard_rise:
        late = block_at(SPORT.guard_rise - 0.05, level=level)
        assert late.tally[1].scored == 1


def test_a_blocked_side_recovers_later_so_you_can_answer():
    game = block_at(SPORT.guard_rise + 0.05, level="challenging")
    game.set_guard(False)
    game.update(SPORT.guard_rest if SPORT.held_guard else 0)
    assert game.fighters[1].phase == RECOVERY
    assert game.act(0, 0)


def test_a_guard_must_rest_and_cannot_be_held_for_ever():
    game = fight()
    game.set_guard(True)
    game.update(SPORT.guard_time + 2 * TICK)
    assert game.fighters[0].phase == IDLE
    game.set_guard(True)
    assert game.fighters[0].phase == IDLE and ("locked", 0) in game.events
    game.update(SPORT.guard_rest)
    game.set_guard(True)
    assert game.fighters[0].phase == GUARD


@pytest.mark.skipif(not SPORT.zones, reason="no zones in this game")
def test_a_guard_only_stops_its_own_zone_in_the_advanced_moves():
    for advanced in (False, True):
        for zone in range(len(SPORT.zones)):
            game = fight(gap=QUICK.far, advanced=advanced)
            game.fighters[0].zone, game.fighters[1].zone = 0, zone
            game.act(1, 0)
            game.update(time_of(game, QUICK) - SPORT.guard_rise - 0.05)
            game.set_guard(True)
            game.update(SPORT.guard_rise + 0.1)
            assert game.tally[0].blocked == (zone == 0 or not advanced)


@pytest.mark.skipif(not SPORT.zones, reason="no zones in this game")
def test_changing_zones():
    game = fight()
    game.aim(0, 1)
    assert "zone" not in kinds(game)         # not with the simple moves
    game = fight(advanced=True)
    you = game.fighters[0]
    you.zone = 0
    game.aim(0, 1)
    assert you.zone == 1 and ("zone", 0, 1) in game.events
    game.aim(0, -1)                          # too soon
    assert you.zone == 1
    game.update(SPORT.zone_time)
    game.act(0, 0)
    game.aim(0, -1)                          # not in the middle of a windup
    assert you.zone == 1


# ---- rounds and the end --------------------------------------------------
def test_nothing_happens_before_the_signal_or_after_a_pause():
    game = Game(Rules(), 1)
    game.hold(RIGHT)
    assert not game.act(0, 0) and game.fighters[0].place == SPORT.starts[0]
    game.begin()
    assert game.state == SET and not game.act(0, 0)
    game = fight(gap=QUICK.far)
    game.act(0, 0)
    game.act(1, 1)
    game.pause("test")
    assert all(f.phase == IDLE for f in game.fighters)
    game.update(5)
    assert game.tally[0].scored == game.tally[1].scored == 0


def test_a_round_ends_on_time_but_not_in_the_middle_of_a_touch():
    game = fight(gap=QUICK.far, rounds=3)
    game.clock = 0.05
    game.act(0, 0)
    game.update(0.2)
    assert game.state == LIVE
    game.update(0.7)
    assert game.tally[0].scored == 1


def test_the_side_with_more_points_wins_the_round():
    for score, won in (([3, 1], [1, 0]), ([1, 2], [0, 1])):
        game = fight(rounds=3)
        game.score, game.clock = score, 0.0
        game.update(0.02)
        assert game.rounds == won and game.state == READY
        assert game.round == 2 and game.score == [0, 0]
        assert all(f.energy == FULL for f in game.fighters)


def test_the_match_ends_when_one_side_cannot_be_caught():
    game = fight(rounds=3)
    for _ in range(2):
        game.state, game.score, game.clock = LIVE, [2, 0], 0.0
        game.update(0.02)
    assert game.state == OVER and game.winner == 0
    assert ("over", 0, "") in game.events


def test_after_a_tie_the_next_one_who_scores_wins():
    game = fight(rounds=1)
    game.score, game.clock = [2, 2], 0.0
    game.update(0.02)
    assert game.extra and game.state == READY
    game.begin()
    game.update(SET_TIME + 5)
    assert game.state == LIVE                # there is no clock now
    apart(game, QUICK.far)
    game.act(1, 0)
    game.update(1)
    assert game.state == OVER and game.winner == 1


def test_the_last_seconds_are_told_once_each():
    game = fight()
    game.clock = 11.0
    game.update(11)
    assert [e[1] for e in game.events if e[0] == "time"] == [10, 5, 3, 2, 1]


# ---- the opponents -------------------------------------------------------
def play(game, seed, seconds, act=True):
    """A player who does things at random."""
    dice = random.Random(seed)
    log = []
    for _ in range(round(seconds / TICK)):
        if game.state == READY:
            game.begin()
        elif game.state == LIVE and act and dice.random() < 0.05:
            what = dice.randrange(8)
            if what < 4:
                game.hold((UP, DOWN, LEFT, RIGHT)[what])
                game.hold(None)
            elif what < 6:
                game.act(0, what - 4)
            elif what == 6:
                game.set_guard(True)
            else:
                game.set_guard(False)
        game.update(TICK)
        log += game.take_events()
        yield game, log


@pytest.mark.parametrize("level", Game.LEVELS)
@pytest.mark.parametrize("style", range(len(Game.STYLES)))
def test_opponents_keep_the_rules(level, style):
    """They pay for everything, and stay on the field."""
    did = set()
    for seed in range(4):
        game = Game(Rules(level, style, advanced=True), seed)
        for game, log in play(game, seed, 40):
            a, b = game.fighters
            assert a.place != b.place
            assert all(game.on_field(f.place) and 0 <= f.energy <= FULL
                       for f in (a, b))
            if game.state == OVER:
                break
        did |= {e[0] for e in log if len(e) > 1 and e[1] == 1}
    assert {"windup", "strike", "step"} <= did


def test_an_opponent_answers_only_after_it_could_have_heard():
    for seed in range(40):
        game = fight(gap=QUICK.far, level="challenging", style=2, seed=seed)
        game.rival = type(Game(Rules()).rival)(game)
        game.rival.wait = 99.0
        game.act(0, 1)
        game.update(game.level.react - 2 * TICK)
        assert not [e for e in game.events if e[1] == 1]


def test_the_opponent_does_not_know_your_keys():
    """Keys that do nothing in public change nothing for it."""
    logs = []
    for fidget in (False, True):
        game = Game(Rules("challenging", 3), 5)
        game.begin()
        log = []
        for n in range(1500):
            if fidget and n % 7 == 0:
                game.hold(None)
                game.drop(0)
            game.update(TICK)
            log += [e for e in game.take_events() if e[-1] != "locked"]
        logs.append(log)
    assert logs[0] == logs[1]


def test_the_same_presses_and_seed_give_the_same_match():
    logs = []
    for rate in (0.01, 0.03):
        game = Game(Rules(style=3, advanced=True), 9)
        game.begin()
        for step in range(400):
            if step % 10 == 0:
                game.act(0, step // 10 % 2)
            game.update(0.03 if rate == 0.03 else 0.01)
            if rate == 0.01:
                game.update(0.01)
                game.update(0.01)
        logs.append(game.take_events())
    assert logs[0] == logs[1]


@pytest.mark.parametrize("level", Game.LEVELS)
def test_whole_matches_end(level):
    for style in range(len(Game.STYLES)):
        game = Game(Rules(level, style), style)
        for game, _ in play(game, style, 1200):
            if game.state == OVER:
                break
        assert game.state == OVER


# ---- practice ------------------------------------------------------------
def test_practice_repeats_a_windup_and_judges_the_answer():
    game = Game(Rules("easy", drill="signal"), 1)
    game.begin()
    answered = 0
    while game.trial.count < 6:
        rival = game.fighters[1]
        if rival.phase == WINDUP and rival.left < 0.25 and \
                game.trial.count % 2 == 0:
            game.set_guard(True)
        elif rival.phase == IDLE:
            game.set_guard(False)
        game.update(TICK)
        answered += sum(e[0] == "judged" and e[1] == "blocked"
                        for e in game.take_events())
    assert answered == game.trial.good == 3


@pytest.mark.parametrize("drill", ["move", "attack", "signal", "mixed",
                                   "spar"])
def test_practice_has_no_clock_and_no_end(drill):
    game = Game(Rules("easy", drill=drill), 1)
    for game, _ in play(game, 1, 100):
        assert game.state != OVER
    assert game.clock == game.rules.seconds and game.rounds == [0, 0]

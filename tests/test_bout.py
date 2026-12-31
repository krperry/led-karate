"""Keys, sounds and words that all duels share."""
import random

import pygame
import pytest
from helpers import heard, make_app, run_for

import bout
import main
from duel import (GUARD, IDLE, LEFT, LIVE, OVER, READY, RIGHT, SET_TIME,
                  WINDUP)

Game, Rules = main.Game, main.Rules
SPORT = Game.SPORT
QUICK, SLOW = SPORT.actions[:2]
ROW = SPORT.rows // 2


class Still:
    def tick(self): ...
    def rest(self): ...


@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.start(Rules(), seed=1)
    return app


def press(app, *keys):
    for key in keys:
        app.key(key)
        app.key_up(key)


def go(app, gap=None, **rules):
    """A fight that is on, against someone who does nothing."""
    if rules:
        app.start(Rules(**rules), seed=1)
    app.game.rival = Still()
    press(app, pygame.K_SPACE)
    run_for(app, SET_TIME + 0.02)
    assert app.game.state == LIVE
    if gap is not None:
        left = (SPORT.columns - abs(gap)) // 2
        places = (left, ROW), (left + abs(gap), ROW)
        for fighter, place in zip(app.game.fighters,
                                  places if gap > 0 else places[::-1]):
            fighter.place = place
    app.played.clear()


# ---- keys ----------------------------------------------------------------
def test_a_match_by_keyboard(app):
    assert f"Your opponent is {Game.STYLES[0].title}" in app.spoken[-1]
    assert app.spoken[-1].endswith("Press Space to start.")
    press(app, pygame.K_RIGHT)
    assert app.game.state == READY and heard(app, "not_now")
    go(app)
    x = app.game.fighters[0].place[0]
    app.key(pygame.K_RIGHT)
    run_for(app, SPORT.step * 1.5)
    app.key_up(pygame.K_RIGHT)
    assert app.game.fighters[0].place[0] == x + 2
    assert len(heard(app, "step")) == 2
    go(app, gap=QUICK.far, rounds=3)
    press(app, pygame.K_SPACE)
    assert app.game.fighters[0].phase == WINDUP and heard(app, "my_windup")
    run_for(app, 0.6)
    assert heard(app, "scored") == [("result", "scored", QUICK.points)]
    assert app.game.tally[0].points == QUICK.points


def test_the_slow_action_the_guard_and_the_quick_step(app):
    go(app, gap=SLOW.far)
    press(app, pygame.K_z)
    assert app.game.fighters[0].action.name == SLOW.name
    go(app, gap=1, rounds=3)
    app.key(pygame.K_x)
    assert app.game.fighters[0].phase == GUARD and heard(app, "my_guard")
    app.key_up(pygame.K_x)
    assert (app.game.fighters[0].phase == IDLE) == SPORT.held_guard
    go(app, gap=1, rounds=3)
    press(app, pygame.K_c)
    assert app.game.gap == 2 and heard(app, "my_dash")


def test_the_space_that_starts_a_round_does_nothing_else(app):
    app.game.rival = Still()
    app.key(pygame.K_SPACE)
    run_for(app, SET_TIME + 1)
    app.key_up(pygame.K_SPACE)
    assert app.game.state == LIVE and app.game.tally[0].tried == 0


def test_an_arrow_held_through_the_signal_works_after_it(app):
    app.game.rival = Still()
    press(app, pygame.K_SPACE)
    app.key(pygame.K_RIGHT)
    run_for(app, SET_TIME + 0.1)
    assert app.game.fighters[0].place != SPORT.starts[0]


def test_stopping_lets_go_of_everything(app):
    go(app)
    app.key(pygame.K_RIGHT)
    app.key(pygame.K_x)
    app.handle(pygame.event.Event(pygame.WINDOWFOCUSLOST))
    assert app.page == "Game menu" and app.game.held is None
    assert not app.game.guarding and not app.held
    before = app.game.fighters[0].place
    app.key(pygame.K_ESCAPE)
    run_for(app, 2.5)
    assert app.game.fighters[0].place == before


def test_asking_never_changes_the_match(app):
    go(app, gap=3)
    name = app.game.style.title
    app.game.score, app.game.clock = [3, 2], 41.0
    keys = {pygame.K_s: f"You 3, {name} 2.",
            pygame.K_d: f"{name}: 3 columns right.",
            pygame.K_l: f"{name}: 3 columns right.",
            pygame.K_g: "You are ready",
            pygame.K_p: "You are ready", pygame.K_t: "41 seconds left.",
            pygame.K_k: "You: 0 of 0 scored"}
    if app.HIGHER != pygame.K_e:
        keys[pygame.K_e] = "Your energy: 100 of 100."
    for key, words in keys.items():
        before = app.board_view(), app.game.ticks
        app.key(key)
        assert app.spoken[-1].startswith(words), app.spoken[-1]
        assert (app.board_view(), app.game.ticks) == before


# ---- sound tells what the picture tells ----------------------------------
def test_a_windup_sound_ends_at_the_moment_of_the_touch(app):
    for level in Game.LEVELS:
        for number in (0, 1):
            go(app, gap=1, level=level, rounds=3)
            app.game.act(1, number)
            app.show_events()
            _, _, name, seconds, zone = heard(app, "windup")[0]
            length = app.sound("windup", name, seconds, zone).get_length()
            assert length == pytest.approx(app.game.fighters[1].left,
                                           abs=0.03)
            assert name == SPORT.actions[number].name


def test_nothing_covers_a_windup(app):
    go(app, gap=1, level="easy")
    app.game.act(1, 1)
    app.show_events()
    app.played.clear()
    run_for(app, app.game.fighters[1].left - 0.02)
    assert not app.played


def test_the_pulse_is_faster_when_closer_and_tells_the_reach(app):
    counts, reaches = [], []
    for gap in (SPORT.columns - 1, 4, SLOW.far, QUICK.far):
        go(app, gap=gap, rounds=3)
        run_for(app, 4)
        pulses = heard(app, "presence")
        counts.append(len(pulses))
        reaches.append(pulses[-1][3])
    assert counts == sorted(counts) and counts[-1] > counts[0] * 1.3
    assert reaches[0] == 0 and reaches[-1] == 2
    assert reaches[2] == (1 if SLOW.far > QUICK.far else 2)


def test_the_pulse_can_be_turned_off(app):
    app.chosen["Pulse of the opponent"] = "off"
    go(app)
    run_for(app, 3)
    assert not heard(app, "presence")


def test_left_and_right_are_where_the_picture_has_them(app):
    for gap in (2, -2):
        go(app, gap=gap, rounds=3)
        a, b = (app.panel.spot(app.game, f.place)
                for f in app.game.fighters)
        assert (b[0] - a[0]) * app.side() > 0
        assert ("right" if gap > 0 else "left") in app.place_text()


def test_every_place_and_windup_is_different_in_mono(app):
    app.chosen["Speakers"] = "mono"

    def wave(name, *details, side=0):
        return pygame.sndarray.array(app.sound(
            name, *details, side=side, reach=SPORT.columns - 1)).tobytes()
    far = SPORT.columns - 1
    if SPORT.rows > 1:                       # eight directions
        made = {wave("presence", above, 0, side=side)
                for above in (-2, 0, 2) for side in (-far, 0, far)
                if above or side}
        assert len(made) == 8
    else:
        made = {wave("presence", gap, 0, side=gap)
                for gap in range(1, SPORT.columns)}
        assert len(made) == SPORT.columns - 1
    kinds = [(a.name, 0.4, zone) for a in SPORT.actions
             for zone in (SPORT.zones or ("",))]
    assert len({wave("windup", *kind) for kind in kinds}) == len(kinds)


def test_both_sides_have_their_own_results(app):
    results = set()
    for who in (0, 1):
        for how in ("touch", "blocked", "miss"):
            go(app, gap=QUICK.far if how != "miss" else SPORT.columns - 1,
               level="easy", rounds=3)
            app.game.act(who, 0)
            if how == "blocked":
                time = app.game.windup_time(QUICK)
                run_for(app, time - SPORT.guard_rise - 0.1)
                app.game.guard(1 - who)
                run_for(app, SPORT.guard_rise + 0.2)
            else:
                run_for(app, 0.85)
            played = [p[1] for p in app.played if p[0] == "result"]
            assert len(played) == 1
            results.add(played[0])
    assert len(results) == 6


def test_low_energy_can_be_heard(app):
    go(app)
    app.game.fighters[0].energy = 5
    run_for(app, 1)
    assert heard(app, "heart")


def test_the_simple_moves_have_no_other_zones(app):
    if app.LOWER is None:
        return
    go(app)
    press(app, app.HIGHER)
    assert heard(app, "not_now") and not heard(app, "my_zone")
    go(app, advanced=True)
    app.game.fighters[0].zone = 0
    press(app, app.HIGHER)
    assert heard(app, "my_zone") == [("player", "my_zone", SPORT.zones[1])]


# ---- a player who only listens -------------------------------------------
class Listener:
    """Fights by ear alone: it knows the names, notes and sides of sounds.

    It needs a third of a second before it can react to anything.
    """

    def __init__(self, app, guards=True):
        self.app, self.guards = app, guards
        self.queue = []                      # (when it is noticed, what)
        self.now, self.wait = 0.0, 0.0
        self.side = self.above = self.reach = 0
        self.guard_at = self.guard_until = None
        self.zone = None
        really = app.play

        def listen(group, name, *details, side=0, reach=3, **how):
            self.queue.append((self.now + 0.33, name, details,
                               (side > 0) - (side < 0)))
            really(group, name, *details, side=side, reach=reach, **how)
        app.play = listen

    def notice(self, name, details, side):
        if name == "presence":
            self.above, self.reach = details
            self.side = side or self.side
        elif name == "windup" and self.guards:
            kind, seconds, zone = details
            if kind == "feint":
                return
            left = seconds - 0.33            # it has been sounding
            self.guard_at = self.now + max(
                0.0, left - SPORT.guard_rise - 0.12)
            self.guard_until = self.now + left + 0.15
        elif name in ("parry", "rival_miss") and self.reach:
            self.release()
            self.app.key(pygame.K_SPACE)     # they must recover now
            self.app.key_up(pygame.K_SPACE)
        elif name == "count" and details[1]:
            press(self.app, pygame.K_SPACE)

    def release(self):
        if self.guard_until:
            self.app.key_up(pygame.K_x)
        self.guard_at = self.guard_until = None

    def update(self):
        app = self.app
        app.update(0.01)
        self.now += 0.01
        while self.queue and self.queue[0][0] <= self.now:
            self.notice(*self.queue.pop(0)[1:])
        if app.game.state == READY:
            press(app, pygame.K_SPACE)
        if self.guard_at and self.now >= self.guard_at:
            self.guard_at = None
            app.key(pygame.K_x)
        if self.guard_until and self.now >= self.guard_until:
            self.release()
        self.wait -= 0.01
        if self.wait > 0 or self.guard_until:
            return
        self.wait = 0.4
        if self.reach == 2:
            press(app, pygame.K_SPACE)
        elif self.side:
            press(app, pygame.K_RIGHT if self.side > 0 else pygame.K_LEFT)
        elif self.above and SPORT.rows > 1:
            press(app, pygame.K_UP if self.above > 0 else pygame.K_DOWN)


def matches_by_ear(tmp_path, level, guards):
    won = 0
    for seed in range(8):
        app = make_app(tmp_path)
        app.welcoming = False
        app.draw = lambda: pytest.fail("no looking")
        app.start(Rules(level, seed % len(Game.STYLES)), seed=seed)
        player = Listener(app, guards)
        while app.game.state != OVER:
            player.update()
        won += app.game.winner == 0
    return won


@pytest.mark.parametrize("level, least", [("easy", 7), ("standard", 5)])
def test_whole_matches_can_be_won_by_ear_alone(tmp_path, level, least):
    assert matches_by_ear(tmp_path, level, True) >= least


def test_listening_for_windups_makes_the_difference(tmp_path):
    assert (matches_by_ear(tmp_path, "standard", True)
            > matches_by_ear(tmp_path, "standard", False))


def test_sounds_and_speech_never_change_the_match(tmp_path):
    logs = []
    for choices in ({}, {"Speakers": "mono", "Announcements": "short"},
                    {"Sounds for blind players": "off"}):
        app = make_app(tmp_path)
        app.chosen.update(choices)
        app.welcoming, log, dice = False, [], random.Random(5)
        app.start(Rules(advanced=True), seed=9)
        for _ in range(1200):
            key = dice.choice((pygame.K_UP, pygame.K_RIGHT, pygame.K_DOWN,
                               pygame.K_SPACE, pygame.K_z, pygame.K_x,
                               pygame.K_c, pygame.K_l))
            app.key(key)
            run_for(app, 0.05)
            app.key_up(key)
            if app.game is None or app.game.state == OVER:
                break
            log.append(app.board_view())
        logs.append(log)
    assert logs[0] == logs[1] == logs[2] and len(logs[0]) > 100


# ---- speech --------------------------------------------------------------
def test_nothing_is_said_by_itself_while_you_fight(app):
    press(app, pygame.K_SPACE)
    run_for(app, SET_TIME + 0.1)
    count = len(app.spoken)
    while app.game.state == LIVE:
        app.update(0.01)
        assert len(app.spoken) == count


def test_the_end_of_a_round_is_told(app):
    go(app, rounds=3)
    app.game.score, app.game.clock = [4, 2], 0.0
    run_for(app, 1.5)
    if app.ROUND != "Period":                # see this game's test_app.py
        assert app.spoken[-1] == (
            f"{app.ROUND} 1 goes to you, 4 to 2. Press Space for "
            f"{app.ROUND.lower()} 2.")
        assert heard(app, "ring_bell")


def end(app, mine, theirs):
    """The match ends with these points."""
    go(app)
    g = app.game
    g.round = g.rules.rounds
    g.score, g.clock = [mine, theirs], 0.0
    g.tally[0].points, g.tally[1].points = mine, theirs
    run_for(app, 1.8)
    assert g.state == OVER


def test_the_end_of_a_match_and_the_high_score(app):
    app.start(Rules(), "", "standard", seed=1)
    end(app, 4, 1)
    assert "You win the match! 4 points to 1. A new high score! Press " \
        "Enter for the menu." in app.spoken[-1]
    assert app.records == {"standard": 3}
    app.draw()
    press(app, pygame.K_RETURN)
    assert app.page == "Main menu"


def test_a_career_goes_on_until_you_lose(app):
    app.actions()[bout.CAREER]()
    met = []
    for beaten in range(5):
        assert f"match {beaten + 1}." in app.spoken[-1]
        met.append(app.game.style.title)
        end(app, 4, 1)
        assert "Press Enter for the next opponent." in app.spoken[-1]
        press(app, pygame.K_RETURN)
    assert len(set(met)) == 4 and app.records["career"] == 5
    assert app.game.rules.level == "challenging"
    end(app, 1, 4)
    assert "Your career ends with 5 wins." in app.spoken[-1]
    press(app, pygame.K_RETURN)
    assert app.page == "Main menu"


def test_two_players_meet_the_same_opponent(app):
    app.actions()[bout.TWO]()
    seed = app.game.seed
    end(app, 4, 1)
    assert "Player 2, press Enter" in app.spoken[-1]
    press(app, pygame.K_RETURN)
    assert app.game.seed == seed and "Player 2." in app.spoken[-1]
    end(app, 3, 1)
    assert "Player 1 did better." in app.spoken[-1]
    press(app, pygame.K_RETURN)
    assert app.page == "Main menu"
    app.actions()[bout.TWO]()
    assert app.turns == []


def test_practice_says_how_early_or_late_you_were(app):
    app.start(Rules("easy", drill="signal"), seed=1)
    press(app, pygame.K_SPACE)
    while not heard(app, "windup"):
        app.update(0.01)
    run_for(app, 1.8)
    assert app.spoken[-1] == "You did not guard."
    app.played.clear()
    while not heard(app, "windup"):
        app.update(0.01)
    run_for(app, app.game.fighters[1].left - 0.3)
    app.key(pygame.K_x)
    run_for(app, 0.9)
    app.key_up(pygame.K_x)
    assert app.spoken[-1] == "Blocked. You were 0.3 seconds early."
    assert app.score_text() == "You answered 1 of 2 windups."


def test_a_guard_before_the_windup_is_early_and_no_error(app):
    app.start(Rules("easy", drill="signal"), seed=1)
    press(app, pygame.K_SPACE)
    while app.game.state != LIVE:
        app.update(0.01)
    me = app.game.fighters[0]
    for _ in range(6000):                # up again whenever it can be
        if me.phase == IDLE and me.guard_wait <= 0:
            app.key_up(pygame.K_x)
            app.key(pygame.K_x)
        app.update(0.01)
    judged = [text for text in app.spoken if text.startswith(
        ("Blocked", "Too early", "You did not", "A little"))]
    assert judged and "You did not guard." not in judged


def test_every_kind_of_match_starts_and_draws(app):
    for line in [*main.App.GAMES[main.EXTENDED],
                 *main.App.PAGES[main.DRILLS]]:
        if line in app.actions():
            app.leave_game()
            app.actions()[line]()
            assert app.page == "game", line
            press(app, pygame.K_SPACE)
            for _ in range(8):
                run_for(app, 0.4)
                app.draw()
            app.start_again()
            assert app.game.ticks == 0


def test_directions_have_the_right_names():
    assert LEFT == (-1, 0) and RIGHT == (1, 0)

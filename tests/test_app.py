"""Keys, sounds and words that only karate has."""
import pygame
from helpers import heard, run_for
from test_bout import app, go, press                           # noqa: F401

from game import Rules


def test_a_point_is_told_while_both_go_back(app):              # noqa: F811
    go(app, gap=2)
    press(app, pygame.K_z)
    run_for(app, 1.6)
    assert app.spoken[-1] == "Point for you. 2 to 0."
    assert heard(app, "scored") == [("result", "scored", 2)]


def test_the_other_side_scores(app):                           # noqa: F811
    go(app, gap=1, level="easy")
    app.game.act(1, 0)
    run_for(app, 1.8)
    assert app.spoken[-1] == "Point for Even Tide. 0 to 1."


def test_leaving_the_mat_is_told(app):                         # noqa: F811
    go(app)
    for text in ("You left the mat. That was a warning. Next time it costs "
                 "a point. 0 to 0.",
                 "You left the mat. That costs a point. 0 to 1."):
        app.game.fighters[0].place = 0, 2
        press(app, pygame.K_LEFT)
        assert heard(app, "warning")
        run_for(app, 1)
        assert app.spoken[-1] == text
        run_for(app, 4)


def test_low_and_high_are_down_and_up(app):                    # noqa: F811
    go(app, advanced=True)
    press(app, pygame.K_e)
    assert app.zone_name(app.game.fighters[0].zone) == "high"
    run_for(app, 0.3)
    press(app, pygame.K_q)
    assert app.zone_name(app.game.fighters[0].zone) == "low"
    app.draw()


def test_energy_is_in_the_status(app):                         # noqa: F811
    go(app)
    press(app, pygame.K_p)
    assert app.spoken[-1] == ("You are ready. Even Tide is ready. Your "
                              "energy: 100 of 100. Even Tide: 100.")


def test_the_custom_match(app):                                # noqa: F811
    app.chosen.update({
        "Difficulty": "standard", "Opponent": "Wild Comet",
        "Moves": "advanced", "Bouts": "5", "Seconds in a bout": "120"})
    assert app.custom_rules() == Rules("standard", 3, True, 5, 120.0)

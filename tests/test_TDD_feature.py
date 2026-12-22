"""Test for a new feature done TDD"""

import pytest

from helper import choose, hold, roll


def test_textual_shows_hint_after_first_roll(play):
    screen = play([1, 1, 1, 1, 1], roll())

    assert screen.hint.startswith("Hint")


def test_hint_higest_possible_score_is_yatzy(play):
    screen = play([6, 6, 6, 6, 6], roll())

    assert screen.hint == "Hint: Yatzy gives highest possible score"


def test_hint_does_not_show_before_rolling(play):
    screen = play([1, 1, 1, 1, 1], hold())

    assert screen.hint == ""


def test_hint_changes_after_each_roll_during_same_round(play):
    screen = play([1, 1, 1, 1, 1, 2, 2, 2, 2, 1,], roll() + roll())

    assert screen.hint == "Hint: Chance gives highest possible score"


def test_hint_resets_after_scoring(play):
    screen = play([1, 2, 3, 3, 4], roll() + choose("Ones"))

    assert screen.hint == ""


def test_hint_does_not_show_scored_category(play):
    screen = play([5, 5, 5, 5, 4, 1, 1, 1, 1, 2], roll() + choose("Chance") + roll())

    assert screen.hint == "Hint: Ones gives highest possible score"

@pytest.mark.xfail(strict=True, reason="")
def test_hint_does_not_show_when_new_game_start(play):
    screen = play([1, 1, 1, 1, 1], roll() + ["n"])

    assert screen.hint == ""

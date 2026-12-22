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

@pytest.mark.xfail(strict=True, reason="Hint does not reset after choosing yet")
def test_hint_resets_after_scoring(play):
    screen = play([1, 2, 3, 3, 4], roll() + choose("Ones"))

    assert screen.hint == ""

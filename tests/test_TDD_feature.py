"""Test for a new feature done TDD"""

import pytest

from helper import hold, roll


def test_textual_shows_hint_after_first_roll(play):
    screen = play([1, 1, 1, 1, 1], roll())

    assert screen.hint.startswith("Hint")

def test_hint_higest_possible_score_is_yatzy(play):
    screen = play([6, 6, 6, 6, 6], roll())

    assert screen.hint == "Hint: Yatzy gives highest possible score"


def test_hint_does_not_show_before_rolling(play):
    screen = play([1, 1, 1, 1, 1], hold())

    assert screen.hint == ""

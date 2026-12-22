"""Test for a new feature done TDD"""

import pytest

from helper import roll


def test_textual_shows_hint_after_first_roll(play):
    screen = play([1, 1, 1, 1, 1], roll())

    assert screen.hint.startswith("Hint")

@pytest.mark.xfail(strict=True, reason="Hint not implemented")
def test_hint_higest_possible_score_is_yatzy(play):
    screen = play([6, 6, 6, 6, 6], roll())

    assert screen.hint == "Hint: Yatzy gives highest possible score"

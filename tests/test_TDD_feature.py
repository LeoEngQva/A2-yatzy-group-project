"""Test for a new feature done TDD"""

import pytest

from helper import roll

@pytest.mark.xfail(strict=True, reason="Hint does not exist yet")
def test_textual_shows_hint_after_first_roll(play):
    screen = play([1, 1, 1, 1, 1], roll())

    assert screen.hint.startswith("Hint")

"""Characterisation tests: what the game does today, bugs and all, through its user interface."""

from helper import choose, hold, roll


def test_a_roll_scored_as_chance(play):
    screen = play([1, 2, 3, 4, 5], roll() + choose("Chance"))

    assert screen.scores["Chance"] == "15"
    assert screen.scores["Total"] == "15"
    assert screen.status == "Chance: 15 points."
    assert "Round 2 of 15" in screen.info


def test_held_dice_stay_on_the_next_roll(play):
    screen = play([1, 2, 3, 4, 5, 6, 6, 6], roll() + hold(1, 2) + roll() + choose("Chance"))

    assert screen.scores["Chance"] == "21"


def test_a_roll_scored_as_ones(play):
    screen = play([1, 1, 1, 3, 5], roll() + choose("Ones"))

    assert screen.scores["Ones"] == "3"
    assert screen.scores["Total"] == "3"
    assert screen.status == "Ones: 3 points."
    assert "Round 2 of 15" in screen.info

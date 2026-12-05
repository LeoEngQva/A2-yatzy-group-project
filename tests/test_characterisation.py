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


def test_a_roll_scored_as_twos(play):
    screen = play([1, 2, 1, 3, 2], roll() + choose("Twos"))

    assert screen.scores["Twos"] == "4"
    assert screen.scores["Total"] == "4"
    assert screen.status == "Twos: 4 points."
    assert "Round 2 of 15" in screen.info


def test_a_roll_scored_as_threes(play):
    screen = play([1, 1, 1, 3, 3], roll() + choose("Threes"))

    assert screen.scores["Threes"] == "6"
    assert screen.scores["Total"] == "6"
    assert screen.status == "Threes: 6 points."
    assert "Round 2 of 15" in screen.info


def test_a_roll_scored_as_fours(play):
    screen = play([4, 4, 4, 3, 5], roll() + choose("Fours"))

    assert screen.scores["Fours"] == "12"
    assert screen.scores["Total"] == "12"
    assert screen.status == "Fours: 12 points."
    assert "Round 2 of 15" in screen.info


def test_a_roll_scored_as_fives(play):
    screen = play([1, 1, 1, 5, 5], roll() + choose("Fives"))

    assert screen.scores["Fives"] == "10"
    assert screen.scores["Total"] == "10"
    assert screen.status == "Fives: 10 points."
    assert "Round 2 of 15" in screen.info


def test_a_roll_scored_as_sixes(play):
    screen = play([1, 6, 6, 6, 6], roll() + choose("Sixes"))

    assert screen.scores["Sixes"] == "24"
    assert screen.scores["Total"] == "24"
    assert screen.status == "Sixes: 24 points."
    assert "Round 2 of 15" in screen.info


def test_a_roll_scored_as_one_pair(play):
    screen = play([1, 1, 6, 6, 4], roll() + choose("One pair"))

    assert screen.scores["One pair"] == "12"
    assert screen.scores["Total"] == "12"
    assert screen.stats == "One pair: 12 points."

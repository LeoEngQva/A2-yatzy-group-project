"""Characterisation tests: what the game does today, bugs and all, through its user interface."""

import pytest

from helper import (
    LOWER_ROLLS_PERFECT,
    ROWS,
    ROWS_VALID,
    UPPER_ROLLS_63,
    UPPER_ROLLS_PERFECT,
    choose,
    hold,
    roll,
)


def test_held_dice_stay_on_the_next_roll(play):
    screen = play([1, 2, 3, 4, 5, 6, 6, 6], roll() + hold(1, 2) + roll() + choose("Chance"))

    assert screen.scores["Chance"] == "21"

# Testing rolls as Ones ----------------------------------------------------------------------------
@pytest.mark.parametrize(
    ("rolls", "expected", "status", "info"),
    [
        ([1, 1, 1, 1, 1], "5", "Ones: 5 points.", "Round 2 of 15     Rolls ● ● ● "),
        ([1, 1, 1, 1, 2], "4", "Ones: 4 points.", "Round 2 of 15     Rolls ● ● ● "),
        ([1, 1, 1, 2, 3], "3", "Ones: 3 points.", "Round 2 of 15     Rolls ● ● ● "),
        ([1, 1, 2, 3, 4], "2", "Ones: 2 points.", "Round 2 of 15     Rolls ● ● ● "),
        ([1, 2, 3, 4, 5], "1", "Ones: 1 points.", "Round 2 of 15     Rolls ● ● ● "),
    ],
    ids=( # Names of the tests in the terminal
        "rolls_with_5_ones",
        "rolls_with_4_ones",
        "rolls_with_3_ones",
        "rolls_with_2_ones",
        "rolls_with_1_ones",
    ),
)
def test_a_roll_scored_as_ones(play, rolls, expected, status, info):
    screen = play(rolls, roll() + choose("Ones"))

    assert screen.scores["Ones"] == expected
    assert screen.scores["Total"] == expected
    assert screen.status == status
    assert screen.info == info
# --------------------------------------------------------------------------------------------------


# Testing rolls as Twos ----------------------------------------------------------------------------
@pytest.mark.parametrize(
        ("rolls", "expected", "status", "info"),
        [
            ([2, 2, 2, 2, 2], "10", "Twos: 10 points.", "Round 2 of 15     Rolls ● ● ● "),
            ([2, 2, 2, 2, 3], "8", "Twos: 8 points.", "Round 2 of 15     Rolls ● ● ● "),
            ([2, 2, 2, 3, 4], "6", "Twos: 6 points.", "Round 2 of 15     Rolls ● ● ● "),
            ([2, 2, 3, 4, 5], "4", "Twos: 4 points.", "Round 2 of 15     Rolls ● ● ● "),
            ([2, 3, 4, 5, 6], "2", "Twos: 2 points.", "Round 2 of 15     Rolls ● ● ● "),
        ],
        ids=(
            "rolls_with_5_twos",
            "rolls_with_4_twos",
            "rolls_with_3_twos",
            "rolls_with_2_twos",
            "rolls_with_1_twos",
        )
)
def test_a_roll_scored_as_twos(play, rolls, expected, status, info):
    screen = play(rolls, roll() + choose("Twos"))

    assert screen.scores["Twos"] == expected
    assert screen.scores["Total"] == expected
    assert screen.status == status
    assert screen.info == info
# --------------------------------------------------------------------------------------------------


# Testing rolls as Threes --------------------------------------------------------------------------
@pytest.mark.parametrize(
        ("rolls", "expected", "status", "info"),
        [
            ([3, 3, 3, 3, 3], "15", "Threes: 15 points.", "Round 2 of 15     Rolls ● ● ● "),
            ([3, 3, 3, 3, 4], "12", "Threes: 12 points.", "Round 2 of 15     Rolls ● ● ● "),
            ([3, 3, 3, 4, 5], "9", "Threes: 9 points.", "Round 2 of 15     Rolls ● ● ● "),
            ([3, 3, 4, 5, 6], "6", "Threes: 6 points.", "Round 2 of 15     Rolls ● ● ● "),
            ([3, 2, 4, 5, 6], "3", "Threes: 3 points.", "Round 2 of 15     Rolls ● ● ● "),
        ],
        ids=(
            "rolls_with_5_threes",
            "rolls_with_4_threes",
            "rolls_with_3_threes",
            "rolls_with_2_threes",
            "rolls_with_1_threes",
        )
)
def test_a_roll_scored_as_threes(play, rolls, expected, status, info):
    screen = play(rolls, roll() + choose("Threes"))

    assert screen.scores["Threes"] == expected
    assert screen.scores["Total"] == expected
    assert screen.status == status
    assert screen.info == info
# --------------------------------------------------------------------------------------------------


# Testing rolls as Fours ---------------------------------------------------------------------------
@pytest.mark.parametrize(
        ("rolls", "expected", "status", "info"),
        [
            ([4, 4, 4, 4, 4], "20", "Fours: 20 points.", "Round 2 of 15     Rolls ● ● ● "),
            ([4, 4, 4, 4, 5], "16", "Fours: 16 points.", "Round 2 of 15     Rolls ● ● ● "),
            ([4, 4, 4, 5, 6], "12", "Fours: 12 points.", "Round 2 of 15     Rolls ● ● ● "),
            ([4, 4, 5, 6, 1], "8", "Fours: 8 points.", "Round 2 of 15     Rolls ● ● ● "),
            ([4, 5, 6, 1, 2], "4", "Fours: 4 points.", "Round 2 of 15     Rolls ● ● ● "),
        ],
        ids=(
            "rolls_with_5_fours",
            "rolls_with_4_fours",
            "rolls_with_3_fours",
            "rolls_with_2_fours",
            "rolls_with_1_fours",
        )
)
def test_a_roll_scored_as_fours(play, rolls, expected, status, info):
    screen = play(rolls, roll() + choose("Fours"))

    assert screen.scores["Fours"] == expected
    assert screen.scores["Total"] == expected
    assert screen.status == status
    assert screen.info == info
# --------------------------------------------------------------------------------------------------


# Testing rolls as Fives ---------------------------------------------------------------------------
@pytest.mark.parametrize(
        ("rolls", "expected", "status", "info"),
        [
            ([5, 5, 5, 5, 5], "25", "Fives: 25 points.", "Round 2 of 15     Rolls ● ● ● "),
            ([5, 5, 5, 5, 6], "20", "Fives: 20 points.", "Round 2 of 15     Rolls ● ● ● "),
            ([5, 5, 5, 6, 1], "15", "Fives: 15 points.", "Round 2 of 15     Rolls ● ● ● "),
            ([5, 5, 6, 1, 2], "10", "Fives: 10 points.", "Round 2 of 15     Rolls ● ● ● "),
            ([5, 6, 1, 2, 3], "5", "Fives: 5 points.", "Round 2 of 15     Rolls ● ● ● "),
        ],
        ids=(
            "rolls_with_5_fives",
            "rolls_with_4_fives",
            "rolls_with_3_fives",
            "rolls_with_2_fives",
            "rolls_with_1_fives",
        )
)
def test_a_roll_scored_as_fives(play, rolls, expected, status, info):
    screen = play(rolls, roll() + choose("Fives"))

    assert screen.scores["Fives"] == expected
    assert screen.scores["Total"] == expected
    assert screen.status == status
    assert screen.info == info
# --------------------------------------------------------------------------------------------------


# Testing rolls as Sixes ---------------------------------------------------------------------------
@pytest.mark.parametrize(
        ("rolls", "expected", "status", "info"),
        [
            ([6, 6, 6, 6, 6], "30", "Sixes: 30 points.", "Round 2 of 15     Rolls ● ● ● "),
            ([6, 6, 6, 6, 1], "24", "Sixes: 24 points.", "Round 2 of 15     Rolls ● ● ● "),
            ([6, 6, 6, 1, 2], "18", "Sixes: 18 points.", "Round 2 of 15     Rolls ● ● ● "),
            ([6, 6, 1, 2, 3], "12", "Sixes: 12 points.", "Round 2 of 15     Rolls ● ● ● "),
            ([6, 1, 2, 3, 4], "6", "Sixes: 6 points.", "Round 2 of 15     Rolls ● ● ● "),
        ],
        ids=(
            "rolls_with_5_sixes",
            "rolls_with_4_sixes",
            "rolls_with_3_sixes",
            "rolls_with_2_sixes",
            "rolls_with_1_sixes",
        )
)
def test_a_roll_scored_as_sixes(play, rolls, expected, status, info):
    screen = play(rolls, roll() + choose("Sixes"))

    assert screen.scores["Sixes"] == expected
    assert screen.scores["Total"] == expected
    assert screen.status == status
    assert screen.info == info
# --------------------------------------------------------------------------------------------------


# This is bugged, should pick the higher pair, sixes in this case but picks ones for two points
def test_a_roll_scored_as_one_pair(play):
    screen = play([1, 1, 6, 6, 4], roll() + choose("One pair"))

    assert screen.scores["One pair"] == "2"
    assert screen.scores["Total"] == "2"
    assert screen.status == "One pair: 2 points."


def test_a_roll_scored_as_two_pair(play):
    screen = play([1, 1, 6, 6, 5], roll() + choose("Two pairs"))

    assert screen.scores["Two pairs"] == "14"
    assert screen.scores["Total"] == "14"
    assert screen.status == "Two pairs: 14 points."


def test_a_roll_scored_as_three_of_a_kind(play):
    screen = play([1, 1, 6, 6, 6], roll() + choose("Three of a kind"))

    assert screen.scores["Three of a kind"] == "18"
    assert screen.scores["Total"] == "18"
    assert screen.status == "Three of a kind: 18 points."


def test_a_roll_scored_as_four_of_a_kind(play):
    screen = play([2, 2, 2, 2, 5], roll() + choose("Four of a kind"))

    assert screen.scores["Four of a kind"] == "8"
    assert screen.scores["Total"] == "8"
    assert screen.status == "Four of a kind: 8 points."


def test_a_roll_scored_as_small_straight(play):
    screen = play([1, 2, 3, 4, 5], roll() + choose("Small straight"))

    assert screen.scores["Small straight"] == "15"
    assert screen.scores["Total"] == "15"
    assert screen.status == "Small straight: 15 points."


def test_a_roll_scored_as_large_straight(play):
    screen = play([2, 3, 4, 5, 6], roll() + choose("Large straight"))

    assert screen.scores["Large straight"] == "20"
    assert screen.scores["Total"] == "20"
    assert screen.status == "Large straight: 20 points."


def test_a_roll_scored_as_full_house(play):
    screen = play([6, 6, 6, 5, 5], roll() + choose("Full house"))

    assert screen.scores["Full house"] == "28"
    assert screen.scores["Total"] == "28"
    assert screen.status == "Full house: 28 points."


def test_a_roll_scored_as_chance(play):
    screen = play([1, 2, 3, 4, 5], roll() + choose("Chance"))

    assert screen.scores["Chance"] == "15"
    assert screen.scores["Total"] == "15"
    assert screen.status == "Chance: 15 points."
    assert "Round 2 of 15" in screen.info


def test_a_roll_scored_as_yatzy(play):
    screen = play([6, 6, 6, 6, 6], roll() + choose("Yatzy"))

    assert screen.scores["Yatzy"] == "50"
    assert screen.scores["Total"] == "50"
    assert screen.status == "Yatzy: 50 points."


def test_a_category_can_not_be_picked_twice(play):
    screen = play(
        [6, 6, 6, 6, 6, 5, 5, 5, 5, 5], roll() + choose("Yatzy") + roll() + choose("Yatzy")
    )

    assert screen.status == "Yatzy is already used. Choose another category."


def test_can_not_roll_more_than_three_times(play):
    screen = play([6, 6, 6, 6, 6, 5, 5, 5, 5, 5, 4, 4, 4, 4, 4], roll() + roll() + roll() + roll())

    assert screen.status == "No rolls left: choose a category and press enter."


def test_can_not_hold_after_three_rolls(play):
    screen = play([6, 6, 6, 6, 6, 5, 5, 5, 5, 5, 4, 4, 4, 4, 4], roll() + roll() + roll() + hold(1))

    assert screen.status == "No rolls left: choose a category."


def test_hold_when_no_dice_rolled(play):
    screen = play([0, 0, 0, 0, 0], hold(1))

    assert screen.status == "Roll the dice first."


def test_choose_category_when_no_dice_rolled(play):
    screen = play([0, 0, 0, 0, 0], choose("Ones"))

    assert screen.status == "Roll the dice first."


@pytest.mark.parametrize(
    ("rolls", "category"),
    [([1, 1, 1, 3, 4], "Sum"), ([2, 2, 6, 6, 6], "Bonus"), ([3, 3, 3, 4, 4], "Total")],
)
def test_can_not_pick_sum(play, rolls, category):

    screen = play(rolls, roll() + choose(category))
    assert screen.status == "Choose a category, not a sum."


def test_that_an_upper_sum_over_63_gives_bonus(play):
    upper = ROWS[:6]

    rolls = []
    for i in range(len(upper)):
        for _ in range(5):
            rolls.append(i + 1)

    inputs = []
    for category in upper:
        inputs.extend(roll() + choose(category))
    screen = play(rolls, inputs)

    assert screen.scores["Sum"] == "105"
    assert screen.scores["Bonus"] == "50"
    assert screen.scores["Total"] == "155"

    # Theres a bug in this part, should give bonus


def test_that_an_upper_sum_of_63_gives_bonus(play):
    upper = ROWS[:6]

    inputs = []
    for category in upper:
        inputs.extend(roll() + choose(category))

    screen = play(UPPER_ROLLS_63, inputs)
    assert screen.scores["Sum"] == "63"
    assert screen.scores["Bonus"] == ""


def test_full_game_no_bonus(play):
    rolls = [1] * 5 * len(ROWS)
    inputs = []
    for category in ROWS:
        inputs.extend(roll() + choose(category))

    screen = play(rolls, inputs)

    assert screen.details == "Upper section: 5   Bonus: no"
    assert screen.scores["Total"] == "78"


def test_full_game_with_bonus(play):
    rolls = UPPER_ROLLS_PERFECT + [1] * 5 * len(ROWS_VALID)
    inputs = []
    for category in ROWS_VALID:
        inputs.extend(roll() + choose(category))

    screen = play(rolls, inputs)

    assert screen.details == "Upper section: 105   Bonus: yes, 50 points"
    assert screen.scores["Total"] == "228"


def test_full_game_score_of_less_than_150_gives_correct_verdict(play):
    rolls = [1] * 5 * len(ROWS_VALID)
    inputs = []
    for category in ROWS_VALID:
        inputs.extend(roll() + choose(category))

    screen = play(rolls, inputs)

    assert screen.verdict == "Better luck next time."


def test_full_game_score_between_150_200_gives_correct_verdict(play):
    rolls = UPPER_ROLLS_63 + [2] * 5 * len(ROWS_VALID)
    inputs = []
    for category in ROWS_VALID:
        inputs.extend(roll() + choose(category))

    screen = play(rolls, inputs)

    assert screen.scores["Total"] == "159"
    assert screen.verdict == "Not bad. The dice were against you."


def test_full_game_score_between_200_250_gives_correct_verdict(play):
    rolls = UPPER_ROLLS_PERFECT + [1] * 5 * len(ROWS_VALID)
    inputs = []
    for category in ROWS_VALID:
        inputs.extend(roll() + choose(category))

    screen = play(rolls, inputs)

    assert screen.scores["Total"] == "228"
    assert screen.verdict == "Good game."


def test_full_game_score_between_250_300_gives_correct_verdict(play):
    rolls = UPPER_ROLLS_63 + LOWER_ROLLS_PERFECT
    inputs = []
    for category in ROWS_VALID:
        inputs.extend(roll() + choose(category))

    screen = play(rolls, inputs)

    assert screen.scores["Total"] == "282"
    assert screen.verdict == "Very good! The dice liked you."


def test_full_game_score_above_300_gives_correct_verdict(play):
    rolls = UPPER_ROLLS_PERFECT + LOWER_ROLLS_PERFECT
    inputs = []
    for category in ROWS_VALID:
        inputs.extend(roll() + choose(category))

    screen = play(rolls, inputs)

    assert screen.scores["Total"] == "374"
    assert screen.verdict == "Outstanding! A score for the wall."


def test_roll_after_15_rounds_played(play):
    rolls = UPPER_ROLLS_PERFECT + LOWER_ROLLS_PERFECT
    inputs = []
    for category in ROWS_VALID:
        inputs.extend(roll() + choose(category))
    inputs.extend(roll())
    screen = play(rolls, inputs)

    assert screen.info == "Game over"


def test_state_of_new_game(play):
    screen = play([], [])
    assert screen.dice == [0, 0, 0, 0, 0]
    assert screen.held == [False, False, False, False, False]
    assert screen.info == "Round 1 of 15     Rolls ● ● ● "
    assert screen.status == "Press space to roll the dice."


def test_new_game_creates_new_game(play):
    screen = play([1, 1, 1, 1, 1], roll() + choose("Ones") + ["n"])

    assert screen.dice == [0, 0, 0, 0, 0]
    assert screen.held == [False, False, False, False, False]
    assert screen.info == "Round 1 of 15     Rolls ● ● ● "
    assert screen.status == "A new game. Press space to roll the dice."
    assert screen.scores["Total"] == "0"
    assert screen.scores["Ones"] == ""


def test_can_sacrifice_rolls(play):
    screen = play([1, 1, 1, 1, 1], roll() + choose("Twos"))

    assert screen.status == "Twos: 0 points. A sacrifice."
    assert screen.scores["Twos"] == "0"


def test_held_dice_can_be_released(play):
    screen = play([1, 2, 3, 4, 5, 6, 6, 6, 6, 6], roll() + hold(1) + hold(1) + roll())

    assert screen.dice == [6, 6, 6, 6, 6]

import pytest

from yatzy.game import Game  # change yatzy to your package name


def roll_dice(game, *values):
    game.die = iter(values).__next__
    game.roll()


def test_roll():
    game = Game()

    roll_dice(game, 1, 2, 3, 4, 5)

    assert game.dice == [1, 2, 3, 4, 5]


def test_roll_when_no_rolls_left():
    game = Game()
    game.rolls = 0

    assert game.roll() == "No rolls left: choose a category and press enter."


def test_roll_when_one_roll_left():
    game = Game()
    game.rolls = 1

    assert game.roll() == "Choose a category and press enter."


def test_roll_when_two_rolls_left():
    game = Game()
    game.rolls = 2

    assert game.roll() == "Hold dice with 1-5 and roll again, or score."


def test_that_only_three_rolls_are_allowed():
    game = Game()

    game.roll()
    game.roll()
    game.roll()

    assert game.roll() == "No rolls left: choose a category and press enter."
    assert game.rolls == 0


def test_hold_when_dice_not_rolled():
    game = Game()
    assert game.hold(1) == "Roll the dice first."


def test_hold_when_dice_rolled():
    game = Game()
    game.rolls = 2
    assert game.hold(2) == ""


def test_hold_when_no_rolls_left():
    game = Game()
    game.rolls = 0

    assert game.hold(3) == "No rolls left: choose a category."


def test_die_gets_held_and_gets_released():
    game = Game()
    game.rolls = 2
    game.hold(1)

    assert game.held[1]
    game.hold(1)
    assert not game.held[1]


def test_score_returns_correct_message_if_dice_not_rolled():
    game = Game()

    assert game.score(1) == "Roll the dice first."


@pytest.mark.parametrize("category", [6, 7, 17])
def test_score_returns_correct_message_if_category_chosen_is_a_sum(category):
    game = Game()

    assert game.score(category) == "Choose a category, not a sum."


def test_score_category_is_already_used():
    game = Game()

    roll_dice(game, 2, 2, 2, 2, 2)
    game.score(1)
    roll_dice(game, 2, 2, 2, 2, 2)

    assert game.score(1) == "Twos is already used. Choose another category."


def test_score_can_sacrifice():
    game = Game()

    roll_dice(game, 2, 2, 2, 2, 2)

    assert game.score(0) == "Ones: 0 points. A sacrifice."
    assert game.scores["Ones"] == 0


def test_score_can_set_scores():
    game = Game()

    roll_dice(game, 1, 2, 3, 4, 5)

    assert game.score(12) == "Small straight: 15 points."
    assert game.scores["Small straight"] == 15


@pytest.mark.parametrize("turn, expected", [(1, False), (15, False), (16, True)])
def test_is_game_over(turn, expected):
    game = Game()
    game.turn = turn

    assert game.is_game_over() == expected


def test_calculate_upper():
    game = Game()
    for row in range(6):
        face = row + 1
        roll_dice(game, face, face, face, face, face)
        game.score(row)

    assert game.calculate_upper() == (105, True)
    assert game.scores["Bonus"] == 50


def test_calculate_upper_exactly_63_points():
    game = Game()
    for row in range(6):
        other = row
        face = row + 1
        roll_dice(game, face, face, face, other, other)
        game.score(row)

    assert game.calculate_upper() == (63, True)
    assert game.scores["Bonus"] == 50


def test_calculate_upper_below_63_does_not_get_bonus():
    game = Game()
    
    for row in range(6):
        other = row
        face = row + 1
        roll_dice(game, face, face, other, other, other)
        game.score(row)
        
    assert game.calculate_upper() == (42, False)
    
    
def test_calculate_total():
    game = Game()
    game.scores = {"Ones": 4,
                   "Twos": 6,
                   "Threes": 9,
                   "Fours": 12,
                   "Fives": 20,
                   "Sixes": 30,
                   "Bonus": 50,
                   "Small straight": 15}
    
    assert game.calculate_total() == 146
    
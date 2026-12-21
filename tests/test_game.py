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

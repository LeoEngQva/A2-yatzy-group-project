
import pytest

from yatzy.game import Game  # change yatzy to your package name


def roll_dice(game, *values):
    game.die = iter(values).__next__
    game.roll()


def test_roll():
    game = Game()

    roll_dice(game, 1, 2, 3, 4, 5)

    assert game.dice == [1, 2, 3, 4, 5]
    
    
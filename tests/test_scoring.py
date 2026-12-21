import pytest

from yatzy.scoring import score


@pytest.mark.parametrize(
    ("category", "dice", "expected"),
    [
        ("Ones", [1, 1, 2, 3, 4], 2),
        ("Ones", [2, 3, 4, 5, 6], 0),
        ("Twos", [2, 2, 2, 3, 4], 6),
        ("Threes", [3, 3, 3, 3, 5], 12),
        ("Fours", [4, 4, 5, 5, 6], 8),
        ("Fives", [5, 5, 5, 1, 2], 15),
        ("Sixes", [6, 6, 6, 6, 1], 24),
    ],
)
def test_upper_categories(category, dice, expected):
    assert score(category, dice) == expected


@pytest.mark.parametrize(
    ("category", "dice", "expected"),
    [
        ("One pair", [1, 2, 3, 4, 5], 0),
        ("One pair", [2, 2, 3, 4, 5], 4),
        ("One pair", [1, 1, 2, 6, 6], 12),
        ("Two pairs", [1, 1, 4, 5, 6], 0),
        ("Two pairs", [1, 1, 2, 2, 3], 6),
        ("Two pairs", [1, 6, 6, 6, 6], 0),
    ],
)
def test_pair_categories(category, dice, expected):
    assert score(category, dice) == expected


@pytest.mark.parametrize(
    ("category", "dice", "expected"),
    [
        ("Three of a kind", [1, 2, 3, 4, 5], 0),
        ("Three of a kind", [1, 1, 1, 2, 3], 3),
        ("Three of a kind", [2, 2, 2, 2, 2], 6),
        ("Four of a kind", [3, 3, 3, 3, 4], 12),
        ("Four of a kind", [5, 5, 5, 5, 5], 20),
        ("Four of a kind", [1, 2, 3, 4, 5], 0),
    ],
)
def test_three_or_four_of_a_kind(category, dice, expected):
    assert score(category, dice) == expected


@pytest.mark.parametrize(
    ("category", "dice", "expected"),
    [
        ("Small straight", [1, 1, 1, 1, 1], 0),
        ("Small straight", [1, 2, 3, 4, 6], 0),
        ("Small straight", [2, 3, 4, 5, 6], 0),
        ("Small straight", [1, 2, 3, 4, 5], 15),
        ("Large straight", [2, 2, 2, 2, 2], 0),
        ("Large straight", [2, 3, 4, 5, 5], 0),
        ("Large straight", [1, 2, 3, 4, 5], 0),
        ("Large straight", [2, 3, 4, 5, 6], 20),
    ],
)
def test_straight_calculation(category, dice, expected):
    assert score(category, dice) == expected


@pytest.mark.parametrize(
    ("category", "dice", "expected"),
    [
        ("Full house", [1, 1, 1, 2, 2], 7),
        ("Full house", [1, 1, 2, 2, 2], 8),
        ("Full house", [1, 1, 1, 1, 2], 0),
        ("Full house", [1, 1, 1, 1, 1], 0),
        ("Full house", [6, 6, 6, 5, 5], 28),
    ],
)
def test_full_house(category, dice, expected):
    assert score(category, dice) == expected


@pytest.mark.parametrize(
    ("category", "dice", "expected"),
    [
        ("Chance", [1, 2, 3, 4, 5], 15),
        ("Chance", [1, 1, 1, 1, 1], 5),
        ("Chance", [6, 6, 6, 6, 6], 30),
        ("Chance", [1, 2, 4, 5, 6], 18),
        ("Chance", [2, 3, 4, 5, 6], 20),
        ("Chance", [3, 3, 3, 3, 3], 15),
    ],
)
def test_chance(category, dice, expected):
    assert score(category, dice) == expected


@pytest.mark.parametrize(
    ("category", "dice", "expected"),
    [
        ("Yatzy", [1, 1, 1, 1, 1], 50),
        ("Yatzy", [2, 2, 2, 2, 2], 50),
        ("Yatzy", [3, 3, 3, 3, 3], 50),
        ("Yatzy", [4, 4, 4, 4, 4], 50),
        ("Yatzy", [5, 5, 5, 5, 5], 50),
        ("Yatzy", [6, 6, 6, 6, 6], 50),
        ("Yatzy", [1, 1, 1, 1, 2], 0),
        ("Yatzy", [1, 2, 2, 2, 2], 0),
        ("Yatzy", [5, 5, 5, 5, 4], 0),
        ("Yatzy", [1, 2, 3, 4, 5], 0),
    ],
)
def test_yatzy(category, dice, expected):
    assert score(category, dice) == expected

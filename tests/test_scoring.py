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
        pytest.param(
            "Two pairs",
            [1, 6, 6, 6, 6],
            0,
            marks=pytest.mark.xfail(
                strict=True,
                reason="bug: Yatzy should not count two of the same pair",
            ),)
    ]
)
def test_pair_categories(category, dice, expected):
    assert score(category, dice) == expected
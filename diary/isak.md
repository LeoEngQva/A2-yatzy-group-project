# Isak's diary

## Up until 17/12-2026
Up until this day we have all worked together on the majority of the work, therefore no entries. I've shared the findings of Leo and Felix. 
## 17/12-2026
Today we worked on the last part of the code split before we start working on our parts individually. I will be working on `scoring.py`. Because of varying lengths of the files, we may aid eachother if needed to even the workload.
## 20/12-2026
I started my refactoring of `scoring.py` by identifying present code smells. The file had only one __long function__ and it had __mysterious names__, __duplicated code__ and __repeated conditionals__. It also had some __magic numbers__ and __primitive obsession__. I however decided to keep some of them.

I started by changing all the names to make the code easier to read. I then split all the calculations into seperate functions, and joined some where the calculations were mostly the same.
### Ones to sixes original implementation
```python
if c == "Ones":
        return n[1] * 1
    elif c == "Twos":
        return n[2] * 2
    elif c == "Threes":
        return n[3] * 3
    elif c == "Fours":
        return n[4] * 4
    elif c == "Fives":
        return n[5] * 5
    elif c == "Sixes":
        return n[6] * 6
```
### Ones to sixes new implementation:
```python
DIE_FACE_VALUE = {
    "Ones": 1, 
    "Twos": 2, 
    "Threes": 3, 
    "Fours": 4, 
    "Fives": 5, 
    "Sixes": 6
    }

def sum_of_dice_faces(category, numbers):
    value = DIE_FACE_VALUE[category]
    return numbers[value] * value
```
This removes duplicate code.

Some calculations were merged into one function.
### Original one pair and two pairs implementation:
```python
elif c == "One pair":
        for v in range(1, 7):
            if n[v] >= 2:
                return v * 2
        return 0
    elif c == "Two pairs":
        p = []
        for v in range(1, 7):
            if n[v] >= 2:
                p.append(v)
            if n[v] >= 4:
                p.append(v)
        if len(p) >= 2:
            return p[-1] * 2 + p[-2] * 2
        return 0
```
### New version:
```python
def pair_calculation(category, numbers):
    pairs = []
    for value in range(1, 7):
        if numbers[value] >= 2:
            pairs.append(value)

    if category == "One pair":
        return pairs[-1] * 2 if pairs else 0
    return pairs[-1] * 2 + pairs[-2] * 2 if len(pairs) >= 2 else 0
```
This allowed for reduction in duplicate code. 

Three of a kind and Four of a kind along with Small and Large Straight were also merged in a similar manner, they are `three_or_four_of_a_kind` and `straight_calculation`

## 21/12-2026
Today I kept working by writing unit tests for all the categories in `scoring.py`. I wrote tests for each category, to verify that they return correct values. 
### Tests for Ones to Sixes:
```python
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
```
Every test has a similar layout, with `@pytest.mark.parametrize` to set the category, dice and expected result of a simulated roll. Every test then calls `assert score(category, dice) == expected`. 

The other tests I wrote were:
- `test_pair_categories` - For One pair and Two pairs

- `test_three_or_four_of_a_kind` - For Three of a kind and Four of a kind 

- `test_straight_calculation` - For Small Straight and Large Straight 

- `test_full_house` 

- `test_chance`

- `test_yatzy`

The tests were written to return correct values according to the rules. That meant bugs were found. Some tests failed and were marked with `Xfail`, and the bugs were fixed. I found and removed bugs in the calculations for __One Pair__, __Two Pairs__ and __Full House__.

__One Pair__ returned the lowest pair found, when it should return the highest.

__Two Pairs__ allowed for two of the same pair, when they should be unique.

__Full House__ allowed for 5 of the same numbers to return points. In normal Yatzy rules full house is 3 dice of the same number, and a pair. The pair and the 3 dice should not have the same values.
### After merging:
Together we merged all of our branches into main. We identified the now failing characterisation tests after removing bugs from all of our parts. Together we rewrote the tests as necessary to pass, and verified that the calculations were correct before committing.
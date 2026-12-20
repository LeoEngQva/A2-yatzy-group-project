def sum_of_dice_faces(category, numbers):
    value = DIE_FACE_VALUE[category]
    return numbers[value] * value

def pair_calculation(category, numbers):
    points = []
    for value in range(1, 7):
        if numbers[value] >= 2:
            points.append(value)
        if numbers[value] >= 4:
            points.append(value)

    if category == "One pair":
        return points[0] * 2 if points else 0
    return points[-1] * 2 + points[-2] * 2 if len(points) >= 2 else 0

def three_or_four_of_a_kind(category, numbers):
    goal = 3 if category == "Three of a kind" else 4
    for value in range(6, 0, -1):
        if numbers[value] >= goal:
            return value * goal
    return 0

def straight_calculation(category, numbers):
    start, end, points = (1, 6, 15) if category == "Small straight" else (2, 7, 20)
    for value in range(start, end):
        if numbers[value] != 1:
            return 0
    return points

def full_house(numbers, dice):
    if 3 in numbers and 2 in numbers or 5 in numbers:
        return sum(dice)
    return 0

def chance(dice):
    return sum(dice)

def yatzy(numbers):
    if 5 in numbers:
        return 50
    return 0

categories = [
    "Ones",
    "Twos",
    "Threes",
    "Fours",
    "Fives",
    "Sixes",
    "One pair",
    "Two pairs",
    "Three of a kind",
    "Four of a kind",
    "Small straight",
    "Large straight",
    "Full house",
    "Chance",
    "Yatzy",
]

CALCULATION_FUNCTION = {
    "Ones": lambda category, numbers, dice: sum_of_dice_faces(category, numbers),
    "Twos": lambda category, numbers, dice: sum_of_dice_faces(category, numbers),
    "Threes": lambda category, numbers, dice: sum_of_dice_faces(category, numbers),
    "Fours": lambda category, numbers, dice: sum_of_dice_faces(category, numbers),
    "Fives": lambda category, numbers, dice: sum_of_dice_faces(category, numbers),
    "Sixes": lambda category, numbers, dice: sum_of_dice_faces(category, numbers),
    "One pair": lambda category, numbers, dice: pair_calculation(category, numbers),
    "Two pairs": lambda category, numbers, dice: pair_calculation(category, numbers),
    "Three of a kind": lambda category, numbers, dice: three_or_four_of_a_kind(category, numbers),
    "Four of a kind": lambda category, numbers, dice: three_or_four_of_a_kind(category, numbers),
    "Small straight": lambda category, numbers, dice: straight_calculation(category, numbers),
    "Large straight": lambda category, numbers, dice: straight_calculation(category, numbers),
    "Full house": lambda category, numbers, dice: full_house(numbers, dice),
    "Chance": lambda category, numbers, dice: chance(dice),
    "Yatzy": lambda category, numbers, dice: yatzy(numbers)

}

DIE_FACE_VALUE = {
    "Ones": 1,
    "Twos": 2,
    "Threes": 3,
    "Fours": 4,
    "Fives": 5,
    "Sixes": 6
}

def score(category, dice):  # noqa: C901
    # count the dice
    numbers = [0, 0, 0, 0, 0, 0, 0]
    for number in dice:
        numbers[number] = numbers[number] + 1
    category_function = CALCULATION_FUNCTION[category]
    return category_function(category, numbers, dice)


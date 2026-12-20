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
    if category == "Ones":
        return sum_of_dice_faces(category, numbers)
    elif category == "Twos":
        return sum_of_dice_faces(category, numbers)
    elif category == "Threes":
        return sum_of_dice_faces(category, numbers)
    elif category == "Fours":
        return sum_of_dice_faces(category, numbers)
    elif category == "Fives":
        return sum_of_dice_faces(category, numbers)
    elif category == "Sixes":
        return sum_of_dice_faces(category, numbers)
    elif category == "One pair" or category == "Two pairs":
        return pair_calculation(category, numbers)
    elif category == "Three of a kind":
        for value in range(6, 0, -1):
            if numbers[value] >= 3:
                return value * 3
        return 0
    elif category == "Four of a kind":
        for value in range(6, 0, -1):
            if numbers[value] >= 4:
                return value * 4
        return 0
    elif category == "Small straight":
        if numbers[1] == 1 and numbers[2] == 1 and numbers[3] == 1 and numbers[4] == 1 and numbers[5] == 1:
            return 15
        return 0
    elif category == "Large straight":
        if numbers[2] == 1 and numbers[3] == 1 and numbers[4] == 1 and numbers[5] == 1 and numbers[6] == 1:
            return 20
        return 0
    elif category == "Full house":
        if 3 in numbers and 2 in numbers or 5 in numbers:
            return sum(dice)
        return 0
    elif category == "Chance":
        return sum(dice)
    elif category == "Yatzy":
        if 5 in numbers:
            return 50
        return 0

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

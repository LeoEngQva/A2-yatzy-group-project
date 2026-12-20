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


def score(category, dice):  # noqa: C901
    # count the dice
    numbers = [0, 0, 0, 0, 0, 0, 0]
    for number in dice:
        numbers[number] = numbers[number] + 1
    if category == "Ones":
        return numbers[1] * 1
    elif category == "Twos":
        return numbers[2] * 2
    elif category == "Threes":
        return numbers[3] * 3
    elif category == "Fours":
        return numbers[4] * 4
    elif category == "Fives":
        return numbers[5] * 5
    elif category == "Sixes":
        return numbers[6] * 6
    elif category == "One pair":
        for value in range(1, 7):
            if numbers[value] >= 2:
                return value * 2
        return 0
    elif category == "Two pairs":
        points = []
        for value in range(1, 7):
            if numbers[value] >= 2:
                points.append(value)
            if numbers[value] >= 4:
                points.append(value)
        if len(points) >= 2:
            return points[-1] * 2 + points[-2] * 2
        return 0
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



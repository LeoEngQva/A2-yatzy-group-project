import random

from . import scoring

STARTING_TURN = 1
STARTING_ROLLS = 3
NUMBER_OF_DICE = 5
NOT_ROLLED = 0
BONUS_LIMIT = 63
BONUS_SCORE = 50
LAST_TURN = 15
UPPER_CATEGORIES = scoring.categories[:6]

"""Creates a dictionary that translates the row number from app to category"""
ROW_TO_CATEGORY = dict(
    enumerate([*scoring.categories[:6], None, None, *scoring.categories[6:], None])
)


class Game:
    def __init__(self, die=lambda: random.randint(1, 6)):
        self.die = die
        self.new_game()

    def new_game(self):
        self.dice = [NOT_ROLLED] * NUMBER_OF_DICE
        self.held = [False] * NUMBER_OF_DICE
        self.rolls = STARTING_ROLLS
        self.scores = {}
        self.turn = STARTING_TURN

    def new_turn(self):
        self.turn = self.turn + 1
        self.rolls = STARTING_ROLLS
        self.held = [False] * NUMBER_OF_DICE
        self.dice = [NOT_ROLLED] * NUMBER_OF_DICE

    def roll(self):
        if self.rolls == 0:
            return "No rolls left: choose a category and press enter."

        for i in range(NUMBER_OF_DICE):
            if not self.held[i]:
                self.dice[i] = self.die()
        self.rolls = self.rolls - 1

        if self.rolls == 0:
            return "Choose a category and press enter."

        return "Hold dice with 1-5 and roll again, or score."

    def hold(self, i):
        if self.rolls == STARTING_ROLLS:
            return "Roll the dice first."
        elif self.rolls == 0:
            return "No rolls left: choose a category."
        else:
            self.held[i] = not self.held[i]
            return ""

    def decide_bonus(self):

        upper, bonus = self.calculate_upper()
        total = self.calculate_total()

        return total, upper, bonus

    def calculate(self, category):
        points = scoring.score(category, self.dice)
        return points

    def score(self, row):
        category = ROW_TO_CATEGORY[row]
        if category is None:
            return "Choose a category, not a sum."
        if self.rolls == STARTING_ROLLS:
            return "Roll the dice first."
        if category in self.scores:
            return category + " is already used. Choose another category."
        points = self.calculate(category)
        self.scores[category] = points
        self.new_turn()
        if points == 0:
            return category + ": 0 points. A sacrifice."
        else:
            return category + ": " + str(points) + " points."

    def is_game_over(self):
        return self.turn > LAST_TURN

    def dice_state(self, i):
        return self.held[i], self.dice[i] == NOT_ROLLED, self.dice[i]

    def current_state(self, category):
        return self.rolls < STARTING_ROLLS, self.scores, category in self.scores

    def calculate_upper(self):
        upper = 0
        for category in UPPER_CATEGORIES:
            if category in self.scores:
                upper += self.scores[category]
        bonus = upper >= BONUS_LIMIT
        if bonus:
            self.scores["Bonus"] = BONUS_SCORE
        return upper, bonus

    def calculate_total(self):
        total = 0
        for category in self.scores:
            total += self.scores[category]
        return total

    def calculate_highest_score(self):
        highest_score = 0
        highest_category = ""
        for category in scoring.categories:
            points = self.calculate(category)
            if points > highest_score and category not in self.scores:
                highest_score = points
                highest_category = category
        return highest_category

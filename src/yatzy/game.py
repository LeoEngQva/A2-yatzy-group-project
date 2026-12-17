# new: a game without a user interface
import random

from . import scoring


class Game:
    def __init__(self):
        self.d = [0, 0, 0, 0, 0]
        self.h = [False, False, False, False, False]
        self.r = 3
        self.sc = {}
        self.turn = 1

    def new_game(self):
        self.d = [0, 0, 0, 0, 0]
        self.h = [False, False, False, False, False]
        self.r = 3
        self.sc = {}
        self.turn = 1

    def new_turn(self):
        self.turn = self.turn + 1
        self.r = 3
        self.h = [False, False, False, False, False]
        self.d = [0, 0, 0, 0, 0]

    def roll(self):
        if self.r == 0:
            return "No rolls left: choose a category and press enter."
        # if self.turn > 15:
        #     return
        for i in range(5):
            if not self.h[i]:
                self.d[i] = random.randint(1, 6)
        self.r = self.r - 1

        if self.r == 0:
            return "Choose a category and press enter."

        return "Hold dice with 1-5 and roll again, or score."

    def hold(self, i):
        # you can only hold after the first roll
        if self.r == 3:
            return "Roll the dice first."
        elif self.r == 0:
            return "No rolls left: choose a category."
        else:
            self.h[i] = not self.h[i]
            return ""

    def decide_bonus(self):
        u = 0
        for x in scoring.categories[:6]:
            if x in self.sc:
                u = u + self.sc[x]
        tot = 0
        for x in self.sc:
            tot = tot + self.sc[x]
        # bonus if 63 or more
        if u > 63:
            tot = tot + 50
        return tot, u, u > 63

    def calculate(self, c):
        p = scoring.calc(c, self.d)
        self.sc[c] = p
        return p

    def score(self, row):
        c = scoring.categories[0]
        if row < 6:
            c = scoring.categories[row]
        elif row == 6 or row == 7 or row == 17:
            return "Choose a category, not a sum."
        else:
            c = scoring.categories[row - 2]
        if self.r == 3:
            return "Roll the dice first."
        if c in self.sc:
            return c + " is already used. Choose another category."
        p = self.calculate(c)
        self.new_turn()
        if p == 0:
            return c + ": 0 points. A sacrifice."
        else:
            return c + ": " + str(p) + " points."

    def is_game_over(self):
        return self.turn > 15

    def dice_state(self, i):
        return self.h[i], self.d[i] == 0, self.d[i]

    def current_state(self, c):
        return self.r < 3, self.d, self.sc, c in self.sc

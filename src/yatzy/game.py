#new: a game without a user interface

class Game:

    def __init__(self):
        super().__init__()
        self.d = [0, 0, 0, 0, 0]
        self.h = [False, False, False, False, False]
        self.r = 3
        self.sc = {}
        self.turn = 1
        self.msg = ""


from textual.app import ComposeResult
from textual.binding import Binding
from textual.containers import Vertical
from textual.screen import ModalScreen
from textual.widgets import Static


class EndScreen(ModalScreen):
    """The screen at the end of the game."""

    BINDINGS = [
        Binding("n", "new", "New game"),
        Binding("N", "new_game", show=False),
        Binding("q", "quit", "Quit"),
        Binding("Q", "quit", show=False),
    ]

    def __init__(self, total, upper, bonus):
        super().__init__(id="end")
        self.total = total
        self.upper = upper
        self.bonus = bonus

    def compose(self) -> ComposeResult:
        if self.total >= 300:
            verdict = "Outstanding! A score for the wall."
        elif self.total >= 250:
            verdict = "Very good! The dice liked you."
        elif self.total >= 200:
            verdict = "Good game."
        elif self.total >= 150:
            verdict = "Not bad. The dice were against you."
        else:
            verdict = "Better luck next time."
        bonus = "Bonus: yes, 50 points" if self.bonus else "Bonus: no"
        with Vertical(id="dialog"):
            yield Static("GAME OVER", id="title")
            yield Static(str(self.total), id="final")
            yield Static("Upper section: " + str(self.upper) + "   " + bonus, id="details")
            yield Static(verdict, id="verdict")
            yield Static("[b]n[/b] new game    [b]q[/b] quit", id="keys")

    def action_new(self):
        self.app.pop_screen()
        self.app.new_game()

    def action_quit(self):
        self.app.exit()

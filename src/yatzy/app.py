"""Yatzy in the terminal."""

from rich.text import Text
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal, Vertical
from textual.screen import ModalScreen
from textual.widgets import DataTable, Footer, Header, Static

from . import game, scoring

# the categories

# pips for each side of the die, row by row
faces = {
    0: ["         ", "    ?    ", "         "],
    1: ["         ", "    ●    ", "         "],
    2: [" ●       ", "         ", "       ● "],
    3: [" ●       ", "    ●    ", "       ● "],
    4: [" ●     ● ", "         ", " ●     ● "],
    5: [" ●     ● ", "    ●    ", " ●     ● "],
    6: [" ●     ● ", " ●     ● ", " ●     ● "],
}


class EndScreen(ModalScreen):
    """The screen at the end of the game."""

    BINDINGS = [
        Binding("n", "new", "New game"),
        Binding("q", "quit", "Quit"),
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


class YatzyApp(App):
    """The game."""

    TITLE = "Yatzy"
    CSS_PATH = "yatzy.tcss"
    BINDINGS = [
        Binding("space", "roll", "Roll"),
        Binding("1", "hold(0)", "Hold", key_display="1-5"),
        Binding("2", "hold(1)", "Hold 2", show=False),
        Binding("3", "hold(2)", "Hold 3", show=False),
        Binding("4", "hold(3)", "Hold 4", show=False),
        Binding("5", "hold(4)", "Hold 5", show=False),
        Binding("enter", "score", "Score"),
        Binding("n", "new_game", "New game"),
        Binding("q", "quit", "Quit"),
    ]

    def __init__(self):
        super().__init__()
        self.msg = ""
        self.game = game.Game()

    def compose(self) -> ComposeResult:
        yield Header()
        with Horizontal(id="main"):
            with Vertical(id="left"):
                with Horizontal(id="dice"):
                    for i in range(5):
                        yield Static(id="die" + str(i), classes="die")
                yield Static(id="info")
                yield Static(id="status")
            yield DataTable(id="scorecard", cursor_type="row", zebra_stripes=True)
        yield Footer()

    def on_mount(self):
        table = self.query_one(DataTable)
        table.border_title = "Scorecard"
        table.add_column("Category", key="cat", width=15)
        table.add_column("Score", key="score", width=5)
        table.add_column("Possible", key="possible", width=8)
        for category in scoring.categories[:6]:
            table.add_row(category, "", "", key=category)
        table.add_row(Text("Sum", style="bold"), "", "", key="Sum")
        table.add_row(Text("Bonus", style="bold"), "", "", key="Bonus")
        for category in scoring.categories[6:]:
            table.add_row(category, "", "", key=category)
        table.add_row(Text("Total", style="bold"), "", "", key="Total")
        table.focus()
        self.msg = "Press space to roll the dice."
        self.show()

    def new_game(self):
        self.game.new_game()
        self.msg = "A new game. Press space to roll the dice."
        self.query_one(DataTable).move_cursor(row=0)
        self.show()

    def action_new_game(self):
        self.new_game()

    def action_roll(self):
        self.msg = self.game.roll()
        self.show()

    def action_hold(self, i):
        # you can only hold after the first roll
        self.msg = self.game.hold(i)
        self.show()

    def action_score(self):  # noqa: C901
        table = self.query_one(DataTable)
        row = table.cursor_row
        # the rows Sum and Bonus are between the sections
        self.msg = self.game.score(row)
        self.show()
        if self.game.is_game_over():
            total, upper, bonus = self.game.decide_bonus()
            self.push_screen(EndScreen(total, upper, bonus))

    def on_data_table_row_selected(self, event):
        self.action_score()

    def show_dice(self):
        for i in range(5):
            die_face = self.query_one("#die" + str(i), Static)
            txt = Text()
            dice_held, dice_zero, dice_value = self.game.dice_state(i)
            if dice_held:
                style = "bold yellow"
            elif dice_zero == 0:
                style = "grey50"
            else:
                style = "bold white"
            txt.append("╭─────────╮\n", style=style)
            for line in faces[dice_value]:
                txt.append("│" + line + "│\n", style=style)
            txt.append("╰─────────╯\n", style=style)
            if dice_held:
                txt.append("   HELD    ", style="bold black on yellow")
            else:
                txt.append("     " + str(i + 1) + "     ", style="grey50")
            die_face.update(txt)
            die_face.set_class(dice_held, "held")
        return die_face

    def show_scorecard(self):
        table = self.query_one(DataTable)
        total, upper, bonus = self.game.decide_bonus()
        for category in scoring.categories:
            has_rolled, score, category_used = self.game.current_state(category)
            if category_used:
                table.update_cell(category, "score", Text(str(score[category]), style="bold"))
                table.update_cell(category, "possible", "")
            else:
                table.update_cell(category, "score", "")
                if has_rolled:
                    points = self.game.calculate(category)
                    table.update_cell(
                        category,
                        "possible",
                        Text(str(points), style="green" if points > 0 else "grey50"),
                    )
                else:
                    table.update_cell(category, "possible", "")

        table.update_cell("Sum", "score", Text(str(upper), style="bold"))
        table.update_cell("Sum", "possible", Text(str(upper) + "/63", style="grey50"))
        if bonus:
            table.update_cell("Bonus", "score", Text("50", style="bold green"))
        else:
            table.update_cell("Bonus", "score", "")
        table.update_cell("Total", "score", Text(str(total), style="bold yellow"))
        return table

    def show_info(self):
        if self.game.is_game_over():
            info = "Game over"
        else:
            info = (
                "Round "
                + str(self.game.turn)
                + " of 15     Rolls "
                + "● " * self.game.rolls
                + "○ " * (3 - self.game.rolls)
            )
        self.query_one("#info", Static).update(info)
        self.query_one("#status", Static).update(self.msg)

    def show(self):  # noqa: C901
        self.show_dice()
        self.show_scorecard()
        self.show_info()

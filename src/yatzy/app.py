"""Yatzy in the terminal."""

from rich.text import Text
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal, Vertical
from textual.widgets import DataTable, Footer, Header, Static

from . import game, scoring
from .widgets import EndScreen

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
        Binding("N", "new_game", show=False),
        Binding("q", "quit", "Quit"),
        Binding("Q", "quit", show=False),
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
        table = self.setup_scorecard()
        table.focus()
        self.msg = "Press space to roll the dice."
        self.update_display()

    def setup_scorecard(self):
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
        return table

    def new_game(self):
        self.game.new_game()
        self.msg = "A new game. Press space to roll the dice."
        self.query_one(DataTable).move_cursor(row=0)
        self.update_display()

    def action_new_game(self):
        self.new_game()

    def action_roll(self):
        self.msg = self.game.roll()
        self.update_display()

    def action_hold(self, i):
        # you can only hold after the first roll
        self.msg = self.game.hold(i)
        self.update_display()

    def action_score(self):
        table = self.query_one(DataTable)
        row = table.cursor_row
        # the rows Sum and Bonus are between the sections
        self.msg = self.game.score(row)
        self.update_display()
        if self.game.is_game_over():
            total, upper, bonus = self.game.decide_bonus()
            self.push_screen(EndScreen(total, upper, bonus))

    def on_data_table_row_selected(self):
        self.action_score()

    def show_dice(self):
        for i in range(5):
            die_face = self.query_one("#die" + str(i), Static)
            dice_held, dice_zero, dice_value = self.game.dice_state(i)

            text = self.render_die(i, dice_held, dice_zero, dice_value)

            die_face.update(text)
            die_face.set_class(dice_held, "held")

    def render_die(self, i, dice_held, dice_zero, dice_value):
        text = Text()

        if dice_held:
            style = "bold yellow"
        elif dice_zero == 0:
            style = "grey50"
        else:
            style = "bold white"
        text.append("╭─────────╮\n", style=style)
        for line in faces[dice_value]:
            text.append("│" + line + "│\n", style=style)
        text.append("╰─────────╯\n", style=style)
        if dice_held:
            text.append("   HELD    ", style="bold black on yellow")
        else:
            text.append("     " + str(i + 1) + "     ", style="grey50")

        return text

    def show_scorecard(self):
        table = self.query_one(DataTable)
        total, upper, bonus = self.game.decide_bonus()

        self.show_scorecard_categories(table)
        self.show_scorecard_totals(table, upper, bonus, total)

    def show_scorecard_categories(self, table):
        for category in scoring.categories:
            has_rolled, score, category_used = self.game.current_state(category)
            if category_used:
                table.update_cell(category, "score", Text(str(score[category]), style="bold"))
                table.update_cell(category, "possible", "")
                continue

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

    def show_scorecard_totals(self, table, upper, bonus, total):
        table.update_cell("Sum", "score", Text(str(upper), style="bold"))
        table.update_cell("Sum", "possible", Text(str(upper) + "/63", style="grey50"))

        if bonus:
            table.update_cell("Bonus", "score", Text("50", style="bold green"))
        else:
            table.update_cell("Bonus", "score", "")
        table.update_cell("Total", "score", Text(str(total), style="bold yellow"))

    def show_info(self):
        if self.game.is_game_over():
            info = "Game over"
        else:
            info = (
                f"Round {self.game.turn} of 15     Rolls "
                f"{'● ' * self.game.rolls}"
                f"{'○ ' * (3 - self.game.rolls)}"
            )
        self.query_one("#info", Static).update(info)
        self.query_one("#status", Static).update(self.msg)

    def update_display(self):
        self.show_dice()
        self.show_scorecard()
        self.show_info()

import random

import flet as ft

# TODO (Step 2): build a list of 5-letter words. Write them in CAPITAL letters.
WORDS = []

COLORS = {
    "green": ft.Colors.GREEN_600,
    "yellow": ft.Colors.AMBER_500,
    "gray": ft.Colors.GREY_700,
}


def pick_word():
    """Return a random word from WORDS."""
    # TODO (Step 2): pick a random word from your list. Until then, the answer is always APPLE.
    return "APPLE"


def check_guess(guess, answer):
    """Compare a guess to the answer. Return a list of 5 colors, one per letter.

    Each item is "green", "yellow" or "gray".
    For example check_guess("CRANE", "APPLE") should give
    ["gray", "gray", "yellow", "gray", "green"]
    """
    # TODO (Step 3)
    return ["gray"] * 5


class WordleGame:
    def __init__(self, page: ft.Page, go_home):
        self.page = page
        self.go_home = go_home

        self.answer = pick_word()
        self.current_row = 0
        self.game_over = False

        self.status = ft.Text("Guess the 5-letter word. You have 6 tries.", size=20, color=ft.Colors.WHITE)
        self.guess_input = ft.TextField(
            label="Your guess",
            max_length=5,
            width=200,
            capitalization=ft.TextCapitalization.CHARACTERS,
            on_submit=self.on_submit,
        )
        self.submit_button = ft.Button("Guess", on_click=self.on_submit)
        self.grid = [[self.make_cell() for _ in range(5)] for _ in range(6)]  # 6 tries, 5 letters each

    def make_cell(self):
        return ft.Container(
            content=ft.Text("", size=30, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
            width=60,
            height=60,
            bgcolor=ft.Colors.BLUE_GREY_900,
            border_radius=8,
            alignment=ft.Alignment(0, 0),
        )

    def on_submit(self, e):
        if self.game_over:
            return

        guess = self.guess_input.value.strip().upper()
        if len(guess) != 5 or not guess.isalpha():
            self.status.value = "Type a word with exactly 5 letters."
            self.page.update()
            return

        # Show the guess in the current row, colored by check_guess
        colors = check_guess(guess, self.answer)
        for i in range(5):
            cell = self.grid[self.current_row][i]
            cell.content.value = guess[i]
            cell.bgcolor = COLORS[colors[i]]

        self.current_row += 1
        self.guess_input.value = ""
        self.status.value = f"Try {self.current_row + 1} of 6" if self.current_row < 6 else ""

        # TODO (Step 4): did the player win? Did they run out of tries? Use end_game().

        self.page.update()

    def end_game(self, message):
        self.game_over = True
        self.status.value = message
        self.guess_input.disabled = True
        self.submit_button.disabled = True
        self.page.update()

    def build(self):
        grid_rows = [
            ft.Row(row, alignment=ft.MainAxisAlignment.CENTER, spacing=8) for row in self.grid
        ]

        return ft.Column(
            [
                ft.Text("Wordle", size=36, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                ft.Column(grid_rows, spacing=8),
                self.status,
                ft.Row(
                    [self.guess_input, self.submit_button],
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
                ft.Button("Back to Arcade", on_click=self.go_home),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=15,
        )


def show_wordle(page: ft.Page, go_home):
    page.clean()
    page.padding = 20
    page.bgcolor = ft.Colors.BLUE_GREY_800
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    game = WordleGame(page, go_home)
    page.add(game.build())
    page.update()

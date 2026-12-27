import flet as ft


class TicTacToe:
    """Two players share one device. X goes first, then O, and so on."""

    def __init__(self, page: ft.Page, go_home):
        self.page = page
        self.go_home = go_home

        self.board = [""] * 9  # 9 cells, numbered 0-8 from top-left to bottom-right
        self.current_player = "X"
        self.game_over = False

        self.status = ft.Text("Player X's turn", size=24, color=ft.Colors.WHITE)
        self.cells = [self.make_cell(i) for i in range(9)]

    def make_cell(self, index):
        return ft.Container(
            content=ft.Text("", size=48, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
            width=100,
            height=100,
            bgcolor=ft.Colors.INDIGO_700,
            border_radius=12,
            alignment=ft.Alignment(0, 0),
            data=index,
        )

    def on_cell_click(self, e):
        if self.game_over:
            return

        index = e.control.data
        if self.board[index] != "":
            return 

        # Puts the current player's mark on the board and on the screen
        self.board[index] = self.current_player
        e.control.content.value = self.current_player

        # TODO (Step 3): check if this move won the game
        # TODO (Step 4): check if the board is full (a draw)

        # Switch turns
        self.current_player = "O" if self.current_player == "X" else "X"
        self.status.value = f"Player {self.current_player}'s turn"

    def check_winner(self):
        """Return "X" or "O" if that player has three in a row. Otherwise return None."""
        # TODO (Step 3)
        return None

    def end_game(self, message):
        self.game_over = True
        self.status.value = message
        self.page.update()

    def build(self):
        rows = []
        for r in range(3):
            row_cells = self.cells[r * 3 : r * 3 + 3]
            rows.append(ft.Row(row_cells, alignment=ft.MainAxisAlignment.CENTER, spacing=10))

        return ft.Column(
            [
                ft.Text("Tic-Tac-Toe", size=36, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                self.status,
                ft.Column(rows, spacing=10),
                ft.Button("Back to Arcade", on_click=self.go_home),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20,
        )


def show_tictactoe(page: ft.Page, go_home):
    page.clean()
    page.padding = 20
    page.bgcolor = ft.Colors.INDIGO_900
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    game = TicTacToe(page, go_home)
    page.add(game.build())
    page.update()

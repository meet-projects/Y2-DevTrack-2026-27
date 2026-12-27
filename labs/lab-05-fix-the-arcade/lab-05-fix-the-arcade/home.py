import flet as ft
from games.tictactoe import show_tictactoe

CREDITS = "Fixed by: "

def show_home(page: ft.Page):
    page.clean()
    page.padding = 0
    page.bgcolor = ft.Colors.BLACK

    width = page.width or 1000
    height = page.height or 700

    def open_tictactoe(e):
        show_tictactoe(page, lambda: show_home(page))

    def open_wordle(e):
        print("Wordle button clicked")

    background = ft.Image(
        src="/arcade.png",
        width=width,
        height=height,
        fit=ft.BoxFit.COVER,
    )

    title = ft.Container(
        content=ft.Text(
            "Welcome to MEET's Arcade",
            size=40,
            weight=ft.FontWeight.BOLD,
            color=ft.Colors.WHITE,
        ),
        bgcolor=ft.Colors.with_opacity(0.6, ft.Colors.BLACK),
        padding=15,
        border_radius=10,
    )

    left_button = ft.Button("Tic-Tac-Toe", on_click=open_tictactoe, width=220, height=70)
    right_button = ft.Button("Wordle", on_click=open_wordle, width=220, height=70)

    buttons = ft.Row(
        [left_button, right_button],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )

    credits = ft.Container(
        content=ft.Text(CREDITS, size=16, color=ft.Colors.WHITE),
        bgcolor=ft.Colors.with_opacity(0.6, ft.Colors.BLACK),
        padding=8,
        border_radius=8,
    )

    layout = ft.Column(
        [
            ft.Row([title], alignment=ft.MainAxisAlignment.CENTER),
            ft.Container(content=buttons, expand=True),
            ft.Row([credits], alignment=ft.MainAxisAlignment.CENTER),
        ],
        width=width - 60,
        height=height - 60,
    )

    page.add(
        ft.Stack(
            [background, ft.Container(content=layout, padding=30, width=width, height=height)],
            width=width,
            height=height,
        )
    )
    page.update()

import flet as ft

from home import show_home


def main(page: ft.Page):
    page.title = "MEET's Arcade"
    show_home(page)


ft.run(main, assets_dir="assets")

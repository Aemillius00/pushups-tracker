import flet as ft
from logic import CoinsManager
from ui.controls import TopPanel
from ui.grid import BrickGrid


def main(page: ft.Page):
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.scroll = ft.ScrollMode.AUTO

    manager = CoinsManager()

    def add_coins(e):
        if manager.add_coins(panel.get_input()):
            panel.update_coins(manager.coins)
            panel.clear_input()

    def clear_table(e):
        grid.clear()

    def toggle_brick(e):
        if grid.is_empty(e.control):
            if manager.try_spend_coin():
                grid.paint(e.control)
                panel.update_coins(manager.coins)

    panel = TopPanel(
        initial_coins=manager.coins,
        on_add_click=add_coins,
        on_clear_click=clear_table,
    )
    grid = BrickGrid(on_brick_click=toggle_brick)

    page.add(panel.view, grid.view)


ft.run(main)
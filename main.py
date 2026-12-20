import flet as ft
from logic import CoinsManager
from storage import load_progress, save_progress, save_background, load_background
from ui.background import set_page_background
from ui.controls import TopPanel
from ui.grid import BrickGrid
from ui.notifications import NotificationService


def main(page: ft.Page):
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.scroll = ft.ScrollMode.AUTO

    picker = ft.FilePicker()
    page.services.append(picker)
    set_page_background(page, load_background())

    notifier = NotificationService(page)

    saved = load_progress()
    manager = CoinsManager(start_coins=saved["coins"])

    def save_all():
        save_progress(manager.coins, grid.get_filled())

    def add_coins(e):
        if manager.add_coins(panel.get_input()):
            panel.update_coins(manager.coins)
            panel.clear_input()
            save_all()

    def clear_table(e):
        grid.clear()
        save_all()

    def toggle_brick(e):
        if grid.is_empty(e.control):
            if manager.try_spend_coin():
                grid.paint(e.control)
                panel.update_coins(manager.coins)
                save_all()

    async def pick_background(e):
        files = await picker.pick_files(
            file_type=ft.FilePickerFileType.IMAGE,
            allow_multiple=False,
            with_data=True,
        )
        if files and files[0].bytes:
            save_background(files[0].bytes)
            set_page_background(page, files[0].bytes)

    async def send_test_notify(e):
        await notifier.send(
            title="Отжимания",
            body=f"В копилке {manager.coins} монет! Самое время закрасить клетки.",
        )

    panel = TopPanel(
        initial_coins=manager.coins,
        on_add_click=add_coins,
        on_clear_click=clear_table,
        on_bg_click=pick_background,
        on_notify_click=send_test_notify,
    )
    grid = BrickGrid(on_brick_click=toggle_brick)

    grid.set_filled(saved["filled"])

    page.add(panel.view, grid.view)


ft.run(main)
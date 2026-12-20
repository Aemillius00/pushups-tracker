import flet as ft
from config import TASK_TITLE


class TopPanel:
    def __init__(self, initial_coins, on_add_click, on_clear_click, on_bg_click, on_notify_click):
        task_name = ft.Text(
            TASK_TITLE,
            size=20,
            weight=ft.FontWeight.BOLD,
            color=ft.Colors.BLUE,
        )

        self.coins_text = ft.Text(
            f"Монет в копилке: {initial_coins}",
            size=18,
            weight=ft.FontWeight.NORMAL,
            color=ft.Colors.YELLOW,
        )

        self.amount_input = ft.TextField(
            label="Сколько монет?",
            width=180,
        )

        add_button = ft.Button(
            content="Добавить",
            on_click=on_add_click,
        )

        input_row = ft.Row(
            controls=[self.amount_input, add_button],
            alignment=ft.MainAxisAlignment.CENTER,
        )

        clear_button = ft.Button(
            content="Удалить записи",
            on_click=on_clear_click,
        )

        bg_button = ft.Button(
            content="Выбрать фон",
            on_click=on_bg_click,
        )

        notify_button = ft.Button(
            content="Уведомление",
            on_click=on_notify_click,
        )

        extra_buttons = ft.Row(
            controls=[bg_button, notify_button],
            alignment=ft.MainAxisAlignment.CENTER,
        )

        self.view = ft.Column(
            controls=[task_name, self.coins_text, clear_button, input_row, extra_buttons],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )

    def update_coins(self, coins):
        self.coins_text.value = f"Монет в копилке: {coins}"

    def get_input(self):
        return self.amount_input.value

    def clear_input(self):
        self.amount_input.value = ""
import flet as ft
from config import GRID_ROWS, GRID_COLS, BRICK_SIZE

EMPTY_COLOR = ft.Colors.GREY
FILLED_COLOR = ft.Colors.YELLOW


class BrickGrid:
    def __init__(self, on_brick_click):
        self.all_rows = []

        for r in range(GRID_ROWS):
            bricks = []

            for i in range(GRID_COLS):
                brick = ft.Container(
                    width=BRICK_SIZE,
                    height=BRICK_SIZE,
                    bgcolor=EMPTY_COLOR,
                    border=ft.Border.all(2, ft.Colors.BLACK),
                    on_click=on_brick_click
                    )
                bricks.append(brick)

            row = ft.Row(
                controls=bricks,
                spacing=0,
                alignment=ft.MainAxisAlignment.CENTER,
            )
            self.all_rows.append(row)
        self.view = ft.Column(controls=self.all_rows, spacing=0)

    def clear(self):
        for row in self.all_rows:
            for brick in row.controls:
                brick.bgcolor = EMPTY_COLOR

    def is_empty(self, brick):
        return brick.bgcolor == EMPTY_COLOR

    def paint(self, brick):
        brick.bgcolor = FILLED_COLOR
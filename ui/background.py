import flet as ft


def set_page_background(page: ft.Page, image_bytes: bytes | None) -> None:
    if image_bytes:
        page.bgcolor = ft.Colors.TRANSPARENT
        page.decoration = ft.BoxDecoration(
            image=ft.DecorationImage(
                src=image_bytes,
                fit=ft.BoxFit.COVER,
                opacity=0.4,
            )
        )
    else:
        page.bgcolor = None
        page.decoration = None
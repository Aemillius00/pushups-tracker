import flet as ft
import flet_notifications as ftn


class NotificationService:
    def __init__(self, page: ft.Page):
        self.page = page
        self.service = ftn.Notifications()
        self.page.services.append(self.service)  # важно прикрепить сервис к page!

    async def send(self, title: str, body: str, notif_id: int = 1) -> bool:
        # На Android 13+ нужно запросить разрешение у пользователя:
        allowed = await self.service.request_permissions()
        if not allowed:
            self.page.show_dialog(
                ft.SnackBar(ft.Text("Уведомления отключены в настройках телефона"))
            )
            return False

        await self.service.show(
            id=notif_id,
            title=title,
            body=body,
        )
        return True
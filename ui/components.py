import flet as ft

class FlagDots(ft.Row):
    def __init__(self, meta):
        super().__init__()
        self.meta = meta or {}
        self.spacing = 5
        self.controls = self._build_dots()

    def _build_dots(self):
        dots = []
        # Main indicator (Superior state)
        main_color = ft.colors.GREEN if self.meta.get("superior") == "HUMAN" else ft.colors.AMBER
        dots.append(ft.Container(width=10, height=10, bgcolor=main_color, border_radius=5, tooltip="Superior State"))
        
        # Historical context dots
        for dot in self.meta.get("dots", []):
            dots.append(ft.Container(width=6, height=6, bgcolor=ft.colors.RED_400, border_radius=3))
        return dots

def stat_box(title, count, color, on_click):
    return ft.Container(
        content=ft.Column([
            ft.Text(title, size=14, weight="bold", color="white"),
            ft.Text(str(count), size=30, weight="w300", color="white")
        ], alignment="center", horizontal_alignment="center"),
        bgcolor=color,
        padding=15,
        border_radius=15,
        width=160,
        height=120,
        on_click=on_click
    )

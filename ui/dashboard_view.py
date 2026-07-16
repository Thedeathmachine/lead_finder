import flet as ft
from core.database import get_session, Entry, Post
from sqlalchemy import func
from ui.components import stat_box

class DashboardView(ft.Column):
    def __init__(self, page):
        super().__init__()
        self.page = page
        self.db = get_session()
        self.city = "Delhi"
        self.stats = {}
        
        self.grid = ft.ResponsiveRow(spacing=15)
        self.controls = [
            ft.Row([
                ft.Text("Sanctuary Dashboard", size=32, weight="bold"),
                ft.IconButton(ft.icons.SETTINGS, on_click=lambda _: self.page.go("/settings"))
            ], alignment="spaceBetween"),
            ft.Divider(),
            ft.Dropdown(
                label="City Context",
                value=self.city,
                options=[ft.dropdown.Option("Delhi"), ft.dropdown.Option("Mumbai")],
                on_change=self.on_city_change
            ),
            self.grid,
            ft.ElevatedButton("Fetch More (Apify)", icon=ft.icons.DOWNLOAD, on_click=self.on_fetch)
        ]
        self.refresh_ui()

    def refresh_ui(self):
        try:
            res = self.db.query(Entry.state, func.count(Entry.id)).join(Post).filter(Post.city == self.city).group_by(Entry.state).all()
            self.stats = {r[0]: r[1] for r in res}
        except: self.stats = {}
        
        for s in ["PENDING", "REVIEW", "REJECTED", "CONTENDER"]:
            if s not in self.stats: self.stats[s] = 0

        self.grid.controls = [
            stat_box("Pending", self.stats["PENDING"], ft.colors.BLUE_700, lambda _: self.page.go("/cards/PENDING")),
            stat_box("Review", self.stats["REVIEW"], ft.colors.ORANGE_800, lambda _: self.page.go("/cards/REVIEW")),
            stat_box("Contender", self.stats["CONTENDER"], ft.colors.GREEN_700, lambda _: self.page.go("/cards/CONTENDER")),
            stat_box("Rejected", self.stats["REJECTED"], ft.colors.RED_800, lambda _: self.page.go("/cards/REJECTED")),
        ]
        if self.page: self.update()

    def on_city_change(self, e):
        self.city = e.data
        self.refresh_ui()

    def on_fetch(self, e):
        # Implementation in Orchestrator Batch 4
        self.page.snack_bar = ft.SnackBar(ft.Text(f"Requesting batch for {self.city}..."))
        self.page.snack_bar.open = True
        self.page.update()

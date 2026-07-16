import flet as ft
from core.config import set_setting, get_setting

class SettingsView(ft.Column):
    def __init__(self, page):
        super().__init__()
        self.page = page
        
        self.apify_token = ft.TextField(label="Apify API Key", password=True, value=get_setting("apify_token", ""))
        self.sheet_id = ft.TextField(label="Google Sheet ID", value=get_setting("sheet_id", ""))
        self.vlm_prompt = ft.TextField(label="VLM Instructions", multiline=True, value=get_setting("vlm_prompt", "Identify all workshops..."))
        
        self.controls = [
            ft.IconButton(ft.icons.ARROW_BACK, on_click=lambda _: page.go("/")),
            ft.Text("Super Admin Settings", size=24, weight="bold"),
            self.apify_token,
            self.sheet_id,
            self.vlm_prompt,
            ft.ElevatedButton("Save Configuration", on_click=self.on_save)
        ]

    def on_save(self, e):
        set_setting("apify_token", self.apify_token.value)
        set_setting("sheet_id", self.sheet_id.value)
        set_setting("vlm_prompt", self.vlm_prompt.value)
        self.page.snack_bar = ft.SnackBar(ft.Text("Settings Persisted to Database"))
        self.page.snack_bar.open = True
        self.page.update()

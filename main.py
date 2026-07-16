import flet as ft
import os, signal, sys
from core.lifecycle import SystemLifecycle
from ui.dashboard_view import DashboardView
from ui.card_view import CardView
from ui.settings_view import SettingsView

# Global Lifecycle Watchdog
lc = SystemLifecycle()

def main(page: ft.Page):
    # 1. Environment Prep
    page.title = "Sanctuary Lead Finder"
    page.theme_mode = ft.ThemeMode.DARK
    page.window_always_on_top = True
    
    # 2. Start Inference Sidecar (Headless)
    # Note: Will use placeholder until GGUF is restored
    lc.start_sidecar()

    def route_change(e):
        page.views.clear()
        route = page.route
        if route == "/":
            page.views.append(ft.View("/", [DashboardView(page)]))
        elif route.startswith("/cards/"):
            state = route.split("/")[-1]
            page.views.append(ft.View(route, [CardView(page, state)]))
        elif route == "/settings":
            page.views.append(ft.View("/settings", [SettingsView(page)]))
        page.update()

    # 3. Complete Kill Logic
    # Triggered when browser tab/app is closed or swiped
    def on_disconnect():
        print("[WATCHDOG] Disconnect detected. Nuking AI Process...")
        lc.nuke()

    page.on_route_change = route_change
    page.on_disconnect = on_disconnect
    page.go("/")

if __name__ == "__main__":
    # Ensure Termux stays high-priority
    os.system("termux-wake-lock")
    # Bind to 0.0.0.0 to ensure Chrome can see the Termux loopback
    ft.app(target=main, port=8550, view=None, host="0.0.0.0")

from modules.gui.queries import (
    get_dashboard_data,
    get_system_status
)


def get_dashboard(selected_city=None):
    return get_dashboard_data(selected_city)


def get_status():
    return get_system_status()

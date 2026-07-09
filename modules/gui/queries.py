from modules.database.storage import get_connection
from modules.settings.manager import get_cities, get_states


def get_dashboard_data(selected_city=None):

    cities = get_cities()
    states = get_states()

    if selected_city and selected_city in cities:
        cities = [selected_city]

    dashboard = {}

    with get_connection() as conn:

        for city in cities:

            dashboard[city] = {}

            for state in states:

                count = conn.execute(
                    """
                    SELECT COUNT(*)
                    FROM leads l
                    JOIN field_values fv
                    ON l.id = fv.lead_id
                    JOIN fields f
                    ON fv.field_id = f.id
                    WHERE l.state = ?
                    AND f.name = 'city'
                    AND fv.value = ?
                    """,
                    (state, city)
                ).fetchone()[0]

                dashboard[city][state] = count

    return dashboard



def get_system_status():

    return {
        "scraper": "Mock",
        "vlm": "Mock",
        "database": "Online"
    }

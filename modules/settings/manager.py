from modules.settings.storage import get_settings_connection


def get_states():

    with get_settings_connection() as conn:

        rows = conn.execute(
            """
            SELECT name
            FROM states
            WHERE active = 1
            ORDER BY display_order
            """
        ).fetchall()

    return [row[0] for row in rows]



def get_cities():

    with get_settings_connection() as conn:

        rows = conn.execute(
            """
            SELECT name
            FROM cities
            WHERE active = 1
            ORDER BY name
            """
        ).fetchall()

    return [row[0] for row in rows]



def get_fields():

    with get_settings_connection() as conn:

        rows = conn.execute(
            """
            SELECT name, field_type, required
            FROM fields
            ORDER BY display_order
            """
        ).fetchall()

    return rows



def get_config(key):

    with get_settings_connection() as conn:

        result = conn.execute(
            """
            SELECT value
            FROM app_config
            WHERE key = ?
            """,
            (key,)
        ).fetchone()

    return result[0] if result else None



def set_config(key, value):

    with get_settings_connection() as conn:

        conn.execute(
            """
            INSERT INTO app_config(key, value)
            VALUES (?, ?)
            ON CONFLICT(key)
            DO UPDATE SET value=excluded.value
            """,
            (key, value)
        )

        conn.commit()

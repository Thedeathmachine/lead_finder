from modules.settings.storage import get_settings_connection


def seed_defaults():

    with get_settings_connection() as conn:

        states = [
            ("pending", 1),
            ("review", 2),
            ("rejected", 3),
            ("contender", 4),
            ("finalised", 5)
        ]

        for name, order in states:
            conn.execute(
                """
                INSERT OR IGNORE INTO states
                (name, display_order)
                VALUES (?, ?)
                """,
                (name, order)
            )


        cities = [
            "Tricity"
        ]

        for city in cities:
            conn.execute(
                """
                INSERT OR IGNORE INTO cities
                (name)
                VALUES (?)
                """,
                (city,)
            )


        fields = [
            ("event_name", "text", 1, 1),
            ("category", "text", 0, 2),
            ("date", "text", 1, 3),
            ("time", "text", 0, 4),
            ("venue", "text", 0, 5),
            ("city", "text", 1, 6),
            ("price", "text", 0, 7),
            ("host_name", "text", 0, 8)
        ]


        for name, field_type, required, order in fields:
            conn.execute(
                """
                INSERT OR IGNORE INTO fields
                (name, field_type, required, display_order)
                VALUES (?, ?, ?, ?)
                """,
                (name, field_type, required, order)
            )


        conn.commit()

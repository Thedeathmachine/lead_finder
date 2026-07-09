from modules.database.storage import get_connection


DEFAULT_FIELDS = [
    ("event_name", "text", 1, 1, 1),
    ("category", "text", 0, 1, 1),
    ("date", "text", 0, 1, 1),
    ("time", "text", 0, 1, 1),
    ("venue", "text", 0, 1, 1),
    ("city", "text", 0, 1, 1),
    ("price", "text", 0, 1, 1),
    ("host_name", "text", 0, 1, 1)
]


def init_fields():
    conn = get_connection()
    cur = conn.cursor()

    for name, field_type, required, editable, exportable in DEFAULT_FIELDS:
        cur.execute(
            """
            INSERT OR IGNORE INTO fields
            (name, field_type, required, editable, exportable)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                name,
                field_type,
                required,
                editable,
                exportable
            )
        )

    conn.commit()
    conn.close()


def get_fields():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT id, name, field_type,
        required, editable, exportable
        FROM fields
        ORDER BY id
        """
    )

    rows = cur.fetchall()

    conn.close()

    return rows


def add_field(name, field_type="text"):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO fields
        (name, field_type)
        VALUES (?, ?)
        """,
        (name, field_type)
    )

    conn.commit()
    conn.close()


def delete_field(name):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM fields WHERE name=?",
        (name,)
    )

    conn.commit()
    conn.close()

from modules.database.storage import get_connection


DEFAULT_STATES = [
    ("Pending", 1, 3),
    ("Review", 2, 10),
    ("Rejected", 3, 5),
    ("Contender", 4, 30),
    ("Final", 5, 30)
]


def init_states():
    conn = get_connection()
    cur = conn.cursor()

    for name, order, retention in DEFAULT_STATES:
        cur.execute(
            """
            INSERT OR IGNORE INTO states
            (name, order_index, retention_days)
            VALUES (?, ?, ?)
            """,
            (name, order, retention)
        )

    conn.commit()
    conn.close()


def get_states():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT id, name, order_index, retention_days
        FROM states
        ORDER BY order_index
        """
    )

    rows = cur.fetchall()

    conn.close()

    return rows


def add_state(name, order_index, retention_days=7):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO states
        (name, order_index, retention_days)
        VALUES (?, ?, ?)
        """,
        (name, order_index, retention_days)
    )

    conn.commit()
    conn.close()

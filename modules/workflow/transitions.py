from modules.database.storage import get_connection


DEFAULT_TRANSITIONS = [
    ("Pending", "Review", "process"),
    ("Review", "Contender", "approve"),
    ("Review", "Rejected", "reject"),
    ("Contender", "Final", "finalize")
]


def init_transitions():

    with get_connection() as conn:

        cur = conn.cursor()

        cur.execute("""
        CREATE TABLE IF NOT EXISTS transitions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            from_state TEXT,
            to_state TEXT,
            action TEXT
        )
        """)

        for from_state, to_state, action in DEFAULT_TRANSITIONS:

            cur.execute(
                """
                INSERT OR IGNORE INTO transitions
                (from_state, to_state, action)
                VALUES (?, ?, ?)
                """,
                (from_state, to_state, action)
            )


def get_transition(action):

    with get_connection() as conn:

        return conn.execute(
            """
            SELECT from_state, to_state
            FROM transitions
            WHERE action=?
            """,
            (action,)
        ).fetchone()


def get_available_actions(state):

    with get_connection() as conn:

        return conn.execute(
            """
            SELECT action, to_state
            FROM transitions
            WHERE from_state=?
            ORDER BY id
            """,
            (state,)
        ).fetchall()


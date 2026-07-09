from modules.database.storage import get_connection
from modules.workflow.engine import transition_lead


def get_next_pending():

    with get_connection() as conn:

        conn.row_factory = __import__("sqlite3").Row

        lead = conn.execute(
            """
            SELECT *
            FROM leads
            WHERE state='Pending'
            ORDER BY priority DESC, created_at ASC
            LIMIT 1
            """
        ).fetchone()

        return dict(lead) if lead else None


def perform_action(lead_id, action):
    return transition_lead(lead_id, action)


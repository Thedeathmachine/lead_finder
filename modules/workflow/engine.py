from modules.database.storage import get_connection
from modules.workflow.transitions import get_transition


def transition_lead(lead_id, action):

    with get_connection() as conn:

        conn.row_factory = __import__("sqlite3").Row

        lead = conn.execute(
            """
            SELECT state
            FROM leads
            WHERE id=?
            """,
            (lead_id,)
        ).fetchone()

        if lead is None:
            raise ValueError("Lead not found")

        transition = get_transition(action)

        if transition is None:
            raise ValueError("Unknown action")

        from_state, to_state = transition

        if lead["state"] != from_state:
            raise ValueError(
                f"Invalid transition: {lead['state']} -> {action}"
            )

        conn.execute(
            """
            UPDATE leads
            SET state=?
            WHERE id=?
            """,
            (to_state, lead_id)
        )

        conn.commit()

        return to_state

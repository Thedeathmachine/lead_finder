import json
from modules.database.storage import get_connection


def create_lead(source_data, extracted_data=None, state="Pending"):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO leads
        (
        state,
        source_data,
        extracted_data,
        post_id,
        priority,
        source_type
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            state,
            json.dumps(source_data),
            json.dumps(extracted_data or {}),
            source_data.get("shortcode"),
            source_data.get("priority", 0),
            source_data.get("source_type", "scraper")
        )
    )

    lead_id = cur.lastrowid

    conn.commit()
    conn.close()

    return lead_id


def get_leads(state=None):

    conn = get_connection()
    cur = conn.cursor()

    if state:
        cur.execute(
            """
            SELECT *
            FROM leads
            WHERE state=?
            ORDER BY priority DESC, created_at ASC
            """,
            (state,)
        )
    else:
        cur.execute(
            """
            SELECT *
            FROM leads
            ORDER BY priority DESC, created_at ASC
            """
        )

    rows = cur.fetchall()

    conn.close()

    return rows


def update_lead_extracted_data(lead_id, extracted_data, state=None):

    conn = get_connection()
    cur = conn.cursor()

    if state:
        cur.execute(
            """
            UPDATE leads
            SET extracted_data=?, state=?
            WHERE id=?
            """,
            (
                json.dumps(extracted_data),
                state,
                lead_id
            )
        )
    else:
        cur.execute(
            """
            UPDATE leads
            SET extracted_data=?
            WHERE id=?
            """,
            (
                json.dumps(extracted_data),
                lead_id
            )
        )

    conn.commit()
    conn.close()

from modules.database.storage import get_connection


def find_duplicate(shortcode):

    if not shortcode:
        return None

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT id
        FROM leads
        WHERE post_id=?
        """,
        (shortcode,)
    )

    result = cur.fetchone()

    conn.close()

    return result


def upgrade_priority(lead_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        UPDATE leads
        SET priority=100,
            source_type='manual'
        WHERE id=?
        """,
        (lead_id,)
    )

    conn.commit()
    conn.close()

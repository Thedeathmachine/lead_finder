from modules.database.storage import get_connection


def save_field_values(lead_id, extracted_data):

    conn = get_connection()
    cur = conn.cursor()

    for name, value in extracted_data.items():

        cur.execute(
            """
            SELECT id
            FROM fields
            WHERE name=?
            """,
            (name,)
        )

        field = cur.fetchone()

        if not field:
            continue

        cur.execute(
            """
            INSERT INTO field_values
            (
            lead_id,
            field_id,
            value
            )
            VALUES (?, ?, ?)
            """,
            (
                lead_id,
                field[0],
                str(value)
            )
        )

    conn.commit()
    conn.close()

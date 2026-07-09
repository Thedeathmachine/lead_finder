from modules.database.storage import get_connection


def migrate():

    conn = get_connection()
    cur = conn.cursor()

    columns = [
        ("post_id", "TEXT UNIQUE"),
        ("priority", "INTEGER DEFAULT 0"),
        ("source_type", "TEXT DEFAULT 'scraper'")
    ]

    for name, dtype in columns:
        try:
            cur.execute(
                f"ALTER TABLE leads ADD COLUMN {name} {dtype}"
            )
            print("[MIGRATION] Added", name)

        except Exception:
            pass

    conn.commit()
    conn.close()

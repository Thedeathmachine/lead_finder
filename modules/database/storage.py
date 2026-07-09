import sqlite3
from config import DATABASE_PATH


def get_connection():
    return sqlite3.connect(DATABASE_PATH)


def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS settings (
        key TEXT PRIMARY KEY,
        value TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS states (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE,
        order_index INTEGER,
        retention_days INTEGER DEFAULT 7
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS fields (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE,
        field_type TEXT,
        required INTEGER DEFAULT 0,
        editable INTEGER DEFAULT 1,
        exportable INTEGER DEFAULT 0
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS leads (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        state TEXT,
        source_data TEXT,
        extracted_data TEXT,
        post_id TEXT UNIQUE,
        priority INTEGER DEFAULT 0,
        source_type TEXT DEFAULT 'scraper',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS field_values (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        lead_id INTEGER,
        field_id INTEGER,
        value TEXT,
        FOREIGN KEY(lead_id) REFERENCES leads(id),
        FOREIGN KEY(field_id) REFERENCES fields(id)
    )
    """)

    conn.commit()
    conn.close()

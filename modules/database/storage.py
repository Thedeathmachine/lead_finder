import sqlite3
from pathlib import Path

DB_PATH = Path("data/database/leads.db")

def get_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()

    conn.execute("""
    CREATE TABLE IF NOT EXISTS leads (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        post_url TEXT UNIQUE NOT NULL,
        shortcode TEXT UNIQUE,
        city TEXT,
        account TEXT,

        workshop_name TEXT,
        category TEXT,

        event_date TEXT,
        event_time TEXT,
        venue TEXT,
        price TEXT,
        contact TEXT,

        image_path TEXT,

        state TEXT NOT NULL DEFAULT 'pending',

        field_flags TEXT DEFAULT '{}',
        field_status TEXT DEFAULT '{}',

        created_at TEXT,
        updated_at TEXT
    );
    """)

    conn.commit()
    conn.close()

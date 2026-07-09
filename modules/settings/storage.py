import sqlite3
import os


SETTINGS_DB_PATH = "data/config/settings.db"


def get_settings_connection():

    os.makedirs(
        os.path.dirname(SETTINGS_DB_PATH),
        exist_ok=True
    )

    return sqlite3.connect(SETTINGS_DB_PATH)



def init_settings_db():

    with get_settings_connection() as conn:

        conn.execute("""
        CREATE TABLE IF NOT EXISTS states (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE,
            display_order INTEGER DEFAULT 0,
            active INTEGER DEFAULT 1
        )
        """)


        conn.execute("""
        CREATE TABLE IF NOT EXISTS cities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE,
            active INTEGER DEFAULT 1
        )
        """)


        conn.execute("""
        CREATE TABLE IF NOT EXISTS fields (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE,
            field_type TEXT DEFAULT 'text',
            required INTEGER DEFAULT 0,
            display_order INTEGER DEFAULT 0
        )
        """)


        conn.execute("""
        CREATE TABLE IF NOT EXISTS transitions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            from_state TEXT,
            to_state TEXT,
            action TEXT UNIQUE
        )
        """)


        conn.execute("""
        CREATE TABLE IF NOT EXISTS app_config (
            key TEXT PRIMARY KEY,
            value TEXT
        )
        """)


        conn.commit()

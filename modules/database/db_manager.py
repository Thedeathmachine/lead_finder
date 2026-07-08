import sqlite3
import os
import config

def get_db_connection():
    db_path = getattr(config, 'DB_PATH', 'leads.db')
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    db_path = getattr(config, 'DB_PATH', 'leads.db')
    if os.path.exists(db_path):
        os.remove(db_path)
        
    with get_db_connection() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS leads (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                post_url TEXT UNIQUE,
                image_url TEXT,
                caption TEXT,
                timestamp TEXT,
                host TEXT,
                insta_link TEXT,
                likes INTEGER DEFAULT 0,
                comments INTEGER DEFAULT 0,
                followers INTEGER DEFAULT 0,
                workshop_name TEXT,
                category TEXT,
                date TEXT,
                time TEXT,
                price TEXT,
                location TEXT,
                confidence REAL DEFAULT 1.0,
                status TEXT DEFAULT 'pending',
                flagged_fields TEXT DEFAULT ''
            )
        ''')
        conn.commit()
    print("[+] Database updated with per-field flagging capabilities!")

if __name__ == "__main__":
    init_db()

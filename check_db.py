import sqlite3

conn = sqlite3.connect("data/database/app.db")
cur = conn.cursor()

cur.execute("PRAGMA table_info(leads)")

for row in cur.fetchall():
    print(row)

conn.close()

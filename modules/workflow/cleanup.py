from datetime import datetime, timedelta
from modules.database.db_manager import get_db_connection

RETENTION = {
    "pending": 3,
    "review": 10,
    "rejected": 5,
    "contender": 30,
    "final": 30,
}

def run_cleanup():
    with get_db_connection() as conn:
        now = datetime.now()

        for state, days in RETENTION.items():
            cutoff = (now - timedelta(days=days)).isoformat()
            conn.execute(
                "DELETE FROM leads WHERE status=? AND timestamp<?",
                (state, cutoff),
            )

        conn.commit()

    print("[+] Cleanup complete.")

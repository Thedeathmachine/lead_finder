import datetime
from modules.database.db_manager import get_db_connection
from modules.vlm.qwen import vlm_processor

def process_incoming_payload(raw_item):
    """
    Modular conveyor belt. Catches raw post items from ANY source, 
    sends captions to QwenLocalProcessor, and queues results into the local SQLite DB.
    """
    post_url = raw_item.get("post_url")
    caption = raw_item.get("caption", "")
    image_url = raw_item.get("image_url", "")
    host = raw_item.get("host", "unknown_handle")
    
    if not post_url:
        print("[-] Orchestrator Rejected: Missing unique post URL identifier string.")
        return False

    # Route through your modular on-device Qwen rule interpreter contract
    structured_data = vlm_processor.extract_details(caption)
    timestamp = datetime.datetime.now().isoformat()

    try:
        with get_db_connection() as conn:
            conn.execute('''
                INSERT OR IGNORE INTO leads (
                    post_url, image_url, caption, timestamp, host, insta_link,
                    workshop_name, date, time, price, location, status, city
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'pending', '')
            ''', (
                post_url, image_url, caption, timestamp, host, post_url,
                structured_data.get("workshop_name"),
                structured_data.get("date"),
                structured_data.get("time"),
                structured_data.get("price"),
                structured_data.get("location")
            ))
            conn.commit()
            print(f"[+] Orchestrator Queue Success: '{structured_data.get('workshop_name')}' added to local triage database.")
            return True
    except Exception as e:
        print(f"[-] Pipeline Failure writing to local database file: {e}")
        return False

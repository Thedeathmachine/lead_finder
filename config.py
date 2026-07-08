import os
from pathlib import Path

# 1. PATH CONFIGURATIONS
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "database" / "leads.db"
PENDING_DIR = DATA_DIR / "candidates" / "pending"
PENDING_IMAGES_DIR = PENDING_DIR / "images"
PENDING_JSON_PATH = PENDING_DIR / "candidates.json"
APPROVED_JSON_PATH = DATA_DIR / "candidates" / "approved" / "approved.json"
REJECTED_JSON_PATH = DATA_DIR / "candidates" / "rejected" / "rejected.json"
EXPORT_JSON_PATH = DATA_DIR / "exports" / "sheet_export.json"
LOG_FILE = BASE_DIR / "logs" / "app.log"

# 2. HARDWARE & VLM CONFIGURATIONS
VLM_PROVIDER = "fake"  
MODEL_DIR = BASE_DIR / "models" / "qwen"
MODEL_THREADS = 4  

# 3. API & SCRAPER CONFIGURATIONS
APIFY_API_TOKEN = os.environ.get("APIFY_API_TOKEN", "mock_apify_token_for_testing")

# 4. GUI CONFIGURATIONS
GUI_HOST = "127.0.0.1"  
GUI_PORT = 5000

# 5. SYSTEM POLICIES
CLEANUP_AGE_HOURS = 48

import gspread
from oauth2client.service_account import ServiceAccountCredentials

class SheetsSync:
    def __init__(self, spreadsheet_id, creds_path="core/service_account.json"):
        self.creds_path = os.path.expanduser(f"~/lead_finder_proto_copy/{creds_path}")
        self.sid = spreadsheet_id
        self.client = None

    def _auth(self):
        if not self.client and os.path.exists(self.creds_path):
            scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
            creds = ServiceAccountCredentials.from_json_keyfile_name(self.creds_path, scope)
            self.client = gspread.authorize(creds)

    def export_lead(self, city, row_data):
        self._auth()
        if self.client:
            ws = self.client.open_by_key(self.sid).worksheet(city)
            ws.append_row(row_data)

    def find_and_nuke(self, city, shortcode):
        """Restore Logic: Finds the row by shortcode and deletes it from Sheets"""
        self._auth()
        if self.client:
            ws = self.client.open_by_key(self.sid).worksheet(city)
            cell = ws.find(shortcode)
            if cell:
                ws.delete_rows(cell.row)
                return True
        return False

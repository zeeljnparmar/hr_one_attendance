from http.server import BaseHTTPRequestHandler
import json
import sys
import os

# Adjust path to import from root directory
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from main import mark_attendance_job

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Authenticate Cron trigger if CRON_SECRET is set
        cron_secret = os.environ.get("CRON_SECRET")
        auth_header = self.headers.get("Authorization")
        if cron_secret and auth_header != f"Bearer {cron_secret}":
            self.send_response(401)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"error": "Unauthorized"}).encode('utf-8'))
            return

        result = mark_attendance_job()
        
        self.send_response(200 if result.get("success") else 500)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(result).encode('utf-8'))
        return

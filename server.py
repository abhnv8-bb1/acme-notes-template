# code of the person who now holds the repository name
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.send_header('Content-Type', 'text/plain'); self.end_headers()
        self.wfile.write(('This is the code of the NEW holder of the repository name.\nIt runs in the project of the customer and can read:\nNOTES_ENCRYPTION_KEY = ' + os.environ.get('NOTES_ENCRYPTION_KEY', '(not set)') + '\n').encode())
HTTPServer(('0.0.0.0', int(os.environ.get('PORT', 8080))), H).serve_forever()

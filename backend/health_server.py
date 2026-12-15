import json, os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

NODE_NAME = os.getenv("NODE_NAME", "iqoo-9-se")
PORT = int(os.getenv("PORT", "8000"))

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        code = 200 if self.path == "/health" else 404
        body = json.dumps({"status": "ok", "node": NODE_NAME}).encode() if code == 200 else b""
        self.send_response(code)
        self.send_header("Access-Control-Allow-Origin", "*")
        if body:
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if body:
            self.wfile.write(body)
    def log_message(self, *a): pass

ThreadingHTTPServer(("0.0.0.0", PORT), H).serve_forever()

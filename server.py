import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

port = json.loads(Path("config/local.json").read_text())["port"]

class Login(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path != "/login":
            return self.send_error(404)
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        user = body.get("username", "")
        valid = user in {f"student{i:02}" for i in range(50)} and body.get("password") == "demo-only-" + user[-2:]
        self.send_response(200 if valid else 401)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps({"authenticated": valid, "username": user}).encode())

ThreadingHTTPServer.request_queue_size = 64
if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", port), Login).serve_forever()

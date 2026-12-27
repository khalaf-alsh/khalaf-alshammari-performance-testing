import subprocess
import sys
import threading
from server import Login, ThreadingHTTPServer, port

subprocess.run([sys.executable, "performance/k6/data/generate.py"], check=True)
with ThreadingHTTPServer(("127.0.0.1", port), Login) as api:
    threading.Thread(target=api.serve_forever, daemon=True).start()
    try:
        result = subprocess.run(["k6", "run", "--quiet", "--no-usage-report",
                                 "performance/k6/scripts/login-load-test.js"])
    finally:
        api.shutdown()
sys.exit(result.returncode)

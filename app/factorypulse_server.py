import os
import sys
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = 3000
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX_FILE = os.path.join(BASE_DIR, "index.html")
FALLBACK_HTML_FILE = os.path.join(BASE_DIR, "factorypulse.html")

SECURITY_HEADERS = {
    "X-Content-Type-Options": "nosniff",
    "X-Frame-Options": "DENY",
    "Referrer-Policy": "strict-origin-when-cross-origin",
    "Permissions-Policy": "camera=(self), microphone=(), geolocation=()",
    "Cache-Control": "no-store",
}


class FactoryPulseHandler(BaseHTTPRequestHandler):
    def _send_security_headers(self):
        for key, value in SECURITY_HEADERS.items():
            self.send_header(key, value)

    def do_GET(self):
        clean_path = self.path.split("?", 1)[0]
        if clean_path in ("/", "/index.html", "/factorypulse", "/factorypulse.html"):
            target_file = INDEX_FILE if os.path.exists(INDEX_FILE) else FALLBACK_HTML_FILE
            if os.path.exists(target_file):
                self.send_response(200)
                self.send_header("Content-type", "text/html; charset=utf-8")
                self._send_security_headers()
                self.end_headers()
                with open(target_file, "rb") as f:
                    self.wfile.write(f.read())
                return
        self.send_response(404)
        self.send_header("Content-type", "text/plain; charset=utf-8")
        self._send_security_headers()
        self.end_headers()
        self.wfile.write(b"404 Not Found")

    def log_message(self, format, *args):
        pass


def run():
    port = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else PORT
    host = os.environ.get("FACTORYPULSE_HOST", "127.0.0.1")
    if "--host" in sys.argv:
        idx = sys.argv.index("--host")
        if idx + 1 < len(sys.argv):
            host = sys.argv[idx + 1]
    server_address = (host, port)

    print("=" * 70, flush=True)
    print("  HAWKVZON: FACTORYPULSE AI (EDGE OPERATIONS PLATFORM)", flush=True)
    print("=" * 70, flush=True)
    print(f"  [STATUS] Live Edge Command Center: http://localhost:{port}", flush=True)
    print("  [PLANT]  Plant Unit #04 | Tarapur MIDC, Boisar", flush=True)
    print("=" * 70, flush=True)

    httpd = ThreadingHTTPServer(server_address, FactoryPulseHandler)

    def _open_browser():
        time.sleep(0.6)
        try:
            webbrowser.open(f"http://localhost:{port}")
        except Exception:
            pass

    threading.Thread(target=_open_browser, daemon=True).start()

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n[INFO] FactoryPulse Server stopped gracefully.", flush=True)
        try:
            httpd.server_close()
        except Exception:
            pass


if __name__ == "__main__":
    run()

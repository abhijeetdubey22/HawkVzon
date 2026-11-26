import os
import sys
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = 3000
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_FILE = os.path.join(BASE_DIR, "factorypulse.html")

class FactoryPulseHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        clean_path = self.path.split("?", 1)[0]
        if clean_path in ("/", "/index.html", "/factorypulse"):
            if os.path.exists(HTML_FILE):
                self.send_response(200)
                self.send_header("Content-type", "text/html; charset=utf-8")
                self.end_headers()
                with open(HTML_FILE, "rb") as f:
                    self.wfile.write(f.read())
                return
        self.send_response(404)
        self.send_header("Content-type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(b"404 Not Found")

    def log_message(self, format, *args):
        # Keep console clean during presentation demo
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
    print("  🏭 HAWKVZON: FACTORYPULSE AI (NAVUTKARSH HACKATHON 2026)", flush=True)
    print("=" * 70, flush=True)
    print(f"  [STATUS] Live Edge Command Center active at:", flush=True)
    print(f"           👉 http://localhost:{port}", flush=True)
    print("  [PLANT]  Plant Unit #04 · Tarapur MIDC, Boisar", flush=True)
    print("  [THEME]  PS-04 FactoryPulse (Industry & Safety)", flush=True)
    print("  [NOTE]   Keep this window open during your live presentation demo.", flush=True)
    print("=" * 70, flush=True)

    httpd = ThreadingHTTPServer(server_address, FactoryPulseHandler)

    def _open_browser():
        import time
        time.sleep(0.6)
        try:
            webbrowser.open(f"http://localhost:{port}")
        except Exception:
            pass

    import threading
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

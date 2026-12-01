import hashlib
import http.client
import json
import os
import re
import sys
import threading
import unittest
from http.server import ThreadingHTTPServer

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP_DIR = os.path.join(ROOT_DIR, "app")
if APP_DIR not in sys.path:
    sys.path.insert(0, APP_DIR)

from factorypulse_server import FactoryPulseHandler


class TestFactoryPulsePlatform(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base_dir = ROOT_DIR
        with open(os.path.join(cls.base_dir, "index.html"), "r", encoding="utf-8") as f:
            cls.index_html = f.read()

    def test_primary_and_saas_dashboards_exist(self):
        self.assertTrue(os.path.exists(os.path.join(self.base_dir, "index.html")))
        self.assertTrue(os.path.exists(os.path.join(self.base_dir, "saas_dashboard.html")))
        self.assertFalse(os.path.exists(os.path.join(self.base_dir, "factorypulse.html")))

    def test_ui_ux_pro_max_tokens_and_typography(self):
        self.assertIn("Fira Code", self.index_html)
        self.assertIn("Fira Sans", self.index_html)
        self.assertIn("--color-background:", self.index_html)
        self.assertIn("prefers-reduced-motion", self.index_html)
        self.assertIn(":focus-visible", self.index_html)
        self.assertIn("SIMULATED TELEMETRY", self.index_html)
        self.assertIn("toggleTelemetryPause", self.index_html)

    def test_zero_ui_emojis_and_zero_blocking_dialogs(self):
        for emoji in ["\u26a0\ufe0f", "\U0001f534", "\u2705", "\U0001f3ed"]:
            self.assertNotIn(emoji, self.index_html)
        self.assertNotIn("alert(", self.index_html)
        self.assertNotIn("prompt(", self.index_html)

    def test_security_zero_innerhtml_and_vercel_headers(self):
        self.assertEqual(len(re.findall(r"\.innerHTML\s*=", self.index_html)), 0)
        vercel_path = os.path.join(self.base_dir, "vercel.json")
        self.assertTrue(os.path.exists(vercel_path))
        with open(vercel_path, "r", encoding="utf-8") as f:
            cfg = json.load(f)
        hdrs = {h["key"]: h["value"] for h in cfg["headers"][0]["headers"]}
        self.assertEqual(hdrs.get("X-Content-Type-Options"), "nosniff")
        self.assertEqual(hdrs.get("X-Frame-Options"), "DENY")
        self.assertIn("Referrer-Policy", hdrs)
        self.assertIn("Permissions-Policy", hdrs)

    def test_accessibility_and_persistence(self):
        for marker in ['href="#main-content"', '<nav aria-label="Demo trigger controls"', 'role="dialog"', 'aria-modal="true"', 'aria-live="assertive"', 'aria-live="polite"', "Escape", "hawkvzon_fp_state", "hawkvzon_enrolled_faces"]:
            self.assertIn(marker, self.index_html)

    def test_http_server_routes_and_security_headers(self):
        server = ThreadingHTTPServer(("127.0.0.1", 0), FactoryPulseHandler)
        port = server.server_address[1]
        t = threading.Thread(target=server.serve_forever, daemon=True)
        t.start()
        try:
            for route in ["/", "/index.html", "/factorypulse"]:
                conn = http.client.HTTPConnection("127.0.0.1", port, timeout=3)
                conn.request("GET", route)
                resp = conn.getresponse()
                body = resp.read().decode("utf-8")
                self.assertEqual(resp.status, 200)
                self.assertEqual(resp.getheader("X-Content-Type-Options"), "nosniff")
                self.assertEqual(resp.getheader("X-Frame-Options"), "DENY")
                self.assertIn("FactoryPulse", body)
                conn.close()

            conn = http.client.HTTPConnection("127.0.0.1", port, timeout=3)
            conn.request("GET", "/does-not-exist")
            resp404 = conn.getresponse()
            resp404.read()
            self.assertEqual(resp404.status, 404)
            conn.close()
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    unittest.main(verbosity=2)

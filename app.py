#!/usr/bin/env python3
"""Meridian Nova launcher (Python part).

Serves index.html + static/ (CSS, JavaScript) on localhost and opens your browser.
Uses only the Python standard library. Nothing leaves your computer.

Run:  python app.py            (Windows: python app.py  |  Mac/Linux: python3 app.py)
Stop: Ctrl+C
"""
import http.server, socketserver, threading, webbrowser, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PORT = 8000


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(ROOT), **k)

    def do_GET(self):
        if self.path in ("/sw.js",):          # service worker must be served from the site root
            self.path = "/static/sw.js"
        super().do_GET()

    def end_headers(self):
        self.send_header("Cache-Control", "no-cache")
        if self.path.endswith("sw.js"):
            self.send_header("Service-Worker-Allowed", "/")
        super().end_headers()

    def log_message(self, *a):               # quiet console
        pass


def main():
    socketserver.TCPServer.allow_reuse_address = True
    port = PORT
    while True:
        try:
            httpd = socketserver.TCPServer(("127.0.0.1", port), Handler)
            break
        except OSError:
            port += 1
            if port > PORT + 50:
                sys.exit("No free port found.")
    url = f"http://localhost:{port}/"
    print(f"Meridian Nova running at {url}  (Ctrl+C to stop)")
    threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        httpd.server_close()


if __name__ == "__main__":
    main()

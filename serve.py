#!/usr/bin/env python3
"""Static file server for the RM Que marketing site.

Serves ~/rmque-website/public/ (the read-only marketing page) on
127.0.0.1:8090. The dedicated Cloudflare tunnel
(com.rmque.solarwebsite-tunnel) exposes it as
https://solar.rmqueonlinebusiness.com.

Visitors can only GET static files from the public/ folder — there is
nothing else on this port: no admin page, no API, no login, no data.
"""
import http.server
import socketserver
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "public"
PORT = 8090


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def end_headers(self):
        # Static, rarely-changed content: let the Cloudflare edge cache it.
        self.send_header("Cache-Control", "public, max-age=3600")
        super().end_headers()

    def log_message(self, fmt, *args):
        pass  # keep launchd logs quiet


class Server(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


def main():
    with Server(("127.0.0.1", PORT), Handler) as httpd:
        print(f"serving {ROOT} on 127.0.0.1:{PORT}")
        httpd.serve_forever()


if __name__ == "__main__":
    main()

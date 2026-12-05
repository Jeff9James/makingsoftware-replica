#!/usr/bin/env python3
"""Local server for the makingsoftware.com replica.

Serves ./site at the domain root, which matters because the site uses
root-absolute asset URLs. It also emulates Next's /_next/image proxy so that
images requested at runtime by the site's own JavaScript resolve to the copies
captured during the crawl.

usage: python3 serve.py [port]
"""
import http.server, json, os, socketserver, sys, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "site")
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000

MEDIA = {}
mp = os.path.join(ROOT, "_data", "media_map.json")
if os.path.exists(mp):
    MEDIA = json.load(open(mp))


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=ROOT, **kw)

    def log_message(self, fmt, *args):
        pass

    # ---- /_next/image?url=..&w=..&q=.. -------------------------------
    def _proxy_image(self):
        q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        orig = (q.get("url") or [None])[0]
        if not orig:
            return False
        loc = MEDIA.get(orig)
        if not loc:
            return False
        fp = os.path.join(ROOT, loc.lstrip("/"))
        if not os.path.isfile(fp):
            return False
        data = open(fp, "rb").read()
        ctype = "image/webp" if loc.endswith(".webp") else (
            "image/png" if loc.endswith(".png") else "image/jpeg")
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "public, max-age=31536000")
        self.end_headers()
        self.wfile.write(data)
        return True

    def _send_file(self, fp):
        import mimetypes
        data = open(fp, "rb").read()
        ctype = mimetypes.guess_type(fp)[0] or "application/octet-stream"
        if fp.endswith(".js"):
            ctype = "text/javascript"
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def send_head(self):
        if self.path.startswith("/_next/image?"):
            if self._proxy_image():
                return None

        raw = self.path.split("?")[0].split("#")[0]
        decoded = urllib.parse.unquote(raw)
        # chunk dir '[...slug]' is stored as '_slug_' (see site/_worker.js)
        if "/chunks/app/chapters/[...slug]/" in decoded:
            raw = decoded = decoded.replace("/chapters/[...slug]/", "/chapters/_slug_/")
            self.path = decoded

        # literal on-disk name that still contains percent-escapes (Next chunks
        # under app/chapters/%5B...slug%5D/ are saved that way)
        on_disk = os.path.join(ROOT, raw.lstrip("/"))
        if os.path.isfile(on_disk) and raw != decoded:
            self._send_file(on_disk)
            return None

        # directory route -> index.html (try literal and percent-encoded names)
        for cand in (raw, decoded):
            p = os.path.join(ROOT, urllib.parse.unquote(cand).lstrip("/"))
            if os.path.isdir(p) and os.path.isfile(os.path.join(p, "index.html")):
                self.path = decoded.rstrip("/") + "/index.html"
                break
            if os.path.isfile(p + "/index.html"):
                self.path = decoded.rstrip("/") + "/index.html"
                break
        return super().send_head()


socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("127.0.0.1", PORT), Handler) as httpd:
    print(f"makingsoftware replica -> http://127.0.0.1:{PORT}/  ({len(MEDIA)} proxied images)")
    httpd.serve_forever()

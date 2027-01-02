#!/usr/bin/env python3
"""Foreground dev server: serves target/dist, watches Blood/CSS sources,
rebuilds on save, and auto-reloads open browser tabs via a dev-only script."""
import http.server
import os
import shutil
import subprocess
import sys
import threading
import time
from functools import partial
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "target" / "dist"
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 4173
WATCH = [ROOT / "examples" / "blood-lang", ROOT / "assets"]
VERSION = {"n": 0}

RELOAD_TAG = b"""<script>
(function(){let v=window.__dnv;setInterval(async()=>{try{const r=await fetch('/__dn_version');const n=await r.text();if(v===undefined){v=n;window.__dnv=n;}else if(n!==v){location.reload();}}catch(e){}},700)})();
</script>"""


def snapshot() -> int:
    latest = 0
    for base in WATCH:
        if not base.exists():
            continue
        for p in base.rglob("*"):
            if p.is_file():
                try:
                    latest = max(latest, p.stat().st_mtime_ns)
                except OSError:
                    pass
    return latest


def rebuild() -> None:
    env = {**os.environ, "BLOOD_CALLS": "off"}
    run = lambda args: subprocess.run(args, cwd=ROOT, check=True, env=env)
    run(["blood", "build", "bl_app.root", "-o", "target/page.wasm", "--emit", "cdylib",
         "--target", "wasm32-unknown-unknown", "--opt", "z"])
    run(["blood", "build", "bl_site.main", "-o", "target/site-build"])
    shutil.copyfile(ROOT / "target/page.wasm", ROOT / "target/blood-lang-page.wasm")
    run(["./target/site-build", "target/dist"])


class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, fmt, *args):
        if self.path in ("/", "/index.html", "/404.html"):
            super().log_message(fmt, *args)

    def do_GET(self):
        if self.path == "/__dn_version":
            body = str(VERSION["n"]).encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        path = self.translate_path(self.path)
        if os.path.isdir(path):
            path = os.path.join(path, "index.html")
        if path.endswith(".html") and os.path.isfile(path):
            body = Path(path).read_bytes()
            if b"</body>" in body:
                body = body.replace(b"</body>", RELOAD_TAG + b"</body>", 1)
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()


def watch_loop():
    last = snapshot()
    while True:
        time.sleep(0.4)
        cur = snapshot()
        if cur == last:
            continue
        last = cur
        print("[dev] change detected — rebuilding…", flush=True)
        try:
            rebuild()
            VERSION["n"] += 1
            print("[dev] rebuilt ✓  (browser reloads automatically)", flush=True)
        except subprocess.CalledProcessError as e:
            print(f"[dev] build failed: {e}", flush=True)


if __name__ == "__main__":
    threading.Thread(target=watch_loop, daemon=True).start()
    server = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), partial(Handler, directory=str(DIST)))
    print(f"[dev] Denplayer watching {len(WATCH)} dirs → http://127.0.0.1:{PORT}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[dev] stopped.", flush=True)
        server.server_close()

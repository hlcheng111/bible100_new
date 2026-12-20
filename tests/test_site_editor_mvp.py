#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Site Editor MVP · 靜態＋HTTP 煙霧（P0 契約）"""
from __future__ import annotations

import http.client
import subprocess
import sys
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SE = ROOT / "tools" / "site_editor"


def fail(msg: str) -> None:
    print("FAIL:", msg)
    sys.exit(1)


def ok(msg: str) -> None:
    print("PASS:", msg)


def test_files_exist() -> None:
    required = [
        SE / "index.html",
        SE / "mobile.html",
        SE / "guide.html",
        SE / "demo" / "sample.html",
        SE / "css" / "editor.css",
        SE / "js" / "app.js",
        SE / "js" / "shell-lock.js",
        SE / "js" / "search-replace.js",
        SE / "js" / "patches.js",
        SE / "js" / "iframe-guard.js",
        SE / "js" / "idb-store.js",
        ROOT / "run_site_editor.bat",
        ROOT / "SiteEditor一键开启.vbs",
    ]
    missing = [str(p.relative_to(ROOT)) for p in required if not p.is_file()]
    if missing:
        fail("missing files: " + ", ".join(missing))
    ok("required files present")


def test_local_only_labels() -> None:
    index = (SE / "index.html").read_text(encoding="utf-8")
    guide = (SE / "guide.html").read_text(encoding="utf-8")
    for blob, name in ((index, "index.html"), (guide, "guide.html")):
        if "僅本機" not in blob and "仅本机" not in blob:
            fail(f"{name} missing 僅本機 label")
        if "不上雲" not in blob and "不可上雲" not in blob and "勿當會友" not in blob:
            fail(f"{name} missing 不上雲／勿當會友 label")
        if "index_v5.html" in blob:
            fail(f"{name} still references index_v5.html — use index.html")
    index = (SE / "index.html").read_text(encoding="utf-8")
    if "不可上雲" not in index and "不可進 lovestoblog" not in index:
        fail("index.html missing strong local-only / no-cloud banner")
    ok("local-only banners + index.html entry")


def test_exclude_list() -> None:
    excl = (ROOT / "config" / "cloud_pack_4p8_exclude.txt").read_text(encoding="utf-8")
    if "tools/site_editor/" not in excl:
        fail("cloud_pack_4p8_exclude.txt missing tools/site_editor/")
    if "run_site_editor.bat" not in excl:
        fail("cloud_pack_4p8_exclude.txt missing run_site_editor.bat")
    if "SiteEditor一键开启.vbs" not in excl:
        fail("cloud_pack_4p8_exclude.txt missing SiteEditor一键开启.vbs")
    ok("cloud pack excludes site editor")


def test_hub_whisper_icon() -> None:
    hub = (ROOT / "index.html").read_text(encoding="utf-8")
    if 'id="btnSiteEditorWhisper"' not in hub:
        fail("index.html missing discreet Site Editor whisper button")
    if "b100-se-whisper" not in hub:
        fail("index.html missing b100-se-whisper gate")
    if "127.0.0.1:8090/tools/site_editor/index.html" not in hub:
        fail("index.html whisper click must open 8090 site_editor")
    # 外人不知：無公開「Site Editor」文案掛在頂欄按鈕上
    if 'id="btnSiteEditorWhisper"' in hub:
        # title / aria 應低調
        if 'aria-label="Site Editor"' in hub or 'title="Site Editor"' in hub:
            fail("whisper button must stay discreet (no Site Editor label)")
    ok("hub whisper icon present + discreet")


def test_node_units() -> None:
    script = SE / "tests" / "run_node_unit.js"
    r = subprocess.run(
        ["node", str(script)],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    print(r.stdout)
    if r.returncode != 0:
        print(r.stderr)
        fail("node unit tests failed")
    ok("node P0 unit groups")


def test_http_smoke() -> None:
    import http.server
    import socketserver

    class Handler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(ROOT), **kwargs)

        def log_message(self, fmt, *args):  # noqa: A003
            return

    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer(("127.0.0.1", 0), Handler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    time.sleep(0.3)
    try:
        for path in (
            "/tools/site_editor/index.html",
            "/tools/site_editor/guide.html",
            "/tools/site_editor/demo/sample.html",
            "/tools/site_editor/js/app.js",
        ):
            conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
            conn.request("GET", path)
            resp = conn.getresponse()
            body = resp.read()
            if resp.status != 200:
                fail(f"HTTP {resp.status} for {path}")
            if not body:
                fail(f"empty body for {path}")
            conn.close()
        ok(f"HTTP smoke on 127.0.0.1:{port}")
    finally:
        httpd.shutdown()


def main() -> None:
    test_files_exist()
    test_local_only_labels()
    test_exclude_list()
    test_hub_whisper_icon()
    test_node_units()
    test_http_smoke()
    print("RESULT: OK — site_editor MVP smoke")


if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""
NAS-Friendly Pure Python Local Search Console Server (v1.1)
- CJK Simplified <-> Traditional query expansion in /api/search
- Serves /catalog_master.html and /coverage_report.html
- Optional --token auth when binding 0.0.0.0 for LAN/NAS sharing (default 127.0.0.1)
"""

from __future__ import annotations
import argparse
import json
import mimetypes
import urllib.parse
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from coverage_report import generate_coverage_report
from db import BASE_DIR, init_db, load_roots
from ingest_local import scan_storage
from ingest_youtube import add_channel, sync_watchlist
from match_canonical import build_candidates
from search_helper import expand_cjk_variants
from taxonomy import LCC_CLASSES

STATIC_DIR = BASE_DIR / "static"
AUTH_TOKEN = ""


def resolve_local_file(storage_id: str, rel_path: str) -> Path | None:
    roots = load_roots()
    info = roots.get(storage_id)
    if not info:
        return None
    root = Path(info["path"]).resolve()
    target = (root / rel_path).resolve()
    if root not in target.parents and target != root:
        return None
    return target if target.is_file() else None


class KnowledgeHubHandler(BaseHTTPRequestHandler):
    server_version = "KnowledgeHub/1.1"

    def _check_auth(self, qs: dict) -> bool:
        if not AUTH_TOKEN:
            return True
        tok = self.headers.get("X-Hub-Token") or qs.get("token", [""])[0]
        if tok == AUTH_TOKEN:
            return True
        self._send_json({"error": "Unauthorized: invalid or missing token"}, 401)
        return False

    def _send_json(self, payload: dict | list, status: int = 200) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _read_json_body(self) -> dict:
        length = int(self.headers.get("Content-Length", "0"))
        if length <= 0:
            return {}
        return json.loads(self.rfile.read(length).decode("utf-8"))

    def _serve_html_file(self, fpath: Path):
        if not fpath.exists():
            self.send_error(404, f"{fpath.name} not found")
            return
        data = fpath.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        qs = urllib.parse.parse_qs(parsed.query)

        if path in {"/", "/index.html"}:
            self._serve_html_file(STATIC_DIR / "index.html")
            return

        if not self._check_auth(qs):
            return

        if path == "/catalog_master.html":
            self._serve_html_file(BASE_DIR / "catalog_master.html")
            return

        if path == "/coverage_report.html":
            if not (BASE_DIR / "coverage_report.html").exists():
                generate_coverage_report()
            self._serve_html_file(BASE_DIR / "coverage_report.html")
            return

        if path == "/canonical_candidates.html":
            if not (BASE_DIR / "canonical_candidates.html").exists():
                build_candidates()
            self._serve_html_file(BASE_DIR / "canonical_candidates.html")
            return

        if path == "/api/stats":
            conn = init_db()
            total = conn.execute("SELECT COUNT(*) FROM items WHERE status='active'").fetchone()[0]
            missing_total = conn.execute("SELECT COUNT(*) FROM items WHERE status='missing'").fetchone()[0]
            by_storage = [
                dict(r) for r in conn.execute(
                    "SELECT storage_id, COUNT(*) AS cnt FROM items WHERE status='active' GROUP BY storage_id ORDER BY cnt DESC"
                )
            ]
            by_lcc = [
                dict(r) for r in conn.execute(
                    "SELECT lcc_class, COUNT(*) AS cnt FROM items WHERE status='active' GROUP BY lcc_class ORDER BY cnt DESC"
                )
            ]
            by_media = [
                dict(r) for r in conn.execute(
                    "SELECT media_type, COUNT(*) AS cnt FROM items WHERE status='active' GROUP BY media_type ORDER BY cnt DESC"
                )
            ]
            watchlist = [dict(r) for r in conn.execute("SELECT * FROM youtube_watchlist ORDER BY id DESC")]
            radar = [dict(r) for r in conn.execute("SELECT * FROM ai_radar_staging ORDER BY id DESC LIMIT 100")]
            canonical = [
                dict(r) for r in conn.execute(
                    "SELECT * FROM canonical_candidates WHERE status='pending' ORDER BY (zheng_code != '') DESC, item_count DESC LIMIT 50"
                )
            ]
            conn.close()
            self._send_json({
                "total": total,
                "missing_total": missing_total,
                "by_storage": by_storage,
                "by_lcc": by_lcc,
                "by_media": by_media,
                "lcc_labels": LCC_CLASSES,
                "roots": load_roots(),
                "watchlist": watchlist,
                "radar": radar,
                "canonical": canonical,
            })
            return

        if path == "/api/search":
            q = qs.get("q", [""])[0].strip()
            storage_id = qs.get("storage_id", [""])[0].strip()
            lcc = qs.get("lcc", [""])[0].strip()
            media = qs.get("media", [""])[0].strip()
            status_f = qs.get("status", ["active"])[0].strip()
            limit = min(int(qs.get("limit", ["60"])[0]), 200)

            conn = init_db()
            where = []
            params: list = []

            if status_f in {"active", "missing"}:
                where.append("i.status = ?")
                params.append(status_f)
            if storage_id:
                where.append("i.storage_id = ?")
                params.append(storage_id)
            if lcc:
                where.append("i.lcc_class = ?")
                params.append(lcc)
            if media:
                where.append("i.media_type = ?")
                params.append(media)

            rows = []
            if q:
                variants = expand_cjk_variants(q)
                # 1) Try FTS5 across variants first for fast full-text ranking
                fts_groups = []
                for v in variants:
                    toks = [t for t in v.replace('"', " ").split() if t]
                    if toks:
                        fts_groups.append("(" + " AND ".join(f'"{t}"*' for t in toks) + ")")
                if fts_groups:
                    fts_expr = " OR ".join(fts_groups)
                    where_sql = (" AND " + " AND ".join(where)) if where else ""
                    sql = f"""
                        SELECT i.*, bm25(items_fts) AS rank
                        FROM items_fts f
                        JOIN items i ON i.id = f.rowid
                        WHERE items_fts MATCH ? {where_sql}
                        ORDER BY rank
                        LIMIT ?
                    """
                    try:
                        rows = [dict(r) for r in conn.execute(sql, [fts_expr, *params, limit])]
                    except Exception:
                        rows = []

                # 2) Fallback LIKE across S2T/T2S variants (catches 1-2 char CJK substrings)
                if not rows:
                    like_clauses = []
                    like_params = []
                    for v in variants:
                        pat = f"%{v}%"
                        like_clauses.append(
                            "(i.title LIKE ? OR i.filename LIKE ? OR i.subject_path LIKE ? OR i.hymnal_book LIKE ? OR i.summary LIKE ? OR i.transcript_or_text LIKE ?)"
                        )
                        like_params.extend([pat] * 6)
                    where_all = " AND ".join(["(" + " OR ".join(like_clauses) + ")", *where])
                    sql2 = f"SELECT i.* FROM items i WHERE {where_all} ORDER BY i.id DESC LIMIT ?"
                    rows = [dict(r) for r in conn.execute(sql2, [*like_params, *params, limit])]
            else:
                where_sql = ("WHERE " + " AND ".join(where)) if where else ""
                sql = f"SELECT i.* FROM items i {where_sql} ORDER BY i.id DESC LIMIT ?"
                rows = [dict(r) for r in conn.execute(sql, [*params, limit])]

            roots = load_roots()
            for r in rows:
                sid = r["storage_id"]
                if r["source_kind"] == "local_file" and sid in roots:
                    r["full_path"] = str(Path(roots[sid]["path"]) / r["rel_path"])
                else:
                    r["full_path"] = r.get("external_url") or r["rel_path"]

            conn.close()
            self._send_json({"count": len(rows), "items": rows})
            return

        if path == "/api/file":
            sid = qs.get("storage_id", [""])[0]
            rel = qs.get("rel_path", [""])[0]
            target = resolve_local_file(sid, rel)
            if not target:
                self.send_error(404, "File not found or offline")
                return
            ctype, _ = mimetypes.guess_type(str(target))
            ctype = ctype or "application/octet-stream"
            size = target.stat().st_size
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(size))
            self.end_headers()
            with open(target, "rb") as f:
                while chunk := f.read(65536):
                    self.wfile.write(chunk)
            return

        self.send_error(404, "Not found")

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        qs = urllib.parse.parse_qs(parsed.query)
        if not self._check_auth(qs):
            return

        body = self._read_json_body()

        if path == "/api/scan":
            sid = body.get("storage_id", "")
            if not sid:
                self._send_json({"error": "storage_id required"}, 400)
                return
            try:
                res = scan_storage(sid)
                generate_coverage_report()
                self._send_json(res)
            except Exception as e:
                self._send_json({"error": str(e)}, 500)
            return

        if path == "/api/youtube/add":
            cid = body.get("channel_id", "").strip()
            cname = body.get("channel_name", "").strip()
            lcc = body.get("lcc_class", "M").strip()
            if not cid or not cname:
                self._send_json({"error": "channel_id and channel_name required"}, 400)
                return
            add_channel(cid, cname, lcc_class=lcc)
            self._send_json(sync_watchlist())
            return

        if path == "/api/youtube/sync":
            self._send_json(sync_watchlist())
            return

        if path == "/api/radar/add":
            conn = init_db()
            conn.execute(
                """
                INSERT INTO ai_radar_staging(title, url, source_type, suggested_lcc, suggested_dewey, summary, discovered_from)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    body.get("title", "未命名資源"),
                    body.get("url", ""),
                    body.get("source_type", "web_article"),
                    body.get("suggested_lcc", "BV"),
                    body.get("suggested_dewey", "782.27"),
                    body.get("summary", ""),
                    body.get("discovered_from", "manual"),
                ),
            )
            conn.commit()
            conn.close()
            self._send_json({"ok": True})
            return

        if path == "/api/radar/approve":
            rid = body.get("id")
            conn = init_db()
            row = conn.execute("SELECT * FROM ai_radar_staging WHERE id=?", (rid,)).fetchone()
            if not row:
                conn.close()
                self._send_json({"error": "Not found"}, 404)
                return
            conn.execute(
                """
                INSERT OR IGNORE INTO items(
                    source_kind, storage_id, rel_path, filename, title, ext,
                    status, rights_status,
                    lcc_class, dewey_sub, subject_path, media_code, media_type,
                    call_number, external_url, summary, ai_status
                ) VALUES ('web_article', 'WEB_RADAR', ?, ?, ?, '.url', 'active', 'needs_review', ?, ?, ?, 'DOC-WEB', 'web', ?, ?, ?, 'verified')
                """,
                (
                    row["url"], row["title"], row["title"],
                    row["suggested_lcc"], row["suggested_dewey"],
                    f"{LCC_CLASSES.get(row['suggested_lcc'], '精選資源')} | AI雷達收錄",
                    f"{row['suggested_lcc']} | {row['suggested_dewey']} | DOC-WEB",
                    row["url"], row["summary"],
                ),
            )
            conn.execute("UPDATE ai_radar_staging SET status='approved' WHERE id=?", (rid,))
            conn.commit()
            conn.close()
            self._send_json({"ok": True})
            return

        if path == "/api/canonical/decide":
            cid = body.get("id")
            decision = body.get("decision", "approved")
            if decision not in {"approved", "rejected"}:
                self._send_json({"ok": False, "error": "INVALID_DECISION"}, 400)
                return

            conn = init_db()
            row = conn.execute("SELECT * FROM canonical_candidates WHERE id=?", (cid,)).fetchone()
            if not row:
                conn.close()
                self._send_json({"ok": False, "error": "NOT_FOUND"}, 404)
                return

            if decision == "approved":
                if row["status"] != "pending":
                    conn.close()
                    self._send_json({"ok": False, "error": "ALREADY_DECIDED", "status": row["status"]}, 409)
                    return
                if row["confidence"] != "high" or not (row["zheng_code"] or "").strip():
                    conn.execute(
                        """
                        INSERT INTO canonical_review_logs(candidate_id, group_key, decision, prev_status, confidence, zheng_code, note)
                        VALUES (?, ?, 'blocked', ?, ?, ?, 'HIGH_CONFIDENCE_REQUIRED')
                        """,
                        (cid, row["group_key"], row["status"], row["confidence"], row["zheng_code"]),
                    )
                    conn.commit()
                    conn.close()
                    self._send_json(
                        {
                            "ok": False,
                            "error": "HIGH_CONFIDENCE_REQUIRED",
                            "message": "非 high 候選（或缺曲調/鄭氏碼）不得直接歸併。",
                        },
                        403,
                    )
                    return

                ids = json.loads(row["item_ids_json"])
                for iid in ids:
                    conn.execute(
                        """
                        UPDATE items
                        SET canonical_group=?,
                            zheng_code=CASE WHEN ?!='' THEN ? ELSE zheng_code END
                        WHERE id=?
                        """,
                        (row["group_key"], row["zheng_code"], row["zheng_code"], iid),
                    )

            conn.execute("UPDATE canonical_candidates SET status=? WHERE id=?", (decision, cid))
            conn.execute(
                """
                INSERT INTO canonical_review_logs(candidate_id, group_key, decision, prev_status, confidence, zheng_code, note)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (cid, row["group_key"], decision, row["status"], row["confidence"], row["zheng_code"], row["match_rule"]),
            )
            conn.commit()
            conn.close()
            self._send_json({"ok": True, "decision": decision})
            return

        self.send_error(404, "Not found")


def main():
    global AUTH_TOKEN
    parser = argparse.ArgumentParser(description="Knowledge Hub Local/NAS Search Console v1.1")
    parser.add_argument("--host", default="127.0.0.1", help="Bind host (use 0.0.0.0 for LAN/NAS)")
    parser.add_argument("--port", type=int, default=8787, help="Port (default 8787)")
    parser.add_argument("--token", default="", help="Optional access token (recommended if host=0.0.0.0)")
    args = parser.parse_args()
    AUTH_TOKEN = args.token

    init_db().close()
    httpd = ThreadingHTTPServer((args.host, args.port), KnowledgeHubHandler)
    print(f"Knowledge Hub v1.1 running at http://{args.host}:{args.port}/")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down.")


if __name__ == "__main__":
    main()

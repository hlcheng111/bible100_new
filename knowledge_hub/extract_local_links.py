# -*- coding: utf-8 -*-
"""
Extract YouTube and Xiaohongshu links ONLY from already-indexed local files in knowledge_hub.db.
NEVER fetches xiaohongshu.com, xhslink.com, or youtube.com.
Classifies each match by local sibling files in the same folder:
  - local_video: folder has .mp4/.webm/.mkv/.avi
  - local_img_or_html: folder has images or .htm/.html (besides the note itself)
  - text_only: only local text excerpt + link exists
"""
from __future__ import annotations
import json
import re
import sqlite3
from collections import defaultdict
from pathlib import Path

from db import BASE_DIR, init_db, load_roots

YT_RE = re.compile(r"https?://(?:www\.|m\.)?(?:youtube\.com|youtu\.be)/[^\s\"'<>)\]]+", re.I)
XHS_RE = re.compile(r"https?://(?:www\.)?(?:xhslink\.com|xiaohongshu\.com)/[^\s\"'<>)\]]+", re.I)
XHS_TEXT_RE = re.compile(r"複製後開啟小紅書查看筆記|复制后打开小红书查看笔记")

IMG_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
VID_EXTS = {".mp4", ".webm", ".mkv", ".avi"}
HTML_EXTS = {".htm", ".html"}


def extract_all() -> dict:
    conn = init_db()
    roots = load_roots()

    # Build folder -> sibling extensions map from DB (no disk scan!)
    folder_exts: dict[tuple[str, str], set[str]] = defaultdict(set)
    all_rows = conn.execute(
        "SELECT id, storage_id, rel_path, filename, title, ext FROM items WHERE status='active'"
    ).fetchall()
    for r in all_rows:
        parent = str(Path(r["rel_path"]).parent).replace("\\", "/")
        folder_exts[(r["storage_id"], parent)].add((r["ext"] or "").lower())

    # 1. Check FTS extracted text first
    fts_hits: dict[int, str] = {}
    for q in ("youtube.com", "youtu.be", "xhslink.com", "xiaohongshu.com"):
        for row in conn.execute(
            "SELECT i.id, i.transcript_or_text FROM items_fts f JOIN items i ON i.id = f.rowid WHERE items_fts MATCH ? AND i.status='active'",
            (f'"{q}"',),
        ).fetchall():
            fts_hits[row[0]] = row[1] or ""

    # 2. Also read local .txt / .md files already in DB (fast, pure local)
    text_rows = conn.execute(
        "SELECT id, storage_id, rel_path, filename, title, ext FROM items WHERE status='active' AND LOWER(ext) IN ('.txt', '.md')"
    ).fetchall()

    items_by_id = {r["id"]: dict(r) for r in all_rows}
    candidates: dict[int, str] = dict(fts_hits)

    for r in text_rows:
        if r["id"] in candidates:
            continue
        root = roots[r["storage_id"]]["path"] if r["storage_id"] in roots else ""
        fpath = Path(root) / r["rel_path"] if root else Path(r["rel_path"])
        try:
            if fpath.exists() and fpath.stat().st_size <= 512_000:
                txt = fpath.read_text(encoding="utf-8", errors="ignore")
                if YT_RE.search(txt) or XHS_RE.search(txt) or XHS_TEXT_RE.search(txt):
                    candidates[r["id"]] = txt
        except Exception:
            pass

    conn.close()

    yt_records = []
    xhs_records = []
    stats = {
        "youtube": {"total": 0, "local_video": 0, "local_img_or_html": 0, "text_only": 0},
        "xiaohongshu": {"total": 0, "local_video": 0, "local_img_or_html": 0, "text_only": 0},
    }

    for iid, txt in candidates.items():
        it = items_by_id.get(iid)
        if not it:
            continue
        parent = str(Path(it["rel_path"]).parent).replace("\\", "/")
        sibs = folder_exts.get((it["storage_id"], parent), set())
        if sibs & VID_EXTS:
            mode = "local_video"
        elif sibs & IMG_EXTS:
            mode = "local_img_or_html"
        else:
            mode = "text_only"

        yt_urls = list(dict.fromkeys(YT_RE.findall(txt)))[:5]
        xhs_urls = list(dict.fromkeys(XHS_RE.findall(txt)))[:5]
        has_xhs_phrase = bool(XHS_TEXT_RE.search(txt))

        excerpt = re.sub(r"\s+", " ", txt).strip()[:280]

        if yt_urls:
            stats["youtube"]["total"] += 1
            stats["youtube"][mode] += 1
            yt_records.append({
                "id": iid,
                "storage_id": it["storage_id"],
                "rel_path": it["rel_path"],
                "title": it["title"],
                "mode": mode,
                "urls": yt_urls,
                "excerpt": excerpt,
            })
        if xhs_urls or has_xhs_phrase:
            stats["xiaohongshu"]["total"] += 1
            stats["xiaohongshu"][mode] += 1
            xhs_records.append({
                "id": iid,
                "storage_id": it["storage_id"],
                "rel_path": it["rel_path"],
                "title": it["title"],
                "mode": mode,
                "urls": xhs_urls,
                "excerpt": excerpt,
            })

    out = {"stats": stats, "youtube": yt_records, "xiaohongshu": xhs_records}
    (BASE_DIR / "dir").mkdir(parents=True, exist_ok=True)
    (BASE_DIR / "dir" / "local_links.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return stats


if __name__ == "__main__":
    print(json.dumps(extract_all(), ensure_ascii=False, indent=2))

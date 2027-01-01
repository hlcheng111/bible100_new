# -*- coding: utf-8 -*-
"""
Incremental Local Ingestion Pipeline v1.1
- Skips unchanged files (file_size + mtime).
- Offline-safe missing-file tracking (marks status='missing' only when root is mounted).
- Excludes index_*.json, Everything artifacts, and system files.
- Supports --reclassify to refresh LCC/Dewey/Zheng call numbers without re-reading disk.
"""

from __future__ import annotations
import argparse
import os
import re
import time
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

from db import init_db, load_roots
from taxonomy import classify_path

SKIP_FILENAMES = {"desktop.ini", "thumbs.db", ".ds_store", "everything.db", "everything.ini"}
SKIP_DIR_NAMES = {"$recycle.bin", "system volume information", ".git", "__pycache__", "node_modules", "everything"}
MAX_TEXT_CHARS = 4000


def should_skip_file(fname: str) -> bool:
    low = fname.lower()
    if low in SKIP_FILENAMES or low.startswith("~$"):
        return True
    if low.startswith("index_") and low.endswith(".json"):
        return True
    if low.startswith("everything") and low.endswith((".exe", ".ini", ".db", ".csv", ".efu")):
        return True
    return False


def extract_text_snippet(filepath: Path, ext: str) -> str:
    try:
        if ext in {".txt", ".md"}:
            return filepath.read_text(encoding="utf-8", errors="ignore")[:MAX_TEXT_CHARS]
        if ext in {".htm", ".html"}:
            raw = filepath.read_text(encoding="utf-8", errors="ignore")[:25000]
            cleaned = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S | re.I)
            cleaned = re.sub(r"<[^>]+>", " ", cleaned)
            cleaned = re.sub(r"\s+", " ", cleaned).strip()
            return cleaned[:MAX_TEXT_CHARS]
        if ext == ".docx":
            with zipfile.ZipFile(filepath, "r") as zf:
                if "word/document.xml" not in zf.namelist():
                    return ""
                xml_bytes = zf.read("word/document.xml")
            root = ET.fromstring(xml_bytes)
            texts = [el.text for el in root.iter() if el.tag.endswith("}t") and el.text]
            joined = " ".join(texts)
            return re.sub(r"\s+", " ", joined).strip()[:MAX_TEXT_CHARS]
    except Exception:
        return ""
    return ""


def infer_hymnal_book(rel_path: str, storage_id: str) -> str:
    parts = Path(rel_path).parts
    if storage_id == "C_HYMNBOOK" and parts:
        return parts[0]
    lower_p = rel_path.lower()
    if "诗歌本" in lower_p or "詩歌本" in lower_p:
        return parts[0] if len(parts) > 1 else ""
    for kw in ("頌主新歌", "颂主新歌", "生命聖詩", "生命圣诗", "世紀頌讚", "世纪颂赞", "聖徒詩歌", "圣徒诗歌", "讚美詩", "赞美诗", "教會聖詩", "教会圣诗"):
        if kw in rel_path:
            return kw
    return ""


def build_subject_path(rel_path: str, base_subject: str) -> str:
    parts = list(Path(rel_path).parts[:-1])
    if parts:
        top_folders = " / ".join(parts[:3])
        return f"{base_subject} | {top_folders}"
    return base_subject


def scan_storage(storage_id: str, extract_text: bool = True) -> dict:
    roots = load_roots()
    if storage_id not in roots:
        raise ValueError(f"Unknown storage_id: {storage_id}. Check roots.json.")

    info = roots[storage_id]
    root_path = Path(info["path"])
    default_rights = info.get("default_rights", "local_only")
    if not root_path.exists():
        raise FileNotFoundError(f"Offline or missing path for {storage_id}: {root_path}")

    conn = init_db()
    try:
        return _scan_storage_impl(conn, storage_id, root_path, default_rights, extract_text)
    finally:
        conn.close()


def _scan_storage_impl(conn, storage_id: str, root_path: Path, default_rights: str, extract_text: bool) -> dict:
    cur = conn.cursor()

    cur.execute("INSERT INTO scan_runs(storage_id) VALUES (?)", (storage_id,))
    run_id = cur.lastrowid
    conn.commit()

    existing = {}
    for row in cur.execute(
        "SELECT id, rel_path, file_size, mtime, status FROM items WHERE storage_id = ?",
        (storage_id,),
    ):
        existing[row["rel_path"]] = (row["id"], row["file_size"], row["mtime"], row["status"])

    seen_paths: set[str] = set()
    scanned = added = updated = skipped = batch_count = 0

    for dirpath, dirnames, filenames in os.walk(root_path):
        dirnames[:] = [
            d for d in dirnames
            if d.lower() not in SKIP_DIR_NAMES and not d.startswith(".")
        ]

        for fname in filenames:
            if should_skip_file(fname):
                continue

            full_path = Path(dirpath) / fname
            try:
                stat = full_path.stat()
            except OSError:
                continue

            scanned += 1
            rel_path = str(full_path.relative_to(root_path)).replace("\\", "/")
            seen_paths.add(rel_path)
            fsize = int(stat.st_size)
            mtime = round(float(stat.st_mtime), 2)

            prev = existing.get(rel_path)
            if prev and prev[1] == fsize and abs(prev[2] - mtime) < 0.05 and prev[3] == "active":
                skipped += 1
                continue

            ext = full_path.suffix.lower()
            cls = classify_path(rel_path, fname, storage_id=storage_id)
            title = full_path.stem
            subject_path = build_subject_path(rel_path, cls.subject_path)
            hymnal_book = infer_hymnal_book(rel_path, storage_id)
            text_snippet = extract_text_snippet(full_path, ext) if extract_text else ""

            if prev is None:
                cur.execute(
                    """
                    INSERT INTO items (
                        source_kind, storage_id, rel_path, filename, title, ext,
                        file_size, mtime, status, last_seen_at, rights_status,
                        lcc_class, dewey_sub, zheng_code, subject_path,
                        media_code, media_type, call_number, hymnal_book,
                        transcript_or_text, ai_status
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'active', datetime('now','localtime'), ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'auto_ruled')
                    """,
                    (
                        "local_file", storage_id, rel_path, fname, title, ext,
                        fsize, mtime, default_rights,
                        cls.lcc_class, cls.dewey_sub, cls.zheng_code, subject_path,
                        cls.media_code, cls.media_type, cls.call_number, hymnal_book,
                        text_snippet,
                    ),
                )
                added += 1
            else:
                cur.execute(
                    """
                    UPDATE items SET
                        filename=?, title=?, ext=?, file_size=?, mtime=?,
                        status='active', missing_at='', last_seen_at=datetime('now','localtime'),
                        lcc_class=?, dewey_sub=?, zheng_code=?, subject_path=?,
                        media_code=?, media_type=?, call_number=?,
                        hymnal_book=?, transcript_or_text=?,
                        updated_at=datetime('now','localtime')
                    WHERE id=?
                    """,
                    (
                        fname, title, ext, fsize, mtime,
                        cls.lcc_class, cls.dewey_sub, cls.zheng_code, subject_path,
                        cls.media_code, cls.media_type, cls.call_number,
                        hymnal_book, text_snippet, prev[0],
                    ),
                )
                updated += 1

            batch_count += 1
            if batch_count >= 500:
                conn.commit()
                batch_count = 0

    # Mark disappeared files as missing (safe: only when root_path was mounted & scanned)
    missing_count = 0
    for rel_path, (item_id, _, _, prev_status) in existing.items():
        if rel_path not in seen_paths and prev_status == "active":
            cur.execute(
                "UPDATE items SET status='missing', missing_at=datetime('now','localtime') WHERE id=?",
                (item_id,),
            )
            missing_count += 1

    cur.execute(
        """
        UPDATE scan_runs
        SET scanned_files=?, added_files=?, updated_files=?, skipped_files=?, missing_files=?,
            finished_at=datetime('now','localtime')
        WHERE id=?
        """,
        (scanned, added, updated, skipped, missing_count, run_id),
    )
    conn.commit()

    return {
        "storage_id": storage_id,
        "scanned": scanned,
        "added": added,
        "updated": updated,
        "skipped": skipped,
        "missing": missing_count,
    }


def reclassify_all() -> dict:
    """Refresh LCC, Dewey, Zheng, and media codes for existing DB rows without disk I/O."""
    conn = init_db()
    rows = conn.execute(
        "SELECT id, storage_id, rel_path, filename FROM items WHERE source_kind='local_file'"
    ).fetchall()
    updated = 0
    cur = conn.cursor()
    for r in rows:
        cls = classify_path(r["rel_path"], r["filename"], storage_id=r["storage_id"])
        subj = build_subject_path(r["rel_path"], cls.subject_path)
        hymn = infer_hymnal_book(r["rel_path"], r["storage_id"])
        cur.execute(
            """
            UPDATE items
            SET lcc_class=?, dewey_sub=?, zheng_code=?, subject_path=?,
                media_code=?, media_type=?, call_number=?, hymnal_book=?
            WHERE id=?
            """,
            (
                cls.lcc_class, cls.dewey_sub, cls.zheng_code, subj,
                cls.media_code, cls.media_type, cls.call_number, hymn, r["id"],
            ),
        )
        updated += 1
        if updated % 2000 == 0:
            conn.commit()
    conn.commit()
    conn.close()
    return {"reclassified": updated}


def main():
    parser = argparse.ArgumentParser(description="Incremental local file scanner v1.1")
    parser.add_argument("--storage", nargs="+", help="storage_ids from roots.json (default: seed_default=true)")
    parser.add_argument("--no-text", action="store_true", help="Skip text extraction")
    parser.add_argument("--reclassify", action="store_true", help="Re-run taxonomy rules on existing DB rows")
    args = parser.parse_args()

    t0 = time.time()
    if args.reclassify:
        res = reclassify_all()
        print(f"[RECLASSIFY] {res}")

    roots = load_roots()
    targets = args.storage or [k for k, v in roots.items() if v.get("seed_default")]

    for sid in targets:
        try:
            res = scan_storage(sid, extract_text=not args.no_text)
            print(
                f"[OK] {sid}: scanned={res['scanned']}, added={res['added']}, "
                f"updated={res['updated']}, skipped={res['skipped']}, missing={res['missing']}"
            )
        except Exception as e:
            print(f"[WARN] {sid}: {e}")
    print(f"Done in {time.time() - t0:.2f}s")


if __name__ == "__main__":
    main()

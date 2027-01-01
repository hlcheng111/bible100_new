# -*- coding: utf-8 -*-
"""
Dedicated High-Value Text Extraction Pipeline (v1.2)
- Extracts text from .txt, .md, .htm, .html, .docx, and .pdf (via PyMuPDF).
- Stores [P.1] page markers for PDFs so search results can locate the exact page.
- Records extractor_name, extract_status (ok | empty_scan | failed | skipped_binary),
  text_chars, page_count, and extract_error.
- Never runs OCR automatically; marks scanned PDFs as 'empty_scan' for targeted review.
"""

from __future__ import annotations
import argparse
import re
import time
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

import pymupdf

from db import init_db, load_roots

TEXT_EXTS = {".txt", ".md", ".htm", ".html", ".docx", ".pdf"}
MAX_CHARS = 12000
MAX_PDF_PAGES = 25
MAX_PDF_BYTES = 60 * 1024 * 1024  # 60 MB safety cap to avoid stalling on giant/corrupt PDFs


def extract_file_content(filepath: Path, ext: str) -> tuple[str, str, str, int, str]:
    """
    Returns (text, extractor_name, extract_status, page_count, extract_error).
    """
    if not filepath.exists():
        return "", "none", "failed", 0, "File missing on disk"

    if ext == ".pdf":
        try:
            fsize = filepath.stat().st_size
            if fsize > MAX_PDF_BYTES:
                return "", "pymupdf", "skipped_large", 0, f"PDF > {MAX_PDF_BYTES // (1024*1024)}MB ({fsize // (1024*1024)}MB)"
        except OSError:
            pass

    try:
        if ext in {".txt", ".md"}:
            txt = filepath.read_text(encoding="utf-8", errors="ignore").strip()[:MAX_CHARS]
            status = "ok" if txt else "empty_scan"
            return txt, "text_utf8", status, 1, ""

        if ext in {".htm", ".html"}:
            raw = filepath.read_text(encoding="utf-8", errors="ignore")[:50000]
            cleaned = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S | re.I)
            cleaned = re.sub(r"<[^>]+>", " ", cleaned)
            cleaned = re.sub(r"\s+", " ", cleaned).strip()[:MAX_CHARS]
            status = "ok" if cleaned else "empty_scan"
            return cleaned, "html_strip", status, 1, ""

        if ext == ".docx":
            with zipfile.ZipFile(filepath, "r") as zf:
                if "word/document.xml" not in zf.namelist():
                    return "", "docx_xml", "failed", 0, "Missing word/document.xml"
                xml_bytes = zf.read("word/document.xml")
            root = ET.fromstring(xml_bytes)
            texts = [el.text for el in root.iter() if el.tag.endswith("}t") and el.text]
            joined = re.sub(r"\s+", " ", " ".join(texts)).strip()[:MAX_CHARS]
            status = "ok" if joined else "empty_scan"
            return joined, "docx_xml", status, 1, ""

        if ext == ".pdf":
            doc = pymupdf.open(str(filepath))
            try:
                pcount = len(doc)
                if doc.is_encrypted and not doc.authenticate(""):
                    return "", "pymupdf", "failed", pcount, "Encrypted PDF"
                chunks = []
                total_len = 0
                for idx in range(min(pcount, MAX_PDF_PAGES)):
                    page_txt = doc[idx].get_text("text") or ""
                    page_txt = re.sub(r"\s+", " ", page_txt).strip()
                    if page_txt:
                        piece = f"[P.{idx + 1}] {page_txt}"
                        chunks.append(piece)
                        total_len += len(piece)
                        if total_len >= MAX_CHARS:
                            break
                joined = "\n".join(chunks)[:MAX_CHARS]
                if len(joined) < 20 and pcount > 0:
                    return "", "pymupdf", "empty_scan", pcount, "No text layer (likely scanned PDF)"
                return joined, "pymupdf", "ok", pcount, ""
            finally:
                doc.close()

    except Exception as e:
        return "", "none", "failed", 0, str(e)[:200]

    return "", "none", "skipped_binary", 0, ""


def backfill_text(storage_ids: list[str] | None = None, limit: int = 0) -> dict:
    roots = load_roots()
    conn = init_db()
    cur = conn.cursor()

    # Mark non-text binaries cleanly if still 'pending'
    cur.execute(
        """
        UPDATE items
        SET extract_status='skipped_binary', extractor_name='none'
        WHERE source_kind='local_file' AND extract_status='pending'
          AND ext NOT IN ('.txt','.md','.htm','.html','.docx','.pdf')
        """
    )
    conn.commit()

    where = ["source_kind='local_file'", "status='active'", "ext IN ('.txt','.md','.htm','.html','.docx','.pdf')", "extract_status IN ('pending', 'failed')"]
    params: list = []
    if storage_ids:
        placeholders = ",".join("?" for _ in storage_ids)
        where.append(f"storage_id IN ({placeholders})")
        params.extend(storage_ids)

    sql = f"SELECT id, storage_id, rel_path, ext FROM items WHERE {' AND '.join(where)}"
    if limit > 0:
        sql += f" LIMIT {int(limit)}"

    rows = cur.execute(sql, params).fetchall()
    ok_cnt = scan_cnt = fail_cnt = 0

    for idx, r in enumerate(rows, 1):
        sid = r["storage_id"]
        info = roots.get(sid)
        if not info:
            continue
        fpath = Path(info["path"]) / r["rel_path"]
        txt, extractor, st, pages, err = extract_file_content(fpath, r["ext"].lower())

        cur.execute(
            """
            UPDATE items
            SET transcript_or_text=?, extractor_name=?, extract_status=?,
                text_chars=?, page_count=?, extract_error=?,
                updated_at=datetime('now','localtime')
            WHERE id=?
            """,
            (txt, extractor, st, len(txt), pages, err, r["id"]),
        )
        if st == "ok":
            ok_cnt += 1
        elif st == "empty_scan":
            scan_cnt += 1
        else:
            fail_cnt += 1

        if idx % 50 == 0:
            conn.commit()

    conn.commit()
    conn.close()
    return {"processed": len(rows), "ok": ok_cnt, "empty_scan": scan_cnt, "failed": fail_cnt}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="High-value text extraction & PDF backfill")
    parser.add_argument("--storage", nargs="+", help="Limit to specific storage_ids")
    parser.add_argument("--limit", type=int, default=0, help="Max files to process")
    args = parser.parse_args()

    t0 = time.time()
    res = backfill_text(storage_ids=args.storage, limit=args.limit)
    print(f"[TEXT BACKFILL] {res} in {time.time() - t0:.2f}s")

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
WhatsApp 匯出 → media_catalog.csv → 嵌入 JS（file:// 可用）→ 目錄／播放器頁資料。

用法（在 bible100_new 根目錄或本目錄皆可）：
  python hymn_management/scripts/build_whatsapp_media_pages.py
  python hymn_management/scripts/build_whatsapp_media_pages.py --extract   # 從 ZIP/TXT 抽連結並合併進 CSV
  python hymn_management/scripts/build_whatsapp_media_pages.py --csv-only  # 只依現有 CSV 再生成（Sheet 加列後）

CSV 欄位契約（表頭凍結）：
  course_id,course_name,title,url,media_type,date,note,source_group,license,review_status

審核：
  - 新抽取預設 license=待審核、review_status=pending
  - 播放器只顯示 review_status=ok
  - 合併抽取時不覆蓋已有 license／review_status
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple
from urllib.parse import parse_qs, urlparse, unquote

ROOT = Path(__file__).resolve().parents[1]  # hymn_management/
EXPORT_DIR = ROOT / "docs" / "whatsapp_media"
OUT_DIR = ROOT / "whatsapp_media"
CSV_PATH = EXPORT_DIR / "media_catalog.csv"
EMBED_JS = OUT_DIR / "media_catalog_embedded.js"
SCHEMA_MD = EXPORT_DIR / "MEDIA_CATALOG_SCHEMA.md"

DEFAULT_LICENSE = "待審核"
DEFAULT_REVIEW = "pending"
REVIEW_VALUES = frozenset({"pending", "ok", "reject"})
# 人工欄：合併抽取時若舊列已有值，不覆寫
PROTECTED_FIELDS = frozenset({"license", "review_status", "note", "title"})

FIELDNAMES = [
    "course_id",
    "course_name",
    "title",
    "url",
    "media_type",
    "date",
    "note",
    "source_group",
    "license",
    "review_status",
]

# ZIP／檔名關鍵字 → (course_id, course_name)
COURSE_HINTS: List[Tuple[re.Pattern, str, str]] = [
    (re.compile(r"MT1A|初級樂理", re.I), "MT1A", "初級樂理"),
    (re.compile(r"CWH2|實用聖詩學|Applied\s*Hymnology", re.I), "CWH2", "實用聖詩學 Applied Hymnology"),
]

URL_RE = re.compile(r"https?://[^\s<>\"'）】\]>]+", re.I)
WA_LINE_RE = re.compile(
    r"^\[?(?P<date>\d{1,4}[./\-]\d{1,2}[./\-]\d{1,4})[,\s]+"
    r"(?P<time>\d{1,2}:\d{2}(?::\d{2})?(?:\s*[AP]M)?)\]?\s*"
    r"(?:(?P<sender>[^:：]+)[:：]\s*)?(?P<body>.*)$",
    re.I,
)

SKIP_HOST_FRAGMENTS = (
    "chat.whatsapp.com",
    "wa.me/",
    "api.whatsapp.com",
    "facebook.com/unsupportedbrowser",
)


def course_from_name(name: str) -> Tuple[str, str]:
    for pat, cid, cname in COURSE_HINTS:
        if pat.search(name):
            return cid, cname
    stem = Path(name).stem
    return "OTHER", stem[:80] or "未命名來源"


def clean_url(raw: str) -> str:
    u = raw.strip().rstrip(".,;:!?，。；：）】」』\"'")
    # WhatsApp sometimes wraps with zero-width / control chars
    u = "".join(ch for ch in u if ch.isprintable())
    return u


def classify_media(url: str) -> str:
    low = url.lower()
    host = urlparse(low).netloc
    if "youtu.be" in host or "youtube.com" in host or "youtube-nocookie.com" in host:
        return "youtube"
    if "vimeo.com" in host:
        return "vimeo"
    if "drive.google.com" in host or "docs.google.com" in host:
        return "drive"
    if any(low.endswith(ext) or f"{ext}?" in low for ext in (".mp3", ".m4a", ".wav", ".ogg")):
        return "audio"
    if any(low.endswith(ext) or f"{ext}?" in low for ext in (".mp4", ".webm", ".mov", ".m4v")):
        return "video"
    if any(low.endswith(ext) or f"{ext}?" in low for ext in (".pdf",)):
        return "pdf"
    return "link"


def youtube_id(url: str) -> str:
    try:
        p = urlparse(url)
        host = (p.netloc or "").lower()
        if "youtu.be" in host:
            return (p.path or "").strip("/").split("/")[0]
        qs = parse_qs(p.query or "")
        if "v" in qs and qs["v"]:
            return qs["v"][0]
        parts = [x for x in (p.path or "").split("/") if x]
        if parts and parts[0] in ("embed", "shorts", "live", "v") and len(parts) > 1:
            return parts[1]
    except Exception:
        pass
    return ""


def should_keep_url(url: str) -> bool:
    low = url.lower()
    if not low.startswith("http"):
        return False
    return not any(frag in low for frag in SKIP_HOST_FRAGMENTS)


def title_from_context(body: str, url: str) -> str:
    text = body.replace(url, " ").strip()
    text = re.sub(r"\s+", " ", text).strip(" -–—|｜")
    if text and len(text) >= 2 and not text.startswith("http"):
        return text[:120]
    # fallback: last path segment
    try:
        path = unquote(urlparse(url).path or "")
        leaf = path.rstrip("/").split("/")[-1]
        if leaf and leaf not in ("watch", "view", "uc", "open"):
            return leaf[:120]
    except Exception:
        pass
    return url[:80]


def normalize_row(row: Dict[str, str]) -> Dict[str, str]:
    out = {k: (row.get(k) or "").strip() for k in FIELDNAMES}
    if not out.get("license"):
        out["license"] = DEFAULT_LICENSE
    rs = (out.get("review_status") or "").lower()
    if rs not in REVIEW_VALUES:
        rs = DEFAULT_REVIEW
    out["review_status"] = rs
    return out


def parse_chat_text(text: str, course_id: str, course_name: str, source_group: str) -> List[Dict[str, str]]:
    rows: List[Dict[str, str]] = []
    current_date = ""
    current_body_parts: List[str] = []

    def flush_body(body: str, date: str) -> None:
        if not body:
            return
        for m in URL_RE.finditer(body):
            url = clean_url(m.group(0))
            if not should_keep_url(url):
                continue
            rows.append(
                normalize_row(
                    {
                        "course_id": course_id,
                        "course_name": course_name,
                        "title": title_from_context(body, url),
                        "url": url,
                        "media_type": classify_media(url),
                        "date": date,
                        "note": "",
                        "source_group": source_group,
                        "license": DEFAULT_LICENSE,
                        "review_status": DEFAULT_REVIEW,
                    }
                )
            )

    for line in text.splitlines():
        line = line.strip("\ufeff").rstrip()
        if not line:
            continue
        m = WA_LINE_RE.match(line)
        if m:
            flush_body("\n".join(current_body_parts), current_date)
            current_date = m.group("date") or ""
            current_body_parts = [m.group("body") or ""]
        else:
            # continuation / plain dump
            if URL_RE.search(line) and not current_body_parts:
                flush_body(line, current_date)
            else:
                current_body_parts.append(line)
    flush_body("\n".join(current_body_parts), current_date)
    return rows


def read_zip_chats(zip_path: Path) -> List[Tuple[str, str]]:
    """Return list of (member_name, text)."""
    out: List[Tuple[str, str]] = []
    with zipfile.ZipFile(zip_path, "r") as zf:
        for info in zf.infolist():
            name = info.filename
            if info.is_dir():
                continue
            low = name.lower()
            if not (low.endswith(".txt") or low.endswith(".csv") or "chat" in low):
                # still try .txt only primarily
                if not low.endswith(".txt"):
                    continue
            raw = zf.read(info)
            for enc in ("utf-8-sig", "utf-8", "utf-16", "cp1252", "gb18030", "big5"):
                try:
                    text = raw.decode(enc)
                    break
                except Exception:
                    text = None
            if text is None:
                text = raw.decode("utf-8", errors="replace")
            out.append((name, text))
    return out


def extract_from_exports() -> List[Dict[str, str]]:
    rows: List[Dict[str, str]] = []
    if not EXPORT_DIR.is_dir():
        print(f"[warn] 找不到匯出資料夾：{EXPORT_DIR}", file=sys.stderr)
        return rows
    files = sorted(EXPORT_DIR.iterdir(), key=lambda p: p.name.lower())
    candidates: List[Path] = []
    for path in files:
        if path.name.startswith("."):
            continue
        if path.suffix.lower() not in {".zip", ".txt"}:
            continue
        if path.name.lower() in {
            "media_catalog.csv",
            "readme.md",
            "media_catalog_schema.md",
        }:
            continue
        candidates.append(path)

    if not candidates:
        listing = ", ".join(p.name for p in files if p.is_file()) or "(空)"
        print(
            f"[warn] {EXPORT_DIR.name}/ 內沒有 .zip／.txt 匯出檔。目前檔案：{listing}",
            file=sys.stderr,
        )
        print(
            "[hint] 檔名含 MT1A／初級樂理 或 CWH2／實用聖詩學 即可自動對應課程。",
            file=sys.stderr,
        )
        return rows

    for path in candidates:
        cid, cname = course_from_name(path.name)
        source = path.stem
        print(f"[scan] {path.name} → course_id={cid}")
        if path.suffix.lower() == ".zip":
            chats = read_zip_chats(path)
            if not chats:
                print(f"[warn] ZIP 內無 .txt 聊天檔：{path.name}", file=sys.stderr)
            for member, text in chats:
                part_rows = parse_chat_text(text, cid, cname, f"{source}/{Path(member).name}")
                rows.extend(part_rows)
                print(f"[extract] {path.name} :: {member} → {len(part_rows)} links")
        else:
            text = path.read_text(encoding="utf-8", errors="replace")
            part_rows = parse_chat_text(text, cid, cname, source)
            rows.extend(part_rows)
            print(f"[extract] {path.name} → {len(part_rows)} links")
    return rows


def read_csv(path: Path) -> List[Dict[str, str]]:
    if not path.is_file():
        return []
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        rows = []
        for r in reader:
            if not r:
                continue
            row = {k: (r.get(k) or "").strip() for k in FIELDNAMES}
            # 舊 CSV 無新欄時 DictReader 會缺 key
            for k in FIELDNAMES:
                row.setdefault(k, "")
            if not row.get("url"):
                continue
            if not row.get("media_type"):
                row["media_type"] = classify_media(row["url"])
            if not row.get("course_id"):
                row["course_id"], row["course_name"] = course_from_name(
                    row.get("course_name") or row.get("source_group") or row["url"]
                )
            if not row.get("course_name"):
                _, row["course_name"] = course_from_name(row["course_id"])
            if not row.get("title"):
                row["title"] = title_from_context("", row["url"])
            rows.append(normalize_row(row))
        return rows


def merge_rows(existing: List[Dict[str, str]], incoming: List[Dict[str, str]]) -> List[Dict[str, str]]:
    by_key: Dict[Tuple[str, str], Dict[str, str]] = {}
    order: List[Tuple[str, str]] = []

    def key(r: Dict[str, str]) -> Tuple[str, str]:
        return ((r.get("course_id") or "").upper(), (r.get("url") or "").rstrip("/"))

    # 先既有（保留人工審核），再新抽（只補空欄；受保護欄不覆寫）
    for r in [normalize_row(x) for x in existing] + [normalize_row(x) for x in incoming]:
        k = key(r)
        if not k[1]:
            continue
        if k not in by_key:
            by_key[k] = dict(r)
            order.append(k)
        else:
            cur = by_key[k]
            for field in FIELDNAMES:
                if field in PROTECTED_FIELDS and cur.get(field):
                    continue
                if not cur.get(field) and r.get(field):
                    cur[field] = r[field]
            by_key[k] = normalize_row(cur)
    return [by_key[k] for k in order]


def write_csv(path: Path, rows: List[Dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDNAMES)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in FIELDNAMES})


def enrich_for_embed(rows: List[Dict[str, str]]) -> List[Dict[str, object]]:
    out = []
    for i, r in enumerate(rows):
        item = dict(r)
        item["id"] = f"{r.get('course_id', 'X')}-{i+1:04d}"
        mt = r.get("media_type") or classify_media(r.get("url", ""))
        item["media_type"] = mt
        item["youtube_id"] = youtube_id(r["url"]) if mt == "youtube" else ""
        out.append(item)
    return out


def write_embed_js(path: Path, rows: List[Dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    items = enrich_for_embed(rows)
    courses: Dict[str, Dict[str, object]] = {}
    for r in items:
        cid = str(r.get("course_id") or "OTHER")
        if cid not in courses:
            courses[cid] = {
                "course_id": cid,
                "course_name": r.get("course_name") or cid,
                "count": 0,
                "ok_count": 0,
                "youtube_count": 0,
            }
        courses[cid]["count"] = int(courses[cid]["count"]) + 1
        if r.get("review_status") == "ok":
            courses[cid]["ok_count"] = int(courses[cid]["ok_count"]) + 1
            if r.get("media_type") == "youtube":
                courses[cid]["youtube_count"] = int(courses[cid]["youtube_count"]) + 1

    # Ensure known courses appear even if empty
    for _, cid, cname in COURSE_HINTS:
        if cid not in courses:
            courses[cid] = {
                "course_id": cid,
                "course_name": cname,
                "count": 0,
                "ok_count": 0,
                "youtube_count": 0,
            }

    ok_items = [x for x in items if x.get("review_status") == "ok"]
    payload = {
        "schema_version": 2,
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "fieldnames": FIELDNAMES,
        "player_filter": "review_status=ok",
        "courses": list(courses.values()),
        "items": items,
        "playable_count": len(ok_items),
    }
    body = (
        "/* auto-generated by build_whatsapp_media_pages.py — do not edit by hand */\n"
        "window.B100_WHATSAPP_MEDIA_CATALOG = "
        + json.dumps(payload, ensure_ascii=False, indent=2)
        + ";\n"
    )
    path.write_text(body, encoding="utf-8")


def write_schema_md(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        """# WhatsApp 課件媒體目錄 · CSV 契約

## SSOT

- 正式表：`hymn_management/docs/whatsapp_media/media_catalog.csv`
- Google Sheets：匯出／貼上同一欄位後覆蓋此 CSV，再跑腳本
- `file://` 頁面讀：`hymn_management/whatsapp_media/media_catalog_embedded.js`（由腳本生成）

## 欄位（第一列表頭凍結）

| 欄位 | 說明 |
|------|------|
| course_id | `MT1A` / `CWH2` / … |
| course_name | 顯示名稱 |
| title | 標題或訊息摘要 |
| url | 完整網址 |
| media_type | `youtube` / `vimeo` / `drive` / `audio` / `video` / `pdf` / `link` |
| date | WhatsApp 訊息日期（可空） |
| note | 備註（可空） |
| source_group | 來源群／檔名 |
| license | 授權：`待審核`／`自有原創`／`CC-BY`／`禁止使用` 等 |
| review_status | `pending`／`ok`／`reject`（**播放器只顯示 ok**） |

## 審核規則

1. 新抽取預設：`license=待審核`、`review_status=pending`
2. 人工在 CSV／Sheets 改為 `ok` 並填妥 license 後，跑 `--csv-only`
3. 再抽取 ZIP 時：**不會覆蓋**已有的 license／review_status／note／title
4. `reject` 或 `pending` 不會出現在播放器清單

## 更新流程

1. **舊匯出**：把 WhatsApp ZIP／TXT 放進本資料夾 →  
   `python hymn_management/scripts/build_whatsapp_media_pages.py --extract`
2. **審核**：改 `review_status`／`license` →  
   `python hymn_management/scripts/build_whatsapp_media_pages.py --csv-only`
3. 瀏覽器打開 `hymn_management/whatsapp_media/index.html`（或總站詩歌管理右欄）強刷。

## 播放策略

- 僅 `review_status=ok` 進入播放器
- YouTube：嵌入；其他類型：清單／新分頁開啟
""",
        encoding="utf-8",
    )


def write_readme(path: Path) -> None:
    path.write_text(
        """# WhatsApp 匯出放置處

把匯出的 ZIP 或 `_chat.txt` 放在這裡，例如：

- `xMT1A 初級樂理.zip`
- `xCWH2. 實用聖詩學  Applied Hymnology.zip`

然後執行：

```powershell
python hymn_management/scripts/build_whatsapp_media_pages.py --extract
```

大 ZIP **不要** commit 進 Git；只提交產生的 `media_catalog.csv` 與頁面。
""",
        encoding="utf-8",
    )


def ensure_static_pages() -> None:
    """Pages are maintained as source files; this only ensures embed companion exists."""
    OUT_DIR.mkdir(parents=True, exist_ok=True)


def main(argv: Optional[Iterable[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Build WhatsApp media catalog + embed for hymn_management")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--extract", action="store_true", help="從 ZIP/TXT 抽連結並合併進 CSV，再生成 embed")
    g.add_argument("--csv-only", action="store_true", help="只讀現有 CSV 再生成 embed（Sheet 加列後）")
    args = ap.parse_args(list(argv) if argv is not None else None)

    EXPORT_DIR.mkdir(parents=True, exist_ok=True)
    ensure_static_pages()
    write_schema_md(SCHEMA_MD)
    readme = EXPORT_DIR / "README.md"
    if not readme.exists():
        write_readme(readme)

    existing = read_csv(CSV_PATH)
    if args.extract or (not args.csv_only and not existing):
        # default: if CSV empty, try extract; --extract always extracts
        incoming = extract_from_exports()
        rows = merge_rows(existing, incoming)
        if not args.extract and not incoming and not existing:
            rows = []
    elif args.csv_only:
        rows = existing
    else:
        # default with existing CSV: regenerate from CSV; still merge new exports if present
        incoming = extract_from_exports()
        rows = merge_rows(existing, incoming) if incoming else existing

    write_csv(CSV_PATH, rows)
    write_embed_js(EMBED_JS, rows)
    yt = sum(1 for r in rows if r.get("media_type") == "youtube")
    ok_n = sum(1 for r in rows if r.get("review_status") == "ok")
    pending_n = sum(1 for r in rows if r.get("review_status") == "pending")
    print(f"[ok] rows={len(rows)} youtube={yt} review_ok={ok_n} pending={pending_n}")
    print(f"[ok] csv={CSV_PATH.relative_to(ROOT.parent)}")
    print(f"[ok] embed={EMBED_JS.relative_to(ROOT.parent)}")
    if len(rows) == 0:
        print(
            "[hint] 尚無連結：請把 WhatsApp ZIP/TXT 放到 "
            f"{EXPORT_DIR.relative_to(ROOT.parent)} 後加 --extract",
            file=sys.stderr,
        )
    elif ok_n == 0:
        print(
            "[hint] 尚無 review_status=ok：請在 CSV 審核後改為 ok，再跑 --csv-only",
            file=sys.stderr,
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

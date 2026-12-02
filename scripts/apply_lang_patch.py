#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LANG-TIER-03 · 將 lang_patch.v0 落地為 languages/<locale>/… 靜態頁（本機／CI 用）。

用法：
  python3 scripts/apply_lang_patch.py path/to/patch.json
  python3 scripts/apply_lang_patch.py path/to/patch.json --dry-run
  python3 scripts/apply_lang_patch.py path/to/patch.json --force

規則：
- 僅接受 schema=bible100.lang_patch.v0 且 status=READY_FOR_PATCH
- 禁止 writes 若 actions_forbidden 缺 write_languages_id（契約要求列出禁止項，落地腳本仍受人為 --force 或明確 --apply-official）
- 預設寫入 languages/<locale>/_from_patches/<asset_id>.html（草稿落地區）
- 加 --apply-official 才寫入 languages/<locale>/pages/<asset_id>.html
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def slugify(asset_id: str) -> str:
    s = re.sub(r"[^\w.-]+", "_", asset_id.strip(), flags=re.U)
    return s.strip("_") or "untitled"


def validate_patch(patch: dict) -> list[str]:
    errs: list[str] = []
    if patch.get("schema") != "bible100.lang_patch.v0":
        errs.append("schema must be bible100.lang_patch.v0")
    if patch.get("status") != "READY_FOR_PATCH":
        errs.append("status must be READY_FOR_PATCH")
    src = patch.get("source") or {}
    if not src.get("locale_to"):
        errs.append("source.locale_to missing")
    payload = patch.get("payload") or {}
    if not str(payload.get("reviewed_text") or "").strip():
        errs.append("payload.reviewed_text empty")
    if not str(patch.get("asset_id") or "").strip():
        errs.append("asset_id missing")
    forbidden = patch.get("actions_forbidden") or []
    if "write_languages_id" not in forbidden:
        errs.append("actions_forbidden must include write_languages_id (contract)")
    deletion = patch.get("deletion_declaration") or {}
    if deletion.get("deletes_assets") is not False:
        errs.append("deletion_declaration.deletes_assets must be false")
    return errs


def render_page(patch: dict) -> str:
    src = patch.get("source") or {}
    payload = patch.get("payload") or {}
    meta = patch.get("meta") or {}
    locale = src.get("locale_to") or "id"
    title = html.escape(src.get("page_title") or patch.get("asset_id") or "Translated page")
    body = html.escape(payload.get("reviewed_text") or "").replace("\n", "<br>\n")
    src_url = html.escape(src.get("src_url") or "")
    asset_id = html.escape(patch.get("asset_id") or "")
    created = html.escape(meta.get("created_at") or datetime.now(timezone.utc).isoformat())
    return f"""<!DOCTYPE html>
<html lang="{html.escape(locale)}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="b100-lang-patch" content="v0">
  <meta name="b100-review-status" content="human_reviewed">
  <meta name="b100-asset-id" content="{asset_id}">
  <title>{title}</title>
  <style>
    body {{ font-family: "Segoe UI", "Microsoft YaHei", sans-serif; margin: 0; background: #f8fafc; color: #0f172a; }}
    .wrap {{ max-width: 800px; margin: 0 auto; padding: 20px 16px 48px; }}
    .meta {{ font-size: 12px; color: #64748b; margin-bottom: 12px; }}
    .badge {{ display: inline-block; background: #d1fae5; color: #065f46; padding: 2px 8px; border-radius: 999px; font-weight: 700; font-size: 11px; }}
    .content {{ background: #fff; border: 1px solid #e2e8f0; border-radius: 12px; padding: 16px; line-height: 1.6; font-size: 15px; }}
    a {{ color: #0b5fa5; }}
  </style>
</head>
<body>
  <div class="wrap">
    <p class="meta"><span class="badge">human_reviewed</span> asset: {asset_id} · locale: {html.escape(locale)} · {created}</p>
    <p class="meta">source: <a href="{src_url}">{src_url or "(none)"}</a></p>
    <h1>{title}</h1>
    <div class="content">{body}</div>
  </div>
</body>
</html>
"""


def main() -> int:
    ap = argparse.ArgumentParser(description="Apply bible100.lang_patch.v0 to languages/*")
    ap.add_argument("patch_json", type=Path)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument(
        "--apply-official",
        action="store_true",
        help="Write to languages/<loc>/pages/ instead of _from_patches/",
    )
    ap.add_argument("--force", action="store_true", help="Apply even if validation has warnings only")
    args = ap.parse_args()

    path = args.patch_json
    if not path.is_file():
        print(f"FAIL: missing {path}", file=sys.stderr)
        return 1
    patch = json.loads(path.read_text(encoding="utf-8"))
    errs = validate_patch(patch)
    if errs:
        print("FAIL: patch validation", file=sys.stderr)
        for e in errs:
            print(f"  · {e}", file=sys.stderr)
        return 1

    locale = (patch.get("source") or {}).get("locale_to") or "id"
    slug = slugify(str(patch.get("asset_id")))
    sub = "pages" if args.apply_official else "_from_patches"
    out_dir = ROOT / "languages" / locale / sub
    out_path = out_dir / f"{slug}.html"
    page = render_page(patch)

    print(f"OK validate · locale={locale} · asset={slug}")
    print(f"→ {out_path.relative_to(ROOT)}")
    if args.dry_run:
        print("dry-run: not written")
        return 0

    out_dir.mkdir(parents=True, exist_ok=True)
    out_path.write_text(page, encoding="utf-8")
    # index stub for browsing
    idx = out_dir / "index.html"
    if not idx.is_file():
        idx.write_text(
            "<!DOCTYPE html><html lang='zh-Hant'><head><meta charset='UTF-8'><title>patches</title></head>"
            f"<body><h1>languages/{locale}/{sub}</h1><p>Patch-applied pages. Tier-03.</p></body></html>",
            encoding="utf-8",
        )
    print("written")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

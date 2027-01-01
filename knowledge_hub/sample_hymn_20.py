# -*- coding: utf-8 -*-
"""
Offline Enrichment Sample Builder (Top 20 of 1,845 Hymns)
- Reads hymn_management/data/default-htm-catalog-embedded.js (read-only).
- Checks sort_key cleanliness (e.g. trailing comma in '0146,'), explicit tune_canonical,
  tradition/era from Zheng code, and cross-checks local matches in knowledge_hub.db.
- Never guesses missing tunes; marks missing tunes as 'low' / 'missing_in_source'.
- Outputs hymn_20_sample.csv and hymn_20_sample.html.
"""

from __future__ import annotations
import csv
import html
from datetime import datetime
from pathlib import Path

from db import BASE_DIR, init_db
from match_canonical import extract_tunes, load_1845_catalog, normalize_cjk_title

REGION_MAP = {
    "A": "早期教會 / 希伯來",
    "B": "早期教會",
    "C": "東正教 / 東方教會",
    "D": "中世紀拉丁聖詩",
    "E": "德國 / 宗教改革",
    "F": "歐洲大陸（法/荷/北歐）",
    "G": "蘇格蘭 / 日內瓦韻文詩篇",
    "H": "英國聖詩",
    "J": "美國聖詩",
    "K": "華人聖詩",
    "L": "亞洲 / 世界聖詩",
    "M": "現代敬拜 / 福音詩歌",
    "N": "普世 / 當代補充",
}


def _num_sort_key(row: dict) -> tuple[int, str]:
    digits = "".join(ch for ch in str(row.get("number", "")) if ch.isdigit())
    return (int(digits) if digits else 999999, str(row.get("number", "")))


def build_sample_20() -> dict:
    all_rows = sorted(load_1845_catalog(), key=_num_sort_key)
    rows = all_rows[:20]
    conn = init_db()

    # Pre-load local hymn items for fast cross-check
    local_items = conn.execute(
        """
        SELECT id, storage_id, title, filename, hymnal_book, media_code
        FROM items
        WHERE status='active' AND storage_id IN ('C_HYMNBOOK', 'F_PH_HYMN')
        """
    ).fetchall()

    by_tune: dict[str, list[dict]] = {}
    by_zh: dict[str, list[dict]] = {}
    for it in local_items:
        d = dict(it)
        for t in extract_tunes(d["title"]):
            by_tune.setdefault(t, []).append(d)
        nz = normalize_cjk_title(d["title"])
        if len(nz) >= 2:
            by_zh.setdefault(nz, []).append(d)

    conn.close()

    enriched = []
    for idx, r in enumerate(rows, 1):
        raw_num = str(r.get("number", "")).strip()
        sort_ok = "ok" if raw_num.isdigit() else f"needs_check (raw='{raw_num}')"

        full_text = f"{r.get('full', '')} {r.get('en', '')} {r.get('href', '')}"
        tunes = sorted(extract_tunes(full_text, en_title=str(r.get("en", ""))))
        tune_canonical = tunes[0] if tunes else ""

        zheng_code = str(r.get("catalog", "")).strip()
        region = REGION_MAP.get(zheng_code[:1].upper(), "待核對") if zheng_code else "缺鄭氏碼"

        zh = str(r.get("zh", "")).strip()
        norm_zh = normalize_cjk_title(zh)

        if tune_canonical:
            matched = by_tune.get(tune_canonical, [])
            confidence = "high" if matched else "medium"
            match_note = f"曲調 {tune_canonical} 命中本地 {len(matched)} 筆" if matched else f"曲調 {tune_canonical}（本地暫無同調檔）"
        else:
            matched = by_zh.get(norm_zh, [])
            confidence = "low"
            match_note = f"缺曲調名（本地同名 {len(matched)} 筆，禁止自動貼碼）" if matched else "缺曲調名（missing_in_source）"

        enriched.append({
            "row_no": idx,
            "number": raw_num,
            "sort_ok": sort_ok,
            "zheng_code": zheng_code,
            "region": region,
            "title_zh": zh,
            "title_en": str(r.get("en", "")).strip(),
            "author": str(r.get("author", "")).strip(),
            "tune_canonical": tune_canonical or "(missing_in_source)",
            "local_match_count": len(matched),
            "confidence": confidence,
            "rights_status": "needs_review",
            "href": str(r.get("href", "")).strip(),
            "notes": match_note,
        })

    # Write CSV
    csv_path = BASE_DIR / "hymn_20_sample.csv"
    fieldnames = list(enriched[0].keys()) if enriched else []
    with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(enriched)

    # Write HTML
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    tr_html = []
    for e in enriched:
        conf_cls = "ok" if e["confidence"] == "high" else ("mid" if e["confidence"] == "medium" else "low")
        orig_link = f"../hymn_management/hymn/{html.escape(e['href'])}" if e["href"] else "#"
        tr_html.append(
            f"<tr>"
            f"<td>{e['row_no']}</td>"
            f"<td><code>{html.escape(e['number'])}</code><br><small>{html.escape(e['sort_ok'])}</small></td>"
            f"<td><code>{html.escape(e['zheng_code'])}</code><br><small>{html.escape(e['region'])}</small></td>"
            f"<td><strong>{html.escape(e['title_zh'])}</strong><br><small>{html.escape(e['title_en'])}</small></td>"
            f"<td>{html.escape(e['author'])}</td>"
            f"<td><code>{html.escape(e['tune_canonical'])}</code></td>"
            f"<td><span class='badge {conf_cls}'>{html.escape(e['confidence'])}</span><br><small>{html.escape(e['notes'])}</small></td>"
            f"<td><span class='badge low'>{html.escape(e['rights_status'])}</span></td>"
            f"<td><a href='{orig_link}' target='_blank'>開原頁</a></td>"
            f"</tr>"
        )

    html_doc = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>1,845 首史話表 · 前 20 筆離線擴充樣本</title>
  <style>
    body {{ margin:0; font-family:"Microsoft JhengHei",system-ui,sans-serif; background:#f6f7f9; color:#1e293b; }}
    header {{ background:#0f172a; color:#fff; padding:20px 28px; }}
    .wrap {{ max-width:1320px; margin:20px auto; padding:0 18px 40px; }}
    table {{ width:100%; border-collapse:collapse; background:#fff; border:1px solid #e2e8f0; border-radius:10px; overflow:hidden; }}
    th,td {{ padding:9px 11px; border-bottom:1px solid #e2e8f0; text-align:left; font-size:0.88rem; vertical-align:top; }}
    th {{ background:#f1f5f9; }}
    code {{ background:#eff6ff; color:#1d4ed8; padding:2px 6px; border-radius:4px; font-weight:600; }}
    .badge {{ display:inline-block; padding:2px 7px; border-radius:6px; font-size:0.76rem; font-weight:700; }}
    .badge.ok {{ background:#ecfdf5; color:#047857; }}
    .badge.mid {{ background:#fef3c7; color:#b45309; }}
    .badge.low {{ background:#fee2e2; color:#b91c1c; }}
    small {{ color:#64748b; }}
  </style>
</head>
<body>
  <header>
    <h1 style="margin:0;font-size:1.35rem;">1,845 首史話表 · 依原編號前 20 筆離線擴充樣本（只讀核對，未改原表）</h1>
    <p style="margin:4px 0 0;opacity:0.85;font-size:0.88rem;">輸出 CSV：hymn_20_sample.csv ｜ 缺曲調名不推估、版權預設 needs_review ｜ {now_str}</p>
  </header>
  <div class="wrap">
    <table>
      <thead>
        <tr>
          <th>#</th><th>原編號 / 排序檢查</th><th>鄭氏碼 / 傳統地區</th><th>中英文詩名</th>
          <th>作者</th><th>曲調 (Tune)</th><th>本地比對與置信度</th><th>版權</th><th>原頁</th>
        </tr>
      </thead>
      <tbody>{''.join(tr_html)}</tbody>
    </table>
  </div>
</body>
</html>
"""
    html_path = BASE_DIR / "hymn_20_sample.html"
    html_path.write_text(html_doc, encoding="utf-8")

    return {
        "sample_count": len(enriched),
        "with_tune": sum(1 for e in enriched if e["tune_canonical"] != "(missing_in_source)"),
        "sort_warnings": [e["number"] for e in enriched if e["sort_ok"] != "ok"],
        "csv_path": str(csv_path),
        "html_path": str(html_path),
    }


if __name__ == "__main__":
    print(build_sample_20())

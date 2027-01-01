# -*- coding: utf-8 -*-
"""
15-Hymn Tune Boundary Spotcheck Report (15 首曲調邊界抽檢表)
Selects 15 representative edge cases from the 1,845-hymn catalog:
- 3-letter short tunes (DIX)
- Multi-word / ST. / 'S tunes (ST. ELIZABETH, MERLE'S TUNE, EIN FESTE BURG, DEO GRACIAS)
- Numbered / href-derived tunes (GENEVAN 42, OLD HUNDREDTH, CWM RHONDDA, ROYAL OAK)
- ALL-CAPS English title guard (A NEW JERUSALEM WE SEEK -> empty tune)
Outputs tune_15_spotcheck.csv and tune_15_spotcheck.html for human review.
"""

from __future__ import annotations
import csv
import html
from datetime import datetime

from db import BASE_DIR
from match_canonical import extract_tunes, load_1845_catalog

TARGET_NUMBERS = [
    "0019",  # DIX (3-letter)
    "0017",  # ST. ELIZABETH
    "0046",  # MERLE'S TUNE
    "0208",  # DEO GRACIAS
    "0776",  # EIN FESTE BURG
    "1284",  # ES IST EIN ROS
    "0001",  # OLD HUNDREDTH / GENEVAN 134 (href)
    "0020",  # ROYAL OAK (href)
    "0043",  # CWM RHONDDA (href)
    "0059",  # GENEVAN 42 (href)
    "0061",  # VENI EMMANUEL
    "0070",  # WINCHESTER NEW
    "0076",  # ADESTE FIDELES
    "1764",  # A NEW JERUSALEM WE SEEK (ALL-CAPS guard)
    "0466",  # EVENTIDE
]


def build_spotcheck_15() -> dict:
    catalog = load_1845_catalog()
    by_num = {}
    for r in catalog:
        num = "".join(ch for ch in str(r.get("number", "")) if ch.isdigit()).zfill(4)
        if num not in by_num:
            by_num[num] = r

    selected = []
    for idx, tnum in enumerate(TARGET_NUMBERS, 1):
        r = by_num.get(tnum)
        if not r:
            continue
        full_text = f"{r.get('full', '')} {r.get('en', '')} {r.get('href', '')}"
        tunes = sorted(extract_tunes(full_text, en_title=str(r.get("en", ""))))
        selected.append({
            "idx": idx,
            "number": str(r.get("number", "")).strip(),
            "zheng_code": str(r.get("catalog", "")).strip(),
            "title_zh": str(r.get("zh", "")).strip(),
            "title_en": str(r.get("en", "")).strip(),
            "extracted_tunes": "; ".join(tunes) if tunes else "(none)",
            "href": str(r.get("href", "")).strip(),
            "verdict": "",
            "notes": "",
        })

    csv_path = BASE_DIR / "tune_15_spotcheck.csv"
    with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(selected[0].keys()) if selected else [])
        writer.writeheader()
        writer.writerows(selected)

    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    rows_html = "".join(
        f"<tr>"
        f"<td>{s['idx']}</td>"
        f"<td><code>{html.escape(s['number'])}</code><br><small>{html.escape(s['zheng_code'])}</small></td>"
        f"<td><strong>{html.escape(s['title_zh'])}</strong><br><small>{html.escape(s['title_en'])}</small></td>"
        f"<td><code>{html.escape(s['extracted_tunes'])}</code></td>"
        f"<td style='font-size:0.78rem;color:#64748b;'>{html.escape(s['href'])}</td>"
        f"<td><a href='../hymn_management/hymn/{html.escape(s['href'])}' target='_blank'>開原頁</a></td>"
        f"</tr>"
        for s in selected
    )

    html_doc = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>15 首曲調邊界抽檢表</title>
  <style>
    body {{ margin:0; font-family:"Microsoft JhengHei",system-ui,sans-serif; background:#f6f7f9; color:#1e293b; }}
    header {{ background:#0f172a; color:#fff; padding:20px 28px; }}
    .wrap {{ max-width:1280px; margin:20px auto; padding:0 18px 40px; }}
    table {{ width:100%; border-collapse:collapse; background:#fff; border:1px solid #e2e8f0; border-radius:10px; overflow:hidden; }}
    th,td {{ padding:9px 11px; border-bottom:1px solid #e2e8f0; text-align:left; font-size:0.88rem; vertical-align:top; }}
    th {{ background:#f1f5f9; }}
    code {{ background:#eff6ff; color:#1d4ed8; padding:2px 6px; border-radius:4px; font-weight:600; }}
  </style>
</head>
<body>
  <header>
    <h1 style="margin:0;font-size:1.35rem;">15 首曲調邊界抽檢表（短調名 / 多詞 / 連字號 / 全大寫防呆）</h1>
    <p style="margin:4px 0 0;opacity:0.85;font-size:0.88rem;">輸出 CSV：tune_15_spotcheck.csv ｜ 產生時間：{now_str}</p>
  </header>
  <div class="wrap">
    <table>
      <thead><tr><th>#</th><th>編號 / 鄭氏碼</th><th>中英文詩名</th><th>抽取出的曲調</th><th>來源檔名 (href)</th><th>原頁</th></tr></thead>
      <tbody>{rows_html}</tbody>
    </table>
  </div>
</body>
</html>
"""
    html_path = BASE_DIR / "tune_15_spotcheck.html"
    html_path.write_text(html_doc, encoding="utf-8")
    return {"count": len(selected), "csv": str(csv_path), "html": str(html_path)}


if __name__ == "__main__":
    print(build_spotcheck_15())

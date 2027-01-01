# -*- coding: utf-8 -*-
"""
Full 1,845-Hymn Offline Enrichment & History Index Builder
- Reads hymn_management/data/default-htm-catalog-embedded.js (read-only).
- Never guesses missing tunes; marks missing tunes as (missing_in_source) / low.
- Outputs knowledge_hub/hymn_1845_enriched.csv and knowledge_hub/hymn_1845_index.html.
"""

from __future__ import annotations
import csv
import html
import json
from datetime import datetime

from db import BASE_DIR, init_db
from match_canonical import extract_tunes, load_1845_catalog, normalize_cjk_title
from sample_hymn_20 import REGION_MAP, _num_sort_key


def build_full_1845() -> dict:
    all_rows = sorted(load_1845_catalog(), key=_num_sort_key)
    conn = init_db()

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
    for idx, r in enumerate(all_rows, 1):
        raw_num = str(r.get("number", "")).strip()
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
        else:
            matched = by_zh.get(norm_zh, [])
            confidence = "low"

        enriched.append({
            "row_no": idx,
            "number": raw_num,
            "zheng_code": zheng_code,
            "region": region,
            "title_zh": zh,
            "title_en": str(r.get("en", "")).strip(),
            "author": str(r.get("author", "")).strip(),
            "tune_canonical": tune_canonical,
            "local_match_count": len(matched),
            "confidence": confidence,
            "hymnal_refs": "",      # Reserved for verified hymnal numbers
            "hymnary_url": "",      # Reserved for verified Hymnary links
            "meter_time": "",       # Reserved for Meter / Time Signature
            "rights_status": "needs_review",
            "href": str(r.get("href", "")).strip(),
        })

    csv_path = BASE_DIR / "hymn_1845_enriched.csv"
    fieldnames = list(enriched[0].keys()) if enriched else []
    with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(enriched)

    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    data_json = json.dumps(enriched, ensure_ascii=False)
    with_tune = sum(1 for e in enriched if e["tune_canonical"])
    high_cnt = sum(1 for e in enriched if e["confidence"] == "high")

    html_doc = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>1,845 首聖詩史話碼對照表（離線擴充骨架）</title>
  <style>
    body {{ margin:0; font-family:"Microsoft JhengHei",system-ui,sans-serif; background:#f6f7f9; color:#1e293b; }}
    header {{ background:linear-gradient(135deg,#0f172a,#1e3a8a); color:#fff; padding:20px 28px; }}
    .wrap {{ max-width:1360px; margin:18px auto; padding:0 18px 40px; }}
    .bar {{ background:#fff; border:1px solid #e2e8f0; border-radius:10px; padding:14px; display:flex; gap:10px; flex-wrap:wrap; margin-bottom:14px; }}
    .bar input, .bar select {{ padding:8px 11px; border:1px solid #e2e8f0; border-radius:8px; font-size:0.9rem; }}
    .bar input {{ flex:1; min-width:240px; }}
    table {{ width:100%; border-collapse:collapse; background:#fff; border:1px solid #e2e8f0; border-radius:10px; overflow:hidden; }}
    th,td {{ padding:8px 10px; border-bottom:1px solid #e2e8f0; text-align:left; font-size:0.86rem; vertical-align:top; }}
    th {{ background:#f1f5f9; position:sticky; top:0; }}
    code {{ background:#eff6ff; color:#1d4ed8; padding:2px 6px; border-radius:4px; font-weight:600; }}
    .badge {{ display:inline-block; padding:2px 7px; border-radius:6px; font-size:0.75rem; font-weight:700; }}
    .high {{ background:#ecfdf5; color:#047857; }}
    .medium {{ background:#fef3c7; color:#b45309; }}
    .low {{ background:#fee2e2; color:#b91c1c; }}
  </style>
</head>
<body>
  <header>
    <h1 style="margin:0;font-size:1.35rem;">1,845 首聖詩史話碼對照表（離線擴充骨架）</h1>
    <p style="margin:4px 0 0;opacity:0.85;font-size:0.88rem;">總計 {len(enriched):,} 首 ｜ 含明確曲調名 {with_tune:,} 首 ｜ 本地曲調高置信命中 {high_cnt:,} 首 ｜ 更新：{now_str}</p>
  </header>
  <div class="wrap">
    <div class="bar">
      <input id="q" type="search" placeholder="搜尋中文/英文詩名、作者、鄭氏碼、曲調名或原編號…">
      <select id="fConf">
        <option value="">全部置信度 ({len(enriched):,})</option>
        <option value="high">high（曲調命中本地，{high_cnt:,}）</option>
        <option value="medium">medium（有曲調名）</option>
        <option value="low">low（缺曲調名，待人工對譜）</option>
      </select>
      <select id="fRegion">
        <option value="">全部傳統 / 地區</option>
      </select>
    </div>
    <div id="info" style="margin-bottom:8px;font-size:0.85rem;color:#64748b;"></div>
    <table>
      <thead>
        <tr>
          <th>原編號</th><th>傳統 / 地區</th><th>鄭氏碼</th><th>中文詩名</th><th>英文詩名</th>
          <th>作者</th><th>曲調 (Tune)</th><th>本地命中</th><th>原頁</th>
        </tr>
      </thead>
      <tbody id="tbody"></tbody>
    </table>
  </div>
  <script>
    const DATA = {data_json};
    const regions = [...new Set(DATA.map(d => d.region))].sort();
    const fRegion = document.getElementById("fRegion");
    fRegion.innerHTML += regions.map(r => `<option value="${{r}}">${{r}}</option>`).join("");
    function esc(s) {{ return String(s ?? "").replace(/[&<>"]/g, c => ({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}}[c])); }}
    function render() {{
      const q = document.getElementById("q").value.trim().toLowerCase();
      const cf = document.getElementById("fConf").value;
      const rg = fRegion.value;
      const filtered = DATA.filter(d => {{
        if (cf && d.confidence !== cf) return false;
        if (rg && d.region !== rg) return false;
        if (!q) return true;
        return (d.number + " " + d.zheng_code + " " + d.title_zh + " " + d.title_en + " " + d.author + " " + d.tune_canonical).toLowerCase().includes(q);
      }});
      const show = filtered.slice(0, 200);
      document.getElementById("info").textContent = `符合 ${{filtered.length}} 首（頁面顯示前 ${{show.length}} 首；完整資料請見 hymn_1845_enriched.csv）`;
      document.getElementById("tbody").innerHTML = show.map(d => `
        <tr>
          <td><code>${{esc(d.number)}}</code></td>
          <td>${{esc(d.region)}}</td>
          <td><code>${{esc(d.zheng_code || "-")}}</code></td>
          <td><strong>${{esc(d.title_zh)}}</strong></td>
          <td>${{esc(d.title_en)}}</td>
          <td>${{esc(d.author)}}</td>
          <td>${{d.tune_canonical ? `<code>${{esc(d.tune_canonical)}}</code>` : "<small style='color:#94a3b8'>(missing)</small>"}}</td>
          <td><span class="badge ${{d.confidence}}">${{d.confidence}} (${{d.local_match_count}})</span></td>
          <td><a href="../hymn_management/hymn/${{esc(d.href)}}" target="_blank">開原頁</a></td>
        </tr>
      `).join("");
    }}
    document.getElementById("q").addEventListener("input", render);
    document.getElementById("fConf").addEventListener("change", render);
    fRegion.addEventListener("change", render);
    render();
  </script>
</body>
</html>
"""
    html_path = BASE_DIR / "hymn_1845_index.html"
    html_path.write_text(html_doc, encoding="utf-8")
    return {
        "total": len(enriched),
        "with_tune": with_tune,
        "high": high_cnt,
        "csv": str(csv_path),
        "html": str(html_path),
    }


if __name__ == "__main__":
    print(build_full_1845())

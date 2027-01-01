# -*- coding: utf-8 -*-
"""
Generates Content Coverage & Data Quality Report v1.2 (coverage_report.html)
showing exact text extraction status (ok, empty_scan, failed, skipped_binary, pending),
extension distribution, page counts, missing files, rights status, and canonical candidates.
"""

from __future__ import annotations
import html
from datetime import datetime
from db import BASE_DIR, init_db
from taxonomy import LCC_CLASSES


def fmt_size(num_bytes: int) -> str:
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if num_bytes < 1024:
            return f"{num_bytes:.1f} {unit}"
        num_bytes /= 1024
    return f"{num_bytes:.1f} PB"


def generate_coverage_report() -> dict:
    conn = init_db()
    total = conn.execute("SELECT COUNT(*) FROM items").fetchone()[0]
    active = conn.execute("SELECT COUNT(*) FROM items WHERE status='active'").fetchone()[0]
    missing = conn.execute("SELECT COUNT(*) FROM items WHERE status='missing'").fetchone()[0]
    with_text = conn.execute("SELECT COUNT(*) FROM items WHERE length(trim(transcript_or_text)) > 0").fetchone()[0]
    empty_scan = conn.execute("SELECT COUNT(*) FROM items WHERE extract_status='empty_scan'").fetchone()[0]
    failed_ext = conn.execute("SELECT COUNT(*) FROM items WHERE extract_status='failed'").fetchone()[0]
    total_bytes = conn.execute("SELECT COALESCE(SUM(file_size), 0) FROM items WHERE status='active'").fetchone()[0]
    cand_cnt = conn.execute("SELECT COUNT(*) FROM canonical_candidates").fetchone()[0]

    by_storage = conn.execute(
        """
        SELECT storage_id,
               COUNT(*) AS total,
               SUM(CASE WHEN status='active' THEN 1 ELSE 0 END) AS active_cnt,
               SUM(CASE WHEN status='missing' THEN 1 ELSE 0 END) AS missing_cnt,
               SUM(CASE WHEN length(trim(transcript_or_text)) > 0 THEN 1 ELSE 0 END) AS text_cnt,
               SUM(CASE WHEN extract_status='empty_scan' THEN 1 ELSE 0 END) AS scan_cnt,
               COALESCE(SUM(file_size), 0) AS bytes_sum
        FROM items
        GROUP BY storage_id
        ORDER BY total DESC
        """
    ).fetchall()

    by_ext = conn.execute(
        """
        SELECT CASE WHEN ext='' THEN '(無副檔名)' ELSE ext END AS ext_name,
               COUNT(*) AS cnt,
               SUM(CASE WHEN length(trim(transcript_or_text)) > 0 THEN 1 ELSE 0 END) AS text_cnt,
               SUM(CASE WHEN extract_status='empty_scan' THEN 1 ELSE 0 END) AS scan_cnt,
               COALESCE(AVG(CASE WHEN text_chars > 0 THEN text_chars END), 0) AS avg_len,
               COALESCE(SUM(file_size), 0) AS bytes_sum
        FROM items
        GROUP BY ext_name
        ORDER BY cnt DESC
        LIMIT 30
        """
    ).fetchall()

    by_lcc = conn.execute(
        "SELECT lcc_class, COUNT(*) AS cnt FROM items GROUP BY lcc_class ORDER BY cnt DESC"
    ).fetchall()

    by_rights = conn.execute(
        "SELECT rights_status, COUNT(*) AS cnt FROM items GROUP BY rights_status ORDER BY cnt DESC"
    ).fetchall()

    conn.close()

    storage_rows = "".join(
        f"<tr><td><strong>{html.escape(r['storage_id'])}</strong></td>"
        f"<td>{r['total']:,}</td><td>{r['active_cnt']:,}</td><td>{r['missing_cnt']:,}</td>"
        f"<td>{r['text_cnt']:,} ({(r['text_cnt']/r['total']*100 if r['total'] else 0):.1f}%)</td>"
        f"<td>{r['scan_cnt']:,}</td>"
        f"<td>{fmt_size(r['bytes_sum'])}</td></tr>"
        for r in by_storage
    )

    ext_rows = "".join(
        f"<tr><td><code>{html.escape(r['ext_name'])}</code></td>"
        f"<td>{r['cnt']:,}</td><td>{r['text_cnt']:,}</td><td>{r['scan_cnt']:,}</td>"
        f"<td>{int(r['avg_len']):,} 字</td><td>{fmt_size(r['bytes_sum'])}</td></tr>"
        for r in by_ext
    )

    lcc_rows = "".join(
        f"<tr><td><strong>{html.escape(r['lcc_class'])}</strong> · {html.escape(LCC_CLASSES.get(r['lcc_class'], '其他'))}</td>"
        f"<td>{r['cnt']:,}</td></tr>"
        for r in by_lcc
    )

    rights_rows = "".join(
        f"<tr><td><code>{html.escape(r['rights_status'])}</code></td><td>{r['cnt']:,}</td></tr>"
        for r in by_rights
    )

    pct_text = (with_text / total * 100) if total else 0
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")

    doc = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>知識庫內容覆蓋率報告 · v1.2</title>
  <style>
    body {{ margin:0; font-family:"Microsoft JhengHei",system-ui,sans-serif; background:#f6f7f9; color:#1e293b; }}
    header {{ background:#0f172a; color:#fff; padding:20px 28px; }}
    .wrap {{ max-width:1160px; margin:20px auto; padding:0 18px 40px; }}
    .kpis {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(170px,1fr)); gap:12px; margin-bottom:20px; }}
    .kpi {{ background:#fff; border:1px solid #e2e8f0; border-radius:10px; padding:14px; }}
    .kpi .num {{ font-size:1.4rem; font-weight:700; color:#1d4ed8; }}
    .kpi .lbl {{ font-size:0.84rem; color:#64748b; margin-top:4px; }}
    table {{ width:100%; border-collapse:collapse; background:#fff; border:1px solid #e2e8f0; border-radius:10px; overflow:hidden; margin-bottom:20px; }}
    th,td {{ padding:9px 12px; border-bottom:1px solid #e2e8f0; text-align:left; font-size:0.9rem; }}
    th {{ background:#f1f5f9; }}
    h2 {{ font-size:1.15rem; margin:22px 0 10px; }}
  </style>
</head>
<body>
  <header>
    <h1 style="margin:0;font-size:1.4rem;">知識庫內容覆蓋率與品質報告（v1.2）</h1>
    <p style="margin:4px 0 0;opacity:0.8;font-size:0.88rem;">產生時間：{now_str}</p>
  </header>
  <div class="wrap">
    <div class="kpis">
      <div class="kpi"><div class="num">{total:,}</div><div class="lbl">總編目筆數（有效 {active:,}）</div></div>
      <div class="kpi"><div class="num">{with_text:,} ({pct_text:.1f}%)</div><div class="lbl">已抽取可搜全文</div></div>
      <div class="kpi"><div class="num">{empty_scan:,} / {failed_ext:,}</div><div class="lbl">無文字層掃描件 / 失敗</div></div>
      <div class="kpi"><div class="num">{cand_cnt:,}</div><div class="lbl">同曲歸併候選組</div></div>
      <div class="kpi"><div class="num">{fmt_size(total_bytes)}</div><div class="lbl">已索引檔案總容量</div></div>
    </div>

    <h2>1. 各館藏區統計</h2>
    <table>
      <thead><tr><th>儲存區</th><th>總筆數</th><th>有效</th><th>遺失</th><th>已抽全文</th><th>需OCR掃描件</th><th>容量</th></tr></thead>
      <tbody>{storage_rows}</tbody>
    </table>

    <h2>2. 前 30 大副檔名與內文抽取覆蓋率</h2>
    <table>
      <thead><tr><th>副檔名</th><th>檔案數</th><th>已抽文字數</th><th>掃描件數</th><th>平均字數</th><th>容量</th></tr></thead>
      <tbody>{ext_rows}</tbody>
    </table>

    <h2>3. LCC 學科分布</h2>
    <table>
      <thead><tr><th>LCC 主類</th><th>筆數</th></tr></thead>
      <tbody>{lcc_rows}</tbody>
    </table>

    <h2>4. 版權與隱私分級</h2>
    <table>
      <thead><tr><th>狀態</th><th>筆數</th></tr></thead>
      <tbody>{rights_rows}</tbody>
    </table>
  </div>
</body>
</html>
"""
    out_path = BASE_DIR / "coverage_report.html"
    out_path.write_text(doc, encoding="utf-8")
    return {
        "total": total,
        "active": active,
        "missing": missing,
        "with_text": with_text,
        "empty_scan": empty_scan,
        "failed": failed_ext,
        "canonical_candidates": cand_cnt,
        "total_size": fmt_size(total_bytes),
        "report_path": str(out_path),
    }


if __name__ == "__main__":
    print(generate_coverage_report())

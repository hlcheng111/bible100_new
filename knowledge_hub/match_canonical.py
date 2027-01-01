# -*- coding: utf-8 -*-
"""
Tune-Aware Canonical Hymn Matcher & 1,845-Hymn Zheng Code Candidate Builder (v1.3)
Fixes the "Same Title, Different Tune" trap (e.g. 聖哉聖哉聖哉 Schubert E05A-05A vs NICAEA H06-03):
- Extracts uppercase Tune Names (e.g. NICAEA, EVENTIDE, GLORIA) and English words.
- Splits candidate groups by (normalized_zh, detected_tune) so different tunes never merge.
- Matches 1,845 catalog by Tune Name first when present, preventing false Zheng code assignment.
- Assigns realistic confidence: 'high' (tune or en+zh match), 'medium' (zh-only, no conflict).
"""

from __future__ import annotations
import html
import json
import re
from collections import defaultdict
from datetime import datetime

from db import BASE_DIR, init_db
from search_helper import _S2T

CATALOG_JS = BASE_DIR.parent / "hymn_management" / "data" / "default-htm-catalog-embedded.js"

TUNE_STOPWORDS = {
    "MP3", "MP4", "WAV", "MIDI", "PDF", "JPG", "JPEG", "PNG", "DOC", "DOCX",
    "HTM", "HTML", "TXT", "ANON", "TRAD", "SATB", "PIANO", "ORGAN", "SOLO",
    "HYMN", "HYMNS", "PSALM", "SONG", "CHORUS", "LORD", "GOD", "JESUS", "CHRIST",
    "HOLY", "AMEN", "PRAISE", "KING", "GRACE", "LOVE", "KINGDOM", "GLORY",
    "THE", "AND", "FOR", "YOU", "OUR", "ALL", "NEW", "SEEK", "WAY", "MY",
    "SAVIOUR", "LEADS", "ME", "YES", "WHO", "ARE", "THIS", "THAT", "WITH",
}


def to_traditional(text: str) -> str:
    return "".join(_S2T.get(ch, ch) for ch in text)


def normalize_cjk_title(raw: str) -> str:
    t = to_traditional(raw)
    t = re.sub(r"[A-Za-z0-9_.\-]+", " ", t)
    t = re.sub(r"[▲●◆★\[\]【】()（）「」『』,，.。!！?？:：;；/\\·\s]+", "", t)
    t = re.sub(r"(簡譜|歌譜|五線譜|伴奏|純音樂|合唱|獨唱)$", "", t)
    return t.strip()


KNOWN_SHORT_TUNES = {"DIX", "REX", "LUX", "PAX", "SOL"}


def extract_tunes(text: str, en_title: str = "") -> set[str]:
    """
    Extract multi-word uppercase hymn tune names (e.g. DEO GRACIAS, EIN FESTE BURG, ES IST EIN ROS,
    ST. ELIZABETH, MERLE'S TUNE, GENEVAN 42) plus known 3-letter tunes like DIX.
    Prevents ALL-CAPS English titles (e.g. A NEW JERUSALEM WE SEEK) from being mistaken for tune names.
    """
    cleaned = text
    # If the English title itself is ALL-CAPS (e.g. A NEW JERUSALEM WE SEEK), strip it before looking for tune!
    en_letters = re.sub(r"[^A-Za-z]", "", en_title)
    if en_letters and en_letters.isupper() and len(en_letters) >= 6:
        cleaned = cleaned.replace(en_title, " ")

    # Normalize possessive apostrophes inside uppercase phrases (e.g. MERLE’S TUNE -> MERLE'S TUNE)
    cleaned = cleaned.replace("’", "'")

    # Match uppercase tune phrases including ST. / 'S / optional trailing number (e.g. GENEVAN 42, ST. ELIZABETH)
    phrases = re.findall(
        r"\b((?:ST\.\s+)?[A-Z]{2,}(?:(?:'S)?[\s\-']+[A-Z0-9]{2,})*)\b",
        cleaned,
    )
    results = set()
    for p in phrases:
        p_norm = re.sub(r"\s+", " ", p).strip(" -'")
        # Strip pure numeric-only tokens
        if p_norm.isdigit():
            continue
        words = p_norm.split()
        if len(words) == 1:
            if p_norm in TUNE_STOPWORDS:
                continue
            if len(p_norm) < 4 and p_norm not in KNOWN_SHORT_TUNES:
                continue
        if all(w in TUNE_STOPWORDS for w in words):
            continue
        if en_title and p_norm == re.sub(r"\s+", " ", en_title).strip().upper():
            continue
        results.add(p_norm)
    return results


def load_1845_catalog() -> list[dict]:
    if not CATALOG_JS.exists():
        return []
    raw = CATALOG_JS.read_text(encoding="utf-8")
    idx = raw.find("{")
    if idx < 0:
        return []
    data = json.loads(raw[idx:].rstrip().rstrip(";"))
    return data.get("rows", [])


def build_candidates(min_group_size: int = 2) -> dict:
    catalog_rows = load_1845_catalog()

    # Build two lookup indices:
    # 1) tune -> list of catalog rows
    # 2) norm_zh -> list of catalog rows
    by_tune: dict[str, list[dict]] = defaultdict(list)
    by_zh: dict[str, list[dict]] = defaultdict(list)

    for row in catalog_rows:
        cat = row.get("catalog", "").strip()
        if not cat:
            continue
        full_text = f"{row.get('full', '')} {row.get('en', '')} {row.get('href', '')}"
        tunes = extract_tunes(full_text, en_title=row.get("en", ""))
        row_enriched = {**row, "_tunes": tunes, "_norm_zh": normalize_cjk_title(row.get("zh", ""))}
        for t in tunes:
            by_tune[t].append(row_enriched)
        if len(row_enriched["_norm_zh"]) >= 2:
            by_zh[row_enriched["_norm_zh"]].append(row_enriched)

    conn = init_db()
    rows = conn.execute(
        """
        SELECT id, storage_id, title, filename, hymnal_book, media_code, ext
        FROM items
        WHERE status='active' AND (storage_id IN ('C_HYMNBOOK', 'F_PH_HYMN') OR lcc_class='BV')
        """
    ).fetchall()

    # Group items by (norm_zh, primary_tune) so different tunes NEVER merge!
    groups: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for r in rows:
        norm = normalize_cjk_title(r["title"])
        if len(norm) < 2:
            continue
        tunes = sorted(extract_tunes(r["title"]))
        primary_tune = tunes[0] if tunes else ""
        groups[(norm, primary_tune)].append(dict(r))

    cur = conn.cursor()
    cur.execute("DELETE FROM canonical_candidates WHERE status='pending'")

    created = 0
    zheng_matched = 0
    high_cnt = 0

    for (norm_title, primary_tune), items in groups.items():
        matched_row = None
        rule = "跨詩集/影音正規化詩名"
        confidence = "medium"

        # 1) ONLY assign Zheng code when Tune Name matches!
        # Missing tune name -> NEVER auto-assign zheng_code or mark high/medium confidence.
        if primary_tune and primary_tune in by_tune:
            tune_candidates = by_tune[primary_tune]
            best = next((c for c in tune_candidates if c["_norm_zh"] == norm_title), tune_candidates[0])
            matched_row = best
            rule = f"曲調名精準對齊 ({primary_tune})"
            confidence = "high"
            high_cnt += 1
        elif norm_title in by_zh and not primary_tune:
            # Known Chinese title in 1845 catalog, but file lacks tune name -> block auto Zheng code!
            matched_row = None
            rule = "缺曲調名（禁止自動貼鄭氏碼，待人工對譜）"
            confidence = "low"

        if not matched_row and len(items) < min_group_size:
            continue

        zheng_code = matched_row.get("catalog", "").strip() if matched_row else ""
        canonical_title = matched_row.get("zh", "").strip() if matched_row else normalize_cjk_title(items[0]["title"]) or items[0]["title"]
        if primary_tune:
            canonical_title = f"{canonical_title} [{primary_tune}]"

        group_key = f"{zheng_code}:{norm_title}:{primary_tune}" if zheng_code else f"TITLE:{norm_title}:{primary_tune}"
        item_ids = [x["id"] for x in items]

        if zheng_code:
            zheng_matched += 1

        cur.execute(
            """
            INSERT INTO canonical_candidates (
                group_key, canonical_title, zheng_code, match_rule, confidence,
                item_ids_json, item_count, status
            ) VALUES (?, ?, ?, ?, ?, ?, ?, 'pending')
            ON CONFLICT(group_key) DO UPDATE SET
                item_ids_json=excluded.item_ids_json,
                item_count=excluded.item_count,
                zheng_code=excluded.zheng_code,
                match_rule=excluded.match_rule,
                confidence=excluded.confidence
            """,
            (
                group_key, canonical_title, zheng_code, rule, confidence,
                json.dumps(item_ids), len(item_ids),
            ),
        )
        created += 1

    conn.commit()

    top_rows = cur.execute(
        """
        SELECT * FROM canonical_candidates
        ORDER BY (confidence='high') DESC, (zheng_code != '') DESC, item_count DESC
        LIMIT 300
        """
    ).fetchall()

    table_rows = []
    for r in top_rows:
        ids = json.loads(r["item_ids_json"])
        sample_titles = [
            f"{it['storage_id']} | {it['hymnal_book'] or '-'} | {it['media_code']} | {it['filename']}"
            for it in [
                conn.execute("SELECT storage_id, hymnal_book, media_code, filename FROM items WHERE id=?", (i,)).fetchone()
                for i in ids[:5]
            ]
            if it is not None
        ]
        conf_color = "#047857" if r["confidence"] == "high" else ("#b45309" if r["confidence"] == "medium" else "#dc2626")
        table_rows.append(
            f"<tr>"
            f"<td><strong>{html.escape(r['canonical_title'])}</strong></td>"
            f"<td><code>{html.escape(r['zheng_code'] or '-')}</code></td>"
            f"<td><span style='color:{conf_color};font-weight:700;'>{html.escape(r['confidence'])}</span> · {html.escape(r['match_rule'])}</td>"
            f"<td>{r['item_count']}</td>"
            f"<td style='font-size:0.82rem;color:#475569;'>{'<br>'.join(html.escape(s) for s in sample_titles)}</td>"
            f"</tr>"
        )

    conn.close()

    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    html_doc = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>聖詩同曲歸併與鄭氏碼候選報告 · v1.3（曲調防呆版）</title>
  <style>
    body {{ margin:0; font-family:"Microsoft JhengHei",system-ui,sans-serif; background:#f6f7f9; color:#1e293b; }}
    header {{ background:#0f172a; color:#fff; padding:20px 28px; }}
    .wrap {{ max-width:1260px; margin:20px auto; padding:0 18px 40px; }}
    table {{ width:100%; border-collapse:collapse; background:#fff; border:1px solid #e2e8f0; border-radius:10px; overflow:hidden; }}
    th,td {{ padding:10px 12px; border-bottom:1px solid #e2e8f0; text-align:left; font-size:0.9rem; vertical-align:top; }}
    th {{ background:#f1f5f9; }}
    code {{ background:#eff6ff; color:#1d4ed8; padding:2px 6px; border-radius:4px; font-weight:600; }}
  </style>
</head>
<body>
  <header>
    <h1 style="margin:0;font-size:1.4rem;">聖詩同曲歸併與鄭氏碼候選報告（v1.3 曲調防呆版 · 待人工確認）</h1>
    <p style="margin:4px 0 0;opacity:0.85;font-size:0.88rem;">對照 1,845 首史話目錄 ｜ 共 {created:,} 組候選（高置信曲調對齊：{high_cnt:,} 組；對上鄭氏碼：{zheng_matched:,} 組）｜ 顯示前 300 組 ｜ {now_str}</p>
  </header>
  <div class="wrap">
    <table>
      <thead><tr><th>標準詩名 / 曲調</th><th>候選鄭氏碼</th><th>置信度與匹配規則</th><th>關聯檔案數</th><th>前 5 筆關聯檔案預覽</th></tr></thead>
      <tbody>{''.join(table_rows)}</tbody>
    </table>
  </div>
</body>
</html>
"""
    out_path = BASE_DIR / "canonical_candidates.html"
    out_path.write_text(html_doc, encoding="utf-8")

    return {
        "catalog_1845_loaded": len(catalog_rows),
        "candidate_groups": created,
        "high_confidence_tune": high_cnt,
        "zheng_matched": zheng_matched,
        "report_path": str(out_path),
    }


if __name__ == "__main__":
    print(build_candidates())

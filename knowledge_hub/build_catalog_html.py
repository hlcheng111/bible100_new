# -*- coding: utf-8 -*-
r"""
Generates a standalone, interactive HTML Master Catalog (《全倉分類編目總表》)
covering F:\ (98 folders), C:\00 小紅書 (2024), C:\100 無愧工人, and C:\诗歌本,
organized by LCC + True Dewey Decimal + Zheng Code without moving any original files.
"""

from __future__ import annotations
import html
import json
from datetime import datetime
from pathlib import Path

from db import BASE_DIR, load_roots
from taxonomy import LCC_CLASSES, classify_path

SKIP_DIRS = {"$recycle.bin", "system volume information", ".git", "__pycache__"}

TARGETS = [
    ("F_ARCHIVE", r"F:\ (5TB 主倉)"),
    ("C_WORKERS", r"C:\100 無愧工人"),
    ("C_XHS", r"C:\00 小紅書 (2024)"),
    ("F_XHS", r"F:\00 小紅書 (2024)"),
    ("C_HYMNBOOK", r"C:\诗歌本"),
]


def collect_folders() -> list[dict]:
    roots = load_roots()
    entries = []
    for sid, label in TARGETS:
        info = roots.get(sid)
        if not info:
            continue
        root_p = Path(info["path"])
        if not root_p.exists():
            continue

        try:
            children = sorted(
                [p for p in root_p.iterdir() if p.is_dir() and p.name.lower() not in SKIP_DIRS],
                key=lambda x: x.name.lower(),
            )
        except OSError:
            continue

        for child in children:
            cls = classify_path(child.name, "", storage_id=sid)
            try:
                sub_items = list(child.iterdir())
                sub_dirs = sum(1 for x in sub_items if x.is_dir())
                sub_files = sum(1 for x in sub_items if x.is_file())
            except OSError:
                sub_dirs, sub_files = 0, 0

            entries.append({
                "storage_id": sid,
                "storage_label": label,
                "folder_name": child.name,
                "full_path": str(child),
                "lcc_class": cls.lcc_class,
                "lcc_label": cls.lcc_label,
                "dewey_sub": cls.dewey_sub,
                "zheng_code": cls.zheng_code,
                "subject_path": cls.subject_path,
                "sub_dirs": sub_dirs,
                "sub_files": sub_files,
            })
    return entries


def build_html(entries: list[dict]) -> str:
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    lcc_counts: dict[str, int] = {}
    storage_counts: dict[str, int] = {}
    for e in entries:
        lcc_counts[e["lcc_class"]] = lcc_counts.get(e["lcc_class"], 0) + 1
        storage_counts[e["storage_id"]] = storage_counts.get(e["storage_id"], 0) + 1

    data_json = json.dumps(entries, ensure_ascii=False)
    lcc_json = json.dumps(LCC_CLASSES, ensure_ascii=False)

    lcc_badges = "".join(
        f'<button class="chip" data-lcc="{html.escape(k)}">{html.escape(k)} · {html.escape(LCC_CLASSES.get(k, k))} ({v})</button>'
        for k, v in sorted(lcc_counts.items())
    )

    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>全倉分類編目總表 · LCC＋杜威十進制＋鄭氏碼</title>
  <style>
    :root {{
      --bg: #f6f7f9; --card: #ffffff; --ink: #1e293b; --muted: #64748b;
      --accent: #1d4ed8; --accent-soft: #eff6ff; --border: #e2e8f0;
    }}
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; font-family: "Microsoft JhengHei", "PingFang TC", system-ui, sans-serif; background: var(--bg); color: var(--ink); }}
    header {{ background: linear-gradient(135deg, #0f172a, #1e3a8a); color: #fff; padding: 24px 28px; }}
    header h1 {{ margin: 0 0 6px; font-size: 1.5rem; }}
    header p {{ margin: 0; opacity: 0.85; font-size: 0.92rem; }}
    .wrap {{ max-width: 1320px; margin: 20px auto; padding: 0 18px 40px; }}
    .toolbar {{ background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 16px; margin-bottom: 16px; display: flex; flex-direction: column; gap: 12px; }}
    .search-row {{ display: flex; gap: 10px; flex-wrap: wrap; align-items: center; }}
    .search-row input, .search-row select {{
      padding: 9px 12px; border: 1px solid var(--border); border-radius: 8px; font-size: 0.95rem;
    }}
    .search-row input {{ flex: 1; min-width: 240px; }}
    .chips {{ display: flex; flex-wrap: wrap; gap: 6px; }}
    .chip {{ border: 1px solid var(--border); background: #f8fafc; color: var(--ink); padding: 5px 10px; border-radius: 999px; font-size: 0.82rem; cursor: pointer; }}
    .chip.active {{ background: var(--accent); color: #fff; border-color: var(--accent); }}
    .stats {{ font-size: 0.88rem; color: var(--muted); margin-bottom: 10px; }}
    table {{ width: 100%; border-collapse: collapse; background: var(--card); border-radius: 12px; overflow: hidden; border: 1px solid var(--border); }}
    th, td {{ padding: 10px 12px; text-align: left; border-bottom: 1px solid var(--border); font-size: 0.9rem; vertical-align: top; }}
    th {{ background: #f1f5f9; font-weight: 600; position: sticky; top: 0; }}
    tr:hover {{ background: #f8fafc; }}
    .badge {{ display: inline-block; padding: 2px 8px; border-radius: 6px; font-size: 0.78rem; font-weight: 600; background: var(--accent-soft); color: var(--accent); margin-right: 4px; }}
    .badge.dewey {{ background: #ecfdf5; color: #047857; }}
    .badge.zheng {{ background: #fef3c7; color: #b45309; }}
    .path {{ font-family: Consolas, monospace; font-size: 0.8rem; color: var(--muted); word-break: break-all; }}
    .btn-copy {{ border: 1px solid var(--border); background: #fff; border-radius: 6px; padding: 4px 8px; font-size: 0.78rem; cursor: pointer; }}
    .btn-copy:hover {{ background: var(--accent-soft); border-color: var(--accent); }}
  </style>
</head>
<body>
  <header>
    <h1>全倉分類編目總表（LCC ＋ 杜威十進制 ＋ 鄭氏碼）</h1>
    <p>涵蓋 F:\\ 主倉、C:\\100 無愧工人、小紅書 (2024)、C:\\诗歌本 ｜ 原檔留於原路徑，僅建分類目錄卡 ｜ 更新：{now_str}</p>
  </header>
  <div class="wrap">
    <div class="toolbar">
      <div class="search-row">
        <input id="q" type="search" placeholder="搜尋資料夾名稱、學科分類、LCC/杜威碼或路徑…">
        <select id="storageFilter">
          <option value="">全部儲存區 ({len(entries)})</option>
          <option value="F_ARCHIVE">F:\\ 主倉 ({storage_counts.get('F_ARCHIVE', 0)})</option>
          <option value="C_WORKERS">C:\\100 無愧工人 ({storage_counts.get('C_WORKERS', 0)})</option>
          <option value="C_XHS">C:\\00 小紅書 (2024) ({storage_counts.get('C_XHS', 0)})</option>
          <option value="F_XHS">F:\\00 小紅書 (2024) ({storage_counts.get('F_XHS', 0)})</option>
          <option value="C_HYMNBOOK">C:\\诗歌本 ({storage_counts.get('C_HYMNBOOK', 0)})</option>
        </select>
        <button class="chip active" id="resetBtn">顯示全部</button>
      </div>
      <div class="chips" id="lccChips">{lcc_badges}</div>
    </div>
    <div class="stats" id="stats"></div>
    <table>
      <thead>
        <tr>
          <th style="width:170px">LCC / 杜威 / 鄭氏</th>
          <th style="width:120px">儲存區</th>
          <th style="width:230px">資料夾名稱</th>
          <th style="width:230px">知識學問分科</th>
          <th style="width:100px">直接內容</th>
          <th>原路徑 / 操作</th>
        </tr>
      </thead>
      <tbody id="tbody"></tbody>
    </table>
  </div>
  <script>
    const DATA = {data_json};
    const LCC = {lcc_json};
    let activeLcc = "";
    const qEl = document.getElementById("q");
    const stEl = document.getElementById("storageFilter");
    const tbody = document.getElementById("tbody");
    const stats = document.getElementById("stats");

    function render() {{
      const q = qEl.value.trim().toLowerCase();
      const st = stEl.value;
      const rows = DATA.filter(d => {{
        if (st && d.storage_id !== st) return false;
        if (activeLcc && d.lcc_class !== activeLcc) return false;
        if (!q) return true;
        return (d.folder_name + " " + d.subject_path + " " + d.lcc_class + " " + d.dewey_sub + " " + d.full_path).toLowerCase().includes(q);
      }});
      stats.textContent = `顯示 ${{rows.length}} / ${{DATA.length}} 個館藏資料夾`;
      tbody.innerHTML = rows.map(d => `
        <tr>
          <td>
            <span class="badge">${{esc(d.lcc_class)}}</span>
            <span class="badge dewey">${{esc(d.dewey_sub)}}</span>
            ${{d.zheng_code ? `<span class="badge zheng">${{esc(d.zheng_code)}}</span>` : ""}}
          </td>
          <td>${{esc(d.storage_id)}}</td>
          <td><strong>${{esc(d.folder_name)}}</strong></td>
          <td>${{esc(d.subject_path)}}</td>
          <td>${{d.sub_dirs}} 夾 / ${{d.sub_files}} 檔</td>
          <td>
            <div class="path">${{esc(d.full_path)}}</div>
            <button class="btn-copy" onclick="copyText('${{escAttr(d.full_path)}}')">複製路徑</button>
          </td>
        </tr>
      `).join("");
    }}
    function esc(s) {{ return String(s).replace(/[&<>"]/g, c => ({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}}[c])); }}
    function escAttr(s) {{ return String(s).replace(/\\\\/g, "\\\\\\\\").replace(/'/g, "\\\\'"); }}
    function copyText(t) {{ navigator.clipboard?.writeText(t); }}

    document.querySelectorAll("#lccChips .chip").forEach(btn => {{
      btn.addEventListener("click", () => {{
        activeLcc = activeLcc === btn.dataset.lcc ? "" : btn.dataset.lcc;
        document.querySelectorAll("#lccChips .chip").forEach(b => b.classList.toggle("active", b.dataset.lcc === activeLcc));
        render();
      }});
    }});
    document.getElementById("resetBtn").addEventListener("click", () => {{
      activeLcc = ""; qEl.value = ""; stEl.value = "";
      document.querySelectorAll("#lccChips .chip").forEach(b => b.classList.remove("active"));
      render();
    }});
    qEl.addEventListener("input", render);
    stEl.addEventListener("change", render);
    render();
  </script>
</body>
</html>
"""


def main():
    entries = collect_folders()
    out_path = BASE_DIR / "catalog_master.html"
    out_path.write_text(build_html(entries), encoding="utf-8")
    print(f"Generated {out_path} with {len(entries)} folder catalog cards.")


if __name__ == "__main__":
    main()

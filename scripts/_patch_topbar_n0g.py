# -*- coding: utf-8 -*-
"""N0g: allow top1/2 wrap; drop 教材/樂以載道 hints; fix 教會事工 clip; bump c7."""
from __future__ import annotations

from pathlib import Path

root = Path(__file__).resolve().parent.parent
p = root / "index.html"
t = p.read_text(encoding="utf-8")
assert "20261208c6" in t or "20261208c7" in t
t = t.replace("20261208c6", "20261208c7")

# --- Allow wrap when too long (user request) ---
t = t.replace(
    ".row1 { min-height: 40px; display: flex; align-items: center; padding: 3px 8px; gap: 4px; flex-wrap: nowrap; overflow: hidden; }",
    ".row1 { min-height: 40px; display: flex; align-items: center; padding: 3px 8px; gap: 4px; flex-wrap: wrap; overflow: visible; }",
)

# mode-btn: don't clip Chinese (教會事工)
t = t.replace(
    """    .mode-btn {
      display: inline-flex; flex-direction: column; align-items: flex-start; justify-content: center;
      padding: 3px 8px 2px; height: 32px; min-width: 72px; max-width: 108px;
      border: 1px solid rgba(255,255,255,0.35); border-radius: 6px; cursor: pointer;
      background: rgba(255,255,255,0.16); color: #fff; text-align: left;
      line-height: 1.1; text-decoration: none; box-sizing: border-box; overflow: hidden; flex: 0 0 auto;
    }""",
    """    .mode-btn {
      display: inline-flex; flex-direction: column; align-items: flex-start; justify-content: center;
      padding: 3px 8px 2px; height: 32px; min-width: 64px; max-width: none;
      border: 1px solid rgba(255,255,255,0.35); border-radius: 6px; cursor: pointer;
      background: rgba(255,255,255,0.16); color: #fff; text-align: left;
      line-height: 1.1; text-decoration: none; box-sizing: border-box; overflow: visible; flex: 0 0 auto;
    }""",
)

t = t.replace(
    """    .mode-btn .t-zh {
      font-size: 10px; font-weight: bold; max-width: 100%;
      white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
    }""",
    """    .mode-btn .t-zh {
      font-size: 10px; font-weight: bold; max-width: none;
      white-space: nowrap; overflow: visible;
    }""",
)

# mode host: allow wrap instead of only horizontal scroll
t = t.replace(
    """    .mode-buttons-host {
      display: inline-flex; flex-wrap: nowrap; align-items: center; gap: 4px;
      flex: 1 1 auto; min-width: 0; overflow-x: auto; overflow-y: hidden;
      -webkit-overflow-scrolling: touch; scrollbar-width: none !important;
    }
    .mode-buttons-host::-webkit-scrollbar { display: none !important; height: 0 !important; }
    .row1-tools {
      display: inline-flex; flex-wrap: nowrap; align-items: center; gap: 4px;
      flex: 0 0 auto; margin-left: auto;
    }""",
    """    .mode-buttons-host {
      display: inline-flex; flex-wrap: wrap; align-items: center; gap: 4px;
      flex: 1 1 auto; min-width: 0; overflow: visible;
    }
    .row1-tools {
      display: inline-flex; flex-wrap: wrap; align-items: center; gap: 4px;
      flex: 0 1 auto; margin-left: auto;
    }""",
)

# Narrow: allow wrap; stop clipping mode labels
t = t.replace(
    """      .row1 { flex-wrap: nowrap !important; overflow: hidden; }
      .sidebar-toggle-btn { flex: 0 0 auto; width: 32px; min-width: 32px; height: 32px; }
      .mode-buttons-host {
        display: flex !important;
        flex-wrap: nowrap !important;
        gap: 3px;
        flex: 1 1 0 !important;
        min-width: 0 !important;
        min-height: 30px;
        overflow-x: auto;
        -webkit-overflow-scrolling: touch;
        scrollbar-width: none !important;
        padding-bottom: 0;
        order: 0 !important;
      }
      .mode-btn {
        flex: 0 0 auto !important;
        min-width: 52px;
        max-width: 84px;
        height: 30px !important;
        padding: 2px 5px;
      }
      .mode-btn .t-en { display: none; }
      .row1-tools {
        flex: 0 0 auto !important;
        margin-left: 2px !important;
        gap: 2px;
        order: 0 !important;
      }""",
    """      .row1 { flex-wrap: wrap !important; overflow: visible; }
      .sidebar-toggle-btn { flex: 0 0 auto; width: 32px; min-width: 32px; height: 32px; }
      .mode-buttons-host {
        display: flex !important;
        flex-wrap: wrap !important;
        gap: 3px;
        flex: 1 1 auto !important;
        min-width: 0 !important;
        min-height: 30px;
        overflow: visible;
        padding-bottom: 0;
        order: 0 !important;
      }
      .mode-btn {
        flex: 0 0 auto !important;
        min-width: 56px;
        max-width: none !important;
        height: 30px !important;
        padding: 2px 6px;
        overflow: visible !important;
      }
      .mode-btn .t-zh { overflow: visible !important; text-overflow: clip !important; }
      .mode-btn .t-en { display: none; }
      .row1-tools {
        flex: 1 1 100% !important; /* 過長時整組工具換下行，避免擠掉模式中文 */
        margin-left: 0 !important;
        gap: 2px;
        order: 0 !important;
        justify-content: flex-end;
      }""",
)

# Desktop mode host wrap OK
t = t.replace(
    """      .mode-buttons-host {
        flex-wrap: nowrap !important;
        overflow-x: auto;
        -webkit-overflow-scrolling: touch;
        max-width: none;
        flex: 1 1 auto !important;
        scrollbar-width: none !important;
      }""",
    """      .mode-buttons-host {
        flex-wrap: wrap !important;
        overflow: visible;
        max-width: none;
        flex: 1 1 auto !important;
      }""",
)

# Top2 sub-actions / lang grid: allow wrap
t = t.replace(
    """    .lang-btn-grid {
      display: flex; flex-direction: row; flex-wrap: nowrap; align-items: center; gap: 4px 6px;
      flex: 1; min-width: 0; overflow-x: auto; -webkit-overflow-scrolling: touch; scrollbar-width: thin;
    }""",
    """    .lang-btn-grid {
      display: flex; flex-direction: row; flex-wrap: wrap; align-items: center; gap: 4px 6px;
      flex: 1; min-width: 0; overflow: visible;
    }""",
)

t = t.replace(
    """    .sub-actions.sub-actions--scroll {
      flex-wrap: nowrap !important;
      overflow-x: auto;
      -webkit-overflow-scrolling: touch;
      scrollbar-width: thin;
      width: 100%;
      max-width: 100%;
      align-items: center;
      gap: 4px;
      padding-bottom: 2px;
    }""",
    """    .sub-actions.sub-actions--scroll {
      flex-wrap: wrap !important;
      overflow: visible;
      width: 100%;
      max-width: 100%;
      align-items: center;
      gap: 4px;
      padding-bottom: 0;
    }""",
)

# Top2 chips: don't clip Chinese
t = t.replace(
    """    .top-nav-secondary .lang-btn,
    .top-nav-secondary .sub-btn {
      display: inline-flex !important;
      flex-direction: column !important;
      align-items: flex-start !important;
      justify-content: center !important;
      background: rgba(255, 255, 255, 0.72) !important;
      color: #3f2e22 !important;
      border: 1px solid rgba(139, 90, 43, 0.28) !important;
      border-radius: 6px !important;
      height: 32px !important;
      min-height: 32px !important;
      max-height: 32px !important;
      min-width: 56px !important;
      max-width: 110px !important;
      padding: 3px 8px 2px !important;
      box-sizing: border-box !important;
      box-shadow: none !important;
      overflow: hidden !important;
      flex: 0 0 auto !important;
    }""",
    """    .top-nav-secondary .lang-btn,
    .top-nav-secondary .sub-btn {
      display: inline-flex !important;
      flex-direction: column !important;
      align-items: flex-start !important;
      justify-content: center !important;
      background: rgba(255, 255, 255, 0.72) !important;
      color: #3f2e22 !important;
      border: 1px solid rgba(139, 90, 43, 0.28) !important;
      border-radius: 6px !important;
      height: 32px !important;
      min-height: 32px !important;
      max-height: 32px !important;
      min-width: 48px !important;
      max-width: none !important;
      padding: 3px 8px 2px !important;
      box-sizing: border-box !important;
      box-shadow: none !important;
      overflow: visible !important;
      flex: 0 0 auto !important;
    }""",
)

t = t.replace(
    """    .top-nav-secondary .lang-btn .t-zh,
    .top-nav-secondary .sub-btn .t-zh {
      color: #1c1917 !important;
      font-size: 10px !important;
      font-weight: bold !important;
      line-height: 1.1 !important;
      max-width: 100% !important;
      white-space: nowrap !important;
      overflow: hidden !important;
      text-overflow: ellipsis !important;
    }""",
    """    .top-nav-secondary .lang-btn .t-zh,
    .top-nav-secondary .sub-btn .t-zh {
      color: #1c1917 !important;
      font-size: 10px !important;
      font-weight: bold !important;
      line-height: 1.1 !important;
      max-width: none !important;
      white-space: nowrap !important;
      overflow: visible !important;
    }""",
)

# --- Remove redundant「教材」hint ---
old_hint = """    var hint = document.createElement('span');
    hint.className = 'lang-track-hint';
    hint.textContent = hubT('hub.lang.track_hint', getUiLocale()) || '教材';
    hint.title = '教材語言（換課文軌道）。上方「介面語」只改頂欄認路，兩者分開。';
    var rows = item.rows || [['cn', 'en', 'ch', 'ad'], ['vi', 'id', 'my', 'kh', 'lo']];
    rows.forEach(function (codes) {
      var row = document.createElement('div');
      row.className = 'lang-btn-row';
      (codes || []).forEach(function (code) {
        row.appendChild(createLangButton(code));
      });
      grid.appendChild(row);
    });
    el.appendChild(hint);
    el.appendChild(grid);"""

new_hint = """    /* N0g：去掉冗餘「教材」小標，語言鈕本身已夠認 */
    var rows = item.rows || [['cn', 'en', 'ch', 'ad'], ['vi', 'id', 'my', 'kh', 'lo']];
    rows.forEach(function (codes) {
      var row = document.createElement('div');
      row.className = 'lang-btn-row';
      (codes || []).forEach(function (code) {
        row.appendChild(createLangButton(code));
      });
      grid.appendChild(row);
    });
    el.appendChild(grid);"""

if old_hint not in t:
    raise SystemExit("lang hint block missing")
t = t.replace(old_hint, new_hint)

# --- Remove hymn「樂以載道」top2 brand ---
t = t.replace(
    """    if (selectedMode === 'hymn') {
      var brand = document.createElement('span');
      brand.className = 'top2-brand';
      brand.textContent = (modeConfig.topbar && modeConfig.topbar.zh) || '樂以載道';
      sub.appendChild(brand);
    }

    navItems.forEach(function (item) {""",
    """    /* N0g：去掉頂2「樂以載道」重複小標（頂1 已有） */
    navItems.forEach(function (item) {""",
)

p.write_text(t, encoding="utf-8", newline="\n")

bv = root / "config" / "build_version.js"
bv.write_text(bv.read_text(encoding="utf-8").replace("20261208c6", "20261208c7"), encoding="utf-8")

# Shorten mode chrome labels slightly where cramped (optional via i18n pack)
pack = root / "js" / "hub_chrome_i18n_pack.js"
pt = pack.read_text(encoding="utf-8")
# Keep full names but ensure church is clear; shorten only the longest if needed
# 教材與培訓 → 教材；聖經難題 Q&A → 難題 Q&A；樂以載道 keep or 詩歌
old_modes = """    'hub.mode.material': row('教材與培訓', 'Materials & Training', 'Giáo trình & đào tạo', 'Materi & pelatihan'),"""
# User said 減去「教材」as redundant top2 hint, NOT rename mode. Keep mode names.
# Only fix pack if church missing Chinese - check
if "'hub.mode.church'" in pt:
    pass

text = p.read_text(encoding="utf-8")
print(
    "OK",
    "20261208c7" in text,
    "去掉冗餘「教材」" in text,
    "去掉頂2「樂以載道」" in text,
    "max-width: none" in text,
    "lang-track-hint" not in text.split("renderLanguageGroupsBar")[1][:800] if "renderLanguageGroupsBar" in text else False,
)

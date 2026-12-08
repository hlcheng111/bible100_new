# -*- coding: utf-8 -*-
"""N0d: top2 = light bar, no boxes, landing-serif text (樂以載道 style); bump c4."""
from __future__ import annotations

from pathlib import Path

root = Path(__file__).resolve().parent.parent
p = root / "index.html"
t = p.read_text(encoding="utf-8")
assert "20261208c3" in t or "20261208c4" in t
t = t.replace("20261208c3", "20261208c4")

# --- Base row2: cream, not blue ---
t = t.replace(
    """    .top-wrap > .row2 {
      display: none;
      background: var(--h2);
      color: #0d2137;
      padding: 3px 8px;
      align-items: center;
      flex-wrap: wrap;
      gap: 4px 8px;
      border-top: 1px solid #cfe3fb;
      line-height: 1.25;
      min-height: 0;
    }""",
    """    .top-wrap > .row2 {
      display: none;
      background: #f5efe4;
      color: #1c1917;
      padding: 4px 10px;
      align-items: center;
      flex-wrap: wrap;
      gap: 2px 4px;
      border-top: 1px solid #e7e5e4;
      line-height: 1.25;
      min-height: 0;
      font-family: "Noto Serif TC", "Microsoft JhengHei", "Noto Sans TC", serif;
    }""",
)

# --- Override block: light + text links (no dark blue, no boxes) ---
old_ov = """    /* CN 頂欄第 2 行樣式調整（藍底白字） */
    .top-nav-secondary {
      background-color: #005b96 !important;
      color: #ffffff !important;
      border-top-color: #004070 !important;
    }
    .top-nav-secondary,
    .top-nav-secondary a {
      color: #ffffff !important;
    }
    .top-nav-secondary a {
      background-color: transparent !important;
    }
    .top-nav-secondary a:hover,
    .top-nav-secondary a:focus {
      background-color: #004070 !important;
      color: #ffffff !important;
      text-decoration: none;
    }
    /* 「語言教材」小標與其它第二列標題改白字 */
    .top-nav-secondary .lbl-material .lbl-zh,
    .top-nav-secondary .lbl-material .lbl-en,
    .top-nav-secondary .lbl-stack .lbl-zh,
    .top-nav-secondary .lbl-stack .lbl-en {
      color: #ffffff !important;
    }
    .top-nav-secondary .lang-track-hint {
      background: rgba(255, 255, 255, 0.18) !important;
      color: #ffffff !important;
    }
    .top-nav-secondary .lang-btn {
      background: rgba(255, 255, 255, 0.16) !important;
      color: #ffffff !important;
      border-color: rgba(255, 255, 255, 0.4) !important;
    }
    .top-nav-secondary .lang-btn .t-zh,
    .top-nav-secondary .lang-btn .t-en {
      color: #ffffff !important;
    }
    .top-nav-secondary .lang-btn:hover {
      background: rgba(255, 255, 255, 0.28) !important;
    }
    .top-nav-secondary .lang-btn.active {
      background: #fff9c4 !important;
      border-color: #ffe082 !important;
    }
    .top-nav-secondary .lang-btn.active .t-zh,
    .top-nav-secondary .lang-btn.active .t-en {
      color: #b71c1c !important;
    }
    .top-nav-secondary .lang-btn.lang-btn-minor {
      background: rgba(255, 255, 255, 0.12) !important;
      border-color: rgba(165, 214, 167, 0.65) !important;
    }
    .top-nav-secondary .lang-btn.lang-btn-minor .t-zh,
    .top-nav-secondary .lang-btn.lang-btn-minor .t-en {
      color: #c8e6c9 !important;
    }
    .top-nav-secondary .sub-btn {
      background: rgba(255, 255, 255, 0.16) !important;
      color: #ffffff !important;
      border-color: rgba(255, 255, 255, 0.4) !important;
    }
    .top-nav-secondary .sub-btn .t-zh,
    .top-nav-secondary .sub-btn .t-en {
      color: #ffffff !important;
    }
    .top-nav-secondary .sub-btn:hover {
      background: rgba(255, 255, 255, 0.28) !important;
      color: #ffffff !important;
    }
    .top-nav-secondary .sub-btn-home {
      background: #43a047 !important;
      border-color: #2e7d32 !important;
    }
    .top-nav-secondary .sub-btn-home .t-zh,
    .top-nav-secondary .sub-btn-home .t-en {
      color: #ffffff !important;
    }
    .top-nav-secondary .sub-btn-home:hover {
      background: #66bb6a !important;
    }"""

new_ov = """    /* N0d 頂2：淺底＋無格＋落地襯線字（對齊樂以載道 landing） */
    .top-nav-secondary {
      background-color: #f5efe4 !important;
      color: #1c1917 !important;
      border-top-color: #e7e5e4 !important;
      font-family: "Noto Serif TC", "Microsoft JhengHei", "Noto Sans TC", serif !important;
    }
    .top-nav-secondary,
    .top-nav-secondary a {
      color: #1c1917 !important;
    }
    .top-nav-secondary a {
      background-color: transparent !important;
    }
    .top-nav-secondary a:hover,
    .top-nav-secondary a:focus {
      background-color: transparent !important;
      color: #8b5a2b !important;
      text-decoration: underline;
    }
    .top-nav-secondary .lbl-material .lbl-zh,
    .top-nav-secondary .lbl-material .lbl-en,
    .top-nav-secondary .lbl-stack .lbl-zh,
    .top-nav-secondary .lbl-stack .lbl-en {
      color: #1c1917 !important;
    }
    .top-nav-secondary .lang-track-hint,
    .top-nav-secondary .top2-brand {
      background: transparent !important;
      color: #1c1917 !important;
      border: none !important;
      height: auto !important;
      padding: 2px 10px 2px 0 !important;
      font-size: 15px !important;
      font-weight: 800 !important;
      font-family: inherit !important;
    }
    .top-nav-secondary .lang-btn,
    .top-nav-secondary .sub-btn {
      background: transparent !important;
      color: #3f2e22 !important;
      border: none !important;
      border-bottom: 2px solid transparent !important;
      border-radius: 0 !important;
      height: auto !important;
      min-height: 0 !important;
      min-width: 0 !important;
      max-width: none !important;
      padding: 4px 10px !important;
      box-shadow: none !important;
    }
    .top-nav-secondary .lang-btn .t-zh,
    .top-nav-secondary .lang-btn .t-en,
    .top-nav-secondary .sub-btn .t-zh,
    .top-nav-secondary .sub-btn .t-en {
      color: inherit !important;
      white-space: nowrap !important;
    }
    .top-nav-secondary .lang-btn .t-zh,
    .top-nav-secondary .sub-btn .t-zh {
      font-size: 14px !important;
      font-weight: 700 !important;
    }
    .top-nav-secondary .lang-btn .t-en,
    .top-nav-secondary .sub-btn .t-en {
      font-size: 10px !important;
      opacity: 0.75 !important;
    }
    .top-nav-secondary .lang-btn:hover,
    .top-nav-secondary .sub-btn:hover {
      background: transparent !important;
      color: #8b5a2b !important;
    }
    .top-nav-secondary .lang-btn.active,
    .top-nav-secondary .sub-btn.is-on,
    .top-nav-secondary .sub-btn.active {
      background: transparent !important;
      color: #8b5a2b !important;
      border-bottom-color: #8b5a2b !important;
    }
    .top-nav-secondary .lang-btn.active .t-zh,
    .top-nav-secondary .lang-btn.active .t-en {
      color: #8b5a2b !important;
    }
    .top-nav-secondary .lang-btn.lang-btn-minor {
      background: transparent !important;
      border: none !important;
      opacity: 0.72;
    }
    .top-nav-secondary .lang-btn.lang-btn-minor .t-zh,
    .top-nav-secondary .lang-btn.lang-btn-minor .t-en {
      color: #57534e !important;
    }
    .top-nav-secondary .sub-btn-home {
      background: transparent !important;
      border: none !important;
      color: #166534 !important;
    }
    .top-nav-secondary .sub-btn-home .t-zh,
    .top-nav-secondary .sub-btn-home .t-en {
      color: #166534 !important;
    }
    .top-nav-secondary .sub-btn-home:hover {
      background: transparent !important;
      color: #14532d !important;
    }"""

if old_ov not in t:
    raise SystemExit("top-nav-secondary override block missing/changed")
t = t.replace(old_ov, new_ov)

# --- phShellBar: same light text-link look (hymn in-content band) ---
old_ph = """    body.mode-ph #phShellBar {
      display: flex; flex: 0 0 auto; flex-wrap: wrap; align-items: center; gap: 8px 12px;
      background: #020617; color: #f3e5ab; padding: 8px 12px; border-bottom: 2px solid #d4af37;
      font-family: "Microsoft JhengHei", "Noto Sans TC", sans-serif;
    }
    body.mode-ph #phShellBar .ph-brand { color: #fff; font-weight: 800; text-decoration: none; font-size: 1.05rem; }
    body.mode-ph #phShellBar .ph-zones { display: flex; flex-wrap: wrap; gap: 6px; }
    body.mode-ph #phShellBar .ph-zones a {
      color: #f3e5ab; text-decoration: none; background: #0c4a6e; border-radius: 8px;
      padding: 4px 8px; font-size: 13px; font-weight: 700;
    }
    body.mode-ph #phShellBar .ph-zones a.on { background: #fbbf24; color: #082f49; }"""

new_ph = """    body.mode-ph #phShellBar {
      display: flex; flex: 0 0 auto; flex-wrap: wrap; align-items: center; gap: 4px 8px;
      background: #f5efe4; color: #1c1917; padding: 6px 12px; border-bottom: 1px solid #e7e5e4;
      font-family: "Noto Serif TC", "Microsoft JhengHei", "Noto Sans TC", serif;
    }
    body.mode-ph #phShellBar .ph-brand {
      color: #1c1917; font-weight: 800; text-decoration: none; font-size: 1.05rem;
      padding: 2px 10px 2px 0; border: none; background: transparent;
    }
    body.mode-ph #phShellBar .ph-zones { display: flex; flex-wrap: wrap; gap: 2px 4px; align-items: center; }
    body.mode-ph #phShellBar .ph-zones a {
      color: #3f2e22; text-decoration: none; background: transparent; border: none;
      border-bottom: 2px solid transparent; border-radius: 0;
      padding: 4px 10px; font-size: 14px; font-weight: 700; font-family: inherit;
    }
    body.mode-ph #phShellBar .ph-zones a:hover { color: #8b5a2b; text-decoration: underline; }
    body.mode-ph #phShellBar .ph-zones a.on {
      background: transparent; color: #8b5a2b; border-bottom-color: #8b5a2b;
    }"""

if old_ph not in t:
    raise SystemExit("phShellBar block missing")
t = t.replace(old_ph, new_ph)

# Prefer modes.json hymn secondaryNav (don't wipe with empty SSOT)
t = t.replace(
    "var compactModes = { study: 1, school: 1, ai: 1, hymn: 1 };",
    "var compactModes = { study: 1, school: 1, ai: 1 }; /* hymn：用 modes.json 頂2，勿空 SSOT 蓋掉 */",
)

# When hymn: hide duplicate phShellBar; contextBar carries the 5 links
t = t.replace(
    "body.mode-ph #phShellBar {\n      display: flex;",
    "body.mode-ph #phShellBar {\n      display: none !important; /* N0d：頂2 改走 contextBar，避免雙列 */\n      display: flex;",
)

# Wait - that leaves both display:none and display:flex. Fix properly.
t = t.replace(
    """    body.mode-ph #phShellBar {
      display: none !important; /* N0d：頂2 改走 contextBar，避免雙列 */
      display: flex; flex: 0 0 auto; flex-wrap: wrap; align-items: center; gap: 4px 8px;
      background: #f5efe4; color: #1c1917; padding: 6px 12px; border-bottom: 1px solid #e7e5e4;
      font-family: "Noto Serif TC", "Microsoft JhengHei", "Noto Sans TC", serif;
    }""",
    """    body.mode-ph #phShellBar {
      /* N0d：頂2 改走 contextBar；保留 DOM 給舊 message，但不再佔一列 */
      display: none !important;
    }
    /* 備用樣式（若日後改回顯示 phShellBar） */
    body.mode-ph #phShellBar.is-visible {
      display: flex !important; flex: 0 0 auto; flex-wrap: wrap; align-items: center; gap: 4px 8px;
      background: #f5efe4; color: #1c1917; padding: 6px 12px; border-bottom: 1px solid #e7e5e4;
      font-family: "Noto Serif TC", "Microsoft JhengHei", "Noto Sans TC", serif;
    }""",
)

# Prepend hymn brand into contextBar
old_render = """    el.className = 'row2 top-nav-secondary';
    el.setAttribute('data-top2', 'B');
    var sub = document.createElement('div');
    sub.className = 'sub-actions sub-actions--scroll';
    el.appendChild(sub);

    if (selectedMode === 'church') {
      renderChurchContextBar(sub, navItems);
      return;
    }

    navItems.forEach(function (item) {"""

new_render = """    el.className = 'row2 top-nav-secondary';
    el.setAttribute('data-top2', 'B');
    var sub = document.createElement('div');
    sub.className = 'sub-actions sub-actions--scroll';
    el.appendChild(sub);

    if (selectedMode === 'church') {
      renderChurchContextBar(sub, navItems);
      return;
    }

    if (selectedMode === 'hymn') {
      var brand = document.createElement('span');
      brand.className = 'top2-brand';
      brand.textContent = (modeConfig.topbar && modeConfig.topbar.zh) || '樂以載道';
      sub.appendChild(brand);
    }

    navItems.forEach(function (item) {"""

if old_render not in t:
    raise SystemExit("renderContextBar insert point missing")
t = t.replace(old_render, new_render)

# base lang-track-hint / sub-btn defaults align (transparent)
t = t.replace(
    """    .lang-track-hint {
      display: inline-flex; align-items: center; justify-content: center;
      height: 32px; padding: 0 10px; margin: 0 4px 0 0;
      border-radius: 6px; background: rgba(255,255,255,0.22);
      font-size: 10px; font-weight: bold; color: #fff;
      white-space: nowrap; line-height: 1; flex: 0 0 auto;
      cursor: help;
    }""",
    """    .lang-track-hint {
      display: inline-flex; align-items: center; justify-content: center;
      height: auto; padding: 2px 10px 2px 0; margin: 0 4px 0 0;
      border-radius: 0; background: transparent;
      font-size: 15px; font-weight: 800; color: #1c1917;
      white-space: nowrap; line-height: 1.2; flex: 0 0 auto;
      cursor: help; font-family: "Noto Serif TC", "Microsoft JhengHei", serif;
    }""",
)

p.write_text(t, encoding="utf-8", newline="\n")

bv = root / "config" / "build_version.js"
bv.write_text(bv.read_text(encoding="utf-8").replace("20261208c3", "20261208c4"), encoding="utf-8")

text = p.read_text(encoding="utf-8")
print(
    "OK",
    "20261208c4" in text,
    "#f5efe4" in text,
    "Noto Serif TC" in text,
    "display: none !important;" in text and "phShellBar" in text,
    "compactModes = { study: 1, school: 1, ai: 1 }" in text,
)

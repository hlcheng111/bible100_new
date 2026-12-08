# -*- coding: utf-8 -*-
"""N0e: top2 = top1-scale chips (10/7), cream bar, serif OK; fix useShort; bump c5."""
from __future__ import annotations

from pathlib import Path

root = Path(__file__).resolve().parent.parent
p = root / "index.html"
t = p.read_text(encoding="utf-8")
assert "20261208c4" in t or "20261208c5" in t
t = t.replace("20261208c4", "20261208c5")

# --- Replace N0d oversized text-link override with top1-scale chips ---
old_ov_start = "    /* N0d 頂2：淺底＋無格＋落地襯線字（對齊樂以載道 landing） */"
old_ov_end = "    .top-nav-secondary .sub-btn-home:hover {\n      background: transparent !important;\n      color: #14532d !important;\n    }"
i0 = t.find(old_ov_start)
i1 = t.find(old_ov_end)
if i0 < 0 or i1 < 0:
    raise SystemExit("N0d override block not found")
i1 = i1 + len(old_ov_end)

new_ov = """    /* N0e 頂2：淺底 + 頂1同級小格（主10／英7）+ 可宋體；勿大於頂1、勿動 landing */
    .top-nav-secondary {
      background-color: #f5efe4 !important;
      color: #1c1917 !important;
      border-top-color: #e7e5e4 !important;
      font-family: "Noto Serif TC", "Microsoft JhengHei", "Noto Sans TC", serif !important;
      min-height: 34px;
      align-items: center !important;
    }
    .top-nav-secondary,
    .top-nav-secondary a {
      color: #1c1917 !important;
    }
    .top-nav-secondary a:hover,
    .top-nav-secondary a:focus {
      text-decoration: none;
    }
    .top-nav-secondary .lbl-material .lbl-zh,
    .top-nav-secondary .lbl-material .lbl-en,
    .top-nav-secondary .lbl-stack .lbl-zh,
    .top-nav-secondary .lbl-stack .lbl-en {
      color: #1c1917 !important;
    }
    .top-nav-secondary .lang-track-hint,
    .top-nav-secondary .top2-brand {
      display: inline-flex !important;
      align-items: center !important;
      background: transparent !important;
      color: #1c1917 !important;
      border: none !important;
      height: 32px !important;
      padding: 0 8px 0 0 !important;
      margin: 0 2px 0 0 !important;
      font-size: 10px !important;
      font-weight: 800 !important;
      font-family: inherit !important;
      line-height: 1.1 !important;
      border-radius: 0 !important;
    }
    .top-nav-secondary .lang-btn,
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
    }
    .top-nav-secondary .lang-btn .t-zh,
    .top-nav-secondary .sub-btn .t-zh {
      color: #1c1917 !important;
      font-size: 10px !important;
      font-weight: bold !important;
      line-height: 1.1 !important;
      max-width: 100% !important;
      white-space: nowrap !important;
      overflow: hidden !important;
      text-overflow: ellipsis !important;
    }
    .top-nav-secondary .lang-btn .t-en,
    .top-nav-secondary .sub-btn .t-en {
      display: block !important;
      color: #78716c !important;
      font-size: 7px !important;
      font-weight: normal !important;
      opacity: 0.95 !important;
      line-height: 1.1 !important;
      margin-top: 1px !important;
      max-width: 100% !important;
      white-space: nowrap !important;
      overflow: hidden !important;
      text-overflow: ellipsis !important;
    }
    .top-nav-secondary .lang-btn:hover,
    .top-nav-secondary .sub-btn:hover {
      background: #fff7ed !important;
      color: #8b5a2b !important;
      border-color: rgba(139, 90, 43, 0.45) !important;
    }
    .top-nav-secondary .lang-btn.active,
    .top-nav-secondary .sub-btn.is-on,
    .top-nav-secondary .sub-btn.active {
      background: #fff9c4 !important;
      color: #b71c1c !important;
      border-color: #ffe082 !important;
    }
    .top-nav-secondary .lang-btn.active .t-zh,
    .top-nav-secondary .lang-btn.active .t-en,
    .top-nav-secondary .sub-btn.active .t-zh,
    .top-nav-secondary .sub-btn.active .t-en,
    .top-nav-secondary .sub-btn.is-on .t-zh,
    .top-nav-secondary .sub-btn.is-on .t-en {
      color: #b71c1c !important;
    }
    .top-nav-secondary .lang-btn.lang-btn-minor {
      background: rgba(255, 255, 255, 0.55) !important;
      border-color: rgba(120, 113, 108, 0.28) !important;
    }
    .top-nav-secondary .lang-btn.lang-btn-minor .t-zh,
    .top-nav-secondary .lang-btn.lang-btn-minor .t-en {
      color: #57534e !important;
    }
    .top-nav-secondary .sub-btn-home {
      background: #ecfdf5 !important;
      border-color: #86efac !important;
      color: #166534 !important;
    }
    .top-nav-secondary .sub-btn-home .t-zh,
    .top-nav-secondary .sub-btn-home .t-en {
      color: #166534 !important;
    }
    .top-nav-secondary .sub-btn-home:hover {
      background: #d1fae5 !important;
      color: #14532d !important;
    }"""

t = t[:i0] + new_ov + t[i1:]

# Base lang-track-hint back to chip-height (not 15px)
t = t.replace(
    """    .lang-track-hint {
      display: inline-flex; align-items: center; justify-content: center;
      height: auto; padding: 2px 10px 2px 0; margin: 0 4px 0 0;
      border-radius: 0; background: transparent;
      font-size: 15px; font-weight: 800; color: #1c1917;
      white-space: nowrap; line-height: 1.2; flex: 0 0 auto;
      cursor: help; font-family: "Noto Serif TC", "Microsoft JhengHei", serif;
    }""",
    """    .lang-track-hint {
      display: inline-flex; align-items: center; justify-content: center;
      height: 32px; padding: 0 8px 0 0; margin: 0 4px 0 0;
      border-radius: 0; background: transparent;
      font-size: 10px; font-weight: 800; color: #1c1917;
      white-space: nowrap; line-height: 1.1; flex: 0 0 auto;
      cursor: help; font-family: "Noto Serif TC", "Microsoft JhengHei", serif;
    }""",
)

# Base lang-btn / sub-btn: cream-friendly chip (not glass-on-blue)
t = t.replace(
    """    .lang-btn {
      display: inline-flex; flex-direction: column; align-items: flex-start; justify-content: center;
      padding: 4px 8px 3px; border-radius: 6px; border: 1px solid rgba(255,255,255,0.4);
      background: rgba(255,255,255,0.16); color: #fff; cursor: pointer; text-decoration: none;
      height: 32px; min-width: 64px; max-width: 110px; line-height: 1.1; font-family: inherit;
      box-sizing: border-box; overflow: hidden; flex: 0 0 auto;
    }""",
    """    .lang-btn {
      display: inline-flex; flex-direction: column; align-items: flex-start; justify-content: center;
      padding: 3px 8px 2px; border-radius: 6px; border: 1px solid rgba(139,90,43,0.28);
      background: rgba(255,255,255,0.72); color: #3f2e22; cursor: pointer; text-decoration: none;
      height: 32px; min-width: 56px; max-width: 110px; line-height: 1.1; font-family: inherit;
      box-sizing: border-box; overflow: hidden; flex: 0 0 auto;
    }""",
)

t = t.replace(
    """    .lang-btn:hover { background: rgba(255,255,255,0.28); }
    .lang-btn.active { background: #fff9c4; color: #b71c1c; border-color: #ffe082; }""",
    """    .lang-btn:hover { background: #fff7ed; }
    .lang-btn.active { background: #fff9c4; color: #b71c1c; border-color: #ffe082; }""",
)

t = t.replace(
    """    .sub-btn {
      display: inline-flex; flex-direction: column; align-items: flex-start; justify-content: center;
      padding: 4px 8px 3px; border-radius: 6px; border: 1px solid rgba(255,255,255,0.4);
      background: rgba(255,255,255,0.16); color: #fff; cursor: pointer; font: inherit; line-height: 1.1;
      height: 32px; min-width: 64px; max-width: 118px;
      overflow: hidden; white-space: nowrap; text-decoration: none; box-sizing: border-box; flex: 0 0 auto;
    }""",
    """    .sub-btn {
      display: inline-flex; flex-direction: column; align-items: flex-start; justify-content: center;
      padding: 3px 8px 2px; border-radius: 6px; border: 1px solid rgba(139,90,43,0.28);
      background: rgba(255,255,255,0.72); color: #3f2e22; cursor: pointer; font: inherit; line-height: 1.1;
      height: 32px; min-width: 56px; max-width: 110px;
      overflow: hidden; white-space: nowrap; text-decoration: none; box-sizing: border-box; flex: 0 0 auto;
    }""",
)

# Fix useShort: prefer labelShort when requested (church A–H fits one row)
old_zh = """    var zhText = (opts.useShort && item.labelShort && !item.labelZh) ? item.labelShort : labels.zh;"""
new_zh = """    var zhText = (opts.useShort && item.labelShort) ? item.labelShort : labels.zh;"""
if old_zh not in t:
    raise SystemExit("useShort zhText line missing")
t = t.replace(old_zh, new_zh)

# Hymn: full labels 找聖詩… (not short 找); keep compact en under
t = t.replace(
    """    if (selectedMode === 'hymn') {
      var brand = document.createElement('span');
      brand.className = 'top2-brand';
      brand.textContent = (modeConfig.topbar && modeConfig.topbar.zh) || '樂以載道';
      sub.appendChild(brand);
    }

    navItems.forEach(function (item) {
      if (!item || item.type) return;
      if (!item.label && !item.labelZh && item.action !== 'home') return;
      var btnOpts = { useShort: true, compact: true, skipPathKey: true };""",
    """    if (selectedMode === 'hymn') {
      var brand = document.createElement('span');
      brand.className = 'top2-brand';
      brand.textContent = (modeConfig.topbar && modeConfig.topbar.zh) || '樂以載道';
      sub.appendChild(brand);
    }

    navItems.forEach(function (item) {
      if (!item || item.type) return;
      if (!item.label && !item.labelZh && item.action !== 'home') return;
      /* hymn 用全名；教會／其他短標靠 useShort */
      var btnOpts = {
        useShort: selectedMode !== 'hymn',
        compact: true,
        skipPathKey: true
      };""",
)

# Church: show en bridge always under short letter (like top1), not only vi/id
t = t.replace(
    """    var showEnBridge = loc === 'vi' || loc === 'id';
    items.forEach(function (item) {
      sub.appendChild(mkSubNavBtn(item, function () {
        if (isChurchGNavItem(item)) {
          openChurchGZone(item.path ? appendChurchId(item.path) : undefined);
          return;
        }
        if (window.Bible100Shell && typeof window.Bible100Shell.loadSecondaryNavItem === 'function') {
          window.Bible100Shell.loadSecondaryNavItem(item, selectedMode);
        }
      }, { zhOnly: !showEnBridge, compact: true, useShort: true, skipPathKey: true }));
    });""",
    """    items.forEach(function (item) {
      sub.appendChild(mkSubNavBtn(item, function () {
        if (isChurchGNavItem(item)) {
          openChurchGZone(item.path ? appendChurchId(item.path) : undefined);
          return;
        }
        if (window.Bible100Shell && typeof window.Bible100Shell.loadSecondaryNavItem === 'function') {
          window.Bible100Shell.loadSecondaryNavItem(item, selectedMode);
        }
      }, { zhOnly: loc === 'en', compact: true, useShort: true, skipPathKey: true }));
    });""",
)

# Narrow: keep top2 English as 2nd line (was display:none →「英譯不見」)
t = t.replace(
    """      #contextBar[data-top2="A"] .lang-btn .t-en,
      #contextBar[data-top2="B"] .sub-btn .t-en { display: none; }""",
    """      /* N0e：頂2 英譯保留為第2行（對齊頂1），勿藏成「不見了」 */
      #contextBar[data-top2="A"] .lang-btn .t-en,
      #contextBar[data-top2="B"] .sub-btn .t-en { display: block !important; }""",
)

# Also fix 767 hide of lang-btn en inside top2
t = t.replace(
    """    @media (max-width: 767px) {
      .lang-btn { min-width: 52px; padding: 2px 5px 2px; height: 28px; }
      .lang-btn .t-en { display: none; }""",
    """    @media (max-width: 767px) {
      .lang-btn { min-width: 52px; padding: 2px 5px 2px; height: 28px; }
      .lang-btn .t-en { display: block; font-size: 7px; }
      #contextBar .lang-btn .t-en { display: block !important; }""",
)

p.write_text(t, encoding="utf-8", newline="\n")

bv = root / "config" / "build_version.js"
bv.write_text(bv.read_text(encoding="utf-8").replace("20261208c4", "20261208c5"), encoding="utf-8")

text = p.read_text(encoding="utf-8")
print(
    "OK",
    "20261208c5" in text,
    "N0e 頂2" in text,
    "font-size: 10px !important" in text,
    "(opts.useShort && item.labelShort) ? item.labelShort" in text,
    "useShort: selectedMode !== 'hymn'" in text,
)

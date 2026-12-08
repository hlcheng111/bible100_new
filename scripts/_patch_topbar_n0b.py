# -*- coding: utf-8 -*-
"""N0b: hide chrome scrollbars; unify top2 chip size/font with mode-btn; bump c2."""
from __future__ import annotations

from pathlib import Path

p = Path(__file__).resolve().parent.parent / "index.html"
t = p.read_text(encoding="utf-8")
assert "20261208c1" in t or "20261208c2" in t

t = t.replace("20261208c1", "20261208c2")

# Hide scrollbars on chrome scrollers (still scrollable)
hide = """
    /* 頂欄橫捲：可滑但隱藏拉杆（避免窄屏多出兩條可見捲軸） */
    .mode-buttons-host,
    .lang-btn-grid,
    .sub-actions.sub-actions--scroll {
      scrollbar-width: none !important;
      -ms-overflow-style: none;
    }
    .mode-buttons-host::-webkit-scrollbar,
    .lang-btn-grid::-webkit-scrollbar,
    .sub-actions.sub-actions--scroll::-webkit-scrollbar {
      display: none !important;
      height: 0 !important;
      width: 0 !important;
    }
"""

if "頂欄橫捲：可滑但隱藏拉杆" not in t:
    anchor = "    #contextBar[data-top2=\"C\"] { display: none !important; }"
    if anchor not in t:
        raise SystemExit("anchor missing")
    t = t.replace(anchor, anchor + "\n" + hide)

# Unify lang-btn + sub-btn to mode-btn chip scale (not fat tiles)
old_lang = """    .lang-btn {
      display: inline-flex; flex-direction: column; align-items: flex-start; justify-content: center;
      padding: 3px 8px 2px; border-radius: 6px; border: 1px solid #90caf9;
      background: #fff; color: #0d47a1; cursor: pointer; text-decoration: none;
      min-width: 76px; line-height: 1.1; font-family: inherit;
    }
    .lang-btn .t-zh { font-size: 10px; font-weight: bold; }
    .lang-btn .t-en { font-size: 7px; font-weight: normal; margin-top: 1px; opacity: 0.95; }"""

new_lang = """    .lang-btn {
      display: inline-flex; flex-direction: column; align-items: flex-start; justify-content: center;
      padding: 4px 8px 3px; border-radius: 6px; border: 1px solid rgba(255,255,255,0.55);
      background: rgba(255,255,255,0.95); color: #0d47a1; cursor: pointer; text-decoration: none;
      height: 32px; min-width: 64px; max-width: 110px; line-height: 1.1; font-family: inherit;
      box-sizing: border-box; overflow: hidden; flex: 0 0 auto;
    }
    .lang-btn .t-zh {
      font-size: 10px; font-weight: bold; max-width: 100%;
      white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
    }
    .lang-btn .t-en {
      font-size: 7px; font-weight: normal; margin-top: 1px; opacity: 0.95; max-width: 100%;
      white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
    }"""
if old_lang not in t:
    raise SystemExit("lang-btn block missing")
t = t.replace(old_lang, new_lang)

# hint chip match mode height
t = t.replace(
    """    .lang-track-hint {
      display: inline-flex; align-items: center; justify-content: center;
      height: 28px; padding: 0 8px; margin: 0 4px 0 0;
      border-radius: 6px; background: rgba(255,255,255,0.18);
      font-size: 10px; font-weight: 800; color: #fff;
      white-space: nowrap; line-height: 1; flex: 0 0 auto;
      cursor: help;
    }""",
    """    .lang-track-hint {
      display: inline-flex; align-items: center; justify-content: center;
      height: 32px; padding: 0 10px; margin: 0 4px 0 0;
      border-radius: 6px; background: rgba(255,255,255,0.22);
      font-size: 10px; font-weight: bold; color: #fff;
      white-space: nowrap; line-height: 1; flex: 0 0 auto;
      cursor: help;
    }""",
)

old_sub = """    .sub-actions--scroll .sub-btn {
      min-width: 56px; max-width: 96px; height: 30px; padding: 3px 7px 2px;
    }
    .sub-btn {
      display: inline-flex; flex-direction: column; align-items: flex-start; justify-content: center;
      padding: 3px 8px 2px; border-radius: 4px; border: 1px solid #90caf9;
      background: #fff; color: #0d47a1; cursor: pointer; font: inherit; line-height: 1.1;
      min-width: 76px; white-space: normal; text-decoration: none; box-sizing: border-box;
    }
    .sub-btn .t-zh { font-size: 10px; font-weight: bold; display: block; }
    .sub-btn .t-en { font-size: 7px; font-weight: normal; display: block; margin-top: 1px; opacity: 0.95; }"""

new_sub = """    .sub-actions--scroll .sub-btn {
      min-width: 64px; max-width: 118px; height: 32px !important; padding: 4px 8px 3px;
    }
    .sub-btn {
      display: inline-flex; flex-direction: column; align-items: flex-start; justify-content: center;
      padding: 4px 8px 3px; border-radius: 6px; border: 1px solid rgba(255,255,255,0.55);
      background: rgba(255,255,255,0.95); color: #0d47a1; cursor: pointer; font: inherit; line-height: 1.1;
      height: 32px; min-width: 64px; max-width: 118px;
      overflow: hidden; white-space: nowrap; text-decoration: none; box-sizing: border-box; flex: 0 0 auto;
    }
    .sub-btn .t-zh {
      font-size: 10px; font-weight: bold; display: block; max-width: 100%;
      overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
    }
    .sub-btn .t-en {
      font-size: 7px; font-weight: normal; display: block; margin-top: 1px; opacity: 0.95; max-width: 100%;
      overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
    }"""
if old_sub not in t:
    raise SystemExit("sub-btn block missing")
t = t.replace(old_sub, new_sub)

# Also hide desktop mode host scrollbar if thin was set
t = t.replace(
    """      .mode-buttons-host {
        flex-wrap: nowrap !important;
        overflow-x: auto;
        -webkit-overflow-scrolling: touch;
        max-width: min(58vw, 780px);
        scrollbar-width: thin;
      }""",
    """      .mode-buttons-host {
        flex-wrap: nowrap !important;
        overflow-x: auto;
        -webkit-overflow-scrolling: touch;
        max-width: min(58vw, 780px);
        scrollbar-width: none !important;
      }""",
)

# narrow: remove thin scrollbars on hosts
t = t.replace(
    """        scrollbar-width: thin;
        padding-bottom: 1px;
      }
      .mode-btn {
        flex: 0 0 auto !important;
        min-width: 58px;""",
    """        scrollbar-width: none !important;
        padding-bottom: 0;
      }
      .mode-btn {
        flex: 0 0 auto !important;
        min-width: 58px;""",
)

p.write_text(t, encoding="utf-8", newline="\n")
print("OK", "20261208c2" in p.read_text(encoding="utf-8"), "拉杆" in p.read_text(encoding="utf-8"))

bv = Path(__file__).resolve().parent.parent / "config" / "build_version.js"
bv.write_text(bv.read_text(encoding="utf-8").replace("20261208c1", "20261208c2"), encoding="utf-8")
print("build_version", "20261208c2" in bv.read_text(encoding="utf-8"))

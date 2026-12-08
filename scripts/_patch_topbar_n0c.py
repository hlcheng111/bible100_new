# -*- coding: utf-8 -*-
"""N0c: top1/top2 chips = glass on blue (like 教材 hint), not fat white tiles; bump c3."""
from __future__ import annotations

from pathlib import Path

root = Path(__file__).resolve().parent.parent
p = root / "index.html"
t = p.read_text(encoding="utf-8")
assert "20261208c2" in t or "20261208c3" in t
t = t.replace("20261208c2", "20261208c3")

# --- Top1 mode-btn: slim + glass; active = amber (not opaque white slab) ---
old_mode = """    .mode-btn {
      display: inline-flex; flex-direction: column; align-items: flex-start; justify-content: center;
      padding: 4px 8px 3px; height: 36px; min-width: 96px; max-width: 118px;
      border: none; border-radius: 6px; cursor: pointer; background: rgba(255,255,255,0.22); color: #fff; text-align: left;
      line-height: 1.1; text-decoration: none; box-sizing: border-box; overflow: hidden; flex: 0 0 auto;
    }
    .mode-btn:hover { background: rgba(255,255,255,0.38); }
    .mode-btn.active { background: #fff; color: var(--h); }
    .mode-btn .t-zh {
      font-size: 10px; font-weight: bold; max-width: 100%;
      white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
    }
    .mode-btn .t-en {
      font-size: 7px; opacity: 0.92; font-weight: normal; max-width: 100%;
      white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
    }
    .mode-btn.active .t-en { color: #1565c0; opacity: 1; }"""

new_mode = """    .mode-btn {
      display: inline-flex; flex-direction: column; align-items: flex-start; justify-content: center;
      padding: 3px 8px 2px; height: 32px; min-width: 72px; max-width: 108px;
      border: 1px solid rgba(255,255,255,0.35); border-radius: 6px; cursor: pointer;
      background: rgba(255,255,255,0.16); color: #fff; text-align: left;
      line-height: 1.1; text-decoration: none; box-sizing: border-box; overflow: hidden; flex: 0 0 auto;
    }
    .mode-btn:hover { background: rgba(255,255,255,0.28); border-color: rgba(255,255,255,0.55); }
    .mode-btn.active {
      background: #fff9c4; color: #b71c1c; border-color: #ffe082;
    }
    .mode-btn .t-zh {
      font-size: 10px; font-weight: bold; max-width: 100%;
      white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
    }
    .mode-btn .t-en {
      font-size: 7px; opacity: 0.92; font-weight: normal; max-width: 100%;
      white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
    }
    .mode-btn.active .t-en { color: #b71c1c; opacity: 1; }"""

if old_mode not in t:
    raise SystemExit("mode-btn block missing")
t = t.replace(old_mode, new_mode)

# Desktop height lock was 36 — align to 32
t = t.replace(
    """      .mode-btn {
        height: 36px !important;
        min-height: 36px;
        max-height: 36px;
      }""",
    """      .mode-btn {
        height: 32px !important;
        min-height: 32px;
        max-height: 32px;
      }""",
)

# --- Top2: glass chips like 教材 hint (white text on blue), not white tiles ---
old_ov_lang = """    .top-nav-secondary .lang-btn {
      background: rgba(255, 255, 255, 0.95) !important;
      color: #005b96 !important;
      border-color: rgba(255, 255, 255, 0.55) !important;
    }
    .top-nav-secondary .lang-btn .t-zh,
    .top-nav-secondary .lang-btn .t-en {
      color: #005b96 !important;
    }
    .top-nav-secondary .lang-btn:hover {
      background: #e3f2fd !important;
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
      background: rgba(200, 230, 201, 0.92) !important;
      border-color: rgba(129, 199, 132, 0.9) !important;
    }
    .top-nav-secondary .lang-btn.lang-btn-minor .t-zh,
    .top-nav-secondary .lang-btn.lang-btn-minor .t-en {
      color: #1b5e20 !important;
    }
    .top-nav-secondary .sub-btn {
      background: rgba(255, 255, 255, 0.95) !important;
      color: #005b96 !important;
      border-color: rgba(255, 255, 255, 0.5) !important;
    }
    .top-nav-secondary .sub-btn .t-zh,
    .top-nav-secondary .sub-btn .t-en {
      color: #005b96 !important;
    }
    .top-nav-secondary .sub-btn:hover {
      background: #e3f2fd !important;
      color: #004070 !important;
    }"""

new_ov_lang = """    .top-nav-secondary .lang-btn {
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
    }"""

if old_ov_lang not in t:
    raise SystemExit("top-nav-secondary lang/sub override missing")
t = t.replace(old_ov_lang, new_ov_lang)

# Base .lang-btn / .sub-btn (non-override) also glass-friendly defaults
t = t.replace(
    """    .lang-btn {
      display: inline-flex; flex-direction: column; align-items: flex-start; justify-content: center;
      padding: 4px 8px 3px; border-radius: 6px; border: 1px solid rgba(255,255,255,0.55);
      background: rgba(255,255,255,0.95); color: #0d47a1; cursor: pointer; text-decoration: none;
      height: 32px; min-width: 64px; max-width: 110px; line-height: 1.1; font-family: inherit;
      box-sizing: border-box; overflow: hidden; flex: 0 0 auto;
    }""",
    """    .lang-btn {
      display: inline-flex; flex-direction: column; align-items: flex-start; justify-content: center;
      padding: 4px 8px 3px; border-radius: 6px; border: 1px solid rgba(255,255,255,0.4);
      background: rgba(255,255,255,0.16); color: #fff; cursor: pointer; text-decoration: none;
      height: 32px; min-width: 64px; max-width: 110px; line-height: 1.1; font-family: inherit;
      box-sizing: border-box; overflow: hidden; flex: 0 0 auto;
    }""",
)

t = t.replace(
    """    .lang-btn:hover { background: #e3f2fd; }
    .lang-btn.active { background: #fff9c4; color: #b71c1c; border-color: #f9a825; }""",
    """    .lang-btn:hover { background: rgba(255,255,255,0.28); }
    .lang-btn.active { background: #fff9c4; color: #b71c1c; border-color: #ffe082; }""",
)

t = t.replace(
    """    .sub-btn {
      display: inline-flex; flex-direction: column; align-items: flex-start; justify-content: center;
      padding: 4px 8px 3px; border-radius: 6px; border: 1px solid rgba(255,255,255,0.55);
      background: rgba(255,255,255,0.95); color: #0d47a1; cursor: pointer; font: inherit; line-height: 1.1;
      height: 32px; min-width: 64px; max-width: 118px;
      overflow: hidden; white-space: nowrap; text-decoration: none; box-sizing: border-box; flex: 0 0 auto;
    }""",
    """    .sub-btn {
      display: inline-flex; flex-direction: column; align-items: flex-start; justify-content: center;
      padding: 4px 8px 3px; border-radius: 6px; border: 1px solid rgba(255,255,255,0.4);
      background: rgba(255,255,255,0.16); color: #fff; cursor: pointer; font: inherit; line-height: 1.1;
      height: 32px; min-width: 64px; max-width: 118px;
      overflow: hidden; white-space: nowrap; text-decoration: none; box-sizing: border-box; flex: 0 0 auto;
    }""",
)

# row1 slightly tighter
t = t.replace(
    ".row1 { min-height: 48px; display: flex; align-items: center; padding: 4px 8px; gap: 6px; flex-wrap: wrap; }",
    ".row1 { min-height: 40px; display: flex; align-items: center; padding: 3px 8px; gap: 5px; flex-wrap: wrap; }",
)

p.write_text(t, encoding="utf-8", newline="\n")

bv = root / "config" / "build_version.js"
bv.write_text(bv.read_text(encoding="utf-8").replace("20261208c2", "20261208c3"), encoding="utf-8")

# smoke checks
text = p.read_text(encoding="utf-8")
checks = [
    "20261208c3" in text,
    ".mode-btn.active {\n      background: #fff9c4;" in text or "background: #fff9c4; color: #b71c1c; border-color: #ffe082;" in text,
    "rgba(255, 255, 255, 0.16) !important" in text,
    "rgba(255,255,255,0.95)" not in text or text.count("rgba(255,255,255,0.95)") == 0,
]
print("OK", checks, "c3", "20261208c3" in bv.read_text(encoding="utf-8"))

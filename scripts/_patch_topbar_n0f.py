# -*- coding: utf-8 -*-
"""N0f: two chrome bands only; tools stay on top1 row; kill double vertical scroll; bump c6."""
from __future__ import annotations

from pathlib import Path

root = Path(__file__).resolve().parent.parent
p = root / "index.html"
t = p.read_text(encoding="utf-8")
assert "20261208c5" in t or "20261208c6" in t
t = t.replace("20261208c5", "20261208c6")

# --- Shell: only contentFrame scrolls vertically ---
old_body = """    body { margin: 0; padding: 0; font-family: "Microsoft YaHei", "Segoe UI", sans-serif; background: #f6f7fb; font-size: 12px; }"""
new_body = """    html, body {
      margin: 0; padding: 0; height: 100%; overflow: hidden;
      font-family: "Microsoft YaHei", "Segoe UI", sans-serif; background: #f6f7fb; font-size: 12px;
    }"""
if old_body not in t:
    raise SystemExit("body rule missing")
t = t.replace(old_body, new_body)

# row1: never wrap into a second visual band
t = t.replace(
    ".row1 { min-height: 40px; display: flex; align-items: center; padding: 3px 8px; gap: 5px; flex-wrap: wrap; }",
    ".row1 { min-height: 40px; display: flex; align-items: center; padding: 3px 8px; gap: 4px; flex-wrap: nowrap; overflow: hidden; }",
)

# mode host: grow + horizontal scroll; tools stay right on same row
t = t.replace(
    """    .mode-buttons-host {
      display: inline-flex; flex-wrap: wrap; align-items: center; gap: 4px; min-width: 0;
    }""",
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
)

# main: lock height, no page scroll
t = t.replace(
    "    .main { margin-top: var(--top-offset); }",
    """    .main {
      margin-top: var(--top-offset);
      height: calc(100vh - var(--top-offset));
      height: calc(100dvh - var(--top-offset));
      overflow: hidden;
      max-width: 100%;
    }
    table.layout td.left,
    table.layout td.right {
      overflow: hidden;
      vertical-align: top;
    }
    #sidebarFrame, #contentFrame {
      display: block;
      width: 100%;
      height: 100%;
      border: 0;
      overflow: auto;
    }""",
)

# --- Narrow: remove ::after forced second band; keep tools on same row ---
old_narrow = """      .brand { max-width: 88px; font-size: 11px; flex: 0 0 auto; order: 1; }
      /*
       * 窄屏頂1 兩帶（減行）：① 品牌＋☰＋模式 ② 工具／搜尋／介面語／首頁
       */
      .sidebar-toggle-btn { flex: 0 0 auto; order: 2; width: 34px; min-width: 34px; height: 34px; }
      .mode-buttons-host {
        display: flex !important;
        flex-wrap: nowrap !important;
        gap: 3px;
        flex: 1 1 0;
        min-width: 0;
        order: 3;
        min-height: 32px;
        overflow-x: auto;
        -webkit-overflow-scrolling: touch;
        scrollbar-width: none !important;
        padding-bottom: 0;
      }
      .mode-btn {
        flex: 0 0 auto !important;
        min-width: 58px;
        max-width: 88px;
        height: 30px !important;
        padding: 2px 5px;
      }
      .mode-btn .t-en { display: none; }
      .row1::after {
        content: "";
        flex: 0 0 100%;
        order: 9;
        height: 0;
        pointer-events: none;
      }
      .top-tools-btn,
      .hub-top-search,
      .hub-lang-pills,
      .top-multilang-btn,
      .top-home-btn {
        order: 10;
        flex: 0 0 auto;
      }
      .top-tools-btn { min-width: 0; padding: 3px 5px; height: 28px; }
      .top-tools-btn .t-en { display: none; }
      .top-tools-btn .t-zh { font-size: 9px; }
      .sync-observer-btn { display: none !important; }
      .hub-top-search-input { width: 68px; max-width: 26vw; padding: 3px 5px 3px 20px; font-size: 10px; }
      .hub-lang-pills { margin-left: 0; padding: 0 2px; border-left: none; }
      .hub-lang-pills .lang-lbl { display: none; }
      .hub-lang-pills .b100-lang-btn { min-width: 22px; padding: 2px 5px; font-size: 9px; }
      .top-home-btn { padding: 3px 7px; font-size: 10px; }
      .top-multilang-btn { width: 28px; height: 28px; font-size: 13px; }"""

new_narrow = """      .brand { max-width: 72px; font-size: 11px; flex: 0 0 auto; }
      /*
       * N0f：窄屏仍只一條頂1（模式橫滑＋右側工具），禁止 ::after 折成第二藍帶
       */
      .row1 { flex-wrap: nowrap !important; overflow: hidden; }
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
      }
      .top-tools-btn { min-width: 0; padding: 3px 5px; height: 28px; }
      .top-tools-btn .t-en { display: none; }
      .top-tools-btn .t-zh { font-size: 9px; }
      .sync-observer-btn { display: none !important; }
      .hub-top-search-input { width: 56px; max-width: 18vw; padding: 3px 5px 3px 20px; font-size: 10px; }
      .hub-lang-pills { margin-left: 0; padding: 0 2px; border-left: none; }
      .hub-lang-pills .lang-lbl { display: none; }
      .hub-lang-pills .b100-lang-btn { min-width: 22px; padding: 2px 5px; font-size: 9px; }
      .top-home-btn { padding: 3px 7px; font-size: 10px; }
      .top-multilang-btn { width: 28px; height: 28px; font-size: 13px; }"""

if old_narrow not in t:
    raise SystemExit("narrow row1 block missing")
t = t.replace(old_narrow, new_narrow)

# Desktop mode host: don't cap so hard that tools wrap; keep nowrap
t = t.replace(
    """      .mode-buttons-host {
        flex-wrap: nowrap !important;
        overflow-x: auto;
        -webkit-overflow-scrolling: touch;
        max-width: min(58vw, 780px);
        scrollbar-width: none !important;
      }""",
    """      .mode-buttons-host {
        flex-wrap: nowrap !important;
        overflow-x: auto;
        -webkit-overflow-scrolling: touch;
        max-width: none;
        flex: 1 1 auto !important;
        scrollbar-width: none !important;
      }""",
)

# Wrap tools in HTML with row1-tools div
old_html = """      <div id="modeButtonsHost" class="mode-buttons-host" role="group" aria-label="模式導航"></div>
      <button type="button" class="top-tools-btn" id="btnCrmAutomationTop" title="教會行政 · 口述預填：文字解析後只預填表單，不自動儲存">
        <span class="t-zh" data-i18n="hub.crm_auto">口述預填</span>
        <span class="t-en">Prefill</span>
      </button>
      <button type="button" class="top-tools-btn" id="btnToolsOverviewTop" title="工具總覽：全站模块功能页地图（两层）">
        <span class="t-zh" data-i18n="hub.tools">工具總覽</span>
        <span class="t-en">Tools</span>
      </button>
      <div class="hub-top-search" id="hubTopSearchWrap" role="search">
        <span class="hub-top-search-icon" aria-hidden="true">🔍</span>
        <input type="search" class="hub-top-search-input" id="hubTopSearchInput"
          placeholder="搜入口／課名…" data-i18n-placeholder="hub.search_ph" autocomplete="off"
          title="目錄級：入口＋課名（下拉內顯示）。Enter 留在下拉；無命中則開經文全文。">
        <div class="hub-top-search-results b100-search-results" id="hubTopSearchResults"></div>
      </div>
      <div class="hub-lang-pills" role="group" aria-label="介面語（頂欄按鈕）· 與教材語言分開">
        <span class="lang-lbl" data-i18n="hub.lang" title="只改頂欄／認路文案，不自動換課文">介面語</span>
        <button type="button" class="b100-lang-btn" data-locale="zh-Hant" title="介面：繁體中文">中</button>
        <button type="button" class="b100-lang-btn" data-locale="en" title="介面：English">EN</button>
        <button type="button" class="b100-lang-btn" data-locale="vi" title="介面：Tiếng Việt（可連動教材軌道）">VI</button>
        <button type="button" class="b100-lang-btn" data-locale="id" title="介面：Indonesia（可連動教材軌道）">ID</button>
      </div>
      <button type="button" class="top-multilang-btn" id="btnMultilangReaderTop" title="多语查经 · Multilingual Bible" aria-label="多语查经">🌐</button>
      <a class="top-home-btn" id="btnSiteHomeTop" href="languages/_landing/home.html" title="languages/_landing/home.html" data-i18n="hub.sec.home">首頁</a>
      <button type="button" class="sync-observer-btn" id="btnSyncObserver" title="進階：雲端／本機資料同步與待送佇列（需後端設定；一般瀏覽可忽略）">
        <span data-i18n="hub.sync">⚡ 同步紀錄</span>
      </button>"""

new_html = """      <div id="modeButtonsHost" class="mode-buttons-host" role="group" aria-label="模式導航"></div>
      <div class="row1-tools" id="row1Tools">
      <button type="button" class="top-tools-btn" id="btnCrmAutomationTop" title="教會行政 · 口述預填：文字解析後只預填表單，不自動儲存">
        <span class="t-zh" data-i18n="hub.crm_auto">口述預填</span>
        <span class="t-en">Prefill</span>
      </button>
      <button type="button" class="top-tools-btn" id="btnToolsOverviewTop" title="工具總覽：全站模块功能页地图（两层）">
        <span class="t-zh" data-i18n="hub.tools">工具總覽</span>
        <span class="t-en">Tools</span>
      </button>
      <div class="hub-top-search" id="hubTopSearchWrap" role="search">
        <span class="hub-top-search-icon" aria-hidden="true">🔍</span>
        <input type="search" class="hub-top-search-input" id="hubTopSearchInput"
          placeholder="搜入口／課名…" data-i18n-placeholder="hub.search_ph" autocomplete="off"
          title="目錄級：入口＋課名（下拉內顯示）。Enter 留在下拉；無命中則開經文全文。">
        <div class="hub-top-search-results b100-search-results" id="hubTopSearchResults"></div>
      </div>
      <div class="hub-lang-pills" role="group" aria-label="介面語（頂欄按鈕）· 與教材語言分開">
        <span class="lang-lbl" data-i18n="hub.lang" title="只改頂欄／認路文案，不自動換課文">介面語</span>
        <button type="button" class="b100-lang-btn" data-locale="zh-Hant" title="介面：繁體中文">中</button>
        <button type="button" class="b100-lang-btn" data-locale="en" title="介面：English">EN</button>
        <button type="button" class="b100-lang-btn" data-locale="vi" title="介面：Tiếng Việt（可連動教材軌道）">VI</button>
        <button type="button" class="b100-lang-btn" data-locale="id" title="介面：Indonesia（可連動教材軌道）">ID</button>
      </div>
      <button type="button" class="top-multilang-btn" id="btnMultilangReaderTop" title="多语查经 · Multilingual Bible" aria-label="多语查经">🌐</button>
      <a class="top-home-btn" id="btnSiteHomeTop" href="languages/_landing/home.html" title="languages/_landing/home.html" data-i18n="hub.sec.home">首頁</a>
      <button type="button" class="sync-observer-btn" id="btnSyncObserver" title="進階：雲端／本機資料同步與待送佇列（需後端設定；一般瀏覽可忽略）">
        <span data-i18n="hub.sync">⚡ 同步紀錄</span>
      </button>
      </div>"""

if old_html not in t:
    raise SystemExit("row1 tools HTML block missing")
t = t.replace(old_html, new_html)

# Narrow html/body already has overflow-x; reinforce overflow hidden
t = t.replace(
    """      html, body {
        overflow-x: hidden;
        max-width: 100vw;
      }
      .main {
        width: 100%;
        max-width: 100%;
        overflow-x: hidden;
      }""",
    """      html, body {
        overflow: hidden !important;
        max-width: 100vw;
      }
      .main {
        width: 100%;
        max-width: 100%;
        overflow: hidden !important;
      }""",
)

# Comment stamp in N0e block
t = t.replace(
    "    /* N0e 頂2：淺底 + 頂1同級小格（主10／英7）+ 可宋體；勿大於頂1、勿動 landing */",
    "    /* N0e/N0f 頂2：淺底 + 頂1同級小格（主10／英7）；殼僅兩帶 */",
)

p.write_text(t, encoding="utf-8", newline="\n")

bv = root / "config" / "build_version.js"
bv.write_text(bv.read_text(encoding="utf-8").replace("20261208c5", "20261208c6"), encoding="utf-8")

text = p.read_text(encoding="utf-8")
checks = [
    "20261208c6" in text,
    "row1-tools" in text,
    "flex-wrap: nowrap" in text,
    "row1::after" not in text or text.count("row1::after") == 0,
    "html, body {" in text and "overflow: hidden" in text,
]
print("OK", checks)

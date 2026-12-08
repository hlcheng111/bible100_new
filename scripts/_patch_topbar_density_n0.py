# -*- coding: utf-8 -*-
"""One-shot: restore A/B/C + topbar density N0 onto index.html (UTF-8 safe)."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
p = ROOT / "index.html"
t = p.read_text(encoding="utf-8")
assert "聖經百步四寶" in t

t = t.replace("20261208b1", "20261208c1")

t = t.replace(
    'title="左側欄：譯本目錄">☰ 側欄</button>',
    'title="左側欄選單">☰</button>',
)

old_hint = """    .lang-track-hint {
      font-size: 9px; font-weight: 700; color: rgba(255,255,255,0.9);
      margin: 0 4px 0 0; white-space: nowrap; line-height: 1.2; align-self: center;
    }
    .lang-btn-grid { display: flex; flex-direction: row; flex-wrap: wrap; align-items: stretch; gap: 4px 6px; flex: 1; min-width: 0; }"""

new_hint = """    .lang-track-hint {
      display: inline-flex; align-items: center; justify-content: center;
      height: 28px; padding: 0 8px; margin: 0 4px 0 0;
      border-radius: 6px; background: rgba(255,255,255,0.18);
      font-size: 10px; font-weight: 800; color: #fff;
      white-space: nowrap; line-height: 1; flex: 0 0 auto;
      cursor: help;
    }
    .lang-btn-grid {
      display: flex; flex-direction: row; flex-wrap: nowrap; align-items: center; gap: 4px 6px;
      flex: 1; min-width: 0; overflow-x: auto; -webkit-overflow-scrolling: touch; scrollbar-width: thin;
    }
    #contextBar[data-top2=\"A\"],
    #contextBar[data-top2=\"B\"] { min-height: 34px; align-items: center; }
    #contextBar[data-top2=\"C\"] { display: none !important; }"""
if old_hint not in t:
    raise SystemExit("hint block missing")
t = t.replace(old_hint, new_hint)

old_sub = "    .sub-actions { display: flex; flex-wrap: wrap; align-items: center; gap: 4px 6px; flex: 1; min-width: 0; }"
insert = """    .sub-actions { display: flex; flex-wrap: wrap; align-items: center; gap: 4px 6px; flex: 1; min-width: 0; }
    .sub-actions.sub-actions--scroll {
      flex-wrap: nowrap !important;
      overflow-x: auto;
      -webkit-overflow-scrolling: touch;
      scrollbar-width: thin;
      width: 100%;
      max-width: 100%;
      align-items: center;
      gap: 4px;
      padding-bottom: 2px;
    }
    .sub-actions--scroll .sub-btn {
      min-width: 56px; max-width: 96px; height: 30px; padding: 3px 7px 2px;
    }"""
if old_sub not in t:
    raise SystemExit("sub-actions missing")
t = t.replace(old_sub, insert, 1)
t = t.replace(
    "height: 32px; min-width: 88px; max-width: 140px;",
    "height: 32px; min-width: 72px; max-width: 120px;",
)

old_sb = """    .sidebar-toggle-btn {
      display: none;
      align-items: center;
      justify-content: center;
      min-width: 52px;
      height: 36px;
      margin: 0 4px 0 0;
      padding: 0 8px;
      border: 1px solid rgba(255,255,255,0.45);
      border-radius: 8px;
      background: rgba(255,255,255,0.2);
      color: #fff;
      font-size: 12px;
      font-weight: 800;
      line-height: 1;
      cursor: pointer;
      flex-shrink: 0;
      touch-action: manipulation;
      -webkit-tap-highlight-color: transparent;
      white-space: nowrap;
    }"""
new_sb = """    .sidebar-toggle-btn {
      display: none;
      align-items: center;
      justify-content: center;
      min-width: 36px;
      width: 36px;
      height: 36px;
      margin: 0 4px 0 0;
      padding: 0;
      border: 1px solid rgba(255,255,255,0.45);
      border-radius: 8px;
      background: rgba(255,255,255,0.2);
      color: #fff;
      font-size: 18px;
      font-weight: 800;
      line-height: 1;
      cursor: pointer;
      flex-shrink: 0;
      touch-action: manipulation;
      -webkit-tap-highlight-color: transparent;
      white-space: nowrap;
    }"""
if old_sb not in t:
    raise SystemExit("sidebar-toggle missing")
t = t.replace(old_sb, new_sb)

old_narrow = """      .row1 {
        padding: 4px 6px;
        gap: 4px;
        align-items: flex-start;
      }
      .brand { max-width: 108px; font-size: 12px; flex: 0 0 auto; order: 0; }
      /*
       * 窄屏頂1兩帶：① 品牌＋☰＋模式鈕（橫向捲，避免 AI 單獨一行）
       * ② 工具／搜尋／介面語／首頁
       */
      .sidebar-toggle-btn { flex: 0 0 auto; order: 1; }
      .mode-buttons-host {
        display: flex !important;
        flex-wrap: nowrap !important;
        gap: 4px;
        flex: 1 1 100%;
        width: 100%;
        order: 2;
        min-height: 36px;
        overflow-x: auto;
        -webkit-overflow-scrolling: touch;
        scrollbar-width: thin;
        padding-bottom: 2px;
      }
      .mode-btn {
        flex: 0 0 auto !important;
        min-width: 76px;
        max-width: 110px;
        height: 34px;
        padding: 4px 8px;
      }
      .mode-btn .t-en { display: none; }
      .top-tools-btn,
      .hub-top-search,
      .hub-lang-pills,
      .top-multilang-btn,
      .top-home-btn {
        order: 5;
      }
      .top-tools-btn { min-width: 0; padding: 4px 6px; }
      .top-tools-btn .t-en { display: none; }
      .sync-observer-btn { display: none !important; }
      .hub-top-search-input { width: 96px; max-width: 36vw; }"""

new_narrow = """      .row1 {
        padding: 4px 6px;
        gap: 4px;
        align-items: center;
      }
      .brand { max-width: 88px; font-size: 11px; flex: 0 0 auto; order: 1; }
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
        scrollbar-width: thin;
        padding-bottom: 1px;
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
        content: \"\";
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
      .top-multilang-btn { width: 28px; height: 28px; font-size: 13px; }
      #contextBar[data-top2=\"A\"] .lang-btn .t-en,
      #contextBar[data-top2=\"B\"] .sub-btn .t-en { display: none; }
      #contextBar.material-bar { flex-direction: row !important; flex-wrap: nowrap; align-items: center; }
      #contextBar .lang-btn-row { display: contents; }
      .lang-btn-grid { flex-wrap: nowrap !important; }
      body.mode-ph #phShellBar { padding: 4px 8px; gap: 4px 8px; font-size: 12px; }
      body.mode-ph #phShellBar .ph-zones a { padding: 3px 6px; font-size: 11px; }"""
if old_narrow not in t:
    raise SystemExit("narrow block missing")
t = t.replace(old_narrow, new_narrow)

old_desk = """    @media (min-width: 1024px) {
      body:not(.mode-qna):not(.mode-hymn-embed):not(.mode-module-shell-embed) .sidebar-toggle-btn { display: none !important; }"""
new_desk = """    @media (min-width: 1024px) {
      .mode-buttons-host {
        flex-wrap: nowrap !important;
        overflow-x: auto;
        -webkit-overflow-scrolling: touch;
        max-width: min(58vw, 780px);
        scrollbar-width: thin;
      }
      .mode-btn {
        height: 36px !important;
        min-height: 36px;
        max-height: 36px;
      }
      body:not(.mode-qna):not(.mode-hymn-embed):not(.mode-module-shell-embed) .sidebar-toggle-btn { display: none !important; }"""
if old_desk not in t:
    raise SystemExit("desktop mq missing")
t = t.replace(old_desk, new_desk)

old767 = """    @media (max-width: 767px) {
      .lang-btn { min-width: 56px; padding: 2px 5px 2px; }
      .lang-btn .t-en { display: none; }
      .lang-btn-grid { flex-direction: column; width: 100%; }
      .lang-btn-row { display: flex; flex-wrap: wrap; gap: 3px 4px; }
      .sub-btn { min-width: 0; flex: 1 1 calc(25% - 4px); padding: 3px 5px; }
      .sub-btn .t-en { display: none; }
      #contextBar.material-bar { flex-direction: column; align-items: stretch; gap: 4px; padding: 4px 6px; }
      #contextBar .lang-btn-row { width: 100%; }
    }"""
new767 = """    @media (max-width: 767px) {
      .lang-btn { min-width: 52px; padding: 2px 5px 2px; height: 28px; }
      .lang-btn .t-en { display: none; }
      .lang-btn-grid { flex-direction: row !important; flex-wrap: nowrap !important; width: auto; max-width: 100%; }
      .lang-btn-row { display: contents; }
      .sub-actions--scroll .sub-btn { min-width: 48px; max-width: 88px; padding: 2px 5px; }
      .sub-btn .t-en { display: none; }
      #contextBar.material-bar {
        flex-direction: row !important; flex-wrap: nowrap; align-items: center;
        gap: 4px; padding: 3px 6px;
      }
    }"""
if old767 not in t:
    raise SystemExit("767 missing")
t = t.replace(old767, new767)

needle_langbtn = """    .top-nav-secondary .lang-btn {
      background: rgba(255, 255, 255, 0.95) !important;"""
if needle_langbtn in t and ".top-nav-secondary .lang-track-hint" not in t:
    t = t.replace(
        needle_langbtn,
        """    .top-nav-secondary .lang-track-hint {
      background: rgba(255, 255, 255, 0.18) !important;
      color: #ffffff !important;
    }
"""
        + needle_langbtn,
    )

old_set = """  function setContextOpen(open) {
    document.getElementById('topWrap').classList.toggle('context-open', !!open);
    syncTopOffset();
  }

  /** 工具總覽／系統中樞等「非模式」入口：關閉第二列，避免仍顯示教材語言列 */
  function setShellUtilityView() {
    selectedMode = null;
    setModeButtonActive(null);
    setContextOpen(false);
    document.body.classList.remove('mode-qna', 'mode-hymn-embed', 'mode-module-shell-embed');
    var el = document.getElementById('contextBar');
    if (el) {
      el.innerHTML = '';
      el.className = 'row2 top-nav-secondary';
    }
    requestAnimationFrame(syncTopOffset);
  }"""
new_set = """  function setContextOpen(open) {
    document.getElementById('topWrap').classList.toggle('context-open', !!open);
    syncTopOffset();
  }

  /** 依頂2 型別開／關第二列：僅 A／B 展開；C（Q&A）關閉 */
  function syncContextOpenFromTop2() {
    var el = document.getElementById('contextBar');
    var t2 = el && el.getAttribute('data-top2');
    setContextOpen(t2 === 'A' || t2 === 'B');
  }

  /** 工具總覽／系統中樞等「非模式」入口：關閉第二列，避免仍顯示教材語言列 */
  function setShellUtilityView() {
    selectedMode = null;
    setModeButtonActive(null);
    setContextOpen(false);
    document.body.classList.remove('mode-qna', 'mode-hymn-embed', 'mode-module-shell-embed');
    var el = document.getElementById('contextBar');
    if (el) {
      el.innerHTML = '';
      el.className = 'row2 top-nav-secondary';
      el.removeAttribute('data-top2');
    }
    requestAnimationFrame(syncTopOffset);
  }"""
if old_set not in t:
    raise SystemExit("setContextOpen block missing")
t = t.replace(old_set, new_set)

old_lg = """  function renderLanguageGroupsBar(el, item) {
    el.className = 'row2 top-nav-secondary material-bar';
    /* 不再放舊「語言教材」佔高標；改用短提示：教材語言 ≠ 介面語 */
    var grid = document.createElement('div');
    grid.className = 'lang-btn-grid';
    grid.setAttribute('role', 'group');
    grid.setAttribute('aria-label', hubT('hub.lang.track', getUiLocale()) || '教材語言');
    var hint = document.createElement('span');
    hint.className = 'lang-track-hint';
    hint.textContent = hubT('hub.lang.track_hint', getUiLocale()) || '教材語言（與上方「介面語」分開）';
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
    el.appendChild(grid);
    setActiveLangLink('cn');
  }"""
new_lg = """  function renderLanguageGroupsBar(el, item) {
    /* 頂2 A 型：短標「教材」+ 語言鈕（≠ 介面語） */
    el.className = 'row2 top-nav-secondary material-bar';
    el.setAttribute('data-top2', 'A');
    var grid = document.createElement('div');
    grid.className = 'lang-btn-grid';
    grid.setAttribute('role', 'group');
    grid.setAttribute('aria-label', hubT('hub.lang.track', getUiLocale()) || '教材語言');
    var hint = document.createElement('span');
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
    el.appendChild(grid);
    setActiveLangLink('cn');
  }"""
if old_lg not in t:
    raise SystemExit("renderLanguageGroupsBar missing")
t = t.replace(old_lg, new_lg)

start = t.find("  /** 教會頂欄：僅 A–G 事工桌 */")
end = t.find("  function mkSubNavBtn(item, fn, opts)")
if start < 0 or end < 0:
    raise SystemExit("church/context markers missing")

new_church = """  /**
   * 教會頂2：A–H 單列橫捲短鈕（2026-12-08 減行）
   * — 去掉「事工 A–G」小標與分組彩框；字母已在鈕上。
   */
  function renderChurchContextBar(sub, navItems) {
    var loc = getUiLocale();
    sub.className = 'sub-actions sub-actions--scroll';
    var items = navItems.filter(function (item) {
      return item && !item.type && item.navGroup === 'desks';
    });
    if (!items.length) {
      items = navItems.filter(function (item) { return item && !item.type; });
    }
    var showEnBridge = loc === 'vi' || loc === 'id';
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
    });
  }

  /**
   * 頂2 只准三種（產品拍板）：
   * A 軌道＝教材語言鈕｜B 捷徑格＝研讀／教會／詩歌／學校／AI｜C 空＝Q&A
   */
  function renderContextBar() {
    var el = document.getElementById('contextBar');
    if (!el) return;
    el.innerHTML = '';
    el.removeAttribute('data-top2');
    if (!selectedMode) return;

    var modeConfig = window.Bible100Shell && typeof window.Bible100Shell.getModeConfig === 'function'
      ? window.Bible100Shell.getModeConfig(selectedMode)
      : null;
    if (!modeConfig) return;

    var navItems = Array.isArray(modeConfig.secondaryNav) ? modeConfig.secondaryNav : [];
    var compactModes = { study: 1, school: 1, ai: 1, hymn: 1 };
    if (
      compactModes[selectedMode] &&
      window.B100ModuleNavSsot &&
      typeof window.B100ModuleNavSsot.secondaryNavForMode === 'function'
    ) {
      navItems = window.B100ModuleNavSsot.secondaryNavForMode(selectedMode, {
        includeSiteHome: selectedMode === 'school'
      });
    }
    var langGroupItem = navItems.filter(function (i) { return i && i.type === 'language-groups'; })[0];
    if (langGroupItem) {
      renderLanguageGroupsBar(el, langGroupItem);
      return;
    }

    if (!navItems.length || modeConfig.hideSecondaryBar) {
      el.className = 'row2 top-nav-secondary';
      el.setAttribute('data-top2', 'C');
      return;
    }

    el.className = 'row2 top-nav-secondary';
    el.setAttribute('data-top2', 'B');
    var sub = document.createElement('div');
    sub.className = 'sub-actions sub-actions--scroll';
    el.appendChild(sub);

    if (selectedMode === 'church') {
      renderChurchContextBar(sub, navItems);
      return;
    }

    navItems.forEach(function (item) {
      if (!item || item.type) return;
      if (!item.label && !item.labelZh && item.action !== 'home') return;
      var btnOpts = { useShort: true, compact: true, skipPathKey: true };
      sub.appendChild(mkSubNavBtn(item, function () {
        if (window.Bible100Shell && typeof window.Bible100Shell.loadSecondaryNavItem === 'function') {
          window.Bible100Shell.loadSecondaryNavItem(item, selectedMode);
        }
      }, btnOpts));
    });
  }

"""
t = t[:start] + new_church + t[end:]

t = t.replace(
    """    var hideSecondary = modeConfig && modeConfig.hideSecondaryBar != null
      ? modeConfig.hideSecondaryBar
      : false;
    setContextOpen(!hideSecondary);
    clearHymnEmbedLayout();
    document.body.classList.toggle('mode-ph', mode === 'hymn');

    if (window.Bible100Shell && typeof window.Bible100Shell.loadMode === 'function') {
      window.Bible100Shell.loadMode(mode);
      var entry = modeConfig && modeConfig.defaultEntry;
      syncQnaShellLayout(entry && entry.path ? entry.path : '');
    } else if (mode === 'material') {
      loadDefaultChineseMaterials();
    } else if (mode === 'qna') {
      loadQnaV2ContentFrame();
      syncQnaShellLayout('qna/index.html');
    } else {
      syncQnaShellLayout('');
    }

    renderContextBar();
    requestAnimationFrame(syncTopOffset);
  }""",
    """    clearHymnEmbedLayout();
    document.body.classList.toggle('mode-ph', mode === 'hymn');

    if (window.Bible100Shell && typeof window.Bible100Shell.loadMode === 'function') {
      window.Bible100Shell.loadMode(mode);
      var entry = modeConfig && modeConfig.defaultEntry;
      syncQnaShellLayout(entry && entry.path ? entry.path : '');
    } else if (mode === 'material') {
      loadDefaultChineseMaterials();
    } else if (mode === 'qna') {
      loadQnaV2ContentFrame();
      syncQnaShellLayout('qna/index.html');
    } else {
      syncQnaShellLayout('');
    }

    renderContextBar();
    syncContextOpenFromTop2();
    requestAnimationFrame(syncTopOffset);
  }""",
)

t = t.replace(
    """      var hideSecondary = modeConfig && modeConfig.hideSecondaryBar != null
        ? modeConfig.hideSecondaryBar
        : false;
      setContextOpen(!hideSecondary);
      renderContextBar();
""",
    """      renderContextBar();
      syncContextOpenFromTop2();
""",
)

t = t.replace(
    "· 預設「教材與培訓」並展開頂欄第二層（語言軌四組）；切換模式時第二列依模式更新；Q&A 模式不展開外殼第二列（iframe 內已有大類／來源列）。",
    "· 頂2 只准 A／B／C；兩帶減行見 B100_SHELL_UNIFIED N0。",
)

p.write_text(t, encoding="utf-8", newline="\n")
tt = p.read_text(encoding="utf-8")
for c in [
    "聖經百步四寶",
    "20261208c1",
    "data-top2",
    "syncContextOpenFromTop2",
    "sub-actions--scroll",
    "renderChurchContextBar",
]:
    print(c, c in tt)
print("CHURCH_NAV_GROUPS", "CHURCH_NAV_GROUPS" in tt)
print("group label gone from JS", "事工 A–G" not in tt or tt.count("事工 A–G") == 0)
print("title", [ln for ln in tt.splitlines() if "<title>" in ln][0])
print("OK")

# -*- coding: utf-8 -*-
"""S1e: collapse defaults, material details, G content-only, tools kit, modes AI stay."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def strip_open_on_zone_folds(html: str) -> str:
    # remove open from top-level b100-zone-fold and nested details open
    html = re.sub(
        r'(<details class="b100-zone-fold sidebar-section")\s+open\b',
        r"\1",
        html,
    )
    html = re.sub(
        r"(<details class=\"b100-zone-fold sidebar-section\" open )",
        r'<details class="b100-zone-fold sidebar-section" ',
        html,
    )
    # nested <details open> -> <details>
    html = re.sub(r"<details\s+open>", "<details>", html)
    html = re.sub(r"<details open\s", "<details ", html)
    return html


def patch_study() -> None:
    p = ROOT / "bible_study" / "sidebar.html"
    t = p.read_text(encoding="utf-8")
    t2 = strip_open_on_zone_folds(t)
    # also: <details class="b100-zone-fold ... open data-
    t2 = re.sub(
        r'(<details class="b100-zone-fold sidebar-section") open (data-b100-focus-zone=)',
        r"\1 \2",
        t2,
    )
    t2 = t2.replace("b100_module_sidebar_focus.js?v=20260903w1", "b100_module_sidebar_focus.js?v=20261208s1e")
    t2 = t2.replace("b100_sidebar_kit.css?v=20261208s1c", "b100_sidebar_kit.css?v=20261208s1e")
    t2 = t2.replace("b100_sidebar_chrome.js?v=20261208s1c", "b100_sidebar_chrome.js?v=20261208s1e")
    p.write_text(t2, encoding="utf-8")
    print("study: collapsed defaults", t.count(" open") - t2.count(" open"))


def patch_school() -> None:
    p = ROOT / "school_management" / "sidebar.html"
    t = p.read_text(encoding="utf-8")
    if "b100_module_sidebar_focus.js" not in t:
        t = t.replace(
            '  <script src="../js/b100_sidebar_chrome.js?v=20261208s1c"></script>\n</head>',
            '  <script src="../js/b100_sidebar_chrome.js?v=20261208s1e"></script>\n'
            '  <script src="../js/b100_module_sidebar_focus.js?v=20261208s1e"></script>\n</head>',
            1,
        )
    t = t.replace("b100_sidebar_kit.css?v=20261208s1c", "b100_sidebar_kit.css?v=20261208s1e")
    t = t.replace("b100_sidebar_chrome.js?v=20261208s1c", "b100_sidebar_chrome.js?v=20261208s1e")
    p.write_text(t, encoding="utf-8")
    print("school: focus script + cache")


def patch_church_g() -> None:
    p = ROOT / "church_ministry" / "sidebar_church_layout_v1.html"
    t = p.read_text(encoding="utf-8")
    old = '''      <a href="../church_planning/index_plan.html"
         class="sidebar-item submenu-item"
         data-b100-nav="module"
         data-b100-sidebar="church_planning/sidebar_plan_v5_preview.html"
         data-b100-content="church_planning/index_plan.html">
        🧭 長執規劃 OS <small>Plan · index_plan</small>
      </a>'''
    new = '''      <a href="../church_planning/index_plan.html"
         class="sidebar-item submenu-item"
         data-b100-nav="content">
        🧭 長執規劃 OS <small>只換右欄 · 留教會地圖</small>
      </a>'''
    if old in t:
        t = t.replace(old, new, 1)
        print("church G: content-only plan link")
    else:
        print("church G: link pattern not exact, trying loose")
        t2 = re.sub(
            r'data-b100-nav="module"\s*\n\s*data-b100-sidebar="church_planning/sidebar_plan_v5_preview\.html"\s*\n\s*data-b100-content="church_planning/index_plan\.html"',
            'data-b100-nav="content"',
            t,
            count=1,
        )
        if t2 != t:
            t = t2
            print("church G: loose replace ok")
    t = t.replace("b100_sidebar_kit.css?v=20261208s1d", "b100_sidebar_kit.css?v=20261208s1e")
    t = t.replace("cm_zone_palette.css?v=20261208s1d", "cm_zone_palette.css?v=20261208s1e")
    p.write_text(t, encoding="utf-8")


def patch_modes_ai() -> None:
    p = ROOT / "config" / "modes.json"
    t = p.read_text(encoding="utf-8")
    # Keep AI mode on sidebar_lab; smart/plan still open content but same sidebar with focus
    replacements = [
        (
            '"focusZone": "smart",\n          "path": "smart_ministry/landing.html",\n          "sidebar": "smart_ministry/sidebar.html"',
            '"focusZone": "smart",\n          "path": "smart_ministry/landing.html",\n          "sidebar": "ai_tools/sidebar_lab.html?focus=smart"',
        ),
        (
            '"focusZone": "plan",\n          "path": "church_planning/index_plan.html",\n          "sidebar": "church_planning/sidebar_plan.html"',
            '"focusZone": "plan",\n          "path": "church_planning/index_plan.html",\n          "sidebar": "ai_tools/sidebar_lab.html?focus=plan"',
        ),
        (
            '"focusZone": "journey",\n          "path": "help/site_home.html",\n          "sidebar": "help/sidebar_site_map.html"',
            '"focusZone": "journey",\n          "path": "help/site_home.html",\n          "sidebar": "ai_tools/sidebar_lab.html?focus=journey"',
        ),
    ]
    # try alternate formatting from file
    if "ai_tools/sidebar_lab.html?focus=smart" not in t:
        t = t.replace(
            '"sidebar": "smart_ministry/sidebar.html"',
            '"sidebar": "ai_tools/sidebar_lab.html?focus=smart"',
        )
        # careful - might replace church too? only in ai section
    # More careful: only within ai mode block
    idx = t.find('"id": "ai"')
    if idx < 0:
        print("modes: no ai")
        return
    end = t.find('"id":', idx + 5)
    if end < 0:
        end = len(t)
    block = t[idx:end]
    block2 = block.replace(
        '"sidebar": "smart_ministry/sidebar.html"',
        '"sidebar": "ai_tools/sidebar_lab.html?focus=smart"',
    )
    block2 = block2.replace(
        '"sidebar": "church_planning/sidebar_plan.html"',
        '"sidebar": "ai_tools/sidebar_lab.html?focus=plan"',
    )
    block2 = block2.replace(
        '"sidebar": "help/sidebar_site_map.html"',
        '"sidebar": "ai_tools/sidebar_lab.html?focus=journey"',
    )
    t = t[:idx] + block2 + t[end:]
    p.write_text(t, encoding="utf-8")
    print("modes ai: stay on sidebar_lab")


def patch_material() -> None:
    """Convert major course-category blocks to details.sb-kit-l1 for openable L2/L3."""
    p = ROOT / "languages" / "index_cn.html"
    t = p.read_text(encoding="utf-8")
    t = t.replace("b100_sidebar_kit.css?v=20261208s1c", "b100_sidebar_kit.css?v=20261208s1e")

    # CSS: course-list visible inside open details; hide toggle display:none default handled by details
    if "sb-mat-details" not in t:
        extra = """
    /* 教材：details 開合（層2/3 可在側欄打開） */
    details.sb-mat-l1 { margin: 0 0 4px; }
    details.sb-mat-l1 > summary {
      list-style: disclosure-closed; cursor: pointer;
      font-size: 11px; font-weight: 800; padding: 4px 6px;
      background: var(--z-soft, #e8f1fa); color: var(--z-ink, #1e3a5f);
      border-left: 4px solid var(--z-head, #0b5fa5); border-radius: 6px;
    }
    details.sb-mat-l1[open] > summary {
      list-style: disclosure-open;
      background: var(--z-head, #1e3a5f); color: var(--z-on-head, #fff);
    }
    details.sb-mat-l1 .course-list { display: block !important; margin: 2px 0 4px; padding-left: 4px; list-style: none; }
    details.sb-mat-l1 .course-list a {
      display: block; padding: 2px 8px 2px 12px; font-size: 10px;
      background: #fff !important; color: #44403c; text-decoration: none; border: 0;
    }
    details.sb-mat-l1 .course-list a:hover { background: #fef3c7 !important; }
    details.sb-mat-l2 > summary {
      list-style: disclosure-closed; cursor: pointer; font-size: 10px; font-weight: 700;
      padding: 3px 6px; margin: 2px 4px; border-left: 3px solid var(--z-accent, #d4af37);
      background: color-mix(in srgb, var(--z-soft) 80%, #fff); color: var(--z-ink);
      border-radius: 4px;
    }
    details.sb-mat-l2[open] > summary { list-style: disclosure-open; }
"""
        t = t.replace("</style>", extra + "\n  </style>", 1)

    # OT
    t = t.replace(
        '''      <div class="course-category" data-sb-zone="ot">
        <h3 onclick="toggleCategory('ot-courses')">📖 <a href="ot_landing.html" target="contentFrame">舊約百步 OT100</a> <small style="color: #666; font-size: 8px;">Old Testament 100 Steps</small></h3>
        <ul id="ot-courses" class="course-list" style="display: none;">''',
        '''      <details class="course-category sb-mat-l1 sb-kit-l1" data-sb-zone="ot" data-zone="ot">
        <summary>📖 舊約百步 OT100 <small class="en">Old Testament</small></summary>
        <a class="sb-kit-item" href="ot_landing.html" data-b100-nav="content">舊約導覽</a>
        <ul id="ot-courses" class="course-list">''',
        1,
    )
    # close OT div -> details: find first closing after ot - fragile
    # NT
    t = t.replace(
        '''      <div class="course-category" data-sb-zone="nt">
        <h3 onclick="toggleCategory('nt-courses')">📖 <a href="nt_landing.html" target="contentFrame">新約百步 NT100</a> <small style="color: #666; font-size: 8px;">New Testament 100 Steps</small></h3>
        <ul id="nt-courses" class="course-list" style="display: none;">''',
        '''      <details class="course-category sb-mat-l1 sb-kit-l1" data-sb-zone="nt" data-zone="nt">
        <summary>📖 新約百步 NT100 <small class="en">New Testament</small></summary>
        <a class="sb-kit-item" href="nt_landing.html" data-b100-nav="content">新約導覽</a>
        <ul id="nt-courses" class="course-list">''',
        1,
    )
    # T4
    t = t.replace(
        '''      <div class="course-category" data-sb-zone="t4">
        <h3 onclick="toggleCategory('t4-courses')">💎 <a href="t4_landing.html" target="contentFrame">信仰四寶 Treasures 4</a> <small style="color: #666; font-size: 8px;">Four Treasures of Faith</small></h3>
        <ul id="t4-courses" class="course-list" style="display: none;">''',
        '''      <details class="course-category sb-mat-l1 sb-kit-l1" data-sb-zone="t4" data-zone="t4">
        <summary>💎 信仰四寶 Treasures 4 <small class="en">Four Treasures</small></summary>
        <a class="sb-kit-item" href="t4_landing.html" data-b100-nav="content">四寶導覽</a>
        <ul id="t4-courses" class="course-list">''',
        1,
    )

    # Convert T1-T4 nested h4+ul to details.sb-mat-l2
    for tid, title, color_note in (
        ("t4-t1", "T1 約 3:16（6課）", ""),
        ("t4-t2", "T2 主禱文（10課）", ""),
        ("t4-t3", "T3 使徒信經（10課）", ""),
        ("t4-t4", "T4 屬靈軍裝（10課）", ""),
    ):
        # loose: replace h4 onclick toggle + ul display none
        pat = re.compile(
            rf'<li class="course-category"[^>]*>\s*<h4 onclick="toggleCategory\(\'{tid}\'\)"[^>]*>{re.escape(title)}</h4>\s*'
            rf'<ul id="{tid}" class="course-list" style="display: none; padding-left: 12px;">',
            re.S,
        )
        repl = (
            f'<li class="course-category"><details class="sb-mat-l2 sb-kit-l2">'
            f"<summary>{title}</summary>"
            f'<ul id="{tid}" class="course-list" style="padding-left: 12px;">'
        )
        t, n = pat.subn(repl, t, count=1)
        if n:
            # close with </details></li> instead of just </li> after </ul> - hard; add after ul close
            t = t.replace(
                f'</ul>\n          </li>\n          <li class="course-category">' if tid != "t4-t4" else f'</ul>\n          </li>',
                f'</ul></details></li>\n          <li class="course-category">' if tid != "t4-t4" else f'</ul></details></li>',
                1,
            )
            print(f"material: {tid} details")

    # Fix closing divs for ot/nt/t4 - replace first three major </div> after categories is risky
    # Instead: replace `      </div>\n\n      <!--` patterns for OT/NT ends
    # OT ends before NT comment
    t = t.replace(
        "      </div>\n\n      <!-- 新約百步 NT100 -->",
        "      </details>\n\n      <!-- 新約百步 NT100 -->",
        1,
    )
    t = t.replace(
        "      </div>\n\n      <!-- T4 Four Treasures of Faith -->",
        "      </details>\n\n      <!-- T4 Four Treasures of Faith -->",
        1,
    )
    # T4 end - before school-management or next section
    if '<details class="course-category sb-mat-l1 sb-kit-l1" data-sb-zone="t4"' in t:
        # find school-management section
        t = t.replace(
            '      </div>\n\n      <!-- 學校',
            "      </details>\n\n      <!-- 學校",
            1,
        )
        # alternate
        if "data-sb-zone=\"t4\"" in t and t.count("sb-mat-l1") >= 3:
            # after t4-legacy block often closes with </div>
            pass

    # collapse button uses details
    t = t.replace(
        'onclick="document.querySelectorAll(\'.course-list\').forEach(function(el){el.style.display=\'none\'});"',
        'onclick="document.querySelectorAll(\'details.sb-mat-l1,details.sb-mat-l2\').forEach(function(d){d.open=false});"',
    )
    # DOMContentLoaded hide lists - skip if details (lists should show when open)
    t = t.replace(
        """    document.addEventListener('DOMContentLoaded', function() {
      document.getElementById('ot-courses').style.display = 'none';
      document.getElementById('nt-courses').style.display = 'none';
      document.getElementById('t4-courses').style.display = 'none';""",
        """    document.addEventListener('DOMContentLoaded', function() {
      document.querySelectorAll('details.sb-mat-l1,details.sb-mat-l2').forEach(function(d){ d.open = false; });""",
    )
    p.write_text(t, encoding="utf-8")
    print("material: details conversion attempted")


def patch_tools() -> None:
    p = ROOT / "nav_hub" / "sidebar_modules_map.html"
    t = p.read_text(encoding="utf-8")
    if "b100-sb-kit" in t and "sb-kit-brand" in t:
        print("tools: skip")
        return
    t = t.replace("<html lang=\"zh-Hant\">", '<html lang="zh-Hant" class="b100-sb-kit">', 1)
    t = t.replace(
        '  <link rel="stylesheet" href="../css/site_search.css">',
        '  <link rel="stylesheet" href="../css/site_search.css">\n'
        '  <link rel="stylesheet" href="../css/b100_sidebar_kit.css?v=20261208s1e">',
        1,
    )
    t = t.replace(
        '  <script src="../js/sidebar_behavior.js"></script>',
        '  <script src="../js/sidebar_behavior.js"></script>\n'
        '  <script src="../js/b100_sidebar_chrome.js?v=20261208s1e"></script>',
        1,
    )
    t = t.replace("<body>", '<body class="b100-sb-kit sb-mod-material">', 1)
    t = t.replace(
        '''    <div class="head">
      <h2>🎊 全站模块</h2>
      <p>功能页 · 两层</p>
    </div>
    <input type="search" class="search-box" id="searchInput" placeholder="🔍 搜索…" autocomplete="off">''',
        '''    <div class="sb-kit-chrome" id="sbKitChrome">
      <div class="sb-kit-brand sb-kit-brand--material">
        <span class="sb-kit-brand__zh">工具總覽</span>
        <span class="sb-kit-brand__en">Site Tools Map</span>
      </div>
      <div class="sb-kit-toolbar">
        <div class="sb-kit-search"><input type="search" class="search-box" id="searchInput" placeholder="搜模組／頁…" autocomplete="off" style="border:1px solid #cbd5e1;padding:5px 8px;border-radius:6px;width:100%;box-sizing:border-box;"></div>
        <button type="button" class="sb-kit-btn" id="sbKitCollapseAll">全收起</button>
      </div>
    </div>
    <p style="font-size:9px;color:#64748b;margin:0 0 8px;">全站地圖 · 與七模側欄不同入口</p>''',
        1,
    )
    t = t.replace(
        '        if (idx < 2) det.open = true;',
        "        det.open = false;",
    )
    t = t.replace(
        'det.className = "mod";',
        'det.className = "mod sb-kit-l1"; det.setAttribute("data-zone", mod.id || ("m"+idx));',
    )
    t = t.replace(
        "</script>\n</body>",
        "      if (window.B100SidebarChrome) B100SidebarChrome.bind({});\n"
        "    })();\n  </script>\n</body>",
    )
    # fix double IIFE close - read end of file carefully after
    p.write_text(t, encoding="utf-8")
    print("tools: kit hung")


def main() -> None:
    patch_study()
    patch_school()
    patch_church_g()
    patch_modes_ai()
    patch_material()
    patch_tools()
    print("DONE s1e batch")


if __name__ == "__main__":
    main()

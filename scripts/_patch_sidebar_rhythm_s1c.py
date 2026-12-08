# -*- coding: utf-8 -*-
"""S1c: hang kit chrome + module classes on study/school/ai; thin Q&A; material zones."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def patch_study() -> None:
    p = ROOT / "bible_study" / "sidebar.html"
    t = p.read_text(encoding="utf-8")
    if "b100_sidebar_kit.css" in t and "sb-kit-brand--study" in t:
        print("study: skip")
        return
    t = t.replace('<html lang="zh-TW">', '<html lang="zh-TW" class="b100-sb-kit">', 1)
    if "b100_sidebar_kit.css" not in t:
        t = t.replace(
            "</head>",
            '  <link rel="stylesheet" href="../css/b100_sidebar_kit.css?v=20261208s1c">\n'
            '  <script src="../js/sidebar_behavior.js"></script>\n'
            '  <script src="../js/b100_sidebar_chrome.js?v=20261208s1c"></script>\n'
            "</head>",
            1,
        )
    t = t.replace(
        '<body class="b100-sidebar-prod" data-b100-nav-sidebar="bible-study" data-b100-module-focus-mode="study">',
        '<body class="b100-sidebar-prod b100-sb-kit sb-mod-study" data-b100-nav-sidebar="bible-study" '
        'data-b100-module-focus-mode="study" data-b100-module="bible_study">',
        1,
    )
    chrome = """    <div class="sidebar">
        <div class="sb-kit-chrome" id="sbKitChrome">
          <a class="sb-kit-brand sb-kit-brand--study" href="_landing/home.html" data-b100-nav="content">
            <span class="sb-kit-brand__zh">聖經研讀</span>
            <span class="sb-kit-brand__en">Bible Study · BS</span>
          </a>
          <div class="sb-kit-toolbar">
            <div class="sb-kit-search"><input id="sbKitSearch" type="search" placeholder="搜分區／工具…" autocomplete="off" /></div>
            <button type="button" class="sb-kit-btn" id="sbKitCollapseAll">全收起</button>
          </div>
        </div>
"""
    needle = '    <div class="sidebar">\n'
    if "sb-kit-brand--study" not in t and needle in t:
        t = t.replace(needle, chrome, 1)
    if "B100SidebarChrome.bind" not in t:
        t = t.replace(
            "</body>",
            "<script>if(window.B100SidebarChrome)B100SidebarChrome.bind({});</script>\n</body>",
            1,
        )
    p.write_text(t, encoding="utf-8")
    print("study: patched")


def patch_school() -> None:
    p = ROOT / "school_management" / "sidebar.html"
    t = p.read_text(encoding="utf-8")
    if "sb-kit-brand--school" in t:
        print("school: skip")
        return
    t = t.replace('<html lang="zh-Hant">', '<html lang="zh-Hant" class="b100-sb-kit">', 1)
    t = t.replace(
        '<link rel="stylesheet" href="../css/b100_label.css">',
        '<link rel="stylesheet" href="../css/b100_label.css">\n'
        '    <link rel="stylesheet" href="../css/b100_sidebar_kit.css?v=20261208s1c">',
        1,
    )
    t = t.replace(
        '  <script src="../js/sidebar_behavior.js"></script>\n</head>',
        '  <script src="../js/sidebar_behavior.js"></script>\n'
        '  <script src="../js/b100_sidebar_chrome.js?v=20261208s1c"></script>\n</head>',
        1,
    )
    t = t.replace(
        '<body class="b100-sidebar-prod" data-b100-module-focus-mode="school">',
        '<body class="b100-sidebar-prod b100-sb-kit sb-mod-school" data-b100-module-focus-mode="school" '
        'data-b100-module="school_management">',
        1,
    )
    chrome = """    <div class="sidebar-container">
        <div class="sb-kit-chrome" id="sbKitChrome">
          <a class="sb-kit-brand sb-kit-brand--school" href="_landing/home.html" data-b100-nav="content">
            <span class="sb-kit-brand__zh">學校管理</span>
            <span class="sb-kit-brand__en">School Management · SCH</span>
          </a>
          <div class="sb-kit-toolbar">
            <div class="sb-kit-search"><input id="sbKitSearch" type="search" placeholder="搜分區／頁名…" autocomplete="off" /></div>
            <button type="button" class="sb-kit-btn" id="sbKitCollapseAll">全收起</button>
          </div>
        </div>
"""
    if 'class="sidebar-container"' in t and "sb-kit-brand--school" not in t:
        t = t.replace('    <div class="sidebar-container">\n', chrome, 1)
    # hide old header visually
    t = t.replace(
        '<div class="b100-sidebar-header">',
        '<div class="b100-sidebar-header" hidden>',
        1,
    )
    # 層1 預設收：去掉 open，加 sb-kit-l1
    t = t.replace("<details open>", '<details class="sb-kit-l1">')
    t = t.replace("<details>", '<details class="sb-kit-l1">')
    if "B100SidebarChrome.bind" not in t:
        t = t.replace(
            "</body>",
            "<script>if(window.B100SidebarChrome)B100SidebarChrome.bind({});</script>\n</body>",
            1,
        )
    p.write_text(t, encoding="utf-8")
    print("school: patched")


def patch_ai() -> None:
    p = ROOT / "ai_tools" / "sidebar_lab.html"
    t = p.read_text(encoding="utf-8")
    if "sb-kit-brand--ai" in t:
        print("ai: skip")
        return
    t = t.replace('<html lang="zh-Hant">', '<html lang="zh-Hant" class="b100-sb-kit">', 1)
    t = t.replace(
        '  <link rel="stylesheet" href="../css/b100_module_sidebar_focus.css">',
        '  <link rel="stylesheet" href="../css/b100_module_sidebar_focus.css">\n'
        '  <link rel="stylesheet" href="../css/b100_sidebar_kit.css?v=20261208s1c">',
        1,
    )
    t = t.replace(
        '  <script src="../js/sidebar_behavior.js"></script>\n</head>',
        '  <script src="../js/sidebar_behavior.js"></script>\n'
        '  <script src="../js/b100_sidebar_chrome.js?v=20261208s1c"></script>\n</head>',
        1,
    )
    t = t.replace(
        '<body data-b100-module-focus-mode="ai">',
        '<body class="b100-sb-kit sb-mod-ai" data-b100-module-focus-mode="ai">',
        1,
    )
    chrome = """  <div class="sb-kit-chrome" id="sbKitChrome">
    <a class="sb-kit-brand sb-kit-brand--ai" href="tools/ai_workbench_integrated.html" data-b100-nav="content">
      <span class="sb-kit-brand__zh">AI 輔助</span>
      <span class="sb-kit-brand__en">AI Lab · AI</span>
    </a>
    <div class="sb-kit-toolbar">
      <div class="sb-kit-search"><input id="sbKitSearch" type="search" placeholder="搜備課／事工…" autocomplete="off" /></div>
      <button type="button" class="sb-kit-btn" id="sbKitCollapseAll">全收起</button>
    </div>
  </div>
"""
    t = t.replace(
        '  <div class="sb-header">\n    <h2>🤖 AI 輔助</h2>\n    <p>備課用 Prompt · 會友填卷請先看下方</p>\n  </div>\n',
        chrome,
        1,
    )
    # close default opens for rhythm
    t = t.replace("<details open", "<details")
    t = t.replace('<details class="sb-sub"', '<details class="sb-sub sb-kit-l2"')
    # mark top details
    for zid, old in (
        ('ask', '  <div class="sb-member-path"'),
    ):
        pass
    t = t.replace(
        '  <div class="sb-member-path"',
        '  <div class="sb-member-path" data-sb-zone="ask"',
        1,
    )
    t = t.replace(
        '  <div class="sb-workbench" data-b100-focus-zone="workbench"',
        '  <div class="sb-workbench" data-b100-focus-zone="workbench" data-sb-zone="workbench"',
        1,
    )
    if "B100SidebarChrome.bind" not in t:
        t = t.replace(
            "</body>",
            "<script>if(window.B100SidebarChrome)B100SidebarChrome.bind({});</script>\n</body>",
            1,
        )
    p.write_text(t, encoding="utf-8")
    print("ai: patched")


def write_qna_sidebar() -> None:
    p = ROOT / "qna" / "sidebar_landing.html"
    p.write_text(
        """<!DOCTYPE html>
<html lang="zh-Hant" class="b100-sb-kit">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>聖經難題 · Sidebar</title>
  <base target="contentFrame">
  <link rel="stylesheet" href="../css/b100_sidebar_kit.css?v=20261208s1c">
  <script src="../js/sidebar_shell_target_fallback.js"></script>
  <script src="../js/shell_nav.js"></script>
  <script src="../js/sidebar_behavior.js"></script>
  <script src="../js/b100_sidebar_chrome.js?v=20261208s1c"></script>
  <style>
    body { margin:0; padding:8px; background:var(--m-bg,#fff8eb); }
  </style>
</head>
<body class="b100-sb-kit sb-mod-qna">
  <div class="sb-kit-chrome" id="sbKitChrome">
    <a class="sb-kit-brand sb-kit-brand--qna" href="index.html" data-b100-nav="content">
      <span class="sb-kit-brand__zh">聖經難題</span>
      <span class="sb-kit-brand__en">Q&amp;A · QNA</span>
    </a>
    <div class="sb-kit-toolbar">
      <div class="sb-kit-search"><input id="sbKitSearch" type="search" placeholder="搜主題…" autocomplete="off" /></div>
      <button type="button" class="sb-kit-btn" id="sbKitCollapseAll">全收起</button>
    </div>
  </div>

  <details class="sb-kit-l1" data-zone="ask" data-sb-zone="ask">
    <summary>發問／難題入口<small class="en">Ask</small></summary>
    <a class="sb-kit-item" data-b100-nav="content" href="index.html?panel=ask"><strong>打開難題台</strong><small class="sb-kit-en">Main desk</small></a>
    <a class="sb-kit-item" data-b100-nav="content" href="index.html"><strong>總覽</strong><small class="sb-kit-en">Overview</small></a>
  </details>

  <details class="sb-kit-l1" data-zone="bank" data-sb-zone="bank">
    <summary>題庫／來源<small class="en">Sources</small></summary>
    <a class="sb-kit-item" data-b100-nav="content" href="index.html?panel=browse"><strong>瀏覽題庫</strong><small class="sb-kit-en">Browse</small></a>
    <a class="sb-kit-item" data-b100-nav="content" href="SOURCES_PLAN.md" target="_blank" rel="noopener"><strong>來源計畫（文檔）</strong><small class="sb-kit-en">Sources plan</small></a>
  </details>

  <script>if(window.B100SidebarChrome)B100SidebarChrome.bind({});</script>
</body>
</html>
""",
        encoding="utf-8",
    )
    print("qna: wrote thin sidebar")


def patch_modes_qna() -> None:
    p = ROOT / "config" / "modes.json"
    t = p.read_text(encoding="utf-8")
    old = '"sidebar": "about:blank"'
    # only qna block — replace first about:blank after qna carefully
    if "qna/sidebar_landing.html" in t:
        print("modes: qna already")
        return
    idx = t.find('"id": "qna"')
    if idx < 0:
        print("modes: qna id missing")
        return
    j = t.find(old, idx)
    if j < 0:
        print("modes: about:blank missing near qna")
        return
    t = t[:j] + '"sidebar": "qna/sidebar_landing.html"' + t[j + len(old) :]
    p.write_text(t, encoding="utf-8")
    print("modes: qna sidebar wired")


def patch_material() -> None:
    p = ROOT / "languages" / "index_cn.html"
    t = p.read_text(encoding="utf-8")
    if "b100_sidebar_kit.css" in t and "sb-kit-brand--material" in t:
        print("material: skip")
        return
    t = t.replace('<html lang="zh-CN">', '<html lang="zh-CN" class="b100-sb-kit">', 1)
    if "b100_sidebar_kit.css" not in t:
        t = t.replace(
            "  <base target=\"contentFrame\">",
            '  <base target="contentFrame">\n'
            '  <link rel="stylesheet" href="../css/b100_sidebar_kit.css?v=20261208s1c">\n'
            '  <script src="../js/sidebar_shell_target_fallback.js"></script>\n'
            '  <script src="../js/shell_nav.js"></script>\n'
            '  <script src="../js/sidebar_behavior.js"></script>\n'
            '  <script src="../js/b100_sidebar_chrome.js?v=20261208s1c"></script>',
            1,
        )
    t = t.replace("<body", '<body class="b100-sb-kit sb-mod-material"', 1)
    # zone attrs on major categories
    t = t.replace(
        '      <div class="course-category">\n        <h3 onclick="toggleCategory(\'ot-courses\')">',
        '      <div class="course-category" data-sb-zone="ot">\n        <h3 onclick="toggleCategory(\'ot-courses\')">',
        1,
    )
    t = t.replace(
        '      <div class="course-category">\n        <h3 onclick="toggleCategory(\'nt-courses\')">',
        '      <div class="course-category" data-sb-zone="nt">\n        <h3 onclick="toggleCategory(\'nt-courses\')">',
        1,
    )
    # T4 block - find Four Treasures
    if 'data-sb-zone="t4"' not in t:
        t = t.replace(
            "      <!-- T4 Four Treasures of Faith -->\n      <div class=\"course-category\">",
            '      <!-- T4 Four Treasures of Faith -->\n      <div class="course-category" data-sb-zone="t4">',
            1,
        )
    chrome = """  <div id="container">
      <div class="sb-kit-chrome" id="sbKitChrome">
        <a class="sb-kit-brand sb-kit-brand--material" href="t4_landing.html" data-b100-nav="content">
          <span class="sb-kit-brand__zh">教材與培訓</span>
          <span class="sb-kit-brand__en">Curriculum · MAT</span>
        </a>
        <div class="sb-kit-toolbar">
          <div class="sb-kit-search"><input id="sbKitSearch" type="search" placeholder="搜課／跑道…" autocomplete="off" /></div>
          <button type="button" class="sb-kit-btn" id="sbKitCollapseAll" onclick="document.querySelectorAll('.course-list').forEach(function(el){el.style.display='none'});">全收起</button>
        </div>
      </div>
"""
    if "sb-kit-brand--material" not in t and '  <div id="container">' in t:
        t = t.replace('  <div id="container">', chrome, 1)
    # style course-category heads with zone vars
    extra = """
    .sb-mod-material .course-category[data-sb-zone] > h3 {
      background: var(--z-soft) !important;
      color: var(--z-ink) !important;
      border-left: 4px solid var(--z-head);
      font-size: 11px; font-weight: 800; padding: 4px 6px;
    }
    .sb-mod-material .course-category[data-sb-zone] li a {
      display: block; padding: 1px 8px 1px 12px; font-size: 10px;
      border: 0; background: transparent;
    }
    .sb-mod-material .course-category[data-sb-zone] li:nth-child(odd) a {
      background: color-mix(in srgb, var(--z-soft) 65%, transparent);
    }
"""
    if ".sb-mod-material .course-category" not in t:
        t = t.replace("</style>", extra + "\n  </style>", 1)
    p.write_text(t, encoding="utf-8")
    print("material: patched")


def bump_church() -> None:
    p = ROOT / "church_ministry" / "sidebar_church_layout_v1.html"
    t = p.read_text(encoding="utf-8")
    t = t.replace("b100_sidebar_kit.css?v=20261208s1c", "b100_sidebar_kit.css?v=20261208s1d")
    t = t.replace("cm_zone_palette.css?v=20261016palette", "cm_zone_palette.css?v=20261208s1d")
    p.write_text(t, encoding="utf-8")
    print("church: cache bump")


def main() -> None:
    patch_study()
    patch_school()
    patch_ai()
    write_qna_sidebar()
    patch_modes_qna()
    patch_material()
    bump_church()
    print("DONE s1c hang")


if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
from pathlib import Path

p = Path(__file__).resolve().parents[1] / "languages" / "index_cn.html"
t = p.read_text(encoding="utf-8")

old_ot = (
    '      <!-- 舊約百步 OT100 -->\n'
    '      <details class="course-category sb-mat-l1 sb-kit-l1" data-sb-zone="ot" data-zone="ot">\n'
    '        <summary>📖 舊約百步 OT100 <small class="en">Old Testament</small></summary>\n'
    '        <a class="sb-kit-item" href="ot_landing.html" data-b100-nav="content">舊約導覽</a>'
)
new_ot = (
    '      <!-- 層1 · 聖經百步（OT+NT 為層2） -->\n'
    '      <details class="course-category sb-mat-l1 sb-kit-l1" data-sb-zone="ot" data-zone="steps">\n'
    '        <summary>📖 聖經百步 <small class="en">Bible 100 Steps</small></summary>\n'
    '        <a class="sb-kit-item" href="_landing/home.html" data-b100-nav="content">教材路線圖</a>\n'
    '        <details class="sb-mat-l2 sb-kit-l2" data-sb-zone="ot">\n'
    '        <summary>舊約百步 OT100</summary>\n'
    '        <a class="sb-kit-item" href="ot_landing.html" data-b100-nav="content">舊約導覽</a>'
)

if old_ot not in t:
    print("FAIL: OT header not found")
    raise SystemExit(1)
t = t.replace(old_ot, new_ot, 1)

# Fix broken appendix close leftover from prior patch
t = t.replace("</ul></details></li>\n        </ul>\n      </details>", "</ul></li>\n        </ul>\n      </details>")

# OT appendix h4 -> details
t = t.replace(
    '<h4 onclick="toggleCategory(\'ot-appendix\')" style="color: #007cba; font-size: 11px; margin: 0; padding: 4px 6px; background: #e8f4fd; border-radius: 3px; cursor: pointer;">📋 OT 附錄</h4>\n'
    '            <ul id="ot-appendix" class="course-list" style="display: none; padding-left: 12px;">',
    '<details class="sb-mat-l2 sb-kit-l2"><summary>📋 OT 附錄</summary>\n'
    '            <ul id="ot-appendix" class="course-list" style="padding-left: 12px;">',
)

# Close OT L2 before NT: change NT from L1 to L2 inside steps
old_nt = (
    '      </details>\n\n'
    '      <!-- 新約百步 NT100 -->\n'
    '      <details class="course-category sb-mat-l1 sb-kit-l1" data-sb-zone="nt" data-zone="nt">\n'
    '        <summary>📖 新約百步 NT100 <small class="en">New Testament</small></summary>\n'
    '        <a class="sb-kit-item" href="nt_landing.html" data-b100-nav="content">新約導覽</a>'
)
new_nt = (
    '      </details>\n\n'
    '        <details class="sb-mat-l2 sb-kit-l2" data-sb-zone="nt">\n'
    '        <summary>新約百步 NT100</summary>\n'
    '        <a class="sb-kit-item" href="nt_landing.html" data-b100-nav="content">新約導覽</a>'
)
if old_nt not in t:
    print("FAIL: NT bridge not found")
    raise SystemExit(1)
t = t.replace(old_nt, new_nt, 1)

t = t.replace(
    '<h4 onclick="toggleCategory(\'nt-appendix\')" style="color: #007cba; font-size: 11px; margin: 0; padding: 4px 6px; background: #e8f4fd; border-radius: 3px; cursor: pointer;">📋 NT 附錄</h4>\n'
    '            <ul id="nt-appendix" class="course-list" style="display: none; padding-left: 12px;">',
    '<details class="sb-mat-l2 sb-kit-l2"><summary>📋 NT 附錄</summary>\n'
    '            <ul id="nt-appendix" class="course-list" style="padding-left: 12px;">',
)

# After NT block, close steps L1 before T4
old_t4 = (
    '      </details>\n\n'
    '      <!-- T4 Four Treasures of Faith -->\n'
    '      <details class="course-category sb-mat-l1 sb-kit-l1" data-sb-zone="t4" data-zone="t4">\n'
    '        <summary>💎 信仰四寶 Treasures 4 <small class="en">Four Treasures</small></summary>'
)
new_t4 = (
    '      </details>\n'
    '      </details>\n\n'
    '      <!-- 層1 · 信仰四寶 -->\n'
    '      <details class="course-category sb-mat-l1 sb-kit-l1" data-sb-zone="t4" data-zone="t4">\n'
    '        <summary>💎 信仰四寶 <small class="en">Four Treasures</small></summary>'
)
if old_t4 not in t:
    print("FAIL: T4 bridge not found")
    # show nearby
    i = t.find("信仰四寶")
    print(repr(t[i - 120 : i + 80]))
    raise SystemExit(1)
t = t.replace(old_t4, new_t4, 1)

# Ensure nt-appendix closes with details if we opened details
if '<details class="sb-mat-l2 sb-kit-l2"><summary>📋 NT 附錄</summary>' in t:
    # common close pattern for nt appendix ul then li
    t = t.replace(
        '            </ul>\n          </li>\n        </ul>\n      </details>\n      </details>',
        '            </ul></details>\n          </li>\n        </ul>\n      </details>\n      </details>',
        1,
    )

p.write_text(t, encoding="utf-8")
print("OK material L1 coarsened to 百步 + 四寶")

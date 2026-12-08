#!/usr/bin/env python3
"""響應式守門：手機 390／平板 768／筆電 1280／桌機 1440。

用法：
  python tests/test_responsive_layout.py            # 靜態 + 瀏覽器量測
  python tests/test_responsive_layout.py --static   # 只跑靜態（未裝 Playwright 時）

瀏覽器量測需：pip install playwright && python -m playwright install chromium
未安裝時自動降級為只跑靜態並提示（不視為失敗）。
"""
from __future__ import annotations

import functools
import http.server
import re
import socketserver
import sys
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

VIEWPORTS = [
    ("手機", 390, 844, True),
    ("平板", 768, 1024, False),
    ("筆電", 1280, 800, False),
    ("桌機", 1440, 900, False),
]

LANDING_PAGES = [
    "languages/index_cn.html",
    "languages/t4_landing.html",
    "languages/t4_t1_landing.html",
    "languages/t4_t2_landing.html",
    "languages/t4_t3_landing.html",
    "languages/t4_t4_landing.html",
    *[f"languages/interactive/t4/T4-T1-L{i}.html" for i in range(1, 7)],
    *[f"languages/interactive/t4/T4-T2-L{i}.html" for i in range(1, 11)],
    *[f"languages/interactive/t4/T4-T3-L{i}.html" for i in range(1, 11)],
    *[f"languages/interactive/t4/T4-T4-L{i}.html" for i in range(1, 11)],
    "help/tools-overview.html",
    "help/device_check.html",
]

failures: list[str] = []


def check(cond: bool, msg: str) -> None:
    print(("  OK   " if cond else "  FAIL ") + msg)
    if not cond:
        failures.append(msg)


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8", errors="replace")


def static_checks() -> None:
    print("[靜態] 殼與 landing 的響應式關鍵碼")
    shell = read("index.html")
    mobile = re.search(r"@media\s*\(max-width:\s*1023px\)(.*?)@media\s*\(min-width:\s*1024px\)", shell, re.S)
    check(mobile is not None, "index.html 有窄屏 (max-width:1023px) 與桌面 (min-width:1024px) 兩段")
    if mobile:
        block = mobile.group(1)
        check("table.layout > tbody" in block, "窄屏段含 table.layout > tbody（防右欄只剩七成寬）")
        check(re.search(r"td\.left\s*\{[^}]*display:\s*none\s*!important", block) is not None,
              "窄屏段側欄關閉時 td.left display:none")
        check("sidebar-mobile-open" in block, "窄屏段保留 .sidebar-mobile-open 抽屜")
        check("sidebar-toggle-btn" in block, "窄屏段保留 ☰ 側欄按鈕規則")
    check(re.search(r"table\.layout > tbody\s*\{[^}]*table-row-group", shell) is not None,
          "桌面段還原 tbody 為 table-row-group")
    check("hubQuickStartBanner" in shell and "function measureStackHeight" in shell,
          "measureStackHeight 計入快速入口橫幅")
    check('name="viewport"' in shell, "index.html 有 viewport meta")
    check(("20261208c8" in shell or "20261208c7" in shell or "20261208c6" in shell or "20261208c5" in shell or "20261208c4" in shell or "20261208c3" in shell or "20261208c2" in shell or "20261208c1" in shell or "20261208b1" in shell
           or "20261208fix1" in shell)
          and "service-worker" in shell.lower(),
          "殼含版戳與 service-worker 清快取邏輯")
    check("data-top2" in shell,
          "殼區分介面語／教材語言，頂2 鎖定 data-top2 A/B/C")
    check("setAttribute('data-top2', 'C')" in shell or 'setAttribute("data-top2", "C")' in shell,
          "Q&A 頂2 C 型規則存在")
    check("history.replaceState" in shell, "雲端版戳改用 replaceState（少硬跳）")

    for rel in LANDING_PAGES:
        p = ROOT / rel
        if not p.exists():
            check(False, f"{rel} 存在")
            continue
        check('name="viewport"' in read(rel), f"{rel} 有 viewport meta")

    t4 = read("languages/t4_landing.html")
    check(len(re.findall(r"<details[^>]*\bopen\b", t4)) >= 4, "t4_landing 軸線 4 柱預設展開")
    check('id="pillarsToggle"' in t4, "t4_landing 有全部收合／展開按鈕")


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):  # noqa: D401
        pass


def start_server() -> tuple[socketserver.TCPServer, str]:
    handler = functools.partial(_QuietHandler, directory=str(ROOT))
    srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), handler)
    srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f"http://127.0.0.1:{srv.server_address[1]}"


SHELL_METRICS_JS = """() => {
  const vw = document.documentElement.clientWidth;
  const r = el => el ? el.getBoundingClientRect() : null;
  const cf = r(document.getElementById('contentFrame'));
  const left = document.querySelector('td.left');
  const ls = left ? getComputedStyle(left) : null;
  const tw = r(document.getElementById('topWrap'));
  const qb = document.getElementById('hubQuickStartBanner');
  let headerBottom = tw ? tw.bottom : 0;
  if (qb) { const s = getComputedStyle(qb); if (s.display !== 'none' && s.visibility !== 'hidden') headerBottom = Math.max(headerBottom, qb.getBoundingClientRect().bottom); }
  return {
    vw,
    scrollW: document.documentElement.scrollWidth,
    cfW: cf ? cf.width : 0,
    cfTop: cf ? cf.top : 0,
    cfH: cf ? cf.height : 0,
    headerBottom,
    leftVisible: !!(ls && ls.display !== 'none' && left.getBoundingClientRect().width > 0),
    leftW: left ? left.getBoundingClientRect().width : 0,
  };
}"""

PAGE_METRICS_JS = """() => ({
  vw: document.documentElement.clientWidth,
  scrollW: Math.max(document.documentElement.scrollWidth, document.body ? document.body.scrollWidth : 0),
})"""


def browser_checks(base: str) -> None:
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        try:
            for label, w, h, mobile in VIEWPORTS:
                print(f"[瀏覽器] {label} {w}x{h}")
                ctx = browser.new_context(viewport={"width": w, "height": h},
                                          is_mobile=mobile, has_touch=mobile)
                page = ctx.new_page()
                page.goto(f"{base}/index.html", wait_until="load")
                page.wait_for_timeout(1200)
                m = page.evaluate(SHELL_METRICS_JS)
                check(m["scrollW"] <= m["vw"] + 1, f"殼 {w}px 無橫向溢出（{m['scrollW']} ≤ {m['vw']}）")
                check(m["cfTop"] >= m["headerBottom"] - 1,
                      f"殼 {w}px 內容不被頂欄蓋住（iframe top {m['cfTop']:.0f} ≥ 頂欄底 {m['headerBottom']:.0f}）")
                check(m["cfH"] >= 200, f"殼 {w}px 內容區高度足夠（{m['cfH']:.0f}px）")
                if w < 1024:
                    check(not m["leftVisible"], f"殼 {w}px 側欄預設收起（手機／平板抽屜）")
                    check(m["cfW"] >= m["vw"] - 2, f"殼 {w}px 右欄滿寬（{m['cfW']:.0f}/{m['vw']}）")
                    btn = page.query_selector("#btnSidebarToggle")
                    if btn and btn.is_visible():
                        btn.click()
                        page.wait_for_timeout(400)
                        o = page.evaluate(SHELL_METRICS_JS)
                        check(o["leftVisible"], f"殼 {w}px ☰ 可打開側欄抽屜")
                        btn.click()
                        page.wait_for_timeout(400)
                    else:
                        check(False, f"殼 {w}px 有可見的 ☰ 側欄按鈕")
                    mode_count = page.evaluate(
                        "() => document.querySelectorAll('#modeButtonsHost .mode-btn').length"
                    )
                    check(mode_count >= 3, f"殼 {w}px 頂欄模式鈕可選（{mode_count}）")
                else:
                    check(m["leftVisible"], f"殼 {w}px 側欄常駐顯示")
                    check(m["cfW"] >= m["vw"] * 0.55, f"殼 {w}px 右欄寬度合理（{m['cfW']:.0f}/{m['vw']}）")

                for rel in LANDING_PAGES:
                    if not (ROOT / rel).exists():
                        continue
                    page.goto(f"{base}/{rel}", wait_until="load")
                    page.wait_for_timeout(300)
                    pm = page.evaluate(PAGE_METRICS_JS)
                    check(pm["scrollW"] <= pm["vw"] + 1,
                          f"{rel} {w}px 無橫向溢出（{pm['scrollW']} ≤ {pm['vw']}）")
                ctx.close()
        finally:
            browser.close()


def main() -> int:
    static_only = "--static" in sys.argv
    static_checks()
    if static_only:
        print("（--static：略過瀏覽器量測）")
    elif sync_playwright is None:
        print("WARN 未安裝 Playwright，只跑靜態。安裝：pip install playwright && python -m playwright install chromium")
    else:
        srv, base = start_server()
        try:
            browser_checks(base)
        finally:
            srv.shutdown()

    if failures:
        print(f"\n響應式守門失敗 {len(failures)} 項：")
        for f in failures:
            print("  - " + f)
        return 1
    print("\n響應式守門全部通過。")
    return 0


if __name__ == "__main__":
    sys.exit(main())

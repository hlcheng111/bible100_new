# -*- coding: utf-8 -*-
"""V2.2.1 chrome UX checks: dropdowns visible, hero collapses, 390 tabs all in view."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = [
    ROOT / "languages/interactive/t4/T4-T1-L1.html",
    ROOT / "languages/interactive/t4/T4-T1-L2.html",
    ROOT / "languages/interactive/t4/T4-T1-L3.html",
]


def main() -> int:
    from playwright.sync_api import sync_playwright

    fails = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for page_path in PAGES:
            url = page_path.as_uri()
            for width, height, label in ((1280, 800, "desk"), (390, 844, "phone")):
                page = browser.new_page(viewport={"width": width, "height": height})
                page.goto(url, wait_until="domcontentloaded")
                page.wait_for_timeout(250)

                # 1) dropdowns open with height
                for sel in ("#lessonPicker", ".b100-v21-more"):
                    page.locator(f"{sel} > summary").first.click()
                    page.wait_for_timeout(120)
                    box = page.evaluate(
                        """(rootSel) => {
                          const root = document.querySelector(rootSel);
                          if (!root || !root.open) return { open: false, h: 0 };
                          const panel = root.querySelector('.b100-v21-lesson-panel, .b100-v21-more-panel');
                          if (!panel) return { open: true, h: 0 };
                          const r = panel.getBoundingClientRect();
                          const cs = getComputedStyle(panel);
                          return {
                            open: true,
                            h: r.height,
                            visible: cs.visibility !== 'hidden' && cs.display !== 'none' && r.height > 0,
                            top: r.top
                          };
                        }""",
                        sel,
                    )
                    if not box.get("open") or box.get("h", 0) <= 60 or not box.get("visible"):
                        fails.append(f"{page_path.name}@{label} {sel} dropdown fail: {box}")
                    page.locator("body").click(position={"x": 5, "y": 5})
                    page.wait_for_timeout(80)

                # 2) child tab hides hero
                page.locator('.tab-btn[data-tab="child"]').first.click()
                page.wait_for_timeout(150)
                hero = page.evaluate(
                    """() => {
                      const h = document.querySelector('.b100-v21-hero');
                      if (!h) return { missing: true };
                      const r = h.getBoundingClientRect();
                      const cs = getComputedStyle(h);
                      return {
                        display: cs.display,
                        h: r.height,
                        bodyTab: document.body.getAttribute('data-active-tab')
                      };
                    }"""
                )
                if hero.get("display") != "none" and hero.get("h", 1) > 2:
                    fails.append(f"{page_path.name}@{label} hero still visible on child: {hero}")
                if hero.get("bodyTab") != "child":
                    fails.append(f"{page_path.name}@{label} data-active-tab != child: {hero}")

                # 3) phone: all 5 tabs within viewport
                if width == 390:
                    rights = page.evaluate(
                        """() => Array.from(document.querySelectorAll('.tab-btn[data-tab]')).map(el => {
                          const r = el.getBoundingClientRect();
                          return { tab: el.getAttribute('data-tab'), right: r.right, left: r.left, w: r.width };
                        })"""
                    )
                    if len(rights) < 5:
                        fails.append(f"{page_path.name}@phone tab count {len(rights)}")
                    for t in rights:
                        if t["right"] > 390 + 1 or t["left"] < -1 or t["w"] < 8:
                            fails.append(f"{page_path.name}@phone tab clipped: {t}")

                page.close()
        browser.close()

    if fails:
        print("FAIL")
        for f in fails:
            print(" -", f)
        return 1
    print("PASS V2.2.1 chrome checks on L1/L2/L3 (1280 + 390)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

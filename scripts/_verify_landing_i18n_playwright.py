# -*- coding: utf-8 -*-
"""Verify 5 T4 landing pages truly switch EN/VI/ID core copy (file://)."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = [
    (ROOT / "languages/t4_landing.html", "hub", "A complete disciple-making pathway", "Một lộ trình môn đồ hoàn chỉnh", "Jalur pemuridan yang utuh"),
    (ROOT / "languages/t4_t1_landing.html", "t1", "No need to become a polished speaker first", "Không cần vội thành diễn giả", "Tidak perlu buru-buru jadi orator"),
    (ROOT / "languages/t4_t2_landing.html", "t2", "Stuck in prayer is normal", "Cầu nguyện bí là bình thường", "Doa macet itu biasa"),
    (ROOT / "languages/t4_t3_landing.html", "t3", 'At each stop, say “I believe” again', 'Mỗi trạm, nói lại “Tôi tin”', 'Di tiap stasiun, ucapkan lagi “Aku percaya”'),
    (ROOT / "languages/t4_t4_landing.html", "t4", "Stand firm in the Lord, put on Christ", "Đứng vững trong Chúa, mặc lấy Đấng Christ", "Berdiri teguh di Tuhan, kenakan Kristus"),
]


def main() -> int:
    from playwright.sync_api import sync_playwright

    fails: list[str] = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for path, key, en_h1, vi_h1, id_h1 in PAGES:
            for width, height, label in ((1280, 800, "desk"), (390, 844, "phone")):
                page = browser.new_page(viewport={"width": width, "height": height})
                page_errors: list[str] = []
                page.on("pageerror", lambda err: page_errors.append(str(err)))
                page.goto(path.as_uri(), wait_until="domcontentloaded")
                page.wait_for_timeout(200)

                for lang, needle in (("en", en_h1), ("vi", vi_h1), ("id", id_h1)):
                    btn = page.locator(f'.b100-t4-sticky-langs button[data-lang="{lang}"]')
                    if btn.count() == 0:
                        fails.append(f"{path.name}@{label} missing lang btn {lang}")
                        continue
                    btn.first.click()
                    page.wait_for_timeout(150)
                    h1 = page.locator("h1").first.inner_text()
                    if needle[:18] not in h1 and needle not in h1:
                        fails.append(f"{path.name}@{label} {lang} h1 miss '{needle[:40]}' got '{h1[:60]}'")

                    # reading summary foreign label on pillar pages
                    if key != "hub":
                        summ = page.evaluate(
                            """() => {
                              const s = document.querySelector('details.b100-reading > summary span:not(.b100r-meta)');
                              return s ? s.textContent.trim() : '';
                            }"""
                        )
                        if summ and "Chinese source" not in summ and "Bản gốc" not in summ and "Bacaan sumber" not in summ and "中文原稿" not in summ:
                            # allow if reading block absent
                            if "本柱導讀" in summ or "Pillar Reading" in summ:
                                fails.append(f"{path.name}@{label} {lang} reading summary still Chinese-primary: {summ[:50]}")

                    ov = page.evaluate(
                        """() => {
                          const iw = window.innerWidth;
                          const sw = document.documentElement.scrollWidth;
                          return { overflow: sw > iw + 1, iw, sw };
                        }"""
                    )
                    if ov["overflow"]:
                        fails.append(f"{path.name}@{label} {lang} overflow sw={ov['sw']} iw={ov['iw']}")

                if page_errors:
                    fails.append(f"{path.name}@{label} pageerror: {' | '.join(page_errors[:2])}")
                page.close()
        browser.close()

    if fails:
        print("FAIL")
        for f in fails:
            print(" -", f)
        return 1
    print("PASS landing i18n EN/VI/ID on 5 pages (1280 + 390), 0 pageerror, no overflow")
    return 0


if __name__ == "__main__":
    sys.exit(main())

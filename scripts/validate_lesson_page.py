#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gate 2 — lesson HTML DOM / behaviour checks (Wave 0+).

Usage:
  python scripts/validate_lesson_page.py --file languages/interactive/t4/T4-T1-L1.html

Exit 0 only when all gates PASS.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

CJK_RE = re.compile(r"[\u4e00-\u9fff]")
ENGINEER_BLACKLIST = [
    "study pack",
    "母稿",
    "注入",
    "系統自我體檢",
    "金標",
    "SVG 動態",
    "實驗原型",
]
EXTERNAL_IMG_HOSTS = (
    "i.ytimg.com",
    "blmcss.edu.hk",
    "morelandchristianchurch",
    "pinimg.com",
    "bing.com/th",
)


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def gate_static(html: str, rel: str) -> list[tuple[str, bool, str]]:
    results: list[tuple[str, bool, str]] = []

    # Gate 6: no third-party image URLs in page source
    bad_hosts = [h for h in EXTERNAL_IMG_HOSTS if h in html]
    ext_img = re.findall(
        r"""(?:src|href)\s*=\s*["'](https?://[^"']+\.(?:png|jpg|jpeg|gif|webp|svg)[^"']*)["']""",
        html,
        flags=re.I,
    )
    ext_img += re.findall(r"https?://[^\s\"']+\.(?:png|jpg|jpeg|gif|webp)", html, flags=re.I)
    # also catch EXTERNAL_IMG_URLS arrays
    if "EXTERNAL_IMG_URLS" in html and re.search(r"EXTERNAL_IMG_URLS\s*=\s*\[[^\]]+https?", html, re.S):
        bad_hosts.append("EXTERNAL_IMG_URLS")
    ok6 = not bad_hosts and not any(
        not u.startswith("../../") and "://" in u for u in ext_img
    )
    # refine: allow only if no http image urls at all
    http_imgs = [u for u in ext_img if u.startswith("http")]
    ok6 = len(http_imgs) == 0 and "EXTERNAL_IMG_URLS" not in html
    results.append(
        (
            "Gate6 external images",
            ok6,
            "ok" if ok6 else f"http images or EXTERNAL_IMG_URLS present: {http_imgs[:5] or bad_hosts}",
        )
    )

    # Gate 5 static: engineer jargon in source that is not inside comments-only — soft check
    # Prefer Playwright visible text; static flags obvious stdMotherHint / 母稿 labels
    jargon_hits = []
    for w in ENGINEER_BLACKLIST:
        if w in html and w == "母稿":
            # allow inside HTML comments / this validator docs only — flag visible-ish ids
            if "stdMotherHint" in html or ">母稿<" in html or "母稿正文" in html:
                jargon_hits.append(w)
        elif w.lower() in html.lower() and w != "母稿":
            # self-check bar text is ok if hidden by thin shell; still flag if not using thin shell hide
            if w in ("系統自我體檢",) and "t4_thin_shell" in html:
                continue
            if w in html:
                jargon_hits.append(w)
    # 不致滅亡 SSOT
    verse_ok = "不致滅亡" not in html
    results.append(
        (
            "Gate5 jargon/verse SSOT (static)",
            verse_ok and "母稿" not in html.replace("data-b100-mother", ""),
            "ok"
            if verse_ok and "母稿" not in html.replace("data-b100-mother", "")
            else f"verse_ok={verse_ok}; jargon/母稿 issues; hits={jargon_hits}",
        )
    )

    # Thin shell linked
    shell_ok = "shared/t4_thin_shell.js" in html and "shared/t4_thin_shell.css" in html
    results.append(("Gate shell linked", shell_ok, "ok" if shell_ok else "missing t4_thin_shell.* link"))

    # data-b100-mother present for long Chinese
    mother_ok = "data-b100-mother" in html
    results.append(("Gate mother markers", mother_ok, "ok" if mother_ok else "no data-b100-mother"))

    # ABC warning for L1
    if "T4-T1-L1" in rel or "T4-T1-L1" in html:
        abc_ok = ("L1 不強迫決志" in html or "正式陪談在 L4" in html) and "ABC" in html
        results.append(("Gate L1 ABC warning", abc_ok, "ok" if abc_ok else "missing L1→L4 decision warning"))

    # Theology not claiming 9 hard-wired onto John 3:16 alone
    theo_ok = "THEOLOGY_9" not in html
    results.append(("Gate theology list", theo_ok, "ok" if theo_ok else "THEOLOGY_9 still present — converge to 5"))

    return results


def gate_playwright(file_path: Path) -> list[tuple[str, bool, str]]:
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:
        return [("Gate Playwright suite", False, f"Playwright unavailable: {e}")]

    uri = file_path.resolve().as_uri()
    out: list[tuple[str, bool, str]] = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 390, "height": 844})
        errors: list[str] = []
        page.on("pageerror", lambda err: errors.append(str(err)))
        page.goto(uri, wait_until="domcontentloaded", timeout=60000)

        # Gate1: no pageerror
        out.append(("Gate1 no pageerror", len(errors) == 0, "ok" if not errors else "; ".join(errors[:3])))

        # Gate2: empty feature containers (common ids)
        empty_bad = page.evaluate(
            """() => {
              const ids = ['gallery-cover','external-url-list'];
              const bad = [];
              for (const id of ids) {
                const el = document.getElementById(id);
                if (!el) continue;
                const visible = !!(el.offsetWidth || el.offsetHeight || el.getClientRects().length);
                const text = (el.innerText || '').trim();
                const hasChild = el.children.length > 0;
                if (visible && !text && !hasChild) bad.push(id);
                // external-url-list should not exist or be empty hidden
                if (id === 'external-url-list' && el.children.length > 0) bad.push('external-url-list-has-links');
              }
              return bad;
            }"""
        )
        out.append(("Gate2 empty shells", len(empty_bad) == 0, "ok" if not empty_bad else str(empty_bad)))

        # Gate4: debug bar hidden without ?debug=1
        dbg_hidden = page.evaluate(
            """() => {
              const el = document.getElementById('self-check-bar') || document.querySelector('.diag-bar');
              if (!el) return true;
              const st = getComputedStyle(el);
              return st.display === 'none' || st.visibility === 'hidden';
            }"""
        )
        out.append(("Gate4 debug hidden", bool(dbg_hidden), "ok" if dbg_hidden else "self-check-bar visible"))

        # Switch to EN if lang strip exists
        en_btn = page.locator('#b100-lang-strip button[data-lang="en"]')
        if en_btn.count():
            en_btn.first.click()
            page.wait_for_timeout(200)

        def cjk_ratio_for_layer(layer_id: str | None) -> float:
            return page.evaluate(
                """(layerId) => {
                  if (layerId && layerId !== 'standard') {
                    const btn = document.querySelector(`#layer-tabbar [data-t="${layerId}"]`);
                    if (btn) btn.click();
                  } else if (layerId === 'standard') {
                    const btn = document.querySelector(`#layer-tabbar [data-t="standard"]`);
                    if (btn) btn.click();
                  }
                  function isShown(el) {
                    // Chromium reports display of children inside display:none as their own
                    // cascaded value (e.g. block), so walk ancestors.
                    let cur = el;
                    while (cur && cur.nodeType === 1) {
                      const st = getComputedStyle(cur);
                      if (st.display === 'none' || st.visibility === 'hidden') return false;
                      if (parseFloat(st.opacity || '1') === 0) return false;
                      cur = cur.parentElement;
                    }
                    return true;
                  }
                  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
                  let visible = '';
                  while (walker.nextNode()) {
                    const n = walker.currentNode;
                    const el = n.parentElement;
                    if (!el) continue;
                    const tag = el.closest('script,style,noscript,template');
                    if (tag) continue;
                    // skip closed details content
                    const det = el.closest('details');
                    if (det && !det.open && !el.closest('summary')) continue;
                    if (!isShown(el)) continue;
                    visible += n.textContent || '';
                  }
                  const chars = visible.replace(/\\s+/g, '');
                  if (!chars.length) return 0;
                  const cjk = (chars.match(/[\\u4e00-\\u9fff]/g) || []).length;
                  return cjk / chars.length;
                }""",
                layer_id,
            )

        ratios = {}
        for lid in ("standard", "child", "advance", "appendix"):
            ratios[lid] = float(cjk_ratio_for_layer(lid))
        bad_r = {k: round(v, 4) for k, v in ratios.items() if v >= 0.05}
        out.append(
            (
                "Gate3 EN CJK <5%",
                len(bad_r) == 0,
                "ok" if not bad_r else f"ratios={ {k: round(v,3) for k,v in ratios.items()} }",
            )
        )

        # Visible jargon
        vis = page.evaluate(
            """() => {
              const ban = ['母稿','study pack','注入','系統自我體檢'];
              const t = document.body.innerText || '';
              // ignore hidden
              return ban.filter(b => t.includes(b));
            }"""
        )
        # If debug bar hidden, 系統自我體檢 might still be in textContent of display:none — innerText should skip
        out.append(("Gate5 visible jargon", len(vis) == 0, "ok" if not vis else f"visible={vis}"))

        # Horizontal overflow at 390
        overflow = page.evaluate("() => document.documentElement.scrollWidth <= document.documentElement.clientWidth + 1")
        out.append(("Gate7 no h-scroll 390", bool(overflow), "ok" if overflow else "horizontal overflow"))

        # External links target
        bad_links = page.evaluate(
            """() => {
              const bad = [];
              document.querySelectorAll('a[href^="http"]').forEach(a => {
                if (a.target !== '_blank') bad.push(a.href.slice(0, 80));
              });
              return bad.slice(0, 5);
            }"""
        )
        out.append(("Gate8 external target=_blank", len(bad_links) == 0, "ok" if not bad_links else str(bad_links)))

        browser.close()
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", required=True, help="Lesson HTML path relative to repo root or absolute")
    ap.add_argument("--static-only", action="store_true")
    args = ap.parse_args()
    path = Path(args.file)
    if not path.is_absolute():
        path = ROOT / path
    if not path.exists():
        print(f"FAIL file missing: {path}", file=sys.stderr)
        return 2

    html = _read(path)
    rel = str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path)
    results = gate_static(html, rel)
    if not args.static_only:
        results.extend(gate_playwright(path))

    # Deduplicate by name keeping last
    merged: dict[str, tuple[bool, str]] = {}
    for name, ok, detail in results:
        merged[name] = (ok, detail)

    print(f"== validate_lesson_page: {rel}")
    fails = 0
    for name, (ok, detail) in merged.items():
        mark = "PASS" if ok else "FAIL"
        if not ok:
            fails += 1
        print(f"  [{mark}] {name} — {detail}")
    total = len(merged)
    passed = total - fails
    print(f"SUMMARY {passed}/{total} PASS, {fails}/{total} FAIL")
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())

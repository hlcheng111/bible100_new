# -*- coding: utf-8 -*-
"""
Bible100 Lesson Page Quality Gate (Gate 2: Playwright 8-Point Offline file:// Inspector)

Checks any T4 interactive lesson HTML opened directly via file:// for:
  1. NO_DEAD_BUTTONS         - Zero pageerrors; Hero audio/video toggles, tabs, and child star score work cleanly
  2. NO_EMPTY_CONTAINERS     - No empty gallery/slot containers; local <img> paths exist and load cleanly
  3. FOREIGN_ZH_LEAK         - When switched to EN, visible Chinese chars < 5% on standard/child/advance/appendix
  4. MOBILE_NO_OVERFLOW      - Zero horizontal overflow across 390x844 and 1280x800 across all tabs/langs
  5. NO_DEBUG_OR_JARGON      - Light background, #self-check-bar hidden, zero engineering jargon or Scripture typos
  6. NO_EXTERNAL_IMG_OR_FETCH- Zero external image URLs (http/https) and zero fetch() calls in scripts
  7. SINGLE_QUIZ             - At most one visible quiz block per tab (no two competing quiz engines)
  8. EXTERNAL_LINKS_NEW_TAB  - All http(s) <a> links have target="_blank" and rel="noopener"

Usage:
  python scripts/validate_lesson_page.py --file languages/interactive/t4/T4-T1-L1.html
  python scripts/validate_lesson_page.py --file languages/interactive/t4/T4-T1-L1.html --json-out report.json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    print("[ERR] Playwright is required. Install with: pip install playwright && python -m playwright install chromium")
    raise SystemExit(2)


EXTERNAL_IMAGE_CDN_HINTS = (
    "i.ytimg.com",
    "images.unsplash.com",
    "upload.wikimedia.org",
    "googleusercontent.com",
    "picsum.photos",
    "blmcss.edu.hk",
    "morelandchristianchurch.org.au",
)

IMAGE_EXT_RE = re.compile(r"\.(?:png|jpe?g|webp|gif|svg)(?:\?.*)?$", re.I)

JARGON_PATTERNS = [
    ("study pack", re.compile(r"\bstudy[\s_]?pack\b", re.I)),
    ("注入", re.compile(r"注入")),
    ("母稿", re.compile(r"母稿")),
    ("B100-READING", re.compile(r"B100-READING")),
    ("TODO/FIXME", re.compile(r"\b(?:TODO|FIXME)\s*:", re.I)),
]

TYPO_PATTERNS = [
    ("不致滅亡", re.compile(r"不致滅亡")),
    ("儆醒", re.compile(r"儆醒")),
    ("阿門", re.compile(r"阿門")),
    ("衪", re.compile(r"衪")),
]

META_NOTE_CONTEXT_RE = re.compile(r"偶作|坊間|印本|待校對|原教材")


VISIBLE_TEXT_WALKER_JS = """() => {
  function isHidden(el) {
    if (!el) return true;
    if (el.hasAttribute('hidden')) return true;
    const st = getComputedStyle(el);
    if (st.display === 'none' || st.visibility === 'hidden' || parseFloat(st.opacity) === 0) return true;
    return false;
  }
  function isInsideClosedDetails(node) {
    let cur = node.parentElement;
    while (cur) {
      if (cur.tagName === 'DETAILS' && !cur.open) {
        // Allow <summary> text of a closed <details>, hide everything else inside
        let p = node.parentElement;
        let inSummary = false;
        while (p && p !== cur) {
          if (p.tagName === 'SUMMARY') { inSummary = true; break; }
          p = p.parentElement;
        }
        if (!inSummary) return true;
      }
      cur = cur.parentElement;
    }
    return false;
  }
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, {
    acceptNode(node) {
      if (!node.nodeValue || !node.nodeValue.trim()) return NodeFilter.FILTER_REJECT;
      const parent = node.parentElement;
      if (!parent) return NodeFilter.FILTER_REJECT;
      if (['SCRIPT', 'STYLE', 'NOSCRIPT', 'TEMPLATE'].includes(parent.tagName)) return NodeFilter.FILTER_REJECT;
      if (parent.closest('.lang-btn, [data-lang-exempt], #self-check-bar, .diag-bar')) return NodeFilter.FILTER_REJECT;
      if (isInsideClosedDetails(node)) return NodeFilter.FILTER_REJECT;
      let cur = parent;
      while (cur && cur !== document.body) {
        if (isHidden(cur)) return NodeFilter.FILTER_REJECT;
        cur = cur.parentElement;
      }
      return NodeFilter.FILTER_ACCEPT;
    }
  });
  const chunks = [];
  let n;
  while ((n = walker.nextNode())) {
    chunks.push(n.nodeValue.trim());
  }
  return chunks;
}"""


def count_cjk_ratio(chunks: list[str]) -> tuple[int, int, float, list[str]]:
    cjk_count = 0
    total_non_ws = 0
    leaked_samples = []
    for chunk in chunks:
        non_ws = re.sub(r"\s+", "", chunk)
        total_non_ws += len(non_ws)
        cjk_hits = re.findall(r"[\u4e00-\u9fff]", non_ws)
        if cjk_hits:
            cjk_count += len(cjk_hits)
            if len(leaked_samples) < 4:
                leaked_samples.append(chunk[:60])
    pct = (cjk_count / total_non_ws * 100.0) if total_non_ws > 0 else 0.0
    return cjk_count, total_non_ws, pct, leaked_samples


def discover_tabs(page) -> list[dict]:
    """Discover tabs for either 5-tab V2/hybrid pages or parity switchLayer pages."""
    tabs = page.evaluate("""() => {
      const fiveTabs = Array.from(document.querySelectorAll('.tab-btn[data-tab]'));
      if (fiveTabs.length) {
        return fiveTabs.map(el => ({
          kind: 'five',
          id: el.getAttribute('data-tab'),
          label: el.innerText.trim(),
          selector: `.tab-btn[data-tab="${el.getAttribute('data-tab')}"]`
        }));
      }
      const parityTabs = Array.from(document.querySelectorAll('[data-t]'));
      if (parityTabs.length) {
        return parityTabs.map(el => ({
          kind: 'parity',
          id: el.getAttribute('data-t'),
          label: el.innerText.trim(),
          selector: `[data-t="${el.getAttribute('data-t')}"]`
        }));
      }
      return [];
    }""")
    return tabs


def activate_tab(page, tab: dict) -> None:
    page.locator(tab["selector"]).first.click()
    page.wait_for_timeout(120)


def check_gate_1_buttons(page, tabs: list[dict], page_errors: list[str]) -> tuple[bool, list[str]]:
    issues = []
    if page_errors:
        issues.append(f"JS pageerror ({len(page_errors)}): " + " | ".join(page_errors[:3]))

    # Hero media buttons (#btnVideoToggle, #btnAudioToggle)
    for btn_id in ("#btnVideoToggle", "#btnAudioToggle"):
        loc = page.locator(btn_id)
        if loc.count() > 0 and loc.first.is_visible():
            before = page.evaluate("""(sel) => {
              const dr = document.getElementById('mediaDrawer');
              const sr = document.getElementById('shortPackRead');
              const mh = document.getElementById('mediaHint');
              const btn = document.querySelector(sel);
              return {
                drawerHidden: dr ? dr.hidden : null,
                drawerHtml: dr ? dr.innerHTML : '',
                shortRead: sr ? sr.innerText : '',
                mediaHint: mh ? mh.innerText : '',
                btnClass: btn ? btn.className : '',
                ariaExp: btn ? btn.getAttribute('aria-expanded') : null
              };
            }""", btn_id)
            loc.first.click()
            page.wait_for_timeout(150)
            after = page.evaluate("""(sel) => {
              const dr = document.getElementById('mediaDrawer');
              const sr = document.getElementById('shortPackRead');
              const mh = document.getElementById('mediaHint');
              const btn = document.querySelector(sel);
              return {
                drawerHidden: dr ? dr.hidden : null,
                drawerHtml: dr ? dr.innerHTML : '',
                shortRead: sr ? sr.innerText : '',
                mediaHint: mh ? mh.innerText : '',
                btnClass: btn ? btn.className : '',
                ariaExp: btn ? btn.getAttribute('aria-expanded') : null
              };
            }""", btn_id)
            drawer_changed = (before["drawerHidden"] != after["drawerHidden"]) or (before["drawerHtml"] != after["drawerHtml"])
            short_changed = before["shortRead"] != after["shortRead"]
            any_changed = drawer_changed or (before["mediaHint"] != after["mediaHint"]) or (before["btnClass"] != after["btnClass"]) or (before["ariaExp"] != after["ariaExp"])
            if not any_changed and not short_changed:
                issues.append(f"{btn_id} 點擊後無任何介面反應（死鈕）")
            elif short_changed and not drawer_changed and after["drawerHidden"] is True:
                issues.append(f"{btn_id} 點擊後未展開 #mediaDrawer，反而將文字誤塞進 #shortPackRead")

    # Tab switching check
    for tab in tabs:
        activate_tab(page, tab)
        active_ok = page.evaluate("""(sel) => {
          const el = document.querySelector(sel);
          return el ? el.classList.contains('active') : false;
        }""", tab["selector"])
        if not active_ok:
            issues.append(f"分頁鈕 {tab['selector']} 點擊後未切換 active 狀態")

    # Child star score check (#childStarScore)
    child_tab = next((t for t in tabs if t["id"] == "child"), None)
    if child_tab:
        activate_tab(page, child_tab)
        star_info = page.evaluate("""() => {
          const el = document.getElementById('childStarScore');
          if (!el) return { exists: false };
          const box = document.getElementById('childStarsBox');
          const btns = box ? box.querySelectorAll('button, [role="button"], input[type="checkbox"]') : [];
          return { exists: true, text: el.innerText.trim(), interactiveCount: btns.length };
        }""")
        if star_info.get("exists"):
            initial_text = star_info["text"]
            if star_info["interactiveCount"] > 0:
                page.evaluate("""() => {
                  const box = document.getElementById('childStarsBox');
                  const btn = box.querySelector('button, [role="button"], input[type="checkbox"]');
                  if (btn) btn.click();
                }""")
                page.wait_for_timeout(120)
            after_text = page.evaluate("() => (document.getElementById('childStarScore')?.innerText || '').trim()")
            if not initial_text and not after_text:
                issues.append("#childStarScore 存在但初始為空白且互動後仍無計分文字")
            elif star_info["interactiveCount"] > 0 and initial_text == after_text:
                issues.append("#childStarScore 點擊互動後計分文字未更新")
            if star_info["interactiveCount"] > 0:
                # Restore checkbox state so page state remains clean
                page.evaluate("""() => {
                  const box = document.getElementById('childStarsBox');
                  const btn = box.querySelector('button, [role="button"], input[type="checkbox"]');
                  if (btn) btn.click();
                }""")
                page.wait_for_timeout(80)

    # Reset back to standard tab
    std_tab = next((t for t in tabs if t["id"] in ("standard", "l1")), None)
    if std_tab:
        activate_tab(page, std_tab)

    return len(issues) == 0, issues


def check_gate_2_containers_and_images(page, html_path: Path, tabs: list[dict]) -> tuple[bool, list[str]]:
    issues = []

    # Open all <details> temporarily via evaluation? No, inspect container DOM directly first.
    container_stats = page.evaluate("""() => {
      const sels = ['#gallery-cover', '#gallery-legacy', '#gallery-lesson', '.gallery-grid', '[data-b100-slot]'];
      const seen = new Set();
      const out = [];
      for (const s of sels) {
        for (const el of document.querySelectorAll(s)) {
          if (seen.has(el)) continue;
          seen.add(el);
          out.push({
            id: el.id || el.getAttribute('data-b100-slot') || el.className,
            children: el.children.length,
            textLen: el.innerText.trim().length
          });
        }
      }
      return out;
    }""")
    for c in container_stats:
        if c["children"] == 0 and c["textLen"] == 0:
            issues.append(f"空容器 #{c['id']}（children=0, text=0）")

    # Check all local <img> src on disk + loaded naturalWidth for non-lazy/visible images
    imgs = page.evaluate("""() => {
      return Array.from(document.querySelectorAll('img')).map(img => ({
        src: img.getAttribute('src') || '',
        complete: img.complete,
        naturalWidth: img.naturalWidth,
        loading: img.getAttribute('loading') || ''
      }));
    }""")
    missing_files = []
    broken_loaded = []
    for img in imgs:
        src = img["src"].strip()
        if not src or src.startswith("data:") or re.match(r"^https?://", src, re.I):
            continue
        clean_src = src.split("?")[0].split("#")[0]
        target = (html_path.parent / clean_src).resolve()
        if not target.exists():
            missing_files.append(src)
        elif img["complete"] and img["naturalWidth"] == 0 and img["loading"] != "lazy":
            broken_loaded.append(src)

    if missing_files:
        issues.append(f"本機圖片遺失 ({len(missing_files)}): " + ", ".join(missing_files[:5]))
    if broken_loaded:
        issues.append(f"已載入圖片破損 naturalWidth=0 ({len(broken_loaded)}): " + ", ".join(broken_loaded[:5]))

    return len(issues) == 0, issues


def check_gate_3_foreign_zh(page, tabs: list[dict]) -> tuple[bool, list[str], dict]:
    en_btn = page.locator('.lang-btn[data-lang="en"]')
    if en_btn.count() == 0:
        return True, ["無 .lang-btn[data-lang='en']（略過雙軌外語檢查）"], {}

    en_btn.first.click()
    page.wait_for_timeout(150)

    issues = []
    stats = {}
    check_tabs = [t for t in tabs if t["id"] in ("standard", "child", "advance", "appendix")]
    for tab in check_tabs:
        activate_tab(page, tab)
        chunks = page.evaluate(VISIBLE_TEXT_WALKER_JS)
        cjk, total, pct, samples = count_cjk_ratio(chunks)
        stats[tab["id"]] = round(pct, 2)
        if pct >= 5.0:
            sample_str = " / ".join(samples[:2])
            issues.append(f"切 EN 後 [{tab['id']}] 可見中文 {pct:.1f}% ({cjk}/{total}) >= 5%，範例：{sample_str}")

    # Restore zh-Hant
    zh_btn = page.locator('.lang-btn[data-lang="zh-Hant"]')
    if zh_btn.count() > 0:
        zh_btn.first.click()
        page.wait_for_timeout(120)
    std_tab = next((t for t in tabs if t["id"] in ("standard", "l1")), None)
    if std_tab:
        activate_tab(page, std_tab)

    return len(issues) == 0, issues, stats


def check_gate_4_overflow(page, tabs: list[dict]) -> tuple[bool, list[str]]:
    issues = []
    langs = ["zh-Hant"]
    if page.locator('.lang-btn[data-lang="en"]').count() > 0:
        langs.append("en")

    for vw, vh in ((390, 844), (1280, 800)):
        page.set_viewport_size({"width": vw, "height": vh})
        page.wait_for_timeout(80)
        for lg in langs:
            btn = page.locator(f'.lang-btn[data-lang="{lg}"]')
            if btn.count() > 0:
                btn.first.click()
                page.wait_for_timeout(80)
            check_list = tabs if tabs else [{"id": "main", "selector": None}]
            for tab in check_list:
                if tab["selector"]:
                    activate_tab(page, tab)
                ov = page.evaluate("""() => {
                  const iw = window.innerWidth;
                  const sw = document.documentElement.scrollWidth;
                  if (sw <= iw + 1) return { overflow: false, iw, sw };
                  const offenders = [];
                  for (const el of document.querySelectorAll('body *')) {
                    const r = el.getBoundingClientRect();
                    if (r.width > 0 && r.height > 0 && r.right > iw + 1) {
                      offenders.push((el.tagName + (el.id ? '#' + el.id : '') + (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\\s+/)[0] : '')).slice(0, 60));
                      if (offenders.length >= 3) break;
                    }
                  }
                  return { overflow: true, iw, sw, offenders };
                }""")
                if ov["overflow"]:
                    issues.append(f"{vw}x{vh} [{lg}/{tab['id']}] scrollWidth={ov['sw']} > innerWidth={ov['iw']} ({', '.join(ov['offenders'])})")

    # Restore desktop + zh-Hant + standard
    page.set_viewport_size({"width": 1280, "height": 800})
    zh_btn = page.locator('.lang-btn[data-lang="zh-Hant"]')
    if zh_btn.count() > 0:
        zh_btn.first.click()
    std_tab = next((t for t in tabs if t["id"] in ("standard", "l1")), None)
    if std_tab:
        activate_tab(page, std_tab)

    return len(issues) == 0, issues


def check_gate_5_debug_jargon_typos(page, tabs: list[dict]) -> tuple[bool, list[str]]:
    issues = []

    # Light background + hidden debug bar check
    env_chk = page.evaluate("""() => {
      const bg = getComputedStyle(document.body).backgroundColor;
      const m = bg.match(/rgba?\\((\\d+),\\s*(\\d+),\\s*(\\d+)/);
      let lum = 1.0;
      if (m) {
        const [r, g, b] = [Number(m[1])/255, Number(m[2])/255, Number(m[3])/255];
        lum = 0.2126 * r + 0.7152 * g + 0.0722 * b;
      }
      const diagVis = [];
      for (const el of document.querySelectorAll('#self-check-bar, .diag-bar')) {
        const st = getComputedStyle(el);
        if (!el.hasAttribute('hidden') && st.display !== 'none' && st.visibility !== 'hidden') {
          diagVis.push(el.id || el.className);
        }
      }
      return { bg, lum, diagVis };
    }""")
    if env_chk["lum"] < 0.5:
        issues.append(f"背景非亮色高對比：{env_chk['bg']} (lum={env_chk['lum']:.2f})")
    if env_chk["diagVis"]:
        issues.append(f"除錯條未常態隱藏：{', '.join(env_chk['diagVis'])}")

    langs = ["zh-Hant"]
    if page.locator('.lang-btn[data-lang="en"]').count() > 0:
        langs.append("en")

    seen_hits = set()
    for lg in langs:
        btn = page.locator(f'.lang-btn[data-lang="{lg}"]')
        if btn.count() > 0:
            btn.first.click()
            page.wait_for_timeout(100)
        check_list = tabs if tabs else [{"id": "main", "selector": None}]
        for tab in check_list:
            if tab["selector"]:
                activate_tab(page, tab)
            chunks = page.evaluate(VISIBLE_TEXT_WALKER_JS)
            for chunk in chunks:
                for label, rx in JARGON_PATTERNS:
                    if rx.search(chunk):
                        key = (lg, tab["id"], label)
                        if key not in seen_hits:
                            seen_hits.add(key)
                            issues.append(f"[{lg}/{tab['id']}] 工程黑話 '{label}' 外露：{chunk[:55]}")
                for label, rx in TYPO_PATTERNS:
                    if rx.search(chunk):
                        if label == "不致滅亡" and tab["id"] == "appendix" and META_NOTE_CONTEXT_RE.search(chunk):
                            continue
                        key = (lg, tab["id"], label)
                        if key not in seen_hits:
                            seen_hits.add(key)
                            issues.append(f"[{lg}/{tab['id']}] 經文/用字違規 '{label}'：{chunk[:55]}")

    zh_btn = page.locator('.lang-btn[data-lang="zh-Hant"]')
    if zh_btn.count() > 0:
        zh_btn.first.click()
    std_tab = next((t for t in tabs if t["id"] in ("standard", "l1")), None)
    if std_tab:
        activate_tab(page, std_tab)

    return len(issues) == 0, issues


def check_gate_6_offline(page, html_raw: str) -> tuple[bool, list[str]]:
    issues = []

    # Strip HTML/JS comments lightly before scanning for fetch(
    no_comments = re.sub(r"//.*?$|/\*.*?\*/|<!--.*?-->", "", html_raw, flags=re.M | re.S)
    fetch_hits = re.findall(r"\bfetch\s*\(", no_comments)
    if fetch_hits:
        issues.append(f"偵測到 {len(fetch_hits)} 處 fetch() 呼叫，違反 100% file:// 離線規則")

    # External image URLs in source
    urls = re.findall(r'https?://[^\s"\'<>()]+', html_raw)
    ext_imgs = []
    for u in urls:
        ul = u.lower()
        if IMAGE_EXT_RE.search(ul) or any(h in ul for h in EXTERNAL_IMAGE_CDN_HINTS):
            if u not in ext_imgs:
                ext_imgs.append(u)

    # Also check live DOM <img> with http(s)
    dom_ext = page.evaluate("""() => {
      return Array.from(document.querySelectorAll('img')).map(i => i.getAttribute('src') || '').filter(s => /^https?:\\/\\//i.test(s));
    }""")
    for u in dom_ext:
        if u not in ext_imgs:
            ext_imgs.append(u)

    if ext_imgs:
        issues.append(f"殘留 {len(ext_imgs)} 個外站圖片 URL：" + ", ".join(ext_imgs[:5]))

    return len(issues) == 0, issues


def check_gate_7_single_quiz(page, tabs: list[dict]) -> tuple[bool, list[str]]:
    issues = []
    check_tabs = [t for t in tabs if t["id"] in ("standard", "child", "advance", "appendix")] or [{"id": "main", "selector": None}]
    for tab in check_tabs:
        if tab["selector"]:
            activate_tab(page, tab)
        quiz_blocks = page.evaluate("""() => {
          const candidates = ['#quizList', '#legacyQuizCard', '#quiz-container', '[data-quiz-engine]'];
          const visible = [];
          for (const sel of candidates) {
            for (const el of document.querySelectorAll(sel)) {
              let cur = el;
              let hidden = false;
              while (cur && cur !== document.body) {
                const st = getComputedStyle(cur);
                if (cur.hasAttribute('hidden') || st.display === 'none' || st.visibility === 'hidden') {
                  hidden = true; break;
                }
                cur = cur.parentElement;
              }
              if (!hidden && el.innerText.trim().length > 0) {
                visible.push({ sel, el });
              }
            }
          }
          // Deduplicate nested containers (keep outermost visible blocks)
          const top = visible.filter(a => !visible.some(b => b !== a && b.el.contains(a.el)));
          return top.map(x => x.sel);
        }""")
        if len(quiz_blocks) > 1:
            issues.append(f"分頁 [{tab['id']}] 同時出現 {len(quiz_blocks)} 套可見測驗打架：{', '.join(quiz_blocks)}")
    return len(issues) == 0, issues


def check_gate_8_external_links(page) -> tuple[bool, list[str]]:
    bad = page.evaluate("""() => {
      const out = [];
      for (const a of document.querySelectorAll('a[href]')) {
        const href = a.getAttribute('href') || '';
        if (!/^https?:\\/\\//i.test(href)) continue;
        const tgt = (a.getAttribute('target') || '').toLowerCase();
        const rel = (a.getAttribute('rel') || '').toLowerCase();
        if (tgt !== '_blank' || !rel.includes('noopener')) {
          out.push({ href, tgt, rel, text: a.innerText.trim().slice(0, 30) });
        }
      }
      return out;
    }""")
    if not bad:
        return True, []
    return False, [f"{len(bad)} 個外連未設 target=\"_blank\" rel=\"noopener\"：" + ", ".join(b["href"] for b in bad[:4])]


def run_audit(file_path: str) -> dict:
    html_path = Path(file_path).resolve()
    if not html_path.exists():
        raise FileNotFoundError(f"Lesson HTML not found: {html_path}")

    html_raw = html_path.read_text(encoding="utf-8", errors="replace")
    file_uri = html_path.as_uri()
    page_errors: list[str] = []

    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context(viewport={"width": 1280, "height": 800})
        page = context.new_page()
        page.on("pageerror", lambda err: page_errors.append(str(err)))
        page.goto(file_uri, wait_until="load")
        page.wait_for_timeout(250)

        tabs = discover_tabs(page)

        g1_ok, g1_msg = check_gate_1_buttons(page, tabs, page_errors)
        g2_ok, g2_msg = check_gate_2_containers_and_images(page, html_path, tabs)
        g3_ok, g3_msg, g3_stats = check_gate_3_foreign_zh(page, tabs)
        g4_ok, g4_msg = check_gate_4_overflow(page, tabs)
        g5_ok, g5_msg = check_gate_5_debug_jargon_typos(page, tabs)
        g6_ok, g6_msg = check_gate_6_offline(page, html_raw)
        g7_ok, g7_msg = check_gate_7_single_quiz(page, tabs)
        g8_ok, g8_msg = check_gate_8_external_links(page)

        browser.close()

    gates = [
        {"id": "1.NO_DEAD_BUTTONS", "name": "零死鈕＋無 JS 錯誤＋計分有效", "passed": g1_ok, "details": g1_msg},
        {"id": "2.NO_EMPTY_CONTAINERS", "name": "零空容器＋零破圖", "passed": g2_ok, "details": g2_msg},
        {"id": "3.FOREIGN_ZH_LEAK", "name": "切外語可見中文 < 5%", "passed": g3_ok, "details": g3_msg, "stats": g3_stats},
        {"id": "4.MOBILE_NO_OVERFLOW", "name": "390x844 與 1280x800 零橫向溢出", "passed": g4_ok, "details": g4_msg},
        {"id": "5.NO_DEBUG_OR_JARGON", "name": "亮底＋零除錯條＋零黑話＋經文零錯字", "passed": g5_ok, "details": g5_msg},
        {"id": "6.NO_EXTERNAL_IMG_OR_FETCH", "name": "零外站圖片 URL＋離線禁 fetch()", "passed": g6_ok, "details": g6_msg},
        {"id": "7.SINGLE_QUIZ", "name": "單一測驗不打架", "passed": g7_ok, "details": g7_msg},
        {"id": "8.EXTERNAL_LINKS_NEW_TAB", "name": "外連全開新分頁", "passed": g8_ok, "details": g8_msg},
    ]
    return {
        "file": str(html_path),
        "uri": file_uri,
        "tabs_found": len(tabs),
        "passed_count": sum(1 for g in gates if g["passed"]),
        "failed_count": sum(1 for g in gates if not g["passed"]),
        "gates": gates,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Playwright 8-point Quality Gate for Bible100 lesson HTML.")
    parser.add_argument("--file", required=True, help="Path to lesson HTML file")
    parser.add_argument("--json-out", required=False, help="Optional path to write JSON audit report")
    args = parser.parse_args()

    report = run_audit(args.file)
    if args.json_out:
        Path(args.json_out).write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"=== Bible100 Lesson Page Quality Gate (8-Point Playwright Audit): {args.file} ===")
    print(f"URL: {report['uri']} | Tabs detected: {report['tabs_found']}")
    for g in report["gates"]:
        tag = "[PASS]" if g["passed"] else "[FAIL]"
        extra = f" | EN中文%: {g['stats']}" if "stats" in g and g["stats"] else ""
        print(f"  {tag} {g['id']} ({g['name']}){extra}")
        for d in g["details"]:
            print(f"         -> {d}")
    print(f"Summary: {report['passed_count']}/8 PASS, {report['failed_count']}/8 FAIL")
    raise SystemExit(1 if report["failed_count"] else 0)


if __name__ == "__main__":
    main()

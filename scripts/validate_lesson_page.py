# -*- coding: utf-8 -*-
"""
Bible100 Lesson Page Quality Gate (Gate 2 / Gate 2.5 Playwright Offline file:// Inspector)

Base 8 checks; with --v2 expands to 15 (slim golden gate; no theology glossary JSON):
  1–8   classic offline / UX gates
  9–10  V2 five-tab + four-lang + bilingual bridge
  11    V2.2.1 dropdowns open + non-standard tab collapses Hero
  12    390px ID lang: all 5 tabs fully visible
  13    block external http(s) + localStorage throw must not crash
  14    @media print sticky→static + body font / button height
  15    hard-block visible jargon: 統一母版 / 母版 / V2.1 / V2.2

Usage:
  python scripts/validate_lesson_page.py --file languages/interactive/t4/T4-T1-L1.html --v2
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

# Gate 15 hard-block (visible learner-facing copy only; skip theology glossary)
HARD_JARGON_PATTERNS = [
    ("統一母版", re.compile(r"統一母版")),
    ("母版", re.compile(r"母版")),
    ("V2.1", re.compile(r"V2\.1")),
    ("V2.2", re.compile(r"V2\.2")),
]

SHELL_CSS_CANDIDATES = [
    Path("languages/interactive/t4/shared/t4_v2_shell.css"),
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


def _restore_zh_standard(page, tabs: list[dict]) -> None:
    zh_btn = page.locator('.lang-btn[data-lang="zh-Hant"]')
    if zh_btn.count() > 0:
        zh_btn.first.click()
        page.wait_for_timeout(100)
    std_tab = next((t for t in tabs if t["id"] in ("standard", "l1")), None)
    if std_tab:
        activate_tab(page, std_tab)


def check_gate_9_v2_five_tab_and_four_lang(page, tabs: list[dict]) -> tuple[bool, list[str], dict]:
    issues: list[str] = []
    stats: dict = {}

    # 1. Single-layer 5-Tab check (must have 5 V2 tabs, zero legacy double-layer [data-v])
    v2_info = page.evaluate("""() => {
      const needTabs = ['standard', 'child', 'advance', 'appendix', 'fourlang'];
      const missTabs = needTabs.filter(id => !document.querySelector(`.tab-btn[data-tab="${id}"]`));
      const legacyViews = document.querySelectorAll('[data-v]').length;
      const needLangs = ['zh-Hant', 'en', 'vi', 'id'];
      const missLangs = needLangs.filter(l => !document.querySelector(`.lang-btn[data-lang="${l}"]`));
      return { missTabs, legacyViews, missLangs };
    }""")
    if v2_info["missTabs"]:
        issues.append(f"缺少 V2 單層主分頁：{', '.join(v2_info['missTabs'])}")
    if v2_info["legacyViews"] > 0:
        issues.append(f"偵測到 {v2_info['legacyViews']} 個舊雙層殼 [data-v] 按鈕，未升級為 V2 單層 5 Tab")
    if v2_info["missLangs"]:
        issues.append(f"頁頂缺少語系切換鈕：{', '.join(v2_info['missLangs'])}")

    if v2_info["missLangs"]:
        _restore_zh_standard(page, tabs)
        return False, issues, stats

    # 2. Check EN / VI / ID CJK ratio < 5% across standard / child / advance / appendix
    check_tabs = [t for t in tabs if t["id"] in ("standard", "child", "advance", "appendix")]
    for lg in ("en", "vi", "id"):
        page.locator(f'.lang-btn[data-lang="{lg}"]').first.click()
        page.wait_for_timeout(150)
        stats[lg] = {}
        for tab in check_tabs:
            activate_tab(page, tab)
            chunks = page.evaluate(VISIBLE_TEXT_WALKER_JS)
            cjk, total, pct, samples = count_cjk_ratio(chunks)
            stats[lg][tab["id"]] = round(pct, 2)
            if pct >= 5.0:
                issues.append(f"切 {lg.upper()} 後 [{tab['id']}] 可見中文 {pct:.1f}% ({cjk}/{total}) >= 5%，範例：{' / '.join(samples[:2])}")

    # 3. Check fourlang tab contains 4-language markers + checkbox filter
    four_tab = next((t for t in tabs if t["id"] == "fourlang"), None)
    if four_tab:
        activate_tab(page, four_tab)
        fl_info = page.evaluate("""() => {
          const panel = document.getElementById('panel-fourlang') || document.querySelector('[data-panel="fourlang"]');
          const txt = (panel ? panel.innerText : document.body.innerText) || '';
          const cbs = (panel ? panel : document).querySelectorAll('input[type="checkbox"]').length;
          return {
            hasZh: /和合本|CUV|繁中|中文/.test(txt),
            hasEn: /KJV|English|\\bEN\\b/i.test(txt),
            hasVi: /VI 1934|Tiếng Việt|\\bVI\\b/i.test(txt),
            hasId: /AYT|Indonesia|Bahasa|\\bID\\b/i.test(txt),
            cbs
          };
        }""")
        miss_fl = [name for ok, name in ((fl_info["hasZh"], "繁中/CUV"), (fl_info["hasEn"], "EN/KJV"), (fl_info["hasVi"], "VI"), (fl_info["hasId"], "ID/AYT")) if not ok]
        if miss_fl:
            issues.append(f"🌐 四語對照分頁缺少語種內容：{', '.join(miss_fl)}")
        if fl_info["cbs"] == 0:
            issues.append("🌐 四語對照分頁缺少語種勾選篩選器 (checkbox)")

    _restore_zh_standard(page, tabs)
    return len(issues) == 0, issues, stats


def check_gate_10_v2_bridge_and_no_fake_pass(page, tabs: list[dict]) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if page.locator('.lang-btn[data-lang="en"]').count() == 0 or page.locator('.lang-btn[data-lang="vi"]').count() == 0 or page.locator('.lang-btn[data-lang="id"]').count() == 0:
        return False, ["缺少 EN/VI/ID 語系鈕，無法進行雙語橋與防假過關驗證"]

    std_tab = next((t for t in tabs if t["id"] == "standard"), None)
    if std_tab:
        activate_tab(page, std_tab)

    # 1. Verify zh-Hant vs EN vs VI vs ID produce genuinely distinct text on standard tab
    texts = {}
    for lg in ("zh-Hant", "en", "vi", "id"):
        page.locator(f'.lang-btn[data-lang="{lg}"]').first.click()
        page.wait_for_timeout(140)
        chunks = page.evaluate(VISIBLE_TEXT_WALKER_JS)
        texts[lg] = " ".join(chunks)

    if len(texts["en"].strip()) < 80:
        issues.append(f"切 EN 後標準版可見內容過少（{len(texts['en'].strip())} chars）")
    if texts["vi"] == texts["en"]:
        issues.append("切 VI 後標準版內容與 EN 完全相同（未實質翻譯越文）")
    if texts["id"] == texts["en"]:
        issues.append("切 ID 後標準版內容與 EN 完全相同（未實質翻譯印尼文）")

    # 2. Verify Bilingual Bridge toggle actually adds Chinese text when in EN mode
    page.locator('.lang-btn[data-lang="en"]').first.click()
    page.wait_for_timeout(120)
    before_chunks = page.evaluate(VISIBLE_TEXT_WALKER_JS)
    cjk_before, _, _, _ = count_cjk_ratio(before_chunks)

    bridge_status = page.evaluate("""() => {
      const sel = document.querySelector('#bridgeSelect, select[data-bridge]');
      if (sel) {
        const opts = Array.from(sel.options).map(o => o.value);
        const zhVal = opts.find(v => /zh/i.test(v));
        if (!zhVal) return { found: true, kind: 'select', error: 'no zh option' };
        sel.value = zhVal;
        sel.dispatchEvent(new Event('change', { bubbles: true }));
        return { found: true, kind: 'select', val: zhVal };
      }
      const btn = document.querySelector('#bridgeBtn, #bilingualBtn, #bilingualToggle, [data-bridge-toggle], input[data-bridge]');
      if (btn) {
        btn.click();
        return { found: true, kind: 'toggle' };
      }
      return { found: false };
    }""")
    page.wait_for_timeout(150)

    if not bridge_status.get("found"):
        issues.append("找不到雙語橋切換控制項（#bridgeSelect 或 [data-bridge-toggle]）")
    elif bridge_status.get("error"):
        issues.append(f"雙語橋選單缺少繁中選項：{bridge_status['error']}")
    else:
        after_chunks = page.evaluate(VISIBLE_TEXT_WALKER_JS)
        cjk_after, _, _, _ = count_cjk_ratio(after_chunks)
        if cjk_after <= cjk_before + 5:
            issues.append(f"EN 模式下開啟雙語橋後，頁面未出現中文對照（CJK {cjk_before} -> {cjk_after}）")
        # Restore bridge off
        page.evaluate("""() => {
          const sel = document.querySelector('#bridgeSelect, select[data-bridge]');
          if (sel) {
            sel.value = 'off';
            sel.dispatchEvent(new Event('change', { bubbles: true }));
            return;
          }
          const btn = document.querySelector('#bridgeBtn, #bilingualBtn, #bilingualToggle, [data-bridge-toggle], input[data-bridge]');
          if (btn) btn.click();
        }""")
        page.wait_for_timeout(100)

    # 3. Anti-fake-pass: check individual visible interactive / theology / quiz cards in EN mode
    page.locator('.lang-btn[data-lang="en"]').first.click()
    page.wait_for_timeout(120)
    for tab_id in ("standard", "advance"):
        tab = next((t for t in tabs if t["id"] == tab_id), None)
        if not tab:
            continue
        activate_tab(page, tab)
        bad_cards = page.evaluate("""() => {
          function isVis(el) {
            let cur = el;
            while (cur && cur !== document.body) {
              if (cur.hasAttribute('hidden')) return false;
              const st = getComputedStyle(cur);
              if (st.display === 'none' || st.visibility === 'hidden') return false;
              if (cur.tagName === 'DETAILS' && !cur.open && cur !== el) return false;
              cur = cur.parentElement;
            }
            return true;
          }
          const sels = '.card, .quiz-q, .theo-card, .excuse-card, [data-interactive], #quizList, #theologyList, #excuseList';
          const bad = [];
          for (const el of document.querySelectorAll(sels)) {
            if (!isVis(el) || el.closest('[data-lang-exempt]')) continue;
            // Walk only non-exempt, non-closed-details text inside card
            const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, {
              acceptNode(n) {
                if (!n.nodeValue || !n.nodeValue.trim()) return NodeFilter.FILTER_REJECT;
                const p = n.parentElement;
                if (!p || ['SCRIPT', 'STYLE', 'TEMPLATE'].includes(p.tagName)) return NodeFilter.FILTER_REJECT;
                if (p.closest('[data-lang-exempt], details:not([open])')) {
                  // Allow <summary> of closed details
                  if (!p.closest('summary')) return NodeFilter.FILTER_REJECT;
                }
                let c = p;
                while (c && c !== el) {
                  if (c.hasAttribute('hidden') || getComputedStyle(c).display === 'none') return NodeFilter.FILTER_REJECT;
                  c = c.parentElement;
                }
                return NodeFilter.FILTER_ACCEPT;
              }
            });
            let txt = '';
            let n;
            while ((n = w.nextNode())) txt += ' ' + n.nodeValue.trim();
            const nonWs = txt.replace(/\\s+/g, '');
            if (nonWs.length < 25) continue;
            const cjk = (nonWs.match(/[\\u4e00-\\u9fff]/g) || []).length;
            const pct = (cjk / nonWs.length) * 100;
            if (pct > 25) {
              bad.push({ id: el.id || el.className, pct: Math.round(pct), sample: nonWs.slice(0, 60) });
            }
          }
          return bad;
        }""")
        for bc in bad_cards[:3]:
            issues.append(f"EN 模式下 [{tab_id}] 互動/神學卡片 ({bc['id']}) 仍含 {bc['pct']}% 未譯中文：{bc['sample']}")

    _restore_zh_standard(page, tabs)
    return len(issues) == 0, issues


def check_gate_11_v221_dropdown_and_hero(page, tabs: list[dict]) -> tuple[bool, list[str]]:
    """Dropdowns truly open; switching off standard collapses hero."""
    issues: list[str] = []
    _restore_zh_standard(page, tabs)

    for sel in ("#lessonPicker", ".b100-v21-more"):
        loc = page.locator(f"{sel} > summary")
        if loc.count() == 0:
            issues.append(f"缺少下拉控制項 {sel}")
            continue
        loc.first.click()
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
                visible: cs.visibility !== 'hidden' && cs.display !== 'none' && r.height > 0
              };
            }""",
            sel,
        )
        if not box.get("open") or box.get("h", 0) <= 60 or not box.get("visible"):
            issues.append(f"{sel} 下拉未真彈出：{box}")
        page.locator("body").click(position={"x": 5, "y": 5})
        page.wait_for_timeout(80)

    child_tab = next((t for t in tabs if t["id"] == "child"), None)
    if not child_tab:
        issues.append("缺少兒童版 Tab，無法驗證 Hero 收合")
    else:
        activate_tab(page, child_tab)
        page.wait_for_timeout(120)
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
        if hero.get("missing"):
            issues.append("找不到 .b100-v21-hero")
        else:
            if hero.get("display") != "none" and hero.get("h", 1) > 2:
                issues.append(f"切兒童版後 Hero 未收合：{hero}")
            if hero.get("bodyTab") != "child":
                issues.append(f"切兒童版後 data-active-tab 不正確：{hero.get('bodyTab')}")

    _restore_zh_standard(page, tabs)
    return len(issues) == 0, issues


def check_gate_12_mobile_five_tabs(page, tabs: list[dict]) -> tuple[bool, list[str]]:
    """At 390px (ID lang), all 5 tabs fully visible in viewport."""
    issues: list[str] = []
    page.set_viewport_size({"width": 390, "height": 844})
    page.wait_for_timeout(100)

    id_btn = page.locator('.lang-btn[data-lang="id"]')
    if id_btn.count() > 0:
        id_btn.first.click()
        page.wait_for_timeout(120)

    rights = page.evaluate(
        """() => Array.from(document.querySelectorAll('.tab-btn[data-tab]')).map(el => {
          const r = el.getBoundingClientRect();
          return { tab: el.getAttribute('data-tab'), right: r.right, left: r.left, w: r.width };
        })"""
    )
    if len(rights) < 5:
        issues.append(f"390px 僅偵測到 {len(rights)} 個 Tab（需 5）")
    for t in rights:
        if t["right"] > 390 + 1 or t["left"] < -1 or t["w"] < 8:
            issues.append(f"390px ID 版 Tab 被裁切：{t}")

    page.set_viewport_size({"width": 1280, "height": 800})
    _restore_zh_standard(page, tabs)
    return len(issues) == 0, issues


def check_gate_13_offline_and_storage(page, context, tabs: list[dict], page_errors: list[str]) -> tuple[bool, list[str]]:
    """Block external http(s) requests + localStorage throw must not crash shell."""
    issues: list[str] = []
    blocked: list[str] = []

    def _on_route(route):
        url = route.request.url
        if re.match(r"^https?://", url, re.I):
            blocked.append(url)
            route.abort()
        else:
            route.continue_()

    # Install network block, then poke UI; page must stay alive.
    context.route("**/*", _on_route)
    before_err = len(page_errors)
    try:
        std = next((t for t in tabs if t["id"] == "standard"), None)
        if std:
            activate_tab(page, std)
        for lg in ("en", "zh-Hant"):
            btn = page.locator(f'.lang-btn[data-lang="{lg}"]')
            if btn.count() > 0:
                btn.first.click()
                page.wait_for_timeout(100)
        alive = page.evaluate(
            """() => !!(document.querySelector('.tab-btn[data-tab="standard"]') && document.body)"""
        )
        if not alive:
            issues.append("封鎖外站 http/https 後頁面主殼消失")
    finally:
        try:
            context.unroute("**/*", _on_route)
        except Exception:
            pass

    if len(page_errors) > before_err:
        issues.append("封鎖外站期間出現 JS pageerror：" + " | ".join(page_errors[before_err:before_err + 2]))

    # Simulate Storage failure after load; shell lang/bridge must not crash.
    before_err2 = len(page_errors)
    page.evaluate(
        """() => {
          const thrower = () => { throw new Error('B100_GATE13_STORAGE_DENIED'); };
          try {
            Object.defineProperty(window, 'localStorage', {
              configurable: true,
              get() {
                return {
                  getItem: thrower,
                  setItem: thrower,
                  removeItem: thrower,
                  clear: thrower,
                  key: thrower,
                  length: 0
                };
              }
            });
          } catch (e) {
            // Fallback: patch prototype
            Storage.prototype.getItem = thrower;
            Storage.prototype.setItem = thrower;
          }
          window.__b100_gate13_storage_armed = true;
        }"""
    )
    try:
        for lg in ("vi", "en", "zh-Hant"):
            btn = page.locator(f'.lang-btn[data-lang="{lg}"]')
            if btn.count() > 0:
                btn.first.click()
                page.wait_for_timeout(90)
        bridge = page.locator("#bridgeSelect, select[data-bridge], #bridgeBtn, [data-bridge-toggle]")
        if bridge.count() > 0:
            tag = page.evaluate(
                """() => {
                  const sel = document.querySelector('#bridgeSelect, select[data-bridge]');
                  if (sel) {
                    sel.value = sel.value === 'off' ? 'zh-Hant' : 'off';
                    sel.dispatchEvent(new Event('change', { bubbles: true }));
                    return 'select';
                  }
                  const btn = document.querySelector('#bridgeBtn, [data-bridge-toggle]');
                  if (btn) { btn.click(); return 'btn'; }
                  return 'none';
                }"""
            )
            page.wait_for_timeout(80)
            _ = tag
        crashed = page.evaluate("() => !document.body || !document.querySelector('.tab-btn')")
        if crashed:
            issues.append("模擬 localStorage 報錯後頁面崩潰（主殼消失）")
    finally:
        # Soft disarm — page may be unstable; subsequent gates already ran most checks
        page.evaluate(
            """() => {
              try { delete window.__b100_gate13_storage_armed; } catch (e) {}
            }"""
        )

    new_errs = [e for e in page_errors[before_err2:] if "B100_GATE13_STORAGE_DENIED" not in e]
    # Uncaught storage errors from unprotected page scripts = fail
    if new_errs:
        issues.append("模擬 localStorage 報錯後仍有未捕捉 pageerror：" + " | ".join(new_errs[:2]))

    _restore_zh_standard(page, tabs)
    return len(issues) == 0, issues


def check_gate_14_print_and_touch(page, html_path: Path) -> tuple[bool, list[str]]:
    """Shared shell has @media print (sticky static) + readable font / button heights."""
    issues: list[str] = []

    css_path = (html_path.parent / "shared" / "t4_v2_shell.css").resolve()
    if not css_path.exists():
        # Fallback relative to repo root
        for cand in SHELL_CSS_CANDIDATES:
            alt = (Path.cwd() / cand).resolve()
            if alt.exists():
                css_path = alt
                break
    if not css_path.exists():
        issues.append("找不到 t4_v2_shell.css，無法檢查 @media print")
    else:
        css = css_path.read_text(encoding="utf-8", errors="replace")
        if "@media print" not in css:
            issues.append("t4_v2_shell.css 缺少 @media print")
        else:
            print_block = css.split("@media print", 1)[1]
            print_block = print_block.split("@media", 1)[0]
            if "position: static" not in print_block and "position:static" not in print_block:
                issues.append("@media print 未將 sticky 頂欄改為 position: static")
            if "b100-v22-sticky" not in print_block and "b100-v21-chrome" not in print_block:
                issues.append("@media print 未涵蓋雙列 Sticky 頂欄選擇器")

    metrics = page.evaluate(
        """() => {
          const bodyFs = parseFloat(getComputedStyle(document.body).fontSize) || 0;
          const tab = document.querySelector('.tab-btn[data-tab]');
          const lang = document.querySelector('.lang-btn[data-lang]');
          const tabH = tab ? tab.getBoundingClientRect().height : 0;
          const langH = lang ? lang.getBoundingClientRect().height : 0;
          const tabFs = tab ? parseFloat(getComputedStyle(tab).fontSize) || 0 : 0;
          return { bodyFs, tabH, langH, tabFs };
        }"""
    )
    if metrics["bodyFs"] < 14:
        issues.append(f"正文基礎字級過小：body font-size={metrics['bodyFs']}px（需 ≥ 14px）")
    if metrics["tabH"] < 36:
        issues.append(f"主分頁鈕高度過低：{metrics['tabH']}px（需 ≥ 36px）")
    if metrics["langH"] > 0 and metrics["langH"] < 28:
        issues.append(f"語系鈕高度過低：{metrics['langH']}px（需 ≥ 28px）")
    if metrics["tabFs"] > 0 and metrics["tabFs"] < 12:
        issues.append(f"主分頁鈕字級過小：{metrics['tabFs']}px（需 ≥ 12px）")

    return len(issues) == 0, issues


def check_gate_15_hard_jargon(page, tabs: list[dict]) -> tuple[bool, list[str]]:
    """Hard-block visible engineering jargon (no theology glossary)."""
    issues: list[str] = []
    langs = ["zh-Hant"]
    if page.locator('.lang-btn[data-lang="en"]').count() > 0:
        langs.append("en")

    seen = set()
    for lg in langs:
        btn = page.locator(f'.lang-btn[data-lang="{lg}"]')
        if btn.count() > 0:
            btn.first.click()
            page.wait_for_timeout(80)
        check_list = tabs if tabs else [{"id": "main", "selector": None}]
        for tab in check_list:
            if tab.get("selector"):
                activate_tab(page, tab)
            chunks = page.evaluate(VISIBLE_TEXT_WALKER_JS)
            for chunk in chunks:
                for label, rx in HARD_JARGON_PATTERNS:
                    if rx.search(chunk):
                        key = (lg, tab["id"], label)
                        if key not in seen:
                            seen.add(key)
                            issues.append(f"[{lg}/{tab['id']}] 可見工程黑話硬擋 '{label}'：{chunk[:55]}")

    _restore_zh_standard(page, tabs)
    return len(issues) == 0, issues


def run_audit(file_path: str, v2_mode: bool = False) -> dict:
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

        if v2_mode:
            g9_ok, g9_msg, g9_stats = check_gate_9_v2_five_tab_and_four_lang(page, tabs)
            g10_ok, g10_msg = check_gate_10_v2_bridge_and_no_fake_pass(page, tabs)
            g11_ok, g11_msg = check_gate_11_v221_dropdown_and_hero(page, tabs)
            g12_ok, g12_msg = check_gate_12_mobile_five_tabs(page, tabs)
            g14_ok, g14_msg = check_gate_14_print_and_touch(page, html_path)
            g15_ok, g15_msg = check_gate_15_hard_jargon(page, tabs)
            # Gate 13 last: may arm broken localStorage; reload afterward for clean close
            g13_ok, g13_msg = check_gate_13_offline_and_storage(page, context, tabs, page_errors)
            try:
                page.reload(wait_until="load")
                page.wait_for_timeout(150)
            except Exception:
                pass
            gates.append({"id": "9.V2_FIVE_TAB_AND_FOUR_LANG", "name": "單層 5 Tab＋四語全通 EN/VI/ID < 5% 中文", "passed": g9_ok, "details": g9_msg, "stats": g9_stats})
            gates.append({"id": "10.V2_BRIDGE_AND_NO_FAKE_PASS", "name": "雙語橋有效＋零未譯硬編互動卡", "passed": g10_ok, "details": g10_msg})
            gates.append({"id": "11.V221_DROPDOWN_AND_HERO", "name": "下拉真彈出＋切 Tab 收 Hero", "passed": g11_ok, "details": g11_msg})
            gates.append({"id": "12.MOBILE_FIVE_TABS", "name": "390px ID 版 5 Tab 全可見", "passed": g12_ok, "details": g12_msg})
            gates.append({"id": "13.OFFLINE_AND_STORAGE", "name": "封鎖外站＋localStorage 報錯不崩潰", "passed": g13_ok, "details": g13_msg})
            gates.append({"id": "14.PRINT_AND_TOUCH", "name": "列印 Sticky 不遮正文＋字級／鈕高", "passed": g14_ok, "details": g14_msg})
            gates.append({"id": "15.HARD_JARGON_BLOCK", "name": "可見工程黑話硬擋（統一母版／母版／V2.1／V2.2）", "passed": g15_ok, "details": g15_msg})

        browser.close()

    return {
        "file": str(html_path),
        "uri": file_uri,
        "tabs_found": len(tabs),
        "total_gates": len(gates),
        "passed_count": sum(1 for g in gates if g["passed"]),
        "failed_count": sum(1 for g in gates if not g["passed"]),
        "gates": gates,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Playwright 8/15-point Quality Gate for Bible100 lesson HTML.")
    parser.add_argument("--file", required=True, help="Path to lesson HTML file")
    parser.add_argument("--v2", action="store_true", help="Enable Gate 2.5 (15-point V2 chrome + offline + jargon audit; no theology glossary)")
    parser.add_argument("--json-out", required=False, help="Optional path to write JSON audit report")
    args = parser.parse_args()

    report = run_audit(args.file, v2_mode=args.v2)
    if args.json_out:
        Path(args.json_out).write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    mode_label = "15-Point V2" if args.v2 else "8-Point"
    print(f"=== Bible100 Lesson Page Quality Gate ({mode_label} Playwright Audit): {args.file} ===")
    print(f"URL: {report['uri']} | Tabs detected: {report['tabs_found']}")
    for g in report["gates"]:
        tag = "[PASS]" if g["passed"] else "[FAIL]"
        extra = f" | 外語中文%: {g['stats']}" if "stats" in g and g["stats"] else ""
        print(f"  {tag} {g['id']} ({g['name']}){extra}")
        for d in g["details"]:
            print(f"         -> {d}")
    print(f"Summary: {report['passed_count']}/{report['total_gates']} PASS, {report['failed_count']}/{report['total_gates']} FAIL")
    raise SystemExit(1 if report["failed_count"] else 0)


if __name__ == "__main__":
    main()

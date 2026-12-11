# -*- coding: utf-8 -*-
"""Generate T4-T1-L3 from the shared V2.2 chrome and five-tab shell."""
from __future__ import annotations

from pathlib import Path

import gen_t4_t1_l2_v2_page as base

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "languages" / "interactive" / "t4" / "T4-T1-L3.html"

READING_STUB = """<!-- B100-READING:START 由 docs/curriculum/t1/L3.md 經 scripts/inject_curriculum_reading.py --track t1 產生；請改 .md 再重跑，勿直接改此區 -->
<details class="b100-reading zh-mother-details" id="sec-reading">
<summary><span>📖 完整課文（靜心讀）</span><span class="b100r-meta">點此展開</span></summary>
<div class="b100r-body"><p>完整閱讀將在下次編修母稿後同步至本區。</p></div>
</details>
<!-- B100-READING:END -->
<!-- B100-READING-ANCHOR：inject_curriculum_reading.py 插入點；勿刪 -->"""

TABS_STUB = """<!-- B100-TABS:START 由 docs/curriculum/t1/L3.child.md、docs/curriculum/t1/L3.advance.md、docs/curriculum/t1/L3.teacher.md 經 scripts/inject_curriculum_reading.py --track t1 產生；請改 .md 再重跑，勿直接改此區 -->
<!-- B100-TABS:END -->"""

BRIDGE_CSS = """
    .bridge-stage{border-radius:16px;padding:14px;transition:background .35s,border-color .35s;border:2px solid #f59e0b}
    .bridge-stage.tone-wall{background:linear-gradient(135deg,#fff7ed,#fee2e2);border-color:#f59e0b}
    .bridge-stage.tone-descend{background:linear-gradient(135deg,#eff6ff,#dbeafe);border-color:#60a5fa}
    .bridge-stage.tone-bridge{background:linear-gradient(135deg,#ecfdf5,#d1fae5);border-color:#34d399}
    .bridge-pills{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}
    .bridge-pill{border:1.5px solid var(--line);background:#fff;border-radius:999px;padding:6px 12px;font-size:12px;font-weight:800}
    .bridge-pill.active{background:#1d4ed8;color:#fff;border-color:#1d4ed8}
    #bridgeSvg{display:block;width:100%;height:170px;margin:8px 0;border-radius:12px;background:rgba(255,255,255,.82)}
    .name-card{background:linear-gradient(135deg,#fff1f2,#fff7ed);border:2px solid #fda4af}
    .name-card-row{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
    .name-card-row .input-box{flex:1 1 220px}
    #nameCardResponse{margin:10px 0 0;padding:10px 12px;border-radius:10px;background:#fff;color:#9f1239;font-weight:700}
    .highlight-card{border-top:5px solid #f59e0b}
"""

BRIDGE_JS = r"""
  function bridgeSvgMarkup(idx) {
    if (idx === 1) {
      return '<rect x="18" y="118" width="264" height="28" rx="8" fill="#bfdbfe"></rect>' +
        '<circle cx="72" cy="104" r="20" fill="#1d4ed8"></circle>' +
        '<circle cx="228" cy="104" r="20" fill="#64748b"></circle>' +
        '<line x1="72" y1="18" x2="72" y2="76" stroke="#1d4ed8" stroke-width="12" stroke-linecap="round"></line>' +
        '<line x1="72" y1="76" x2="122" y2="102" stroke="#60a5fa" stroke-width="9" stroke-linecap="round"></line>';
    }
    if (idx === 2) {
      return '<rect x="12" y="122" width="276" height="24" rx="8" fill="#a7f3d0"></rect>' +
        '<circle cx="45" cy="104" r="18" fill="#1d4ed8"></circle>' +
        '<circle cx="255" cy="104" r="18" fill="#047857"></circle>' +
        '<line x1="72" y1="104" x2="228" y2="104" stroke="#b45309" stroke-width="14" stroke-linecap="round"></line>' +
        '<line x1="150" y1="38" x2="150" y2="122" stroke="#b45309" stroke-width="14" stroke-linecap="round"></line>' +
        '<line x1="112" y1="68" x2="188" y2="68" stroke="#b45309" stroke-width="14" stroke-linecap="round"></line>';
    }
    return '<rect x="12" y="122" width="82" height="24" rx="8" fill="#fbbf24"></rect>' +
      '<rect x="206" y="122" width="82" height="24" rx="8" fill="#fca5a5"></rect>' +
      '<circle cx="52" cy="104" r="18" fill="#64748b"></circle>' +
      '<circle cx="248" cy="104" r="18" fill="#1d4ed8"></circle>' +
      '<line x1="108" y1="32" x2="108" y2="122" stroke="#dc2626" stroke-width="14"></line>' +
      '<line x1="192" y1="32" x2="192" y2="122" stroke="#dc2626" stroke-width="14"></line>';
  }

  function renderBridgeStage() {
    var steps = pc.cross_bridge_steps || [];
    var st = steps[state.bridgeStep] || steps[0] || {};
    var box = document.getElementById("bridgeStage");
    if (box) box.className = "bridge-stage card data-interactive tone-" + (st.tone || "wall");
    var svg = document.getElementById("bridgeSvg");
    if (svg) svg.innerHTML = bridgeSvgMarkup(state.bridgeStep);
    var el;
    el = document.getElementById("bridgeLabel"); if (el) el.innerHTML = withBridge(st.label || {});
    el = document.getElementById("bridgeHeadline"); if (el) el.innerHTML = withBridge(st.headline || {});
    el = document.getElementById("bridgeDesc"); if (el) el.innerHTML = withBridge(st.desc || {});
    var vk = st.verse_key || pack.scripture_primary.key;
    var vv = verseFromKey(vk, state.lang);
    el = document.getElementById("bridgeVerseRef"); if (el) el.textContent = vv.ref;
    el = document.getElementById("bridgeVerseText"); if (el) {
      var vt = escapeHtml(vv.text);
      if (state.bridge !== "off" && state.bridge !== state.lang) {
        var vb = verseFromKey(vk, state.bridge);
        vt += '<span class="bridge-sub">' + escapeHtml(vb.ref + ": " + vb.text) + "</span>";
      }
      el.innerHTML = vt;
    }
    document.querySelectorAll(".bridge-pill").forEach(function (b, i) {
      b.classList.toggle("active", Number(b.getAttribute("data-bridge")) === state.bridgeStep);
      var step = steps[i];
      if (step) b.innerHTML = withBridge(step.label || {});
    });
  }

  function renderNameCard() {
    var nc = pc.name_card || {};
    var key = nc.storage_key || "b100_l3_name_card";
    var input = document.getElementById("nameCardInput");
    var prompt = document.getElementById("nameCardPrompt");
    var placeholder = document.getElementById("nameCardPlaceholder");
    var response = document.getElementById("nameCardResponse");
    if (prompt) prompt.innerHTML = withBridge(nc.prompt || {});
    if (placeholder) placeholder.innerHTML = withBridge(nc.placeholder || {});
    if (input) {
      input.placeholder = tObj(nc.placeholder || {}, state.lang);
      try { input.value = localStorage.getItem(key) || ""; } catch (err) {}
    }
    var name = input ? input.value.trim() : "";
    if (!response) return;
    response.hidden = !name;
    if (!name) { response.innerHTML = ""; return; }
    var responseObj = {};
    ["zh-Hant", "en", "vi", "id"].forEach(function (lg) {
      var text = tObj(nc.response || {}, lg);
      responseObj[lg] = text.indexOf("{name}") >= 0 ? text.replace(/\{name\}/g, name) : name + " — " + text;
    });
    response.innerHTML = withBridge(responseObj);
  }
"""

BRIDGE_BODY = """
    <div id="bridgeStage" class="bridge-stage card data-interactive tone-wall">
      <h2 id="hdr-bridge">🌉 十架成橋：三步進程切換</h2>
      <div class="bridge-pills">
        <button type="button" class="bridge-pill" data-bridge="0">1</button>
        <button type="button" class="bridge-pill" data-bridge="1">2</button>
        <button type="button" class="bridge-pill" data-bridge="2">3</button>
      </div>
      <svg id="bridgeSvg" viewBox="0 0 300 160" role="img" aria-label="Cross bridge"></svg>
      <p id="bridgeLabel" style="font-weight:800;margin:8px 0 4px;"></p>
      <h3 id="bridgeHeadline" style="margin:0 0 6px;font-size:15px;"></h3>
      <p id="bridgeDesc" style="margin:0 0 8px;font-size:13.5px;"></p>
      <div class="verse-box"><div id="bridgeVerseRef" class="verse-ref"></div><p id="bridgeVerseText" class="verse-text"></p></div>
    </div>
    <div id="nameCardBox" class="section-card name-card data-interactive">
      <h2 id="hdr-name">✍️ 把我的名字放進這份愛裡</h2>
      <p id="nameCardPrompt"></p>
      <p id="nameCardPlaceholder" class="block-hint"></p>
      <div class="name-card-row">
        <input id="nameCardInput" class="input-box" type="text" autocomplete="name" />
        <button type="button" class="btn-sm primary" id="btnSaveName">儲存名字</button>
      </div>
      <p id="nameCardResponse" hidden></p>
    </div>
"""

HIGHLIGHT_BODY = """
    <div class="section-card">
      <h2 id="hdr-highlights">✨ 三張重點卡</h2>
      <div id="highlightCards" class="grid-3"></div>
    </div>
"""


def replace_between(text: str, start: str, end: str, replacement: str) -> str:
    before, found, tail = text.partition(start)
    if not found:
        raise ValueError(f"start marker not found: {start[:60]}")
    _, found_end, after = tail.partition(end)
    if not found_end:
        raise ValueError(f"end marker not found: {end[:60]}")
    return before + replacement + end + after


def build_page_js() -> str:
    js = base.PAGE_JS
    js = js.replace('var LESSON = "T4-T1-L2";', 'var LESSON = "T4-T1-L3";')
    js = js.replace('var noteKey = "b100_teacher_note_" + LESSON;', 'var noteKey = "b100_teacher_note_T4-T1-L3";')
    js = js.replace("b100_l2_", "b100_l3_")
    js = js.replace("turnIdx: 0", "bridgeStep: 0")
    js = replace_between(js, "  function turnFromSlider", "  function renderQuiz()", BRIDGE_JS + "\n\n  ")
    js = replace_between(
        js,
        '    var two = pc.sin_two_sides || {};',
        '    document.getElementById("gesturesGrid")',
        """    document.getElementById("highlightCards").innerHTML = (pc.highlight_cards || []).map(function (item) {
      return '<article class="card highlight-card data-interactive"><h3 style="margin:0 0 6px;font-size:14px;">' +
        withBridge(item.title || {}) + '</h3><p style="margin:0;font-size:13px;">' + withBridge(item.body || {}) + "</p></article>";
    }).join("");

""",
    )
    js = js.replace("    renderTurnaround();", "    renderBridgeStage();\n    renderNameCard();")
    js = replace_between(
        js,
        '    document.querySelectorAll(".turn-pill")',
        '    document.getElementById("quizList")',
        """    document.querySelectorAll(".bridge-pill").forEach(function (b) {
      b.addEventListener("click", function () {
        state.bridgeStep = Number(b.getAttribute("data-bridge"));
        renderBridgeStage();
      });
    });
    var saveName = document.getElementById("btnSaveName");
    if (saveName) saveName.addEventListener("click", function () {
      var nc = pc.name_card || {};
      var input = document.getElementById("nameCardInput");
      try { localStorage.setItem(nc.storage_key || "b100_l3_name_card", input ? input.value.trim() : ""); } catch (err) {}
      renderNameCard();
    });
    var nameInput = document.getElementById("nameCardInput");
    if (nameInput) nameInput.addEventListener("keydown", function (e) {
      if (e.key === "Enter" && saveName) saveName.click();
    });
""",
    )
    js = js.replace("escapeHtml(w.term)", "withBridge(w.term || {})")
    js = js.replace(
        'var title = state.lang === "zh-Hant" ? (h.title_zh || h.title_en) : (h.title_en || h.title_zh);\n'
        '      return \'<div class="hymn-card data-interactive"><strong>🎵 \' + escapeHtml(title || "") + "</strong></div>";',
        'return \'<div class="hymn-card data-interactive"><strong>🎵 \' + withBridge(h || {}) + "</strong></div>";',
    )
    js = js.replace('progress: "第 2／6 課"', 'progress: "第 3／6 課"')
    js = js.replace('progress: "Lesson 2 / 6"', 'progress: "Lesson 3 of 6"')
    js = js.replace('progress: "Bài 2／6"', 'progress: "Bài 3／6"')
    js = js.replace('progress: "Pelajaran 2／6"', 'progress: "Pelajaran 3 dari 6"')
    headers = {
        'turn: "🔄 180° 轉向光互動", sin2: "🎯 罪的兩面", repent: "🪜 悔改五步"':
            'bridge: "🌉 十架成橋：三步進程切換", name: "✍️ 把我的名字放進這份愛裡", highlights: "✨ 三張重點卡"',
        'turn: "🔄 180° Turnaround", sin2: "🎯 Two Sides of Sin", repent: "🪜 Five Steps"':
            'bridge: "🌉 Cross Bridge: Three Steps", name: "✍️ Place My Name in This Love", highlights: "✨ Three Highlights"',
        'turn: "🔄 Quay 180°", sin2: "🎯 Hai mặt tội lỗi", repent: "🪜 Năm bước"':
            'bridge: "🌉 Cầu Thập Tự: Ba Bước", name: "✍️ Đặt Tên Tôi Trong Tình Yêu", highlights: "✨ Ba Điểm Chính"',
        'turn: "🔄 Berbalik 180°", sin2: "🎯 Dua Sisi Dosa", repent: "🪜 Lima Langkah"':
            'bridge: "🌉 Jembatan Salib: Tiga Langkah", name: "✍️ Letakkan Namaku Dalam Kasih", highlights: "✨ Tiga Sorotan"',
    }
    for old, new in headers.items():
        js = js.replace(old, new)
    js = js.replace('gest: "✋ 本課手勢（6 步）"', 'gest: "✋ 本課手勢（5 步）"')
    js = js.replace('gest: "✋ Gestures (6)"', 'gest: "✋ Gestures (5)"')
    js = js.replace('gest: "✋ Động tác (6)"', 'gest: "✋ Động tác (5)"')
    js = js.replace('gest: "✋ Gestur (6)"', 'gest: "✋ Gestur (5)"')
    js = js.replace('jumpRead: "📖 跳至完整課文（靜心讀）↓", save:', 'jumpRead: "📖 跳至完整課文（靜心讀）↓", nameSave: "儲存名字", save:')
    js = js.replace('jumpRead: "📖 Jump to full reading ↓", save:', 'jumpRead: "📖 Jump to full reading ↓", nameSave: "Save name", save:')
    js = js.replace('jumpRead: "📖 Nhảy tới bài đọc ↓", save:', 'jumpRead: "📖 Nhảy tới bài đọc ↓", nameSave: "Lưu tên", save:')
    js = js.replace('jumpRead: "📖 Loncat ke bacaan ↓", save:', 'jumpRead: "📖 Loncat ke bacaan ↓", nameSave: "Simpan nama", save:')
    js = js.replace("btnMore: ui.more, jumpReading: ui.jumpRead,", "btnMore: ui.more, jumpReading: ui.jumpRead, btnSaveName: ui.nameSave,")
    return js


def build_body(page_js: str) -> str:
    body = base.BODY
    if 'class="b100-v22-sticky"' not in body or 'src="shared/t4_course_nav.js"' not in body:
        raise ValueError("L2 base is missing the required V2.2 course chrome")
    body = body.replace(base.READING_STUB, READING_STUB).replace(base.TABS_STUB, TABS_STUB)
    body = body.replace(base.PAGE_JS, page_js)
    body = body.replace('id="lessonProgress">第 2／6 課', 'id="lessonProgress">第 3／6 課')
    body = body.replace('id="btnPrev" href="T4-T1-L1.html"', 'id="btnPrev" href="T4-T1-L2.html"')
    body = body.replace('id="btnNext" href="T4-T1-L3.html"', 'id="btnNext" href="T4-T1-L4.html"')
    body = body.replace("../../cn/T4/chapters/chapter2.html", "../../cn/T4/chapters/chapter3.html")
    body = body.replace("舊版 ch2 備查", "舊版 ch3 備查")
    body = body.replace("../../cn/T4/image_t1/image_t1_04.png", "../../cn/T4/image_t1/image_t1_03.png")
    body = body.replace("✋ 本課手勢（6 步）", "✋ 本課手勢（5 步）")
    body = replace_between(body, '    <div id="turnStage"', f"    {READING_STUB}", BRIDGE_BODY)
    body = replace_between(body, '    <div class="section-card">\n      <h2 id="hdr-sin2"', '    <div class="section-card">\n      <h2 id="hdr-gest"', HIGHLIGHT_BODY)
    body = body.replace("packs/T4-T1-L2_study_pack.js", "packs/T4-T1-L3_study_pack.js")
    body = body.replace("packs/T4-T1-L2_reading_i18n.js", "packs/T4-T1-L3_reading_i18n.js")
    return body


def main() -> None:
    page_js = build_page_js()
    body = build_body(page_js)
    css = base.INLINE_CSS + BRIDGE_CSS
    html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>T4-T1-L3｜獨生子與十字架</title>
  <link rel="stylesheet" href="shared/t4_v2_shell.css" />
  <style>{css}</style>
</head>
<body>
{body}
</body>
</html>
"""
    OUT.write_text(html, encoding="utf-8")
    print(f"Wrote {OUT} ({len(html.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()

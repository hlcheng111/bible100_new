# -*- coding: utf-8 -*-
"""Generate T4-T2-L1 from the shared V2.2.1 chrome and five-tab shell (T2 golden template)."""
from __future__ import annotations

from pathlib import Path

import gen_t4_t1_l2_v2_page as base

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "languages" / "interactive" / "t4" / "T4-T2-L1.html"

READING_STUB = """<!-- B100-READING:START 由 docs/curriculum/t2/L1.md 經 scripts/inject_curriculum_reading.py --track t2 產生；請改 .md 再重跑，勿直接改此區 -->
<details class="b100-reading zh-mother-details" id="sec-reading">
<summary><span>📖 完整課文（靜心讀）</span><span class="b100r-meta">點此展開</span></summary>
<div class="b100r-body"><p>完整閱讀將在下次編修母稿後同步至本區。</p></div>
</details>
<!-- B100-READING:END -->
<!-- B100-READING-ANCHOR：inject_curriculum_reading.py 插入點；勿刪 -->"""

TABS_STUB = """<!-- B100-TABS:START 由 docs/curriculum/t2/L1.child.md、docs/curriculum/t2/L1.advance.md、docs/curriculum/t2/L1.teacher.md 經 scripts/inject_curriculum_reading.py --track t2 產生；請改 .md 再重跑，勿直接改此區 -->
<!-- B100-TABS:END -->"""

T2_CSS = """
    :root { --c-t2:#b45309; --c-t2b:#5b21b6; --c-t2soft:#fff7ed; }
    .brand-logo{background:linear-gradient(135deg,#b45309,#5b21b6)!important}
    .brand-sub{color:var(--c-t2)!important}
    .house-stage{border-radius:16px;padding:14px;border:2px solid #fdba74;background:linear-gradient(135deg,#fff7ed,#f5f3ff)}
    .house-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin:10px 0}
    .house-card{border:2px solid #fed7aa;border-radius:14px;padding:12px;background:#fff;cursor:pointer;text-align:left;min-height:88px}
    .house-card.on{border-color:#b45309;background:linear-gradient(180deg,#ffedd5,#fff);box-shadow:0 0 0 2px rgba(180,83,9,.18)}
    .house-detail{border:2px solid #c4b5fd;border-radius:14px;padding:12px;background:#faf5ff;margin-top:8px}
    .father-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
    .father-card{border:2px solid #c4b5fd;border-radius:14px;padding:12px;background:linear-gradient(180deg,#f5f3ff,#fff);cursor:pointer;min-height:100px}
    .father-card.open{border-color:#5b21b6;background:linear-gradient(180deg,#ede9fe,#fff)}
    .father-card .flip-back{display:none;margin-top:8px;font-size:13px;font-weight:700}
    .father-card.open .flip-back{display:block}
    .prayer-box{border:2px dashed #f59e0b;border-radius:14px;padding:12px;background:#fffbeb;margin-top:10px}
    .prayer-box textarea{width:100%;min-height:72px;border:1px solid #fcd34d;border-radius:8px;padding:8px;font:inherit}
    .action48{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin-top:8px}
    .highlight-card{border-top:5px solid #b45309}
    .source-note{border-left:5px solid #5b21b6;padding:10px 12px;background:#f5f3ff;border-radius:0 12px 12px 0;margin:8px 0}
    @media(max-width:680px){.house-grid,.father-grid{grid-template-columns:1fr 1fr}}
"""

T2_BODY_MAIN = """
    <div id="houseStage" class="house-stage card data-interactive">
      <h2 id="hdr-house">🏠 禱告屋四位置 × 1234 × 主日敬拜</h2>
      <p id="houseIntro" class="block-hint"></p>
      <div class="house-grid" id="houseGrid"></div>
      <div class="house-detail" id="houseDetail"></div>
    </div>
    <div class="section-card data-interactive">
      <h2 id="hdr-father">🕊️ 父／在天上／我們</h2>
      <p id="fatherIntro" class="block-hint"></p>
      <div class="father-grid" id="fatherGrid"></div>
      <p id="fatherCare" class="source-note"></p>
      <div class="prayer-box data-interactive">
        <h3 id="prayerCardTitle" style="margin:0 0 6px;font-size:15px;"></h3>
        <label id="prayerCardPrompt" style="font-weight:800;font-size:13px;"></label>
        <textarea id="prayerCardInput" rows="3"></textarea>
        <p id="prayerCardHint" class="block-hint"></p>
        <p id="prayerCardCare" style="font-size:13px;font-weight:700;color:#7c2d12;"></p>
        <button type="button" class="btn-sm primary" id="btnSavePrayer">儲存</button>
        <span id="prayerSaveStatus"></span>
      </div>
    </div>
"""

HIGHLIGHT_BODY = """
    <div class="section-card">
      <h2 id="hdr-highlights">✨ 三張重點卡</h2>
      <div id="highlightGrid" class="grid-3"></div>
    </div>
    <div class="section-card">
      <h2 id="hdr-action48">✅ 48 小時行動</h2>
      <div class="action48">
        <button type="button" class="btn-sm primary" id="btnAction48">打卡</button>
        <span id="action48Status" style="font-weight:800;"></span>
      </div>
    </div>
"""

CHILD_EXTRA = """
    <div class="section-card child-card data-interactive" id="childReplayBox">
      <h2 id="hdr-childReplay">🔄 再玩一次</h2>
      <p id="childReplayHint" class="block-hint"></p>
      <button type="button" class="btn-sm primary" id="btnChildReplay">再玩一次</button>
      <p id="childStarScore" style="font-weight:900;color:#047857;margin-top:8px;">⭐ 集星：0 / 0</p>
    </div>
"""


def replace_between(text: str, start: str, end: str, replacement: str) -> str:
    i = text.find(start)
    j = text.find(end, i)
    if i < 0 or j < 0:
        raise ValueError(f"replace_between failed: start/end not found")
    return text[:i] + replacement + text[j:]


def build_page_js() -> str:
    js = base.PAGE_JS
    js = js.replace('var LESSON = "T4-T1-L2";', 'var LESSON = "T4-T2-L1";')
    js = js.replace('pillar: "t1"', 'pillar: "t2"')
    js = js.replace('progress: "第 2／6 課"', 'progress: "第 1／10 課"')
    js = js.replace('progress: "Lesson 2 / 6"', 'progress: "Lesson 1 / 10"')
    js = js.replace('progress: "Bài 2／6"', 'progress: "Bài 1／10"')
    js = js.replace('progress: "Pelajaran 2／6"', 'progress: "Pelajaran 1／10"')
    js = js.replace('back: "← 回 T1 過福音橋"', 'back: "← 回 T2 禱告屋"')
    js = js.replace('back: "← Back to T1 Bridge"', 'back: "← Back to T2 Prayer House"')
    js = js.replace('back: "← Về T1 Cầu Phúc Âm"', 'back: "← Về T2 Nhà Cầu Nguyện"')
    js = js.replace('back: "← Kembali ke Jembatan T1"', 'back: "← Kembali ke Rumah Doa T2"')
    js = js.replace('gest: "✋ 本課手勢（6 步）"', 'gest: "✋ 本課手勢（第 1 步）"')
    js = js.replace('gest: "✋ Gestures (6)"', 'gest: "✋ Gestures (Step 1)"')
    js = js.replace('gest: "✋ Động tác (6)"', 'gest: "✋ Động tác (Bước 1)"')
    js = js.replace('gest: "✋ Gestur (6)"', 'gest: "✋ Gestur (Langkah 1)"')

    headers = {
        'turn: "🔄 180° 轉向光互動", sin2: "🎯 罪的兩面", repent: "🪜 悔改五步"':
            'house: "🏠 禱告屋四位置 × 1234 × 主日敬拜", father: "🕊️ 父／在天上／我們", highlights: "✨ 三張重點卡", action48: "✅ 48 小時行動"',
        'turn: "🔄 180° Turnaround", sin2: "🎯 Two Sides of Sin", repent: "🪜 Five Steps"':
            'house: "🏠 Prayer House × 1234 × Sunday", father: "🕊️ Father / Heaven / Our", highlights: "✨ Three Highlights", action48: "✅ 48-hour action"',
        'turn: "🔄 Quay 180°", sin2: "🎯 Hai mặt tội lỗi", repent: "🪜 Năm bước"':
            'house: "🏠 Nhà cầu nguyện × 1234 × Chúa Nhật", father: "🕊️ Cha / Trời / Chúng ta", highlights: "✨ Ba điểm chính", action48: "✅ Hành động 48 giờ"',
        'turn: "🔄 Berbalik 180°", sin2: "🎯 Dua Sisi Dosa", repent: "🪜 Lima Langkah"':
            'house: "🏠 Rumah Doa × 1234 × Minggu", father: "🕊️ Bapa / Surga / Kami", highlights: "✨ Tiga sorotan", action48: "✅ Aksi 48 jam"',
    }
    for old, new in headers.items():
        js = js.replace(old, new)

    # Replace turnaround renderer block usage with prayer-house helpers injected before renderAll
    inject_helpers = r"""
  function loadPrayerCard() {
    var key = (pc.prayer_card && pc.prayer_card.storage_key) || "b100_t2_l1_prayer";
    try { return localStorage.getItem(key) || ""; } catch (err) { return ""; }
  }
  function savePrayerCard(text) {
    var key = (pc.prayer_card && pc.prayer_card.storage_key) || "b100_t2_l1_prayer";
    try { localStorage.setItem(key, text || ""); return true; } catch (err) { return false; }
  }
  function loadAction48() {
    var key = (pc.action48 && pc.action48.storage_key) || "b100_t2_l1_action48";
    try { return localStorage.getItem(key) === "1"; } catch (err) { return false; }
  }
  function saveAction48(on) {
    var key = (pc.action48 && pc.action48.storage_key) || "b100_t2_l1_action48";
    try { localStorage.setItem(key, on ? "1" : "0"); } catch (err) {}
  }
  function renderPrayerHouse() {
    var ph = pc.prayer_house || {};
    var intro = document.getElementById("houseIntro");
    if (intro) intro.innerHTML = withBridge(ph.intro || {});
    if (!state.housePos) state.housePos = ((ph.positions || [])[0] || {}).id || "p1";
    var grid = document.getElementById("houseGrid");
    if (grid) {
      grid.innerHTML = (ph.positions || []).map(function (p) {
        var on = state.housePos === p.id ? " on" : "";
        return '<button type="button" class="house-card' + on + '" data-house="' + escapeHtml(p.id) + '">' +
          '<strong>' + escapeHtml(p.icon || "") + " " + withBridge(p.label || {}) + "</strong></button>";
      }).join("");
    }
    var pos = (ph.positions || []).filter(function (p) { return p.id === state.housePos; })[0] || (ph.positions || [])[0] || {};
    var detail = document.getElementById("houseDetail");
    if (detail) {
      detail.innerHTML =
        '<p><strong>1234</strong> · ' + withBridge(pos.mnemonic || {}) + "</p>" +
        '<p><strong>⛪</strong> · ' + withBridge(pos.worship || {}) + "</p>" +
        '<p><strong>🙋</strong> · ' + withBridge(pos.join || {}) + "</p>";
    }
  }
  function renderFatherCards() {
    var fc = pc.father_cards || {};
    var intro = document.getElementById("fatherIntro");
    if (intro) intro.innerHTML = withBridge(fc.intro || {});
    var care = document.getElementById("fatherCare");
    if (care) care.innerHTML = withBridge(fc.care_note || {});
    var box = document.getElementById("fatherGrid");
    if (!box) return;
    box.innerHTML = (fc.items || []).map(function (card) {
      var open = (state.flipOpen || {})[card.id] ? " open" : "";
      return '<button type="button" class="father-card' + open + '" data-flip="' + escapeHtml(card.id) + '">' +
        '<div style="font-weight:900;font-size:18px;">' + withBridge(card.front || {}) + "</div>" +
        '<div class="flip-back">' + withBridge(card.back || {}) + "</div></button>";
    }).join("");
  }
  function renderPrayerCardUI() {
    var card = pc.prayer_card || {};
    var title = document.getElementById("prayerCardTitle");
    if (title) title.innerHTML = withBridge(card.title || {});
    var prompt = document.getElementById("prayerCardPrompt");
    if (prompt) prompt.innerHTML = withBridge(card.prompt || {});
    var input = document.getElementById("prayerCardInput");
    if (input && document.activeElement !== input) {
      input.value = loadPrayerCard() || tObj(card.placeholder || {}, state.lang);
      input.setAttribute("placeholder", tObj(card.placeholder || {}, state.lang));
    }
    var hint = document.getElementById("prayerCardHint");
    if (hint) hint.innerHTML = withBridge(card.save_hint || {});
    var care = document.getElementById("prayerCardCare");
    if (care) care.innerHTML = withBridge(card.care_note || {});
  }
  function renderHighlights() {
    var box = document.getElementById("highlightGrid");
    if (!box) return;
    box.innerHTML = (pc.highlight_cards || []).map(function (h) {
      return '<div class="box-soft highlight-card"><strong>' + withBridge(h.title || {}) +
        "</strong><p style=\"margin:6px 0 0;font-size:13px;font-weight:700;\">" + withBridge(h.body || {}) + "</p></div>";
    }).join("");
  }
  function renderAction48() {
    var a = pc.action48 || {};
    var on = loadAction48();
    var status = document.getElementById("action48Status");
    if (status) status.innerHTML = withBridge(on ? (a.done || {}) : (a.todo || {}));
    var btn = document.getElementById("btnAction48");
    if (btn) btn.textContent = tObj(a.label || {}, state.lang) || "48h";
  }
  function updateChildStars() {
    var c = pc.child || {};
    var total = (c.climb_qs || []).length || 0;
    var done = 0;
    (c.climb_qs || []).forEach(function (item, i) {
      if ((state.climbAns || {})[i] === true && item.ans === true) done += 1;
      if ((state.climbAns || {})[i] === false && item.ans === false) done += 1;
    });
    // also count match successes lightly via state.matchScore if present
    if (typeof state.matchScore === "number") done = Math.min(total, done + Math.floor(state.matchScore / 2));
    var el = document.getElementById("childStarScore");
    if (!el) return;
    var msgs = { "zh-Hant": "⭐ 集星：", en: "⭐ Stars: ", vi: "⭐ Sao: ", id: "⭐ Bintang: " };
    el.textContent = (msgs[state.lang] || msgs.en) + done + " / " + Math.max(total, 1);
  }
"""
    js = js.replace(
        "  function listWithBridge(itemsByLang) {",
        inject_helpers + "\n  function listWithBridge(itemsByLang) {",
    )

    # Neutralize old turn/sin/repent render calls
    js = js.replace(
        "    document.getElementById(\"microTheater\").innerHTML = withBridge(pc.micro_theater || {});",
        "    var micro = document.getElementById(\"microTheater\"); if (micro) micro.innerHTML = withBridge(pc.micro_theater || {});\n"
        "    renderPrayerHouse();\n"
        "    renderFatherCards();\n"
        "    renderPrayerCardUI();\n"
        "    renderHighlights();\n"
        "    renderAction48();\n"
        "    updateChildStars();",
    )
    # Strip L2-only sin/repent block (exact L2 source text)
    marker = '    var two = pc.sin_two_sides || {};'
    end_marker = '    document.getElementById("gesturesGrid").innerHTML = (pc.gestures || []).map(function (g) {'
    i = js.find(marker)
    j = js.find(end_marker)
    if i >= 0 and j > i:
        js = (
            js[:i]
            + '    var gGrid = document.getElementById("gesturesGrid");\n'
            + '    if (gGrid) { gGrid.innerHTML = (pc.gestures || []).map(function (g) {\n'
            + js[j + len(end_marker):]
        )
        js = js.replace(
            "escapeHtml(g.cue ? tObj(g.cue, state.lang) : \"\") + \" · \" + escapeHtml(g.verse_ref || \"\") + '</p><p style=\"margin:4px 0 0;\">' + withBridge(g.desc || {}) + \"</p></div>\";\n"
            "    }).join(\"\");",
            "escapeHtml(g.cue ? tObj(g.cue, state.lang) : \"\") + '</p><p style=\"margin:4px 0 0;\">' + withBridge(g.desc || {}) + \"</p></div>\";\n"
            "      }).join(\"\"); }\n",
            1,
        )
    js = js.replace(
        'var title = state.lang === "zh-Hant" ? (h.title_zh || h.title_en) : (h.title_en || h.title_zh);\n'
        '      return \'<div class="hymn-card data-interactive"><strong>🎵 \' + escapeHtml(title || "") + "</strong></div>";',
        'return \'<div class="hymn-card data-interactive"><strong>🎵 \' + withBridge(h || {}) + "</strong></div>";',
    )
    js = js.replace("    renderTurnaround();\n", "    // turnaround unused on T2-L1\n", 1)

    bind_extra = r"""
    var houseGrid = document.getElementById("houseGrid");
    if (houseGrid) houseGrid.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-house]");
      if (!btn) return;
      state.housePos = btn.getAttribute("data-house");
      renderPrayerHouse();
    });
    var fatherGrid = document.getElementById("fatherGrid");
    if (fatherGrid) fatherGrid.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-flip]");
      if (!btn) return;
      state.flipOpen = state.flipOpen || {};
      var id = btn.getAttribute("data-flip");
      state.flipOpen[id] = !state.flipOpen[id];
      renderFatherCards();
    });
    var btnSavePrayer = document.getElementById("btnSavePrayer");
    if (btnSavePrayer) btnSavePrayer.addEventListener("click", function () {
      var input = document.getElementById("prayerCardInput");
      var ok = savePrayerCard(input ? input.value : "");
      var st = document.getElementById("prayerSaveStatus");
      if (st) st.textContent = ok ? "✓" : "!";
    });
    var btnAction48 = document.getElementById("btnAction48");
    if (btnAction48) btnAction48.addEventListener("click", function () {
      saveAction48(true);
      renderAction48();
    });
    var btnReplay = document.getElementById("btnChildReplay");
    if (btnReplay) btnReplay.addEventListener("click", function () {
      state.climbAns = {};
      state.matchScore = 0;
      state.matchLeft = null;
      renderChild();
      updateChildStars();
    });
"""
    js = js.replace("  function bind() {", "  function bind() {" + bind_extra)

    # Soft-guard turn/sin elements that no longer exist
    js = js.replace(
        "  function renderTurnStage() {",
        "  function renderTurnStage() { return; // T2-L1 uses prayer house instead\n  function renderTurnStage_unused() {",
    )

    return js


def build_body(page_js: str) -> str:
    body = base.BODY
    if 'class="b100-v22-sticky"' not in body or 'src="shared/t4_course_nav.js"' not in body:
        raise ValueError("L2 base is missing the required V2.2 course chrome")
    body = body.replace(base.READING_STUB, READING_STUB).replace(base.TABS_STUB, TABS_STUB)
    body = body.replace(base.PAGE_JS, page_js)
    body = body.replace('id="lessonProgress">第 2／6 課', 'id="lessonProgress">第 1／10 課')
    body = body.replace('href="../../t4_t1_landing.html">← 回 T1 過福音橋', 'href="../../t4_t2_landing.html">← 回 T2 禱告屋')
    body = body.replace('id="btnPrev" href="T4-T1-L1.html"', 'id="btnPrev" href="../../t4_t2_landing.html"')
    body = body.replace('id="btnNext" href="T4-T1-L3.html"', 'id="btnNext" href="T4-T2-L2.html"')
    body = body.replace("assets/t1/T4-T1-L2_hero_notext.webp", "assets/t2/T4-T2-L1_hero_notext.webp")
    body = body.replace("✋ 本課手勢（6 步）", "✋ 本課手勢（第 1 步）")
    body = replace_between(body, '    <div id="turnStage"', f"    {READING_STUB}", T2_BODY_MAIN)
    body = replace_between(
        body,
        '    <div class="section-card">\n      <h2 id="hdr-sin2"',
        '    <div class="section-card">\n      <h2 id="hdr-gest"',
        HIGHLIGHT_BODY,
    )
    body = body.replace(
        '    <div class="section-card child-card"><h2 id="hdr-acts">🎮 活動</h2><div id="childActivities"></div></div>',
        '    <div class="section-card child-card"><h2 id="hdr-acts">🎮 活動</h2><div id="childActivities"></div></div>'
        + CHILD_EXTRA,
    )
    body = body.replace("packs/T4-T1-L2_study_pack.js", "packs/T4-T2-L1_study_pack.js")
    body = body.replace("packs/T4-T1-L2_reading_i18n.js", "packs/T4-T2-L1_reading_i18n.js")
    return body


def main() -> None:
    page_js = build_page_js()
    body = build_body(page_js)
    # Fix gesturesGrid if-wrap if broken
    body = body.replace(
        'var gGrid = document.getElementById("gesturesGrid"); if (gGrid) gGrid.innerHTML = (pc.gestures || []).map(function (g) {',
        'var gGrid = document.getElementById("gesturesGrid"); if (gGrid) { gGrid.innerHTML = (pc.gestures || []).map(function (g) {',
    )
    # close the if after join — best-effort
    body = body.replace(
        'return \'<div class="box-soft"><strong>\' + escapeHtml(g.step || "") + ". " + withBridge(g.title || {}) + "</strong><p style=\\"margin:4px 0 0;font-size:12.5px;\\">" + withBridge(g.cue || {}) + "</p><p style=\\"margin:4px 0 0;font-size:12.5px;font-weight:700;\\">" + withBridge(g.desc || {}) + "</p></div>";\n    }).join("");',
        'return \'<div class="box-soft"><strong>\' + escapeHtml(g.step || "") + ". " + withBridge(g.title || {}) + "</strong><p style=\\"margin:4px 0 0;font-size:12.5px;\\">" + withBridge(g.cue || {}) + "</p><p style=\\"margin:4px 0 0;font-size:12.5px;font-weight:700;\\">" + withBridge(g.desc || {}) + "</p></div>";\n    }).join(""); }',
    )
    css = base.INLINE_CSS + T2_CSS
    html = f"""<!DOCTYPE html>
<html lang="zh-Hant" data-pillar="t2" data-lesson="T4-T2-L1">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>T4-T2-L1｜總覽＋天上的父</title>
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

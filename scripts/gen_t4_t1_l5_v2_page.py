# -*- coding: utf-8 -*-
"""Generate T4-T1-L5 from the shared V2.2 chrome and five-tab shell."""
from __future__ import annotations

from pathlib import Path

import gen_t4_t1_l2_v2_page as base

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "languages" / "interactive" / "t4" / "T4-T1-L5.html"

READING_STUB = """<!-- B100-READING:START 由 docs/curriculum/t1/L5.md 經 scripts/inject_curriculum_reading.py --track t1 產生；請改 .md 再重跑，勿直接改此區 -->
<details class="b100-reading zh-mother-details" id="sec-reading">
<summary><span>📖 完整課文（靜心讀）</span><span class="b100r-meta">點此展開</span></summary>
<div class="b100r-body"><p>完整閱讀將在下次編修母稿後同步至本區。</p></div>
</details>
<!-- B100-READING:END -->
<!-- B100-READING-ANCHOR：inject_curriculum_reading.py 插入點；勿刪 -->"""

TABS_STUB = """<!-- B100-TABS:START 由 docs/curriculum/t1/L5.child.md、docs/curriculum/t1/L5.advance.md、docs/curriculum/t1/L5.teacher.md 經 scripts/inject_curriculum_reading.py --track t1 產生；請改 .md 再重跑，勿直接改此區 -->
<!-- B100-TABS:END -->"""

L5_CSS = """
    .testimony-box{border:2px solid #93c5fd;border-radius:16px;padding:14px;background:linear-gradient(135deg,#eff6ff,#f8fafc)}
    .testimony-box textarea{min-height:64px;resize:vertical}
    .testimony-out{margin-top:10px;padding:12px;border-radius:12px;background:#fff;border:1px dashed #60a5fa;font-weight:700;white-space:pre-wrap}
    .check7{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px;margin-top:8px}
    .check7 label{display:flex;gap:8px;align-items:flex-start;font-size:12.5px;font-weight:700;background:#fff;border:1px solid #e2e8f0;border-radius:10px;padding:8px}
    .flip-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
    .flip-card{border:2px solid #cbd5e1;border-radius:14px;padding:12px;background:#fff;cursor:pointer;min-height:110px;transition:background .25s,border-color .25s}
    .flip-card.flipped{background:#ecfdf5;border-color:#34d399}
    .flip-card .flip-back{display:none}
    .flip-card.flipped .flip-front{display:none}
    .flip-card.flipped .flip-back{display:block}
    .tool-pills{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}
    .tool-pill{border:1.5px solid var(--line);background:#fff;border-radius:999px;padding:6px 12px;font-size:12px;font-weight:800}
    .tool-pill.active{background:#1d4ed8;color:#fff;border-color:#1d4ed8}
    .tool-panel{border:1px solid #bfdbfe;border-radius:12px;padding:12px;background:#fff}
    .highlight-card{border-top:5px solid #0f766e}
    .bead-row{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin:10px 0}
    .bead{width:44px;height:44px;border-radius:50%;border:3px solid #fff;box-shadow:0 2px 8px rgba(15,23,42,.18);cursor:pointer;opacity:.45;transition:transform .2s,opacity .2s}
    .bead.on{opacity:1;transform:scale(1.12)}
    .relay-box{border:2px solid #6ee7b7;border-radius:14px;padding:12px;background:linear-gradient(180deg,#ecfdf5,#fff);margin-top:8px}
    .action48{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin-top:8px}
    @media(max-width:680px){.flip-grid,.check7{grid-template-columns:1fr}}
"""

L5_JS = r"""
  function renderTestimony() {
    var tb = pc.testimony_builder || {};
    var prompts = tb.prompts || {};
    var ex = tb.gentle_examples || {};
    var map = [
      ["before", "testimonyBefore", "lblBefore"],
      ["meet_jesus", "testimonyMeet", "lblMeet"],
      ["now_hope", "testimonyNow", "lblNow"]
    ];
    map.forEach(function (row) {
      var lab = document.getElementById(row[2]);
      if (lab) lab.innerHTML = withBridge(prompts[row[0]] || {});
      var ta = document.getElementById(row[1]);
      if (ta && !ta.dataset.bound) {
        ta.dataset.bound = "1";
      }
    });
    var key = tb.storage_key || "b100_l5_testimony";
    var saved = {};
    try { saved = JSON.parse(localStorage.getItem(key) || "{}"); } catch (err) { saved = {}; }
    ["before", "meet", "now"].forEach(function (k, i) {
      var id = ["testimonyBefore", "testimonyMeet", "testimonyNow"][i];
      var el = document.getElementById(id);
      if (el && document.activeElement !== el) el.value = saved[k] || "";
    });
    var list = document.getElementById("check7List");
    if (list) {
      var checks = saved.checks || {};
      list.innerHTML = (tb.checklist_7 || []).map(function (item, i) {
        var on = !!checks["c" + i];
        return '<label><input type="checkbox" data-check7="' + i + '"' + (on ? " checked" : "") + " /> <span>" +
          withBridge(item) + "</span></label>";
      }).join("");
    }
    composeTestimony();
  }

  function composeTestimony() {
    var a = (document.getElementById("testimonyBefore") || {}).value || "";
    var b = (document.getElementById("testimonyMeet") || {}).value || "";
    var c = (document.getElementById("testimonyNow") || {}).value || "";
    var out = document.getElementById("testimonyOut");
    if (!out) return;
    var parts = [a.trim(), b.trim(), c.trim()].filter(Boolean);
    out.textContent = parts.join("\n\n");
  }

  function saveTestimony() {
    var tb = pc.testimony_builder || {};
    var key = tb.storage_key || "b100_l5_testimony";
    var checks = {};
    document.querySelectorAll("[data-check7]").forEach(function (cb) {
      checks["c" + cb.getAttribute("data-check7")] = !!cb.checked;
    });
    var payload = {
      before: (document.getElementById("testimonyBefore") || {}).value || "",
      meet: (document.getElementById("testimonyMeet") || {}).value || "",
      now: (document.getElementById("testimonyNow") || {}).value || "",
      checks: checks
    };
    try { localStorage.setItem(key, JSON.stringify(payload)); } catch (err) {}
    composeTestimony();
  }

  function renderFlipCards() {
    var box = document.getElementById("flipGrid");
    if (!box) return;
    var flipped = state.flipOpen || {};
    box.innerHTML = (pc.flip_cards || []).map(function (card, i) {
      var on = !!flipped[i];
      return '<button type="button" class="flip-card data-interactive' + (on ? " flipped" : "") +
        '" data-flip="' + i + '"><div class="flip-front"><strong>' + withBridge(card.front || {}) +
        '</strong></div><div class="flip-back"><strong>' + withBridge(card.back || {}) +
        "</strong></div></button>";
    }).join("");
  }

  function renderGospelTools() {
    var tools = pc.gospel_tools || [];
    var idx = state.toolIdx || 0;
    var pills = document.getElementById("toolPills");
    if (pills) {
      pills.innerHTML = tools.map(function (t, i) {
        return '<button type="button" class="tool-pill' + (i === idx ? " active" : "") +
          '" data-tool="' + i + '">' + withBridge(t.title || {}) + "</button>";
      }).join("");
    }
    var t = tools[idx] || tools[0] || {};
    var panel = document.getElementById("toolPanel");
    if (panel) {
      panel.innerHTML = "<p style=\"margin:0 0 8px;font-weight:700;\">" + withBridge(t.body || {}) +
        '</p><p class="block-hint" style="margin:0;">' + withBridge(t.note || {}) + "</p>";
    }
  }

  function renderAction48() {
    var chk = document.getElementById("action48Check");
    if (chk) {
      try { chk.checked = localStorage.getItem("b100_l5_action48") === "1"; } catch (err) { chk.checked = false; }
    }
    var lab = document.getElementById("action48Label");
    if (lab) {
      var labs = {
        "zh-Hant": "48 小時內：對一位信任的人練習三句話見證（本機打卡）",
        en: "Within 48 hours: practice your three-sentence testimony with someone you trust (local check-in)",
        vi: "Trong 48 giờ: luyện lời chứng ba câu với người tin cậy (đánh dấu cục bộ)",
        id: "Dalam 48 jam: latih kesaksian tiga kalimat dengan orang tepercaya (centang lokal)"
      };
      lab.textContent = labs[state.lang] || labs.en;
    }
  }

  function renderChildGames() {
    var beads = ((pc.child || {}).bead_colors) || ((pc.gospel_tools || [])[1] || {}).beads || [];
    var row = document.getElementById("beadRow");
    if (row) {
      row.innerHTML = beads.map(function (b, i) {
        var on = (state.beadOn || {})[b.id || i];
        return '<button type="button" class="bead' + (on ? " on" : "") + '" data-bead="' +
          escapeHtml(b.id || String(i)) + '" style="background:' + escapeHtml(b.hex || "#94a3b8") +
          '" title="' + escapeHtml(tObj(b.label || {}, state.lang)) + '" aria-label="bead"></button>';
      }).join("");
    }
    var story = document.getElementById("beadStory");
    if (story) {
      var active = null;
      beads.forEach(function (b) { if ((state.beadOn || {})[b.id]) active = b; });
      if (active) story.innerHTML = "<strong>" + withBridge(active.label || {}) + "</strong> — " + withBridge(active.story || {});
      else {
        var hints = {
          "zh-Hant": "點擊五顆珠子，逐顆亮起並看該色故事。",
          en: "Tap the five beads to light each color and read its story.",
          vi: "Chạm năm hạt để sáng từng màu và xem câu chuyện.",
          id: "Ketuk lima manik untuk menyalakan tiap warna dan membaca ceritanya."
        };
        story.textContent = hints[state.lang] || hints.en;
      }
    }
    var relay = document.getElementById("relayScore");
    if (relay) {
      var msgs = {
        "zh-Hant": "⭐ 三句話／愛心行動集星：" + (state.relayStars || 0) + " / 3",
        en: "⭐ Three-sentence / kindness stars: " + (state.relayStars || 0) + " / 3",
        vi: "⭐ Sao ba câu / hành động yêu thương: " + (state.relayStars || 0) + " / 3",
        id: "⭐ Bintang tiga kalimat / tindakan kasih: " + (state.relayStars || 0) + " / 3"
      };
      relay.textContent = msgs[state.lang] || msgs.en;
    }
  }
"""

L5_BODY = """
    <div id="testimonyBox" class="testimony-box card data-interactive">
      <h2 id="hdr-testimony">🗣️ 30 秒／三段見證組裝器</h2>
      <p class="block-hint" id="lblBefore"></p>
      <textarea id="testimonyBefore" class="input-box" rows="3"></textarea>
      <p class="block-hint" id="lblMeet" style="margin-top:8px;"></p>
      <textarea id="testimonyMeet" class="input-box" rows="3"></textarea>
      <p class="block-hint" id="lblNow" style="margin-top:8px;"></p>
      <textarea id="testimonyNow" class="input-box" rows="3"></textarea>
      <div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:10px;">
        <button type="button" class="btn-sm" id="btnExample">套用溫柔範例</button>
        <button type="button" class="btn-sm primary" id="btnSaveTestimony">儲存本機</button>
        <button type="button" class="btn-sm" id="btnCopyTestimony">一鍵複製</button>
      </div>
      <div class="testimony-out" id="testimonyOut"></div>
      <h3 style="margin:12px 0 6px;font-size:14px;" id="hdr-check7">✅ 見證七個留意（自檢）</h3>
      <div class="check7" id="check7List"></div>
    </div>
    <div class="section-card data-interactive">
      <h2 id="hdr-flip">🔄 自然分享 vs 強迫推銷</h2>
      <p class="block-hint">點卡片翻面，破除推銷／辯論焦慮。</p>
      <div class="flip-grid" id="flipGrid"></div>
    </div>
    <div class="section-card data-interactive">
      <h2 id="hdr-tools">🧰 三種福音工具速查</h2>
      <div class="tool-pills" id="toolPills"></div>
      <div class="tool-panel" id="toolPanel"></div>
    </div>
"""

HIGHLIGHT_BODY = """
    <div class="section-card">
      <h2 id="hdr-highlights">✨ 三張重點卡</h2>
      <div id="highlightCards" class="grid-3"></div>
      <div class="action48">
        <label style="font-weight:800;display:flex;gap:8px;align-items:center;">
          <input type="checkbox" id="action48Check" />
          <span id="action48Label">48 小時行動打卡</span>
        </label>
      </div>
    </div>
"""

CHILD_GAMES_BODY = """
    <div class="section-card child-card data-interactive" id="beadGame">
      <h3 style="margin:0 0 6px;">🟢 五色珠手環</h3>
      <div class="bead-row" id="beadRow"></div>
      <p id="beadStory" style="font-weight:700;"></p>
      <button type="button" class="btn-sm" id="btnBeadReset">再玩一次</button>
    </div>
    <div class="relay-box data-interactive" id="relayGame">
      <h3 style="margin:0 0 6px;">💛 三句話好消息＋愛心行動</h3>
      <p id="relayScore" style="font-weight:800;color:#047857;"></p>
      <button type="button" class="btn-sm primary" id="btnRelayStar">完成一步（集星）</button>
      <button type="button" class="btn-sm" id="btnRelayReset">再玩一次</button>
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
    js = js.replace('var LESSON = "T4-T1-L2";', 'var LESSON = "T4-T1-L5";')
    js = js.replace('var noteKey = "b100_teacher_note_" + LESSON;', 'var noteKey = "b100_teacher_note_T4-T1-L5";')
    js = js.replace("b100_l2_", "b100_l5_")
    js = js.replace(
        "turnIdx: 0\n  };",
        "toolIdx: 0,\n    flipOpen: {},\n    beadOn: {},\n    relayStars: 0\n  };",
    )
    js = replace_between(js, "  function turnFromSlider", "  function renderQuiz()", L5_JS + "\n\n  ")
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
    js = js.replace(
        "    renderTurnaround();\n    renderQuiz();\n    renderChild();",
        "    renderTestimony();\n    renderFlipCards();\n    renderGospelTools();\n    renderAction48();\n    renderQuiz();\n    renderChild();\n    renderChildGames();",
    )
    js = js.replace(
        'if (act) act.innerHTML = "<ul>" + (c.activities || []).map(function (x) { return "<li class=\\"card data-interactive\\">" + withBridge(x) + "</li>"; }).join("") + "</ul>";',
        'if (act) act.innerHTML = "<ul>" + (c.activities || []).map(function (x) { return "<li class=\\"card data-interactive\\">" + withBridge(x) + "</li>"; }).join("") + "</ul>";\n    renderChildGames();',
    )
    js = replace_between(
        js,
        '    document.querySelectorAll(".turn-pill")',
        '    document.getElementById("quizList")',
        """    ["testimonyBefore", "testimonyMeet", "testimonyNow"].forEach(function (id) {
      var el = document.getElementById(id);
      if (el) el.addEventListener("input", function () { composeTestimony(); });
    });
    var btnEx = document.getElementById("btnExample");
    if (btnEx) btnEx.addEventListener("click", function () {
      var ex = (pc.testimony_builder || {}).gentle_examples || {};
      var b = document.getElementById("testimonyBefore");
      var m = document.getElementById("testimonyMeet");
      var n = document.getElementById("testimonyNow");
      if (b) b.value = tObj(ex.before || {}, state.lang);
      if (m) m.value = tObj(ex.meet_jesus || {}, state.lang);
      if (n) n.value = tObj(ex.now_hope || {}, state.lang);
      saveTestimony();
    });
    var btnSave = document.getElementById("btnSaveTestimony");
    if (btnSave) btnSave.addEventListener("click", saveTestimony);
    var btnCopy = document.getElementById("btnCopyTestimony");
    if (btnCopy) btnCopy.addEventListener("click", function () {
      var text = (document.getElementById("testimonyOut") || {}).textContent || "";
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).catch(function () {});
      }
    });
    var checkList = document.getElementById("check7List");
    if (checkList) checkList.addEventListener("change", saveTestimony);
    document.getElementById("flipGrid").addEventListener("click", function (e) {
      var b = e.target.closest("[data-flip]");
      if (!b) return;
      var i = Number(b.getAttribute("data-flip"));
      state.flipOpen = state.flipOpen || {};
      state.flipOpen[i] = !state.flipOpen[i];
      renderFlipCards();
    });
    document.getElementById("toolPills").addEventListener("click", function (e) {
      var b = e.target.closest("[data-tool]");
      if (!b) return;
      state.toolIdx = Number(b.getAttribute("data-tool"));
      renderGospelTools();
    });
    var a48 = document.getElementById("action48Check");
    if (a48) a48.addEventListener("change", function () {
      try { localStorage.setItem("b100_l5_action48", a48.checked ? "1" : "0"); } catch (err) {}
    });
    document.getElementById("beadRow").addEventListener("click", function (e) {
      var b = e.target.closest("[data-bead]");
      if (!b) return;
      var id = b.getAttribute("data-bead");
      state.beadOn = state.beadOn || {};
      state.beadOn[id] = !state.beadOn[id];
      try {
        var saved = JSON.parse(localStorage.getItem("b100_l5_climb_stars") || "{}");
        saved.beads = Object.keys(state.beadOn).filter(function (k) { return state.beadOn[k]; }).length;
        localStorage.setItem("b100_l5_climb_stars", JSON.stringify(saved));
      } catch (err) {}
      renderChildGames();
      renderChildStars();
    });
    var beadReset = document.getElementById("btnBeadReset");
    if (beadReset) beadReset.addEventListener("click", function () {
      state.beadOn = {};
      renderChildGames();
      renderChildStars();
    });
    var btnRelay = document.getElementById("btnRelayStar");
    if (btnRelay) btnRelay.addEventListener("click", function () {
      state.relayStars = Math.min(3, (state.relayStars || 0) + 1);
      try {
        var saved2 = JSON.parse(localStorage.getItem("b100_l5_climb_stars") || "{}");
        saved2.relay = state.relayStars;
        localStorage.setItem("b100_l5_climb_stars", JSON.stringify(saved2));
      } catch (err2) {}
      renderChildGames();
      renderChildStars();
    });
    var btnRelayReset = document.getElementById("btnRelayReset");
    if (btnRelayReset) btnRelayReset.addEventListener("click", function () {
      state.relayStars = 0;
      try {
        var saved3 = JSON.parse(localStorage.getItem("b100_l5_climb_stars") || "{}");
        saved3.relay = 0;
        localStorage.setItem("b100_l5_climb_stars", JSON.stringify(saved3));
      } catch (err3) {}
      renderChildGames();
      renderChildStars();
    });
""",
    )
    js = js.replace(
        """  function renderChildStars() {
    var c = pc.child || {};
    var saved = JSON.parse(localStorage.getItem("b100_l5_climb_stars") || "{}");
    var total = (c.climb_qs || []).length;
    var done = 0;
    (c.climb_qs || []).forEach(function (item, i) { if (saved["c" + i]) done++; });
    var el = document.getElementById("childStarScore");
    if (!el || !total) return;
    var msgs = { "zh-Hant": "⭐ 集星：", en: "⭐ Stars: ", vi: "⭐ Sao: ", id: "⭐ Bintang: " };
    el.textContent = (msgs[state.lang] || msgs.en) + done + " / " + total;
  }""",
        """  function renderChildStars() {
    var c = pc.child || {};
    var saved = {};
    try { saved = JSON.parse(localStorage.getItem("b100_l5_climb_stars") || "{}"); } catch (err) { saved = {}; }
    var total = (c.climb_qs || []).length + 2;
    var done = 0;
    (c.climb_qs || []).forEach(function (item, i) { if (saved["c" + i]) done++; });
    if ((saved.beads || 0) >= 1) done++;
    if ((saved.relay || 0) >= 1) done++;
    if ((state.relayStars || 0) === 0 && saved.relay) state.relayStars = Number(saved.relay) || 0;
    var el = document.getElementById("childStarScore");
    if (!el) return;
    var msgs = { "zh-Hant": "⭐ 集星：", en: "⭐ Stars: ", vi: "⭐ Sao: ", id: "⭐ Bintang: " };
    el.textContent = (msgs[state.lang] || msgs.en) + done + " / " + total;
  }""",
    )
    js = js.replace("escapeHtml(w.term)", "withBridge(w.term || {})")
    js = js.replace(
        'var title = state.lang === "zh-Hant" ? (h.title_zh || h.title_en) : (h.title_en || h.title_zh);\n'
        '      return \'<div class="hymn-card data-interactive"><strong>🎵 \' + escapeHtml(title || "") + "</strong></div>";',
        'return \'<div class="hymn-card data-interactive"><strong>🎵 \' + withBridge(h || {}) + "</strong></div>";',
    )
    js = js.replace('progress: "第 2／6 課"', 'progress: "第 5／6 課"')
    js = js.replace('progress: "Lesson 2 / 6"', 'progress: "Lesson 5 of 6"')
    js = js.replace('progress: "Bài 2／6"', 'progress: "Bài 5／6"')
    js = js.replace('progress: "Pelajaran 2／6"', 'progress: "Pelajaran 5 dari 6"')
    headers = {
        'turn: "🔄 180° 轉向光互動", sin2: "🎯 罪的兩面", repent: "🪜 悔改五步"':
            'testimony: "🗣️ 30 秒／三段見證組裝器", flip: "🔄 自然分享 vs 強迫推銷", tools: "🧰 三種福音工具速查", highlights: "✨ 三張重點卡", check7: "✅ 見證七個留意（自檢）"',
        'turn: "🔄 180° Turnaround", sin2: "🎯 Two Sides of Sin", repent: "🪜 Five Steps"':
            'testimony: "🗣️ 30s / Three-Part Testimony Builder", flip: "🔄 Natural Share vs Hard Sell", tools: "🧰 Three Gospel Tools", highlights: "✨ Three Highlights", check7: "✅ Seven Care Checks"',
        'turn: "🔄 Quay 180°", sin2: "🎯 Hai mặt tội lỗi", repent: "🪜 Năm bước"':
            'testimony: "🗣️ Bộ ghép lời chứng 30 giây", flip: "🔄 Chia sẻ tự nhiên vs ép bán", tools: "🧰 Ba công cụ Tin Lành", highlights: "✨ Ba điểm chính", check7: "✅ Bảy lưu ý tự kiểm"',
        'turn: "🔄 Berbalik 180°", sin2: "🎯 Dua Sisi Dosa", repent: "🪜 Lima Langkah"':
            'testimony: "🗣️ Perakit kesaksian 30 detik", flip: "🔄 Berbagi alami vs jualan paksa", tools: "🧰 Tiga alat Injil", highlights: "✨ Tiga sorotan", check7: "✅ Tujuh pemeriksaan"',
    }
    for old, new in headers.items():
        js = js.replace(old, new)
    js = js.replace('gest: "✋ 本課手勢（6 步）"', 'gest: "✋ 本課手勢（5 步）"')
    js = js.replace('gest: "✋ Gestures (6)"', 'gest: "✋ Gestures (5)"')
    js = js.replace('gest: "✋ Động tác (6)"', 'gest: "✋ Động tác (5)"')
    js = js.replace('gest: "✋ Gestur (6)"', 'gest: "✋ Gestur (5)"')
    js = js.replace(
        'if (sch) sch.innerHTML = "<ul>" + (app.schedule || []).map(function (x) { return "<li class=\\"card data-interactive\\">" + withBridge(x) + "</li>"; }).join("") + "</ul>";',
        'if (sch) sch.innerHTML = "<ul>" + (app.schedule || []).map(function (x) { return "<li class=\\"card data-interactive\\">" + withBridge(x) + "</li>"; }).join("") + "</ul>" +'
        ' ((app.tools || []).length ? "<h3 style=\\"margin:12px 0 6px;font-size:14px;\\">🛠️</h3><ul>" + (app.tools || []).map(function (x) { return "<li class=\\"card data-interactive\\">" + withBridge(x) + "</li>"; }).join("") + "</ul>" : "");',
    )
    return js


def build_body(page_js: str) -> str:
    body = base.BODY
    if 'class="b100-v22-sticky"' not in body or 'src="shared/t4_course_nav.js"' not in body:
        raise ValueError("L2 base is missing the required V2.2 course chrome")
    body = body.replace(base.READING_STUB, READING_STUB).replace(base.TABS_STUB, TABS_STUB)
    body = body.replace(base.PAGE_JS, page_js)
    body = body.replace('id="lessonProgress">第 2／6 課', 'id="lessonProgress">第 5／6 課')
    body = body.replace('id="btnPrev" href="T4-T1-L1.html"', 'id="btnPrev" href="T4-T1-L4.html"')
    body = body.replace('id="btnNext" href="T4-T1-L3.html"', 'id="btnNext" href="T4-T1-L6.html"')
    body = body.replace("assets/t1/T4-T1-L2_hero_notext.webp", "assets/t1/T4-T1-L5_hero_notext.webp")
    body = body.replace("../../cn/T4/image_t1/image_t1_04.png", "../../cn/T4/image_t1/image_t1_06.png")
    body = body.replace("✋ 本課手勢（6 步）", "✋ 本課手勢（5 步）")
    body = replace_between(body, '    <div id="turnStage"', f"    {READING_STUB}", L5_BODY)
    body = replace_between(
        body,
        '    <div class="section-card">\n      <h2 id="hdr-sin2"',
        '    <div class="section-card">\n      <h2 id="hdr-gest"',
        HIGHLIGHT_BODY,
    )
    body = body.replace(
        '    <div class="section-card child-card"><h2 id="hdr-acts">🎮 活動</h2><div id="childActivities"></div></div>',
        '    <div class="section-card child-card"><h2 id="hdr-acts">🎮 活動</h2><div id="childActivities"></div>'
        + CHILD_GAMES_BODY
        + "</div>",
    )
    body = body.replace("packs/T4-T1-L2_study_pack.js", "packs/T4-T1-L5_study_pack.js")
    body = body.replace("packs/T4-T1-L2_reading_i18n.js", "packs/T4-T1-L5_reading_i18n.js")
    return body


def main() -> None:
    page_js = build_page_js()
    body = build_body(page_js)
    css = base.INLINE_CSS + L5_CSS
    html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>T4-T1-L5｜佈道法精選</title>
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

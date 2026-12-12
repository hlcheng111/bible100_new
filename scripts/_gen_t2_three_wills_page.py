# -*- coding: utf-8 -*-
"""Shared V2.2.1 page builder for T2 L2–L4 (three petitions)."""
from __future__ import annotations

from pathlib import Path

import gen_t4_t1_l2_v2_page as base

ROOT = Path(__file__).resolve().parents[1]
PAGE_DIR = ROOT / "languages" / "interactive" / "t4"

T2_CSS = """
    :root { --c-t2:#b45309; --c-t2b:#5b21b6; --c-t2soft:#fff7ed; }
    .brand-logo{background:linear-gradient(135deg,#b45309,#5b21b6)!important}
    .brand-sub{color:var(--c-t2)!important}
    .t2-stage{border-radius:16px;padding:14px;border:2px solid #fdba74;background:linear-gradient(135deg,#fff7ed,#f5f3ff)}
    .t2-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin:10px 0}
    .t2-card{border:2px solid #fed7aa;border-radius:14px;padding:12px;background:#fff;cursor:pointer;text-align:left;min-height:88px}
    .t2-card.on,.t2-card.open{border-color:#b45309;background:linear-gradient(180deg,#ffedd5,#fff);box-shadow:0 0 0 2px rgba(180,83,9,.18)}
    .t2-card .flip-back{display:none;margin-top:8px;font-size:13px;font-weight:700}
    .t2-card.open .flip-back{display:block}
    .t2-detail{border:2px solid #c4b5fd;border-radius:14px;padding:12px;background:#faf5ff;margin-top:8px}
    .prayer-box{border:2px dashed #f59e0b;border-radius:14px;padding:12px;background:#fffbeb;margin-top:10px}
    .prayer-box textarea{width:100%;min-height:72px;border:1px solid #fcd34d;border-radius:8px;padding:8px;font:inherit}
    .action48{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin-top:8px}
    .highlight-card{border-top:5px solid #b45309}
    .source-note{border-left:5px solid #5b21b6;padding:10px 12px;background:#f5f3ff;border-radius:0 12px 12px 0;margin:8px 0}
    @media(max-width:680px){.t2-grid{grid-template-columns:1fr}}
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

LESSON_META = {
    2: {
        "title_zh": "願人都尊你的名為聖",
        "progress": ("第 2／10 課", "Lesson 2 / 10", "Bài 2／10", "Pelajaran 2／10"),
        "gest": ("✋ 本課手勢（第 2 步）", "✋ Gestures (Step 2)", "✋ Động tác (Bước 2)", "✋ Gestur (Langkah 2)"),
        "prev": "T4-T2-L1.html",
        "next": "T4-T2-L3.html",
        "hdr_a": (
            "🕊️ 神的名字小卡",
            "🕊️ Name cards",
            "🕊️ Thẻ danh Chúa",
            "🕊️ Kartu nama",
        ),
        "hdr_b": (
            "✨ 聖的兩面",
            "✨ Two sides of holy",
            "✨ Hai mặt thánh",
            "✨ Dua sisi kudus",
        ),
        "body_main": """
    <div id="nameStage" class="t2-stage card data-interactive">
      <h2 id="hdr-names">🕊️ 神的名字小卡</h2>
      <p id="nameIntro" class="block-hint"></p>
      <div class="t2-grid" id="nameGrid"></div>
    </div>
    <div class="section-card data-interactive">
      <h2 id="hdr-holy">✨ 聖的兩面</h2>
      <p id="holyIntro" class="block-hint"></p>
      <div class="t2-grid" id="holyGrid"></div>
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
""",
        "render_js": r"""
  function loadPrayerCard() {
    var key = (pc.prayer_card && pc.prayer_card.storage_key) || "b100_t2_l2_prayer";
    try { return localStorage.getItem(key) || ""; } catch (err) { return ""; }
  }
  function savePrayerCard(text) {
    var key = (pc.prayer_card && pc.prayer_card.storage_key) || "b100_t2_l2_prayer";
    try { localStorage.setItem(key, text || ""); return true; } catch (err) { return false; }
  }
  function loadAction48() {
    var key = (pc.action48 && pc.action48.storage_key) || "b100_t2_l2_action48";
    try { return localStorage.getItem(key) === "1"; } catch (err) { return false; }
  }
  function saveAction48(on) {
    var key = (pc.action48 && pc.action48.storage_key) || "b100_t2_l2_action48";
    try { localStorage.setItem(key, on ? "1" : "0"); } catch (err) {}
  }
  function renderNameCards() {
    var nc = pc.name_cards || {};
    var intro = document.getElementById("nameIntro");
    if (intro) intro.innerHTML = withBridge(nc.intro || {});
    var box = document.getElementById("nameGrid");
    if (!box) return;
    box.innerHTML = (nc.items || []).map(function (card) {
      var open = (state.flipOpen || {})[card.id] ? " open" : "";
      return '<button type="button" class="t2-card' + open + '" data-flip="' + escapeHtml(card.id) + '">' +
        '<div style="font-weight:900;font-size:16px;">' + withBridge(card.front || {}) + "</div>" +
        '<div class="flip-back">' + withBridge(card.back || {}) + "</div></button>";
    }).join("");
  }
  function renderHolySides() {
    var hs = pc.holy_sides || {};
    var intro = document.getElementById("holyIntro");
    if (intro) intro.innerHTML = withBridge(hs.intro || {});
    var box = document.getElementById("holyGrid");
    if (!box) return;
    box.innerHTML = (hs.items || []).map(function (card) {
      var open = (state.flipOpen2 || {})[card.id] ? " open" : "";
      return '<button type="button" class="t2-card' + open + '" data-flip2="' + escapeHtml(card.id) + '">' +
        '<div style="font-weight:900;font-size:16px;">' + withBridge(card.front || {}) + "</div>" +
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
    if (typeof state.matchScore === "number") done = Math.min(total, done + Math.floor(state.matchScore / 2));
    var el = document.getElementById("childStarScore");
    if (!el) return;
    var msgs = { "zh-Hant": "⭐ 集星：", en: "⭐ Stars: ", vi: "⭐ Sao: ", id: "⭐ Bintang: " };
    el.textContent = (msgs[state.lang] || msgs.en) + done + " / " + Math.max(total, 1);
  }
""",
        "render_calls": "renderNameCards();\n    renderHolySides();\n    renderPrayerCardUI();\n    renderHighlights();\n    renderAction48();\n    updateChildStars();",
        "bind_extra": r"""
    var nameGrid = document.getElementById("nameGrid");
    if (nameGrid) nameGrid.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-flip]");
      if (!btn) return;
      state.flipOpen = state.flipOpen || {};
      var id = btn.getAttribute("data-flip");
      state.flipOpen[id] = !state.flipOpen[id];
      renderNameCards();
    });
    var holyGrid = document.getElementById("holyGrid");
    if (holyGrid) holyGrid.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-flip2]");
      if (!btn) return;
      state.flipOpen2 = state.flipOpen2 || {};
      var id = btn.getAttribute("data-flip2");
      state.flipOpen2[id] = !state.flipOpen2[id];
      renderHolySides();
    });
""",
    },
    3: {
        "title_zh": "願你的國降臨",
        "progress": ("第 3／10 課", "Lesson 3 / 10", "Bài 3／10", "Pelajaran 3／10"),
        "gest": ("✋ 本課手勢（第 3 步）", "✋ Gestures (Step 3)", "✋ Động tác (Bước 3)", "✋ Gestur (Langkah 3)"),
        "prev": "T4-T2-L2.html",
        "next": "T4-T2-L4.html",
        "hdr_a": ("👑 國度小卡", "👑 Kingdom cards", "👑 Thẻ nước Chúa", "👑 Kartu kerajaan"),
        "hdr_b": ("🙏 請神作王", "🙏 Invite God to reign", "🙏 Mời Chúa trị vì", "🙏 Undang Allah memerintah"),
        "body_main": """
    <div id="kingStage" class="t2-stage card data-interactive">
      <h2 id="hdr-kingdom">👑 國度小卡</h2>
      <p id="kingIntro" class="block-hint"></p>
      <div class="t2-grid" id="kingGrid"></div>
    </div>
    <div class="section-card data-interactive">
      <h2 id="hdr-reign">🙏 請神作王</h2>
      <p id="reignIntro" class="block-hint"></p>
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
""",
        "render_js": r"""
  function loadPrayerCard() {
    var key = (pc.prayer_card && pc.prayer_card.storage_key) || "b100_t2_l3_prayer";
    try { return localStorage.getItem(key) || ""; } catch (err) { return ""; }
  }
  function savePrayerCard(text) {
    var key = (pc.prayer_card && pc.prayer_card.storage_key) || "b100_t2_l3_prayer";
    try { localStorage.setItem(key, text || ""); return true; } catch (err) { return false; }
  }
  function loadAction48() {
    var key = (pc.action48 && pc.action48.storage_key) || "b100_t2_l3_action48";
    try { return localStorage.getItem(key) === "1"; } catch (err) { return false; }
  }
  function saveAction48(on) {
    var key = (pc.action48 && pc.action48.storage_key) || "b100_t2_l3_action48";
    try { localStorage.setItem(key, on ? "1" : "0"); } catch (err) {}
  }
  function renderKingdomCards() {
    var kc = pc.kingdom_cards || {};
    var intro = document.getElementById("kingIntro");
    if (intro) intro.innerHTML = withBridge(kc.intro || {});
    var box = document.getElementById("kingGrid");
    if (!box) return;
    box.innerHTML = (kc.items || []).map(function (card) {
      var open = (state.flipOpen || {})[card.id] ? " open" : "";
      return '<button type="button" class="t2-card' + open + '" data-flip="' + escapeHtml(card.id) + '">' +
        '<div style="font-weight:900;font-size:16px;">' + withBridge(card.front || {}) + "</div>" +
        '<div class="flip-back">' + withBridge(card.back || {}) + "</div></button>";
    }).join("");
  }
  function renderPrayerCardUI() {
    var card = pc.prayer_card || {};
    var rp = pc.reign_prompt || {};
    var title = document.getElementById("prayerCardTitle");
    if (title) title.innerHTML = withBridge(card.title || {});
    var prompt = document.getElementById("prayerCardPrompt");
    if (prompt) prompt.innerHTML = withBridge(card.prompt || rp.intro || {});
    var reignIntro = document.getElementById("reignIntro");
    if (reignIntro) reignIntro.innerHTML = withBridge(rp.intro || {});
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
    if (typeof state.matchScore === "number") done = Math.min(total, done + Math.floor(state.matchScore / 2));
    var el = document.getElementById("childStarScore");
    if (!el) return;
    var msgs = { "zh-Hant": "⭐ 集星：", en: "⭐ Stars: ", vi: "⭐ Sao: ", id: "⭐ Bintang: " };
    el.textContent = (msgs[state.lang] || msgs.en) + done + " / " + Math.max(total, 1);
  }
""",
        "render_calls": "renderKingdomCards();\n    renderPrayerCardUI();\n    renderHighlights();\n    renderAction48();\n    updateChildStars();",
        "bind_extra": r"""
    var kingGrid = document.getElementById("kingGrid");
    if (kingGrid) kingGrid.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-flip]");
      if (!btn) return;
      state.flipOpen = state.flipOpen || {};
      var id = btn.getAttribute("data-flip");
      state.flipOpen[id] = !state.flipOpen[id];
      renderKingdomCards();
    });
""",
    },
    4: {
        "title_zh": "願你的旨意行在地上，如同行在天上",
        "progress": ("第 4／10 課", "Lesson 4 / 10", "Bài 4／10", "Pelajaran 4／10"),
        "gest": ("✋ 本課手勢（第 4 步）", "✋ Gestures (Step 4)", "✋ Động tác (Bước 4)", "✋ Gestur (Langkah 4)"),
        "prev": "T4-T2-L3.html",
        "next": "T4-T2-L5.html",
        "hdr_a": ("📖 四步驟", "📖 Four steps", "📖 Bốn bước", "📖 Empat langkah"),
        "hdr_b": ("✅ 兩個準則", "✅ Two tests", "✅ Hai tiêu chuẩn", "✅ Dua ujian"),
        "body_main": """
    <div id="willStage" class="t2-stage card data-interactive">
      <h2 id="hdr-will">📖 四步驟</h2>
      <p id="willIntro" class="block-hint"></p>
      <div class="t2-grid" id="willGrid"></div>
    </div>
    <div class="section-card data-interactive">
      <h2 id="hdr-tests">✅ 兩個準則</h2>
      <p id="testIntro" class="block-hint"></p>
      <div class="t2-grid" id="testGrid"></div>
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
""",
        "render_js": r"""
  function loadPrayerCard() {
    var key = (pc.prayer_card && pc.prayer_card.storage_key) || "b100_t2_l4_prayer";
    try { return localStorage.getItem(key) || ""; } catch (err) { return ""; }
  }
  function savePrayerCard(text) {
    var key = (pc.prayer_card && pc.prayer_card.storage_key) || "b100_t2_l4_prayer";
    try { localStorage.setItem(key, text || ""); return true; } catch (err) { return false; }
  }
  function loadAction48() {
    var key = (pc.action48 && pc.action48.storage_key) || "b100_t2_l4_action48";
    try { return localStorage.getItem(key) === "1"; } catch (err) { return false; }
  }
  function saveAction48(on) {
    var key = (pc.action48 && pc.action48.storage_key) || "b100_t2_l4_action48";
    try { localStorage.setItem(key, on ? "1" : "0"); } catch (err) {}
  }
  function renderWillSteps() {
    var ws = pc.will_steps || {};
    var intro = document.getElementById("willIntro");
    if (intro) intro.innerHTML = withBridge(ws.intro || {});
    var box = document.getElementById("willGrid");
    if (!box) return;
    box.innerHTML = (ws.items || []).map(function (card) {
      var open = (state.flipOpen || {})[card.id] ? " open" : "";
      return '<button type="button" class="t2-card' + open + '" data-flip="' + escapeHtml(card.id) + '">' +
        '<div style="font-weight:900;font-size:16px;">' + withBridge(card.front || {}) + "</div>" +
        '<div class="flip-back">' + withBridge(card.back || {}) + "</div></button>";
    }).join("");
  }
  function renderDecisionTests() {
    var dt = pc.decision_tests || {};
    var intro = document.getElementById("testIntro");
    if (intro) intro.innerHTML = withBridge(dt.intro || {});
    var box = document.getElementById("testGrid");
    if (!box) return;
    box.innerHTML = (dt.items || []).map(function (card) {
      var open = (state.flipOpen2 || {})[card.id] ? " open" : "";
      return '<button type="button" class="t2-card' + open + '" data-flip2="' + escapeHtml(card.id) + '">' +
        '<div style="font-weight:900;font-size:16px;">' + withBridge(card.front || {}) + "</div>" +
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
    if (typeof state.matchScore === "number") done = Math.min(total, done + Math.floor(state.matchScore / 2));
    var el = document.getElementById("childStarScore");
    if (!el) return;
    var msgs = { "zh-Hant": "⭐ 集星：", en: "⭐ Stars: ", vi: "⭐ Sao: ", id: "⭐ Bintang: " };
    el.textContent = (msgs[state.lang] || msgs.en) + done + " / " + Math.max(total, 1);
  }
""",
        "render_calls": "renderWillSteps();\n    renderDecisionTests();\n    renderPrayerCardUI();\n    renderHighlights();\n    renderAction48();\n    updateChildStars();",
        "bind_extra": r"""
    var willGrid = document.getElementById("willGrid");
    if (willGrid) willGrid.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-flip]");
      if (!btn) return;
      state.flipOpen = state.flipOpen || {};
      var id = btn.getAttribute("data-flip");
      state.flipOpen[id] = !state.flipOpen[id];
      renderWillSteps();
    });
    var testGrid = document.getElementById("testGrid");
    if (testGrid) testGrid.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-flip2]");
      if (!btn) return;
      state.flipOpen2 = state.flipOpen2 || {};
      var id = btn.getAttribute("data-flip2");
      state.flipOpen2[id] = !state.flipOpen2[id];
      renderDecisionTests();
    });
""",
    },
}


def replace_between(text: str, start: str, end: str, replacement: str) -> str:
    i = text.find(start)
    j = text.find(end, i)
    if i < 0 or j < 0:
        raise ValueError("replace_between failed")
    return text[:i] + replacement + text[j:]


def build_page_js(n: int) -> str:
    meta = LESSON_META[n]
    unit = f"T4-T2-L{n}"
    js = base.PAGE_JS
    js = js.replace('var LESSON = "T4-T1-L2";', f'var LESSON = "{unit}";')
    js = js.replace('pillar: "t1"', 'pillar: "t2"')
    prog = meta["progress"]
    gest = meta["gest"]
    js = js.replace('progress: "第 2／6 課"', f'progress: "{prog[0]}"')
    js = js.replace('progress: "Lesson 2 / 6"', f'progress: "{prog[1]}"')
    js = js.replace('progress: "Bài 2／6"', f'progress: "{prog[2]}"')
    js = js.replace('progress: "Pelajaran 2／6"', f'progress: "{prog[3]}"')
    js = js.replace('back: "← 回 T1 過福音橋"', 'back: "← 回 T2 禱告屋"')
    js = js.replace('back: "← Back to T1 Bridge"', 'back: "← Back to T2 Prayer House"')
    js = js.replace('back: "← Về T1 Cầu Phúc Âm"', 'back: "← Về T2 Nhà Cầu Nguyện"')
    js = js.replace('back: "← Kembali ke Jembatan T1"', 'back: "← Kembali ke Rumah Doa T2"')
    js = js.replace('gest: "✋ 本課手勢（6 步）"', f'gest: "{gest[0]}"')
    js = js.replace('gest: "✋ Gestures (6)"', f'gest: "{gest[1]}"')
    js = js.replace('gest: "✋ Động tác (6)"', f'gest: "{gest[2]}"')
    js = js.replace('gest: "✋ Gestur (6)"', f'gest: "{gest[3]}"')

    ha, hb = meta["hdr_a"], meta["hdr_b"]
    headers = {
        'turn: "🔄 180° 轉向光互動", sin2: "🎯 罪的兩面", repent: "🪜 悔改五步"':
            f'names: "{ha[0]}", holy: "{hb[0]}", kingdom: "{ha[0]}", reign: "{hb[0]}", will: "{ha[0]}", tests: "{hb[0]}", highlights: "✨ 三張重點卡", action48: "✅ 48 小時行動"',
        'turn: "🔄 180° Turnaround", sin2: "🎯 Two Sides of Sin", repent: "🪜 Five Steps"':
            f'names: "{ha[1]}", holy: "{hb[1]}", kingdom: "{ha[1]}", reign: "{hb[1]}", will: "{ha[1]}", tests: "{hb[1]}", highlights: "✨ Three Highlights", action48: "✅ 48-hour action"',
        'turn: "🔄 Quay 180°", sin2: "🎯 Hai mặt tội lỗi", repent: "🪜 Năm bước"':
            f'names: "{ha[2]}", holy: "{hb[2]}", kingdom: "{ha[2]}", reign: "{hb[2]}", will: "{ha[2]}", tests: "{hb[2]}", highlights: "✨ Ba điểm chính", action48: "✅ Hành động 48 giờ"',
        'turn: "🔄 Berbalik 180°", sin2: "🎯 Dua Sisi Dosa", repent: "🪜 Lima Langkah"':
            f'names: "{ha[3]}", holy: "{hb[3]}", kingdom: "{ha[3]}", reign: "{hb[3]}", will: "{ha[3]}", tests: "{hb[3]}", highlights: "✨ Tiga sorotan", action48: "✅ Aksi 48 jam"',
    }
    for old, new in headers.items():
        js = js.replace(old, new)

    js = js.replace(
        "  function listWithBridge(itemsByLang) {",
        meta["render_js"] + "\n  function listWithBridge(itemsByLang) {",
    )
    js = js.replace(
        "    document.getElementById(\"microTheater\").innerHTML = withBridge(pc.micro_theater || {});",
        "    var micro = document.getElementById(\"microTheater\"); if (micro) micro.innerHTML = withBridge(pc.micro_theater || {});\n"
        f"    {meta['render_calls']}",
    )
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
    js = js.replace("    renderTurnaround();\n", f"    // turnaround unused on {unit}\n", 1)

    bind_extra = meta["bind_extra"] + r"""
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
    js = js.replace(
        "  function renderTurnStage() {",
        f"  function renderTurnStage() {{ return; // {unit}\n  function renderTurnStage_unused() {{",
    )
    return js


def build_body(n: int, page_js: str) -> str:
    meta = LESSON_META[n]
    unit = f"T4-T2-L{n}"
    reading_stub = f"""<!-- B100-READING:START 由 docs/curriculum/t2/L{n}.md 經 scripts/inject_curriculum_reading.py --track t2 產生；請改 .md 再重跑，勿直接改此區 -->
<details class="b100-reading zh-mother-details" id="sec-reading">
<summary><span>📖 完整課文（靜心讀）</span><span class="b100r-meta">點此展開</span></summary>
<div class="b100r-body"><p>完整閱讀將在下次編修母稿後同步至本區。</p></div>
</details>
<!-- B100-READING:END -->
<!-- B100-READING-ANCHOR：inject_curriculum_reading.py 插入點；勿刪 -->"""
    tabs_stub = f"""<!-- B100-TABS:START 由 docs/curriculum/t2/L{n}.child.md、docs/curriculum/t2/L{n}.advance.md、docs/curriculum/t2/L{n}.teacher.md 經 scripts/inject_curriculum_reading.py --track t2 產生；請改 .md 再重跑，勿直接改此區 -->
<!-- B100-TABS:END -->"""

    body = base.BODY
    body = body.replace(base.READING_STUB, reading_stub).replace(base.TABS_STUB, tabs_stub)
    body = body.replace(base.PAGE_JS, page_js)
    body = body.replace('id="lessonProgress">第 2／6 課', f'id="lessonProgress">{meta["progress"][0]}')
    body = body.replace('href="../../t4_t1_landing.html">← 回 T1 過福音橋', 'href="../../t4_t2_landing.html">← 回 T2 禱告屋')
    body = body.replace('id="btnPrev" href="T4-T1-L1.html"', f'id="btnPrev" href="{meta["prev"]}"')
    body = body.replace('id="btnNext" href="T4-T1-L3.html"', f'id="btnNext" href="{meta["next"]}"')
    body = body.replace("assets/t1/T4-T1-L2_hero_notext.webp", f"assets/t2/{unit}_hero_notext.webp")
    body = body.replace("✋ 本課手勢（6 步）", meta["gest"][0])
    body = replace_between(body, '    <div id="turnStage"', f"    {reading_stub}", meta["body_main"])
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
    body = body.replace("packs/T4-T1-L2_study_pack.js", f"packs/{unit}_study_pack.js")
    body = body.replace("packs/T4-T1-L2_reading_i18n.js", f"packs/{unit}_reading_i18n.js")
    return body


def generate_lesson(n: int) -> Path:
    meta = LESSON_META[n]
    unit = f"T4-T2-L{n}"
    out = PAGE_DIR / f"{unit}.html"
    page_js = build_page_js(n)
    body = build_body(n, page_js)
    css = base.INLINE_CSS + T2_CSS
    html = f"""<!DOCTYPE html>
<html lang="zh-Hant" data-pillar="t2" data-lesson="{unit}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{unit}｜{meta["title_zh"]}</title>
  <link rel="stylesheet" href="shared/t4_v2_shell.css" />
  <style>{css}</style>
</head>
<body>
{body}
</body>
</html>
"""
    out.write_text(html, encoding="utf-8")
    print(f"Wrote {out} ({len(html.encode('utf-8'))} bytes)")
    return out

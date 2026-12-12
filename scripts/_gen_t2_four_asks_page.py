# -*- coding: utf-8 -*-
"""V2.2.1 page builder for T2 L5–L7 (first three asks). Reuses L2–L4 chrome helpers."""
from __future__ import annotations

from pathlib import Path

import _gen_t2_three_wills_page as base_gen

# Shared render helpers reused via string templates
_COMMON_RENDER_TAIL = r"""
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
"""

_PRAYER_BOX = """
      <div class="prayer-box data-interactive">
        <h3 id="prayerCardTitle" style="margin:0 0 6px;font-size:15px;"></h3>
        <label id="prayerCardPrompt" style="font-weight:800;font-size:13px;"></label>
        <textarea id="prayerCardInput" rows="3"></textarea>
        <p id="prayerCardHint" class="block-hint"></p>
        <p id="prayerCardCare" style="font-size:13px;font-weight:700;color:#7c2d12;"></p>
        <button type="button" class="btn-sm primary" id="btnSavePrayer">儲存</button>
        <span id="prayerSaveStatus"></span>
      </div>
"""


def _storage_fns(key_prayer: str, key_action: str) -> str:
    return f"""
  function loadPrayerCard() {{
    var key = (pc.prayer_card && pc.prayer_card.storage_key) || "{key_prayer}";
    try {{ return localStorage.getItem(key) || ""; }} catch (err) {{ return ""; }}
  }}
  function savePrayerCard(text) {{
    var key = (pc.prayer_card && pc.prayer_card.storage_key) || "{key_prayer}";
    try {{ localStorage.setItem(key, text || ""); return true; }} catch (err) {{ return false; }}
  }}
  function loadAction48() {{
    var key = (pc.action48 && pc.action48.storage_key) || "{key_action}";
    try {{ return localStorage.getItem(key) === "1"; }} catch (err) {{ return false; }}
  }}
  function saveAction48(on) {{
    var key = (pc.action48 && pc.action48.storage_key) || "{key_action}";
    try {{ localStorage.setItem(key, on ? "1" : "0"); }} catch (err) {{}}
  }}
"""


def _flip_grid_render(pc_key: str, intro_id: str, grid_id: str, state_key: str, data_attr: str) -> str:
    return f"""
  function renderFlipGrid_{pc_key}() {{
    var src = pc.{pc_key} || {{}};
    var intro = document.getElementById("{intro_id}");
    if (intro) intro.innerHTML = withBridge(src.intro || {{}});
    var box = document.getElementById("{grid_id}");
    if (!box) return;
    box.innerHTML = (src.items || []).map(function (card) {{
      var open = (state.{state_key} || {{}})[card.id] ? " open" : "";
      return '<button type="button" class="t2-card' + open + '" data-{data_attr}="' + escapeHtml(card.id) + '">' +
        '<div style="font-weight:900;font-size:16px;">' + withBridge(card.front || {{}}) + "</div>" +
        '<div class="flip-back">' + withBridge(card.back || {{}}) + "</div></button>";
    }}).join("");
  }}
"""


LESSON_META = {
    5: {
        "title_zh": "我們日用的飲食，今日賜給我們",
        "progress": ("第 5／10 課", "Lesson 5 / 10", "Bài 5／10", "Pelajaran 5／10"),
        "gest": ("✋ 本課手勢（第 5 步）", "✋ Gestures (Step 5)", "✋ Động tác (Bước 5)", "✋ Gestur (Langkah 5)"),
        "prev": "T4-T2-L4.html",
        "next": "T4-T2-L6.html",
        "hdr_a": ("🍞 嗎哪四點", "🍞 Manna points", "🍞 Bốn điểm ma-na", "🍞 Poin manna"),
        "hdr_b": ("📝 三件功課", "📝 Three lessons", "📝 Ba bài học", "📝 Tiga pelajaran"),
        "body_main": f"""
    <div id="mannaStage" class="t2-stage card data-interactive">
      <h2 id="hdr-manna">🍞 嗎哪四點</h2>
      <p id="mannaIntro" class="block-hint"></p>
      <div class="t2-grid" id="mannaGrid"></div>
    </div>
    <div class="section-card data-interactive">
      <h2 id="hdr-triad">📝 三件功課</h2>
      <p id="triadIntro" class="block-hint"></p>
      <div class="t2-grid" id="triadGrid"></div>
{_PRAYER_BOX}
    </div>
""",
        "render_js": _storage_fns("b100_t2_l5_prayer", "b100_t2_l5_action48")
        + _flip_grid_render("manna_cards", "mannaIntro", "mannaGrid", "flipOpen", "flip")
        + _flip_grid_render("lesson_triad", "triadIntro", "triadGrid", "flipOpen2", "flip2")
        + """
  function renderMannaCards() { renderFlipGrid_manna_cards(); }
  function renderLessonTriad() { renderFlipGrid_lesson_triad(); }
"""
        + _COMMON_RENDER_TAIL,
        "render_calls": "renderMannaCards();\n    renderLessonTriad();\n    renderPrayerCardUI();\n    renderHighlights();\n    renderAction48();\n    updateChildStars();",
        "bind_extra": r"""
    var mannaGrid = document.getElementById("mannaGrid");
    if (mannaGrid) mannaGrid.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-flip]");
      if (!btn) return;
      state.flipOpen = state.flipOpen || {};
      var id = btn.getAttribute("data-flip");
      state.flipOpen[id] = !state.flipOpen[id];
      renderMannaCards();
    });
    var triadGrid = document.getElementById("triadGrid");
    if (triadGrid) triadGrid.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-flip2]");
      if (!btn) return;
      state.flipOpen2 = state.flipOpen2 || {};
      var id = btn.getAttribute("data-flip2");
      state.flipOpen2[id] = !state.flipOpen2[id];
      renderLessonTriad();
    });
""",
    },
    6: {
        "title_zh": "免我們的債，如同我們免了人的債",
        "progress": ("第 6／10 課", "Lesson 6 / 10", "Bài 6／10", "Pelajaran 6／10"),
        "gest": ("✋ 本課手勢（第 6 步）", "✋ Gestures (Step 6)", "✋ Động tác (Bước 6)", "✋ Gestur (Langkah 6)"),
        "prev": "T4-T2-L5.html",
        "next": "T4-T2-L7.html",
        "hdr_a": ("🕊️ 饒恕是／不是", "🕊️ Forgiveness is / is not", "🕊️ Tha thứ là / không phải", "🕊️ Pengampunan adalah / bukan"),
        "hdr_b": ("🪜 求赦與過程", "🪜 Confess & process", "🪜 Xin tha & quá trình", "🪜 Mengaku & proses"),
        "body_main": f"""
    <div id="forgiveStage" class="t2-stage card data-interactive">
      <h2 id="hdr-forgive">🕊️ 饒恕是／不是</h2>
      <p id="forgiveIntro" class="block-hint"></p>
      <div class="t2-grid" id="forgiveGrid"></div>
    </div>
    <div class="section-card data-interactive">
      <h2 id="hdr-process">🪜 求赦與過程</h2>
      <p id="processIntro" class="block-hint"></p>
      <div class="t2-grid" id="processGrid"></div>
{_PRAYER_BOX}
    </div>
""",
        "render_js": _storage_fns("b100_t2_l6_prayer", "b100_t2_l6_action48")
        + _flip_grid_render("forgive_cards", "forgiveIntro", "forgiveGrid", "flipOpen", "flip")
        + _flip_grid_render("process_steps", "processIntro", "processGrid", "flipOpen2", "flip2")
        + """
  function renderForgiveCards() { renderFlipGrid_forgive_cards(); }
  function renderProcessSteps() { renderFlipGrid_process_steps(); }
"""
        + _COMMON_RENDER_TAIL,
        "render_calls": "renderForgiveCards();\n    renderProcessSteps();\n    renderPrayerCardUI();\n    renderHighlights();\n    renderAction48();\n    updateChildStars();",
        "bind_extra": r"""
    var forgiveGrid = document.getElementById("forgiveGrid");
    if (forgiveGrid) forgiveGrid.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-flip]");
      if (!btn) return;
      state.flipOpen = state.flipOpen || {};
      var id = btn.getAttribute("data-flip");
      state.flipOpen[id] = !state.flipOpen[id];
      renderForgiveCards();
    });
    var processGrid = document.getElementById("processGrid");
    if (processGrid) processGrid.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-flip2]");
      if (!btn) return;
      state.flipOpen2 = state.flipOpen2 || {};
      var id = btn.getAttribute("data-flip2");
      state.flipOpen2[id] = !state.flipOpen2[id];
      renderProcessSteps();
    });
""",
    },
    7: {
        "title_zh": "不叫我們遇見試探",
        "progress": ("第 7／10 課", "Lesson 7 / 10", "Bài 7／10", "Pelajaran 7／10"),
        "gest": ("✋ 本課手勢（第 7 步）", "✋ Gestures (Step 7)", "✋ Động tác (Bước 7)", "✋ Gestur (Langkah 7)"),
        "prev": "T4-T2-L6.html",
        "next": "T4-T2-L8.html",
        "hdr_a": ("🛤️ 試探與出路", "🛤️ Temptation & way out", "🛤️ Cám dỗ & lối thoát", "🛤️ Pencobaan & jalan keluar"),
        "hdr_b": ("🤝 守望小卡", "🤝 Watchcare card", "🤝 Thẻ canh giữ", "🤝 Kartu saling jaga"),
        "body_main": f"""
    <div id="temptStage" class="t2-stage card data-interactive">
      <h2 id="hdr-tempt">🛤️ 試探與出路</h2>
      <p id="temptIntro" class="block-hint"></p>
      <div class="t2-grid" id="temptGrid"></div>
    </div>
    <div class="section-card data-interactive">
      <h2 id="hdr-watch">🤝 守望小卡</h2>
      <p id="watchIntro" class="block-hint"></p>
{_PRAYER_BOX}
    </div>
""",
        "render_js": _storage_fns("b100_t2_l7_prayer", "b100_t2_l7_action48")
        + _flip_grid_render("tempt_cards", "temptIntro", "temptGrid", "flipOpen", "flip")
        + """
  function renderTemptCards() { renderFlipGrid_tempt_cards(); }
  function renderWatchIntro() {
    var wp = pc.watch_prompt || {};
    var intro = document.getElementById("watchIntro");
    if (intro) intro.innerHTML = withBridge(wp.intro || {});
  }
"""
        + _COMMON_RENDER_TAIL,
        "render_calls": "renderTemptCards();\n    renderWatchIntro();\n    renderPrayerCardUI();\n    renderHighlights();\n    renderAction48();\n    updateChildStars();",
        "bind_extra": r"""
    var temptGrid = document.getElementById("temptGrid");
    if (temptGrid) temptGrid.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-flip]");
      if (!btn) return;
      state.flipOpen = state.flipOpen || {};
      var id = btn.getAttribute("data-flip");
      state.flipOpen[id] = !state.flipOpen[id];
      renderTemptCards();
    });
""",
    },
    8: {
        "title_zh": "救我們脫離兇惡",
        "progress": ("第 8／10 課", "Lesson 8 / 10", "Bài 8／10", "Pelajaran 8／10"),
        "gest": ("✋ 本課手勢（第 8 步）", "✋ Gestures (Step 8)", "✋ Động tác (Bước 8)", "✋ Gestur (Langkah 8)"),
        "prev": "T4-T2-L7.html",
        "next": "T4-T2-L9.html",
        "hdr_a": ("🛡️ 保護四圖", "🛡️ Four protection pictures", "🛡️ Bốn tranh bảo vệ", "🛡️ Empat gambar perlindungan"),
        "hdr_b": ("🌿 正視惡・不恐懼", "🌿 Face evil · no fear", "🌿 Nhìn điều ác · không sợ", "🌿 Hadapi jahat · tanpa takut"),
        "body_main": f"""
    <div id="shieldStage" class="t2-stage card data-interactive">
      <h2 id="hdr-shield">🛡️ 保護四圖</h2>
      <p id="shieldIntro" class="block-hint"></p>
      <div class="t2-grid" id="shieldGrid"></div>
    </div>
    <div class="section-card data-interactive">
      <h2 id="hdr-stand">🌿 正視惡・不恐懼</h2>
      <p id="standIntro" class="block-hint"></p>
      <div class="t2-grid" id="standGrid"></div>
{_PRAYER_BOX}
    </div>
""",
        "render_js": _storage_fns("b100_t2_l8_prayer", "b100_t2_l8_action48")
        + _flip_grid_render("shield_cards", "shieldIntro", "shieldGrid", "flipOpen", "flip")
        + _flip_grid_render("stand_cards", "standIntro", "standGrid", "flipOpen2", "flip2")
        + """
  function renderShieldCards() { renderFlipGrid_shield_cards(); }
  function renderStandCards() { renderFlipGrid_stand_cards(); }
"""
        + _COMMON_RENDER_TAIL,
        "render_calls": "renderShieldCards();\n    renderStandCards();\n    renderPrayerCardUI();\n    renderHighlights();\n    renderAction48();\n    updateChildStars();",
        "bind_extra": r"""
    var shieldGrid = document.getElementById("shieldGrid");
    if (shieldGrid) shieldGrid.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-flip]");
      if (!btn) return;
      state.flipOpen = state.flipOpen || {};
      var id = btn.getAttribute("data-flip");
      state.flipOpen[id] = !state.flipOpen[id];
      renderShieldCards();
    });
    var standGrid = document.getElementById("standGrid");
    if (standGrid) standGrid.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-flip2]");
      if (!btn) return;
      state.flipOpen2 = state.flipOpen2 || {};
      var id = btn.getAttribute("data-flip2");
      state.flipOpen2[id] = !state.flipOpen2[id];
      renderStandCards();
    });
""",
    },
    9: {
        "title_zh": "國度、權柄、榮耀全是你的，阿們",
        "progress": ("第 9／10 課", "Lesson 9 / 10", "Bài 9／10", "Pelajaran 9／10"),
        "gest": ("✋ 本課手勢（第 9–10 步）", "✋ Gestures (Steps 9–10)", "✋ Động tác (Bước 9–10)", "✋ Gestur (Langkah 9–10)"),
        "prev": "T4-T2-L8.html",
        "next": "T4-T2-L10.html",
        "hdr_a": ("👑 四個是你的", "👑 Four 'Thine'", "👑 Bốn 'thuộc về Ngài'", "👑 Empat 'milik-Mu'"),
        "hdr_b": ("🙏 阿們", "🙏 Amen", "🙏 A-men", "🙏 Amin"),
        "body_main": f"""
    <div id="thineStage" class="t2-stage card data-interactive">
      <h2 id="hdr-thine">👑 四個是你的</h2>
      <p id="thineIntro" class="block-hint"></p>
      <div class="t2-grid" id="thineGrid"></div>
    </div>
    <div class="section-card data-interactive">
      <h2 id="hdr-amen">🙏 阿們</h2>
      <p id="amenIntro" class="block-hint"></p>
      <div class="t2-grid" id="amenGrid"></div>
{_PRAYER_BOX}
    </div>
""",
        "render_js": _storage_fns("b100_t2_l9_prayer", "b100_t2_l9_action48")
        + _flip_grid_render("thine_cards", "thineIntro", "thineGrid", "flipOpen", "flip")
        + _flip_grid_render("amen_cards", "amenIntro", "amenGrid", "flipOpen2", "flip2")
        + """
  function renderThineCards() { renderFlipGrid_thine_cards(); }
  function renderAmenCards() { renderFlipGrid_amen_cards(); }
"""
        + _COMMON_RENDER_TAIL,
        "render_calls": "renderThineCards();\n    renderAmenCards();\n    renderPrayerCardUI();\n    renderHighlights();\n    renderAction48();\n    updateChildStars();",
        "bind_extra": r"""
    var thineGrid = document.getElementById("thineGrid");
    if (thineGrid) thineGrid.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-flip]");
      if (!btn) return;
      state.flipOpen = state.flipOpen || {};
      var id = btn.getAttribute("data-flip");
      state.flipOpen[id] = !state.flipOpen[id];
      renderThineCards();
    });
    var amenGrid = document.getElementById("amenGrid");
    if (amenGrid) amenGrid.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-flip2]");
      if (!btn) return;
      state.flipOpen2 = state.flipOpen2 || {};
      var id = btn.getAttribute("data-flip2");
      state.flipOpen2[id] = !state.flipOpen2[id];
      renderAmenCards();
    });
""",
    },
    10: {
        "title_zh": "每天與天父同行",
        "progress": ("第 10／10 課", "Lesson 10 / 10", "Bài 10／10", "Pelajaran 10／10"),
        "gest": ("✋ 本課手勢（10 步全劇）", "✋ Gestures (all 10 steps)", "✋ Động tác (cả 10 bước)", "✋ Gestur (10 langkah lengkap)"),
        "prev": "T4-T2-L9.html",
        "next": "T4-T2-L10.html",
        "hide_next": True,
        "hdr_a": ("🏡 每天節奏", "🏡 Daily rhythm", "🏡 Nhịp mỗi ngày", "🏡 Irama harian"),
        "hdr_b": ("🎉 結業接力", "🎉 Graduation relay", "🎉 Tốt nghiệp", "🎉 Kelulusan"),
        "body_main": f"""
    <div id="rhythmStage" class="t2-stage card data-interactive">
      <h2 id="hdr-rhythm">🏡 每天節奏</h2>
      <p id="rhythmIntro" class="block-hint"></p>
      <div class="t2-grid" id="rhythmGrid"></div>
    </div>
    <div class="section-card data-interactive" id="gradCard">
      <h2 id="hdr-grad">🎉 T2 禱告屋結業 → 前往 T3 認信路</h2>
      <p id="gradIntro" class="block-hint"></p>
      <p class="action48">
        <a class="btn-sm" id="linkBackT2" href="../../t4_t2_landing.html">回看 T2 禱告屋</a>
        <a class="btn-sm primary" id="linkGoT3" href="../../t4_t3_landing.html">前往 T3 認信路</a>
      </p>
{_PRAYER_BOX}
    </div>
""",
        "render_js": _storage_fns("b100_t2_l10_prayer", "b100_t2_l10_action48")
        + _flip_grid_render("rhythm_cards", "rhythmIntro", "rhythmGrid", "flipOpen", "flip")
        + """
  function renderRhythmCards() { renderFlipGrid_rhythm_cards(); }
  function renderGradCard() {
    var g = pc.grad_card || {};
    var intro = document.getElementById("gradIntro");
    if (intro) intro.innerHTML = withBridge(g.intro || {});
    var t2 = document.getElementById("linkBackT2");
    if (t2) {
      t2.textContent = tObj(g.back_t2 || {}, state.lang) || t2.textContent;
      if (g.href_t2) t2.setAttribute("href", g.href_t2);
    }
    var t3 = document.getElementById("linkGoT3");
    if (t3) {
      t3.textContent = tObj(g.go_t3 || {}, state.lang) || t3.textContent;
      if (g.href_t3) t3.setAttribute("href", g.href_t3);
    }
    var hdr = document.getElementById("hdr-grad");
    if (hdr && g.title) hdr.innerHTML = withBridge(g.title);
    var nxt = document.getElementById("btnNext");
    if (nxt) { nxt.hidden = true; nxt.style.display = "none"; }
  }
"""
        + _COMMON_RENDER_TAIL,
        "render_calls": "renderRhythmCards();\n    renderGradCard();\n    renderPrayerCardUI();\n    renderHighlights();\n    renderAction48();\n    updateChildStars();",
        "bind_extra": r"""
    var rhythmGrid = document.getElementById("rhythmGrid");
    if (rhythmGrid) rhythmGrid.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-flip]");
      if (!btn) return;
      state.flipOpen = state.flipOpen || {};
      var id = btn.getAttribute("data-flip");
      state.flipOpen[id] = !state.flipOpen[id];
      renderRhythmCards();
    });
""",
    },
}

base_gen.LESSON_META = LESSON_META


def generate_lesson(n: int) -> Path:
    path = base_gen.generate_lesson(n)
    meta = LESSON_META[n]
    if meta.get("hide_next"):
        text = path.read_text(encoding="utf-8")
        text = text.replace('id="btnNext"', 'id="btnNext" hidden')
        path.write_text(text, encoding="utf-8")
        print(f"Hid next button on {path.name}")
    return path


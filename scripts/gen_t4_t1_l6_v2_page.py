# -*- coding: utf-8 -*-
"""Generate T4-T1-L6 from the shared V2.2 chrome and five-tab shell."""
from __future__ import annotations

from pathlib import Path

import gen_t4_t1_l2_v2_page as base

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "languages" / "interactive" / "t4" / "T4-T1-L6.html"

READING_STUB = """<!-- B100-READING:START 由 docs/curriculum/t1/L6.md 經 scripts/inject_curriculum_reading.py --track t1 產生；請改 .md 再重跑，勿直接改此區 -->
<details class="b100-reading zh-mother-details" id="sec-reading">
<summary><span>📖 完整課文（靜心讀）</span><span class="b100r-meta">點此展開</span></summary>
<div class="b100r-body"><p>完整閱讀將在下次編修母稿後同步至本區。</p></div>
</details>
<!-- B100-READING:END -->
<!-- B100-READING-ANCHOR：inject_curriculum_reading.py 插入點；勿刪 -->"""

TABS_STUB = """<!-- B100-TABS:START 由 docs/curriculum/t1/L6.child.md、docs/curriculum/t1/L6.advance.md、docs/curriculum/t1/L6.teacher.md 經 scripts/inject_curriculum_reading.py --track t1 產生；請改 .md 再重跑，勿直接改此區 -->
<!-- B100-TABS:END -->"""

L6_CSS = """
    .beat-stage{border-radius:16px;padding:14px;border:2px solid #86efac;background:linear-gradient(135deg,#ecfdf5,#fff)}
    .beat-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin:10px 0}
    .beat-card{border:2px solid #a7f3d0;border-radius:14px;padding:12px;background:#fff;cursor:pointer;text-align:left}
    .beat-card.on{border-color:#059669;background:linear-gradient(180deg,#d1fae5,#fff);box-shadow:0 0 0 2px rgba(5,150,105,.18)}
    .birthday-box{border:2px dashed #fbbf24;border-radius:14px;padding:12px;background:#fffbeb;margin-top:10px}
    .birthday-box input{width:100%;max-width:280px;border:1px solid #fcd34d;border-radius:8px;padding:8px;font:inherit;margin:4px 0 8px}
    .flip-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
    .flip-card{border:2px solid #93c5fd;border-radius:14px;padding:12px;background:linear-gradient(180deg,#eff6ff,#fff);cursor:pointer;min-height:110px}
    .flip-card.open{border-color:#2563eb;background:linear-gradient(180deg,#dbeafe,#fff)}
    .flip-card .flip-back{display:none;margin-top:8px;font-size:13px;font-weight:700}
    .flip-card.open .flip-back{display:block}
    .grad-box{border:2px solid #c4b5fd;border-radius:16px;padding:14px;background:linear-gradient(135deg,#f5f3ff,#ecfdf5)}
    .grad-links{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
    .tree-box{border:2px solid #6ee7b7;border-radius:14px;padding:12px;background:linear-gradient(180deg,#ecfdf5,#fff);margin:8px 0}
    .tree-svg{display:block;width:100%;max-width:280px;height:180px;margin:8px auto;border-radius:12px;background:rgba(255,255,255,.9)}
    .tree-steps{display:flex;flex-wrap:wrap;gap:6px;justify-content:center}
    .tree-steps .btn-sm.active{background:#059669;color:#fff;border-color:#059669}
    .bead-green-big{width:64px;height:64px;border-radius:50%;border:3px solid #fff;box-shadow:0 4px 10px rgba(15,23,42,.18);cursor:pointer;background:radial-gradient(circle at 30% 30%,#86efac,#059669);margin:8px auto;display:flex;align-items:center;justify-content:center;font-weight:900;color:#fff}
    .bead-green-big.active{outline:3px solid #1d4ed8;transform:scale(1.08)}
    .highlight-card{border-top:5px solid #059669}
    .source-note{border-left:5px solid #6366f1;padding:10px 12px;background:#eef2ff;border-radius:0 12px 12px 0;margin:8px 0}
    .action48{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin-top:8px}
    @media(max-width:680px){.beat-grid,.flip-grid{grid-template-columns:1fr}}
"""

L6_JS = r"""
  function loadBeats() {
    var key = (pc.four_beats && pc.four_beats.storage_key) || "b100_l6_four_beats";
    try { return JSON.parse(localStorage.getItem(key) || "{}") || {}; } catch (err) { return {}; }
  }
  function saveBeats(data) {
    var key = (pc.four_beats && pc.four_beats.storage_key) || "b100_l6_four_beats";
    try { localStorage.setItem(key, JSON.stringify(data || {})); } catch (err) {}
  }
  function loadBirthday() {
    var key = (pc.birthday_card && pc.birthday_card.storage_key) || "b100_l6_birthday_card";
    try { return JSON.parse(localStorage.getItem(key) || "{}") || {}; } catch (err) { return {}; }
  }
  function saveBirthday(data) {
    var key = (pc.birthday_card && pc.birthday_card.storage_key) || "b100_l6_birthday_card";
    try { localStorage.setItem(key, JSON.stringify(data || {})); } catch (err) {}
  }

  function renderFourBeats() {
    var fb = pc.four_beats || {};
    var saved = loadBeats();
    var intro = document.getElementById("beatIntro");
    if (intro) intro.innerHTML = withBridge(fb.intro || {});
    var note = document.getElementById("beatBusyNote");
    if (note) note.innerHTML = withBridge(fb.busy_note || {});
    var grid = document.getElementById("beatGrid");
    if (grid) {
      grid.innerHTML = (fb.items || []).map(function (item) {
        var on = !!saved[item.id];
        return '<button type="button" class="beat-card' + (on ? " on" : "") + '" data-beat="' + escapeHtml(item.id) + '">' +
          '<strong>' + escapeHtml(item.icon || "") + " " + withBridge(item.label || {}) + "</strong>" +
          '<p style="margin:6px 0 0;font-size:12.5px;font-weight:700;">' + withBridge(item.hint || {}) + "</p></button>";
      }).join("");
    }
    var score = document.getElementById("beatScore");
    if (score) {
      var done = (fb.items || []).filter(function (it) { return !!saved[it.id]; }).length;
      var total = (fb.items || []).length || 4;
      var msgs = {
        "zh-Hant": "本週四拍打卡：" + done + " / " + total,
        en: "Four-beat check-ins this week: " + done + " / " + total,
        vi: "Đánh dấu bốn nhịp tuần này: " + done + " / " + total,
        id: "Centang empat ketukan minggu ini: " + done + " / " + total
      };
      score.textContent = msgs[state.lang] || msgs.en;
    }
  }

  function renderBirthdayCard() {
    var bc = pc.birthday_card || {};
    var saved = loadBirthday();
    var title = document.getElementById("birthdayTitle");
    if (title) title.innerHTML = withBridge(bc.title || {});
    var nameLab = document.getElementById("birthdayNameLabel");
    if (nameLab) nameLab.innerHTML = withBridge(bc.name_label || {});
    var dateLab = document.getElementById("birthdayDateLabel");
    if (dateLab) dateLab.innerHTML = withBridge(bc.date_label || {});
    var nameIn = document.getElementById("birthdayName");
    if (nameIn && document.activeElement !== nameIn) nameIn.value = saved.name || "";
    var dateIn = document.getElementById("birthdayDate");
    if (dateIn && document.activeElement !== dateIn) dateIn.value = saved.date || "";
    var verse = document.getElementById("birthdayVerse");
    if (verse) verse.innerHTML = withBridge(bc.verse_line || {});
    var hint = document.getElementById("birthdayHint");
    if (hint) hint.innerHTML = withBridge(bc.save_hint || {});
  }

  function renderAssuranceFlips() {
    var cards = pc.assurance_flip_cards || [];
    var box = document.getElementById("assuranceGrid");
    if (!box) return;
    box.innerHTML = cards.map(function (card) {
      var open = (state.flipOpen || {})[card.id] ? " open" : "";
      return '<button type="button" class="flip-card' + open + '" data-flip="' + escapeHtml(card.id) + '">' +
        '<div style="font-weight:900;">' + withBridge(card.front || {}) + "</div>" +
        '<div class="flip-back">' + withBridge(card.back || {}) + "</div></button>";
    }).join("");
  }

  function renderGraduation() {
    var g = pc.graduation_relay || {};
    var title = document.getElementById("gradTitle");
    if (title) title.innerHTML = withBridge(g.title || {});
    var body = document.getElementById("gradBody");
    if (body) body.innerHTML = withBridge(g.body || {});
    var links = document.getElementById("gradLinks");
    if (links) {
      links.innerHTML = (g.links || []).map(function (l) {
        return '<a class="btn-sm primary" href="' + escapeHtml(l.href || "#") + '">' + withBridge(l.label || {}) + "</a>";
      }).join("");
    }
  }

  function treeSvgMarkup(level) {
    var trunk = '<rect x="118" y="110" width="24" height="50" rx="4" fill="#92400e"></rect>';
    var pot = '<rect x="90" y="155" width="80" height="18" rx="4" fill="#b45309"></rect>';
    var seed = level === 0 ? '<circle cx="130" cy="140" r="10" fill="#854d0e"></circle>' : "";
    var sprout = level >= 1 ? '<path d="M130 140 C120 120 140 100 130 90" stroke="#22c55e" stroke-width="4" fill="none"></path><circle cx="130" cy="88" r="8" fill="#4ade80"></circle>' : "";
    var leaves = level >= 2 ? '<ellipse cx="110" cy="95" rx="22" ry="14" fill="#86efac"></ellipse><ellipse cx="150" cy="95" rx="22" ry="14" fill="#4ade80"></ellipse><circle cx="130" cy="78" r="18" fill="#22c55e"></circle>' : "";
    var friends = level >= 3 ? '<circle cx="70" cy="150" r="10" fill="#f9a8d4"></circle><circle cx="190" cy="150" r="10" fill="#fde68a"></circle><circle cx="55" cy="150" r="7" fill="#86efac"></circle><circle cx="205" cy="150" r="7" fill="#93c5fd"></circle>' : "";
    var sun = level >= 2 ? '<circle cx="210" cy="40" r="16" fill="#fbbf24"></circle>' : "";
    return pot + trunk + seed + sprout + leaves + friends + sun;
  }

  function renderTreeGame() {
    var steps = (pc.child && pc.child.tree_steps) || [];
    var idx = state.treeIdx || 0;
    var svg = document.getElementById("treeSvg");
    if (svg) svg.innerHTML = treeSvgMarkup(idx);
    var row = document.getElementById("treeSteps");
    if (row) {
      row.innerHTML = steps.map(function (s, i) {
        return '<button type="button" class="btn-sm' + (i === idx ? " active" : "") + '" data-tree="' + i + '">' +
          withBridge(s.label || {}) + "</button>";
      }).join("");
    }
    var hint = document.getElementById("treeHint");
    if (hint) {
      var cur = steps[idx] || {};
      hint.innerHTML = withBridge(cur.hint || {});
    }
  }

  function renderGreenBead() {
    var bead = document.getElementById("greenBead");
    if (bead) bead.classList.toggle("active", !!state.greenOn);
    var score = document.getElementById("greenStarScore");
    if (score) {
      var msgs = {
        "zh-Hant": "🟢 綠珠／貼心小事集星：" + (state.greenStars || 0) + " / 3",
        en: "🟢 Green bead / kind-act stars: " + (state.greenStars || 0) + " / 3",
        vi: "🟢 Sao hạt xanh / việc nhỏ: " + (state.greenStars || 0) + " / 3",
        id: "🟢 Bintang manik hijau / perbuatan manis: " + (state.greenStars || 0) + " / 3"
      };
      score.textContent = msgs[state.lang] || msgs.en;
    }
  }

  function renderChildGames() {
    renderTreeGame();
    renderGreenBead();
  }

  function renderAction48() {
    var chk = document.getElementById("action48Check");
    if (chk) {
      try { chk.checked = localStorage.getItem("b100_l6_action48") === "1"; } catch (err) { chk.checked = false; }
    }
    var lab = document.getElementById("action48Label");
    if (lab) {
      var labs = {
        "zh-Hant": "48 小時內：為一位朋友禱告並問候（本機打卡）",
        en: "Within 48 hours: pray for a friend and check in (local)",
        vi: "Trong 48 giờ: cầu nguyện cho một bạn và hỏi thăm (cục bộ)",
        id: "Dalam 48 jam: doakan seorang teman dan sapa (lokal)"
      };
      lab.textContent = labs[state.lang] || labs.en;
    }
  }
"""

L6_BODY_MAIN = """
    <div id="beatStage" class="beat-stage card data-interactive">
      <h2 id="hdr-beats">🌱 新生活四拍・每週一小步</h2>
      <p id="beatIntro" class="block-hint"></p>
      <p id="beatBusyNote" style="font-size:13px;font-weight:800;"></p>
      <div class="beat-grid" id="beatGrid"></div>
      <p id="beatScore" style="font-weight:800;color:#047857;"></p>
      <div class="birthday-box data-interactive">
        <h3 id="birthdayTitle" style="margin:0 0 6px;font-size:15px;"></h3>
        <label id="birthdayNameLabel" style="font-weight:800;font-size:13px;"></label>
        <input id="birthdayName" type="text" autocomplete="name" />
        <label id="birthdayDateLabel" style="font-weight:800;font-size:13px;"></label>
        <input id="birthdayDate" type="date" />
        <p id="birthdayVerse" style="font-size:13px;font-weight:700;margin:6px 0;"></p>
        <p id="birthdayHint" class="block-hint"></p>
      </div>
    </div>
    <div class="section-card data-interactive">
      <h2 id="hdr-assurance">🛡️ 確據四件事隨身翻牌</h2>
      <div class="flip-grid" id="assuranceGrid"></div>
    </div>
    <div class="grad-box data-interactive">
      <h2 id="gradTitle" style="margin:0 0 8px;"></h2>
      <p id="gradBody" style="margin:0;font-weight:700;font-size:14px;"></p>
      <div class="grad-links" id="gradLinks"></div>
    </div>
"""

HIGHLIGHT_BODY = """
    <div class="section-card">
      <h2 id="hdr-highlights">✨ 三張重點卡</h2>
      <div id="highlightCards" class="grid-3"></div>
    </div>
    <div class="section-card">
      <div class="action48">
        <label style="font-weight:800;display:flex;gap:8px;align-items:center;">
          <input type="checkbox" id="action48Check" />
          <span id="action48Label">48 小時行動打卡</span>
        </label>
      </div>
    </div>
"""

CHILD_GAMES_BODY = """
    <div class="tree-box data-interactive" id="treeGame">
      <h3 style="margin:0 0 6px;">🌱 小樹苗四步成長</h3>
      <svg id="treeSvg" class="tree-svg" viewBox="0 0 260 180" role="img" aria-label="Growing tree"></svg>
      <div class="tree-steps" id="treeSteps"></div>
      <p id="treeHint" style="font-weight:800;text-align:center;margin:8px 0 0;"></p>
      <button type="button" class="btn-sm" id="btnTreeStar" style="display:block;margin:8px auto 0;">這一步長大＋集星</button>
    </div>
    <div class="tree-box data-interactive" id="greenBeadGame">
      <h3 style="margin:0 0 6px;">🟢 綠色珠子與貼心小事</h3>
      <button type="button" class="bead-green-big" id="greenBead" aria-label="Green bead">綠</button>
      <p id="greenStarScore" style="font-weight:800;color:#047857;text-align:center;"></p>
      <button type="button" class="btn-sm primary" id="btnGreenStar">做一件貼心小事（集星）</button>
      <button type="button" class="btn-sm" id="btnGreenReset">再玩一次</button>
    </div>
"""

FOLLOWUP_BODY = """
    <div class="section-card app-card">
      <h2 id="hdr-follow">🛠️ 跟進節奏與屬靈生日</h2>
      <div id="followTools"></div>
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
    js = js.replace('var LESSON = "T4-T1-L2";', 'var LESSON = "T4-T1-L6";')
    js = js.replace('var noteKey = "b100_teacher_note_" + LESSON;', 'var noteKey = "b100_teacher_note_T4-T1-L6";')
    js = js.replace("b100_l2_", "b100_l6_")
    js = js.replace(
        "turnIdx: 0\n  };",
        "flipOpen: {},\n    treeIdx: 0,\n    greenOn: false,\n    greenStars: 0\n  };",
    )
    js = js.replace(
        '  function turnFromSlider(val) {\n    var v = Number(val);\n    if (v >= 135) return 2;\n    if (v >= 45) return 1;\n    return 0;\n  }\n',
        "",
    )
    js = replace_between(js, "  function renderTurnaround", "  function renderQuiz()", L6_JS + "\n\n  ")
    js = replace_between(
        js,
        "    var two = pc.sin_two_sides || {};",
        '    document.getElementById("gesturesGrid")',
        """    document.getElementById("highlightCards").innerHTML = (pc.highlight_cards || []).map(function (item) {
      return '<article class="card highlight-card data-interactive"><h3 style="margin:0 0 6px;font-size:14px;">' +
        withBridge(item.title || {}) + '</h3><p style="margin:0;font-size:13px;">' + withBridge(item.body || {}) + "</p></article>";
    }).join("");
    renderFourBeats();
    renderBirthdayCard();
    renderAssuranceFlips();
    renderGraduation();
    renderAction48();

""",
    )
    js = js.replace(
        "    renderTurnaround();\n    renderQuiz();\n    renderChild();",
        "    renderFourBeats();\n    renderBirthdayCard();\n    renderAssuranceFlips();\n    renderGraduation();\n    renderAction48();\n    renderQuiz();\n    renderChild();\n    renderChildGames();",
    )
    js = js.replace(
        'if (act) act.innerHTML = "<ul>" + (c.activities || []).map(function (x) { return "<li class=\\"card data-interactive\\">" + withBridge(x) + "</li>"; }).join("") + "</ul>";',
        'if (act) act.innerHTML = "<ul>" + (c.activities || []).map(function (x) { return "<li class=\\"card data-interactive\\">" + withBridge(x) + "</li>"; }).join("") + "</ul>";\n    renderChildGames();',
    )
    js = replace_between(
        js,
        "  function renderAdvance() {",
        "  function filterTheo() {",
        """  function renderAdvance() {
    var adv = pc.advance || {};
    var guard = tObj(adv.ext_guard || {}, state.lang);
    var el = document.getElementById("advContext"); if (el) el.innerHTML = "<p class=\\"card data-interactive\\">" + withBridge(adv.context || {}) + "</p>";
    var ws = document.getElementById("wordStudyList");
    if (ws) {
      ws.innerHTML = (adv.word_study || []).map(function (w) {
        return '<div class="box-tint-indigo card data-interactive theo-card"><strong>' + withBridge(w.term || {}) + "</strong><p style=\\"margin:4px 0 0;font-size:13px;\\">" +
          withBridge(w.gloss || {}) + "</p><p style=\\"margin:6px 0 0;font-size:12.5px;color:#475569;\\">" + withBridge(w.note || {}) + "</p>" +
          extCapsules(w.links, "") + "</div>";
      }).join("") + ((adv.source_notes || []).map(function (n) {
        return '<div class="source-note card data-interactive"><strong>' + withBridge(n.title || {}) + "</strong><p style=\\"margin:6px 0 0;\\">" + withBridge(n.body || {}) + "</p></div>";
      }).join("")) + (guard ? '<p class="ext-guard">' + escapeHtml(guard) + "</p>" : "");
    }
    var tn = document.getElementById("tensionsBox");
    if (tn) tn.innerHTML = (adv.tensions || []).map(function (t) {
      return '<div class="card data-interactive"><strong>' + withBridge(t.title || {}) + "</strong><p style=\\"margin:6px 0 0;\\">" + withBridge(t.body || {}) + "</p></div>";
    }).join("");
    filterTheo();
    var rq = document.getElementById("reflectQs");
    if (rq) {
      rq.innerHTML = "<ol>" + (adv.reflection_qs || []).map(function (q) {
        return "<li class=\\"card data-interactive\\">" + withBridge(q) + "</li>";
      }).join("") + "</ol>";
    }
    var links = document.getElementById("cRadiantLinks");
    if (links) links.innerHTML = (guard ? '<p class="ext-guard">' + escapeHtml(guard) + "</p>" : "");
  }

  """,
    )
    js = js.replace(
        'if (sch) sch.innerHTML = "<ul>" + (app.schedule || []).map(function (x) { return "<li class=\\"card data-interactive\\">" + withBridge(x) + "</li>"; }).join("") + "</ul>";',
        'if (sch) sch.innerHTML = "<ul>" + (app.schedule || []).map(function (x) { return "<li class=\\"card data-interactive\\">" + withBridge(x) + "</li>"; }).join("") + "</ul>";'
        "\n    var ft = document.getElementById(\"followTools\");"
        "\n    if (ft) ft.innerHTML = \"<ul>\" + ((app.follow_up_tools || app.tools || [])).map(function (x) { return \"<li class=\\\"card data-interactive\\\">\" + withBridge(x) + \"</li>\"; }).join(\"\") + \"</ul>\";",
    )
    js = replace_between(
        js,
        '    document.querySelectorAll(".turn-pill")',
        '    document.getElementById("quizList")',
        """    var beatGrid = document.getElementById("beatGrid");
    if (beatGrid) beatGrid.addEventListener("click", function (e) {
      var b = e.target.closest("[data-beat]");
      if (!b) return;
      var id = b.getAttribute("data-beat");
      var saved = loadBeats();
      saved[id] = !saved[id];
      saveBeats(saved);
      renderFourBeats();
    });
    var nameIn = document.getElementById("birthdayName");
    if (nameIn) nameIn.addEventListener("change", function () {
      var saved = loadBirthday();
      saved.name = nameIn.value || "";
      saveBirthday(saved);
    });
    var dateIn = document.getElementById("birthdayDate");
    if (dateIn) dateIn.addEventListener("change", function () {
      var saved = loadBirthday();
      saved.date = dateIn.value || "";
      saveBirthday(saved);
    });
    var assuranceGrid = document.getElementById("assuranceGrid");
    if (assuranceGrid) assuranceGrid.addEventListener("click", function (e) {
      var b = e.target.closest("[data-flip]");
      if (!b) return;
      var id = b.getAttribute("data-flip");
      state.flipOpen = state.flipOpen || {};
      state.flipOpen[id] = !state.flipOpen[id];
      renderAssuranceFlips();
    });
    var a48 = document.getElementById("action48Check");
    if (a48) a48.addEventListener("change", function () {
      try { localStorage.setItem("b100_l6_action48", a48.checked ? "1" : "0"); } catch (err) {}
    });
    var treeSteps = document.getElementById("treeSteps");
    if (treeSteps) treeSteps.addEventListener("click", function (e) {
      var b = e.target.closest("[data-tree]");
      if (!b) return;
      state.treeIdx = Number(b.getAttribute("data-tree"));
      renderTreeGame();
    });
    var btnTreeStar = document.getElementById("btnTreeStar");
    if (btnTreeStar) btnTreeStar.addEventListener("click", function () {
      try {
        var saved = JSON.parse(localStorage.getItem("b100_l6_climb_stars") || "{}");
        saved["tree" + (state.treeIdx || 0)] = 1;
        localStorage.setItem("b100_l6_climb_stars", JSON.stringify(saved));
      } catch (err) {}
      renderChildStars();
      renderTreeGame();
    });
    var greenBead = document.getElementById("greenBead");
    if (greenBead) greenBead.addEventListener("click", function () {
      state.greenOn = !state.greenOn;
      renderGreenBead();
    });
    var btnGreen = document.getElementById("btnGreenStar");
    if (btnGreen) btnGreen.addEventListener("click", function () {
      state.greenStars = Math.min(3, (state.greenStars || 0) + 1);
      state.greenOn = true;
      try {
        var saved2 = JSON.parse(localStorage.getItem("b100_l6_climb_stars") || "{}");
        saved2.green = state.greenStars;
        localStorage.setItem("b100_l6_climb_stars", JSON.stringify(saved2));
      } catch (err2) {}
      renderGreenBead();
      renderChildStars();
    });
    var btnGreenReset = document.getElementById("btnGreenReset");
    if (btnGreenReset) btnGreenReset.addEventListener("click", function () {
      state.greenStars = 0;
      state.greenOn = false;
      state.treeIdx = 0;
      try {
        var saved3 = JSON.parse(localStorage.getItem("b100_l6_climb_stars") || "{}");
        saved3.green = 0;
        Object.keys(saved3).forEach(function (k) { if (k.indexOf("tree") === 0) delete saved3[k]; });
        localStorage.setItem("b100_l6_climb_stars", JSON.stringify(saved3));
      } catch (err3) {}
      renderChildGames();
      renderChildStars();
    });
""",
    )
    js = js.replace(
        """  function renderChildStars() {
    var c = pc.child || {};
    var saved = JSON.parse(localStorage.getItem("b100_l6_climb_stars") || "{}");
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
    try { saved = JSON.parse(localStorage.getItem("b100_l6_climb_stars") || "{}"); } catch (err) { saved = {}; }
    var treeTotal = (c.tree_steps || []).length || 4;
    var total = (c.climb_qs || []).length + treeTotal + 1;
    var done = 0;
    (c.climb_qs || []).forEach(function (item, i) { if (saved["c" + i]) done++; });
    for (var ti = 0; ti < treeTotal; ti++) { if (saved["tree" + ti]) done++; }
    if ((saved.green || 0) >= 1 || (state.greenStars || 0) >= 1) done++;
    if (typeof state.greenStars === "number" && state.greenStars === 0 && saved.green) {
      state.greenStars = Number(saved.green) || 0;
    }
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
    js = js.replace('progress: "第 2／6 課"', 'progress: "第 6／6 課"')
    js = js.replace('progress: "Lesson 2 / 6"', 'progress: "Lesson 6 of 6"')
    js = js.replace('progress: "Bài 2／6"', 'progress: "Bài 6／6"')
    js = js.replace('progress: "Pelajaran 2／6"', 'progress: "Pelajaran 6 dari 6"')
    headers = {
        'turn: "🔄 180° 轉向光互動", sin2: "🎯 罪的兩面", repent: "🪜 悔改五步"':
            'beats: "🌱 新生活四拍・每週一小步", assurance: "🛡️ 確據四件事隨身翻牌", highlights: "✨ 三張重點卡", follow: "🛠️ 跟進節奏與屬靈生日"',
        'turn: "🔄 180° Turnaround", sin2: "🎯 Two Sides of Sin", repent: "🪜 Five Steps"':
            'beats: "🌱 Four Beats of New Life", assurance: "🛡️ Four Assurances", highlights: "✨ Three Highlights", follow: "🛠️ Follow-up & Birthday Card"',
        'turn: "🔄 Quay 180°", sin2: "🎯 Hai mặt tội lỗi", repent: "🪜 Năm bước"':
            'beats: "🌱 Bốn nhịp đời sống mới", assurance: "🛡️ Bốn điều chắc chắn", highlights: "✨ Ba điểm chính", follow: "🛠️ Theo dõi & thiệp sinh nhật"',
        'turn: "🔄 Berbalik 180°", sin2: "🎯 Dua Sisi Dosa", repent: "🪜 Lima Langkah"':
            'beats: "🌱 Empat ketukan hidup baru", assurance: "🛡️ Empat kepastian", highlights: "✨ Tiga sorotan", follow: "🛠️ Tindak lanjut & kartu ulang tahun"',
    }
    for old, new in headers.items():
        js = js.replace(old, new)
    js = js.replace('gest: "✋ 本課手勢（6 步）"', 'gest: "✋ 本課手勢（5 步）"')
    js = js.replace('gest: "✋ Gestures (6)"', 'gest: "✋ Gestures (5)"')
    js = js.replace('gest: "✋ Động tác (6)"', 'gest: "✋ Động tác (5)"')
    js = js.replace('gest: "✋ Gestur (6)"', 'gest: "✋ Gestur (5)"')
    js = js.replace(
        'document.getElementById("microTheater").innerHTML = withBridge(pc.micro_theater || {});',
        'var micro = document.getElementById("microTheater"); if (micro) micro.innerHTML = withBridge(pc.micro_theater || {});',
    )
    # Hide next-lesson label in UI for lesson 6
    js = js.replace('next: "下一課 →"', 'next: "🎉 T1 完成"')
    js = js.replace('next: "Next →"', 'next: "🎉 T1 Done"')
    js = js.replace('next: "Sau →"', 'next: "🎉 Xong T1"')
    js = js.replace('next: "Berikutnya →"', 'next: "🎉 T1 Selesai"')
    return js


def build_body(page_js: str) -> str:
    body = base.BODY
    if 'class="b100-v22-sticky"' not in body or 'src="shared/t4_course_nav.js"' not in body:
        raise ValueError("L2 base is missing the required V2.2 course chrome")
    body = body.replace(base.READING_STUB, READING_STUB).replace(base.TABS_STUB, TABS_STUB)
    body = body.replace(base.PAGE_JS, page_js)
    body = body.replace('id="lessonProgress">第 2／6 課', 'id="lessonProgress">第 6／6 課')
    body = body.replace('id="btnPrev" href="T4-T1-L1.html"', 'id="btnPrev" href="T4-T1-L5.html"')
    # No next lesson: point to T2 landing as gentle handoff, labeled done in UI
    body = body.replace('id="btnNext" href="T4-T1-L3.html"', 'id="btnNext" href="../t4_t2_landing.html"')
    body = body.replace(">下一課 →</a>", ">🎉 前往 T2 禱告屋</a>")
    body = body.replace("../../cn/T4/image_t1/image_t1_04.png", "../../cn/T4/image_t1/image_t1_08.png")
    body = body.replace("✋ 本課手勢（6 步）", "✋ 本課手勢（5 步）")
    body = replace_between(body, '    <div id="turnStage"', f"    {READING_STUB}", L6_BODY_MAIN)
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
    body = body.replace(
        '    <div class="section-card app-card"><h2 id="hdr-stick">💬 卡點話術</h2><div id="stickingPoints"></div></div>',
        FOLLOWUP_BODY
        + '    <div class="section-card app-card"><h2 id="hdr-stick">💬 卡點話術</h2><div id="stickingPoints"></div></div>',
    )
    body = body.replace("packs/T4-T1-L2_study_pack.js", "packs/T4-T1-L6_study_pack.js")
    body = body.replace("packs/T4-T1-L2_reading_i18n.js", "packs/T4-T1-L6_reading_i18n.js")
    return body


def main() -> None:
    page_js = build_page_js()
    body = build_body(page_js)
    css = base.INLINE_CSS + L6_CSS
    html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>T4-T1-L6｜新生活與門訓</title>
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

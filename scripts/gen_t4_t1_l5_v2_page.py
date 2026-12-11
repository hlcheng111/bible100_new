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
    .tb-stage{border-radius:16px;padding:14px;border:2px solid #c4b5fd;background:linear-gradient(135deg,#f5f3ff,#fff)}
    .tb-parts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin:10px 0}
    .tb-part{border:2px solid #ddd6fe;border-radius:14px;padding:10px;background:#fff}
    .tb-part.active{border-color:#7c3aed;box-shadow:0 0 0 2px rgba(124,58,237,.16)}
    .tb-part textarea{width:100%;min-height:88px;border:1px solid #c4b5fd;border-radius:10px;padding:8px;font:inherit;resize:vertical}
    .tb-preview{margin-top:10px;padding:12px;border-radius:12px;background:#fff;border:1px dashed #a78bfa;font-size:14px;line-height:1.7;font-weight:700;white-space:pre-wrap}
    .tb-check{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
    .tb-check label{display:flex;gap:6px;align-items:flex-start;font-size:12.5px;font-weight:700;background:#ede9fe;border-radius:999px;padding:6px 10px}
    .flip-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
    .flip-card{border:2px solid #93c5fd;border-radius:14px;padding:12px;background:linear-gradient(180deg,#eff6ff,#fff);cursor:pointer;min-height:110px}
    .flip-card.open{border-color:#2563eb;background:linear-gradient(180deg,#dbeafe,#fff)}
    .flip-card .flip-back{display:none;margin-top:8px;font-size:13px;font-weight:700}
    .flip-card.open .flip-back{display:block}
    .tool-tabs{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}
    .tool-tabs .btn-sm.active{background:#1d4ed8;color:#fff;border-color:#1d4ed8}
    .tool-panel{border:2px solid #bfdbfe;border-radius:14px;padding:12px;background:#fff}
    .bead-row{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin:10px 0}
    .bead{width:54px;height:54px;border-radius:50%;border:3px solid #fff;box-shadow:0 4px 10px rgba(15,23,42,.18);cursor:pointer;font-size:11px;font-weight:900;color:#0f172a;display:flex;align-items:center;justify-content:center}
    .bead.active{outline:3px solid #1d4ed8;transform:scale(1.08)}
    .bead-gold{background:radial-gradient(circle at 30% 30%,#fde68a,#d97706)}
    .bead-black{background:radial-gradient(circle at 30% 30%,#64748b,#0f172a);color:#fff}
    .bead-red{background:radial-gradient(circle at 30% 30%,#fca5a5,#dc2626);color:#fff}
    .bead-white{background:radial-gradient(circle at 30% 30%,#fff,#e2e8f0);border-color:#cbd5e1}
    .bead-green{background:radial-gradient(circle at 30% 30%,#86efac,#059669);color:#fff}
    .bead-meaning{min-height:48px;font-weight:800;text-align:center;margin:6px 0 10px}
    .relay-box,.andrew-box{border:2px solid #6ee7b7;border-radius:14px;padding:12px;background:linear-gradient(180deg,#ecfdf5,#fff);margin:8px 0}
    .andrew-steps{display:grid;gap:8px}
    .andrew-step{border:2px solid #a7f3d0;border-radius:12px;padding:10px;background:#fff}
    .highlight-card{border-top:5px solid #7c3aed}
    .source-note{border-left:5px solid #6366f1;padding:10px 12px;background:#eef2ff;border-radius:0 12px 12px 0;margin:8px 0}
    @media(max-width:680px){.tb-parts,.flip-grid{grid-template-columns:1fr}}
"""

L5_JS = r"""
  function loadTestimonyDraft() {
    var key = (pc.testimony_builder && pc.testimony_builder.storage_key) || "b100_l5_testimony";
    try {
      return JSON.parse(localStorage.getItem(key) || "{}") || {};
    } catch (err) {
      return {};
    }
  }

  function saveTestimonyDraft(draft) {
    var key = (pc.testimony_builder && pc.testimony_builder.storage_key) || "b100_l5_testimony";
    try { localStorage.setItem(key, JSON.stringify(draft || {})); } catch (err) {}
  }

  function renderTestimonyBuilder() {
    var tb = pc.testimony_builder || {};
    var draft = loadTestimonyDraft();
    var intro = document.getElementById("tbIntro");
    if (intro) intro.innerHTML = withBridge(tb.intro || {});
    var partsBox = document.getElementById("tbParts");
    if (partsBox) {
      partsBox.innerHTML = (tb.parts || []).map(function (part, i) {
        var val = draft[part.id] || "";
        var active = (state.tbPartIdx || 0) === i ? " active" : "";
        return '<div class="tb-part' + active + '" data-tb-part="' + i + '"><strong>' + withBridge(part.label || {}) +
          '</strong><p style="margin:6px 0;font-size:12.5px;color:#5b21b6;">' + withBridge(part.prompt || {}) +
          '</p><textarea data-tb-id="' + escapeHtml(part.id) + '" placeholder="…">' + escapeHtml(val) + "</textarea>" +
          '<div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:6px;">' +
          (part.gentle_examples || []).map(function (ex, ei) {
            return '<button type="button" class="btn-sm" data-tb-ex="' + i + '" data-ex="' + ei + '">' +
              ((UI[state.lang] || UI["zh-Hant"]).useExample || "Use example") + " " + (ei + 1) + "</button>";
          }).join("") + "</div></div>";
      }).join("");
    }
    var preview = document.getElementById("tbPreview");
    if (preview) {
      var lines = (tb.parts || []).map(function (part) {
        var label = tObj(part.label || {}, state.lang);
        var body = (draft[part.id] || "").trim();
        return label + "\n" + (body || "…");
      });
      preview.textContent = lines.join("\n\n");
    }
    var success = document.getElementById("tbSuccess");
    if (success) success.innerHTML = withBridge(tb.success_line || {});
    var checks = document.getElementById("tbChecks");
    if (checks) {
      var done = draft.checks || {};
      checks.innerHTML = (tb.checklist_7 || []).map(function (item, i) {
        var on = !!done["c" + i];
        return '<label><input type="checkbox" data-tb-check="' + i + '"' + (on ? " checked" : "") + " /> <span>" +
          withBridge(item) + "</span></label>";
      }).join("");
    }
    var copyBtn = document.getElementById("btnTbCopy");
    if (copyBtn) {
      var copyLabs = {
        "zh-Hant": "一鍵複製組合見證",
        en: "Copy assembled testimony",
        vi: "Sao chép lời chứng",
        id: "Salin kesaksian"
      };
      copyBtn.textContent = copyLabs[state.lang] || copyLabs.en;
    }
    var status = document.getElementById("tbCopyStatus");
    if (status && !state.tbCopyFlash) status.textContent = "";
  }

  function renderFlipCards() {
    var cards = pc.flip_cards || [];
    var box = document.getElementById("flipGrid");
    if (!box) return;
    box.innerHTML = cards.map(function (card, i) {
      var open = (state.flipOpen || {})[card.id] ? " open" : "";
      return '<button type="button" class="flip-card' + open + '" data-flip="' + escapeHtml(card.id) + '">' +
        '<div style="font-weight:900;">' + withBridge(card.front || {}) + "</div>" +
        '<div class="flip-back">' + withBridge(card.back || {}) + "</div></button>";
    }).join("");
  }

  function renderGospelTools() {
    var tools = pc.gospel_tools || [];
    var idx = state.toolIdx || 0;
    if (idx >= tools.length) idx = 0;
    state.toolIdx = idx;
    var tabs = document.getElementById("toolTabs");
    if (tabs) {
      tabs.innerHTML = tools.map(function (tool, i) {
        return '<button type="button" class="btn-sm' + (i === idx ? " active" : "") + '" data-tool="' + i + '">' +
          withBridge(tool.name || {}) + "</button>";
      }).join("");
    }
    var panel = document.getElementById("toolPanel");
    if (!panel) return;
    var tool = tools[idx] || {};
    var html = "<h3 style=\"margin:0 0 6px;font-size:15px;\">" + withBridge(tool.name || {}) + "</h3>" +
      "<p style=\"margin:0 0 8px;font-size:13.5px;font-weight:700;\">" + withBridge(tool.summary || {}) + "</p>";
    if (tool.steps_hint) html += "<p class=\"box-tint-blue\" style=\"font-size:13px;\">" + withBridge(tool.steps_hint) + "</p>";
    if (tool.bead_colors && tool.bead_colors.length) {
      html += "<ul>" + tool.bead_colors.map(function (b) {
        return "<li><strong>" + withBridge(b.color || {}) + "</strong> — " + withBridge(b.meaning || {}) + "</li>";
      }).join("") + "</ul>";
    }
    if (tool.laws && tool.laws.length) {
      html += "<ol>" + tool.laws.map(function (law) {
        return "<li class=\"card data-interactive\" style=\"margin-bottom:6px;\">" + withBridge(law) + "</li>";
      }).join("") + "</ol>";
    }
    panel.innerHTML = html;
  }

  function renderBeadGame() {
    var beads = (pc.child && pc.child.bead_colors) || [];
    var row = document.getElementById("beadRow");
    if (row) {
      row.innerHTML = beads.map(function (b, i) {
        var cls = "bead bead-" + escapeHtml(b.id || "") + ((state.beadIdx === i) ? " active" : "");
        return '<button type="button" class="' + cls + '" data-bead="' + i + '" aria-label="' +
          escapeHtml(tObj(b.color || {}, state.lang)) + '">' + withBridge(b.color || {}) + "</button>";
      }).join("");
    }
    var meaning = document.getElementById("beadMeaning");
    if (meaning) {
      var cur = beads[state.beadIdx];
      meaning.innerHTML = cur ? withBridge(cur.meaning || {}) : "";
    }
  }

  function renderRelayGame() {
    var score = document.getElementById("relayStarScore");
    if (score) {
      var msgs = {
        "zh-Hant": "⭐ 三句話接力集星：" + (state.relayStars || 0) + " / 3",
        en: "⭐ Three-sentence relay stars: " + (state.relayStars || 0) + " / 3",
        vi: "⭐ Sao tiếp sức ba câu: " + (state.relayStars || 0) + " / 3",
        id: "⭐ Bintang estafet tiga kalimat: " + (state.relayStars || 0) + " / 3"
      };
      score.textContent = msgs[state.lang] || msgs.en;
    }
  }

  function renderChildGames() {
    renderBeadGame();
    renderRelayGame();
  }

  function renderAndrewAction() {
    var box = document.getElementById("andrewBox");
    if (!box) return;
    var aa = (pc.appendix && pc.appendix.andrew_action) || {};
    var html = "<p style=\"font-weight:800;margin:0 0 8px;\">" + withBridge(aa.intro || {}) + "</p><div class=\"andrew-steps\">";
    html += (aa.steps || []).map(function (s) {
      return '<div class="andrew-step"><strong>' + withBridge(s.title || {}) + "</strong><p style=\"margin:6px 0 0;font-size:13.5px;\">" +
        withBridge(s.body || {}) + "</p></div>";
    }).join("");
    html += "</div>";
    box.innerHTML = html;
  }
"""


L5_BODY_MAIN = """
    <div id="tbStage" class="tb-stage card data-interactive">
      <h2 id="hdr-tb">🗣️ 30 秒／三段見證組裝器</h2>
      <p id="tbIntro" class="block-hint"></p>
      <div class="tb-parts" id="tbParts"></div>
      <div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:8px;">
        <button type="button" class="btn-sm primary" id="btnTbCopy">一鍵複製組合見證</button>
        <span id="tbCopyStatus" style="font-size:12.5px;font-weight:800;color:#047857;"></span>
      </div>
      <div class="tb-preview" id="tbPreview"></div>
      <p id="tbSuccess" style="margin:10px 0 6px;font-size:13px;font-weight:800;"></p>
      <div class="tb-check" id="tbChecks"></div>
    </div>
    <div class="section-card data-interactive">
      <h2 id="hdr-flip">🃏 自然分享 vs 強迫推銷</h2>
      <div class="flip-grid" id="flipGrid"></div>
    </div>
    <div class="section-card data-interactive">
      <h2 id="hdr-tools">🧰 三種福音工具速查</h2>
      <div class="tool-tabs" id="toolTabs"></div>
      <div class="tool-panel" id="toolPanel"></div>
    </div>
"""

HIGHLIGHT_BODY = """
    <div class="section-card">
      <h2 id="hdr-highlights">✨ 三張重點卡</h2>
      <div id="highlightCards" class="grid-3"></div>
    </div>
"""

CHILD_GAMES_BODY = """
    <div class="relay-box data-interactive" id="beadGame">
      <h3 style="margin:0 0 6px;">📿 五色珠手環</h3>
      <div class="bead-row" id="beadRow"></div>
      <p class="bead-meaning" id="beadMeaning"></p>
      <button type="button" class="btn-sm" id="btnBeadStar">點亮這顆珠＋集一顆星</button>
    </div>
    <div class="relay-box data-interactive" id="relayGame">
      <h3 style="margin:0 0 6px;">🗣️ 三句話接力／小行動</h3>
      <p id="relayStarScore" style="font-weight:800;color:#047857;"></p>
      <button type="button" class="btn-sm primary" id="btnRelayStar">練完一句／一個小行動（集星）</button>
      <button type="button" class="btn-sm" id="btnRelayReset">再玩一次</button>
    </div>
"""

ANDREW_BODY = """
    <div class="section-card app-card">
      <h2 id="hdr-andrew">👣 安得烈行動五步</h2>
      <div class="andrew-box" id="andrewBox"></div>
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
        "tbPartIdx: 0,\n    tbCopyFlash: false,\n    flipOpen: {},\n    toolIdx: 0,\n    beadIdx: 0,\n    relayStars: 0\n  };",
    )
    js = js.replace(
        '  function turnFromSlider(val) {\n    var v = Number(val);\n    if (v >= 135) return 2;\n    if (v >= 45) return 1;\n    return 0;\n  }\n',
        "",
    )
    js = replace_between(js, "  function renderTurnaround", "  function renderQuiz()", L5_JS + "\n\n  ")
    # UI labels helper for examples
    js = js.replace('matchReset: "再玩一次",', 'matchReset: "再玩一次",\n      useExample: "套用溫柔範例",')
    js = js.replace('matchReset: "Play again",', 'matchReset: "Play again",\n      useExample: "Use gentle example",')
    js = js.replace('matchReset: "Chơi lại",', 'matchReset: "Chơi lại",\n      useExample: "Dùng ví dụ dịu dàng",')
    js = js.replace('matchReset: "Main lagi",', 'matchReset: "Main lagi",\n      useExample: "Pakai contoh lembut",')
    js = replace_between(
        js,
        "    var two = pc.sin_two_sides || {};",
        '    document.getElementById("gesturesGrid")',
        """    document.getElementById("highlightCards").innerHTML = (pc.highlight_cards || []).map(function (item) {
      return '<article class="card highlight-card data-interactive"><h3 style="margin:0 0 6px;font-size:14px;">' +
        withBridge(item.title || {}) + '</h3><p style="margin:0;font-size:13px;">' + withBridge(item.body || {}) + "</p></article>";
    }).join("");
    renderTestimonyBuilder();
    renderFlipCards();
    renderGospelTools();

""",
    )
    js = js.replace(
        "    renderTurnaround();\n    renderQuiz();\n    renderChild();",
        "    renderTestimonyBuilder();\n    renderFlipCards();\n    renderGospelTools();\n    renderQuiz();\n    renderChild();\n    renderChildGames();",
    )
    js = js.replace(
        'if (act) act.innerHTML = "<ul>" + (c.activities || []).map(function (x) { return "<li class=\\"card data-interactive\\">" + withBridge(x) + "</li>"; }).join("") + "</ul>";',
        'if (act) act.innerHTML = "<ul>" + (c.activities || []).map(function (x) { return "<li class=\\"card data-interactive\\">" + withBridge(x) + "</li>"; }).join("") + "</ul>";\n    renderChildGames();',
    )
    # Advance: once-only ext_guard + source_notes + q() terms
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
      return '<div class="card data-interactive"><strong>' + withBridge(t.title || {}) + "</strong><p style=\\"margin:6px 0 0;\\">" + withBridge(t.body || {}) + "</p>" +
        extCapsules(t.links, "") + "</div>";
    }).join("");
    filterTheo();
    var rq = document.getElementById("reflectQs");
    if (rq) {
      rq.innerHTML = "<ol>" + (adv.reflection_qs || []).map(function (q) {
        return "<li class=\\"card data-interactive\\">" + withBridge(q) + "</li>";
      }).join("") + "</ol>";
    }
    var links = document.getElementById("cRadiantLinks");
    if (links) links.innerHTML = (adv.c_radiant_links || []).map(function (l) {
      return '<a class="btn-sm" href="' + escapeHtml(l.href) + '" target="_blank" rel="noopener">' + withBridge(l.title || {}) + "</a> ";
    }).join("") + (guard ? '<p class="ext-guard">' + escapeHtml(guard) + "</p>" : "");
  }

  """,
    )
    # Appendix: andrew + tools
    js = js.replace(
        'if (sch) sch.innerHTML = "<ul>" + (app.schedule || []).map(function (x) { return "<li class=\\"card data-interactive\\">" + withBridge(x) + "</li>"; }).join("") + "</ul>";',
        'if (sch) sch.innerHTML = "<ul>" + (app.schedule || []).map(function (x) { return "<li class=\\"card data-interactive\\">" + withBridge(x) + "</li>"; }).join("") + "</ul>" +'
        ' ((app.tools || []).length ? "<h3 style=\\"margin:12px 0 6px;font-size:14px;\\">🛠️</h3><ul>" + (app.tools || []).map(function (x) { return "<li class=\\"card data-interactive\\">" + withBridge(x) + "</li>"; }).join("") + "</ul>" : "");'
        "\n    renderAndrewAction();",
    )
    # Bindings: replace turn handlers with L5 interactive handlers
    js = replace_between(
        js,
        '    document.querySelectorAll(".turn-pill")',
        '    document.getElementById("quizList")',
        """    var tbParts = document.getElementById("tbParts");
    if (tbParts) {
      tbParts.addEventListener("input", function (e) {
        var ta = e.target.closest("textarea[data-tb-id]");
        if (!ta) return;
        var draft = loadTestimonyDraft();
        draft[ta.getAttribute("data-tb-id")] = ta.value;
        saveTestimonyDraft(draft);
        renderTestimonyBuilder();
      });
      tbParts.addEventListener("click", function (e) {
        var ex = e.target.closest("[data-tb-ex]");
        if (ex) {
          var pi = Number(ex.getAttribute("data-tb-ex"));
          var ei = Number(ex.getAttribute("data-ex"));
          var part = ((pc.testimony_builder && pc.testimony_builder.parts) || [])[pi];
          if (!part) return;
          var sample = tObj((part.gentle_examples || [])[ei] || {}, state.lang);
          var draft = loadTestimonyDraft();
          draft[part.id] = sample;
          saveTestimonyDraft(draft);
          state.tbPartIdx = pi;
          renderTestimonyBuilder();
          return;
        }
        var partEl = e.target.closest("[data-tb-part]");
        if (partEl) {
          state.tbPartIdx = Number(partEl.getAttribute("data-tb-part"));
          renderTestimonyBuilder();
        }
      });
    }
    var tbChecks = document.getElementById("tbChecks");
    if (tbChecks) tbChecks.addEventListener("change", function (e) {
      var cb = e.target.closest("[data-tb-check]");
      if (!cb) return;
      var draft = loadTestimonyDraft();
      draft.checks = draft.checks || {};
      draft.checks["c" + cb.getAttribute("data-tb-check")] = !!cb.checked;
      saveTestimonyDraft(draft);
    });
    var btnCopy = document.getElementById("btnTbCopy");
    if (btnCopy) btnCopy.addEventListener("click", function () {
      var preview = document.getElementById("tbPreview");
      var text = preview ? preview.textContent : "";
      var status = document.getElementById("tbCopyStatus");
      var done = {
        "zh-Hant": "已複製到剪貼簿",
        en: "Copied",
        vi: "Đã sao chép",
        id: "Tersalin"
      };
      var fail = {
        "zh-Hant": "複製失敗，請手動選取上方文字",
        en: "Copy failed — select the text above",
        vi: "Sao chép thất bại — hãy chọn chữ phía trên",
        id: "Salin gagal — pilih teks di atas"
      };
      function flash(msg) {
        state.tbCopyFlash = true;
        if (status) status.textContent = msg;
        setTimeout(function () { state.tbCopyFlash = false; if (status) status.textContent = ""; }, 2200);
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(function () {
          flash(done[state.lang] || done.en);
        }).catch(function () { flash(fail[state.lang] || fail.en); });
      } else {
        flash(fail[state.lang] || fail.en);
      }
    });
    var flipGrid = document.getElementById("flipGrid");
    if (flipGrid) flipGrid.addEventListener("click", function (e) {
      var b = e.target.closest("[data-flip]");
      if (!b) return;
      var id = b.getAttribute("data-flip");
      state.flipOpen = state.flipOpen || {};
      state.flipOpen[id] = !state.flipOpen[id];
      renderFlipCards();
    });
    var toolTabs = document.getElementById("toolTabs");
    if (toolTabs) toolTabs.addEventListener("click", function (e) {
      var b = e.target.closest("[data-tool]");
      if (!b) return;
      state.toolIdx = Number(b.getAttribute("data-tool"));
      renderGospelTools();
    });
    var beadRow = document.getElementById("beadRow");
    if (beadRow) beadRow.addEventListener("click", function (e) {
      var b = e.target.closest("[data-bead]");
      if (!b) return;
      state.beadIdx = Number(b.getAttribute("data-bead"));
      renderBeadGame();
    });
    var btnBeadStar = document.getElementById("btnBeadStar");
    if (btnBeadStar) btnBeadStar.addEventListener("click", function () {
      try {
        var saved = JSON.parse(localStorage.getItem("b100_l5_climb_stars") || "{}");
        saved["bead" + (state.beadIdx || 0)] = 1;
        localStorage.setItem("b100_l5_climb_stars", JSON.stringify(saved));
      } catch (err) {}
      renderChildStars();
      renderBeadGame();
    });
    var btnRelay = document.getElementById("btnRelayStar");
    if (btnRelay) btnRelay.addEventListener("click", function () {
      state.relayStars = Math.min(3, (state.relayStars || 0) + 1);
      try {
        var saved2 = JSON.parse(localStorage.getItem("b100_l5_climb_stars") || "{}");
        saved2.relay = state.relayStars;
        localStorage.setItem("b100_l5_climb_stars", JSON.stringify(saved2));
      } catch (err2) {}
      renderRelayGame();
      renderChildStars();
    });
    var btnRelayReset = document.getElementById("btnRelayReset");
    if (btnRelayReset) btnRelayReset.addEventListener("click", function () {
      state.relayStars = 0;
      try {
        var saved3 = JSON.parse(localStorage.getItem("b100_l5_climb_stars") || "{}");
        saved3.relay = 0;
        Object.keys(saved3).forEach(function (k) { if (k.indexOf("bead") === 0) delete saved3[k]; });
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
    var beadTotal = (c.bead_colors || []).length || 5;
    var total = (c.climb_qs || []).length + beadTotal + 1;
    var done = 0;
    (c.climb_qs || []).forEach(function (item, i) { if (saved["c" + i]) done++; });
    for (var bi = 0; bi < beadTotal; bi++) { if (saved["bead" + bi]) done++; }
    if ((saved.relay || 0) >= 1 || (state.relayStars || 0) >= 1) done++;
    if (typeof state.relayStars === "number" && state.relayStars === 0 && saved.relay) {
      state.relayStars = Number(saved.relay) || 0;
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
    js = js.replace('progress: "第 2／6 課"', 'progress: "第 5／6 課"')
    js = js.replace('progress: "Lesson 2 / 6"', 'progress: "Lesson 5 of 6"')
    js = js.replace('progress: "Bài 2／6"', 'progress: "Bài 5／6"')
    js = js.replace('progress: "Pelajaran 2／6"', 'progress: "Pelajaran 5 dari 6"')
    headers = {
        'turn: "🔄 180° 轉向光互動", sin2: "🎯 罪的兩面", repent: "🪜 悔改五步"':
            'tb: "🗣️ 30 秒／三段見證組裝器", flip: "🃏 自然分享 vs 強迫推銷", tools: "🧰 三種福音工具速查", highlights: "✨ 三張重點卡", andrew: "👣 安得烈行動五步"',
        'turn: "🔄 180° Turnaround", sin2: "🎯 Two Sides of Sin", repent: "🪜 Five Steps"':
            'tb: "🗣️ 30s / 3-Part Testimony Builder", flip: "🃏 Natural Share vs Hard Sell", tools: "🧰 Three Gospel Tools", highlights: "✨ Three Highlights", andrew: "👣 Andrew Action"',
        'turn: "🔄 Quay 180°", sin2: "🎯 Hai mặt tội lỗi", repent: "🪜 Năm bước"':
            'tb: "🗣️ Bộ dựng lời chứng 30 giây", flip: "🃏 Chia sẻ tự nhiên vs ép bán", tools: "🧰 Ba công cụ Tin Lành", highlights: "✨ Ba điểm chính", andrew: "👣 Hành động An-rê"',
        'turn: "🔄 Berbalik 180°", sin2: "🎯 Dua Sisi Dosa", repent: "🪜 Lima Langkah"':
            'tb: "🗣️ Perakit kesaksian 30 dtk", flip: "🃏 Berbagi alami vs penjualan dipaksa", tools: "🧰 Tiga alat Injil", highlights: "✨ Tiga sorotan", andrew: "👣 Tindakan Andreas"',
    }
    for old, new in headers.items():
        js = js.replace(old, new)
    js = js.replace('gest: "✋ 本課手勢（6 步）"', 'gest: "✋ 本課手勢（5 步）"')
    js = js.replace('gest: "✋ Gestures (6)"', 'gest: "✋ Gestures (5)"')
    js = js.replace('gest: "✋ Động tác (6)"', 'gest: "✋ Động tác (5)"')
    js = js.replace('gest: "✋ Gestur (6)"', 'gest: "✋ Gestur (5)"')
    # Null-safe microTheater (L5 pack has no micro_theater)
    js = js.replace(
        'document.getElementById("microTheater").innerHTML = withBridge(pc.micro_theater || {});',
        'var micro = document.getElementById("microTheater"); if (micro) micro.innerHTML = withBridge(pc.micro_theater || {});',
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
    body = body.replace("../../cn/T4/image_t1/image_t1_04.png", "../../cn/T4/image_t1/image_t1_06.png")
    body = body.replace("✋ 本課手勢（6 步）", "✋ 本課手勢（5 步）")
    body = replace_between(body, '    <div id="turnStage"', f"    {READING_STUB}", L5_BODY_MAIN)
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
        ANDREW_BODY
        + '    <div class="section-card app-card"><h2 id="hdr-stick">💬 卡點話術</h2><div id="stickingPoints"></div></div>',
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
  <title>T4-T1-L5｜佈道法精選／能講</title>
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

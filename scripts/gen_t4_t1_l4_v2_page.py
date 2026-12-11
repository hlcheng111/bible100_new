# -*- coding: utf-8 -*-
"""Generate T4-T1-L4 from the shared V2.2 chrome and five-tab shell."""
from __future__ import annotations

from pathlib import Path

import gen_t4_t1_l2_v2_page as base

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "languages" / "interactive" / "t4" / "T4-T1-L4.html"

READING_STUB = """<!-- B100-READING:START 由 docs/curriculum/t1/L4.md 經 scripts/inject_curriculum_reading.py --track t1 產生；請改 .md 再重跑，勿直接改此區 -->
<details class="b100-reading zh-mother-details" id="sec-reading">
<summary><span>📖 完整課文（靜心讀）</span><span class="b100r-meta">點此展開</span></summary>
<div class="b100r-body"><p>完整閱讀將在下次編修母稿後同步至本區。</p></div>
</details>
<!-- B100-READING:END -->
<!-- B100-READING-ANCHOR：inject_curriculum_reading.py 插入點；勿刪 -->"""

TABS_STUB = """<!-- B100-TABS:START 由 docs/curriculum/t1/L4.child.md、docs/curriculum/t1/L4.advance.md、docs/curriculum/t1/L4.teacher.md 經 scripts/inject_curriculum_reading.py --track t1 產生；請改 .md 再重跑，勿直接改此區 -->
<!-- B100-TABS:END -->"""

TRAIN_CSS = """
    .train-stage{border-radius:16px;padding:14px;border:2px solid #93c5fd;background:linear-gradient(135deg,#eff6ff,#f8fafc)}
    .train-stage.feeling-off{border-color:#a7f3d0;background:linear-gradient(135deg,#ecfdf5,#f0fdf4)}
    .train-cars{display:flex;flex-wrap:wrap;gap:8px;align-items:stretch;margin:10px 0}
    .train-car{flex:1 1 140px;min-width:120px;border:2px solid #cbd5e1;border-radius:14px;padding:10px;background:#fff;text-align:center;font-weight:800;cursor:pointer;transition:opacity .35s,transform .35s,border-color .25s}
    .train-car.active{border-color:#1d4ed8;box-shadow:0 0 0 2px rgba(29,78,216,.18)}
    .train-car.tone-fact{background:linear-gradient(180deg,#dbeafe,#fff)}
    .train-car.tone-faith{background:linear-gradient(180deg,#d1fae5,#fff)}
    .train-car.tone-feeling{background:linear-gradient(180deg,#fef3c7,#fff)}
    .train-car.detached{opacity:.28;transform:translateX(28px) rotate(4deg);pointer-events:none}
    .train-svg{display:block;width:100%;max-width:420px;height:110px;margin:6px auto;border-radius:12px;background:rgba(255,255,255,.85)}
    .abc-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
    .abc-card{border:2px solid #bfdbfe;border-radius:14px;padding:12px;background:#fff;cursor:pointer}
    .abc-card.active{border-color:#1d4ed8;background:#eff6ff}
    .abc-card.tone-admit{border-top:5px solid #f59e0b}
    .abc-card.tone-believe{border-top:5px solid #2563eb}
    .abc-card.tone-invite{border-top:5px solid #059669}
    .decision-box{background:linear-gradient(135deg,#fff7ed,#ecfdf5);border:2px solid #86efac;border-radius:16px;padding:14px}
    .decision-prayer{font-size:14px;font-weight:700;line-height:1.7;margin:8px 0;padding:12px;border-radius:12px;background:#fff;border:1px dashed #86efac}
    .response-row{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}
    .action48{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin-top:8px}
    .knock-box,.follow-box{border:2px solid #6ee7b7;border-radius:14px;padding:12px;background:linear-gradient(180deg,#ecfdf5,#fff);margin:8px 0}
    .knock-door{width:72px;height:96px;margin:8px auto;border:3px solid #92400e;border-radius:8px 8px 4px 4px;background:linear-gradient(180deg,#fbbf24,#d97706);position:relative;cursor:pointer}
    .knock-door::after{content:"";position:absolute;right:10px;top:42%;width:10px;height:10px;border-radius:50%;background:#78350f}
    .knock-door.open{background:linear-gradient(180deg,#fde68a,#fbbf24);transform:perspective(200px) rotateY(-28deg);transform-origin:left center}
    .highlight-card{border-top:5px solid #2563eb}
    @media(max-width:680px){.abc-grid{grid-template-columns:1fr}}
"""

TRAIN_JS = r"""
  function trainSvgMarkup(feelingOff) {
    var feeling = feelingOff
      ? '<g opacity="0.25" transform="translate(36 8) rotate(8)"><rect x="250" y="58" width="58" height="36" rx="8" fill="#fde68a" stroke="#d97706" stroke-width="2"></rect><circle cx="264" cy="98" r="8" fill="#64748b"></circle><circle cx="292" cy="98" r="8" fill="#64748b"></circle></g>'
      : '<rect x="250" y="58" width="58" height="36" rx="8" fill="#fde68a" stroke="#d97706" stroke-width="2"></rect><circle cx="264" cy="98" r="8" fill="#64748b"></circle><circle cx="292" cy="98" r="8" fill="#64748b"></circle>';
    return '<rect x="12" y="78" width="300" height="8" rx="4" fill="#cbd5e1"></rect>' +
      '<rect x="24" y="48" width="70" height="46" rx="10" fill="#1d4ed8"></rect>' +
      '<rect x="36" y="30" width="36" height="22" rx="6" fill="#60a5fa"></rect>' +
      '<circle cx="40" cy="98" r="9" fill="#0f172a"></circle><circle cx="78" cy="98" r="9" fill="#0f172a"></circle>' +
      '<rect x="108" y="58" width="58" height="36" rx="8" fill="#6ee7b7" stroke="#059669" stroke-width="2"></rect>' +
      '<circle cx="122" cy="98" r="8" fill="#64748b"></circle><circle cx="150" cy="98" r="8" fill="#64748b"></circle>' +
      '<rect x="178" y="58" width="58" height="36" rx="8" fill="#a7f3d0" stroke="#047857" stroke-width="2"></rect>' +
      '<circle cx="192" cy="98" r="8" fill="#64748b"></circle><circle cx="220" cy="98" r="8" fill="#64748b"></circle>' +
      feeling +
      '<text x="40" y="76" fill="#fff" font-size="11" font-weight="800">Fact</text>' +
      '<text x="120" y="80" fill="#065f46" font-size="10" font-weight="800">Faith</text>';
  }

  function renderFaithTrain() {
    var cars = pc.faith_train_cars || [];
    var idx = state.trainIdx || 0;
    var feelingOff = !!state.feelingOff;
    var box = document.getElementById("trainStage");
    if (box) box.className = "train-stage card data-interactive" + (feelingOff ? " feeling-off" : "");
    var svg = document.getElementById("trainSvg");
    if (svg) svg.innerHTML = trainSvgMarkup(feelingOff);
    var row = document.getElementById("trainCars");
    if (row) {
      row.innerHTML = cars.map(function (car, i) {
        var detached = feelingOff && car.id === "feeling";
        var active = !detached && i === idx;
        return '<button type="button" class="train-car tone-' + escapeHtml(car.tone || "") +
          (active ? " active" : "") + (detached ? " detached" : "") +
          '" data-train="' + i + '"' + (detached ? " disabled" : "") + ">" +
          withBridge(car.label || {}) + "</button>";
      }).join("");
    }
    var car = cars[feelingOff && cars[idx] && cars[idx].id === "feeling" ? 0 : idx] || cars[0] || {};
    var el;
    el = document.getElementById("trainLabel"); if (el) el.innerHTML = withBridge(car.label || {});
    el = document.getElementById("trainHeadline"); if (el) el.innerHTML = withBridge(car.headline || {});
    el = document.getElementById("trainDesc"); if (el) el.innerHTML = withBridge(car.desc || {});
    var vk = car.verse_key || pack.scripture_primary.key;
    var vv = verseFromKey(vk, state.lang);
    el = document.getElementById("trainVerseRef"); if (el) el.textContent = vv.ref;
    el = document.getElementById("trainVerseText"); if (el) {
      var vt = escapeHtml(vv.text);
      if (state.bridge !== "off" && state.bridge !== state.lang) {
        var vb = verseFromKey(vk, state.bridge);
        vt += '<span class="bridge-sub">' + escapeHtml(vb.ref + ": " + vb.text) + "</span>";
      }
      el.innerHTML = vt;
    }
    var detachBtn = document.getElementById("btnDetachFeeling");
    if (detachBtn) {
      var labels = {
        "zh-Hant": feelingOff ? "接回『感覺』車廂" : "試著摘掉『感覺』車廂",
        en: feelingOff ? "Reattach the Feeling car" : "Try removing the Feeling car",
        vi: feelingOff ? "Gắn lại toa Cảm xúc" : "Thử tháo toa Cảm xúc",
        id: feelingOff ? "Pasang lagi gerbong Perasaan" : "Coba lepas gerbong Perasaan"
      };
      detachBtn.textContent = labels[state.lang] || labels.en;
    }
    var note = document.getElementById("trainDetachNote");
    if (note) {
      var notes = {
        "zh-Hant": feelingOff ? "看：火車頭（事實）與信心仍穩穩前行——沒感覺 ≠ 沒得救。" : "點一節車廂看解說；也可試著摘掉最後一節。",
        en: feelingOff ? "See: Fact and Faith keep moving — no feeling ≠ not saved." : "Tap a car for the explanation; you can also try removing the last car.",
        vi: feelingOff ? "Thấy chưa: Sự kiện và Đức tin vẫn chạy — không cảm xúc ≠ chưa được cứu." : "Chạm từng toa để xem; cũng có thể thử tháo toa cuối.",
        id: feelingOff ? "Lihat: Fakta dan Iman tetap berjalan — tidak merasa ≠ belum diselamatkan." : "Ketuk gerbong untuk penjelasan; Anda juga bisa mencoba melepas gerbong terakhir."
      };
      note.textContent = notes[state.lang] || notes.en;
    }
  }

  function renderAbc() {
    var steps = pc.abc_steps || [];
    var idx = state.abcIdx || 0;
    var grid = document.getElementById("abcGrid");
    if (grid) {
      grid.innerHTML = steps.map(function (s, i) {
        return '<button type="button" class="abc-card tone-' + escapeHtml(s.tone || "") +
          (i === idx ? " active" : "") + ' data-abc="' + i + '"><strong>' +
          withBridge(s.label || {}) + '</strong><p style="margin:6px 0 0;font-size:13px;font-weight:700;">' +
          withBridge(s.title || {}) + "</p></button>";
      }).join("");
    }
    var st = steps[idx] || steps[0] || {};
    var el = document.getElementById("abcBody");
    if (el) el.innerHTML = withBridge(st.body || {});
    var vk = st.verse_key || pack.scripture_primary.key;
    var vv = verseFromKey(vk, state.lang);
    el = document.getElementById("abcVerseRef"); if (el) el.textContent = vv.ref;
    el = document.getElementById("abcVerseText"); if (el) {
      var vt = escapeHtml(vv.text);
      if (state.bridge !== "off" && state.bridge !== state.lang) {
        var vb = verseFromKey(vk, state.bridge);
        vt += '<span class="bridge-sub">' + escapeHtml(vb.ref + ": " + vb.text) + "</span>";
      }
      el.innerHTML = vt;
    }
  }

  function renderDecision() {
    var el = document.getElementById("decisionPrayer");
    if (el) el.innerHTML = withBridge(pc.decision_prayer || {});
    el = document.getElementById("decisionHint");
    if (el) el.innerHTML = withBridge(pc.decision_hint || {});
    var key = pc.response_storage_key || "b100_l4_response";
    var saved = "";
    try { saved = localStorage.getItem(key) || ""; } catch (err) {}
    var row = document.getElementById("responseRow");
    if (row) {
      row.innerHTML = (pc.response_options || []).map(function (opt) {
        var on = saved === opt.id;
        return '<button type="button" class="btn-sm' + (on ? " primary" : "") +
          '" data-response="' + escapeHtml(opt.id) + '">' + withBridge(opt.label || {}) + "</button>";
      }).join("");
    }
    var reply = document.getElementById("responseReply");
    if (reply) {
      var found = (pc.response_options || []).filter(function (o) { return o.id === saved; })[0];
      reply.hidden = !found;
      reply.innerHTML = found ? withBridge(found.reply || {}) : "";
    }
    var chk = document.getElementById("action48Check");
    if (chk) {
      try { chk.checked = localStorage.getItem("b100_l4_action48") === "1"; } catch (err2) { chk.checked = false; }
    }
    var lab = document.getElementById("action48Label");
    if (lab) {
      var labs = {
        "zh-Hant": "48 小時內：把一件不安的事交託給主（本機打卡）",
        en: "Within 48 hours: entrust one worry to the Lord (local check-in)",
        vi: "Trong 48 giờ: phó thác một điều lo lắng cho Chúa (đánh dấu cục bộ)",
        id: "Dalam 48 jam: serahkan satu kekhawatiran kepada Tuhan (centang lokal)"
      };
      lab.textContent = labs[state.lang] || labs.en;
    }
  }

  function renderChildGames() {
    var knockStatus = document.getElementById("knockStatus");
    var door = document.getElementById("knockDoor");
    if (door) door.classList.toggle("open", state.knockOpen);
    if (knockStatus) {
      var msgs = {
        "zh-Hant": state.knockOpen
          ? "門開了！耶穌溫柔地說：「我與你一同坐席。」你也可以再關上門、再玩一次。"
          : (state.knocked
            ? "有人在輕輕敲門……你要開門邀請嗎？"
            : "點「敲敲門」，想像啟示錄 3:20：耶穌很有禮貌地等你開門。"),
        en: state.knockOpen
          ? "The door is open! Jesus gently says, 'I will dine with you.' You can close and play again."
          : (state.knocked
            ? "Someone is knocking softly… Will you open and invite?"
            : "Tap 'Knock knock' and picture Revelation 3:20: Jesus politely waits for you to open."),
        vi: state.knockOpen
          ? "Cửa mở rồi! Chúa Giê-xu dịu dàng nói: 'Ta sẽ dự tiệc với con.' Bạn có thể đóng lại và chơi nữa."
          : (state.knocked
            ? "Có tiếng gõ cửa nhẹ… Bạn có mở cửa mời không?"
            : "Chạm 'Gõ cửa', tưởng tượng Khải 3:20: Chúa Giê-xu lịch sự chờ bạn mở."),
        id: state.knockOpen
          ? "Pintu terbuka! Yesus berkata lembut: 'Aku akan makan bersama denganmu.' Kamu bisa menutup dan main lagi."
          : (state.knocked
            ? "Ada ketukan lembut… Maukah kamu membuka dan mengundang?"
            : "Ketuk 'Tok tok' dan bayangkan Wahyu 3:20: Yesus menunggu dengan sopan.")
      };
      knockStatus.textContent = msgs[state.lang] || msgs.en;
    }
    var openBtn = document.getElementById("btnKnockOpen");
    if (openBtn) openBtn.hidden = !state.knocked || state.knockOpen;
    var againBtn = document.getElementById("btnKnockAgain");
    if (againBtn) againBtn.hidden = !state.knockOpen;
    var followScore = document.getElementById("followStarScore");
    if (followScore) {
      var followMsgs = {
        "zh-Hant": "⭐ 信任跟隨打卡：" + (state.followStars || 0) + " / 3",
        en: "⭐ Trust-follow check-ins: " + (state.followStars || 0) + " / 3",
        vi: "⭐ Điểm theo Chúa: " + (state.followStars || 0) + " / 3",
        id: "⭐ Centang ikut percaya: " + (state.followStars || 0) + " / 3"
      };
      followScore.textContent = followMsgs[state.lang] || followMsgs.en;
    }
  }
"""

TRAIN_BODY = """
    <div id="trainStage" class="train-stage card data-interactive">
      <h2 id="hdr-train">🚂 信心小火車</h2>
      <p class="block-hint" id="trainDetachNote"></p>
      <svg id="trainSvg" class="train-svg" viewBox="0 0 340 120" role="img" aria-label="Faith train"></svg>
      <div class="train-cars" id="trainCars"></div>
      <button type="button" class="btn-sm primary" id="btnDetachFeeling">試著摘掉『感覺』車廂</button>
      <p id="trainLabel" style="font-weight:800;margin:10px 0 4px;"></p>
      <h3 id="trainHeadline" style="margin:0 0 6px;font-size:15px;"></h3>
      <p id="trainDesc" style="margin:0 0 8px;font-size:13.5px;"></p>
      <div class="verse-box"><div id="trainVerseRef" class="verse-ref"></div><p id="trainVerseText" class="verse-text"></p></div>
    </div>
    <div id="abcBox" class="section-card data-interactive">
      <h2 id="hdr-abc">✅ ABC 決志步進</h2>
      <div class="abc-grid" id="abcGrid"></div>
      <p id="abcBody" style="margin:10px 0 8px;font-size:14px;font-weight:700;"></p>
      <div class="verse-box"><div id="abcVerseRef" class="verse-ref"></div><p id="abcVerseText" class="verse-text"></p></div>
    </div>
    <div id="decisionBox" class="decision-box data-interactive">
      <h2 id="hdr-decision">🙏 決志禱告（可跟讀）</h2>
      <div class="decision-prayer" id="decisionPrayer"></div>
      <p id="decisionHint" class="block-hint"></p>
      <div class="response-row" id="responseRow"></div>
      <p id="responseReply" class="box-tint-green" hidden></p>
      <div class="action48">
        <label style="font-weight:800;display:flex;gap:8px;align-items:center;">
          <input type="checkbox" id="action48Check" />
          <span id="action48Label">48 小時行動打卡</span>
        </label>
      </div>
    </div>
"""

HIGHLIGHT_BODY = """
    <div class="section-card">
      <h2 id="hdr-highlights">✨ 三張重點卡</h2>
      <div id="highlightCards" class="grid-3"></div>
    </div>
"""

CHILD_GAMES_BODY = """
    <div class="knock-box data-interactive" id="knockGame">
      <h3 style="margin:0 0 6px;">🚪 啟 3:20 輕輕敲門</h3>
      <div id="knockDoor" class="knock-door" role="img" aria-label="Door"></div>
      <p id="knockStatus" style="font-weight:700;"></p>
      <div style="display:flex;flex-wrap:wrap;gap:8px;">
        <button type="button" class="btn-sm primary" id="btnKnock">敲敲門</button>
        <button type="button" class="btn-sm" id="btnKnockOpen" hidden>開門邀請</button>
        <button type="button" class="btn-sm" id="btnKnockAgain" hidden>再玩一次</button>
      </div>
    </div>
    <div class="follow-box data-interactive" id="followGame">
      <h3 style="margin:0 0 6px;">⭐ 信任跟隨小行動</h3>
      <p id="followStarScore" style="font-weight:800;color:#047857;"></p>
      <button type="button" class="btn-sm primary" id="btnFollowStar">跟著船長走一步（集星）</button>
      <button type="button" class="btn-sm" id="btnFollowReset">再玩一次</button>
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
    js = js.replace('var LESSON = "T4-T1-L2";', 'var LESSON = "T4-T1-L4";')
    js = js.replace('var noteKey = "b100_teacher_note_" + LESSON;', 'var noteKey = "b100_teacher_note_T4-T1-L4";')
    js = js.replace("b100_l2_", "b100_l4_")
    js = js.replace(
        "turnIdx: 0\n  };",
        "trainIdx: 0,\n    feelingOff: false,\n    abcIdx: 0,\n    knocked: false,\n    knockOpen: false,\n    followStars: 0\n  };",
    )
    js = replace_between(js, "  function turnFromSlider", "  function renderQuiz()", TRAIN_JS + "\n\n  ")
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
        "    renderFaithTrain();\n    renderAbc();\n    renderDecision();\n    renderQuiz();\n    renderChild();\n    renderChildGames();",
    )
    # Insert child games after activities list in renderChild
    js = js.replace(
        'if (act) act.innerHTML = "<ul>" + (c.activities || []).map(function (x) { return "<li class=\\"card data-interactive\\">" + withBridge(x) + "</li>"; }).join("") + "</ul>";',
        'if (act) act.innerHTML = "<ul>" + (c.activities || []).map(function (x) { return "<li class=\\"card data-interactive\\">" + withBridge(x) + "</li>"; }).join("") + "</ul>";\n    renderChildGames();',
    )
    js = replace_between(
        js,
        '    document.querySelectorAll(".turn-pill")',
        '    document.getElementById("quizList")',
        """    document.getElementById("trainCars").addEventListener("click", function (e) {
      var b = e.target.closest("[data-train]");
      if (!b) return;
      state.trainIdx = Number(b.getAttribute("data-train"));
      renderFaithTrain();
    });
    var detach = document.getElementById("btnDetachFeeling");
    if (detach) detach.addEventListener("click", function () {
      state.feelingOff = !state.feelingOff;
      if (state.feelingOff && (pc.faith_train_cars || [])[state.trainIdx] && pc.faith_train_cars[state.trainIdx].id === "feeling") {
        state.trainIdx = 0;
      }
      renderFaithTrain();
    });
    document.getElementById("abcGrid").addEventListener("click", function (e) {
      var b = e.target.closest("[data-abc]");
      if (!b) return;
      state.abcIdx = Number(b.getAttribute("data-abc"));
      renderAbc();
    });
    document.getElementById("responseRow").addEventListener("click", function (e) {
      var b = e.target.closest("[data-response]");
      if (!b) return;
      var key = pc.response_storage_key || "b100_l4_response";
      try { localStorage.setItem(key, b.getAttribute("data-response") || ""); } catch (err) {}
      renderDecision();
    });
    var a48 = document.getElementById("action48Check");
    if (a48) a48.addEventListener("change", function () {
      try { localStorage.setItem("b100_l4_action48", a48.checked ? "1" : "0"); } catch (err) {}
    });
    var btnKnock = document.getElementById("btnKnock");
    if (btnKnock) btnKnock.addEventListener("click", function () {
      state.knocked = true; state.knockOpen = false; renderChildGames();
    });
    var btnOpen = document.getElementById("btnKnockOpen");
    if (btnOpen) btnOpen.addEventListener("click", function () {
      state.knockOpen = true;
      try {
        var saved = JSON.parse(localStorage.getItem("b100_l4_climb_stars") || "{}");
        saved.knock = 1;
        localStorage.setItem("b100_l4_climb_stars", JSON.stringify(saved));
      } catch (err) {}
      renderChildGames();
      renderChildStars();
    });
    var btnAgain = document.getElementById("btnKnockAgain");
    if (btnAgain) btnAgain.addEventListener("click", function () {
      state.knocked = false; state.knockOpen = false; renderChildGames();
    });
    var btnFollow = document.getElementById("btnFollowStar");
    if (btnFollow) btnFollow.addEventListener("click", function () {
      state.followStars = Math.min(3, (state.followStars || 0) + 1);
      try {
        var saved2 = JSON.parse(localStorage.getItem("b100_l4_climb_stars") || "{}");
        saved2.follow = state.followStars;
        localStorage.setItem("b100_l4_climb_stars", JSON.stringify(saved2));
      } catch (err2) {}
      renderChildGames();
      renderChildStars();
    });
    var btnFollowReset = document.getElementById("btnFollowReset");
    if (btnFollowReset) btnFollowReset.addEventListener("click", function () {
      state.followStars = 0;
      try {
        var saved3 = JSON.parse(localStorage.getItem("b100_l4_climb_stars") || "{}");
        saved3.follow = 0;
        localStorage.setItem("b100_l4_climb_stars", JSON.stringify(saved3));
      } catch (err3) {}
      renderChildGames();
      renderChildStars();
    });
""",
    )
    # Enrich child star score with follow + knock
    js = js.replace(
        """  function renderChildStars() {
    var c = pc.child || {};
    var saved = JSON.parse(localStorage.getItem("b100_l4_climb_stars") || "{}");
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
    try { saved = JSON.parse(localStorage.getItem("b100_l4_climb_stars") || "{}"); } catch (err) { saved = {}; }
    var total = (c.climb_qs || []).length + 2;
    var done = 0;
    (c.climb_qs || []).forEach(function (item, i) { if (saved["c" + i]) done++; });
    if (saved.knock) done++;
    if ((saved.follow || 0) >= 1) done++;
    if (typeof state.followStars === "number" && state.followStars === 0 && saved.follow) {
      state.followStars = Number(saved.follow) || 0;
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
    js = js.replace('progress: "第 2／6 課"', 'progress: "第 4／6 課"')
    js = js.replace('progress: "Lesson 2 / 6"', 'progress: "Lesson 4 of 6"')
    js = js.replace('progress: "Bài 2／6"', 'progress: "Bài 4／6"')
    js = js.replace('progress: "Pelajaran 2／6"', 'progress: "Pelajaran 4 dari 6"')
    headers = {
        'turn: "🔄 180° 轉向光互動", sin2: "🎯 罪的兩面", repent: "🪜 悔改五步"':
            'train: "🚂 信心小火車", abc: "✅ ABC 決志步進", decision: "🙏 決志禱告（可跟讀）", highlights: "✨ 三張重點卡"',
        'turn: "🔄 180° Turnaround", sin2: "🎯 Two Sides of Sin", repent: "🪜 Five Steps"':
            'train: "🚂 Faith Train", abc: "✅ ABC Steps", decision: "🙏 Commitment Prayer", highlights: "✨ Three Highlights"',
        'turn: "🔄 Quay 180°", sin2: "🎯 Hai mặt tội lỗi", repent: "🪜 Năm bước"':
            'train: "🚂 Tàu Đức Tin", abc: "✅ Ba Bước ABC", decision: "🙏 Lời Cầu Nguyện", highlights: "✨ Ba Điểm Chính"',
        'turn: "🔄 Berbalik 180°", sin2: "🎯 Dua Sisi Dosa", repent: "🪜 Lima Langkah"':
            'train: "🚂 Kereta Iman", abc: "✅ Langkah ABC", decision: "🙏 Doa Komitmen", highlights: "✨ Tiga Sorotan"',
    }
    for old, new in headers.items():
        js = js.replace(old, new)
    js = js.replace('gest: "✋ 本課手勢（6 步）"', 'gest: "✋ 本課手勢（5 步）"')
    js = js.replace('gest: "✋ Gestures (6)"', 'gest: "✋ Gestures (5)"')
    js = js.replace('gest: "✋ Động tác (6)"', 'gest: "✋ Động tác (5)"')
    js = js.replace('gest: "✋ Gestur (6)"', 'gest: "✋ Gestur (5)"')
    # Append tools list into appendix schedule area if present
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
    body = body.replace('id="lessonProgress">第 2／6 課', 'id="lessonProgress">第 4／6 課')
    body = body.replace('id="btnPrev" href="T4-T1-L1.html"', 'id="btnPrev" href="T4-T1-L3.html"')
    body = body.replace('id="btnNext" href="T4-T1-L3.html"', 'id="btnNext" href="T4-T1-L5.html"')
    body = body.replace("../../cn/T4/image_t1/image_t1_04.png", "../../cn/T4/image_t1/image_t1_05.png")
    body = body.replace("✋ 本課手勢（6 步）", "✋ 本課手勢（5 步）")
    body = replace_between(body, '    <div id="turnStage"', f"    {READING_STUB}", TRAIN_BODY)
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
    body = body.replace("packs/T4-T1-L2_study_pack.js", "packs/T4-T1-L4_study_pack.js")
    body = body.replace("packs/T4-T1-L2_reading_i18n.js", "packs/T4-T1-L4_reading_i18n.js")
    return body


def main() -> None:
    page_js = build_page_js()
    body = build_body(page_js)
    css = base.INLINE_CSS + TRAIN_CSS
    html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>T4-T1-L4｜信而得永生</title>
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

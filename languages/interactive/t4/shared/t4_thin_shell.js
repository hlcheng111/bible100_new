/* Bible100 Four Pillars — Thin Shared Shell JS (100% offline file:// safe, zero fetch)
 * Handles cross-lesson common fixes:
 * 1. Debug bar gating (?debug=1 only)
 * 2. External link hardening (target="_blank" rel="noopener noreferrer")
 * 3. Foreign language Chinese <details> auto-collapse & clean i18n text sync
 * 4. Wave 5A: pillar action-table drawer + print hand-card (no fetch)
 */
(function (global) {
  "use strict";

  /* Compact SSOT for drawer (mirrors landing action tables; offline-only). */
  var ACTION = {
    t1: {
      title: "T1 約 3:16 · 十步動作說明總表",
      headers: ["步", "手勢", "意義", "進程", "經文", "課"],
      rows: [
        ["1", "左手舉＝神", "有一位真神", "神的存在", "創1:1", "L1"],
        ["2", "右手舉＝人", "人被造", "人的存在", "創1:27", "L1"],
        ["3", "雙手相接", "照形象造人", "神創造", "創1:27", "L1"],
        ["4", "相接移右", "人神同在／神是愛", "神是愛", "約一4:8", "L1"],
        ["5", "右手持罪書下沉", "與神隔絕", "人犯罪", "羅3:23；6:23", "L1·L2"],
        ["6", "上提又落下（撞壁）", "靠自己回不去", "人靠自己", "弗2:8-9", "L1·L2"],
        ["7", "左手向下扛重物", "獨生子承擔", "神救贖", "約3:16", "L1·L3"],
        ["8", "拋重物＋十架伸展", "十字架救法", "十字架", "約1:12；羅10:9", "L1·L3·L4"],
        ["9", "雙手再相接提升", "信而得救", "人信靠", "羅10:9；10:13", "L1·L4"],
        ["10", "並合移右／歡迎", "作神兒女", "得永生", "約一5:12-13", "L1·L5·L6"]
      ],
      lessonSteps: { 1: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 2: [5, 6], 3: [7, 8], 4: [8, 9], 5: [10], 6: [10] }
    },
    t2: {
      title: "T2 主禱文 · 四位置×10 步動作說明總表",
      headers: ["步", "位置", "手勢", "經句", "課"],
      rows: [
        ["1", "①父", "按胸→指天→雙手向天", "我們在天上的父", "L1"],
        ["2", "②願", "合掌上下分開", "願人都尊你的名為聖", "L2"],
        ["3", "②願", "王冠頭頂→腹", "願你的國降臨", "L3"],
        ["4", "②願", "在地分開→在天相合", "願你的旨意行在地上…", "L4"],
        ["5", "③求", "口前→腹", "日用的飲食今日賜給我們", "L5"],
        ["6", "③求", "交叉按胸→雙甩", "免我們的債，如同我們免了人的債", "L6"],
        ["7", "③求", "掌外併＋側頭", "不叫我們遇見試探", "L7"],
        ["8", "③求", "舉盾擋前", "救我們脫離兇惡", "L8"],
        ["9", "④頌", "國·權·榮手勢", "國度、權柄、榮耀全是你的", "L9"],
        ["10", "中間", "合十拇指交叉", "阿們", "L9·L10"]
      ],
      lessonSteps: { 1: [1], 2: [2], 3: [3], 4: [4], 5: [5], 6: [6], 7: [7], 8: [8], 9: [9, 10], 10: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] }
    },
    t3: {
      title: "T3 使徒信經 · 5 位置×22 步動作說明總表",
      headers: ["步", "位置", "手勢", "信經句", "課"],
      rows: [
        ["1", "1父", "拍胸＋食指向上", "我信上帝", "L2"],
        ["2", "1父", "握拳伸腰旁", "全能的父", "L2"],
        ["3", "1父", "兩掌上下合分", "創造天地的主", "L2"],
        ["4", "2子", "拍胸＋食指向上", "我信我主耶穌基督", "L3"],
        ["5", "2子", "食指轉眼前", "上帝的獨生子", "L3"],
        ["6", "2子", "拇指勾＋鴿子降", "因著聖靈感孕", "L3"],
        ["7", "2子", "腹前抱嬰輕搖", "從童貞女馬利亞所生", "L3"],
        ["8", "2子", "雙手相握向前", "在本丟彼拉多手下受難", "L3"],
        ["9", "2子", "兩手平伸", "被釘…受死", "L3"],
        ["10", "2子", "垂手彎身蹲下", "埋葬；降在陰間", "L4"],
        ["11", "2子", "三指＋起身", "第三天從死裡復活", "L4"],
        ["12", "2子", "食指並排上升", "升天", "L4"],
        ["13", "2子", "合十傾向右", "坐在全能父上帝的右邊", "L4"],
        ["14", "2子", "食指並排下降", "將來必從那裡降臨", "L4"],
        ["15", "2子", "右食指點掌上／下", "審判活人，死人", "L4"],
        ["16", "3靈", "拍胸＋鴿子降", "我信聖靈", "L5"],
        ["17", "4同在", "雙手高舉如屋頂", "我信聖而公之教會", "L7"],
        ["18", "4同在", "互扶手肘", "我信聖徒相通", "L8"],
        ["19", "4同在", "互勾再甩開", "我信罪得赦免", "L8"],
        ["20", "5外展", "彎腰再伸起", "我信身體復活", "L9"],
        ["21", "5外展", "雙手開至頭頂望天", "我信永生", "L9"],
        ["22", "5外展", "兩手合十", "阿們", "L9"]
      ],
      lessonSteps: {
        1: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22],
        2: [1, 2, 3],
        3: [4, 5, 6, 7, 8, 9],
        4: [10, 11, 12, 13, 14, 15],
        5: [16],
        6: [1, 4, 16],
        7: [17],
        8: [18, 19],
        9: [20, 21, 22],
        10: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22]
      }
    },
    t4: {
      title: "T4 屬靈軍裝 · 0–7 步身體次序動作說明總表",
      headers: ["步", "部位", "裝備", "手勢", "宣言", "課"],
      rows: [
        ["0", "站穩", "靠主", "雙腳與肩同寬站好", "靠著主作剛強的人", "L1"],
        ["1", "頭", "救恩頭盔", "雙手捧帽戴上", "用救恩當頭盔", "L2"],
        ["2", "胸", "公義護心鏡", "雙掌交疊按胸", "用公義當護心鏡遮胸", "L3"],
        ["3", "腰", "真理腰帶", "雙手從腰側向中束", "用真理當帶子束腰", "L4"],
        ["4", "腳", "平安福音鞋", "原地踏兩步", "用平安的福音當鞋穿上", "L5"],
        ["5", "左手", "信心盾牌", "左臂舉盾於胸前", "用信心當盾牌", "L6"],
        ["6", "右手", "聖靈寶劍", "打開聖經向前一指", "用神的道當寶劍", "L7"],
        ["7", "全身", "多方禱告", "雙手合十", "靠聖靈隨時多方禱告", "L9"]
      ],
      lessonSteps: { 1: [0, 1, 2, 3, 4, 5, 6, 7], 2: [1], 3: [2], 4: [3], 5: [4], 6: [5], 7: [6], 8: [0, 1, 2, 3, 4, 5, 6, 7], 9: [7], 10: [0, 1, 2, 3, 4, 5, 6, 7] }
    }
  };

  function isDebug() {
    try {
      return /(?:\?|&)debug=1(?:&|$)/.test(global.location.search || "");
    } catch (_) {
      return false;
    }
  }

  function applyDebugBarGate(root) {
    var scope = root || document;
    var debug = isDebug();
    var bars = scope.querySelectorAll("#self-check-bar, .diag-bar");
    for (var i = 0; i < bars.length; i++) {
      bars[i].hidden = !debug;
    }
  }

  function hardenExternalLinks(root) {
    var scope = root || document;
    var links = scope.querySelectorAll('a[href^="http://"], a[href^="https://"]');
    for (var i = 0; i < links.length; i++) {
      var a = links[i];
      a.setAttribute("target", "_blank");
      var rel = (a.getAttribute("rel") || "").trim();
      var tokens = rel ? rel.split(/\s+/) : [];
      if (tokens.indexOf("noopener") === -1) tokens.push("noopener");
      if (tokens.indexOf("noreferrer") === -1) tokens.push("noreferrer");
      a.setAttribute("rel", tokens.join(" "));
    }
  }

  function pickAttr(el, prefix, lang) {
    var norm = !lang || lang === "zh-Hant" ? "zh" : lang;
    var val = el.getAttribute(prefix + norm);
    if (!val && norm !== "zh") val = el.getAttribute(prefix + "en");
    if (!val) val = el.getAttribute(prefix + "zh");
    return val;
  }

  function syncForeignDetails(lang, root) {
    var scope = root || document;
    var isZh = !lang || lang === "zh-Hant";

    var motherList = scope.querySelectorAll("details.zh-mother-details");
    for (var i = 0; i < motherList.length; i++) {
      var mother = motherList[i];
      // Full reading i18n keeps #sec-reading open in foreign langs
      if (mother.getAttribute("data-has-reading-i18n") === "1") continue;
      mother.open = isZh;
    }

    var zhOnlyList = scope.querySelectorAll("details.zh-only-details");
    for (var j = 0; j < zhOnlyList.length; j++) {
      var det = zhOnlyList[j];
      det.open = isZh ? det.open : false;
      var sum = det.querySelector(":scope > summary");
      if (sum && sum.hasAttribute("data-sum-zh")) {
        var sTxt = pickAttr(sum, "data-sum-", lang);
        if (sTxt) sum.textContent = sTxt;
      }
    }

    var i18nEls = scope.querySelectorAll("[data-i18n-zh]");
    for (var k = 0; k < i18nEls.length; k++) {
      var el = i18nEls[k];
      var txt = pickAttr(el, "data-i18n-", lang);
      if (txt !== null && txt !== undefined) {
        el.textContent = txt;
      }
    }
  }

  function parseLessonId() {
    try {
      var path = (global.location && global.location.pathname) || "";
      var m = path.match(/T4-T([1-4])-L(\d+)\.html/i);
      if (!m) return null;
      return { track: "t" + m[1], lesson: parseInt(m[2], 10) };
    } catch (_) {
      return null;
    }
  }

  function mountActionDrawer() {
    if (document.getElementById("b100-action-drawer")) return;
    var id = parseLessonId();
    if (!id || !ACTION[id.track]) return;
    var pack = ACTION[id.track];
    var hi = {};
    var steps = pack.lessonSteps[id.lesson] || [];
    for (var s = 0; s < steps.length; s++) hi[String(steps[s])] = true;

    var trackNum = id.track.replace(/^t/i, "");
    var lessonCol = pack.headers.length - 1;
    function lessonLinksHtml(cell) {
      var raw = String(cell == null ? "" : cell);
      var parts = raw.split(/[·・•,，/\s]+/).filter(Boolean);
      if (!parts.length) return raw;
      return parts
        .map(function (p) {
          var m = String(p).match(/^L(\d+)$/i);
          if (!m) return p;
          var n = m[1];
          var href = "T4-T" + trackNum + "-L" + n + ".html";
          var mark = Number(n) === Number(id.lesson) ? ' <span class="b100-here-mark">● 本課</span>' : "";
          return '<a href="' + href + '">L' + n + "</a>" + mark;
        })
        .join("·");
    }
    var thead = "<tr>" + pack.headers.map(function (h) {
      return "<th>" + h + "</th>";
    }).join("") + "</tr>";
    var body = pack.rows.map(function (row) {
      var cls = hi[String(row[0])] ? ' class="b100-action-here"' : "";
      return "<tr" + cls + ">" + row.map(function (c, ci) {
        if (ci === lessonCol) return "<td>" + lessonLinksHtml(c) + "</td>";
        return "<td>" + c + "</td>";
      }).join("") + "</tr>";
    }).join("");

    var wrap = document.createElement("details");
    wrap.id = "b100-action-drawer";
    wrap.className = "zh-only-details b100-action-drawer b100-print-only";
    wrap.open = false;
    wrap.innerHTML =
      '<summary data-sum-zh="📋 本柱完整動作說明總表（高亮本課位置）" data-sum-en="📋 Action table (this pillar)" data-sum-vi="📋 Bảng động tác">📋 本柱完整動作說明總表（高亮本課位置）</summary>' +
      '<div class="b100-action-toolbar">' +
      '<button type="button" class="b100-print-handcard" id="b100-print-handcard">🖨️ 列印動作手卡</button>' +
      "</div>" +
      '<p class="b100-action-note" data-i18n-zh="黃底＝本課對應步數。場地與細節見各柱導覽頁 #action-table。" data-i18n-en="Yellow = this lesson steps." data-i18n-vi="Vàng = bước của bài này.">黃底＝本課對應步數。場地與細節見各柱導覽頁 #action-table。</p>' +
      '<div class="b100-action-scroll"><table class="b100-action-table"><thead>' +
      thead +
      "</thead><tbody>" +
      body +
      "</tbody></table></div>";

    var anchor =
      document.querySelector("main") ||
      document.querySelector(".wrap") ||
      document.querySelector(".page") ||
      document.body;
    var insertBefore =
      document.querySelector("footer") ||
      document.getElementById("self-check-bar") ||
      null;
    if (insertBefore && insertBefore.parentNode === anchor) {
      anchor.insertBefore(wrap, insertBefore);
    } else {
      anchor.appendChild(wrap);
    }

    var btn = document.getElementById("b100-print-handcard");
    if (btn) {
      btn.addEventListener("click", function () {
        wrap.open = true;
        global.print();
      });
    }
  }

  function boot() {
    applyDebugBarGate();
    hardenExternalLinks();
    mountActionDrawer();
  }

  global.B100ThinShell = {
    isDebug: isDebug,
    applyDebugBarGate: applyDebugBarGate,
    hardenExternalLinks: hardenExternalLinks,
    syncForeignDetails: syncForeignDetails,
    mountActionDrawer: mountActionDrawer
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})(window);

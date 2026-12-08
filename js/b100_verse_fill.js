/**
 * Bible100 · 課頁經文填入（讀正式譯本短表，勿 AI 重譯經文）
 * 用法：
 *   <div class="hero-verse" data-b100-verse="43:3:16" data-b100-verse-primary="cuv"></div>
 *   可選 data-b100-verse-bridge="kjv" 顯示細字橋
 *   可選 data-b100-verse-show="cuv,kjv,vi1934,id_ayt" 多語並列
 */
(function (global) {
  "use strict";

  function esc(s) {
    var d = global.document.createElement("div");
    d.textContent = s == null ? "" : String(s);
    return d.innerHTML;
  }

  function fillOne(el) {
    var pack = global.B100CanonVerses;
    if (!pack || !el) return;
    var key = el.getAttribute("data-b100-verse");
    var row = pack.get(key);
    if (!row) return;

    var primary = el.getAttribute("data-b100-verse-primary") || "cuv";
    var bridge = el.getAttribute("data-b100-verse-bridge") || "";
    var show = el.getAttribute("data-b100-verse-show") || "";
    var text = pack.pickText(row, primary);
    var ref = pack.pickRef(row, primary === "kjv" ? "en" : primary === "vi1934" || primary === "vi" ? "vi" : primary === "id_ayt" || primary === "id" ? "id" : "zh");
    var src = (row.source && row.source[primary === "vi" ? "vi1934" : primary === "id" ? "id_ayt" : primary]) || "";

    if (show) {
      var keys = show.split(",").map(function (s) { return s.trim(); }).filter(Boolean);
      var html = '<div class="b100-verse-multi">';
      keys.forEach(function (k) {
        var t = pack.pickText(row, k);
        if (!t) return;
        var label = (row.source && (row.source[k] || row.source[k === "vi" ? "vi1934" : k === "id" ? "id_ayt" : k])) || k;
        html +=
          '<p class="b100-verse-line"><span class="b100-verse-src">' +
          esc(label) +
          "</span> 「" +
          esc(t) +
          "」</p>";
      });
      html +=
        '<p class="b100-verse-ref">（' +
        esc(ref) +
        '） <span class="b100-verse-badge" title="正式譯本引文，非 AI 重譯">譯本原文</span></p></div>';
      el.innerHTML = html;
      return;
    }

    var html =
      "「" +
      esc(text) +
      "」（" +
      esc(ref) +
      (src ? " · " + esc(src) : "") +
      "）";
    if (bridge) {
      var bt = pack.pickText(row, bridge);
      if (bt && bt !== text) {
        html +=
          '<small class="b100-verse-bridge" lang="en">' +
          esc(bt) +
          "</small>";
      }
    }
    html +=
      ' <span class="b100-verse-badge" title="正式譯本引文，非 AI 重譯">譯本原文</span>';
    el.innerHTML = html;
  }

  function fillAll(root) {
    root = root || global.document;
    if (!root || !root.querySelectorAll) return;
    root.querySelectorAll("[data-b100-verse]").forEach(fillOne);
  }

  if (global.document && global.document.readyState === "loading") {
    global.document.addEventListener("DOMContentLoaded", function () {
      fillAll(global.document);
    });
  } else {
    fillAll(global.document);
  }

  global.B100VerseFill = { fillAll: fillAll, fillOne: fillOne };
})(typeof window !== "undefined" ? window : this);

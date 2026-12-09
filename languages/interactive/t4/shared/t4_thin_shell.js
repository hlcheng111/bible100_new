/*!
 * Bible100 T4 thin shared shell — Wave 0
 * Four cross-lesson fixes only.
 */
(function () {
  "use strict";

  var LANG_TIP = {
    en: "Chinese full lesson text is folded below. Open a section only if you need the Traditional Chinese source.",
    vi: "Phần tiếng Trung đầy đủ đã được thu gọn. Chỉ mở khi bạn cần đối chiếu bản gốc.",
    id: "Teks pelajaran lengkap dalam bahasa Cina sudah dilipat. Buka hanya bila perlu membandingkan sumbernya."
  };

  function isDebug() {
    try {
      return /(?:^|[?&])debug=1(?:&|$)/.test(location.search || "");
    } catch (e) {
      return false;
    }
  }

  function applyDebugFlag() {
    if (isDebug()) document.documentElement.setAttribute("data-b100-debug", "1");
    else document.documentElement.removeAttribute("data-b100-debug");
  }

  /** External http(s) links get new-tab attrs (skip anchors / relative / mailto / javascript). */
  function hardenExternalLinks(root) {
    var scope = root || document;
    scope.querySelectorAll('a[href^="http://"], a[href^="https://"]').forEach(function (a) {
      if (!a.getAttribute("target")) a.setAttribute("target", "_blank");
      var rel = (a.getAttribute("rel") || "").toLowerCase();
      if (rel.indexOf("noopener") === -1) {
        a.setAttribute("rel", (rel ? rel + " " : "") + "noopener noreferrer");
      }
    });
  }

  function currentLang() {
    return document.documentElement.getAttribute("data-ui-lang") || "zh";
  }

  function setMotherOpen(open) {
    document
      .querySelectorAll("details[data-b100-mother], details.b100-reading")
      .forEach(function (d) {
        d.open = !!open;
      });
  }

  /** Swap mother <summary> chrome to non-zh so Gate3 does not count CJK in closed-details titles. */
  function localizeMotherSummaries(lang) {
    document
      .querySelectorAll("details[data-b100-mother] > summary, details.b100-reading > summary")
      .forEach(function (sum) {
        if (!sum.getAttribute("data-zh-summary")) {
          sum.setAttribute("data-zh-summary", sum.innerHTML);
        }
        if (lang === "zh") {
          sum.innerHTML = sum.getAttribute("data-zh-summary");
          return;
        }
        sum.innerHTML =
          '<span>Full lesson notes (Traditional Chinese source)</span>' +
          '<span class="b100r-meta">source</span>';
      });
  }

  function updateLangTip(lang) {
    var tip = document.getElementById("b100-lang-tip");
    if (!tip) return;
    if (lang === "zh") {
      tip.hidden = true;
      tip.textContent = "";
      return;
    }
    tip.hidden = false;
    tip.textContent = LANG_TIP[lang] || LANG_TIP.en;
  }

  function setUiLang(lang) {
    var next = lang || "zh";
    document.documentElement.setAttribute("data-ui-lang", next);
    if (next === "zh") {
      document.documentElement.setAttribute("lang", "zh-Hant");
      setMotherOpen(true);
    } else {
      document.documentElement.setAttribute("lang", next === "en" ? "en" : next);
      setMotherOpen(false);
    }
    localizeMotherSummaries(next);
    updateLangTip(next);
    document.querySelectorAll(".b100-lang-strip button[data-lang]").forEach(function (btn) {
      btn.setAttribute("aria-pressed", btn.getAttribute("data-lang") === next ? "true" : "false");
    });
    try {
      localStorage.setItem("b100_t4_ui_lang", next);
    } catch (e) {}
    document.dispatchEvent(new CustomEvent("b100-ui-lang", { detail: { lang: next } }));
  }

  function bindLangStrip() {
    var strip = document.getElementById("b100-lang-strip");
    if (!strip) return;
    strip.addEventListener("click", function (ev) {
      var btn = ev.target.closest("button[data-lang]");
      if (!btn) return;
      setUiLang(btn.getAttribute("data-lang"));
    });
  }

  function init() {
    applyDebugFlag();
    hardenExternalLinks(document);
    bindLangStrip();
    var saved = null;
    try {
      saved = localStorage.getItem("b100_t4_ui_lang");
    } catch (e) {}
    setUiLang(saved === "en" || saved === "vi" || saved === "id" || saved === "zh" ? saved : "zh");

    // Re-harden links that get injected later (layer tabs, galleries).
    var mo = new MutationObserver(function (muts) {
      muts.forEach(function (m) {
        m.addedNodes && m.addedNodes.forEach(function (n) {
          if (n.nodeType === 1) hardenExternalLinks(n);
        });
      });
    });
    mo.observe(document.body, { childList: true, subtree: true });
  }

  window.B100ThinShell = {
    setUiLang: setUiLang,
    hardenExternalLinks: hardenExternalLinks,
    currentLang: currentLang,
    applyDebugFlag: applyDebugFlag
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();

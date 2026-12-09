/* Bible100 Four Pillars — Thin Shared Shell JS (100% offline file:// safe, zero fetch)
 * Handles cross-lesson common fixes:
 * 1. Debug bar gating (?debug=1 only)
 * 2. External link hardening (target="_blank" rel="noopener noreferrer")
 * 3. Foreign language Chinese <details> auto-collapse & clean i18n text sync
 */
(function (global) {
  "use strict";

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
      motherList[i].open = isZh;
    }

    var zhOnlyList = scope.querySelectorAll("details.zh-only-details");
    for (var j = 0; j < zhOnlyList.length; j++) {
      var det = zhOnlyList[j];
      det.open = isZh;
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

  global.B100ThinShell = {
    isDebug: isDebug,
    applyDebugBarGate: applyDebugBarGate,
    hardenExternalLinks: hardenExternalLinks,
    syncForeignDetails: syncForeignDetails
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", function () {
      applyDebugBarGate();
      hardenExternalLinks();
    });
  } else {
    applyDebugBarGate();
    hardenExternalLinks();
  }
})(window);

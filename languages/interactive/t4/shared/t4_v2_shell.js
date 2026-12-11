/* Bible100 Four Pillars — V2.1 Shared Shell JS (offline file://, zero fetch)
 * window.B100V2Shell: lang/bridge helpers, tab chrome, hero_images resolver,
 * plus thin-shell debug/links/action-drawer. Lesson content stays in packs.
 */
(function (global) {
  "use strict";

  function tObj(obj, lang) {
    if (obj == null) return "";
    if (typeof obj === "string") return obj;
    var lg = lang || "zh-Hant";
    return obj[lg] || obj["zh-Hant"] || obj.en || obj.vi || obj.id || "";
  }

  function withBridge(obj, lang, bridge) {
    var main = tObj(obj, lang);
    if (!bridge || bridge === "off" || bridge === lang) return escapeHtml(main);
    var sub = tObj(obj, bridge);
    if (!sub || sub === main) return escapeHtml(main);
    return escapeHtml(main) + '<span class="bridge-sub">' + escapeHtml(sub) + "</span>";
  }

  function escapeHtml(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function getPack(lessonId) {
    var packs = global.B100_T4_STUDY_PACKS || {};
    return packs[lessonId] || global.B100_STUDY_PACK || null;
  }

  /** V2.1: assets.hero_images.{default,child?,advance?} with fallback to hero_webp */
  function resolveHeroSrc(assets, tab) {
    if (!assets) return "";
    var hi = assets.hero_images || {};
    var t = String(tab || "standard");
    if (t === "child" && hi.child) return hi.child;
    if (t === "advance" && hi.advance) return hi.advance;
    return hi.default || assets.hero_webp || "";
  }

  function getLessonVerses(lessonId) {
    var CV = global.B100CanonVerses;
    if (!CV || typeof CV.getForLesson !== "function") return [];
    return CV.getForLesson(lessonId) || [];
  }

  function pickCanonText(row, prefer) {
    var CV = global.B100CanonVerses;
    if (CV && typeof CV.pickText === "function") return CV.pickText(row, prefer);
    if (!row) return "";
    if (prefer === "en") return row.kjv || row.en || "";
    if (prefer === "vi") return row.vi1934 || row.vi || "";
    if (prefer === "id") return row.id_ayt || row.id || "";
    return row.cuv || row.zh || row["zh-Hant"] || "";
  }

  function pickCanonRef(row, locale) {
    var CV = global.B100CanonVerses;
    if (CV && typeof CV.pickRef === "function") return CV.pickRef(row, locale);
    return (row && (row.ref_zh || row.ref)) || "";
  }

  function syncTabs(activeTab) {
    var tabs = document.querySelectorAll(".tab-btn[data-tab]");
    for (var i = 0; i < tabs.length; i++) {
      var id = tabs[i].getAttribute("data-tab");
      tabs[i].classList.toggle("active", id === activeTab);
      var panel = document.getElementById("panel-" + id) || document.querySelector('[data-panel="' + id + '"]');
      if (panel) panel.classList.toggle("active", id === activeTab);
    }
  }

  function syncLangButtons(lang) {
    var btns = document.querySelectorAll(".lang-btn[data-lang]");
    for (var i = 0; i < btns.length; i++) {
      btns[i].classList.toggle("active", btns[i].getAttribute("data-lang") === lang);
    }
  }

  function applyPillar(pillar) {
    var p = String(pillar || "t1").toLowerCase();
    document.documentElement.setAttribute("data-pillar", p);
    if (document.body) document.body.setAttribute("data-pillar", p);
  }

  function bootThin() {
    var thin = global.B100ThinShell;
    if (!thin) return;
    if (typeof thin.applyDebugBarGate === "function") thin.applyDebugBarGate();
    if (typeof thin.hardenExternalLinks === "function") thin.hardenExternalLinks();
    if (typeof thin.mountActionDrawer === "function") thin.mountActionDrawer();
  }

  function syncForeign(lang) {
    var thin = global.B100ThinShell;
    if (thin && typeof thin.syncForeignDetails === "function") {
      thin.syncForeignDetails(lang);
    }
  }

  global.B100V2Shell = {
    tObj: tObj,
    withBridge: withBridge,
    escapeHtml: escapeHtml,
    getPack: getPack,
    resolveHeroSrc: resolveHeroSrc,
    getLessonVerses: getLessonVerses,
    pickCanonText: pickCanonText,
    pickCanonRef: pickCanonRef,
    syncTabs: syncTabs,
    syncLangButtons: syncLangButtons,
    applyPillar: applyPillar,
    syncForeign: syncForeign,
    boot: bootThin
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", bootThin);
  } else {
    bootThin();
  }
})(typeof window !== "undefined" ? window : globalThis);

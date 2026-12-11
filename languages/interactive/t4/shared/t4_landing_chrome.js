/* Bible100 Four Treasures — Landing sticky chrome + site lang SSOT (file:// safe) */
(function (global) {
  "use strict";

  var LANG_KEY = "b100_site_lang";
  var OK = { "zh-Hant": 1, en: 1, vi: 1, id: 1 };
  var NATIVE = {
    "zh-Hant": "繁中",
    en: "EN",
    vi: "VI",
    id: "ID"
  };
  var NAV_I18N = {
    hub: {
      "zh-Hant": "💎 四寶總覽",
      en: "💎 Overview",
      vi: "💎 Tổng quan",
      id: "💎 Ringkasan"
    },
    t1: {
      "zh-Hant": "T1 過橋",
      en: "T1 Bridge",
      vi: "T1 Cầu",
      id: "T1 Jembatan"
    },
    t2: {
      "zh-Hant": "T2 禱告屋",
      en: "T2 Prayer",
      vi: "T2 Cầu nguyện",
      id: "T2 Doa"
    },
    t3: {
      "zh-Hant": "T3 認信路",
      en: "T3 Creed",
      vi: "T3 Tín điều",
      id: "T3 Pengakuan"
    },
    t4: {
      "zh-Hant": "T4 穿戴架",
      en: "T4 Armor",
      vi: "T4 Giáp",
      id: "T4 Perlengkapan"
    }
  };
  var HREFS = {
    hub: "t4_landing.html",
    t1: "t4_t1_landing.html",
    t2: "t4_t2_landing.html",
    t3: "t4_t3_landing.html",
    t4: "t4_t4_landing.html"
  };

  function readLs(key) {
    try {
      return global.localStorage.getItem(key);
    } catch (e) {
      return null;
    }
  }

  function writeLs(key, val) {
    try {
      global.localStorage.setItem(key, val);
    } catch (e) {}
  }

  function normalizeLang(v) {
    if (!v) return null;
    var s = String(v);
    if (s === "zh" || s === "zh-TW" || s === "zh-CN") s = "zh-Hant";
    return OK[s] ? s : null;
  }

  function queryLang() {
    try {
      return normalizeLang(new URL(global.location.href).searchParams.get("lang"));
    } catch (e) {
      return null;
    }
  }

  function getSiteLang() {
    var q = queryLang();
    if (q) {
      writeLs(LANG_KEY, q);
      return q;
    }
    return normalizeLang(readLs(LANG_KEY)) || "zh-Hant";
  }

  function setSiteLang(lang) {
    var v = normalizeLang(lang) || "zh-Hant";
    writeLs(LANG_KEY, v);
    try {
      document.documentElement.setAttribute("lang", v === "zh-Hant" ? "zh-Hant" : v);
    } catch (e) {}
    return v;
  }

  function tNav(key, lang) {
    var row = NAV_I18N[key] || {};
    return row[lang] || row["zh-Hant"] || key;
  }

  function detectPillar() {
    var path = (global.location.pathname || "").replace(/\\/g, "/").toLowerCase();
    if (/t4_t1_landing/.test(path)) return "t1";
    if (/t4_t2_landing/.test(path)) return "t2";
    if (/t4_t3_landing/.test(path)) return "t3";
    if (/t4_t4_landing/.test(path)) return "t4";
    return "hub";
  }

  function ensureScrollTop() {
    try {
      if (global.location && global.location.hash) return;
      if (global.history && "scrollRestoration" in global.history) {
        global.history.scrollRestoration = "manual";
      }
      global.scrollTo(0, 0);
    } catch (e) {}
  }

  function withLangParam(href, lang) {
    if (!href || href.charAt(0) === "#" || /^https?:\/\//i.test(href) || /^mailto:/i.test(href)) {
      return href;
    }
    var hash = "";
    var base = href;
    var hi = href.indexOf("#");
    if (hi >= 0) {
      hash = href.slice(hi);
      base = href.slice(0, hi);
    }
    if (/[?&]lang=/.test(base)) {
      base = base.replace(/([?&])lang=[^&]*/g, "$1").replace(/[?&]$/, "").replace(/\?&/, "?").replace(/&&+/g, "&");
    }
    var join = base.indexOf("?") >= 0 ? "&" : "?";
    return base + join + "lang=" + encodeURIComponent(lang) + hash;
  }

  function decorateLessonLinks(root, lang) {
    var scope = root || document;
    var links = scope.querySelectorAll('a[href*="interactive/t4/T4-"]');
    for (var i = 0; i < links.length; i++) {
      var a = links[i];
      var href = a.getAttribute("href") || "";
      if (!href || href.charAt(0) === "#") continue;
      a.setAttribute("href", withLangParam(href, lang));
    }
  }

  function applyPageI18n(pillar, lang) {
    var I = global.B100T4LandingI18n;
    if (I && typeof I.apply === "function") {
      try {
        I.apply(pillar, lang);
      } catch (e) {
        if (global.console && console.warn) console.warn("[B100 landing i18n]", e);
      }
    }
  }

  function mountSticky(opts) {
    opts = opts || {};
    var pillar = opts.pillar || detectPillar();
    var lang = setSiteLang(opts.lang || getSiteLang());
    var host = document.getElementById("b100T4LandingChrome");
    if (!host) {
      host = document.createElement("nav");
      host.id = "b100T4LandingChrome";
      host.className = "b100-t4-sticky";
      host.setAttribute("aria-label", "Four Treasures nav");
      var wrap = document.querySelector(".wrap") || document.body;
      if (wrap.firstChild) wrap.insertBefore(host, wrap.firstChild);
      else wrap.appendChild(host);
    }
    host.setAttribute("data-pillar", pillar);
    host.innerHTML =
      '<div class="b100-t4-sticky-pills" role="navigation"></div>' +
      '<div class="b100-t4-sticky-langs" role="group" aria-label="Language"></div>';

    var pills = host.querySelector(".b100-t4-sticky-pills");
    var langs = host.querySelector(".b100-t4-sticky-langs");
    ["hub", "t1", "t2", "t3", "t4"].forEach(function (key) {
      var a = document.createElement("a");
      a.href = HREFS[key] + "?lang=" + encodeURIComponent(lang);
      a.textContent = tNav(key, lang);
      a.setAttribute("data-nav", key);
      if (key === pillar) {
        a.className = "is-on";
        a.setAttribute("aria-current", "page");
      }
      pills.appendChild(a);
    });

    ["zh-Hant", "en", "vi", "id"].forEach(function (code) {
      var b = document.createElement("button");
      b.type = "button";
      b.setAttribute("data-lang", code);
      b.textContent = NATIVE[code];
      if (code === lang) b.className = "is-on";
      b.addEventListener("click", function () {
        var next = setSiteLang(code);
        mountSticky({ pillar: pillar, lang: next });
        decorateLessonLinks(document, next);
        applyPageI18n(pillar, next);
        try {
          var u = new URL(global.location.href);
          u.searchParams.set("lang", next);
          global.history.replaceState({}, "", u.href);
        } catch (e) {}
      });
      langs.appendChild(b);
    });

    decorateLessonLinks(document, lang);
    applyPageI18n(pillar, lang);
    return host;
  }

  function panoramaSvg() {
    // Wordless route map: bridge → house → path → rack (pillar colors)
    return (
      '<svg viewBox="0 0 720 200" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Four Treasures route">' +
      '<defs><linearGradient id="gRoad" x1="0" y1="0" x2="1" y2="0">' +
      '<stop offset="0%" stop-color="#93c5fd"/><stop offset="33%" stop-color="#6ee7b7"/>' +
      '<stop offset="66%" stop-color="#fdba74"/><stop offset="100%" stop-color="#fb923c"/></linearGradient></defs>' +
      '<rect x="16" y="88" width="688" height="16" rx="8" fill="url(#gRoad)"/>' +
      // T1 bridge
      '<g transform="translate(70,40)">' +
      '<rect x="0" y="70" width="110" height="14" rx="4" fill="#1d4ed8"/>' +
      '<rect x="8" y="40" width="10" height="30" fill="#60a5fa"/><rect x="92" y="40" width="10" height="30" fill="#60a5fa"/>' +
      '<circle cx="55" cy="36" r="18" fill="#dbeafe" stroke="#1d4ed8" stroke-width="4"/>' +
      '<path d="M40 80 Q55 50 70 80" fill="none" stroke="#f59e0b" stroke-width="5" stroke-linecap="round"/>' +
      "</g>" +
      // T2 house
      '<g transform="translate(230,36)">' +
      '<path d="M20 70 L55 28 L90 70 Z" fill="#0f766e"/>' +
      '<rect x="28" y="70" width="54" height="42" fill="#ecfdf5" stroke="#0f766e" stroke-width="4"/>' +
      '<rect x="48" y="86" width="14" height="26" fill="#0f766e"/>' +
      "</g>" +
      // T3 path / steps
      '<g transform="translate(400,40)">' +
      '<rect x="18" y="92" width="70" height="10" rx="3" fill="#c2410c"/>' +
      '<rect x="28" y="74" width="70" height="10" rx="3" fill="#ea580c"/>' +
      '<rect x="38" y="56" width="70" height="10" rx="3" fill="#fdba74"/>' +
      '<circle cx="55" cy="40" r="14" fill="#fff7ed" stroke="#c2410c" stroke-width="4"/>' +
      "</g>" +
      // T4 armor rack
      '<g transform="translate(560,34)">' +
      '<rect x="48" y="20" width="10" height="100" fill="#64748b"/>' +
      '<rect x="20" y="28" width="66" height="10" rx="3" fill="#ea580c"/>' +
      '<rect x="28" y="48" width="50" height="36" rx="6" fill="#ffedd5" stroke="#ea580c" stroke-width="3"/>' +
      '<circle cx="53" cy="18" r="12" fill="#e0f2fe" stroke="#0284c7" stroke-width="3"/>' +
      "</g>" +
      // dots on road
      '<circle cx="125" cy="96" r="7" fill="#1d4ed8"/><circle cx="285" cy="96" r="7" fill="#0f766e"/>' +
      '<circle cx="455" cy="96" r="7" fill="#c2410c"/><circle cx="605" cy="96" r="7" fill="#ea580c"/>' +
      "</svg>"
    );
  }

  function mountPanorama(slotSelector) {
    var slot =
      (slotSelector && document.querySelector(slotSelector)) ||
      document.querySelector(".t4-overview-slot") ||
      document.getElementById("t4OverviewSlot");
    if (!slot) return null;
    slot.classList.add("b100-t4-panorama");
    slot.innerHTML =
      panoramaSvg() +
      '<p class="cap" data-i18n-cap="1">過福音橋 → 禱告屋 → 認信路 → 穿戴架</p>';
    return slot;
  }

  function boot(opts) {
    opts = opts || {};
    var pillar = opts.pillar || detectPillar();
    ensureScrollTop();
    if (opts.panorama !== false && pillar === "hub") {
      mountPanorama(opts.panoramaSlot);
    }
    mountSticky({ pillar: pillar, lang: opts.lang || getSiteLang() });
  }

  global.B100T4LandingChrome = {
    LANG_KEY: LANG_KEY,
    getSiteLang: getSiteLang,
    setSiteLang: setSiteLang,
    mountSticky: mountSticky,
    mountPanorama: mountPanorama,
    ensureScrollTop: ensureScrollTop,
    boot: boot
  };

  function autoBoot() {
    var body = document.body;
    var pillar = (body && body.getAttribute("data-t4-landing")) || detectPillar();
    boot({ pillar: pillar });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", autoBoot);
  } else {
    autoBoot();
  }
  global.addEventListener("pageshow", function () {
    ensureScrollTop();
  });
})(typeof window !== "undefined" ? window : globalThis);

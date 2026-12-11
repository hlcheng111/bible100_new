/* Bible100 Four Pillars — V2.2 Shared Shell JS (offline file://, zero fetch)
 * window.B100V2Shell: site-wide lang/bridge SSOT, chrome mount, scroll-to-top,
 * hero resolver, thin-shell helpers. Lesson content stays in packs.
 */
(function (global) {
  "use strict";

  var LANG_KEY = "b100_site_lang";
  var BRIDGE_KEY = "b100_site_bridge";
  var LEGACY_LANG_KEYS = ["b100_l1_lang", "b100_l2_lang", "b100_l3_lang", "b100_l4_lang", "b100_l5_lang", "b100_l6_lang"];
  var LEGACY_BRIDGE_KEYS = ["b100_l1_bridge", "b100_l2_bridge", "b100_l3_bridge", "b100_l4_bridge", "b100_l5_bridge", "b100_l6_bridge"];
  var OK_LANGS = { "zh-Hant": 1, en: 1, vi: 1, id: 1 };
  var OK_BRIDGE = { off: 1, "zh-Hant": 1, en: 1, vi: 1, id: 1 };

  function tObj(obj, lang) {
    if (obj == null) return "";
    if (typeof obj === "string") return obj;
    var lg = lang || "zh-Hant";
    return obj[lg] || obj["zh-Hant"] || obj.en || obj.vi || obj.id || "";
  }

  function escapeHtml(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function withBridge(obj, lang, bridge) {
    var main = tObj(obj, lang);
    if (!bridge || bridge === "off" || bridge === lang) return escapeHtml(main);
    var sub = tObj(obj, bridge);
    if (!sub || sub === main) return escapeHtml(main);
    return escapeHtml(main) + '<span class="bridge-sub">' + escapeHtml(sub) + "</span>";
  }

  function readLs(key) {
    try {
      return localStorage.getItem(key);
    } catch (e) {
      return null;
    }
  }

  function writeLs(key, val) {
    try {
      localStorage.setItem(key, val);
    } catch (e) {}
  }

  function migrateFirst(keys) {
    for (var i = 0; i < keys.length; i++) {
      var v = readLs(keys[i]);
      if (v) return v;
    }
    return null;
  }

  function normalizeLang(v) {
    if (!v) return null;
    var s = String(v);
    if (s === "zh" || s === "zh-TW" || s === "zh-CN") s = "zh-Hant";
    return OK_LANGS[s] ? s : null;
  }

  function normalizeBridge(v) {
    if (v == null || v === "") return null;
    var s = String(v);
    if (s === "zh") s = "zh-Hant";
    return OK_BRIDGE[s] ? s : null;
  }

  function queryParam(name) {
    try {
      var u = new URL(global.location.href);
      return u.searchParams.get(name);
    } catch (e) {
      return null;
    }
  }

  function getSiteLang() {
    var fromQ = normalizeLang(queryParam("lang"));
    if (fromQ) {
      writeLs(LANG_KEY, fromQ);
      return fromQ;
    }
    var cur = normalizeLang(readLs(LANG_KEY));
    if (cur) return cur;
    var legacy = normalizeLang(migrateFirst(LEGACY_LANG_KEYS));
    if (legacy) {
      writeLs(LANG_KEY, legacy);
      return legacy;
    }
    return "zh-Hant";
  }

  function setSiteLang(lang) {
    var v = normalizeLang(lang) || "zh-Hant";
    writeLs(LANG_KEY, v);
    return v;
  }

  function getSiteBridge() {
    var fromQ = normalizeBridge(queryParam("bridge"));
    if (fromQ) {
      writeLs(BRIDGE_KEY, fromQ);
      return fromQ;
    }
    var cur = normalizeBridge(readLs(BRIDGE_KEY));
    if (cur) return cur;
    var legacy = normalizeBridge(migrateFirst(LEGACY_BRIDGE_KEYS));
    if (legacy) {
      writeLs(BRIDGE_KEY, legacy);
      return legacy;
    }
    return "off";
  }

  function setSiteBridge(bridge) {
    var v = normalizeBridge(bridge) || "off";
    writeLs(BRIDGE_KEY, v);
    return v;
  }

  function getPack(lessonId) {
    var packs = global.B100_T4_STUDY_PACKS || {};
    return packs[lessonId] || global.B100_STUDY_PACK || null;
  }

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
    var tab = String(activeTab || "standard");
    if (document.body) document.body.setAttribute("data-active-tab", tab);
    var tabs = document.querySelectorAll(".tab-btn[data-tab]");
    for (var i = 0; i < tabs.length; i++) {
      var id = tabs[i].getAttribute("data-tab");
      tabs[i].classList.toggle("active", id === tab);
      var panel = document.getElementById("panel-" + id) || document.querySelector('[data-panel="' + id + '"]');
      if (panel) panel.classList.toggle("active", id === tab);
    }
    updateTabStrip(tab);
  }

  var TAB_STRIP_LABELS = {
    child: {
      "zh-Hant": "🧒 兒童版",
      en: "🧒 Child",
      vi: "🧒 Thiếu nhi",
      id: "🧒 Anak"
    },
    advance: {
      "zh-Hant": "🔎 進深版",
      en: "🔎 Advance",
      vi: "🔎 Chuyên sâu",
      id: "🔎 Lanjutan"
    },
    appendix: {
      "zh-Hant": "📋 教師附錄",
      en: "📋 Teacher",
      vi: "📋 Giáo viên",
      id: "📋 Guru"
    },
    fourlang: {
      "zh-Hant": "🌐 四語對照",
      en: "🌐 4-Lang",
      vi: "🌐 4 Ngôn ngữ",
      id: "🌐 4 Bahasa"
    }
  };

  function updateTabStrip(activeTab) {
    var strip = document.getElementById("b100TabStrip");
    if (!strip) {
      strip = document.createElement("div");
      strip.id = "b100TabStrip";
      strip.className = "b100-v22-tab-strip container";
      var main = document.querySelector("main");
      if (main && main.parentNode) main.parentNode.insertBefore(strip, main);
      else if (document.body) document.body.insertBefore(strip, document.body.firstChild);
    }
    var lang = getSiteLang();
    var titleEl = document.getElementById("heroTitle");
    var lessonTitle = titleEl ? String(titleEl.textContent || "").trim() : "";
    var labels = TAB_STRIP_LABELS[activeTab] || null;
    var tabLabel = labels ? tObj(labels, lang) : "";
    if (activeTab === "standard") {
      strip.textContent = "";
      return;
    }
    strip.textContent = (lessonTitle ? lessonTitle + " · " : "") + tabLabel;
  }

  function bindChromeDropdowns() {
    if (document.documentElement._b100ChromeDdBound) return;
    document.documentElement._b100ChromeDdBound = true;
    document.addEventListener("click", function (e) {
      var t = e.target;
      var openList = document.querySelectorAll(
        ".b100-v21-lesson-dd[open], .b100-v21-more[open]"
      );
      for (var i = 0; i < openList.length; i++) {
        if (!openList[i].contains(t)) openList[i].removeAttribute("open");
      }
    });
    document.addEventListener("keydown", function (e) {
      if (e.key !== "Escape") return;
      document.querySelectorAll(".b100-v21-lesson-dd[open], .b100-v21-more[open]").forEach(function (d) {
        d.removeAttribute("open");
      });
    });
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

  var _readingCache = {};

  function readingCacheKey(lessonId) {
    return String(lessonId || "default");
  }

  function ensureReadingCache(lessonId) {
    var key = readingCacheKey(lessonId);
    if (_readingCache[key]) return _readingCache[key];
    var sec = document.getElementById("sec-reading");
    if (!sec) return null;
    var summary = sec.querySelector(":scope > summary");
    var body = sec.querySelector(".b100r-body");
    _readingCache[key] = {
      summaryHtml: summary ? summary.innerHTML : "",
      bodyHtml: body ? body.innerHTML : "",
      wasOpen: !!sec.open
    };
    return _readingCache[key];
  }

  function buildForeignReadingHtml(packLang, zhBodyHtml, lang) {
    var note =
      lang === "en"
        ? "AI translation draft · Scripture locked to KJV. Pending human review."
        : lang === "vi"
          ? "Bản dịch AI tạm · Kinh Thánh khóa VI 1934. Chờ người duyệt."
          : "Draf AI · Ayat dikunci ke AYT. Menunggu tinjauan manusia.";
    var refTitle =
      lang === "en"
        ? "Chinese source reading (expand for bilingual teachers)"
        : lang === "vi"
          ? "Bản gốc tiếng Trung (mở để tham khảo song ngữ)"
          : "Bacaan sumber Tionghoa (buka untuk referensi dwibahasa)";
    return (
      '<p class="b100r-ai-note">' +
      escapeHtml(note) +
      "</p>" +
      (packLang.html || "") +
      '<details class="b100r-zh-ref" data-lang-exempt="1"><summary>' +
      escapeHtml(refTitle) +
      "</summary><div class=\"b100r-zh-ref-body\">" +
      (zhBodyHtml || "") +
      "</div></details>"
    );
  }

  /**
   * Swap #sec-reading into EN/VI/ID full lesson HTML from B100_READING_I18N[lessonId],
   * without mutating the static B100-READING source permanently (memory cache restore).
   */
  function syncReadingI18n(lessonId, lang) {
    var sec = document.getElementById("sec-reading");
    if (!sec) return false;
    var cache = ensureReadingCache(lessonId);
    if (!cache) return false;
    var summary = sec.querySelector(":scope > summary");
    var body = sec.querySelector(".b100r-body");
    if (!summary || !body) return false;

    var hint = document.getElementById("stdMotherHint");
    var bag = global.B100_READING_I18N && global.B100_READING_I18N[lessonId];
    var lg = lang || "zh-Hant";

    if (lg === "zh-Hant") {
      summary.innerHTML = cache.summaryHtml;
      body.innerHTML = cache.bodyHtml;
      sec.open = true;
      sec.removeAttribute("data-reading-lang");
      sec.removeAttribute("data-has-reading-i18n");
      if (hint) hint.hidden = true;
      document.querySelectorAll("details.zh-mother-details > summary[data-sum-reading-i18n]").forEach(function (s) {
        if (s.getAttribute("data-sum-zh-orig")) s.innerHTML = s.getAttribute("data-sum-zh-orig");
      });
      return !!bag;
    }

    if (!bag || !bag[lg]) {
      // No pack yet: restore Chinese source and collapse (legacy foreign behavior)
      summary.innerHTML = cache.summaryHtml;
      body.innerHTML = cache.bodyHtml;
      sec.open = false;
      sec.removeAttribute("data-reading-lang");
      sec.removeAttribute("data-has-reading-i18n");
      if (hint) hint.hidden = false;
      return false;
    }

    var packLang = bag[lg];
    sec.setAttribute("data-reading-lang", lg);
    sec.setAttribute("data-has-reading-i18n", "1");
    sec.open = true;
    if (hint) hint.hidden = true;

    var meta = packLang.meta || "";
    var sumTitle = packLang.summary || "Full lesson text";
    summary.innerHTML =
      "<span>" +
      escapeHtml(sumTitle) +
      '</span><span class="b100r-meta">' +
      escapeHtml(meta) +
      "</span>";
    body.innerHTML = buildForeignReadingHtml(packLang, cache.bodyHtml, lg);

    // Friendlier labels on other Chinese mother drawers (keep collapsed)
    document.querySelectorAll("details.zh-mother-details:not(#sec-reading)").forEach(function (d) {
      d.open = false;
      var s = d.querySelector(":scope > summary");
      if (!s) return;
      if (!s.getAttribute("data-sum-zh-orig")) s.setAttribute("data-sum-zh-orig", s.innerHTML);
      s.setAttribute("data-sum-reading-i18n", "1");
      var label =
        lg === "en"
          ? "Chinese teacher supplement (expand if needed)"
          : lg === "vi"
            ? "Bản gốc bổ sung cho giáo viên (mở nếu cần)"
            : "Suplemen guru berbahasa Tionghoa (buka bila perlu)";
      s.textContent = label;
    });
    return true;
  }

  function ensureScrollTopOnEntry() {
    try {
      if (global.location && global.location.hash) return;
      if (global.history && "scrollRestoration" in global.history) {
        global.history.scrollRestoration = "manual";
      }
      global.scrollTo(0, 0);
    } catch (e) {}
  }

  function navT(obj, lang) {
    var CN = global.B100CourseNav;
    if (CN && CN.tObj) return CN.tObj(obj, lang);
    return tObj(obj, lang);
  }

  /** Fill lesson picker, more panel, prev/next, footer for current lesson. */
  function mountCourseChrome(opts) {
    opts = opts || {};
    var pillarId = opts.pillar || "t1";
    var lessonId = opts.lessonId || "";
    var lang = opts.lang || getSiteLang();
    var CN = global.B100CourseNav;
    if (!CN) return;

    var nb = CN.neighbors(pillarId, lessonId);
    var pillar = nb.pillar;
    var cur = nb.current;
    var ui = CN.CHROME_UI;

    var back = document.getElementById("btnBackPillar");
    if (back) {
      back.setAttribute("href", pillar.homeHref);
      back.textContent = navT(pillar.homeLabel, lang);
    }

    var prog = document.getElementById("lessonProgress");
    if (prog && cur) {
      var tpl = navT(pillar.progressOf, lang);
      prog.textContent = String(tpl).replace("{n}", String(cur.n));
    }

    var panel = document.getElementById("lessonPickerPanel");
    if (panel && pillar.lessons) {
      panel.setAttribute("data-lang-exempt", "1");
      panel.innerHTML = pillar.lessons
        .map(function (L) {
          var active = L.id === lessonId ? ' aria-current="page" class="is-current"' : "";
          return (
            '<a href="' +
            escapeHtml(L.href) +
            '"' +
            active +
            ">" +
            escapeHtml(navT(L.title, lang)) +
            "</a>"
          );
        })
        .join("");
    }

    var prev = document.getElementById("btnPrev");
    if (prev) {
      if (nb.prev) {
        prev.setAttribute("href", nb.prev.href);
        prev.removeAttribute("hidden");
        prev.style.display = "";
      } else {
        prev.setAttribute("hidden", "hidden");
        prev.style.display = "none";
      }
      prev.textContent = navT(ui.prev, lang);
    }

    var next = document.getElementById("btnNext");
    if (next) {
      if (nb.next) {
        next.setAttribute("href", nb.next.href);
        next.removeAttribute("hidden");
        next.style.display = "";
      } else {
        next.setAttribute("hidden", "hidden");
        next.style.display = "none";
      }
      next.textContent = navT(ui.next, lang);
    }

    var moreSum = document.getElementById("btnMore");
    if (moreSum) moreSum.textContent = navT(ui.more, lang);

    var morePanel = document.getElementById("morePanel");
    if (morePanel) {
      morePanel.setAttribute("data-lang-exempt", "1");
      var links = (pillar.more || []).slice();
      var chHref = pillar.chapterHrefByLesson && pillar.chapterHrefByLesson[lessonId];
      if (chHref) {
        links = links.concat([{ href: chHref, title: pillar.chapterLabel }]);
      }
      morePanel.innerHTML = links
        .map(function (L) {
          return '<a href="' + escapeHtml(L.href) + '">' + escapeHtml(navT(L.title, lang)) + "</a>";
        })
        .join("");
    }

    var footer = document.getElementById("b100LessonFooter");
    if (!footer) {
      footer = document.createElement("nav");
      footer.id = "b100LessonFooter";
      footer.className = "b100-v22-footer";
      footer.setAttribute("aria-label", "Lesson footer nav");
      var main = document.querySelector("main") || document.body;
      main.appendChild(footer);
    }
    footer.innerHTML =
      '<a class="btn-sm" id="footerHome" href="' +
      escapeHtml(pillar.homeHref) +
      '">' +
      escapeHtml(navT(ui.footerHome, lang)) +
      "</a>" +
      (nb.prev
        ? '<a class="btn-sm" id="footerPrev" href="' +
          escapeHtml(nb.prev.href) +
          '">' +
          escapeHtml(navT(ui.prev, lang)) +
          "</a>"
        : "") +
      (nb.next
        ? '<a class="btn-sm" id="footerNext" href="' +
          escapeHtml(nb.next.href) +
          '">' +
          escapeHtml(navT(ui.next, lang)) +
          "</a>"
        : "") +
      '<button type="button" class="btn-sm" id="footerTop">' +
      escapeHtml(navT(ui.footerTop, lang)) +
      "</button>";
    var topBtn = document.getElementById("footerTop");
    if (topBtn && !topBtn._bound) {
      topBtn._bound = true;
      topBtn.addEventListener("click", function () {
        try {
          global.scrollTo({ top: 0, behavior: "smooth" });
        } catch (e) {
          global.scrollTo(0, 0);
        }
      });
    }

    var bridgeLbl = document.getElementById("lblBridge");
    if (bridgeLbl) bridgeLbl.textContent = navT(ui.bridge, lang);

    bindChromeDropdowns();
    var active =
      (document.body && document.body.getAttribute("data-active-tab")) || "standard";
    updateTabStrip(active);
  }

  global.B100V2Shell = {
    version: "2.2.0",
    LANG_KEY: LANG_KEY,
    BRIDGE_KEY: BRIDGE_KEY,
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
    syncReadingI18n: syncReadingI18n,
    boot: bootThin,
    getSiteLang: getSiteLang,
    setSiteLang: setSiteLang,
    getSiteBridge: getSiteBridge,
    setSiteBridge: setSiteBridge,
    ensureScrollTopOnEntry: ensureScrollTopOnEntry,
    mountCourseChrome: mountCourseChrome,
    updateTabStrip: updateTabStrip,
    bindChromeDropdowns: bindChromeDropdowns
  };

  function bootV22() {
    ensureScrollTopOnEntry();
    bootThin();
    bindChromeDropdowns();
    if (document.body && !document.body.getAttribute("data-active-tab")) {
      document.body.setAttribute("data-active-tab", "standard");
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", bootV22);
  } else {
    bootV22();
  }
  global.addEventListener("pageshow", function () {
    ensureScrollTopOnEntry();
  });
})(typeof window !== "undefined" ? window : globalThis);

/**
 * journey_intro／landing：頂欄1＝五模組；頂欄2＝固定細 Tab 5+5
 * 點上行 → 相關子 Tab 高亮；點子 Tab → 捲到同頁該格（不藏圖）
 */
(function (global) {
  "use strict";

  /* 上行 5 → 對應子站 ids */
  var PARENTS = {
    find: ["find-scores", "find-hymnals"],
    learn: ["topics", "units12"],
    research: ["journey", "prisms"],
    workshop: ["workshop", "core26"],
    use: ["use", "advanced"]
  };

  /* 固定 5+5（永遠顯示） */
  var ROW1 = [
    { id: "find-scores", parent: "find", zh: "找歌與譜", en: "Scores" },
    { id: "units12", parent: "learn", zh: "12課主線", en: "Units" },
    { id: "journey", parent: "research", zh: "聖詩五旅", en: "Five" },
    { id: "workshop", parent: "workshop", zh: "八週帶班", en: "8 weeks" },
    { id: "use", parent: "use", zh: "唱與帶領", en: "Lead" }
  ];
  var ROW2 = [
    { id: "find-hymnals", parent: "find", zh: "對照詩集", en: "Hymnals" },
    { id: "topics", parent: "learn", zh: "學科全景", en: "Map" },
    { id: "prisms", parent: "research", zh: "十五看法", en: "Ways" },
    { id: "core26", parent: "research", zh: "分析範本", en: "26" },
    { id: "advanced", parent: "use", zh: "進階工具", en: "More" }
  ];

  var ALL = ROW1.concat(ROW2);

  function $(sel, root) {
    return (root || document).querySelector(sel);
  }

  function $all(sel, root) {
    return Array.prototype.slice.call((root || document).querySelectorAll(sel));
  }

    function paintRow(el, activeId, hotParents) {
    if (!el) return;
    /* HTML 已預置細 Tab：只改 class，不整排重畫（避免載入失敗變空白） */
    $all("a.ji-thin", el).forEach(function (a) {
      var id = a.getAttribute("data-ji-tab");
      var parent = a.getAttribute("data-ji-parent");
      a.classList.toggle("on", id === activeId);
      a.classList.toggle("hot", !!(hotParents && hotParents.indexOf(parent) >= 0));
    });
  }

  function scrollToId(id) {
    var el = document.getElementById(id);
    if (!el) return;
    el.scrollIntoView({ behavior: "smooth", block: "start" });
    try {
      history.replaceState(null, "", "#" + id);
    } catch (e) {}
  }

  function mount(root) {
    if (!root) return;
    var row1 = $("#jiTabRow1", root);
    var row2 = $("#jiTabRow2", root);
    var state = { parent: "learn", tab: "units12" };

    function hotList() {
      return state.parent ? [state.parent] : [];
    }

    function paint() {
      paintRow(row1, state.tab, hotList());
      paintRow(row2, state.tab, hotList());
      $all(".ji-sec").forEach(function (sec) {
        sec.classList.toggle("ji-focus", sec.id === state.tab);
      });
      $all("[data-ji-parent-btn]").forEach(function (b) {
        b.classList.toggle("on", b.getAttribute("data-ji-parent-btn") === state.parent);
      });
      $all(".ph-bar a[data-zone], .ph-hub-doors a[data-zone]").forEach(function (a) {
        var z = a.getAttribute("data-zone");
        a.classList.toggle("on", z === state.parent || (state.parent === "learn" && z === "yishiduoxue"));
      });
    }

    function tellSide() {
      var z = state.parent === "learn" ? (state.tab === "topics" ? "learn" : "yishiduoxue") : state.parent;
      try {
        if (window.parent && window.parent !== window) window.parent.postMessage({ type: "ph-zone", zone: z, source: "ji-tabs" }, "*");
      } catch (e) {}
    }

    function setParent(p, opts) {
      opts = opts || {};
      state.parent = p || state.parent;
      var kids = PARENTS[state.parent] || [];
      if (kids.length && (state.parent === "learn" || kids.indexOf(state.tab) < 0)) state.tab = kids[0];
      paint();
      tellSide();
      if (opts.scroll) scrollToId(state.tab);
    }

    function setTab(id, opts) {
      opts = opts || {};
      var hit = null;
      for (var i = 0; i < ALL.length; i++) {
        if (ALL[i].id === id) hit = ALL[i];
      }
      if (hit) {
        state.tab = hit.id;
        state.parent = hit.parent;
      } else {
        state.tab = id;
      }
      paint();
      tellSide();
      if (opts.scroll !== false) scrollToId(state.tab);
    }

    function readHash() {
      var h = (location.hash || "").replace(/^#/, "");
      if (!h) return;
      if (PARENTS[h]) {
        state.parent = h;
        state.tab = (PARENTS[h] || [])[0] || state.tab;
        return;
      }
      if (h.indexOf("learn-") === 0) {
        state.parent = "learn";
        state.tab = "topics";
        return;
      }
      setTab(h, { scroll: false });
    }

    root.addEventListener("click", function (e) {
      var tab = e.target.closest("[data-ji-tab]");
      if (tab && root.contains(tab)) {
        e.preventDefault();
        setTab(tab.getAttribute("data-ji-tab"), { scroll: true });
      }
    });

    /* 羅盤／出口上的父級按鈕（可不在 dock 內） */
    document.addEventListener("click", function (e) {
      var pbtn = e.target.closest("[data-ji-parent-btn]");
      if (!pbtn) return;
      if (!$("#jiSubDock")) return;
      e.preventDefault();
      setParent(pbtn.getAttribute("data-ji-parent-btn"), { scroll: true });
    });

    /* 頂欄1：點五模 → 高亮對應子 Tab＋捲到該格（同頁不飛走） */
    document.addEventListener(
      "click",
      function (e) {
        var a = e.target.closest(".ph-bar a[data-zone]");
        if (!a) return;
        if (a.classList.contains("ph-brand")) return;
        var z = a.getAttribute("data-zone");
        if (z === "yishiduoxue") z = "learn";
        if (!PARENTS[z]) return;
        if (!$("#jiSubDock")) return;
        e.preventDefault();
        e.stopPropagation();
        setParent(z, { scroll: true });
      },
      true
    );

    readHash();
    paint();
    if (location.hash) {
      setTimeout(function () {
        scrollToId(state.tab);
      }, 40);
    }

    global.JiModuleNav = {
      goParent: function (p) {
        setParent(p, { scroll: true });
      },
      goTab: function (id) {
        setTab(id, { scroll: true });
      },
      parents: PARENTS,
      rows: [ROW1, ROW2]
    };
  }

  function boot() {
    mount(document.getElementById("jiSubDock"));
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})(window);

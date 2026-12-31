/**
 * L2b：樂以載道 Hymnology · 互動五站軌道（圓盤＋分站卡片抽屜）
 * 點站 → 展開該模組分站；同步左欄 ph-zone；111+ 科不攤第一層
 */
(function (global) {
  "use strict";

  var MODS = [
    {
      id: "find",
      zh: "找聖詩",
      en: "Find",
      blurb: "找曲譜、查對照與舊目錄",
      sidebar: "find",
      color: "#2a6f97",
      angle: -90,
      branches: [
        { label: "本站曲譜", href: "../hymn_catalog_sort.html", tip: "Scores" },
        { label: "對照詩集", href: "explore/index.html", tip: "Hymnals" },
        { label: "舊目錄", href: "../hymn/default.htm", tip: "Archive" }
      ]
    },
    {
      id: "learn",
      zh: "學聖詩",
      en: "Learn",
      blurb: "先走 12 Unit 主線，再看七門延伸",
      sidebar: "yishiduoxue",
      color: "#2f7d4f",
      angle: -18,
      branches: [
        {
          group: "主線 · 完整課",
          items: [
            { label: "12單元總目錄 · 從這裡讀課", href: "units/index.html", primary: true },
            { label: "01 起點課室", href: "units/unit01.html", primary: true },
            { label: "實驗板 TH 總表", href: "labs/hymnology/index.html" }
          ]
        },
        {
          group: "延伸 · 七門（科目庫）· 111+ 科先免出",
          items: [
            { label: "導論", href: "landing.html#learn-intro" },
            { label: "音樂", href: "landing.html#learn-A" },
            { label: "文字", href: "landing.html#learn-B" },
            { label: "信仰", href: "landing.html#learn-C" },
            { label: "教會", href: "landing.html#learn-D" },
            { label: "人生", href: "landing.html#learn-E" },
            { label: "綜合", href: "landing.html#learn-F" }
          ]
        }
      ]
    },
    {
      id: "research",
      zh: "研究聖詩",
      en: "Research",
      blurb: "讀已成課、查提問稿與探險路",
      sidebar: "research",
      color: "#6d28d9",
      angle: 54,
      branches: [
        { label: "奇異恩典（有課）", href: "lessons/lesson_amazing_grace.html" },
        { label: "普天之下萬民萬族（有課）", href: "lessons/lesson_01_all_people.html" },
        { label: "更多課／提問稿", href: "landing.html#research" },
        { label: "探險路（五旅體驗）", href: "journey_intro.html" }
      ]
    },
    {
      id: "workshop",
      zh: "聖詩工作坊",
      en: "Workshop",
      blurb: "八週帶班與各週教案",
      sidebar: "workshop",
      color: "#d4af37",
      angle: 126,
      branches: [
        { label: "八週清單", href: "Applied-Hymnology/index.html" },
        { label: "第1週 · 奇妙恩典", href: "Applied-Hymnology/week1.html" },
        { label: "第8週 · 綜合敬拜", href: "Applied-Hymnology/week8.html" }
      ]
    },
    {
      id: "use",
      zh: "使用聖詩",
      en: "Use",
      blurb: "唱／懂／活／服四分站與帶領樣本",
      sidebar: "use",
      color: "#b85c38",
      angle: 198,
      branches: [
        { label: "💛 樣本劇本 · 奇異恩典", href: "use_leading_amazing_grace.html" },
        { label: "使用地圖 · Use map", href: "landing.html#use" },
        { label: "🎤 唱 · Sing", href: "landing.html#use" },
        { label: "📖 懂 · Understand", href: "landing.html#use" },
        { label: "💛 活 · Live", href: "use_leading_amazing_grace.html#live" },
        { label: "🤝 服 · Serve", href: "landing.html#use" }
      ]
    }
  ];

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/"/g, "&quot;");
  }

  function tellSidebar(zone, source) {
    try {
      window.parent.postMessage(
        { type: "ph-zone", zone: zone || "_none", source: source || "l2b-track" },
        "*"
      );
    } catch (e) {}
  }

  function branchCards(mod) {
    var parts = ['<div class="l2b-drawer-cards">'];
    (mod.branches || []).forEach(function (b) {
      if (b.group) {
        parts.push('<p class="l2b-group">' + esc(b.group) + "</p>");
        parts.push('<div class="l2b-card-row">');
        (b.items || []).forEach(function (it) {
          parts.push(
            '<a data-b100-nav="content" class="l2b-card' +
              (it.primary ? " l2b-primary" : "") +
              '" href="' +
              esc(it.href) +
              '"><strong>' +
              esc(it.label) +
              "</strong></a>"
          );
        });
        parts.push("</div>");
      } else {
        parts.push(
          '<a data-b100-nav="content" class="l2b-card" href="' +
            esc(b.href) +
            '"><strong>' +
            esc(b.label) +
            "</strong>" +
            (b.tip ? '<span class="l2b-card-tip">' + esc(b.tip) + "</span>" : "") +
            "</a>"
        );
      }
    });
    parts.push("</div>");
    return parts.join("");
  }

  function renderTrack(host) {
    if (!host) return;

    var nodes = MODS.map(function (m) {
      var rad = (m.angle * Math.PI) / 180;
      var x = 50 + Math.cos(rad) * 38;
      var y = 50 + Math.sin(rad) * 38;
      return (
        '<button type="button" class="l2b-node" data-l2b-mod="' +
        esc(m.id) +
        '" data-sidebar-zone="' +
        esc(m.sidebar) +
        '" style="left:' +
        x.toFixed(2) +
        "%;top:" +
        y.toFixed(2) +
        "%;--node:" +
        esc(m.color) +
        '" aria-expanded="false" aria-controls="l2bDrawer">' +
        '<i class="l2b-dot" aria-hidden="true"></i>' +
        "<strong>" +
        esc(m.zh) +
        "</strong>" +
        '<span class="en">' +
        esc(m.en) +
        "</span>" +
        "</button>"
      );
    }).join("");

    host.innerHTML =
      '<section class="l2b-orbit" id="l2bTrack" aria-label="樂以載道 Hymnology 五模組軌道">' +
      '<header class="l2b-head">' +
      '<p class="l2b-badge">總圖 · L2b · 互動軌道</p>' +
      "<h2>樂以載道 <span class='l2b-en'>Hymnology</span></h2>" +
      "<p class='l2b-lead'>點圓盤一站 → 下方展開分站卡片。預設全收合；111+ 科先免出。</p>" +
      "</header>" +
      '<div class="l2b-wheel" role="list">' +
      '<svg class="l2b-rings" viewBox="0 0 100 100" aria-hidden="true">' +
      '<circle cx="50" cy="50" r="42" fill="none" stroke="#e7dcc8" stroke-width="0.6"/>' +
      '<circle cx="50" cy="50" r="30" fill="none" stroke="#d4af37" stroke-width="0.5" stroke-dasharray="2 1.5"/>' +
      '<path d="M50 12 L55 22 L45 22 Z" fill="#d4af37" opacity=".35"/>' +
      "</svg>" +
      '<div class="l2b-hub" aria-hidden="true"><strong>Hymnology</strong><span>點一站開分站</span></div>' +
      nodes +
      "</div>" +
      '<div class="l2b-drawer" id="l2bDrawer" hidden>' +
      '<div class="l2b-drawer-head"><p class="l2b-drawer-title" id="l2bDrawerTitle"></p>' +
      '<button type="button" class="l2b-drawer-close" id="l2bDrawerClose" aria-label="收合分站">收合</button></div>' +
      '<p class="l2b-drawer-blurb" id="l2bDrawerBlurb"></p>' +
      '<div id="l2bDrawerBody"></div></div>' +
      '<p class="l2b-hint" id="l2bHint">尚未選站 · 點上方圓盤任一站</p>' +
      "</section>";

    var root = host.querySelector(".l2b-orbit");
    var drawer = host.querySelector("#l2bDrawer");
    var titleEl = host.querySelector("#l2bDrawerTitle");
    var blurbEl = host.querySelector("#l2bDrawerBlurb");
    var bodyEl = host.querySelector("#l2bDrawerBody");
    var hint = host.querySelector("#l2bHint");
    var activeId = "";

    function collapseAll() {
      activeId = "";
      root.querySelectorAll(".l2b-node").forEach(function (el) {
        el.classList.remove("on");
        el.setAttribute("aria-expanded", "false");
      });
      if (drawer) drawer.hidden = true;
      if (hint) hint.hidden = false;
    }

    function expand(id, opts) {
      opts = opts || {};
      var mod = null;
      for (var i = 0; i < MODS.length; i++) {
        if (MODS[i].id === id) {
          mod = MODS[i];
          break;
        }
      }
      if (!mod) return;
      if (activeId === id && !opts.force) {
        collapseAll();
        tellSidebar("_none", "l2b-track");
        return;
      }
      activeId = id;
      root.querySelectorAll(".l2b-node").forEach(function (el) {
        var on = el.getAttribute("data-l2b-mod") === id;
        el.classList.toggle("on", on);
        el.setAttribute("aria-expanded", on ? "true" : "false");
      });
      if (titleEl) {
        titleEl.innerHTML =
          esc(mod.zh) + " <span class='l2b-en'>· " + esc(mod.en) + "</span>";
      }
      if (blurbEl) blurbEl.textContent = mod.blurb;
      if (bodyEl) bodyEl.innerHTML = branchCards(mod);
      if (drawer) drawer.hidden = false;
      if (hint) hint.hidden = true;
      if (!opts.skipTell) tellSidebar(mod.sidebar || id, "l2b-track");
      try {
        if (location.hash !== "#" + id && location.hash.indexOf("#" + id + "-") !== 0 && id !== "workshop") {
          history.replaceState(null, "", "#" + id);
        }
      } catch (e) {}
    }

    root.addEventListener("click", function (e) {
      var close = e.target.closest("#l2bDrawerClose");
      if (close) {
        collapseAll();
        tellSidebar("_none", "l2b-track");
        return;
      }
      var btn = e.target.closest(".l2b-node");
      if (!btn || !root.contains(btn)) return;
      expand(btn.getAttribute("data-l2b-mod"));
    });

    global.PhZoneTrack = {
      expand: expand,
      collapseAll: collapseAll,
      mods: MODS
    };

    var h = (location.hash || "").replace(/^#/, "");
    var zq = "";
    try {
      zq = new URLSearchParams(location.search).get("zone") || "";
    } catch (e2) {}
    var boot = zq || h.split("-")[0];
    if (
      boot === "learn" ||
      boot === "find" ||
      boot === "research" ||
      boot === "use" ||
      boot === "workshop"
    ) {
      expand(boot, { force: true });
    } else {
      tellSidebar("_none", "l2b-boot");
    }
  }

  global.PhZoneTrackBoot = renderTrack;
})(window);

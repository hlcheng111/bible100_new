/**
 * B100 Sidebar Chrome · 全收起／本欄搜尋過濾（S1 皮）
 * 不改導覽樹，只操作 open／display。
 */
(function (global) {
  "use strict";

  function $(sel, root) {
    return (root || global.document).querySelector(sel);
  }
  function $all(sel, root) {
    return Array.prototype.slice.call((root || global.document).querySelectorAll(sel));
  }

  /** 關閉所有層2／層3 details（Kit cat + data-zone + 巢狀） */
  function collapseAllDetails(root) {
    root = root || global.document;
    $all("details", root).forEach(function (d) {
      try {
        d.open = false;
      } catch (e) {}
    });
  }

  /**
   * 教會：無 focus 時各區已是 rail；有 focus 時「全收起」＝回到無 focus 全圖。
   * 其他模組：只關 details。
   */
  function collapseAll(opts) {
    opts = opts || {};
    var root = opts.root || global.document;
    collapseAllDetails(root);
    if (opts.cmClearFocus) {
      var path = String(global.location.pathname || "");
      if (/sidebar_church_layout_v1/i.test(path) && /[?&]focus=/.test(global.location.search || "")) {
        global.location.href = path.split("?")[0].split("#")[0];
        return;
      }
    }
  }

  /** 依關鍵字隱藏／顯示區塊（data-sb-zone-host 或 details[data-zone]） */
  function filterBlocks(q, opts) {
    opts = opts || {};
    var root = opts.root || global.document;
    q = String(q || "")
      .trim()
      .toLowerCase();
    var hosts = $all("[data-sb-zone-host], details[data-zone], .sidebar-section[data-focus-zone]", root);
    if (!hosts.length) {
      hosts = $all("#tree details[data-zone]", root);
    }
    hosts.forEach(function (el) {
      if (!q) {
        el.classList.remove("sb-kit-filter-hide");
        el.hidden = false;
        return;
      }
      var hay = (el.textContent || "").toLowerCase();
      var hit = hay.indexOf(q) >= 0;
      el.classList.toggle("sb-kit-filter-hide", !hit);
      if (el.hasAttribute("hidden") && hit) el.hidden = false;
    });
  }

  function bind(opts) {
    opts = opts || {};
    var root = opts.root || global.document;
    var collapseBtn = opts.collapseBtn || $("#sbKitCollapseAll", root);
    var searchInput = opts.searchInput || $("#sbKitSearch", root);
    if (collapseBtn) {
      collapseBtn.addEventListener("click", function () {
        collapseAll({ root: root, cmClearFocus: !!opts.cmClearFocus });
      });
    }
    if (searchInput) {
      var run = function () {
        filterBlocks(searchInput.value, { root: root });
      };
      searchInput.addEventListener("input", run);
      searchInput.addEventListener("search", run);
    }
  }

  global.B100SidebarChrome = {
    collapseAll: collapseAll,
    filterBlocks: filterBlocks,
    bind: bind,
  };
})(typeof window !== "undefined" ? window : this);

/**
 * Site Editor · 搜尋取代（先預覽 → 勾選 → 才套用）
 */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) {
    module.exports = factory();
  } else {
    root.SiteEditorSearchReplace = factory();
  }
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  'use strict';

  function escapeRegExp(s) {
    return String(s).replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  }

  /**
   * @param {Array<{path:string, text:string}>} files
   * @param {string} find
   * @param {string} replace
   * @param {{caseSensitive?:boolean}} opts
   * @returns {Array<{id:string, path:string, index:number, before:string, after:string, selected:boolean}>}
   */
  function preview(files, find, replace, opts) {
    opts = opts || {};
    var out = [];
    if (!find) return out;
    var flags = opts.caseSensitive ? 'g' : 'gi';
    var re = new RegExp(escapeRegExp(find), flags);
    (files || []).forEach(function (f) {
      var text = f.text == null ? '' : String(f.text);
      var path = f.path || '(untitled)';
      var match;
      var localRe = new RegExp(re.source, re.flags);
      while ((match = localRe.exec(text)) !== null) {
        var start = Math.max(0, match.index - 40);
        var end = Math.min(text.length, match.index + match[0].length + 40);
        var snippet = text.slice(start, end);
        var afterSnippet = snippet.replace(
          new RegExp(escapeRegExp(match[0]), opts.caseSensitive ? '' : 'i'),
          replace
        );
        out.push({
          id: path + '::' + match.index,
          path: path,
          index: match.index,
          matchLen: match[0].length,
          before: snippet,
          after: afterSnippet,
          selected: false
        });
        if (match[0].length === 0) localRe.lastIndex += 1;
      }
    });
    return out;
  }

  /**
   * 只套用 selected===true 的項目（由後往前，避免位移）。
   * @returns {{path:string, text:string, applied:number}[]}
   */
  function applySelected(files, find, replace, previews, opts) {
    opts = opts || {};
    var byPath = {};
    (files || []).forEach(function (f) {
      byPath[f.path] = { path: f.path, text: String(f.text || ''), applied: 0 };
    });
    var selected = (previews || []).filter(function (p) {
      return p.selected;
    });
    selected.sort(function (a, b) {
      if (a.path === b.path) return b.index - a.index;
      return String(a.path).localeCompare(String(b.path));
    });
    selected.forEach(function (p) {
      var row = byPath[p.path];
      if (!row) return;
      var before = row.text.slice(p.index, p.index + p.matchLen);
      var ok = opts.caseSensitive
        ? before === find
        : before.toLowerCase() === String(find).toLowerCase();
      if (!ok) return;
      row.text = row.text.slice(0, p.index) + replace + row.text.slice(p.index + p.matchLen);
      row.applied += 1;
    });
    return Object.keys(byPath).map(function (k) {
      return byPath[k];
    });
  }

  return {
    escapeRegExp: escapeRegExp,
    preview: preview,
    applySelected: applySelected
  };
});

/**
 * Site Editor · iframe 殼內開啟時提示改新分頁
 */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) {
    module.exports = factory();
  } else {
    root.SiteEditorIframeGuard = factory();
  }
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  'use strict';

  function isInIframe(win) {
    win = win || (typeof window !== 'undefined' ? window : null);
    if (!win) return false;
    try {
      return win.self !== win.top;
    } catch (e) {
      return true;
    }
  }

  function messageZh() {
    return (
      'Site Editor 需要完整視窗權限（選資料夾／存檔）。' +
      '請改在新分頁開啟，勿留在 index.html 右欄 iframe。'
    );
  }

  /**
   * @returns {{inIframe:boolean, blocked:boolean, message:string}}
   */
  function evaluate(win) {
    var nested = isInIframe(win);
    return {
      inIframe: nested,
      blocked: nested,
      message: nested ? messageZh() : ''
    };
  }

  function openTopLevel(href, win) {
    win = win || (typeof window !== 'undefined' ? window : null);
    if (!win) return false;
    var url = href || win.location.href;
    try {
      win.top.open(url, '_blank', 'noopener');
      return true;
    } catch (e) {
      try {
        win.open(url, '_blank', 'noopener');
        return true;
      } catch (e2) {
        return false;
      }
    }
  }

  return {
    isInIframe: isInIframe,
    messageZh: messageZh,
    evaluate: evaluate,
    openTopLevel: openTopLevel
  };
});

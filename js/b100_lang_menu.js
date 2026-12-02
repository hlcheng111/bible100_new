/**
 * 總站頂欄「語言 ▾」三檔選單 · LANG-TIER-02
 * ① 介面認路（B100ChromeI18n）
 * ② 本頁草稿譯（右欄 URL + 快照 → help/translate.html）
 * ③ 去校對（教材人審工作台）
 */
(function (global) {
  'use strict';

  var LOCALE_SHORT = {
    'zh-Hant': '中',
    en: 'EN',
    vi: 'VI',
    id: 'ID'
  };

  var TL_GOOGLE = {
    en: 'en',
    vi: 'vi',
    id: 'id',
    'zh-Hant': 'zh-TW'
  };

  function $(id) {
    return global.document.getElementById(id);
  }

  function Draft() {
    return global.B100LangDraft || null;
  }

  function getUiLocale() {
    if (global.B100ChromeI18n && global.B100ChromeI18n.getLocale) {
      return global.B100ChromeI18n.getLocale();
    }
    try {
      return global.localStorage.getItem('b100_ui_locale') || 'zh-Hant';
    } catch (e) {
      return 'zh-Hant';
    }
  }

  function resolveContentUrl() {
    var url = '';
    var hash = '';
    try {
      var cf = global.document.getElementById('contentFrame');
      if (cf && cf.tagName && cf.tagName.toLowerCase() === 'iframe') {
        try {
          if (cf.contentWindow && cf.contentWindow.location) {
            var loc = cf.contentWindow.location;
            if (loc.href && loc.href !== 'about:blank') {
              url = loc.href;
              hash = loc.hash || '';
            }
          }
        } catch (eCross) {}
        if (!url && cf.src) url = cf.src;
      }
    } catch (e1) {}
    if (!url || url === 'about:blank') {
      url = global.location.href;
      hash = global.location.hash || '';
    }
    try {
      var abs = new URL(url, global.location.href);
      if (hash && !abs.hash) abs.hash = hash;
      url = abs.href;
    } catch (e2) {}
    var D = Draft();
    return D && D.cleanUrl ? D.cleanUrl(url) : url;
  }

  function resolveContentTitle() {
    try {
      var cf = global.document.getElementById('contentFrame');
      if (cf && cf.contentDocument && cf.contentDocument.title) {
        return String(cf.contentDocument.title || '').trim();
      }
    } catch (e) {}
    return '';
  }

  function captureSnapshot(tl) {
    var D = Draft();
    var cf = global.document.getElementById('contentFrame');
    var src = resolveContentUrl();
    var title = resolveContentTitle();
    var ext = { text: '', selector: '', hasMarker: false, warning: 'NO_CONTENT_MARKER' };
    if (D && cf) {
      ext = D.extractFromIframe(cf);
    }
    var snap = {
      src_url: src,
      page_title: title,
      target_lang: tl || 'en',
      original_text: ext.text || '',
      draft_text: '',
      selector: ext.selector || '',
      has_marker: !!ext.hasMarker,
      warning: ext.warning || '',
      captured_at: new Date().toISOString(),
      from: 'hub-lang-menu'
    };
    if (D && D.saveSnapshot) D.saveSnapshot(snap);
    return snap;
  }

  function toHttpHintUrl(absUrl) {
    if (!absUrl) return '';
    if (/^https?:\/\//i.test(absUrl)) return absUrl;
    if (/^file:/i.test(absUrl)) {
      try {
        var u = new URL(absUrl);
        var path = decodeURIComponent(u.pathname || '');
        var idx = path.toLowerCase().lastIndexOf('bible100_new/');
        if (idx >= 0) {
          var rel = path.slice(idx + 'bible100_new/'.length);
          var hint = 'https://bible100.lovestoblog.com/' + rel.replace(/^\/+/, '');
          if (u.hash) hint += u.hash;
          return hint;
        }
      } catch (e) {}
      return '';
    }
    return absUrl;
  }

  function helpPage(name) {
    var page = 'help/' + name;
    try {
      var path = (global.location.pathname || '').replace(/\\/g, '/');
      if (/index[^/]*\.html?$/i.test(path)) {
        page = path.replace(/[^/]+$/, '') + page;
      }
    } catch (e) {}
    return page;
  }

  function translatePagePath(tl) {
    var snap = captureSnapshot(tl);
    var content = snap.src_url || resolveContentUrl();
    var httpUrl = toHttpHintUrl(content) || content;
    var q = [];
    if (httpUrl) q.push('src=' + encodeURIComponent(httpUrl));
    // 兼容舊參數
    if (httpUrl) q.push('url=' + encodeURIComponent(httpUrl));
    if (tl) {
      q.push('target_lang=' + encodeURIComponent(tl));
      q.push('tl=' + encodeURIComponent(tl));
    }
    if (snap.page_title) q.push('title=' + encodeURIComponent(snap.page_title));
    if (snap.warning) q.push('warn=' + encodeURIComponent(snap.warning));
    q.push('mode=draft');
    q.push('from=hub-lang-menu');
    return helpPage('translate.html') + '?' + q.join('&');
  }

  function reviewDeskPath() {
    var content = resolveContentUrl();
    var httpUrl = toHttpHintUrl(content) || content;
    var q = ['from=hub-lang-menu'];
    if (httpUrl) {
      q.push('src=' + encodeURIComponent(httpUrl));
      q.push('url=' + encodeURIComponent(httpUrl));
    }
    var title = resolveContentTitle();
    if (title) q.push('title=' + encodeURIComponent(title));
    return helpPage('lang-review-desk.html') + '?' + q.join('&');
  }

  function openInContentOrBlank(href, preferBlank) {
    if (preferBlank) {
      global.open(href, '_blank', 'noopener');
      return;
    }
    var cf = global.document.getElementById('contentFrame');
    if (cf) {
      cf.src = href;
      return;
    }
    global.open(href, '_blank', 'noopener');
  }

  function showToast(msg) {
    var el = global.document.getElementById('b100-lang-menu-toast');
    if (el && el.parentNode) el.parentNode.removeChild(el);
    el = global.document.createElement('div');
    el.id = 'b100-lang-menu-toast';
    el.setAttribute('role', 'status');
    el.textContent = msg;
    el.style.cssText =
      'position:fixed;top:64px;left:50%;transform:translateX(-50%);z-index:10050;' +
      'background:#0f172a;color:#fff;padding:10px 16px;border-radius:8px;font-size:13px;' +
      'box-shadow:0 4px 16px rgba(0,0,0,.35);max-width:90%;';
    global.document.body.appendChild(el);
    setTimeout(function () {
      if (el.parentNode) el.parentNode.removeChild(el);
    }, 3200);
  }

  function syncCurrentLabel() {
    var el = $('hubLangCurrent');
    if (!el) return;
    var loc = getUiLocale();
    el.textContent = LOCALE_SHORT[loc] || loc;
  }

  function setOpen(open) {
    var btn = $('btnHubLangMenu');
    var dd = $('hubLangDropdown');
    if (!btn || !dd) return;
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    dd.hidden = !open;
    btn.classList.toggle('open', !!open);
  }

  function toggle() {
    var btn = $('btnHubLangMenu');
    if (!btn) return;
    setOpen(btn.getAttribute('aria-expanded') !== 'true');
  }

  function onDraft(tl) {
    setOpen(false);
    var href = translatePagePath(tl);
    openInContentOrBlank(href, true);
    showToast('已開草稿譯（已帶右欄網址／快照・暫譯非正式）');
  }

  function onReview() {
    setOpen(false);
    openInContentOrBlank(reviewDeskPath(), false);
    showToast('已開校對工作台（人審後才產 Patch）');
  }

  function bind() {
    var root = $('hubLangMenu');
    if (!root || root.getAttribute('data-b100-lang-menu') === '1') return;
    root.setAttribute('data-b100-lang-menu', '1');

    var btn = $('btnHubLangMenu');
    if (btn) {
      btn.addEventListener('click', function (ev) {
        ev.preventDefault();
        ev.stopPropagation();
        toggle();
      });
    }

    root.querySelectorAll('[data-lang-action="draft"]').forEach(function (el) {
      el.addEventListener('click', function (ev) {
        ev.preventDefault();
        onDraft(el.getAttribute('data-tl') || 'en');
      });
    });

    root.querySelectorAll('[data-lang-action="review"]').forEach(function (el) {
      el.addEventListener('click', function (ev) {
        ev.preventDefault();
        onReview();
      });
    });

    root.querySelectorAll('.b100-lang-btn[data-locale]').forEach(function (el) {
      el.addEventListener('click', function () {
        setTimeout(function () {
          syncCurrentLabel();
          setOpen(false);
        }, 0);
      });
    });

    global.document.addEventListener('click', function (ev) {
      if (!root.contains(ev.target)) setOpen(false);
    });
    global.document.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape') setOpen(false);
    });

    syncCurrentLabel();
    if (global.B100ChromeI18n && global.B100ChromeI18n.listen) {
      global.B100ChromeI18n.listen(function () {
        syncCurrentLabel();
      });
    }
  }

  function boot() {
    if (!global.document || !global.document.body) {
      global.addEventListener('DOMContentLoaded', boot);
      return;
    }
    bind();
  }

  global.B100LangMenu = {
    boot: boot,
    bind: bind,
    syncCurrentLabel: syncCurrentLabel,
    resolveContentUrl: resolveContentUrl,
    resolveContentTitle: resolveContentTitle,
    toHttpHintUrl: toHttpHintUrl,
    translatePagePath: translatePagePath,
    captureSnapshot: captureSnapshot,
    TL_GOOGLE: TL_GOOGLE,
    LOCALE_SHORT: LOCALE_SHORT
  };

  boot();
})(typeof window !== 'undefined' ? window : global);

/**
 * Site Editor · 殼鎖定（header / footer / nav）
 * 可在瀏覽器與 Node（jsdom 或字串）使用。
 */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) {
    module.exports = factory();
  } else {
    root.SiteEditorShellLock = factory();
  }
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  'use strict';

  var LOCK_ATTR = 'data-b100-shell-lock';
  var LOCK_CLASS = 'b100-shell-locked';
  var BODY_ATTR = 'data-b100-editable-body';
  var BODY_CLASS = 'b100-editable-body';

  var SHELL_SELECTORS = [
    'header',
    'footer',
    'nav',
    '[role="navigation"]',
    '.site-header',
    '.site-footer',
    '.sidebar',
    '#sidebar',
    '[data-b100-nav]'
  ];

  function isShellElement(el) {
    if (!el || el.nodeType !== 1) return false;
    var tag = (el.tagName || '').toLowerCase();
    if (tag === 'header' || tag === 'footer' || tag === 'nav') return true;
    if (el.getAttribute && el.getAttribute('role') === 'navigation') return true;
    if (el.classList) {
      if (el.classList.contains('site-header') || el.classList.contains('site-footer')) return true;
      if (el.classList.contains('sidebar')) return true;
    }
    if (el.id === 'sidebar') return true;
    if (el.hasAttribute && el.hasAttribute('data-b100-nav')) return true;
    return false;
  }

  function applyLocks(root) {
    if (!root || !root.querySelectorAll) {
      return { locked: 0, bodyMarked: false };
    }
    var locked = 0;
    SHELL_SELECTORS.forEach(function (sel) {
      var nodes;
      try {
        nodes = root.querySelectorAll(sel);
      } catch (e) {
        nodes = [];
      }
      Array.prototype.forEach.call(nodes, function (el) {
        if (!isShellElement(el) && sel.indexOf('data-b100-nav') < 0) {
          // still lock explicit selectors like .site-header
        }
        el.setAttribute(LOCK_ATTR, '1');
        el.setAttribute('contenteditable', 'false');
        if (el.classList) el.classList.add(LOCK_CLASS);
        el.setAttribute('title', '殼區已鎖定（header／footer／導覽）— 請勿當正文亂改');
        locked += 1;
      });
    });

    var body = root.body || root.querySelector('body') || root;
    var main = root.querySelector('main, [role="main"], .content, #content, article') || body;
    if (main) {
      main.setAttribute(BODY_ATTR, '1');
      if (main.classList) main.classList.add(BODY_CLASS);
      main.setAttribute('contenteditable', 'true');
    }
    return { locked: locked, bodyMarked: !!main };
  }

  function stripLocks(html) {
    if (typeof html !== 'string') return html;
    return html
      .replace(/\s*contenteditable="(?:true|false)"/gi, '')
      .replace(/\s*data-b100-shell-lock="1"/gi, '')
      .replace(/\s*data-b100-editable-body="1"/gi, '')
      .replace(/\s*class="([^"]*)\bb100-shell-locked\b([^"]*)"/gi, function (_, a, b) {
        var c = (a + b).replace(/\s+/g, ' ').trim();
        return c ? ' class="' + c + '"' : '';
      })
      .replace(/\s*class="([^"]*)\bb100-editable-body\b([^"]*)"/gi, function (_, a, b) {
        var c = (a + b).replace(/\s+/g, ' ').trim();
        return c ? ' class="' + c + '"' : '';
      })
      .replace(/\s*title="殼區已鎖定[^"]*"/gi, '');
  }

  function detectShellTags(html) {
    var s = String(html || '').toLowerCase();
    return {
      hasHeader: /<header[\s>]/i.test(s),
      hasFooter: /<footer[\s>]/i.test(s),
      hasNav: /<nav[\s>]|role=["']navigation["']/i.test(s)
    };
  }

  return {
    LOCK_ATTR: LOCK_ATTR,
    LOCK_CLASS: LOCK_CLASS,
    BODY_ATTR: BODY_ATTR,
    BODY_CLASS: BODY_CLASS,
    SHELL_SELECTORS: SHELL_SELECTORS,
    isShellElement: isShellElement,
    applyLocks: applyLocks,
    stripLocks: stripLocks,
    detectShellTags: detectShellTags
  };
});

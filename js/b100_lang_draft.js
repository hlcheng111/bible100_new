/**
 * LANG-TIER-02 · 草稿譯共用：內容抽取、快照、術語高亮、Patch v0
 * 路徑 α：母本抽取 + 機譯／手貼草稿；不寫 languages/id、不改 manifest
 */
(function (global) {
  'use strict';

  var SNAPSHOT_KEY = 'b100_lang_draft_snapshot_v1';
  var STRIP_NOISE_PARAMS = ['v', 'cb', 'cachebust', '_', 'utm_source', 'utm_medium', 'utm_campaign'];

  var FALLBACK_SELECTORS = [
    '.b100-translate-source',
    '[data-b100-translate-source]',
    'main',
    'article',
    '[role="main"]',
    '.wrap',
    '.content',
    '#panel',
    '.page-body',
    '.lesson-body'
  ];

  function cleanUrl(href) {
    if (!href) return '';
    try {
      var u = new URL(href, global.location.href);
      STRIP_NOISE_PARAMS.forEach(function (k) {
        u.searchParams.delete(k);
      });
      return u.href;
    } catch (e) {
      return href;
    }
  }

  function textFromNode(root) {
    if (!root) return '';
    var clone = root.cloneNode(true);
    var kill = clone.querySelectorAll(
      'script,style,noscript,nav,header,footer,aside,[role="navigation"],.sidebar,#sidebar,.top-wrap,.hub-lang-menu,.ph-module-bar,button'
    );
    for (var i = 0; i < kill.length; i++) {
      if (kill[i].parentNode) kill[i].parentNode.removeChild(kill[i]);
    }
    var txt = (clone.innerText || clone.textContent || '').replace(/\n{3,}/g, '\n\n').trim();
    return txt;
  }

  function extractFromDocument(doc) {
    if (!doc) {
      return { text: '', selector: '', hasMarker: false, warning: 'NO_DOCUMENT' };
    }
    var marked = doc.querySelector('.b100-translate-source, [data-b100-translate-source]');
    if (marked) {
      return {
        text: textFromNode(marked),
        selector: '.b100-translate-source',
        hasMarker: true,
        warning: ''
      };
    }
    for (var i = 0; i < FALLBACK_SELECTORS.length; i++) {
      var sel = FALLBACK_SELECTORS[i];
      if (sel.indexOf('b100-translate') === 0) continue;
      var el = doc.querySelector(sel);
      if (el && textFromNode(el).length > 40) {
        return {
          text: textFromNode(el),
          selector: sel,
          hasMarker: false,
          warning: 'AUTO_EXTRACT_NO_CONTENT_MARKER'
        };
      }
    }
    var body = doc.body;
    if (body) {
      return {
        text: textFromNode(body),
        selector: 'body',
        hasMarker: false,
        warning: 'NO_CONTENT_MARKER'
      };
    }
    return { text: '', selector: '', hasMarker: false, warning: 'NO_CONTENT_MARKER' };
  }

  function extractFromIframe(iframe) {
    try {
      if (!iframe || !iframe.contentDocument) {
        return { text: '', selector: '', hasMarker: false, warning: 'IFRAME_CROSS_ORIGIN' };
      }
      return extractFromDocument(iframe.contentDocument);
    } catch (e) {
      return { text: '', selector: '', hasMarker: false, warning: 'IFRAME_CROSS_ORIGIN' };
    }
  }

  function saveSnapshot(snap) {
    try {
      global.sessionStorage.setItem(SNAPSHOT_KEY, JSON.stringify(snap || {}));
      return true;
    } catch (e) {
      return false;
    }
  }

  function loadSnapshot() {
    try {
      var raw = global.sessionStorage.getItem(SNAPSHOT_KEY);
      if (!raw) return null;
      return JSON.parse(raw);
    } catch (e) {
      return null;
    }
  }

  function clearSnapshot() {
    try {
      global.sessionStorage.removeItem(SNAPSHOT_KEY);
    } catch (e) {}
  }

  function loadGlossary(cb) {
    var paths = [
      '../config/i18n/glossary-church-v1.json',
      'config/i18n/glossary-church-v1.json',
      '/config/i18n/glossary-church-v1.json'
    ];
    var i = 0;
    function next() {
      if (i >= paths.length) {
        cb(null);
        return;
      }
      var p = paths[i++];
      fetch(p, { credentials: 'same-origin' })
        .then(function (r) {
          if (!r.ok) throw new Error('fail');
          return r.json();
        })
        .then(function (j) {
          cb(j);
        })
        .catch(function () {
          next();
        });
    }
    next();
  }

  function highlightGlossary(text, glossary, targetLang) {
    if (!text) return '';
    var terms = (glossary && glossary.terms) || [];
    var esc = function (s) {
      return String(s)
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;');
    };
    var html = esc(text);
    // 長詞優先
    var sorted = terms.slice().sort(function (a, b) {
      return String(b['zh-Hant'] || '').length - String(a['zh-Hant'] || '').length;
    });
    sorted.forEach(function (t) {
      var zh = t['zh-Hant'];
      if (!zh) return;
      var approved = t[targetLang] || t.en || '';
      var tip = esc(zh + ' → ' + approved);
      var re = new RegExp(zh.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'g');
      html = html.replace(re, function (m) {
        return '<mark class="b100-gloss" title="' + tip + '">' + esc(m) + '</mark>';
      });
    });
    return html.replace(/\n/g, '<br>');
  }

  function simpleHash(str) {
    var h = 0;
    var s = String(str || '');
    for (var i = 0; i < s.length; i++) {
      h = (h << 5) - h + s.charCodeAt(i);
      h |= 0;
    }
    return 'h' + (h >>> 0).toString(16);
  }

  function buildPatchV0(opts) {
    opts = opts || {};
    var original = opts.original_text || '';
    var draft = opts.draft_text || '';
    var reviewed = opts.reviewed_text || '';
    var to = opts.locale_to || 'id';
    return {
      schema: 'bible100.lang_patch.v0',
      asset_id: opts.asset_id || '',
      risk_level: opts.risk_level || 'medium',
      status: opts.status || 'READY_FOR_PATCH',
      allowed_asset_id_list: opts.allowed_asset_id_list || [],
      source: {
        src_url: opts.src_url || '',
        page_title: opts.page_title || '',
        locale_from: 'zh-Hant',
        locale_to: to
      },
      payload: {
        original_text: original,
        draft_text: draft,
        reviewed_text: reviewed
      },
      before_baseline_snapshot: {
        hash_hint: simpleHash(original),
        char_count: original.length
      },
      diff_report: {
        summary: 'human review of draft translation',
        char_delta: reviewed.length - original.length,
        draft_char_count: draft.length,
        reviewed_char_count: reviewed.length
      },
      deletion_declaration: {
        deletes_assets: false,
        notes: '本次為新增／修訂譯文草稿，非刪除官方資產'
      },
      glossary_ref: 'config/i18n/glossary-church-v1.json',
      meta: {
        created_at: new Date().toISOString(),
        created_by: opts.created_by || 'lang-review-desk',
        draft_watermark: 'DRAFT',
        tier: 'LANG-TIER-02'
      },
      actions_forbidden: [
        'write_languages_id',
        'mutate_manifest',
        'generate_config_embedded',
        'direct_merge_without_gate'
      ]
    };
  }

  function validatePatchV0(patch) {
    var errors = [];
    if (!patch || patch.schema !== 'bible100.lang_patch.v0') errors.push('schema');
    if (!patch.payload || typeof patch.payload.reviewed_text !== 'string') errors.push('payload.reviewed_text');
    if (!patch.source || !patch.source.locale_to) errors.push('source.locale_to');
    if (!patch.deletion_declaration || patch.deletion_declaration.deletes_assets !== false) {
      errors.push('deletion_declaration');
    }
    if (!patch.actions_forbidden || patch.actions_forbidden.indexOf('write_languages_id') < 0) {
      errors.push('actions_forbidden');
    }
    return { ok: errors.length === 0, errors: errors };
  }

  async function fetchAndExtract(url) {
    if (!url || !/^https?:\/\//i.test(url)) {
      return { text: '', selector: '', hasMarker: false, warning: 'NON_HTTP_URL', title: '' };
    }
    try {
      var res = await fetch(url, { credentials: 'same-origin' });
      if (!res.ok) throw new Error('HTTP ' + res.status);
      var html = await res.text();
      var parser = new DOMParser();
      var doc = parser.parseFromString(html, 'text/html');
      var ext = extractFromDocument(doc);
      ext.title = (doc.title || '').trim();
      return ext;
    } catch (e) {
      return {
        text: '',
        selector: '',
        hasMarker: false,
        warning: 'FETCH_FAILED',
        title: '',
        error: String(e && e.message ? e.message : e)
      };
    }
  }

  global.B100LangDraft = {
    SNAPSHOT_KEY: SNAPSHOT_KEY,
    FALLBACK_SELECTORS: FALLBACK_SELECTORS,
    cleanUrl: cleanUrl,
    extractFromDocument: extractFromDocument,
    extractFromIframe: extractFromIframe,
    saveSnapshot: saveSnapshot,
    loadSnapshot: loadSnapshot,
    clearSnapshot: clearSnapshot,
    loadGlossary: loadGlossary,
    highlightGlossary: highlightGlossary,
    buildPatchV0: buildPatchV0,
    validatePatchV0: validatePatchV0,
    fetchAndExtract: fetchAndExtract,
    simpleHash: simpleHash
  };
})(typeof window !== 'undefined' ? window : global);

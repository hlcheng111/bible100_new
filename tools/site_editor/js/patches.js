/**
 * Site Editor · 補丁（*.edits.json）與備份備註
 */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) {
    module.exports = factory();
  } else {
    root.SiteEditorPatches = factory();
  }
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  'use strict';

  var SCHEMA = 'bible100.site_editor.edits.v1';

  function nowIso() {
    return new Date().toISOString();
  }

  function createPatch(entries, note) {
    return {
      schema: SCHEMA,
      created_at: nowIso(),
      note: note || '',
      entries: (entries || []).map(function (e) {
        return {
          path: e.path,
          before_hash: e.before_hash || null,
          after: e.after,
          note: e.note || ''
        };
      })
    };
  }

  function parsePatch(raw) {
    var obj = typeof raw === 'string' ? JSON.parse(raw) : raw;
    if (!obj || obj.schema !== SCHEMA) {
      throw new Error('無效補丁：schema 必須是 ' + SCHEMA);
    }
    if (!Array.isArray(obj.entries)) {
      throw new Error('無效補丁：缺少 entries');
    }
    return obj;
  }

  function createBackupMeta(path, note) {
    return {
      schema: 'bible100.site_editor.backup.v1',
      path: path,
      note: note || '',
      created_at: nowIso()
    };
  }

  function validateBackupMeta(obj) {
    return !!(obj && obj.schema === 'bible100.site_editor.backup.v1' && obj.path && obj.created_at);
  }

  /** 示範頁模式：任何寫檔請求必須被拒 */
  function assertNotDemoWrite(mode) {
    if (mode === 'demo') {
      throw new Error('示範頁隔離：不寫入真實站檔');
    }
  }

  return {
    SCHEMA: SCHEMA,
    createPatch: createPatch,
    parsePatch: parsePatch,
    createBackupMeta: createBackupMeta,
    validateBackupMeta: validateBackupMeta,
    assertNotDemoWrite: assertNotDemoWrite,
    nowIso: nowIso
  };
});

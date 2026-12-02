#!/usr/bin/env node
/**
 * Site Editor · Node 單元測（P0 邏輯，不需瀏覽器）
 */
'use strict';

var path = require('path');
var assert = require('assert');
var root = path.join(__dirname, '..', 'js');

var Shell = require(path.join(root, 'shell-lock.js'));
var SR = require(path.join(root, 'search-replace.js'));
var Patches = require(path.join(root, 'patches.js'));
var Iframe = require(path.join(root, 'iframe-guard.js'));

var passed = 0;
function ok(name, fn) {
  try {
    fn();
    passed += 1;
    console.log('PASS', name);
  } catch (e) {
    console.error('FAIL', name, e && e.message ? e.message : e);
    process.exitCode = 1;
  }
}

ok('P0-1 demo write blocked', function () {
  assert.throws(function () {
    Patches.assertNotDemoWrite('demo');
  }, /示範頁隔離/);
  Patches.assertNotDemoWrite('folder');
});

ok('P0-2 shell detect + strip', function () {
  var html =
    '<!DOCTYPE html><html><body><header>H</header><nav>N</nav><main>M</main><footer>F</footer></body></html>';
  var d = Shell.detectShellTags(html);
  assert.strictEqual(d.hasHeader, true);
  assert.strictEqual(d.hasFooter, true);
  assert.strictEqual(d.hasNav, true);
  var locked =
    '<main data-b100-editable-body="1" contenteditable="true" class="b100-editable-body">X</main>';
  var stripped = Shell.stripLocks(locked);
  assert.ok(stripped.indexOf('contenteditable') < 0);
  assert.ok(stripped.indexOf('data-b100-editable-body') < 0);
});

ok('P0-4 search preview then apply only selected', function () {
  var files = [{ path: 'a.html', text: 'Hello DEMO_MARKER_ALPHA world DEMO_MARKER_ALPHA' }];
  var prev = SR.preview(files, 'DEMO_MARKER_ALPHA', 'BETA', {});
  assert.strictEqual(prev.length, 2);
  prev.forEach(function (p) {
    p.selected = false;
  });
  var none = SR.applySelected(files, 'DEMO_MARKER_ALPHA', 'BETA', prev, {});
  assert.strictEqual(none[0].applied, 0);
  assert.strictEqual(none[0].text, files[0].text);
  prev[0].selected = true;
  var one = SR.applySelected(files, 'DEMO_MARKER_ALPHA', 'BETA', prev, {});
  assert.strictEqual(one[0].applied, 1);
  assert.ok(one[0].text.indexOf('BETA') >= 0);
  assert.ok(one[0].text.indexOf('DEMO_MARKER_ALPHA') >= 0);
});

ok('P0-5 patch schema roundtrip + backup meta', function () {
  var patch = Patches.createPatch([{ path: 'x.html', after: '<p>hi</p>', note: 'n' }], 'note');
  var parsed = Patches.parsePatch(JSON.stringify(patch));
  assert.strictEqual(parsed.entries.length, 1);
  assert.throws(function () {
    Patches.parsePatch('{"schema":"wrong","entries":[]}');
  });
  var meta = Patches.createBackupMeta('x.html', '備註甲');
  assert.ok(Patches.validateBackupMeta(meta));
  assert.strictEqual(meta.note, '備註甲');
});

ok('P0-6 iframe evaluate', function () {
  var top = { self: {}, top: {} };
  top.self = top;
  top.top = top;
  assert.strictEqual(Iframe.isInIframe(top), false);
  var nested = { self: {}, top: {} };
  nested.self = nested;
  nested.top = top;
  assert.strictEqual(Iframe.isInIframe(nested), true);
  var ev = Iframe.evaluate(nested);
  assert.strictEqual(ev.blocked, true);
  assert.ok(ev.message.indexOf('新分頁') >= 0);
});

ok('P0-3 permission hint message contract', function () {
  // 介面契約：重開須再授權 — 由 index.html 文案覆蓋；此處確認模組可 clear IDB
  var Idb = require(path.join(root, 'idb-store.js'));
  assert.ok(Idb.DB_NAME);
  assert.strictEqual(typeof Idb.clearAll, 'function');
});

console.log('RESULT', passed + '/6 unit groups');
if (process.exitCode) process.exit(process.exitCode);

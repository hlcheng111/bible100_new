/**
 * Site Editor · 主應用（本機維護 · 不上雲）
 */
(function () {
  'use strict';

  var Shell = window.SiteEditorShellLock;
  var SR = window.SiteEditorSearchReplace;
  var Patches = window.SiteEditorPatches;
  var Iframe = window.SiteEditorIframeGuard;
  var Idb = window.SiteEditorIdb;

  var state = {
    mode: 'demo', // demo | folder
    dirHandle: null,
    dirName: '',
    files: [], // {path, handle?, text}
    currentPath: '',
    dirty: false,
    previewMode: 'desktop',
    srPreviews: []
  };

  var DEMO_PATH = 'demo/sample.html';

  var el = {};

  function $(id) {
    return document.getElementById(id);
  }

  function setStatus(msg, kind) {
    el.status.textContent = msg || '';
    el.status.className = 'se-status' + (kind ? ' ' + kind : '');
  }

  function updateBadge() {
    if (state.mode === 'demo') {
      el.badge.textContent = '示範模式 · 先練習 · 不寫真檔';
      el.badge.className = 'se-badge';
      el.btnSave.disabled = true;
      el.btnOpenFolder.disabled = false;
    } else {
      var how = state.dirHandle ? '可直接存檔' : '存檔＝下載後覆蓋原檔';
      el.badge.textContent = '資料夾：' + (state.dirName || '已選') + ' · ' + how;
      el.badge.className = 'se-badge ok';
      el.btnSave.disabled = false;
    }
  }

  function renderFileList(filter) {
    var q = (filter || '').toLowerCase();
    el.fileList.innerHTML = '';
    state.files
      .filter(function (f) {
        return !q || f.path.toLowerCase().indexOf(q) >= 0;
      })
      .forEach(function (f) {
        var btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'se-file' + (f.path === state.currentPath ? ' active' : '');
        btn.textContent = f.path;
        btn.onclick = function () {
          openPath(f.path);
        };
        el.fileList.appendChild(btn);
      });
    if (!el.fileList.children.length) {
      el.fileList.innerHTML = '<p class="se-muted">沒有符合的 HTML</p>';
    }
  }

  function loadHtmlIntoCanvas(html) {
    el.canvas.innerHTML = '';
    var wrap = document.createElement('div');
    wrap.className = 'se-doc-root';
    // Isolate: parse as document fragment via template
    var tpl = document.createElement('template');
    // If full document, extract body inner; keep structure hints
    var bodyMatch = /<body[^>]*>([\s\S]*)<\/body>/i.exec(html);
    var headMatch = /<head[^>]*>([\s\S]*)<\/head>/i.exec(html);
    var inner = bodyMatch ? bodyMatch[1] : html;
    tpl.innerHTML = inner;
    wrap.appendChild(tpl.content.cloneNode(true));
    el.canvas.appendChild(wrap);
    // Store raw for save
    el.canvas.dataset.rawHead = headMatch ? headMatch[1] : '';
    el.canvas.dataset.isFullDoc = bodyMatch ? '1' : '0';
    el.canvas.dataset.rawDoctype = /^<!DOCTYPE[^>]*>/i.test(html) ? '1' : '0';
    var htmlLang = /<html[^>]*lang=["']([^"']+)["']/i.exec(html);
    el.canvas.dataset.htmlLang = htmlLang ? htmlLang[1] : 'zh-Hant';

    Shell.applyLocks(wrap);
    // Also lock any header/footer still in wrap
    Array.prototype.forEach.call(wrap.querySelectorAll('a[href]'), function (a) {
      a.addEventListener('click', function (ev) {
        if (a.closest('[data-b100-shell-lock="1"]')) {
          ev.preventDefault();
          setStatus('殼區連結已鎖定，無法在編輯器內導航', 'warn');
        }
      });
    });
    wrap.addEventListener('input', function () {
      state.dirty = true;
      setStatus('未存檔 · ' + state.currentPath);
    });
  }

  function serializeCanvas() {
    var root = el.canvas.querySelector('.se-doc-root');
    if (!root) return '';
    var clone = root.cloneNode(true);
    var htmlInner = clone.innerHTML;
    htmlInner = Shell.stripLocks(htmlInner);
    if (el.canvas.dataset.isFullDoc === '1') {
      var head = el.canvas.dataset.rawHead || '';
      var lang = el.canvas.dataset.htmlLang || 'zh-Hant';
      var dt = el.canvas.dataset.rawDoctype === '1' ? '<!DOCTYPE html>\n' : '';
      return (
        dt +
        '<html lang="' +
        lang +
        '">\n<head>\n' +
        head +
        '\n</head>\n<body>\n' +
        htmlInner +
        '\n</body>\n</html>\n'
      );
    }
    return htmlInner;
  }

  function openPath(path) {
    var f = state.files.find(function (x) {
      return x.path === path;
    });
    if (!f) return;
    state.currentPath = path;
    loadHtmlIntoCanvas(f.text);
    renderFileList(el.search.value);
    Idb.set('lastPath', path).catch(function () {});
    setStatus((state.mode === 'demo' ? '示範頁（不寫檔）· ' : '已開啟 · ') + path);
    state.dirty = false;
  }

  async function loadDemo() {
    state.mode = 'demo';
    state.dirHandle = null;
    state.dirName = '';
    var res = await fetch(DEMO_PATH, { cache: 'no-store' });
    if (!res.ok) throw new Error('無法載入示範頁');
    var text = await res.text();
    state.files = [{ path: DEMO_PATH, text: text }];
    updateBadge();
    renderFileList('');
    openPath(DEMO_PATH);
  }

  async function collectHtmlFiles(dirHandle, prefix) {
    var out = [];
    prefix = prefix || '';
    for await (var entry of dirHandle.values()) {
      var rel = prefix ? prefix + '/' + entry.name : entry.name;
      if (entry.kind === 'directory') {
        if (entry.name === '.git' || entry.name === 'node_modules' || entry.name === 'data' || entry.name === 'backups') {
          continue;
        }
        var sub = await collectHtmlFiles(entry, rel);
        out = out.concat(sub);
      } else if (entry.kind === 'file' && /\.html?$/i.test(entry.name)) {
        if (out.length >= 400) continue;
        var file = await entry.getFile();
        var text = await file.text();
        out.push({ path: rel, handle: entry, text: text });
      }
    }
    return out;
  }

  function afterFolderLoaded(dirName) {
    state.dirName = dirName || 'folder';
    state.mode = 'folder';
    updateBadge();
    renderFileList(el.search ? el.search.value : '');
    Idb.set('lastDirName', state.dirName).catch(function () {});
    if (!state.files.length) {
      setStatus('資料夾內沒有 HTML', 'warn');
      return;
    }
    Idb.get('lastPath')
      .then(function (last) {
        var pick = state.files.find(function (f) {
          return f.path === last;
        });
        openPath(pick ? pick.path : state.files[0].path);
        setStatus('已載入 ' + state.files.length + ' 個頁面 · 選左側檔案開始改');
      })
      .catch(function () {
        openPath(state.files[0].path);
      });
  }

  function openFolderViaInput() {
    if (!el.folderInput) {
      setStatus('無法開啟資料夾選擇器', 'err');
      return;
    }
    el.folderInput.value = '';
    el.folderInput.click();
  }

  async function onFolderInputChange(ev) {
    var list = ev.target && ev.target.files ? ev.target.files : null;
    if (!list || !list.length) {
      setStatus('已取消選資料夾');
      return;
    }
    setStatus('掃描 HTML…');
    var out = [];
    var rootName = '';
    for (var i = 0; i < list.length; i++) {
      var file = list[i];
      var rel = file.webkitRelativePath || file.name;
      if (!/\.html?$/i.test(rel)) continue;
      var parts = rel.split(/[/\\]/);
      if (parts.length > 1 && !rootName) rootName = parts[0];
      // 去掉最上層資料夾名，路徑對齊專案內相對路徑
      var path = parts.length > 1 ? parts.slice(1).join('/') : file.name;
      if (/^(?:\.git|node_modules|data|backups|_edit_backup)\b/i.test(path)) continue;
      if (out.length >= 400) continue;
      try {
        var text = await file.text();
        out.push({ path: path, handle: null, text: text, fileRef: file });
      } catch (readErr) {
        console.warn('skip', rel, readErr);
      }
    }
    state.dirHandle = null;
    state.files = out;
    afterFolderLoaded(rootName || '本機資料夾');
  }

  async function openFolder() {
    if (window.showDirectoryPicker && window.isSecureContext) {
      try {
        var handle = await window.showDirectoryPicker({ mode: 'readwrite' });
        state.dirHandle = handle;
        setStatus('掃描 HTML…');
        state.files = await collectHtmlFiles(handle, '');
        afterFolderLoaded(handle.name || 'folder');
        return;
      } catch (e) {
        if (e && e.name === 'AbortError') {
          setStatus('已取消選資料夾');
          return;
        }
        // 安全環境失敗 → 改用瀏覽器檔案選擇（file:// 也能用）
        console.warn('showDirectoryPicker failed, fallback', e);
      }
    }
    openFolderViaInput();
  }

  function downloadHtmlFile(path, html) {
    var name = String(path || 'page.html').split(/[/\\]/).pop() || 'page.html';
    var blob = new Blob([html], { type: 'text/html;charset=utf-8' });
    var url = URL.createObjectURL(blob);
    var a = document.createElement('a');
    a.href = url;
    a.download = name;
    a.click();
    URL.revokeObjectURL(url);
    return name;
  }

  async function saveCurrent() {
    try {
      Patches.assertNotDemoWrite(state.mode);
    } catch (e) {
      setStatus(e.message, 'warn');
      return;
    }
    var f = state.files.find(function (x) {
      return x.path === state.currentPath;
    });
    if (!f) {
      setStatus('沒有可存的頁面', 'err');
      return;
    }
    var note = window.prompt('備份備註（可留空）', '') || '';
    var next = serializeCanvas();
    var meta = Patches.createBackupMeta(f.path, note);

    if (f.handle && typeof f.handle.createWritable === 'function') {
      try {
        if (state.dirHandle) {
          try {
            var bakDir = await state.dirHandle.getDirectoryHandle('_edit_backup', { create: true });
            var safe = f.path.replace(/[\\/]/g, '__');
            var bakName = safe + '.' + Date.now() + '.bak.html';
            var bakFile = await bakDir.getFileHandle(bakName, { create: true });
            var bakW = await bakFile.createWritable();
            await bakW.write(f.text);
            await bakW.close();
            var metaFile = await bakDir.getFileHandle(bakName + '.meta.json', { create: true });
            var metaW = await metaFile.createWritable();
            await metaW.write(JSON.stringify(meta, null, 2));
            await metaW.close();
          } catch (bakErr) {
            console.warn('backup skipped', bakErr);
          }
        }
        var writable = await f.handle.createWritable();
        await writable.write(next);
        await writable.close();
        f.text = next;
        state.dirty = false;
        setStatus('已存檔 · ' + f.path + (note ? ' · 備註：' + note : ''));
        return;
      } catch (e) {
        console.warn('direct write failed, download fallback', e);
      }
    }

    var savedName = downloadHtmlFile(f.path, next);
    f.text = next;
    state.dirty = false;
    setStatus(
      '已下載「' +
        savedName +
        '」。請覆蓋回專案裡的 ' +
        f.path +
        (note ? ' · 備註：' + note : '')
    );
  }

  function execCmd(cmd, val) {
    document.execCommand(cmd, false, val || null);
    state.dirty = true;
  }

  function setPreview(mode) {
    state.previewMode = mode;
    el.canvas.classList.remove('preview-tablet', 'preview-phone');
    if (mode === 'tablet') el.canvas.classList.add('preview-tablet');
    if (mode === 'phone') el.canvas.classList.add('preview-phone');
    setStatus('預覽：' + mode);
  }

  function openSrModal() {
    el.srModal.classList.add('open');
    el.srResults.innerHTML = '<p class="se-muted">輸入關鍵字後按「預覽」；必須勾選後才會套用。</p>';
    state.srPreviews = [];
  }

  function runSrPreview() {
    var find = el.srFind.value;
    var replace = el.srReplace.value;
    state.srPreviews = SR.preview(state.files, find, replace, {
      caseSensitive: el.srCase.checked
    });
    el.srResults.innerHTML = '';
    if (!state.srPreviews.length) {
      el.srResults.innerHTML = '<p class="se-muted">無符合項目</p>';
      return;
    }
    state.srPreviews.forEach(function (p, i) {
      var row = document.createElement('div');
      row.className = 'se-preview-row';
      row.innerHTML =
        '<label><input type="checkbox" data-i="' +
        i +
        '"> <span class="path"></span></label>' +
        '<div class="diff"><div class="before"></div><div class="after"></div></div>';
      row.querySelector('.path').textContent = p.path + ' @' + p.index;
      row.querySelector('.before').textContent = p.before;
      row.querySelector('.after').textContent = p.after;
      row.querySelector('input').onchange = function (ev) {
        state.srPreviews[i].selected = !!ev.target.checked;
      };
      el.srResults.appendChild(row);
    });
  }

  async function applySr() {
    var selected = state.srPreviews.filter(function (p) {
      return p.selected;
    });
    if (!selected.length) {
      setStatus('尚未勾選任何預覽項，取消不寫檔', 'warn');
      return;
    }
    try {
      Patches.assertNotDemoWrite(state.mode);
    } catch (e) {
      setStatus(e.message, 'warn');
      return;
    }
    var find = el.srFind.value;
    var replace = el.srReplace.value;
    var results = SR.applySelected(state.files, find, replace, state.srPreviews, {
      caseSensitive: el.srCase.checked
    });
    var appliedTotal = 0;
    for (var i = 0; i < results.length; i++) {
      var r = results[i];
      if (!r.applied) continue;
      appliedTotal += r.applied;
      var f = state.files.find(function (x) {
        return x.path === r.path;
      });
      if (!f) continue;
      f.text = r.text;
      if (f.handle) {
        try {
          var w = await f.handle.createWritable();
          await w.write(r.text);
          await w.close();
        } catch (err) {
          setStatus('寫入失敗：' + r.path, 'err');
          return;
        }
      }
    }
    el.srModal.classList.remove('open');
    if (state.currentPath) openPath(state.currentPath);
    setStatus('已套用勾選項 · ' + appliedTotal + ' 處');
  }

  function exportPatch() {
    var entry = {
      path: state.currentPath || DEMO_PATH,
      after: serializeCanvas(),
      note: 'export from site editor'
    };
    var patch = Patches.createPatch([entry], 'Site Editor export');
    var blob = new Blob([JSON.stringify(patch, null, 2)], { type: 'application/json' });
    var a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = 'site-editor.edits.json';
    a.click();
    URL.revokeObjectURL(a.href);
    setStatus('已匯出補丁 *.edits.json');
  }

  async function importPatch(file) {
    var text = await file.text();
    var patch = Patches.parsePatch(text);
    try {
      Patches.assertNotDemoWrite(state.mode);
    } catch (e) {
      setStatus(e.message + '（示範模式只驗證補丁格式，不寫檔）', 'warn');
      setStatus('補丁有效 · entries=' + patch.entries.length + ' · 示範模式未寫檔', 'warn');
      return;
    }
    for (var i = 0; i < patch.entries.length; i++) {
      var e = patch.entries[i];
      var f = state.files.find(function (x) {
        return x.path === e.path;
      });
      if (!f || !f.handle) continue;
      var w = await f.handle.createWritable();
      await w.write(e.after);
      await w.close();
      f.text = e.after;
    }
    if (state.currentPath) openPath(state.currentPath);
    setStatus('已匯入補丁 · ' + (patch.note || '') + ' · ' + patch.entries.length + ' 筆');
  }

  function auditReport() {
    var tags = Shell.detectShellTags(serializeCanvas());
    var lines = [
      'Site Editor 審核報告',
      '模式：' + state.mode,
      '目前頁：' + state.currentPath,
      '檔案數：' + state.files.length,
      '含 header：' + tags.hasHeader,
      '含 footer：' + tags.hasFooter,
      '含 nav：' + tags.hasNav,
      '未存檔：' + state.dirty,
      '時間：' + new Date().toISOString()
    ];
    alert(lines.join('\n'));
  }

  function wire() {
    el.banner = $('seBanner');
    el.badge = $('seBadge');
    el.status = $('seStatus');
    el.canvas = $('seCanvas');
    el.fileList = $('seFileList');
    el.search = $('seSearch');
    el.btnSave = $('btnSave');
    el.btnOpenFolder = $('btnOpenFolder');
    el.srModal = $('srModal');
    el.srFind = $('srFind');
    el.srReplace = $('srReplace');
    el.srCase = $('srCase');
    el.srResults = $('srResults');
    el.iframeBlock = $('iframeBlock');
    el.folderInput = $('folderInput');

    var guard = Iframe.evaluate(window);
    if (guard.blocked) {
      el.iframeBlock.classList.add('open');
      $('iframeMsg').textContent = guard.message;
      $('btnOpenTop').onclick = function () {
        Iframe.openTopLevel(window.location.href, window);
      };
      // 小白：不要卡在右欄說明，直接開新分頁
      try {
        Iframe.openTopLevel(window.location.href, window);
      } catch (autoErr) {}
    }

    el.btnOpenFolder.onclick = openFolder;
    if (el.folderInput) {
      el.folderInput.addEventListener('change', function (ev) {
        onFolderInputChange(ev).catch(function (err) {
          setStatus('讀取資料夾失敗：' + (err && err.message ? err.message : err), 'err');
        });
      });
    }
    el.btnSave.onclick = saveCurrent;
    $('btnUndo').onclick = function () {
      execCmd('undo');
    };
    $('btnBold').onclick = function () {
      execCmd('bold');
    };
    $('btnItalic').onclick = function () {
      execCmd('italic');
    };
    $('btnUnderline').onclick = function () {
      execCmd('underline');
    };
    $('btnLink').onclick = function () {
      var url = window.prompt('連結 URL');
      if (url) execCmd('createLink', url);
    };
    $('btnColor').onclick = function () {
      var c = window.prompt('文字顏色（如 #0b5fa5）', '#0b5fa5');
      if (c) execCmd('foreColor', c);
    };
    $('btnHighlight').onclick = function () {
      var c = window.prompt('螢光色', '#fff59d');
      if (c) execCmd('hiliteColor', c);
    };
    $('btnImage').onclick = function () {
      var url = window.prompt('圖片相對路徑', '../images/example.jpg');
      if (url) execCmd('insertImage', url);
    };
    $('btnVideo').onclick = function () {
      var url = window.prompt('YouTube 網址或 embed URL');
      if (!url) return;
      var src = url;
      var m = /(?:v=|youtu\.be\/)([\w-]{6,})/.exec(url);
      if (m) src = 'https://www.youtube.com/embed/' + m[1];
      document.execCommand(
        'insertHTML',
        false,
        '<p><iframe width="560" height="315" src="' +
          src +
          '" title="video" frameborder="0" allowfullscreen></iframe></p>'
      );
      state.dirty = true;
    };
    el.canvas.addEventListener('paste', function (ev) {
      // Word 貼上：優先純文字清理
      var html = ev.clipboardData && ev.clipboardData.getData('text/html');
      if (html && /mso-|WordDocument/i.test(html)) {
        ev.preventDefault();
        var text = (ev.clipboardData.getData('text/plain') || '').replace(/\r\n/g, '\n');
        document.execCommand('insertText', false, text);
        setStatus('已以純文字貼上（清理 Word 格式）');
      }
    });

    $('btnDesktop').onclick = function () {
      setPreview('desktop');
    };
    $('btnTablet').onclick = function () {
      setPreview('tablet');
    };
    $('btnPhone').onclick = function () {
      setPreview('phone');
    };
    $('btnSr').onclick = openSrModal;
    $('btnSrPreview').onclick = runSrPreview;
    $('btnSrApply').onclick = applySr;
    $('btnSrClose').onclick = function () {
      el.srModal.classList.remove('open');
      setStatus('已取消搜尋取代（未寫檔）');
    };
    $('btnExportPatch').onclick = exportPatch;
    $('btnImportPatch').onclick = function () {
      $('patchFile').click();
    };
    $('patchFile').onchange = function (ev) {
      var file = ev.target.files && ev.target.files[0];
      if (file) importPatch(file);
      ev.target.value = '';
    };
    $('btnAudit').onclick = auditReport;
    $('btnReloadDemo').onclick = function () {
      loadDemo().catch(function (e) {
        setStatus(String(e), 'err');
      });
    };
    el.search.oninput = function () {
      renderFileList(el.search.value);
    };

    Idb.get('lastDirName')
      .then(function (name) {
        if (name) {
          setStatus('上次資料夾：「' + name + '」· 請再按「開啟資料夾」重新授權（瀏覽器安全限制）');
        }
      })
      .catch(function () {});
  }

  document.addEventListener('DOMContentLoaded', function () {
    wire();
    updateBadge();
    loadDemo().catch(function (e) {
      setStatus('啟動失敗：' + e, 'err');
    });
  });

  // 測試鉤子
  window.SiteEditorApp = {
    getState: function () {
      return {
        mode: state.mode,
        currentPath: state.currentPath,
        files: state.files.map(function (f) {
          return { path: f.path, text: f.text };
        }),
        dirty: state.dirty
      };
    },
    serializeCanvas: serializeCanvas,
    loadDemo: loadDemo
  };
})();

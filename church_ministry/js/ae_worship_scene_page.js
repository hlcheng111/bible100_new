/**
 * 場景殼頁共用 UI（choir / group / devotion）
 * 依賴：ae_worship_sunday_plan.js · ae_worship_suggest.js · ae_worship_scene_sets.js
 */
(function (win, doc) {
  "use strict";

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/"/g, "&quot;");
  }

  function boot(cfg) {
    var W = win.WorshipSundayPlan;
    var S = win.WorshipSuggest;
    var Sc = win.WorshipSceneSets;
    if (!W || !S || !Sc) {
      doc.body.innerHTML = "<p style='padding:16px'>缺少 WorshipSundayPlan／Suggest／SceneSets。</p>";
      return;
    }

    var kind = cfg.kind;
    var root = doc.getElementById("sceneApp");
    if (!root) return;

    var current = null;
    var linkMap = null;
    var vocab = null;

    root.innerHTML =
      '<div class="hero"><h1>' +
      esc(cfg.title) +
      "</h1><p>" +
      esc(cfg.blurb) +
      " · 鍵 <code>worship_scene_set_v1</code>（kind=" +
      esc(kind) +
      "）。建議可忽略；3.3 工單功能未開放。</p></div>" +
      '<div class="banner">' +
      esc(cfg.banner || "") +
      ' · <a href="../../docs/WORSHIP_SCENE_SHELLS_V1.md" target="_blank" rel="noopener">場景契約</a></div>' +
      '<section class="card"><h2>本類場景列表</h2>' +
      '<div class="btns"><button type="button" class="primary" id="btnNew">＋ 新建</button></div>' +
      '<div id="list" class="plan-list"></div></section>' +
      '<section class="card" id="editCard" hidden><h2>編輯</h2>' +
      '<div class="row">' +
      '<label class="grow">標題<input id="fTitle"/></label>' +
      '<label class="grow">日期<input type="date" id="fDate"/></label>' +
      '<label class="grow">節期<input id="fSeason" placeholder="如 lent／預苦期"/></label></div>' +
      '<div class="row">' +
      '<label class="grow">主題 term<select id="fTheme"><option value="">（不限）</option></select></label>' +
      (kind === "smallgroup"
        ? '<label class="grow">禮儀模板<select id="fTpl"></select></label>'
        : '<input type="hidden" id="fTpl" value=""/>') +
      "</div>" +
      '<label>備註<textarea id="fNotes"></textarea></label>' +
      '<div class="btns">' +
      '<button type="button" class="primary" id="btnSave">儲存</button>' +
      '<button type="button" id="btnExport">匯出文字</button>' +
      '<button type="button" id="btnFromSun">自主日詩單匯入</button>' +
      '<button type="button" id="btnToSun">匯出到主日詩單</button>' +
      '<button type="button" id="btnDel">刪除</button></div>' +
      '<div class="msg" id="msg"></div>' +
      '<pre class="export" id="exportPre" hidden></pre></section>' +
      '<section class="card" id="sugCard" hidden><h2>規則建議</h2>' +
      '<div class="btns"><button type="button" class="primary" id="btnSug">產生建議</button></div>' +
      '<div id="sugBox"></div></section>' +
      '<section class="card" id="songsCard" hidden><h2>曲目</h2>' +
      '<div id="songsBox"></div></section>' +
      (kind === "personal_pack"
        ? '<section class="card" id="noteCard" hidden><h2>靈修筆記（本機）</h2>' +
          '<p class="hint">掛在 hymn_id 上，鍵 worship_devotion_notes_v1。不寫入中央庫。</p>' +
          '<label>目前選中的 hymn_id<input id="noteHymn" readonly/></label>' +
          '<label>筆記<textarea id="noteText"></textarea></label>' +
          '<button type="button" id="btnNoteSave">儲存筆記</button></section>'
        : "") +
      '<p class="navline"><a href="worship-set-editor.html">Worship Set 主日詩單</a> · ' +
      '<a href="worship-scene-choir.html">詩班</a> · ' +
      '<a href="worship-scene-group.html">小組／禮儀</a> · ' +
      '<a href="worship-scene-devotion.html">靈修</a> · ' +
      '<a href="worship-feedback-inbox.html">審核池</a></p>';

    function setMsg(t, warn) {
      var el = doc.getElementById("msg");
      if (!el) return;
      el.textContent = t || "";
      el.className = "msg" + (warn ? " warn" : "");
    }

    function ensureData() {
      return S.readySuggest().then(function (pack) {
        linkMap = pack.linkMap;
        vocab = pack.vocab;
        var sel = doc.getElementById("fTheme");
        if (sel && sel.getAttribute("data-filled") !== "1") {
          ((((vocab.dimensions || {}).theme || {}).terms) || []).forEach(function (t) {
            var o = doc.createElement("option");
            o.value = t.id;
            o.textContent = t.zh + " (" + t.id + ")";
            sel.appendChild(o);
          });
          sel.setAttribute("data-filled", "1");
        }
        var tpl = doc.getElementById("fTpl");
        if (tpl && tpl.tagName === "SELECT" && tpl.getAttribute("data-filled") !== "1") {
          Sc.TEMPLATES.forEach(function (t) {
            var o = doc.createElement("option");
            o.value = t.id;
            o.textContent = t.zh;
            tpl.appendChild(o);
          });
          tpl.setAttribute("data-filled", "1");
        }
        return pack;
      });
    }

    function renderList() {
      var host = doc.getElementById("list");
      var list = Sc.listScenes(kind);
      if (!list.length) {
        host.innerHTML = "<p class='hint'>尚無。請新建。</p>";
        return;
      }
      host.innerHTML = list
        .map(function (s) {
          var on = current && current.id === s.id ? " active" : "";
          return (
            '<button type="button" class="plan-item' +
            on +
            '" data-id="' +
            esc(s.id) +
            '"><div><strong>' +
            esc(s.title || s.date || s.id) +
            "</strong><br><span>" +
            esc(s.date) +
            " · " +
            (s.songs || []).length +
            " 首</span></div></button>"
          );
        })
        .join("");
      host.querySelectorAll("[data-id]").forEach(function (btn) {
        btn.addEventListener("click", function () {
          select(btn.getAttribute("data-id"));
        });
      });
    }

    function fill() {
      var show = !!current;
      doc.getElementById("editCard").hidden = !show;
      doc.getElementById("sugCard").hidden = !show;
      doc.getElementById("songsCard").hidden = !show;
      var nc = doc.getElementById("noteCard");
      if (nc) nc.hidden = !show;
      if (!current) return;
      doc.getElementById("fTitle").value = current.title || "";
      doc.getElementById("fDate").value = current.date || "";
      doc.getElementById("fSeason").value = current.season || "";
      doc.getElementById("fTheme").value = current.theme_term_id || "";
      var tpl = doc.getElementById("fTpl");
      if (tpl) tpl.value = current.liturgy_template || "";
      doc.getElementById("fNotes").value = current.notes || "";
      renderSongs();
    }

    function readForm() {
      if (!current) return;
      current.title = doc.getElementById("fTitle").value || "";
      current.date = doc.getElementById("fDate").value || "";
      current.season = doc.getElementById("fSeason").value || "";
      current.theme_term_id = doc.getElementById("fTheme").value || "";
      var tpl = doc.getElementById("fTpl");
      current.liturgy_template = tpl ? tpl.value || "" : "";
      current.notes = doc.getElementById("fNotes").value || "";
    }

    function select(id) {
      current = Sc.getScene(id);
      fill();
      renderList();
    }

    function renderSongs() {
      var host = doc.getElementById("songsBox");
      if (!current) return;
      var songs = current.songs || [];
      if (!songs.length) {
        host.innerHTML = "<p class='hint'>尚未選歌。用建議或稍後手動擴充。</p>";
        return;
      }
      host.innerHTML = songs
        .map(function (s, i) {
          var row = (linkMap || {})[s.hymn_id] || {};
          var links = [];
          if (s.hymn_id) {
            links.push(
              '<a target="_blank" rel="noopener" href="' +
                esc(W.resolveHymnMgmtUrl("ppt_generator.html?ids=" + encodeURIComponent(s.hymn_id) + "&from=playlist")) +
                '">投影</a>'
            );
            if (row.lesson)
              links.push(
                '<a target="_blank" rel="noopener" href="' +
                  esc(W.resolveHymnMgmtUrl(row.lesson)) +
                  '">課文</a>'
              );
            else links.push('<span class="na">課文·尚無</span>');
            if (row.analyze)
              links.push(
                '<a target="_blank" rel="noopener" href="' +
                  esc(W.resolveHymnMgmtUrl(row.analyze)) +
                  '">分析</a>'
              );
            else links.push('<span class="na">分析·尚無</span>');
            if (row.lab)
              links.push(
                '<a target="_blank" rel="noopener" href="' +
                  esc(W.resolveHymnMgmtUrl(row.lab)) +
                  '">Lab</a>'
              );
            else links.push('<span class="na">Lab·尚無</span>');
          }
          return (
            '<div class="suggest-item"><div><strong>' +
            esc(s.title_cache || s.hymn_id || "—") +
            "</strong> <code>" +
            esc(s.hymn_id || "待補") +
            '</code><div class="links">' +
            links.join(" ") +
            '</div></div><div class="btns">' +
            (kind === "personal_pack"
              ? '<button type="button" data-note="' + esc(s.hymn_id) + '">筆記</button>'
              : "") +
            '<button type="button" data-del="' +
            i +
            '">刪</button></div></div>'
          );
        })
        .join("");
      host.querySelectorAll("[data-del]").forEach(function (btn) {
        btn.addEventListener("click", function () {
          current.songs.splice(+btn.getAttribute("data-del"), 1);
          Sc.saveScene(current);
          renderSongs();
        });
      });
      host.querySelectorAll("[data-note]").forEach(function (btn) {
        btn.addEventListener("click", function () {
          var hid = btn.getAttribute("data-note");
          doc.getElementById("noteHymn").value = hid;
          doc.getElementById("noteText").value = Sc.getNote(hid);
        });
      });
    }

    function addHymn(hid) {
      if (!current || !hid) return;
      var row = (linkMap || {})[hid] || {};
      current.songs = current.songs || [];
      if (
        current.songs.some(function (s) {
          return s.hymn_id === hid;
        })
      ) {
        setMsg("已在列表中", true);
        return;
      }
      current.songs.push(
        Sc.normalizeSong(
          {
            hymn_id: hid,
            title_cache: row.title_zh || hid,
            slot: "其他"
          },
          current.songs.length
        )
      );
      Sc.saveScene(current);
      renderSongs();
      renderList();
      setMsg("已加入 " + hid);
    }

    function runSuggest() {
      if (!current) return;
      readForm();
      var tpl = Sc.TEMPLATES.filter(function (t) {
        return t.id && t.id === current.liturgy_template;
      })[0];
      var theme = current.theme_term_id || (tpl && tpl.theme) || "";
      var exclude = (current.songs || []).map(function (s) {
        return s.hymn_id;
      });
      var rows = S.suggestHymns(linkMap, vocab, {
        season: current.season,
        theme: theme,
        excludeIds: exclude,
        limit: 10
      });
      var box = doc.getElementById("sugBox");
      if (!rows.length) {
        box.innerHTML = "<p class='hint'>無建議（標籤不足或條件過窄）。資料尚無者不進池。</p>";
        return;
      }
      box.innerHTML = rows
        .map(function (r) {
          return (
            '<div class="suggest-item"><div><strong>' +
            esc(r.title_zh) +
            "</strong> <code>" +
            esc(r.hymn_id) +
            "</code>" +
            (r.warnings && r.warnings.length
              ? '<div class="warn-chip">⚠ ' + esc(r.warnings[0]) + "</div>"
              : "") +
            '</div><button type="button" data-add="' +
            esc(r.hymn_id) +
            '">加入</button></div>'
          );
        })
        .join("");
      box.querySelectorAll("[data-add]").forEach(function (btn) {
        btn.addEventListener("click", function () {
          addHymn(btn.getAttribute("data-add"));
          runSuggest();
        });
      });
    }

    doc.getElementById("btnNew").addEventListener("click", function () {
      current = Sc.createScene(kind, {
        title: kind === "rehearsal" ? "詩班練習" : kind === "smallgroup" ? "小組詩歌" : "靈修小包"
      });
      fill();
      renderList();
      setMsg("已新建");
    });
    doc.getElementById("btnSave").addEventListener("click", function () {
      readForm();
      current = Sc.saveScene(current);
      renderList();
      setMsg("已儲存");
    });
    doc.getElementById("btnExport").addEventListener("click", function () {
      readForm();
      var pre = doc.getElementById("exportPre");
      pre.hidden = false;
      pre.textContent = Sc.exportPlain(current);
    });
    doc.getElementById("btnFromSun").addEventListener("click", function () {
      if (!confirm("把目前主日 Worship Set 的詩歌匯入此場景？（可略過已有）")) return;
      var r = Sc.importFromActiveSundayPlan(current);
      if (!r.ok) setMsg("無主日詩單可匯入", true);
      else {
        current = Sc.getScene(current.id);
        fill();
        setMsg("已匯入 " + r.added + " 首");
      }
    });
    doc.getElementById("btnToSun").addEventListener("click", function () {
      if (!confirm("把此場景詩歌追加到目前主日詩單？（需已有主日 plan）")) return;
      readForm();
      Sc.saveScene(current);
      var r = Sc.pushToActiveSundayPlan(current);
      if (!r.ok) setMsg("無主日詩單；請先到 Worship Set 新建", true);
      else setMsg("已追加 " + r.added + " 首到主日 " + r.plan_id);
    });
    doc.getElementById("btnDel").addEventListener("click", function () {
      if (!current || !confirm("刪除此場景？")) return;
      Sc.deleteScene(current.id);
      current = null;
      fill();
      renderList();
    });
    doc.getElementById("btnSug").addEventListener("click", runSuggest);
    var btnNote = doc.getElementById("btnNoteSave");
    if (btnNote) {
      btnNote.addEventListener("click", function () {
        var hid = doc.getElementById("noteHymn").value;
        Sc.setNote(hid, doc.getElementById("noteText").value);
        setMsg("筆記已存（本機）");
      });
    }

    // template → theme helper
    var tplEl = doc.getElementById("fTpl");
    if (tplEl && tplEl.tagName === "SELECT") {
      tplEl.addEventListener("change", function () {
        var t = Sc.TEMPLATES.filter(function (x) {
          return x.id === tplEl.value;
        })[0];
        if (t && t.theme && !doc.getElementById("fTheme").value) {
          doc.getElementById("fTheme").value = t.theme;
        }
      });
    }

    ensureData().then(function () {
      renderList();
      var list = Sc.listScenes(kind);
      if (list[0]) select(list[0].id);
    });
  }

  win.WorshipScenePage = { boot: boot };
})(window, document);

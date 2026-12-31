/* 科目頁「學習資源」：讀 studio/studio_index.js → 有登記的科才載 studio/<科碼>/studio.js。
   資料由 scripts/build_studio.py 產生；file:// 不能 fetch json，所以全部走 <script>。 */
(function () {
  var body = document.body;
  var code = body && body.getAttribute("data-ph-code");
  if (!code || document.getElementById("studio")) return;

  var me = document.currentScript && document.currentScript.src;
  if (!me) return;
  var STUDIO = me.replace(/js\/ph_studio\.js(\?.*)?$/, "studio/");

  function load(src, done) {
    var s = document.createElement("script");
    s.src = src;
    s.onload = done;
    s.onerror = function () {};
    document.head.appendChild(s);
  }

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  load(STUDIO + "studio_index.js?v=" + Date.now(), function () {
    var dir = window.PH_STUDIO_INDEX && window.PH_STUDIO_INDEX[code];
    if (!dir) return;
    load(STUDIO + dir + "/studio.js?v=" + Date.now(), function () {
      var data = window.PH_STUDIO_DATA && window.PH_STUDIO_DATA[code];
      if (data) render(data, STUDIO + dir + "/", window.PH_STUDIO_KINDS || []);
    });
  });

  var CSS =
    ".phs{background:#fff;border:2px solid var(--door,#3b4ba8);border-radius:16px;padding:16px 18px;margin:0 0 16px}" +
    ".phs-head{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px}" +
    ".phs-head h2{margin:0;font-family:'Noto Serif TC','Microsoft JhengHei',serif;font-size:1.35rem;color:var(--door-ink,#27327a)}" +
    ".phs-state{font-size:12px;font-weight:700;padding:2px 10px;border-radius:99px;background:#fef3c7;color:#92400e;border:1px solid #fbbf24}" +
    ".phs-state.ok{background:#d1fae5;color:#065f46;border-color:#34d399}" +
    ".phs-lead{margin:6px 0 12px;font-size:14px;color:#3b3470}" +
    ".phs-grid{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(260px,1fr))}" +
    ".phs-card{border:1.5px solid #d9d4f2;border-radius:14px;padding:10px 12px;background:#fbfaff;min-width:0}" +
    ".phs-card.wide{grid-column:1/-1}" +
    ".phs-card>h3{margin:0 0 6px;font-size:1rem;color:var(--door-ink,#27327a);display:flex;align-items:center;gap:8px}" +
    ".phs-card>h3 i{font-style:normal;font-size:11.5px;background:var(--door,#3b4ba8);color:#fff;border-radius:99px;padding:0 8px}" +
    ".phs-card video,.phs-card img,.phs-card iframe{width:100%;border-radius:10px;border:0;background:#0f172a0d;display:block}" +
    ".phs-card iframe{aspect-ratio:16/9;height:auto}" +
    ".phs-card audio{width:100%}" +
    ".phs-miss{font-size:13px;color:#9a3412;background:#fff7ed;border:1px dashed #fb923c;border-radius:10px;padding:8px 10px}" +
    ".phs-note{font-size:12.5px;color:#5b4fa3;margin:6px 0 0}" +
    ".phs-report{max-height:340px;overflow:auto;border-top:1px solid #e9e5fb;margin-top:6px;padding-top:4px}" +
    ".phs-report h4,.phs-report h5,.phs-report h6{margin:10px 0 4px;color:#4c1d95}" +
    ".phs-fc{display:flex;flex-direction:column;align-items:center;gap:8px}" +
    ".phs-fc button.face{width:100%;min-height:130px;border:2px solid var(--door,#3b4ba8);border-radius:14px;background:#fff;font:inherit;font-size:1.08rem;font-weight:700;color:#1e1b4b;cursor:pointer;padding:14px}" +
    ".phs-fc button.face.back{background:var(--door-soft,#e8ebff);color:var(--door-ink,#27327a)}" +
    ".phs-fc .row{display:flex;gap:8px;align-items:center;flex-wrap:wrap;justify-content:center;font-size:13px;color:#5b4fa3}" +
    ".phs-q{margin:0 0 12px;padding:8px 10px;border-radius:10px;background:#fff;border:1px solid #e9e5fb}" +
    ".phs-q p{margin:0 0 6px;font-weight:700}" +
    ".phs-q label{display:block;font-size:14px;padding:3px 6px;border-radius:8px;cursor:pointer}" +
    ".phs-q label.right{background:#d1fae5}.phs-q label.wrong{background:#ffe4e6}" +
    ".phs-q .ex{display:none;font-size:13px;color:#3b3470;margin:6px 0 0}.phs-q.done .ex{display:block}" +
    ".phs-soon{font-size:13px;color:#5b4fa3;margin:12px 0 0}" +
    ".phs-crew{margin:12px 0 0;border-top:1px dashed #d9d4f2;padding-top:8px}" +
    ".phs-crew summary{cursor:pointer;font-weight:700;color:#6d28d9;font-size:14px}" +
    ".phs-crew ol{margin:8px 0;padding-left:1.3em;font-size:14px}" +
    ".phs-crew table{border-collapse:collapse;font-size:13px;width:100%}" +
    ".phs-crew td,.phs-crew th{border:1px solid #e9e5fb;padding:4px 8px;text-align:left}" +
    ".phs-crew code{background:#f1effd;border-radius:6px;padding:0 5px}" +
    ".phs-crew textarea{width:100%;min-height:120px;margin-top:8px;font:12.5px/1.5 Consolas,monospace;border:1px solid #d9d4f2;border-radius:10px;padding:8px}" +
    ".phs-crew .have{color:#166534;font-weight:700}";

  function fileUrl(base, it) {
    return base + encodeURIComponent(it.file);
  }

  function missHtml(it) {
    return '<p class="phs-miss">這裡找不到「' + esc(it.file) + "」（可能還沒放進資料夾，或雲端版沒有同步這個檔）。" +
      (it.url ? "請用下面的連結開啟。" : "請同工補檔，或在 info.txt 貼網址。") + "</p>";
  }

  function linkHtml(it, text) {
    if (!it.url) return "";
    return '<p class="phs-note"><a href="' + esc(it.url) + '" target="_blank" rel="noopener">' + esc(text) + " ↗</a></p>";
  }

  function mediaCard(it, base) {
    var h = "";
    var k = it.kind;
    if (k === "video") {
      if (it.file) h += '<video controls preload="metadata" src="' + esc(fileUrl(base, it)) + '"></video>';
      else if (it.yt) h += '<button class="btn primary" type="button" data-phs-yt="' + esc(it.yt) + '">▶ 在頁內播放</button><div data-phs-player></div>';
      h += linkHtml(it, it.yt ? "在 YouTube 開啟" : "打開影片");
      if (it.yt && !it.file) h += '<p class="phs-note">本機開啟時 YouTube 有時不准頁內播放，請按上面連結。</p>';
    } else if (k === "audio") {
      if (it.file) h += '<audio controls preload="none" src="' + esc(fileUrl(base, it)) + '"></audio>';
      h += linkHtml(it, it.yt ? "在 YouTube 聽" : "打開聲音");
    } else if (k === "infographic" || k === "mindmap") {
      if (it.file) h += '<a href="' + esc(fileUrl(base, it)) + '" target="_blank" rel="noopener"><img loading="lazy" alt="' + esc(it.label) + '" src="' + esc(fileUrl(base, it)) + '"></a><p class="phs-note">點圖可看大圖。</p>';
      h += linkHtml(it, "打開" + it.label);
    } else if (k === "slides") {
      if (it.file) h += '<p><a class="btn" href="' + esc(fileUrl(base, it)) + '" target="_blank" rel="noopener">' + (it.ext === "pptx" ? "下載簡報（PowerPoint）" : "打開簡報（PDF）") + "</a></p>";
      h += linkHtml(it, "線上簡報");
    } else if (k === "report") {
      if (it.html) h += '<div class="phs-report">' + it.html + "</div>";
      else if (it.file) h += '<p><a class="btn" href="' + esc(fileUrl(base, it)) + '" target="_blank" rel="noopener">打開報告（PDF）</a></p>';
      h += linkHtml(it, "線上報告");
    }
    return h;
  }

  function flashcards(it, box) {
    var cards = it.cards.slice();
    var i = 0, back = false;
    box.innerHTML = '<div class="phs-fc"><button class="face" type="button"></button>' +
      '<div class="row"><button class="btn" type="button" data-a="prev">◀ 上一張</button><span data-a="n"></span>' +
      '<button class="btn" type="button" data-a="next">下一張 ▶</button><button class="btn" type="button" data-a="mix">洗牌</button></div>' +
      '<p class="phs-note">點卡片翻面：正面是問題，背面是答案。</p></div>';
    var face = box.querySelector(".face");
    var n = box.querySelector('[data-a="n"]');
    function show() {
      face.textContent = back ? cards[i].b : cards[i].f;
      face.className = "face" + (back ? " back" : "");
      n.textContent = (i + 1) + " / " + cards.length + (back ? "（答案）" : "");
    }
    face.addEventListener("click", function () { back = !back; show(); });
    box.addEventListener("click", function (e) {
      var a = e.target.getAttribute && e.target.getAttribute("data-a");
      if (a === "prev") { i = (i - 1 + cards.length) % cards.length; back = false; show(); }
      if (a === "next") { i = (i + 1) % cards.length; back = false; show(); }
      if (a === "mix") {
        for (var j = cards.length - 1; j > 0; j--) { var r = Math.floor(Math.random() * (j + 1)); var t = cards[j]; cards[j] = cards[r]; cards[r] = t; }
        i = 0; back = false; show();
      }
    });
    show();
  }

  function quiz(it, box) {
    var h = "";
    it.quiz.forEach(function (q, qi) {
      h += '<div class="phs-q" data-q="' + qi + '"><p>' + (qi + 1) + ". " + esc(q.q) + "</p>";
      q.o.forEach(function (o, oi) {
        h += '<label><input type="radio" name="phsq' + qi + '" value="' + oi + '"> ' + "ABCDEF".charAt(oi) + ". " + esc(o) + "</label>";
      });
      h += '<p class="ex">' + (q.e ? "解說：" + esc(q.e) : "") + "</p></div>";
    });
    h += '<button class="btn primary" type="button" data-a="check">對答案</button> <button class="btn" type="button" data-a="reset">重做</button> <span class="phs-note" data-a="score"></span>';
    box.innerHTML = h;
    box.addEventListener("click", function (e) {
      var a = e.target.getAttribute && e.target.getAttribute("data-a");
      if (a !== "check" && a !== "reset") return;
      var right = 0;
      it.quiz.forEach(function (q, qi) {
        var wrap = box.querySelector('[data-q="' + qi + '"]');
        var labels = wrap.querySelectorAll("label");
        var picked = wrap.querySelector("input:checked");
        for (var j = 0; j < labels.length; j++) labels[j].className = "";
        wrap.className = "phs-q";
        if (a === "reset") { if (picked) picked.checked = false; return; }
        labels[q.a].className = "right";
        if (picked && +picked.value !== q.a) labels[+picked.value].className = "wrong";
        if (picked && +picked.value === q.a) right++;
        wrap.className = "phs-q done";
      });
      box.querySelector('[data-a="score"]').textContent = a === "check" ? "答對 " + right + " / " + it.quiz.length + " 題" : "";
    });
  }

  function datatable(it) {
    var t = it.table;
    var h = '<div class="tablewrap"><table><thead><tr>' + t.head.map(function (c) { return "<th>" + esc(c) + "</th>"; }).join("") + "</tr></thead><tbody>";
    t.rows.forEach(function (r) { h += "<tr>" + r.map(function (c) { return "<td>" + esc(c) + "</td>"; }).join("") + "</tr>"; });
    return h + "</tbody></table></div>";
  }

  function pageText() {
    var opened = [];
    var ds = document.querySelectorAll("details.sec, details.sub:not(#adder), details.q");
    for (var i = 0; i < ds.length; i++) if (!ds[i].open) { ds[i].open = true; opened.push(ds[i]); }
    var parts = [];
    var hero = document.querySelector(".hero");
    if (hero) {
      var h1 = hero.querySelector("h1"), en = hero.querySelector(".en"), lead = hero.querySelector(".lead");
      parts.push((h1 ? h1.innerText : "") + (en ? "（" + en.innerText + "）" : ""));
      if (lead) parts.push(lead.innerText);
    }
    var open = document.getElementById("open");
    if (open) parts.push(open.innerText);
    var secs = document.querySelectorAll("details.sec");
    for (var s = 0; s < secs.length; s++) parts.push("\n" + secs[s].innerText);
    opened.forEach(function (d) { d.open = false; });
    return parts.join("\n").replace(/\n{3,}/g, "\n\n").trim();
  }

  function notebookPack(data) {
    return "【來源】樂以載道 · 科目庫 " + data.code + " " + data.title + "\n" +
      "【狀態】本文由 AI 起草、未經人審；只作為產生學習資源的來源，不是教會定論。\n\n" +
      pageText() + "\n\n" +
      "────────\n（下面這段貼到 NotebookLM Studio 各項的「自訂」欄）\n" +
      "用繁體中文。對象是教會裡第一次學這一科的弟兄姊妹。只用來源裡的內容，不要加入來源沒有的事實；" +
      "引用經文要標書卷章節；不確定的地方寫「待查證」；不要宣稱屬靈權威，也不取代牧者或老師。";
  }

  function reviewPack(data) {
    var lines = [
      "你是聖詩課件的審稿助手。下面是本站科目頁「" + data.code + " " + data.title + "」的正文，以及根據它做的學習資源。",
      "請做三件事：",
      "1. 逐條對照：學習資源有沒有正文沒有的說法、錯誤或過度推論？列成「位置｜問題｜建議改法」。",
      "2. 經文：引用是否標了章節、是否和正文一致；不可自行補經文。",
      "3. 只改有問題的條目，給出修正版 flashcards.csv／quiz.csv（欄位格式不變）。",
      "守則：你的回答只是草稿；不確定就寫「需查證」；不宣稱屬靈權威；不取代牧者或老師。",
      "", "=== 正文 ===", pageText(), "", "=== 學習資源（狀態：" + data.status + "）==="
    ];
    data.items.forEach(function (it) {
      if (it.cards) {
        lines.push("[閃卡 flashcards.csv] 正面,背面");
        it.cards.forEach(function (c) { lines.push(c.f + "," + c.b); });
      } else if (it.quiz) {
        lines.push("[測驗 quiz.csv] 題目,選項A,選項B,選項C,選項D,答案,解說");
        it.quiz.forEach(function (q) { lines.push([q.q].concat(q.o).concat(["ABCDEF".charAt(q.a), q.e]).join(",")); });
      } else if (it.html) {
        var d = document.createElement("div");
        d.innerHTML = it.html;
        lines.push("[報告 report.md]", d.innerText || d.textContent);
      } else if (it.table) {
        lines.push("[資料表 datatable.csv]", it.table.head.join(","));
        it.table.rows.forEach(function (r) { lines.push(r.join(",")); });
      } else {
        lines.push("[" + it.label + "] " + (it.file || it.url) + "（圖片／影音，請人工目視或聆聽檢查）");
      }
      lines.push("");
    });
    return lines.join("\n");
  }

  function copyOut(text, ta, msg) {
    ta.value = text;
    ta.hidden = false;
    function fallback() {
      ta.focus();
      ta.select();
      var ok = false;
      try { ok = document.execCommand("copy"); } catch (e) {}
      msg.textContent = ok ? "已複製。" : "請在下面框內全選（Ctrl+A）再複製（Ctrl+C）。";
    }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(function () { msg.textContent = "已複製。"; }, fallback);
    } else fallback();
  }

  function crewHtml(data, kinds) {
    var have = {};
    data.items.forEach(function (it) { have[it.kind] = true; });
    var rows = kinds.map(function (k) {
      var names = k.ext.map(function (e) { return "<code>" + k.kind + "." + e + "</code>"; }).join(" ");
      return "<tr><td>" + esc(k.label) + "</td><td>" + names + (k.url ? "，或在 info.txt 貼網址" : "") + "</td><td>" +
        (have[k.kind] ? '<span class="have">已放</span>' : "準備中") + "</td></tr>";
    }).join("");
    return '<details class="phs-crew"><summary>同工區：怎樣把媒體放進來？（AI 產出一律先標「待人審」）</summary>' +
      "<ol>" +
      "<li>按「① 複製本科內容」，到 NotebookLM 新增來源（貼上文字），在 Studio 產生影片、音頻、資訊圖等。</li>" +
      "<li>下載後照下表改檔名，放進資料夾 <code>hymn_management/practical_hymnology/studio/" + esc(data.dir) + "/</code>。影片建議放 YouTube，再把網址貼進同資料夾的 <code>info.txt</code>。</li>" +
      "<li>跟 Cursor 說「更新 " + esc(data.code) + " 媒體」：它會檢查檔名、大小、路徑，再更新本頁。</li>" +
      "<li>按「② 匯出給 AI 審稿」，貼給 AI 對照正文找錯；最後由牧者或老師人審，在 info.txt 改 status。</li>" +
      "</ol>" +
      "<table><thead><tr><th>資源</th><th>檔名</th><th>本科</th></tr></thead><tbody>" + rows + "</tbody></table>" +
      '<p class="phs-note">單檔請小於 10 MB（雲端上限）；.mp4、.pdf 不會同步上雲，雲端請用網址。</p>' +
      '<p><button class="btn primary" type="button" data-phs="nb">① 複製本科內容（貼進 NotebookLM）</button> ' +
      '<button class="btn" type="button" data-phs="rv">② 匯出給 AI 審稿</button> <span class="phs-note" data-phs="msg"></span></p>' +
      '<textarea readonly hidden data-phs="out"></textarea></details>';
  }

  function render(data, base, kinds) {
    var style = document.createElement("style");
    style.textContent = CSS;
    document.head.appendChild(style);

    var sec = document.createElement("section");
    sec.className = "phs";
    sec.id = "studio";
    sec.setAttribute("aria-labelledby", "phsT");
    var reviewed = data.status && data.status.indexOf("待") < 0;
    var stateText = data.status + (data.reviewer ? "（" + data.reviewer + (data.date ? " " + data.date : "") + "）" : "");
    var h = '<div class="phs-head"><h2 id="phsT">學習資源 · 看 · 聽 · 練</h2><span class="phs-state' + (reviewed ? " ok" : "") + '">' + esc(stateText) + "</span></div>";
    h += '<p class="phs-lead">同一科的內容，換成圖、聲音、影片和小練習。先挑一樣喜歡的開始就好。' +
      (data.source ? "<br><small>來源：" + esc(data.source) + "</small>" : "") + "</p>";
    if (data.items.length) {
      h += '<div class="phs-grid">' + data.items.map(function (it, i) {
        var wide = it.cards || it.quiz || it.html || it.table;
        return '<div class="phs-card' + (wide ? " wide" : "") + '" data-i="' + i + '"><h3><i>' + esc(it.verb) + "</i>" + esc(it.label) + "</h3><div data-body></div></div>";
      }).join("") + "</div>";
    } else {
      h += '<p class="phs-miss">本科的影片、圖和練習還在準備中。</p>';
    }
    var haveKinds = {};
    data.items.forEach(function (it) { haveKinds[it.kind] = true; });
    var soon = kinds.filter(function (k) { return !haveKinds[k.kind]; }).map(function (k) { return k.label; });
    if (soon.length && data.items.length) h += '<p class="phs-soon">還在準備：' + esc(soon.join("、")) + "</p>";
    h += crewHtml(data, kinds);
    sec.innerHTML = h;

    data.items.forEach(function (it, i) {
      var box = sec.querySelector('[data-i="' + i + '"] [data-body]');
      if (it.cards) flashcards(it, box);
      else if (it.quiz) quiz(it, box);
      else if (it.table) box.innerHTML = datatable(it);
      else box.innerHTML = mediaCard(it, base);
      var media = box.querySelectorAll("video, audio, img");
      for (var m = 0; m < media.length; m++) {
        media[m].addEventListener("error", function () {
          box.innerHTML = missHtml(it) + linkHtml(it, "打開" + it.label);
        });
      }
    });

    sec.addEventListener("click", function (e) {
      var t = e.target;
      var yt = t.getAttribute && t.getAttribute("data-phs-yt");
      if (yt) {
        var box = t.parentNode.querySelector("[data-phs-player]");
        box.innerHTML = '<iframe src="https://www.youtube-nocookie.com/embed/' + encodeURIComponent(yt) +
          '?rel=0" title="影片" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe>';
        t.hidden = true;
        return;
      }
      var act = t.getAttribute && t.getAttribute("data-phs");
      if (act !== "nb" && act !== "rv") return;
      copyOut(act === "nb" ? notebookPack(data) : reviewPack(data),
        sec.querySelector('[data-phs="out"]'), sec.querySelector('[data-phs="msg"]'));
    });

    var anchor = document.getElementById("open");
    if (anchor && anchor.parentNode) anchor.parentNode.insertBefore(sec, anchor.nextSibling);
    else {
      var tools = document.querySelector(".tools");
      if (tools && tools.parentNode) tools.parentNode.insertBefore(sec, tools);
      else (document.querySelector(".wrap") || body).appendChild(sec);
    }
  }
})();

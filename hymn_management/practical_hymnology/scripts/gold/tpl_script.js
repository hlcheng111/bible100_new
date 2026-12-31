(function () {
  var KEY = "bible100_ph_disc_state_v1";
  var CODE = "__CODE__";
  var secs = Array.prototype.slice.call(document.querySelectorAll("details.sec"));
  var links = Array.prototype.slice.call(document.querySelectorAll(".rail a[data-s]"));
  var bar = document.getElementById("bar");
  var barText = document.getElementById("barText");
  var seen = {};

  function load() {
    try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; }
  }
  function save(state) {
    try { localStorage.setItem(KEY, JSON.stringify(state)); return true; } catch (e) { return false; }
  }

  var state = load();
  state.visited = state.visited || [];
  state.notes = state.notes || {};
  state.custom = state.custom || {};
  state.ui = state.ui || {};
  state.lastVisited = CODE;
  if (state.visited.indexOf(CODE) < 0) state.visited.push(CODE);
  save(state);

  function updateProgress() {
    var n = Object.keys(seen).length;
    bar.style.width = (n / secs.length * 100) + "%";
    barText.textContent = "已讀 " + n + " / " + secs.length;
  }

  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        var id = en.target.id;
        seen[id] = true;
        links.forEach(function (a) { a.classList.toggle("on", a.getAttribute("data-s") === id); });
        updateProgress();
      });
    }, { rootMargin: "-20% 0px -60% 0px" });
    secs.forEach(function (s) { io.observe(s); });
  }

  links.forEach(function (a) {
    a.addEventListener("click", function () {
      var t = document.getElementById(a.getAttribute("data-s"));
      if (t) t.open = true;
    });
  });

  document.getElementById("expandAll").addEventListener("click", function () {
    Array.prototype.slice.call(document.querySelectorAll("details.sec, details.sub")).forEach(function (s) { s.open = true; });
  });
  document.getElementById("collapseAll").addEventListener("click", function () {
    Array.prototype.slice.call(document.querySelectorAll("details.sec, details.sub")).forEach(function (s) { s.open = false; });
  });

  var tip = document.getElementById("tip");
  if (state.ui.tipClosed) tip.style.display = "none";
  document.getElementById("tipClose").addEventListener("click", function () {
    tip.style.display = "none";
    var s = load(); s.ui = s.ui || {}; s.ui.tipClosed = true; save(s);
  });

  Array.prototype.slice.call(document.querySelectorAll("textarea[data-note]")).forEach(function (ta) {
    var k = CODE + ":" + ta.getAttribute("data-note");
    var tag = document.getElementById("saved" + ta.getAttribute("data-note"));
    ta.value = state.notes[k] || "";
    var timer;
    ta.addEventListener("input", function () {
      clearTimeout(timer);
      timer = setTimeout(function () {
        var s = load();
        s.notes = s.notes || {};
        s.notes[k] = ta.value;
        tag.textContent = save(s) ? "已存在本機" : "此瀏覽器無法儲存";
      }, 400);
    });
  });

  function ytId(u) {
    var m = String(u || "").match(/(?:youtu\.be\/|[?&]v=|\/embed\/)([A-Za-z0-9_-]{11})/);
    return m ? m[1] : "";
  }
  function playVideo(host, id) {
    host.innerHTML = "";
    var f = document.createElement("iframe");
    f.src = "https://www.youtube-nocookie.com/embed/" + id;
    f.title = "YouTube 影片";
    f.allow = "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture";
    f.setAttribute("allowfullscreen", "");
    host.appendChild(f);
  }
  document.addEventListener("click", function (ev) {
    var b = ev.target.closest ? ev.target.closest("[data-yt]") : null;
    if (!b) return;
    var host = b.closest(".win, .res, li, .sub-in");
    var p = host ? host.querySelector("[data-player]") : null;
    if (!p) p = document.querySelector("[data-player]");
    playVideo(p, b.getAttribute("data-yt"));
  });

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  var TYPES = { internal: "站內課件", external: "站外資料", teach: "教學網站", media: "媒體", file: "可下載課件" };
  var cList = document.getElementById("cList");
  var cOut = document.getElementById("cOut");
  var cMsg = document.getElementById("cMsg");

  function items() { return (load().custom || {})[CODE] || []; }
  function setItems(arr) {
    var s = load(); s.custom = s.custom || {}; s.custom[CODE] = arr; return save(s);
  }
  function renderCustom() {
    var arr = items();
    cList.innerHTML = "";
    if (!arr.length) { cList.innerHTML = "<li style='color:#5b4fa3'>還沒有。填上面的表單試試。</li>"; return; }
    arr.forEach(function (it, i) {
      var li = document.createElement("li");
      var id = ytId(it.url);
      li.innerHTML = "<b>[" + esc(TYPES[it.type] || it.type) + "]</b> <a href='" + esc(it.url) + "' target='_blank' rel='noopener'>" + esc(it.title) +
        "</a> <span class='ev l3'>" + esc(it.status) + "</span>" + (it.note ? " — " + esc(it.note) : "") +
        (id ? " <button class='vbtn' type='button' data-yt='" + esc(id) + "'>▶ 播放</button>" : "") +
        " <button class='vbtn' type='button' data-del='" + i + "' style='background:#64748b'>刪除</button>";
      cList.appendChild(li);
    });
    if (!cList.querySelector("[data-player]")) {
      var pl = document.createElement("div"); pl.className = "player"; pl.setAttribute("data-player", "");
      cList.parentNode.insertBefore(pl, cList.nextSibling);
    }
  }
  cList.addEventListener("click", function (ev) {
    var d = ev.target.getAttribute && ev.target.getAttribute("data-del");
    if (d === null || d === undefined) return;
    var arr = items(); arr.splice(parseInt(d, 10), 1); setItems(arr); renderCustom();
  });
  document.getElementById("cAdd").addEventListener("click", function () {
    var title = document.getElementById("cTitle").value.trim();
    var url = document.getElementById("cUrl").value.trim();
    if (!title) { cMsg.style.color = "#b91c1c"; cMsg.textContent = "請填標題"; return; }
    if (!/^https?:\/\//i.test(url)) { cMsg.style.color = "#b91c1c"; cMsg.textContent = "網址要以 http:// 或 https:// 開頭"; return; }
    var arr = items();
    arr.push({
      code: CODE, type: document.getElementById("cType").value, title: title, url: url,
      status: document.getElementById("cStatus").value, note: document.getElementById("cNote").value.trim(),
      added: new Date().toISOString().slice(0, 10)
    });
    cMsg.style.color = "#166534";
    cMsg.textContent = setItems(arr) ? "已加入（只存在本機）" : "此瀏覽器無法儲存";
    document.getElementById("cTitle").value = ""; document.getElementById("cUrl").value = ""; document.getElementById("cNote").value = "";
    renderCustom();
  });
  function copyText(t) {
    cOut.value = t;
    cOut.select();
    var ok = false;
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) { navigator.clipboard.writeText(t); ok = true; }
      else { ok = document.execCommand("copy"); }
    } catch (e) { ok = false; }
    cMsg.style.color = "#166534";
    cMsg.textContent = ok ? "已複製" : "請手動全選下方文字複製";
  }
  document.getElementById("cCopyJson").addEventListener("click", function () {
    copyText(JSON.stringify(items(), null, 2));
  });
  document.getElementById("cCopyHtml").addEventListener("click", function () {
    copyText(items().map(function (it) {
      return "<li><a href=\"" + esc(it.url) + "\" target=\"_blank\" rel=\"noopener\">" + esc(it.title) + "</a> <span class=\"ev l3\">" + esc(it.status) + "</span>" + (it.note ? " — " + esc(it.note) : "") + "</li>";
    }).join("\n"));
  });
  document.getElementById("cClear").addEventListener("click", function () {
    if (items().length && !window.confirm("清空你補的全部資料？")) return;
    setItems([]); renderCustom(); cOut.value = "";
  });
  renderCustom();

__GAME__
  var game = document.getElementById("game");
  var gMsg = document.getElementById("gMsg");
  function buildGame() {
    game.innerHTML = "";
    gMsg.textContent = "";
    PAIRS.forEach(function (p, i) {
      var row = document.createElement("div"); row.className = "row";
      var sel = "<select data-g='" + i + "' aria-label='" + esc(p.q) + "'><option value=''>選一個…</option>" +
        OPTS.map(function (o) { return "<option>" + o + "</option>"; }).join("") + "</select>";
      row.innerHTML = "<span>" + esc(p.q) + "</span>" + sel + "<span class='mark'></span>";
      game.appendChild(row);
    });
  }
  document.getElementById("gCheck").addEventListener("click", function () {
    var right = 0, done = 0;
    Array.prototype.slice.call(game.querySelectorAll(".row")).forEach(function (row, i) {
      var v = row.querySelector("select").value;
      row.classList.remove("ok", "no");
      var m = row.querySelector(".mark");
      if (!v) { m.textContent = ""; return; }
      done++;
      if (v === PAIRS[i].a) { row.classList.add("ok"); m.textContent = "✓"; right++; }
      else { row.classList.add("no"); m.textContent = "✗"; }
    });
    gMsg.textContent = done < PAIRS.length ? "還有 " + (PAIRS.length - done) + " 題沒選。" : "答對 " + right + " / " + PAIRS.length + (right === PAIRS.length ? "，很好！" : "。紅色的再想想，可回 4.1 對照表。");
  });
  document.getElementById("gReset").addEventListener("click", buildGame);
  buildGame();
})();
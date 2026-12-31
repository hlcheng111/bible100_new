/**
 * Unit 五 Tab 工作桌：Lesson｜Pit｜Exercises｜TH Lab｜Related
 * 適配 unitXX.json（lesson.body / known_pitfalls / exercises）
 * file:// 依賴 *-embed.js
 */
(function (global) {
  "use strict";

  var TH_DEFAULT = {
    unit01: { id: "TH-03", file: "labs/hymnology/th03_term_cards.html" },
    unit02: { id: "TH-09", file: "labs/hymnology/th09_psalm_canticle_compare.html" },
    unit03: { id: "TH-10", file: "labs/hymnology/th10_chant_latin_themes.html" },
    unit04: { id: "TH-11", file: "labs/hymnology/th11_metrical_reformation.html" },
    unit05: { id: "TH-12", file: "labs/hymnology/th12_watts_wesley_golden_age.html" },
    unit06: { id: "TH-13", file: "labs/hymnology/th13_evangelical_revival_hymnody.html" },
    unit07: { id: "TH-07", file: "labs/hymnology/th07_translation_tradeoff.html" },
    unit08: { id: "Unit08-bridge", file: "labs/music/u08_a015_satb_bridge.html" },
    unit09: { id: "TH-08", file: "labs/hymnology/th08_theology_assumption_probe.html" },
    unit10: { id: "TH-04", file: "labs/hymnology/th04_hymnal_selection_weights.html" },
    unit11: { id: "TH-05", file: "labs/hymnology/th05_liturgical_season_board.html" },
    unit12: { id: "TH-06", file: "labs/hymnology/th06_controversy_multiperspective.html" }
  };

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function slugify(t) {
    return String(t || "")
      .replace(/^\s*§+\s*/, "")
      .replace(/[^\w\u4e00-\u9fff]+/g, "-")
      .replace(/^-|-$/g, "")
      .slice(0, 48) || "sec";
  }

  /** 抽出尾端 {#stable-id}；回 { text, id } */
  function splitExplicitId(raw) {
    var s = String(raw || "");
    var m = /\s*\{#([A-Za-z0-9_-]+)\}\s*$/.exec(s);
    if (!m) return { text: s, id: "" };
    return { text: s.replace(/\s*\{#([A-Za-z0-9_-]+)\}\s*$/, "").trim(), id: m[1] };
  }

  function termAnchorFromId(termId) {
    return String(termId || "")
      .replace(/^term_/, "term-")
      .replace(/_/g, "-");
  }

  /** 第 2 課三張分析圖改成真正的字，窄欄不會被縮成看不清的圖。 */
  function unit02FigureHtml(src, alt) {
    var s = String(src || "");
    if (/unit02_three_layers\.svg$/.test(s)) {
      return (
        '<div class="fig-board" role="img" aria-label="' + esc(alt) + '">' +
        '<div class="fig-3">' +
        '<div class="fig-cell c1"><p class="fig-k">第一層</p><p class="fig-h">文類</p><p>這首詩是哪一種口氣？</p><p class="fig-e">例：詩篇 13 是向神哭訴</p></div>' +
        '<div class="fig-cell c2"><p class="fig-k">第二層</p><p class="fig-h">舊約崇拜使用</p><p>古時候在什麼場合讀或唱？</p><p class="fig-e">例：詩篇 120–134 多標為上行之詩</p></div>' +
        '<div class="fig-cell c3"><p class="fig-k">第三層</p><p class="fig-h">新約引用／詠唱</p><p>新約怎樣引用、怎樣唱？</p><p class="fig-e">例：使徒行傳 4:25–26 引用詩篇 2</p></div>' +
        "</div>" +
        '<p class="fig-note">三個層次是三個不同的問題，要一個一個分開問。</p></div>'
      );
    }
    if (/unit02_psalm_books\.svg$/.test(s)) {
      return (
        '<div class="fig-board" role="img" aria-label="' + esc(alt) + '">' +
        '<p class="fig-note">詩篇 150 篇，分成五卷（寬度約略照篇數）</p>' +
        '<div class="fig-books">' +
        '<div class="fig-cell c1" style="flex:41"><p class="fig-h">卷一</p><p>1–41</p></div>' +
        '<div class="fig-cell c2" style="flex:31"><p class="fig-h">卷二</p><p>42–72</p></div>' +
        '<div class="fig-cell c3" style="flex:17"><p class="fig-h">卷三</p><p>73–89</p></div>' +
        '<div class="fig-cell c4" style="flex:17"><p class="fig-h">卷四</p><p>90–106</p></div>' +
        '<div class="fig-cell c5" style="flex:44"><p class="fig-h">卷五</p><p>107–150</p></div>' +
        "</div>" +
        '<p class="fig-note">146–150 篇都以「哈利路亞」開頭和結尾。分卷依常見標示，譯本或略有差異。</p></div>'
      );
    }
    if (/unit02_four_terms\.svg$/.test(s)) {
      return (
        '<div class="fig-board" role="img" aria-label="' + esc(alt) + '">' +
        '<div class="fig-2">' +
        '<div class="fig-group g1"><p class="fig-k">聖經裡本來就有的</p>' +
        '<div class="fig-pair"><div class="fig-cell c1"><p class="fig-h">詩篇</p><p class="fig-e">Psalms · 可唱、可禱的詩集</p></div>' +
        '<div class="fig-cell c2"><p class="fig-h">聖經頌歌</p><p class="fig-e">Canticle · 例：尊主頌</p></div></div></div>' +
        '<div class="fig-group g2"><p class="fig-k">後世教會寫的、改寫的</p>' +
        '<div class="fig-pair"><div class="fig-cell c3"><p class="fig-h">韻文詩篇</p><p class="fig-e">把詩篇改成可唱的詩 · Unit04</p></div>' +
        '<div class="fig-cell c5"><p class="fig-h">聖詩</p><p class="fig-e">hymn · 為會眾歌唱而寫</p></div></div></div>' +
        "</div>" +
        '<p class="fig-note">同一條敬拜傳統，左右兩邊不是同一種東西。</p></div>'
      );
    }
    return "";
  }

  /** 四片鏡：資料來自 unit.lens_board（JSON），不再寫死任何一首歌 */
  function lensBoardHtml(lb) {
    if (!lb || !lb.lenses || lb.lenses.length < 1) return "";
    var cards = lb.lenses.map(function (ln, idx) {
      return (
        '<article class="lens c' + (idx + 1) + '">' +
        '<p class="lens-k">' + esc(ln.k || "") + "</p>" +
        '<p class="lens-q">' + esc(ln.q || "") + "</p>" +
        '<p class="lens-ex">' + esc(ln.ex || "") + "</p>" +
        (ln.where ? '<p class="lens-where">' + esc(ln.where) + "</p>" : "") +
        "</article>"
      );
    });
    return (
      '<div class="lens-board" role="group" aria-label="' + esc(lb.aria || lb.title || "四片鏡") + '">' +
      '<div class="lens-song">' +
      '<p class="lens-song-k">' + esc(lb.kicker || "同一首歌，穿過四片鏡") + "</p>" +
      '<p class="lens-song-t">' + esc(lb.title || "") + "</p>" +
      (lb.sub ? '<p class="lens-song-s">' + esc(lb.sub) + "</p>" : "") +
      "</div>" +
      '<div class="lens-grid">' + cards.join("") + "</div></div>"
    );
  }

  function mdToHtml(md, withAnchors, ctx) {
    var text = String(md || "").replace(/\r\n/g, "\n");
    var lines = text.split("\n");
    var out = [];
    var i = 0;
    var inUl = false;
    var inOl = false;
    var inTable = false;
    var toc = [];

    function closeLists() {
      if (inUl) { out.push("</ul>"); inUl = false; }
      if (inOl) { out.push("</ol>"); inOl = false; }
    }
    function closeTable() {
      if (inTable) { out.push("</tbody></table>"); inTable = false; }
    }
    function inline(s) {
      s = esc(s);
      s = s.replace(/`([^`]+)`/g, "<code>$1</code>");
      s = s.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
      s = s.replace(/\*([^*]+)\*/g, "<em>$1</em>");
      /* [文字](https://…) 外站新分頁；[文字](../x.html) 站內只換右欄 */
      s = s.replace(
        /\[([^\]]+)\]\((https?:\/\/[^)\s]+)\)/g,
        '<a class="u-ext" href="$2" target="_blank" rel="noopener noreferrer">$1</a>'
      );
      s = s.replace(
        /\[([^\]]+)\]\((\.\.?\/[^)\s]+)\)/g,
        '<a class="u-int" data-b100-nav="content" href="$2">$1</a>'
      );
      return s;
    }

    while (i < lines.length) {
      var line = lines[i];
      var trimmed = line.trim();

      if (/^\|/.test(trimmed) && trimmed.indexOf("|") !== trimmed.lastIndexOf("|")) {
        closeLists();
        var cells = trimmed.replace(/^\|/, "").replace(/\|$/, "").split("|").map(function (c) {
          return c.trim();
        });
        var isSep = cells.every(function (c) { return /^:?-+:?$/.test(c) || c === ""; });
        if (!inTable) {
          out.push('<table class="u-md-table"><thead><tr>');
          cells.forEach(function (c) {
            var h = splitExplicitId(c);
            out.push("<th>" + inline(h.text) + "</th>");
          });
          out.push("</tr></thead><tbody>");
          inTable = true;
          i += 1;
          if (i < lines.length && /^\|/.test(lines[i].trim())) {
            var next = lines[i].trim().replace(/^\|/, "").replace(/\|$/, "").split("|");
            if (next.every(function (c) { return /^:?-+:?$/.test(c.trim()) || c.trim() === ""; })) {
              i += 1;
            }
          }
          continue;
        }
        if (isSep) { i += 1; continue; }
        var rowId = "";
        var cellHtml = [];
        cells.forEach(function (c, idx) {
          var parts = splitExplicitId(c);
          if (idx === 0 && parts.id) rowId = parts.id;
          cellHtml.push("<td>" + inline(parts.text) + "</td>");
        });
        out.push(rowId ? '<tr id="' + esc(rowId) + '">' : "<tr>");
        out.push(cellHtml.join(""));
        out.push("</tr>");
        i += 1;
        continue;
      } else {
        closeTable();
      }

      if (/^---+$/.test(trimmed)) {
        closeLists();
        out.push("<hr />");
        i += 1;
        continue;
      }
      /* > 引用框：「本節你會學到」「重點」「小提醒」各一種色 */
      if (/^>\s?/.test(trimmed)) {
        closeLists();
        var bq = [];
        while (i < lines.length && /^>\s?/.test(lines[i].trim())) {
          bq.push(lines[i].trim().replace(/^>\s?/, ""));
          i += 1;
        }
        var bqFirst = bq[0] || "";
        var bqCls = "u-bq";
        if (/^\*\*本節你會學到/.test(bqFirst)) bqCls += " u-learn";
        else if (/^\*\*(重點|一句話)/.test(bqFirst)) bqCls += " u-key";
        else if (/^\*\*(小提醒|請注意|不要這樣)/.test(bqFirst)) bqCls += " u-warn";
        var tagM = /^\*\*(本節你會學到|重點一句|重點|一句話|小提醒|請注意|不要這樣用|不要這樣)\*\*\s*(.*)$/.exec(bqFirst);
        if (tagM) {
          var bodyBits = [];
          if (tagM[2]) bodyBits.push(tagM[2]);
          for (var bi = 1; bi < bq.length; bi++) bodyBits.push(bq[bi]);
          out.push(
            '<blockquote class="' + bqCls + '">' +
            '<span class="u-bq-tag">' + esc(tagM[1]) + "</span>" +
            '<span class="u-bq-body">' + bodyBits.map(inline).join("<br />") + "</span>" +
            "</blockquote>"
          );
        } else {
          out.push(
            '<blockquote class="' + bqCls + '">' + bq.map(inline).join("<br />") + "</blockquote>"
          );
        }
        continue;
      }
      if (trimmed === "!lenses") {
        closeLists();
        /* 資料只讀 unit.lens_board；缺資料就不畫（門禁會報錯），絕不借用別課的歌 */
        var lensHtml = lensBoardHtml(ctx && ctx.lens_board);
        if (lensHtml) out.push(lensHtml);
        i += 1;
        continue;
      }
      var syHead = /^!syhead\[([^\]]+)\]$/.exec(trimmed);
      if (syHead) {
        closeLists();
        out.push('<div class="metre-diagram" role="img" aria-label="' + esc(syHead[1]) + '">');
        out.push('<p class="fig-k">' + esc(syHead[1]) + "</p>");
        i += 1;
        continue;
      }
      var syRow = /^!sy\[(\d+)\|(\d+)\|([^\]]+)\]$/.exec(trimmed);
      if (syRow) {
        var nCell = parseInt(syRow[2], 10) || 0;
        var cells = "";
        for (var sc = 0; sc < nCell; sc++) cells += '<span class="metre-cell"></span>';
        out.push(
          '<div class="metre-row"><span class="metre-n">句' + esc(syRow[1]) + "</span>" +
          '<div class="metre-cells" aria-label="' + esc(syRow[2]) + ' 個音節">' + cells + "</div>" +
          '<span class="metre-sample">' + esc(syRow[3]) + "</span></div>"
        );
        i += 1;
        continue;
      }
      if (trimmed === "!syend") {
        out.push('<p class="fig-note">每一格是一個音節。這不是五線譜，也不是拍號。暫無已授權譜圖。</p>');
        out.push('<p class="metre-use"><strong>格律的用處。</strong>同一首詩的每一節都用同樣的句長，會眾才換得了氣、唱得齊。看到 8.8.8.8，就可以核對歌詞的音節和旋律的樂句對不對得上。</p></div>');
        i += 1;
        continue;
      }
      /* !video[標題](https://…)：放在該節內。file:// 只給連結，不教人改開本機網址。 */
      var vidM = /^!video\[([^\]]*)\]\((https?:\/\/[^)\s]+)\)$/.exec(trimmed);
      if (vidM) {
        closeLists();
        var vLabel = vidM[1];
        var vUrl = vidM[2];
        var vId = youtubeIdFromUrl(vUrl);
        out.push('<aside class="u-video" aria-label="' + esc(vLabel || "影片") + '">');
        out.push("<h3>" + esc(vLabel || "影片") + "</h3>");
        if (vId && global.location && global.location.protocol !== "file:") {
          out.push(
            '<div class="yt-embed-wrap"><iframe class="yt-embed" title="' +
              esc(vLabel || "影片") +
              '" src="https://www.youtube-nocookie.com/embed/' +
              esc(vId) +
              '?rel=0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen loading="lazy" referrerpolicy="strict-origin-when-cross-origin"></iframe></div>'
          );
          out.push("<p class='media-note'>播放器在這一節。若沒有畫面，用下面的視窗；看完關掉那個視窗，這一課還在。</p>");
        } else {
          out.push("<p class='media-note'>用檔案打開時，播放器放不進這一頁。譜圖也尚未放入。請另開視窗看影片，看完關掉視窗，這一課還在。</p>");
        }
        out.push(
          '<p class="cta-row"><a class="btn-ghost btn-quiet" href="' +
            esc(vUrl) +
            '" target="_blank" rel="noopener noreferrer">另開視窗看影片</a></p>'
        );
        out.push("</aside>");
        i += 1;
        continue;
      }
      /* ![圖說](相對路徑) → 圖例 */
      var imgM = /^!\[([^\]]*)\]\(([^)\s]+)\)$/.exec(trimmed);
      if (imgM && /^(\.\.?\/|assets\/)/.test(imgM[2])) {
        closeLists();
        var figHtml = unit02FigureHtml(imgM[2], imgM[1]);
        if (figHtml) out.push(figHtml);
        else {
          out.push(
            '<figure class="u-fig"><img src="' + esc(imgM[2]) + '" alt="' + esc(imgM[1]) +
              '" loading="lazy" /><figcaption>' + esc(imgM[1]) + "</figcaption></figure>"
          );
        }
        i += 1;
        continue;
      }
      var hm = /^(#{1,3})\s+(.+)$/.exec(trimmed);
      if (hm) {
        closeLists();
        var lvl = hm[1].length;
        var splitH = splitExplicitId(hm[2]);
        var rawTitle = splitH.text;
        var id =
          splitH.id ||
          "u-h-" + slugify(rawTitle) + "-" + toc.length;
        var tocTitle = rawTitle;
        var enHtml = "";
        var look = i + 1;
        while (look < lines.length && !lines[look].trim()) look += 1;
        var enM = look < lines.length
          ? /^\*([A-Za-z][A-Za-z0-9 ,.'’():\/\-—]+)\*$/.exec(lines[look].trim())
          : null;
        if (enM) {
          enHtml = ' <span class="en">· ' + esc(enM[1]) + "</span>";
          i = look;
        }
        if (withAnchors && lvl <= 2) toc.push({ id: id, text: tocTitle, lvl: lvl });
        out.push("<h" + lvl + " id=\"" + esc(id) + "\">" + inline(rawTitle) + enHtml + "</h" + lvl + ">");
        i += 1;
        continue;
      }
      if (/^[-*]\s+/.test(trimmed)) {
        closeTable();
        if (inOl) { out.push("</ol>"); inOl = false; }
        if (!inUl) { out.push("<ul>"); inUl = true; }
        out.push("<li>" + inline(trimmed.replace(/^[-*]\s+/, "")) + "</li>");
        i += 1;
        continue;
      }
      if (/^\d+\.\s+/.test(trimmed)) {
        closeTable();
        if (inUl) { out.push("</ul>"); inUl = false; }
        if (!inOl) { out.push("<ol>"); inOl = true; }
        out.push("<li>" + inline(trimmed.replace(/^\d+\.\s+/, "")) + "</li>");
        i += 1;
        continue;
      }
      if (!trimmed) {
        closeLists();
        i += 1;
        continue;
      }
      closeLists();
      var pSplit = splitExplicitId(trimmed);
      if (pSplit.id) {
        out.push(
          '<p id="' + esc(pSplit.id) + '">' + inline(pSplit.text) + "</p>"
        );
      } else {
        out.push("<p>" + inline(trimmed) + "</p>");
      }
      i += 1;
    }
    closeLists();
    closeTable();
    return { html: out.join("\n"), toc: toc };
  }

  function normalizeObjective(o) {
    if (o == null) return null;
    if (typeof o === "string") return { text: o, goto: "", terms: [], cross_links: [] };
    return {
      text: o.text || o.label || "",
      goto: o.goto || "",
      goto_label: o.goto_label || "",
      terms: o.terms || [],
      cross_links: o.cross_links || []
    };
  }

  function renderTodayPath(tp) {
    if (!tp || typeof tp !== "object") return "";
    var steps = tp.steps || [];
    var parts = ['<aside class="today-card" id="today-path" aria-label="今天三步走">'];
    parts.push('<p class="card-kicker">' + esc(tp.kicker || "迎新 · 進課室") + "</p>");
    if (tp.where) {
      parts.push("<p class='today-where'><strong>" + esc(tp.where) + "</strong></p>");
    }
    if (tp.one_liner) {
      parts.push(
        "<p class='today-one'><span class='tag'>這堂課在看什麼</span> " +
          esc(tp.one_liner) +
          "</p>"
      );
    }
    if (steps.length) {
      parts.push('<ol class="today-steps">');
      steps.forEach(function (s, i) {
        var n = s.n || i + 1;
        parts.push("<li>");
        parts.push(
          "<p class='today-step-title'><span class='today-n'>" +
            esc(String(n)) +
            "</span> " +
            esc(s.title || "步驟") +
            "</p>"
        );
        if (s.text) parts.push("<p class='today-step-text'>" + esc(s.text) + "</p>");
        var act = s.action || {};
        if (act.kind === "scroll" && act.target) {
          parts.push(
            '<p class="cta-row"><a class="btn-primary" href="#' +
              esc(act.target) +
              '" data-u-obj-goto="' +
              esc(act.target) +
              '">' +
              esc(act.label || "去做這步") +
              "</a></p>"
          );
        } else if (act.kind === "tab" && act.target) {
          parts.push(
            '<p class="cta-row"><a class="btn-primary" href="#tab-' +
              esc(act.target) +
              '" data-u-goto-tab="' +
              esc(act.target) +
              '">' +
              esc(act.label || "去做這步") +
              "</a></p>"
          );
        } else if (act.kind === "link" && act.href) {
          parts.push(
            '<p class="cta-row"><a class="btn-primary" data-b100-nav="content" href="' +
              esc(act.href) +
              '">' +
              esc(act.label || "打開") +
              "</a></p>"
          );
        }
        parts.push("</li>");
      });
      parts.push("</ol>");
    }
    var notToday = tp.not_today || [];
    if (notToday.length) {
      parts.push(
        "<p class='today-not'><span class='tag'>今天不必</span> " +
          esc(notToday.join(" · ")) +
          "</p>"
      );
    }
    if (tp.teacher_note) {
      parts.push(
        "<details class='today-teacher'><summary>給老師／進階（方案與邊界）</summary>" +
          "<p>" +
          esc(tp.teacher_note) +
          "</p></details>"
      );
    }
    parts.push("</aside>");
    return parts.join("");
  }

  function renderObjectives(list) {
    var objs = list || [];
    if (!objs.length) return "<p class='muted'>（無）</p>";
    var html = ['<ul class="obj-list">'];
    objs.forEach(function (raw, idx) {
      var o = normalizeObjective(raw);
      if (!o || !o.text) return;
      html.push('<li class="obj-item">');
      html.push('<p class="obj-text">' + esc(o.text) + "</p>");
      if (o.goto) {
        html.push(
          '<p class="obj-actions"><a class="obj-goto" href="#' +
            esc(o.goto) +
            '" data-u-obj-goto="' +
            esc(o.goto) +
            '">' +
            esc(o.goto_label || ("跳到 § · " + o.goto)) +
            "</a></p>"
        );
      }
      var chips = o.terms || [];
      if (chips.length) {
        html.push('<p class="term-chips" aria-label="本目標關鍵術語">');
        chips.forEach(function (t) {
          var tid = typeof t === "string" ? t : t.term_id || t.id || "";
          var label =
            typeof t === "string"
              ? t
              : t.label || t.term || tid;
          var anc =
            (typeof t === "object" && t.anchor) || termAnchorFromId(tid);
          if (!anc) return;
          html.push(
            '<a class="term-chip" href="#' +
              esc(anc) +
              '" data-u-term-chip="' +
              esc(anc) +
              '" data-term-id="' +
              esc(tid) +
              '">' +
              esc(label) +
              "</a>"
          );
        });
        html.push("</p>");
      }
      var xlinks = o.cross_links || [];
      if (xlinks.length) {
        html.push('<p class="obj-cross">');
        xlinks.forEach(function (x) {
          var href = x.href || "";
          var kind = x.kind || "";
          var lab = x.label || href;
          if (kind === "unit") {
            html.push(
              '<a class="btn-ghost obj-unit-link" data-b100-nav="content" href="' +
                esc(href) +
                '">' +
                esc(lab) +
                "</a>"
            );
          } else if (/^https?:/i.test(href)) {
            html.push(
              '<a class="btn-ghost" href="' +
                esc(href) +
                '" target="_blank" rel="noopener noreferrer">' +
                esc(lab) +
                "</a>"
            );
          } else {
            html.push(
              '<a class="btn-ghost" data-b100-nav="content" href="' +
                esc(href) +
                '">' +
                esc(lab) +
                "</a>"
            );
          }
        });
        html.push("</p>");
      }
      html.push("</li>");
    });
    html.push("</ul>");
    return html.join("");
  }

  function scrollToUnitAnchor(root, anchorId) {
    if (!anchorId) return;
    var showTab = root && root.__b100ShowTab;
    if (typeof showTab === "function") showTab("lesson");
    var el = document.getElementById(anchorId);
    if (el && el.scrollIntoView) {
      el.scrollIntoView({ behavior: "smooth", block: "start" });
      try {
        el.classList.add("anchor-flash");
        setTimeout(function () {
          el.classList.remove("anchor-flash");
        }, 1200);
      } catch (e) {}
    }
  }

  function bindObjectiveNav(root) {
    if (!root || root.__b100ObjNavBound) return;
    root.__b100ObjNavBound = true;
    root.addEventListener("click", function (e) {
      var chip = e.target.closest("[data-u-term-chip]");
      if (chip) {
        e.preventDefault();
        e.stopPropagation();
        scrollToUnitAnchor(root, chip.getAttribute("data-u-term-chip"));
        return;
      }
      var go = e.target.closest("[data-u-obj-goto]");
      if (go) {
        e.preventDefault();
        scrollToUnitAnchor(root, go.getAttribute("data-u-obj-goto"));
      }
    });
  }

  /**
   * 把課文依 h2 切成與②踩坑同語彙的色卡（不改 JSON）。
   * 每個 ## 區塊 → article.card.lesson-sec
   */
  function wrapLessonSections(elLesson) {
    if (!elLesson || elLesson.querySelector(".lesson-sec")) return;
    var nodes = Array.prototype.slice.call(elLesson.childNodes);
    if (!nodes.length) return;
    elLesson.innerHTML = "";
    var buf = [];
    var secIndex = 0;

    function flush() {
      if (!buf.length) return;
      var first = null;
      for (var i = 0; i < buf.length; i++) {
        if (buf[i].nodeType === 1) {
          first = buf[i];
          break;
        }
      }
      var isH2 = first && first.tagName === "H2";
      if (isH2) {
        secIndex += 1;
        var art = document.createElement("article");
        art.className = "card lesson-sec lesson-sec-" + ((secIndex - 1) % 6);
        buf.forEach(function (n) {
          art.appendChild(n);
        });
        elLesson.appendChild(art);
      } else {
        var wrap = document.createElement("div");
        wrap.className = "lesson-lead";
        buf.forEach(function (n) {
          wrap.appendChild(n);
        });
        elLesson.appendChild(wrap);
      }
      buf = [];
    }

    nodes.forEach(function (n) {
      if (n.nodeType === 1 && n.tagName === "H2" && buf.length) flush();
      buf.push(n);
    });
    flush();

    Array.prototype.forEach.call(elLesson.querySelectorAll("h3"), function (h3) {
      h3.classList.add("lesson-h3-bar");
    });
    Array.prototype.forEach.call(elLesson.querySelectorAll("table.u-md-table"), function (tb) {
      if (tb.closest(".table-card")) return;
      var shell = document.createElement("div");
      shell.className = "table-card";
      tb.parentNode.insertBefore(shell, tb);
      shell.appendChild(tb);
    });
  }

  function labHref(path) {
    if (!path) return "";
    if (/^https?:/i.test(path)) return path;
    return "../" + String(path).replace(/^\.\.\//, "");
  }

  function resolveLab(unit) {
    var uid = unit.unit_id || "";
    var fromPit = "";
    var pits = unit.known_pitfalls || [];
    for (var i = 0; i < pits.length; i++) {
      if (pits[i].lab_path) { fromPit = pits[i].lab_path; break; }
    }
    var def = TH_DEFAULT[uid] || {};
    var file = (unit.thLab && unit.thLab.file) || fromPit || def.file || "";
    var id = (unit.thLab && unit.thLab.id) || def.id || "";
    return { id: id, href: labHref(file), file: file };
  }

  /* 01–12 皆有五 Tab 課文桌 */
  function deskHref(num) {
    return "unit" + String(num).padStart(2, "0") + ".html";
  }

  function unitNav(unitId) {
    var m = /^unit(\d+)$/i.exec(unitId || "");
    var n = m ? parseInt(m[1], 10) : 1;
    return {
      n: n,
      prev: n > 1 ? deskHref(n - 1) : "",
      next: n < 12 ? deskHref(n + 1) : "",
      prevLabel: n > 1 ? "← Unit" + String(n - 1).padStart(2, "0") : "",
      nextLabel: n < 12 ? "Unit" + String(n + 1).padStart(2, "0") + " →" : ""
    };
  }

  /** 從 YouTube 網址抽出 11 碼 ID；失敗回空字串 */
  function youtubeIdFromUrl(url) {
    var u = String(url || "");
    var m =
      u.match(/[?&]v=([A-Za-z0-9_-]{11})/) ||
      u.match(/youtu\.be\/([A-Za-z0-9_-]{11})/) ||
      u.match(/embed\/([A-Za-z0-9_-]{11})/);
    return m ? m[1] : "";
  }

  /** 格律示意（非曲譜）：每句一列色塊＝音節數，頁內可看、不冒充譜面 */
  function renderMetreDiagram(lines) {
    if (!lines || !lines.length) return "";
    var rows = [];
    lines.forEach(function (ln) {
      var n = parseInt(ln.syllables, 10) || 0;
      var cells = "";
      for (var i = 0; i < n; i++) {
        cells += '<span class="metre-cell" title="音節 ' + (i + 1) + '"></span>';
      }
      rows.push(
        '<div class="metre-row">' +
          '<span class="metre-n">句' +
          esc(String(ln.n || "")) +
          "</span>" +
          '<div class="metre-cells" aria-label="' +
          esc(String(n)) +
          ' 音節">' +
          cells +
          "</div>" +
          '<span class="metre-sample">' +
          esc(ln.sample_en || ln.sample || "") +
          "</span>" +
          "</div>"
      );
    });
    return (
      '<div class="metre-diagram" role="img" aria-label="格律示意：每格一音節">' +
      '<p class="tag">格律示意（頁內 · 非曲譜）</p>' +
      rows.join("") +
      '<p class="media-note">色塊＝音節數；真譜圖需已授權本地檔（見下方路徑）。</p>' +
      "</div>"
    );
  }

  function resolveLocalScoreSrc(path) {
    var p = String(path || "").trim();
    if (!p) return "";
    if (/^https?:\/\//i.test(p) || p.indexOf("data:") === 0) return p;
    if (p.indexOf("../") === 0 || p.indexOf("./") === 0) return p;
    if (p.indexOf("assets/") === 0) return "../" + p;
    return p;
  }

  function renderScoreCards(lesson) {
    var scores = (lesson && lesson.score_examples) || [];
    if (!scores.length) return "";
    var parts = [];
    scores.forEach(function (s) {
      parts.push('<article class="card media-score">');
      parts.push(
        '<p class="card-kicker">' +
          ((s.metre_lines || []).length ? "曲譜／格律結構對照" : "活例詩歌：歌詞與曲譜") +
          "</p>"
      );
      parts.push(
        "<h3>" +
          esc(s.title_zh || s.title_en || "示範詩") +
          (s.tune ? " · " + esc(s.tune) : "") +
          "</h3>"
      );
      parts.push(
        "<p class='card-meta'><span class='tag'>格律</span> " +
          esc(s.metre || "—") +
          (s.metre_total_syllables
            ? " · 合計約 " + esc(String(s.metre_total_syllables)) + " 音節／節"
            : "") +
          "</p>"
      );
      var lines = s.metre_lines || [];
      parts.push(renderMetreDiagram(lines));
      if (lines.length) {
        parts.push('<table class="u-md-table metre-table"><thead><tr>');
        parts.push("<th>句</th><th>音節</th><th>入門拆解（英文示範）</th><th>呼吸</th>");
        parts.push("</tr></thead><tbody>");
        lines.forEach(function (ln) {
          parts.push("<tr>");
          parts.push("<td>" + esc(String(ln.n || "")) + "</td>");
          parts.push("<td>" + esc(String(ln.syllables || "")) + "</td>");
          parts.push("<td>" + esc(ln.sample_en || ln.sample || "") + "</td>");
          parts.push("<td>" + esc(ln.breath || "") + "</td>");
          parts.push("</tr>");
        });
        parts.push("</tbody></table>");
      }
      var imgSrc = resolveLocalScoreSrc(s.local_score_path);
      if (imgSrc) {
        parts.push(
          '<figure class="score-figure"><img class="score-img" src="' +
            esc(imgSrc) +
            '" alt="' +
            esc(s.title_zh || s.tune || "曲譜") +
            ' 譜圖" loading="lazy" />' +
            '<figcaption class="media-note">本地已授權譜圖</figcaption></figure>'
        );
        parts.push(
          "<p class='score-status'><span class='tag'>譜圖狀態</span> 已載入本地檔</p>"
        );
      } else {
        parts.push(
          "<p class='score-status'><span class='tag'>譜圖狀態</span> " +
            esc(
              s.score_status ||
                "本頁暫無譜圖（取得合法授權的圖檔後會自動顯示）。"
            ) +
            "</p>"
        );
      }
      if (s.hymn_id || (s.links && s.links.length)) {
        parts.push('<p class="cta-row">');
        if (s.hymn_id) {
          parts.push(
            '<a class="btn-primary" data-b100-nav="content" href="../../hymn_learner.html?id=' +
              esc(s.hymn_id) +
              '">到本站「聽／看這首譜」</a> '
          );
        }
        (s.links || []).forEach(function (lk) {
          parts.push(
            '<a class="btn-ghost" href="' + esc(lk.href) +
              '" target="_blank" rel="noopener noreferrer">' + esc(lk.label || lk.href) + "</a> "
          );
        });
        parts.push("</p>");
      }
      parts.push(
        "<p class='media-note ed-only'><span class='tag'>編輯：本地譜路徑</span> " +
          esc(
            s.local_score_path ||
              "（空）請把有合法授權的 PNG／JPG 放到 assets/scores/，並在 json 的 local_score_path 填相對路徑"
          ) +
          "</p>"
      );
      if (s.source_note) {
        parts.push("<p class='media-note'>" + esc(s.source_note) + "</p>");
      }
      if (s.note) {
        parts.push("<p class='media-note'>" + esc(s.note) + "</p>");
      }
      parts.push("</article>");
    });
    return parts.join("");
  }

  function renderMedia(lesson) {
    /* 課文裡已逐節放好圖與影片時，不再在目錄下方另堆一盒 */
    if (lesson && lesson.media_placement === "inline") return "";
    var links = (lesson && lesson.media_links) || [];
    var scoresHtml = renderScoreCards(lesson);
    if (!links.length && !scoresHtml) return "";
    var parts = [
      '<aside class="media-box" id="sec-listen" aria-label="示範影音與格律對照">'
    ];
    parts.push('<p class="card-kicker">聽一聽・看一看</p>');

    var ytCount = 0;
    links.forEach(function (m) {
      if (m.type === "youtube" && m.url) {
        ytCount += 1;
        parts.push('<article class="card media-yt">');
        parts.push('<p class="card-kicker">影音 ' + ytCount + (m.role ? " · " + esc(m.role) : "") + "</p>");
        parts.push("<h3>" + esc(m.label || "YouTube 示範") + "</h3>");
        if (m.performance) {
          parts.push(
            "<p class='card-meta'><span class='tag'>版本說明</span> " +
              esc(m.performance) +
              "</p>"
          );
        }
        if (m.credit) parts.push("<p class='card-meta'>" + esc(m.credit) + "</p>");
        parts.push(
          "<p class='license-status'><span class='tag'>來源與授權狀態</span> " +
            esc(
              m.license_status ||
                "待確認／來源查核中（未核實前不宣稱本站授權）"
            ) +
            "</p>"
        );
        var ytId = youtubeIdFromUrl(m.url);
        if (ytId && global.location && global.location.protocol === "file:") {
          /* file:// 不送 referrer，YouTube 常回 Error 153：不嵌入，直接給新分頁按鈕 */
          parts.push(
            '<div class="yt-file-guard">' +
              '<p class="yt-file-guard-msg">你正以 <code>file://</code> 開啟，頁內嵌入常被 YouTube 擋下（錯誤 153）。</p>' +
              '<p class="cta-row"><a class="btn-primary btn-lg" href="' +
              esc(m.url) +
              '" target="_blank" rel="noopener noreferrer">新分頁聽示範</a></p>' +
              '<p class="card-meta">想在本頁內播：用本機 HTTP 開同一頁（<code>http://127.0.0.1:8765/hymn_management/practical_hymnology/units/' +
              esc(String(global.location.pathname || "").split("/").pop()) +
              "</code>）。</p>" +
              "</div>"
          );
        } else if (ytId) {
          parts.push(
            '<div class="yt-embed-wrap">' +
              '<iframe class="yt-embed" title="' +
              esc(m.label || "YouTube 示範") +
              '" src="https://www.youtube-nocookie.com/embed/' +
              esc(ytId) +
              '?rel=0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen loading="lazy" referrerpolicy="strict-origin-when-cross-origin"></iframe>' +
              "</div>"
          );
          parts.push(
            '<p class="cta-row"><a class="btn-ghost" href="' +
              esc(m.url) +
              '" target="_blank" rel="noopener noreferrer">無法播放？新分頁開啟</a></p>'
          );
        } else {
          parts.push(
            '<p class="cta-row"><a class="btn-primary" href="' +
              esc(m.url) +
              '" target="_blank" rel="noopener noreferrer">在新分頁開啟 YouTube</a></p>'
          );
        }
        var pts = m.watch_points || [];
        if (pts.length) {
          parts.push("<p class='tag'>觀看重點</p><ol class='watch-points'>");
          pts.forEach(function (p) {
            parts.push("<li>" + esc(p) + "</li>");
          });
          parts.push("</ol>");
        }
        parts.push("</article>");
      }
    });

    if (scoresHtml) parts.push(scoresHtml);

    links.forEach(function (m) {
      if (m.type === "youtube") return;
      if (m.type === "note") {
        parts.push(
          "<p class='media-note'><strong>" +
            esc(m.label || "備註") +
            "：</strong>" +
            esc(m.note || "") +
            "</p>"
        );
      } else if (m.url && m.type === "external") {
        parts.push(
          '<p class="media-ext"><a href="' +
            esc(m.url) +
            '" target="_blank" rel="noopener noreferrer">' +
            esc(m.label || m.url) +
            "</a></p>"
        );
      } else if (m.type === "local_lesson" && m.url) {
        var loc = String(m.url)
          .replace(/^.*practical_hymnology\//, "../")
          .replace(/^lessons\//, "../lessons/");
        if (loc.indexOf("../") !== 0) loc = "../" + loc.replace(/^\.\//, "");
        parts.push(
          '<p class="media-ext"><a class="btn-ghost" data-b100-nav="content" href="' +
            esc(loc) +
            '">' +
            esc(m.label || "相關課頁") +
            "</a></p>"
        );
      }
    });
    parts.push("</aside>");
    return parts.join("");
  }

  function renderQuickCheck(items, lab, ctx) {
    if (!items || !items.length) return "";
    var labId = (lab && lab.href && lab.id) || "";
    var html =
      '<section class="quick-check ex-group ex-quick" aria-label="快測">' +
      '<h3 class="sec-h">快測（' + items.length + ' 題）</h3>' +
      "<p class='pit-intro'>先自測，答錯就回①課文對應段落。" +
      (labId
        ? "想動手分辨，可到 <strong>④ 互動練習</strong>。"
        : "") +
      "</p>";
    items.forEach(function (q, qi) {
      var name = "uqc-" + (q.id || qi);
      html += '<article class="card ex-block" data-u-qc="' + esc(name) + '">';
      html +=
        "<p class='card-kicker'>快測 · 第 " +
        (qi + 1) +
        " 題</p>";
      html += "<p class='ex-prompt'>" + esc(q.prompt) + "</p>";
      html += '<div class="qc-choices" role="group">';
      (q.choices || []).forEach(function (c, ci) {
        html +=
          '<label class="qc-choice"><input type="radio" name="' +
          esc(name) +
          '" value="' +
          ci +
          '" /> <span>' +
          esc(c) +
          "</span></label>";
      });
      html += "</div>";
      html +=
        '<p class="cta-row"><button type="button" class="btn-ghost" data-u-qc-check="' +
        esc(name) +
        '" data-u-qc-answer="' +
        String(q.answer) +
        '">核對</button></p>';
      html +=
        '<p class="qc-feedback" data-u-qc-fb="' +
        esc(name) +
        '" hidden></p>';
      if (q.explain) {
        html +=
          "<details class='fold'><summary>解說（可展開）</summary><p>" +
          esc(q.explain) +
          "</p>" +
          (q.section && ctx ? "<p>" + sectionLinkHtml(ctx, q.section) + "</p>" : "") +
          "</details>";
      }
      html += "</article>";
    });
    if (labId) {
      html +=
        '<p class="cta-row"><a class="btn-primary" href="#tab-lab" data-u-goto-tab="lab">想動手分辨：去④互動練習</a></p>';
    }
    html += "</section>";
    return html;
  }

  function bindQuickCheck(root) {
    if (!root) return;
    root.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-u-qc-check]");
      if (!btn || !root.contains(btn)) return;
      var name = btn.getAttribute("data-u-qc-check");
      var ans = parseInt(btn.getAttribute("data-u-qc-answer"), 10);
      var fb = root.querySelector('[data-u-qc-fb="' + name + '"]');
      var picked = root.querySelector('input[name="' + name + '"]:checked');
      if (!fb) return;
      fb.hidden = false;
      if (!picked) {
        fb.textContent = "請先選一個選項。";
        fb.className = "qc-feedback warn";
        return;
      }
      var ok = parseInt(picked.value, 10) === ans;
      fb.textContent = ok
        ? "對齊課文。可展開「解說」，或去 ④ 再練。"
        : "尚未對齊課文。請回①課文對應段落，或展開「解說」。";
      fb.className = "qc-feedback " + (ok ? "ok" : "warn");
    });
  }

  /** 重點筆記：由教學目標＋（選填）unit.note_points 自動產生；勾選存 localStorage，可複製 */
  function notePointList(unit) {
    var out = [];
    (unit.note_points || []).forEach(function (t) {
      if (t) out.push(String(t));
    });
    if (out.length) return out;
    (unit.teaching_objectives || []).forEach(function (raw) {
      var o = normalizeObjective(raw);
      if (o && o.text) out.push(o.text);
    });
    return out;
  }

  function renderNotesDigest(unit) {
    var pts = notePointList(unit);
    if (!pts.length) return "";
    var uid = unit.unit_id || "unit";
    var html =
      '<section class="notes-digest ex-group ex-notes" aria-label="重點筆記" data-u-notes="' + esc(uid) + '">' +
      '<h3 class="sec-h">重點筆記</h3>' +
      "<p class='pit-intro'>學完一點就勾一點；可複製到自己的筆記（只存在這部瀏覽器）。</p>" +
      '<ul class="notes-list">';
    pts.forEach(function (t, i) {
      html +=
        '<li><label class="notes-item"><input type="checkbox" data-u-note="' + i +
        '" /> <span>' + esc(t) + "</span></label></li>";
    });
    html +=
      "</ul>" +
      '<p class="cta-row"><button type="button" class="btn-ghost" data-u-notes-copy="1">複製筆記</button> ' +
      '<span class="card-meta" data-u-notes-fb hidden></span></p>' +
      "</section>";
    return html;
  }

  function bindNotesDigest(root, unitId) {
    var box = root && root.querySelector("[data-u-notes]");
    if (!box) return;
    var key = "b100_unit_notes_" + (unitId || "unit");
    var saved = {};
    try { saved = JSON.parse(localStorage.getItem(key) || "{}") || {}; } catch (e) {}
    var boxes = box.querySelectorAll("[data-u-note]");
    Array.prototype.forEach.call(boxes, function (cb) {
      cb.checked = !!saved[cb.getAttribute("data-u-note")];
      cb.addEventListener("change", function () {
        saved[cb.getAttribute("data-u-note")] = cb.checked;
        try { localStorage.setItem(key, JSON.stringify(saved)); } catch (e) {}
      });
    });
    var btn = box.querySelector("[data-u-notes-copy]");
    var fb = box.querySelector("[data-u-notes-fb]");
    if (!btn) return;
    btn.addEventListener("click", function () {
      var lines = [];
      Array.prototype.forEach.call(boxes, function (cb) {
        var t = cb.parentNode.querySelector("span").textContent;
        lines.push((cb.checked ? "[x] " : "[ ] ") + t);
      });
      var text = String(unitId || "") + " 重點筆記\n" + lines.join("\n");
      function done(ok) {
        if (!fb) return;
        fb.hidden = false;
        fb.textContent = ok ? "已複製。" : "瀏覽器不允許自動複製，請手動選取文字。";
      }
      if (global.navigator && navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(function () { done(true); }, function () { done(false); });
      } else {
        var ta = document.createElement("textarea");
        ta.value = text;
        document.body.appendChild(ta);
        ta.select();
        var ok = false;
        try { ok = document.execCommand("copy"); } catch (e) {}
        document.body.removeChild(ta);
        done(ok);
      }
    });
  }

  /** 把穩定錨 id 變成可點的「看課文：標題」鈕；找不到標題就用 id */
  function sectionLinkHtml(ctx, id) {
    var t = ctx && ctx.titleOf ? ctx.titleOf(id) : id;
    return (
      '<a class="sec-link" href="#' + esc(id) + '" data-u-obj-goto="' + esc(id) + '">' +
      esc(t || id) + "</a>"
    );
  }

  function renderExercises(ex, ctx) {
    ex = ex || {};
    var blocks = [];
    function dump(label, rows, foldAnswer, cls) {
      if (!rows || !rows.length) return;
      blocks.push('<section class="ex-group ' + cls + '">');
      blocks.push('<h3 class="sec-h">' + esc(label) + "</h3>");
      rows.forEach(function (r, idx) {
        blocks.push('<article class="card ex-block">');
        blocks.push(
          "<p class='card-kicker'>" + esc(label) + " · 第 " + (idx + 1) + " 題" +
          (r.minutes ? " · 約 " + esc(String(r.minutes)) + " 分鐘" : "") + "</p>"
        );
        blocks.push("<p class='ex-prompt'>" + esc(r.prompt) + "</p>");
        var secIds = r.sections || (r.section ? [r.section] : []);
        if (secIds.length) {
          blocks.push(
            "<p class='card-meta'><span class='tag'>對應課文</span> " +
            secIds.map(function (sid) { return sectionLinkHtml(ctx, sid); }).join("、") + "</p>"
          );
        } else if (r.condition) {
          blocks.push(
            "<p class='card-meta'><span class='tag'>對應課文</span> " +
            esc(String(r.condition).replace(/^lesson\s*/, "")) + "</p>"
          );
        }
        if (r.discussion_boundary) {
          blocks.push(
            "<details class='fold'><summary>討論時請留意：可以談什麼、不談什麼</summary>" +
            "<p>" + esc(r.discussion_boundary) + "</p></details>"
          );
        }
        if (r.guide_hint || r.observation_guide) {
          var hints = r.guide_hint || (r.observation_guide || []).join("；");
          blocks.push(
            "<details class='fold'><summary>卡住時看這裡（提示）</summary>" +
            "<p>" + esc(hints) + "</p></details>"
          );
        }
        if (foldAnswer && r.answer_guidance) {
          blocks.push(
            "<details class='teacher'><summary>給老師的參考（學生可略）</summary>" +
            "<p>" + esc(r.answer_guidance) + "</p></details>"
          );
        }
        if (r.lab_path) {
          blocks.push(
            '<p class="cta-row"><a class="btn-primary" href="#tab-lab" data-u-goto-tab="lab">' +
            "去④做互動練習</a></p>"
          );
        }
        blocks.push("</article>");
      });
      blocks.push("</section>");
    }
    dump("小組討論", ex.discussion, true, "ex-discuss");
    dump("書寫練習", ex.written, true, "ex-write");
    dump("互動練習任務", ex.lab_tasks, true, "ex-labtask");
    return blocks.length ? blocks.join("") : "<p class='muted'>（尚無練習）</p>";
  }

  function bindTabs(root, unitId) {
    var tabs = root.querySelectorAll("[data-u-tab]");
    var panels = root.querySelectorAll("[data-u-panel]");
    var key = "b100_unit_tab_" + (unitId || "unit01");

    function show(name) {
      var n = name || "lesson";
      Array.prototype.forEach.call(tabs, function (t) {
        var on = t.getAttribute("data-u-tab") === n;
        t.classList.toggle("on", on);
        t.setAttribute("aria-selected", on ? "true" : "false");
      });
      Array.prototype.forEach.call(panels, function (p) {
        p.hidden = p.getAttribute("data-u-panel") !== n;
      });
      try { localStorage.setItem(key, n); } catch (e) {}
    }

    root.__b100ShowTab = show;

    Array.prototype.forEach.call(tabs, function (t) {
      t.addEventListener("click", function () {
        show(t.getAttribute("data-u-tab"));
      });
    });
    root.addEventListener("click", function (e) {
      var g = e.target.closest("[data-u-goto-tab]");
      if (!g) return;
      e.preventDefault();
      show(g.getAttribute("data-u-goto-tab"));
      var focusId = g.getAttribute("data-u-focus");
      if (focusId) {
        var fEl = document.getElementById(focusId);
        if (fEl && fEl.scrollIntoView) {
          fEl.scrollIntoView({ behavior: "smooth", block: "start" });
          try {
            fEl.classList.add("anchor-flash");
            setTimeout(function () { fEl.classList.remove("anchor-flash"); }, 1200);
          } catch (err) {}
        }
      }
    });

    /* 預設課文；只有網址 #tab-xxx 才跳 Tab（避免上次紀錄讓小白以為沒課文） */
    var start = "lesson";
    var hash = (location.hash || "").replace(/^#/, "");
    if (hash.indexOf("tab-") === 0) start = hash.slice(4);
    show(start);
  }

  /** ② 常見誤解：常見想法／為什麼會這樣想／比較準確的說法／白話比喻／看課文 */
  function renderPits(unit, ctx) {
    var pits = unit.known_pitfalls || [];
    if (!pits.length) return "<p class='muted'>（尚無）</p>";
    var html =
      "<p class='pit-intro'>這一課<strong>最常見的誤解</strong>。每張卡告訴你：常見的想法、為什麼會這樣想、" +
      "比較準確的說法，還能一鍵回到課文那一節。</p>";
    html += pits.map(function (p, i) {
      var wrong = p.misconception || p.statement || "";
      var why = p.why || p.trigger || "";
      var analogy = p.analogy || String(p.note || "").replace(/^白話比喻[：:]\s*/, "");
      var out =
        '<article class="card pit" id="pit-card-' + esc(p.pit_id || "pit-" + (i + 1)) + '">' +
        "<p class='card-kicker'>常見誤解 " + (i + 1) + "</p>" +
        "<h3>" + esc(wrong) + "</h3>";
      if (why) {
        out += "<p class='pit-row'><span class='tag'>為什麼會這樣想</span> " + esc(why) + "</p>";
      }
      if (p.correct) {
        out +=
          "<p class='pit-row pit-ok'><span class='tag tag-ok'>比較準確的說法</span> " +
          esc(p.correct) + "</p>";
      }
      if (analogy) {
        out += "<p class='pit-row'><span class='tag'>白話比喻</span> " + esc(analogy) + "</p>";
      }
      if (p.section) {
        out += "<p class='pit-row'><span class='tag'>看課文</span> " + sectionLinkHtml(ctx, p.section) + "</p>";
      } else if (p.anchor) {
        out +=
          "<p class='pit-row'><span class='tag'>對應課文</span> " +
          esc(String(p.anchor).replace(/^lesson\s*/, "")) + "</p>";
      }
      if (p.lab_path) {
        out +=
          '<p class="cta-row"><a class="btn-primary" href="#tab-lab" data-u-goto-tab="lab">去④做互動練習</a> ' +
          "<span class='card-meta'>" + esc(p.lab_why || "動手分辨會記得更牢。") + "</span></p>";
      } else if (p.practice || p.lab_note || p.status === "open_discuss") {
        out +=
          "<p class='pit-row'><span class='tag'>怎麼練</span> " +
          esc(p.practice || p.lab_note || "課堂討論即可；本課沒有專屬互動練習。") + "</p>";
      }
      return out + "</article>";
    }).join("");
    return html;
  }

  /** ④ 分格版：一格＝配套練習頁的一個分頁（lab_intro.cells[{key,title,anchor,pit}]），每格直達該分頁 */
  function renderLabCells(unit, lab, li) {
    var pits = unit.known_pitfalls || [];
    var cells = li.cells;
    var html =
      '<article class="card lab-cta lab-intro">' +
      "<p class='card-kicker'>互動練習 · " + esc(lab.id || "Lab") +
      (li.minutes ? " · 約 " + esc(String(li.minutes)) + " 分鐘" : "") + "</p>" +
      "<h3>" + esc(li.title || "動手練習：" + (lab.id || "")) + "</h3>" +
      "<p>" +
      esc(li.what || "這是本課專屬的互動練習頁。下面每一格是它的一個分頁，每格練一件事，可以只做其中幾格。") +
      "</p>";
    if (li.before) html += "<p class='card-meta'><span class='tag'>建議先</span> " + esc(li.before) + "</p>";
    if (li.after) html += "<p class='card-meta'><span class='tag'>做完後</span> " + esc(li.after) + "</p>";
    html += "</article>";
    html += '<div class="lab-cells" role="list">';
    cells.forEach(function (c, ci) {
      var pit = null;
      for (var i = 0; i < pits.length; i++) {
        if (pits[i].pit_id === c.pit) { pit = pits[i]; break; }
      }
      /* 只用 V3 的短句 short；舊版長句（statement）不截斷顯示，等該課升 V3 再出現 */
      var pitText = pit && pit.short ? pit.short : "";
      html +=
        '<article class="card lab-cell lab-c' + (ci % 5) + '" role="listitem">' +
        "<p class='card-kicker'>第 " + esc(c.key || String(ci + 1)) + " 格</p>" +
        "<h3>" + esc(c.title || "分頁") + "</h3>" +
        (pitText
          ? "<p class='card-meta'><span class='tag'>練這個誤解</span> " + esc(pitText) + "</p>"
          : "") +
        '<p class="cta-row"><a class="btn-primary" data-b100-nav="content" href="' +
        esc(lab.href + (c.anchor ? "#" + c.anchor : "")) + '">打開這一格</a></p>' +
        "</article>";
    });
    html += "</div>";
    html +=
      '<p class="cta-row"><a class="btn-ghost" href="#tab-lesson" data-u-goto-tab="lesson">回①課文</a> ' +
      '<a class="btn-ghost" href="#tab-ex" data-u-goto-tab="ex">回③練習</a></p>';
    return html;
  }

  /** ④ 互動練習：先說這是什麼、做多久、做完回哪裡，再給按鈕 */
  function renderLabCard(unit, lab) {
    if (!lab.href) return "<p class='muted'>本單元尚未配置配套練習。</p>";
    var li = unit.lab_intro || {};
    if (li.cells && li.cells.length) return renderLabCells(unit, lab, li);
    var html =
      '<article class="card lab-cta">' +
      "<p class='card-kicker'>互動練習 · " + esc(lab.id || "Lab") +
      (li.minutes ? " · 約 " + esc(String(li.minutes)) + " 分鐘" : "") + "</p>" +
      "<h3>" + esc(li.title || "動手練習：" + (lab.id || "")) + "</h3>" +
      "<p>" +
      esc(li.what || "這是配套的互動練習頁，會在右欄另開一頁。做完用瀏覽器「返回」，或回到這裡的 ① 課文。") +
      "</p>";
    if (li.before) html += "<p class='card-meta'><span class='tag'>建議先</span> " + esc(li.before) + "</p>";
    var richLab = global.document && global.document.body &&
      global.document.body.classList.contains("desk-u01");
    if (li.steps && li.steps.length) {
      if (richLab) {
        html += "<p class='lab-where'>練習不在這段說明裡。下面三步做完，按藍色按鈕才會打開術語卡片。</p>";
        html += "<ol class='step-rail'>";
        li.steps.forEach(function (s, si) {
          html += "<li><span class='step-n'>" + (si + 1) + "</span><span>" + esc(s) + "</span></li>";
        });
        html += "</ol>";
      } else {
        html += "<p class='tag'>你會做的事</p><ol class='lab-steps'>";
        li.steps.forEach(function (s) { html += "<li>" + esc(s) + "</li>"; });
        html += "</ol>";
      }
    }
    html +=
      '<p class="cta-row"><a class="btn-primary btn-lg" data-b100-nav="content" href="' +
      esc(lab.href) + '">' +
      (richLab ? "打開術語卡片（練習在這裡）" : "前往 " + esc(lab.id || "練習")) +
      "</a></p>";
    if (li.after) html += "<p class='card-meta'><span class='tag'>做完後</span> " + esc(li.after) + "</p>";
    html +=
      '<p class="cta-row"><a class="btn-ghost" href="#tab-lesson" data-u-goto-tab="lesson">回①課文</a> ' +
      '<a class="btn-ghost" href="#tab-ex" data-u-goto-tab="ex">回③練習</a></p>' +
      "</article>";
    return html;
  }

  function linkItemHtml(r, newTab) {
    var a = newTab
      ? "<a class='btn-ghost' href='" + esc(r.href) + "' target='_blank' rel='noopener noreferrer'>"
      : "<a class='btn-ghost' data-b100-nav='content' href='" + esc(r.href) + "'>";
    return (
      "<li>" + a + esc(r.label || r.href) + "</a>" +
      (r.note ? " <span class='card-meta'>" + esc(r.note) + "</span>" : "") + "</li>"
    );
  }

  /** ⑤ 想再學：站內連結 → 外部延伸閱讀 → 選看樣本 → 回課文 */
  function renderRelated(unit) {
    var groups = unit.related_groups;
    if (groups && groups.length) {
      var grouped = "";
      groups.forEach(function (g, gi) {
        var tone = gi === 0 ? "rel-map" : "rel-more";
        grouped += '<article class="card ' + tone + '"><p class="card-kicker">' + esc(g.title || "連結") + "</p>";
        if (g.note) grouped += "<p class='card-meta'>" + esc(g.note) + "</p>";
        grouped += "<ul class='link-list'>";
        (g.links || []).forEach(function (r) { grouped += linkItemHtml(r, !!r.external); });
        grouped += "</ul></article>";
      });
      grouped += '<p class="cta-row"><a class="btn-ghost" href="#tab-lesson" data-u-goto-tab="lesson">回①課文</a></p>';
      return grouped;
    }
    var html = "";
    var refs = (unit.lesson && unit.lesson.references) || [];
    var htmlRefs = refs.filter(function (r) {
      return r.source && /\.html/i.test(r.source) && !/^https?:/i.test(r.source);
    });
    if (htmlRefs.length) {
      html += '<article class="card"><p class="card-kicker">相關課頁</p><ul class="link-list">';
      htmlRefs.forEach(function (r) {
        var src = String(r.source)
          .replace(/^.*practical_hymnology\//, "../")
          .replace(/^lessons\//, "../lessons/");
        if (src.indexOf("../") !== 0) src = "../" + src.replace(/^\.\//, "");
        html += linkItemHtml({ href: src, label: r.title || src }, false);
      });
      html += "</ul></article>";
    }
    var rel = unit.related_links || [];
    if (rel.length) {
      html += '<article class="card"><p class="card-kicker">站內相關連結（每條說明何時點）</p><ul class="link-list">';
      rel.forEach(function (r) { html += linkItemHtml(r, false); });
      html += "</ul></article>";
    }
    var far = unit.further_reading || [];
    if (far.length) {
      html +=
        '<article class="card"><p class="card-kicker">延伸閱讀（外部網站，新分頁開啟）</p>' +
        "<p class='card-meta'>想查更多背景時才點；課文以本頁為準，外站只作參考。</p><ul class='link-list'>";
      far.forEach(function (r) { html += linkItemHtml(r, true); });
      html += "</ul></article>";
    }
    var samples = unit.optional_samples || [];
    if (samples.length) {
      html += '<article class="card card-downstream"><p class="card-kicker">想看實際例子（選看，不做也沒關係）</p><ul class="link-list">';
      samples.forEach(function (r) { html += linkItemHtml(r, false); });
      html += "</ul></article>";
    }
    html +=
      '<p class="cta-row"><a class="btn-ghost" href="#tab-lesson" data-u-goto-tab="lesson">回①課文</a></p>';
    return html;
  }

  var ED_LABELS = {
    status_note: "狀態",
    locked_rules: "已鎖定規則（勿動）",
    evidence_and_media_checks: "查證與影音註記",
    verify_list: "需查證清單（發佈前請核對）",
    media_wishlist: "待補影音／譜例",
    section_map: "節次對照（編輯用）",
    migration_note: "改版進度備註（編輯用）"
  };

  function renderEditorNotes(unit) {
    var en = unit.editor_notes;
    var tn = unit.lesson && unit.lesson.teacher_notes;
    if (!en && !tn) return "";
    var h = '<h3 class="sec-h">編輯／老師備註（學生可略）</h3>';
    if (en) {
      Object.keys(en).forEach(function (k) {
        var v = en[k];
        h += "<p class='card-kicker'>" + esc(ED_LABELS[k] || k) + "</p>";
        if (Array.isArray(v)) {
          h += "<ul>" + v.map(function (x) {
            return "<li>" + esc(typeof x === "string" ? x : JSON.stringify(x)) + "</li>";
          }).join("") + "</ul>";
        } else if (v && typeof v === "object") {
          h += "<ul>" + Object.keys(v).map(function (kk) {
            return "<li><strong>" + esc(kk) + "</strong>：" + esc(String(v[kk])) + "</li>";
          }).join("") + "</ul>";
        } else {
          h += "<p>" + esc(String(v)) + "</p>";
        }
      });
    }
    if (tn) h += "<p class='card-kicker'>易講偏／建議節奏</p><p class='pre-wrap'>" + esc(tn) + "</p>";
    return h;
  }

  function renderUnit(unit, root) {
    if (!root || !unit) return;
    var title = unit.title || unit.unit_id || "Unit";
    var badge = unit.map_badge || (unit.unit_kind === "intro" ? "【前置導論】" : "【單元】");
    var lab = resolveLab(unit);
    var nav = unitNav(unit.unit_id);

    var elTitle = root.querySelector("[data-u-title]");
    var elSub = root.querySelector("[data-u-sub]");
    var elBadge = root.querySelector("[data-u-badge]");
    var elBanner = root.querySelector("[data-u-banner]");
    var elToday = root.querySelector("[data-u-today]");
    var elObj = root.querySelector("[data-u-objectives]");
    var elLesson = root.querySelector("[data-u-lesson]");
    var elToc = root.querySelector("[data-u-toc]");
    var elPits = root.querySelector("[data-u-pits]");
    var elEx = root.querySelector("[data-u-exercises]");
    var elLab = root.querySelector("[data-u-lab]");
    var elMeta = root.querySelector("[data-u-meta]");
    var elPrev = root.querySelector("[data-u-prev]");
    var elNext = root.querySelector("[data-u-next]");

    if (elTitle) {
      elTitle.textContent =
        String(unit.unit_id || "").replace(/^unit/i, "Unit") + " · " + title;
    }
    if (elSub) elSub.textContent = unit.subtitle || "";
    if (elBadge) elBadge.textContent = badge;
    /* 2026-11-26：黃色提示行已取消（影片提示在影片卡自己身上）；元素保留為隱藏，JSON 的 intro_banner 不再顯示 */
    if (elBanner) elBanner.hidden = true;

    var posLine = "";
    var mNum = /^unit(\d+)$/i.exec(unit.unit_id || "");
    if (mNum) {
      posLine =
        '<p class="pos-line">你在「一詩多學」12 課中的第 ' + parseInt(mNum[1], 10) +
        " 課。（橫軸「學聖詩」111 科是另一張科目地圖，不是同一條課。）</p>";
    }
    if (elToday) {
      elToday.innerHTML = posLine + renderTodayPath(unit.today_path);
    }
    if (elObj) {
      elObj.innerHTML = renderObjectives(unit.teaching_objectives);
    }

    var body = (unit.lesson && unit.lesson.body) || "";
    var parsed = mdToHtml(body, true, { lens_board: unit.lens_board });
    var mediaHtml = renderMedia(unit.lesson);

    /* 影音／譜例卡：課文裡寫 {{media}} 就放在那一節；沒寫則放在課文上方 */
    var existingMedia = root.querySelector("[data-u-media-slot]");
    if (existingMedia) existingMedia.parentNode.removeChild(existingMedia);
    var mediaSlot = null;
    if (mediaHtml) {
      mediaSlot = document.createElement("div");
      mediaSlot.setAttribute("data-u-media-slot", "1");
      mediaSlot.innerHTML = mediaHtml;
    }

    if (elLesson) {
      elLesson.innerHTML = body
        ? parsed.html
        : "<p class='warn'>本單元尚未寫入 lesson.body。</p>";
      if (body) wrapLessonSections(elLesson);
      if (mediaSlot) {
        var marker = null;
        Array.prototype.forEach.call(elLesson.querySelectorAll("p"), function (p) {
          if (!marker && p.textContent.trim() === "{{media}}") marker = p;
        });
        if (marker) marker.parentNode.replaceChild(mediaSlot, marker);
        else elLesson.parentNode.insertBefore(mediaSlot, elLesson);
      }
    }

    /* 目錄：只列大節，可折疊 */
    if (elToc) {
      if (parsed.toc && parsed.toc.length) {
        var wide = !global.matchMedia || global.matchMedia("(min-width: 721px)").matches;
        elToc.innerHTML =
          '<details class="toc-details"' + (wide ? " open" : "") + ">" +
          "<summary>本課目錄（點一下跳到那一節）</summary><ul>" +
          parsed.toc.map(function (t) {
            return (
              '<li class="toc-l' + t.lvl + '"><a href="#' + esc(t.id) + '" data-u-obj-goto="' +
              esc(t.id) + '">' + esc(t.text) + "</a></li>"
            );
          }).join("") +
          "</ul></details>";
        elToc.hidden = false;
      } else elToc.hidden = true;
    }

    var ctx = { titleOf: function (id) {
      var el = id ? document.getElementById(id) : null;
      if (!el) return id;
      var h = /^H[1-6]$/.test(el.tagName) ? el : el.querySelector("h2,h3");
      var t = String((h || el).textContent || id).replace(/\s+/g, " ").trim();
      return t.length > 40 ? t.slice(0, 40) + "…" : t;
    } };

    /* 每一節末尾：這一節常有的誤解（點了跳到② 並閃一下那張卡） */
    var pitsAll = unit.known_pitfalls || [];
    var secGroups = [];
    pitsAll.forEach(function (p) {
      if (!p.section) return;
      var anchorEl = document.getElementById(p.section);
      var card = anchorEl && anchorEl.closest ? anchorEl.closest(".lesson-sec") : null;
      if (!card) return;
      var g = null;
      secGroups.forEach(function (x) { if (x.card === card) g = x; });
      if (!g) { g = { card: card, items: [] }; secGroups.push(g); }
      g.items.push(p);
    });
    secGroups.forEach(function (g) {
      var box = document.createElement("p");
      box.className = "sec-pits";
      box.innerHTML =
        '<span class="tag">這一節常有的誤解</span> ' +
        g.items.map(function (p) {
          var label = p.short || String(p.misconception || p.statement || "").slice(0, 18);
          return (
            '<a class="pit-chip" href="#tab-pit" data-u-goto-tab="pit" data-u-focus="pit-card-' +
            esc(p.pit_id) + '">' + esc(label) + "</a>"
          );
        }).join(" ");
      g.card.appendChild(box);
    });

    /* 編輯／老師備註：預設隱藏 */
    var edHtml = renderEditorNotes(unit);
    if (edHtml && elLesson) {
      var edBox = document.createElement("section");
      edBox.className = "ed-only ed-notes";
      edBox.innerHTML = edHtml;
      elLesson.parentNode.appendChild(edBox);
    }
    var headEl = root.querySelector(".head");
    /* 學生版預設沒有編輯開關：老師用網址加 ?teacher=1 開一次，之後本機記住；?teacher=0 關回學生版 */
    var teacherMode = false;
    try {
      var tq = /[?&]teacher=([01])\b/.exec(global.location.search || "");
      if (tq) localStorage.setItem("b100_unit_teacher", tq[1]);
      teacherMode = localStorage.getItem("b100_unit_teacher") === "1";
    } catch (e) {
      teacherMode = /[?&]teacher=1\b/.test((global.location && global.location.search) || "");
    }
    if (!teacherMode) root.classList.remove("ed-on");
    if (teacherMode && headEl && !headEl.querySelector("[data-u-ed-toggle]")) {
      var edLbl = document.createElement("label");
      edLbl.className = "ed-toggle";
      edLbl.innerHTML =
        '<input type="checkbox" data-u-ed-toggle /> 老師／編輯檢視（顯示備註與編輯用資訊）';
      headEl.appendChild(edLbl);
      var edCb = edLbl.querySelector("input");
      try { edCb.checked = localStorage.getItem("b100_unit_ed") === "1"; } catch (e) {}
      root.classList.toggle("ed-on", edCb.checked);
      edCb.addEventListener("change", function () {
        root.classList.toggle("ed-on", edCb.checked);
        try { localStorage.setItem("b100_unit_ed", edCb.checked ? "1" : "0"); } catch (e) {}
      });
    }

    if (elPits) elPits.innerHTML = renderPits(unit, ctx);

    if (elEx) {
      elEx.innerHTML =
        '<p class="tab-lead">③ 是在這一頁自己做的：自測、小組討論、書寫。' +
        (lab && lab.href ? "想用本課專屬的互動頁動手，去 <strong>④ 互動練習</strong>。" : "") +
        "</p>" +
        renderQuickCheck(unit.quick_check, lab, ctx) +
        renderExercises(unit.exercises, ctx) +
        renderNotesDigest(unit);
      bindQuickCheck(root);
      bindNotesDigest(root, unit.unit_id);
    }

    if (elLab) elLab.innerHTML = renderLabCard(unit, lab);

    if (elMeta) elMeta.innerHTML = renderRelated(unit);

    if (elPrev) {
      if (nav.prev) {
        elPrev.href = nav.prev;
        elPrev.textContent = nav.prevLabel || "← 上一單元";
        elPrev.hidden = false;
      } else elPrev.hidden = true;
    }
    if (elNext) {
      if (nav.next) {
        elNext.href = nav.next;
        elNext.textContent = nav.nextLabel || "下一單元 →";
        elNext.hidden = false;
      } else elNext.hidden = true;
    }

    document.title = title + " · Unit 工作桌";
    bindTabs(root, unit.unit_id);
    bindObjectiveNav(root);
  }

  function loadUnitId(unitId) {
    var id = String(unitId || "unit01").toLowerCase();
    if (id.indexOf("unit") !== 0) id = "unit" + id.padStart(2, "0");
    return (global.B100_UNIT_DATA || {})[id] || null;
  }

  function boot(rootSel, unitId) {
    var root = typeof rootSel === "string" ? document.querySelector(rootSel) : rootSel;
    var u = loadUnitId(unitId);
    if (!u) {
      if (root) {
        root.innerHTML =
          "<p class='warn'>找不到單元資料（請載入 " + esc(unitId) + "-embed.js）。</p>";
      }
      return null;
    }
    renderUnit(u, root);
    return u;
  }

  global.B100UnitReader = {
    mdToHtml: mdToHtml,
    renderTodayPath: renderTodayPath,
    renderObjectives: renderObjectives,
    renderUnit: renderUnit,
    loadUnitId: loadUnitId,
    boot: boot,
    TH_DEFAULT: TH_DEFAULT,
    termAnchorFromId: termAnchorFromId
  };
})(window);

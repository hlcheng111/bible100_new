# -*- coding: utf-8 -*-
"""Step 2B: upgrade T4-T1-L1.html to V2.1 chrome + interactive panorama; sync pack hero_images."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "languages/interactive/t4/T4-T1-L1.html"
JP = ROOT / "languages/interactive/t4/packs/T4-T1-L1_study_pack.json"
JS = ROOT / "languages/interactive/t4/packs/T4-T1-L1_study_pack.js"

NEW_HEADER = r'''<header class="b100-v21-chrome site-header">
  <div class="b100-v21-row1">
    <div class="b100-v21-home">
      <a class="b100-v21-back" id="btnBackPillar" href="../../t4_t1_landing.html">← 回 T1 過福音橋</a>
      <span class="b100-v21-progress" id="lessonProgress">第 1／6 課</span>
    </div>
    <div class="b100-v21-nav">
      <a class="btn-sm" id="btnPrev" href="../../t4_t1_landing.html">← 上一課</a>
      <a class="btn-sm" id="btnNext" href="T4-T1-L2.html">下一課 →</a>
      <details class="b100-v21-more">
        <summary id="btnMore">⋯ 更多資源 ▾</summary>
        <div class="b100-v21-more-panel">
          <a href="../../t4_landing.html">💎 四寶總覽</a>
          <a href="../../t4_t1_landing.html">T1 過福音橋</a>
          <a href="../../t4_t2_landing.html">T2 禱告屋</a>
          <a href="../../t4_t3_landing.html">T3 認信路</a>
          <a href="../../t4_t4_landing.html">T4 穿戴架</a>
          <a href="curriculum_table.html">📋 課綱表</a>
          <a href="../radiant/t4_index.html">🧰 C 工具箱</a>
          <a href="../../cn/T4/chapters/chapter1.html">舊版 ch1 備查</a>
        </div>
      </details>
    </div>
  </div>
  <section class="b100-v21-hero hero-card" aria-label="快看卡">
    <div class="hero-grid container" style="max-width:960px;margin:0 auto;">
      <div class="hero-img-box">
        <img id="heroImg" src="../../images/t4/T4-T1-L1_hero_notext.webp" alt="John 3:16 Bridge Illustration" />
      </div>
      <div>
        <h1 class="hero-title" id="heroTitle" style="font-size:clamp(16px,3.5vw,20px);margin:0 0 6px;"></h1>
        <p class="takehome" id="heroTakeHome"></p>
        <div class="verse-box">
          <div class="verse-ref" id="verseRef"></div>
          <p class="verse-text" id="verseText"></p>
        </div>
        <div class="media-row">
          <button class="capsule-btn" id="btnVideoToggle" type="button">▶ 3 分鐘動畫導覽</button>
          <button class="capsule-btn" id="btnAudioToggle" type="button">🎧 5 分鐘語音導讀</button>
        </div>
        <p class="block-hint" id="mediaHint" data-i18n-zh="給老師／小組長：點按鈕展開備課說明（目前為文字導覽）。" data-i18n-en="For leaders: tap buttons above to open prep notes (text guide)." data-i18n-vi="Cho giáo viên: chạm nút trên để mở hướng dẫn chuẩn bị." data-i18n-id="Untuk pembina: ketuk tombol di atas untuk catatan persiapan.">給老師／小組長：點按鈕展開備課說明（目前為文字導覽）。</p>
        <div class="media-drawer box-tint-blue" id="mediaDrawer" hidden style="margin-top:8px;"></div>
      </div>
    </div>
  </section>
  <div class="b100-v21-sticky">
    <nav class="b100-v2-tabs tabs-grid" aria-label="五分頁受眾切換">
      <button class="tab-btn active" data-tab="standard" type="button">📘 標準版</button>
      <button class="tab-btn" data-tab="child" type="button">🧒 兒童版</button>
      <button class="tab-btn" data-tab="advance" type="button">🔎 進深版</button>
      <button class="tab-btn" data-tab="appendix" type="button">📋 教師附錄</button>
      <button class="tab-btn" data-tab="fourlang" type="button">🌐 四語對照</button>
    </nav>
    <div class="b100-v21-lang-mini">
      <button type="button" class="lang-btn active" data-lang="zh-Hant">繁中</button>
      <button type="button" class="lang-btn" data-lang="en">EN</button>
      <button type="button" class="lang-btn" data-lang="vi">VI</button>
      <button type="button" class="lang-btn" data-lang="id">ID</button>
      <label class="bridge-wrap">
        <span id="lblBridge">雙語橋</span>
        <select class="bridge-select" id="bridgeSelect" aria-label="Bilingual Bridge">
          <option value="off">Off</option>
          <option value="zh-Hant">＋繁中</option>
          <option value="en">＋EN</option>
          <option value="vi">＋VI</option>
          <option value="id">＋ID</option>
        </select>
      </label>
    </div>
  </div>
</header>'''

INTERACTIVE_MAP = r'''    <a class="jump-reading" id="jumpReading" href="#sec-reading">📖 跳至完整課文（靜心讀）↓</a>
    <div class="section-card" id="interactiveGospelMap">
      <h2 id="hdrPanorama">🗺️ 福音橋全景（點 6 進程 → 說明＋跳雙手教練）</h2>
      <div class="panorama-frame">
        <img id="panoramaImg" src="../../images/t4/t1/t1_overview_bridge_4lang.svg" alt="T1 Gospel Bridge Overview Map" />
      </div>
      <div class="gospel-process" id="gospelProcess" style="display:flex;flex-wrap:wrap;gap:6px;margin:10px 0 8px;" role="group" aria-label="Gospel process"></div>
      <div class="map-detail card data-interactive" id="mapDetail" style="padding:10px 12px;border:1px solid var(--line);border-radius:12px;background:#eff6ff;font-size:13.5px;font-weight:700;min-height:3.2em;"></div>
      <p class="panorama-cap" id="panoramaCap"></p>
      <p class="block-hint" id="mapHint" data-i18n-zh="這張全景＝過去「防迷路圖＋神愛世人骨架」的合併版：點進程即可連動下方雙手教練。" data-i18n-en="This panorama merges the old overview + skeleton map: tap a process to jump the gesture coach below." data-i18n-vi="Bản đồ này gộp toàn cảnh + khung xương: chạm tiến trình để nhảy tới huấn luyện tay." data-i18n-id="Peta ini menggabungkan panoráma + kerangka: ketuk proses untuk loncat ke pelatih gerakan.">這張全景＝過去「防迷路圖＋神愛世人骨架」的合併版：點進程即可連動下方雙手教練。</p>
    </div>

'''

MAP_JS = r'''
  var GOSPEL_PROCESS = [
    { id: 0, coach6: 0, coach10: 0, label: { "zh-Hant": "① 神", en: "① God", vi: "① Chúa", id: "① Allah" },
      tip: { "zh-Hant": "起初有一位真神——左手舉高。", en: "In the beginning, God — raise the left hand.", vi: "Ban đầu có Đức Chúa Trời — giơ tay trái.", id: "Pada mulanya Allah — angkat tangan kiri." } },
    { id: 1, coach6: 1, coach10: 1, label: { "zh-Hant": "② 人", en: "② Humanity", vi: "② Con người", id: "② Manusia" },
      tip: { "zh-Hant": "神造人有自由意志——右手並立。", en: "God created humanity with free will — raise the right hand.", vi: "Chúa dựng nên người có ý chí tự do — giơ tay phải.", id: "Allah menciptakan manusia berkehendak bebas — angkat tangan kanan." } },
    { id: 2, coach6: 2, coach10: 2, label: { "zh-Hant": "③ 同在", en: "③ Fellowship", vi: "③ Ở cùng", id: "③ Persekutuan" },
      tip: { "zh-Hant": "神人同在、無隔閡——雙手相接。", en: "Original fellowship — hands join.", vi: "Ban đầu không ngăn cách — hai tay nối.", id: "Persekutuan mula-mula — tangan menyatu." } },
    { id: 3, coach6: 3, coach10: 4, label: { "zh-Hant": "④ 罪隔", en: "④ Separation", vi: "④ Ngăn cách", id: "④ Keterpisahan" },
      tip: { "zh-Hant": "罪使人與神隔絕——右手下沉。", en: "Sin separates — right hand sinks.", vi: "Tội ngăn cách — tay phải hạ xuống.", id: "Dosa memisahkan — tangan kanan turun." } },
    { id: 4, coach6: 4, coach10: 6, label: { "zh-Hant": "⑤ 十架", en: "⑤ Cross", vi: "⑤ Thập tự", id: "⑤ Salib" },
      tip: { "zh-Hant": "獨生子搭橋——十字架伸展。", en: "The Son builds the bridge — Cross opens.", vi: "Con một bắc cầu — Thập tự mở ra.", id: "Anak Tunggal membangun jembatan — Salib terbuka." } },
    { id: 5, coach6: 5, coach10: 9, label: { "zh-Hant": "⑥ 永生", en: "⑥ Eternal Life", vi: "⑥ Sự sống đời đời", id: "⑥ Hidup kekal" },
      tip: { "zh-Hant": "信而得永生——雙手再相接提升。", en: "Believe and receive eternal life — hands rejoin and rise.", vi: "Tin mà được sự sống đời đời — hai tay nối lại nâng lên.", id: "Percaya dan beroleh hidup kekal — tangan menyatu dan naik." } }
  ];

  function renderGospelProcess() {
    var host = document.getElementById("gospelProcess");
    if (!host) return;
    host.innerHTML = GOSPEL_PROCESS.map(function (p, i) {
      return '<button type="button" class="btn-sm gospel-node" data-gp="' + i + '" style="font-weight:900;">' +
        escapeHtml(tObj(p.label, state.lang)) + "</button>";
    }).join("");
  }

  function activateGospelProcess(i) {
    var p = GOSPEL_PROCESS[i];
    if (!p) return;
    document.querySelectorAll(".gospel-node").forEach(function (b) {
      b.classList.toggle("primary", Number(b.getAttribute("data-gp")) === i);
      b.classList.toggle("active", Number(b.getAttribute("data-gp")) === i);
    });
    var det = document.getElementById("mapDetail");
    if (det) det.innerHTML = withBridge(p.tip);
    state.coachMode = "6";
    localStorage.setItem("b100_l1_coach_mode", "6");
    if (typeof applyCoachMode === "function") applyCoachMode();
    drawGesture(p.coach6);
    var coach = document.getElementById("hdrGesture") || document.getElementById("coach6Stage");
    if (coach && coach.scrollIntoView) coach.scrollIntoView({ behavior: "smooth", block: "nearest" });
    if (typeof renderStep === "function") {
      try { renderStep(p.coach10); } catch (e) {}
    }
  }
'''


def patch_html(text: str) -> str:
    # Replace old header
    text2, n = re.subn(
        r"<header class=\"site-header\">.*?</header>",
        NEW_HEADER,
        text,
        count=1,
        flags=re.S,
    )
    if n != 1:
        raise SystemExit(f"header replace failed: {n}")

    # Remove duplicate hero + tabs that were in main (now in header)
    text2, n = re.subn(
        r"<section class=\"hero-card\" aria-label=\"快看卡\">.*?</section>\s*"
        r"<nav class=\"tabs-sticky\"[^>]*>.*?</nav>\s*",
        "",
        text2,
        count=1,
        flags=re.S,
    )
    if n != 1:
        raise SystemExit(f"hero+tabs remove failed: {n}")

    # Replace panorama block with interactive map
    text2, n = re.subn(
        r"<section class=\"panel active\" id=\"panel-standard\">\s*"
        r"<div class=\"section-card\">\s*"
        r"<h2 id=\"hdrPanorama\">.*?</h2>\s*"
        r"<div class=\"panorama-frame\">.*?</div>\s*"
        r"<p class=\"panorama-cap\" id=\"panoramaCap\"></p>\s*"
        r"</div>\s*",
        '<section class="panel active" id="panel-standard">\n' + INTERACTIVE_MAP,
        text2,
        count=1,
        flags=re.S,
    )
    if n != 1:
        raise SystemExit(f"panorama replace failed: {n}")

    # Child panel: parent tip + teaching goals hosts
    if 'id="childParentTip"' not in text2:
        text2 = text2.replace(
            '<section class="panel" id="panel-child">',
            '<section class="panel" id="panel-child">\n'
            '    <p class="child-parent-tip card" id="childParentTip" style="padding:10px 12px;border:1px solid #6ee7b7;background:#ecfdf5;border-radius:12px;font-weight:800;"></p>',
            1,
        )
    if 'id="childGoalStory"' not in text2:
        text2 = text2.replace(
            '<h2 id="hdrChildStory">🎨 四格繪本故事</h2>',
            '<h2 id="hdrChildStory">🎨 四格繪本故事</h2>\n'
            '      <p class="block-hint" id="childGoalStory"></p>',
            1,
        )
        text2 = text2.replace(
            '<h2 id="hdrChildGame">⭐ 集星跟做</h2>',
            '<h2 id="hdrChildGame">⭐ 集星跟做</h2>\n'
            '      <p class="block-hint" id="childGoalStars"></p>',
            1,
        )
        text2 = text2.replace(
            '<strong style="font-size:13px;color:#92400e;">🧩 故事配對連連看</strong>',
            '<strong style="font-size:13px;color:#92400e;">🧩 故事配對連連看</strong>\n'
            '              <p class="block-hint" id="childGoalMatch" style="margin:4px 0 0;width:100%;"></p>',
            1,
        )

    # Advance: rename first hard block title away from「進深補充（四語精要）」
    text2 = text2.replace(
        '<h2 id="hdrAdvPack">🏛️ 進深補充（四語精要）</h2>',
        '<h2 id="hdrAdvPack">① 經文與歷史脈絡</h2>',
        1,
    )
    text2 = text2.replace(
        'id="hdrAdvGreek" data-i18n-zh="📜 希臘文 3 詞卡"',
        'id="hdrAdvGreek" data-i18n-zh="② 原文字詞研究"',
        1,
    )
    text2 = text2.replace(
        'id="hdrAdvGodViews" data-i18n-zh="🧭 錯誤神觀 → 正確醫治"',
        'id="hdrAdvGodViews" data-i18n-zh="③④ 系統神學對照 &amp; 錯誤神觀醫治"',
        1,
    )

    # Appendix: child facilitation card near top if missing
    if 'id="childFacilitation"' not in text2:
        text2 = text2.replace(
            '<section class="panel" id="panel-appendix">',
            '<section class="panel" id="panel-appendix">\n'
            '    <div class="section-card app-card"><h2 id="hdrChildLead">🧒 兒童遊戲帶領心法</h2>'
            '<p id="childFacilitation" class="card data-interactive" data-i18n-zh="先示範一次再一起玩；答錯先肯定勇氣；時間不夠只做繪本＋集星兩關。" data-i18n-en="Demo once, then play together; affirm courage before retry; if short on time, only storybook + stars." data-i18n-vi="Làm mẫu rồi chơi cùng; khích lệ trước khi thử lại; thiếu thời gian chỉ làm truyện + sao." data-i18n-id="Demo sekali lalu main bersama; apresiasi dulu; jika waktu sempit hanya cerita + bintang."></p></div>',
            1,
        )

    # Fourlang verse: ensure canon badge (not AI draft)
    text2 = text2.replace(
        '<h2 id="hdr4Verse">🌐 約 3:16 四語正式譯本鎖定</h2>',
        '<h2 id="hdr4Verse">🌐 約 3:16 四語正式譯本鎖定 <span class="pill pill-canon" id="badgeCanon">🔒 正式譯本鎖定（CUV／KJV／VI 1934／ID AYT）</span></h2>',
        1,
    )

    # Inject MAP_JS before renderAll
    if "GOSPEL_PROCESS" not in text2:
        text2 = text2.replace(
            "  function renderAll() {",
            MAP_JS + "\n  function renderAll() {",
            1,
        )

    # Hook renderGospelProcess into renderAll + chrome sync
    needle = 'document.getElementById("badgeDraft").hidden = state.lang === "zh-Hant";'
    if "renderGospelProcess" not in text2.split("function renderAll")[1][:800]:
        text2 = text2.replace(
            needle,
            'var _bd = document.getElementById("badgeDraft");\n'
            '    if (_bd) { _bd.hidden = state.lang === "zh-Hant"; _bd.textContent = ui.draft; }'
            + '\n    var _bp = document.getElementById("btnBackPillar"); if (_bp) _bp.textContent = ui.back || _bp.textContent;'
            + '\n    var _pr = document.getElementById("lessonProgress"); if (_pr) _pr.textContent = ui.progress || "第 1／6 課";'
            + '\n    var _mo = document.getElementById("btnMore"); if (_mo) _mo.textContent = ui.more || _mo.textContent;'
            + '\n    var _pv = document.getElementById("btnPrev"); if (_pv && ui.prev) _pv.textContent = ui.prev;'
            + '\n    var _nx = document.getElementById("btnNext"); if (_nx && ui.next) _nx.textContent = ui.next;'
            + '\n    var _jr = document.getElementById("jumpReading"); if (_jr && ui.jumpRead) _jr.textContent = ui.jumpRead;'
            + '\n    var img = document.getElementById("heroImg");'
            + '\n    if (img && window.B100V2Shell && B100V2Shell.resolveHeroSrc) {'
            + '\n      var hs = B100V2Shell.resolveHeroSrc(pack.assets || {}, state.tab); if (hs) img.src = hs;'
            + '\n    } else if (img && pack.assets && pack.assets.hero_webp) { img.src = pack.assets.hero_webp; }'
            + '\n    renderGospelProcess();',
            1,
        )
    # Remove old non-null-safe badgeDraft lines if still present after prior patches
    text2 = text2.replace(
        'document.getElementById("badgeDraft").hidden = state.lang === "zh-Hant";\n',
        "",
    )
    text2 = text2.replace(
        'document.getElementById("badgeDraft").textContent = ui.draft;\n',
        "",
    )

    # Bind gospel process + match reset near lang-btn listeners
    insert_at = 'document.querySelectorAll(".lang-btn").forEach(function (b) {'
    if insert_at in text2 and "activateGospelProcess(Number" not in text2:
        text2 = text2.replace(
            insert_at,
            'var gpHost = document.getElementById("gospelProcess");\n'
            '    if (gpHost && !gpHost._bound) {\n'
            '      gpHost._bound = true;\n'
            '      gpHost.addEventListener("click", function (e) {\n'
            '        var btn = e.target.closest("[data-gp]");\n'
            '        if (!btn) return;\n'
            '        activateGospelProcess(Number(btn.getAttribute("data-gp")));\n'
            '      });\n'
            '      activateGospelProcess(0);\n'
            '    }\n'
            '    var btnMatchReset = document.getElementById("btnMatchReset");\n'
            '    if (btnMatchReset && !btnMatchReset._bound) {\n'
            '      btnMatchReset._bound = true;\n'
            '      btnMatchReset.addEventListener("click", function () {\n'
            '        if (typeof window.resetL1MatchGame === "function") window.resetL1MatchGame();\n'
            '        else if (typeof renderMatchGame === "function") renderMatchGame();\n'
            '      });\n'
            '    }\n'
            '    ' + insert_at,
            1,
        )

    # Child tip + goals from pack
    if 'childParentTip' in text2 and 'getElementById("childParentTip")' not in text2:
        text2 = text2.replace(
            'document.getElementById("childCraft").innerHTML = withBridge(c.craft || {});',
            'document.getElementById("childCraft").innerHTML = withBridge(c.craft || {});\n'
            '    var tipEl = document.getElementById("childParentTip");\n'
            '    if (tipEl) tipEl.innerHTML = withBridge(c.parent_tip || { "zh-Hant": tipEl.getAttribute("data-i18n-zh") || "" });\n'
            '    var goals = c.goals || {};\n'
            '    var gs = document.getElementById("childGoalStory"); if (gs) gs.innerHTML = withBridge((goals.story) || {});\n'
            '    var gstar = document.getElementById("childGoalStars"); if (gstar) gstar.innerHTML = withBridge((goals.stars) || {});\n'
            '    var gm = document.getElementById("childGoalMatch"); if (gm) gm.innerHTML = withBridge((goals.match) || {});',
            1,
        )

    # Advance: greek links + ext guard + reflection once
    if "function extCapsules" not in text2:
        text2 = text2.replace(
            "  function gestureListForCoach() {",
            '  function extCapsules(links, guard) {\n'
            '    var arr = links || [];\n'
            '    if (!arr.length && !guard) return "";\n'
            '    var html = \'<div class="ext-capsules" style="display:flex;flex-wrap:wrap;gap:6px;margin-top:8px;">\' +\n'
            '      arr.map(function (l) {\n'
            '        return \'<a class="btn-sm" href="\' + escapeHtml(l.href || "#") + \'" target="_blank" rel="noopener">\' +\n'
            '          withBridge(l.title || { "zh-Hant": l.href || "link" }) + "</a>";\n'
            '      }).join("") + "</div>";\n'
            '    if (guard) html += \'<p class="ext-guard" style="font-size:12px;color:#64748b;margin:6px 0 0;">\' + escapeHtml(guard) + "</p>";\n'
            '    return html;\n'
            '  }\n\n'
            "  function gestureListForCoach() {",
            1,
        )
    if 'extCapsules(g.links' not in text2:
        text2 = text2.replace(
            'return \'<div class="box-soft"><strong style="color:#4338ca;">\' + escapeHtml(g.word || "") +\n'
            '          "</strong><p style=\\"margin:6px 0 0;font-size:12.5px;\\">" + withBridge(g.meaning || {}) + "</p></div>";',
            'var guard = tObj((adv.ext_guard) || {}, state.lang);\n'
            '        return \'<div class="box-soft"><strong style="color:#4338ca;">\' + escapeHtml(g.word || "") +\n'
            '          "</strong><p style=\\"margin:6px 0 0;font-size:12.5px;\\">" + withBridge(g.meaning || {}) + "</p>" +\n'
            '          extCapsules(g.links, guard) + "</div>";',
            1,
        )
    if 'advanceReflectTips' in text2 and 'reflection_qs' not in text2:
        text2 = text2.replace(
            'if (typeof renderAdvanceTheology === "function") { try { renderAdvanceTheology(); } catch (e) {} }',
            'var rf = document.getElementById("advanceReflectTips");\n'
            '    if (rf) {\n'
            '      var guardR = tObj(adv.ext_guard || {}, state.lang);\n'
            '      var qs = adv.reflection_qs || [];\n'
            '      rf.innerHTML = (qs.length ? ("<ol>" + qs.map(function (q) {\n'
            '        return "<li class=\\"card data-interactive\\">" + withBridge(q) + "</li>";\n'
            '      }).join("") + "</ol>") : "") + extCapsules(adv.reflection_links, guardR);\n'
            '    }\n'
            '    if (typeof renderAdvanceTheology === "function") { try { renderAdvanceTheology(); } catch (e) {} }',
            1,
        )

    # Update panorama UI labels
    text2 = text2.replace(
        'hdrPanorama: "🗺️ 防迷路全景圖：先看整座福音橋"',
        'hdrPanorama: "🗺️ 福音橋全景（點 6 進程 → 說明＋跳雙手教練）"',
        1,
    )
    text2 = text2.replace(
        'hdrPanorama: "🗺️ Wayfinding Panorama: T1 Gospel Bridge 6 Piers (Vector SVG)"',
        'hdrPanorama: "🗺️ Gospel Bridge Panorama (tap 6 processes → coach)"',
        1,
    )
    text2 = text2.replace(
        'hdrPanorama: "🗺️ Bản Đồ Chống Lạc Đường: 6 Nhịp Cầu Tin Lành (SVG)"',
        'hdrPanorama: "🗺️ Toàn cảnh cầu Tin Lành (chạm 6 tiến trình → huấn luyện)"',
        1,
    )
    text2 = text2.replace(
        'hdrPanorama: "🗺️ Peta Anti-Nyasar: 6 Pilar Jembatan Injil (SVG)"',
        'hdrPanorama: "🗺️ Panorama Jembatan Injil (ketuk 6 proses → pelatih)"',
        1,
    )

    # Expand UI_TEXT zh with progress/more/prev/next/jumpRead
    text2 = text2.replace(
        'back: "← T1 福音橋", draft: "AI 暫譯｜待人審", bridge: "雙語橋",',
        'back: "← 回 T1 過福音橋", progress: "第 1／6 課", prev: "← 上一課", next: "下一課 →", more: "⋯ 更多資源 ▾", jumpRead: "📖 跳至完整課文（靜心讀）↓", draft: "AI 暫譯｜待人審", canon: "🔒 正式譯本鎖定（CUV／KJV／VI 1934／ID AYT）", bridge: "雙語橋",',
        1,
    )
    text2 = text2.replace(
        'back: "← T1 Bridge", draft: "AI Draft · Review", bridge: "Bridge",',
        'back: "← Back to T1 Bridge", progress: "Lesson 1 / 6", prev: "← Prev", next: "Next →", more: "⋯ More ▾", jumpRead: "📖 Jump to full reading ↓", draft: "AI Draft · Review", canon: "🔒 Canon locked (CUV / KJV / VI 1934 / ID AYT)", bridge: "Bridge",',
        1,
    )
    text2 = text2.replace(
        'back: "← Cầu T1", draft: "Bản nháp AI · Chờ duyệt", bridge: "Song ngữ",',
        'back: "← Về T1 Cầu Phúc Âm", progress: "Bài 1／6", prev: "← Trước", next: "Sau →", more: "⋯ Thêm ▾", jumpRead: "📖 Nhảy tới bài đọc ↓", draft: "Bản nháp AI · Chờ duyệt", canon: "🔒 Bản dịch chính thức", bridge: "Song ngữ",',
        1,
    )
    text2 = text2.replace(
        'back: "← Jembatan T1", draft: "Draf AI · Menunggu tinjauan", bridge: "Dwibahasa",',
        'back: "← Kembali ke Jembatan T1", progress: "Pelajaran 1／6", prev: "← Sebelumnya", next: "Berikutnya →", more: "⋯ Lainnya ▾", jumpRead: "📖 Loncat ke bacaan ↓", draft: "Draf AI · Menunggu tinjauan", canon: "🔒 Terjemahan resmi", bridge: "Dwibahasa",',
        1,
    )

    # hdr4Verse should use canon badge not only draft on take/steps
    text2 = text2.replace(
        'document.getElementById("hdr4Verse").innerHTML = ui.hdr4Verse;',
        'document.getElementById("hdr4Verse").innerHTML = (ui.hdr4Verse || "🌐") + \' <span class="pill pill-canon">\' + (ui.canon || "") + "</span>";',
        1,
    )

    # Match: add reset button if missing near match-feedback
    if 'id="btnMatchReset"' not in text2:
        text2 = text2.replace(
            '<div id="match-feedback" class="hidden" style="margin-top:6px;font-size:12px;font-weight:800;"></div>',
            '<div id="match-feedback" class="hidden" style="margin-top:6px;font-size:12px;font-weight:800;"></div>\n'
            '            <button type="button" class="btn-sm" id="btnMatchReset" data-i18n-zh="再玩一次" data-i18n-en="Play again" data-i18n-vi="Chơi lại" data-i18n-id="Main lagi">再玩一次</button>',
            1,
        )

    # CSS for gospel nodes
    if ".gospel-node" not in text2:
        text2 = text2.replace(
            "    .bead-btn.active { outline:3px solid #1d4ed8; outline-offset:2px; }",
            "    .bead-btn.active { outline:3px solid #1d4ed8; outline-offset:2px; }\n"
            "    .gospel-node.primary, .gospel-node.active { background:#1d4ed8 !important; color:#fff !important; border-color:#1d4ed8 !important; }\n"
            "    .map-detail { line-height:1.55; }",
            1,
        )

    return text2


def patch_pack() -> None:
    pack = json.loads(JP.read_text(encoding="utf-8"))
    assets = pack.setdefault("assets", {})
    hero = assets.get("hero_webp") or "../../images/t4/T4-T1-L1_hero_notext.webp"
    assets["hero_webp"] = hero
    assets["hero_images"] = {
        "default": hero,
        "child": hero,
        "advance": hero,
    }
    pack["updated"] = "2026-12-11"
    pc = pack.setdefault("proto_content", {})
    child = pc.setdefault("child", {})
    child.setdefault(
        "parent_tip",
        {
            "zh-Hant": "👨‍👩‍👧 家長／老師陪玩提示：先一起看四格故事，再玩集星與配對；答錯先擁抱再重試。",
            "en": "👨‍👩‍👧 Parent/Teacher tip: Read the story together, then stars & matching; hug first when wrong.",
            "vi": "👨‍👩‍👧 Gợi ý phụ huynh: xem truyện rồi chơi sao & ghép; ôm trước khi thử lại.",
            "id": "👨‍👩‍👧 Tips orang tua: baca cerita lalu bintang & mencocokkan; peluk dulu jika salah.",
        },
    )
    child.setdefault(
        "goals",
        {
            "story": {
                "zh-Hant": "🎯 教導目標：明白天父差耶穌搭橋回家。",
                "en": "🎯 Goal: Father God sent Jesus to build the bridge home.",
                "vi": "🎯 Mục tiêu: Cha sai Chúa Giê-xu bắc cầu về nhà.",
                "id": "🎯 Tujuan: Bapa mengutus Yesus membangun jembatan pulang.",
            },
            "stars": {
                "zh-Hant": "🎯 教導目標：用身體記住救恩骨架。",
                "en": "🎯 Goal: Remember the gospel outline with the body.",
                "vi": "🎯 Mục tiêu: Nhớ khung Tin Lành bằng động tác.",
                "id": "🎯 Tujuan: Mengingat kerangka Injil dengan gerakan.",
            },
            "match": {
                "zh-Hant": "🎯 教導目標：把故事畫面配對正確。",
                "en": "🎯 Goal: Match story pictures correctly.",
                "vi": "🎯 Mục tiêu: Ghép đúng hình câu chuyện.",
                "id": "🎯 Tujuan: Mencocokkan gambar cerita.",
            },
        },
    )
    adv = pc.setdefault("advance", {})
    adv.setdefault(
        "ext_guard",
        {
            "zh-Hant": "外部背景參考（需連線開啟；神學立場依所屬教會）",
            "en": "External background only (online required; theology follows your local church).",
            "vi": "Tham khảo bên ngoài (cần mạng; lập trường theo hội thánh).",
            "id": "Referensi eksternal (perlu daring; teologi mengikuti gereja setempat).",
        },
    )
    adv.setdefault(
        "reflection_qs",
        [
            {
                "zh-Hant": "約 3:16 的「愛」若只剩情緒，會少掉哪一段十架代價？",
                "en": "If 'love' in John 3:16 becomes mere emotion, what Cross cost is missing?",
                "vi": "Nếu 'yêu' trong Giăng 3:16 chỉ còn cảm xúc, phần thập tự nào bị bỏ sót?",
                "id": "Jika 'kasih' di Yoh 3:16 hanya emosi, biaya Salib apa yang hilang?",
            },
            {
                "zh-Hant": "「獨生子」與「凡信的人」如何同時守護神的主權與人的回應？",
                "en": "How do 'only Son' and 'whoever believes' uphold both God's initiative and human response?",
                "vi": "Làm sao 'Con một' và 'hễ ai tin' cùng giữ sáng kiến của Chúa và đáp ứng của người?",
                "id": "Bagaimana 'Anak Tunggal' dan 'barangsiapa percaya' menjaga inisiatif Allah dan respons manusia?",
            },
        ],
    )
    adv.setdefault(
        "reflection_links",
        [
            {
                "href": "https://en.wikipedia.org/wiki/John_3:16",
                "title": {
                    "zh-Hant": "Wikipedia · John 3:16",
                    "en": "Wikipedia · John 3:16",
                    "vi": "Wikipedia · John 3:16",
                    "id": "Wikipedia · John 3:16",
                },
            }
        ],
    )
    # Add links on greek terms if missing
    for term in adv.get("greek_terms") or []:
        if "links" in term:
            continue
        w = term.get("word", "")
        if "agap" in w.lower() or "ēgapēsen" in w:
            term["links"] = [
                {
                    "href": "https://en.wikipedia.org/wiki/Agape",
                    "title": {
                        "zh-Hant": "Wikipedia · Agape",
                        "en": "Wikipedia · Agape",
                        "vi": "Wikipedia · Agape",
                        "id": "Wikipedia · Agape",
                    },
                },
                {
                    "href": "https://biblehub.com/greek/25.htm",
                    "title": {
                        "zh-Hant": "BibleHub · G25",
                        "en": "BibleHub · G25",
                        "vi": "BibleHub · G25",
                        "id": "BibleHub · G25",
                    },
                },
            ]
        elif "monogen" in w.lower():
            term["links"] = [
                {
                    "href": "https://en.wikipedia.org/wiki/Monogen%C4%93s",
                    "title": {
                        "zh-Hant": "Wikipedia · Monogenēs",
                        "en": "Wikipedia · Monogenēs",
                        "vi": "Wikipedia · Monogenēs",
                        "id": "Wikipedia · Monogenēs",
                    },
                }
            ]
        elif "pisteu" in w.lower():
            term["links"] = [
                {
                    "href": "https://biblehub.com/greek/4100.htm",
                    "title": {
                        "zh-Hant": "BibleHub · G4100",
                        "en": "BibleHub · G4100",
                        "vi": "BibleHub · G4100",
                        "id": "BibleHub · G4100",
                    },
                }
            ]

    app = pc.setdefault("appendix", {})
    app.setdefault(
        "child_facilitation",
        {
            "zh-Hant": "🧒 兒童遊戲帶領心法：先示範一次再一起玩；答錯先肯定勇氣；時間不夠只做繪本＋集星兩關。",
            "en": "🧒 Kids facilitation: Demo once, then play; affirm courage before retry; if short on time, only storybook + stars.",
            "vi": "🧒 Dẫn dắt thiếu nhi: Làm mẫu rồi chơi cùng; khích lệ trước khi thử lại.",
            "id": "🧒 Fasilitasi anak: Demo sekali lalu main bersama; apresiasi dulu.",
        },
    )

    digest = hashlib.sha256(
        json.dumps(pack, ensure_ascii=False, sort_keys=True).encode("utf-8")
    ).hexdigest()[:12]
    pack["content_hash"] = digest
    if "pillar" not in pack:
        pack["pillar"] = "P1"

    JP.write_text(json.dumps(pack, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    js_body = (
        "/* Auto-built offline study pack — do not network-fetch */\n"
        "(function (g) {\n"
        "  g.B100_T4_STUDY_PACKS = g.B100_T4_STUDY_PACKS || {};\n"
        f"  g.B100_T4_STUDY_PACKS[{json.dumps(pack['unit_id'])}] = {json.dumps(pack, ensure_ascii=False)};\n"
        "  g.B100_STUDY_PACK = g.B100_T4_STUDY_PACKS["
        + json.dumps(pack["unit_id"])
        + "];\n"
        "})(typeof window !== 'undefined' ? window : globalThis);\n"
    )
    JS.write_text(js_body, encoding="utf-8")
    print(f"pack OK hash={digest}")


def main() -> None:
    html = HTML.read_text(encoding="utf-8")
    if 'class="b100-v21-chrome' in html and "GOSPEL_PROCESS" in html:
        print("HTML already looks patched; re-applying pack only if needed")
    else:
        HTML.write_text(patch_html(html), encoding="utf-8")
        print(f"Wrote {HTML}")
    patch_pack()


if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""One-shot generator: languages/interactive/t4/T4-T1-L2.html (V2 5-tab shell)."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "languages" / "interactive" / "t4" / "T4-T1-L2.html"

READING_STUB = """<!-- B100-READING:START 由 docs/curriculum/t1/L2.md 經 scripts/inject_curriculum_reading.py --track t1 產生；請改 .md 再重跑，勿直接改此區 -->
<details class="b100-reading zh-mother-details" id="sec-reading">
<summary><span>📖 完整課文（靜心讀）</span><span class="b100r-meta">點此展開</span></summary>
<div class="b100r-body"><p>完整閱讀將在下次編修母稿後同步至本區。</p></div>
</details>
<!-- B100-READING:END -->
<!-- B100-READING-ANCHOR：inject_curriculum_reading.py 插入點；勿刪 -->"""

TABS_STUB = """<!-- B100-TABS:START 由 docs/curriculum/t1/L2.child.md、docs/curriculum/t1/L2.advance.md、docs/curriculum/t1/L2.teacher.md 經 scripts/inject_curriculum_reading.py --track t1 產生；請改 .md 再重跑，勿直接改此區 -->
<!-- B100-TABS:END -->"""

INLINE_CSS = """
    :root {
      --c-t1:#1d4ed8; --c-std:#2563eb; --c-cld:#059669; --c-adv:#4338ca; --c-app:#475569; --c-4l:#0f766e;
      --bg-page:#f1f5f9; --bg-card:#fff; --ink-main:#0f172a; --ink-sub:#475569; --line:#cbd5e1;
      --blue:#1d4ed8; --green:#047857; --text-body:#334155;
    }
    *{box-sizing:border-box} [hidden]{display:none!important}
    html{scroll-behavior:smooth;overflow-x:hidden}
    body{margin:0;font-family:"Microsoft JhengHei","PingFang TC","Noto Sans TC",system-ui,sans-serif;background:var(--bg-page);color:var(--ink-main);font-weight:500;line-height:1.65;font-size:14.5px;max-width:100%;overflow-x:hidden}
    .container{max-width:960px;margin:0 auto;padding:0 12px}
    a{color:var(--blue)} button{font:inherit;cursor:pointer}
    .site-header{position:relative;z-index:20;background:#fff;border-bottom:1px solid var(--line)}
    .header-inner{padding:8px 12px;display:flex;flex-direction:column;gap:6px}
    .header-top{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px}
    .brand{display:flex;align-items:center;gap:8px}
    .brand-logo{width:32px;height:32px;border-radius:9px;background:linear-gradient(135deg,#1d4ed8,#4338ca);color:#fff;font-weight:800;font-size:11px;display:flex;align-items:center;justify-content:center}
    .brand-title{margin:0;font-size:14.5px;font-weight:800;line-height:1.25}
    .brand-sub{font-size:10.5px;font-weight:700;color:var(--c-t1)}
    .course-chrome{display:flex;flex-wrap:wrap;align-items:center;gap:8px;font-size:11.5px;font-weight:700;color:var(--ink-sub);padding:4px 0 2px;border-bottom:1px dashed var(--line)}
    .course-chrome a{color:#1d4ed8;text-decoration:none;font-weight:800}
    .course-chrome .tag-a{background:#e7f6ed;color:#1b5e3b;border-radius:999px;padding:2px 8px;font-size:10px;font-weight:800}
    .pill-strip{display:flex;align-items:center;gap:6px;overflow-x:auto;white-space:nowrap;-webkit-overflow-scrolling:touch;scrollbar-width:none;padding-right:16px}
    .pill-strip::-webkit-scrollbar{display:none}
    .mini-tab{display:inline-flex;align-items:center;gap:5px;padding:4px 10px;border-radius:999px;font-size:12px;font-weight:800;border:1.5px solid var(--line);background:#f8fafc;color:var(--ink-sub);cursor:pointer;flex-shrink:0;text-decoration:none}
    .mini-tab.t1.active{background:var(--c-t1);color:#fff;border-color:var(--c-t1)}
    .lang-controls{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px}
    .lang-pills{display:flex;flex-wrap:wrap;gap:6px}
    .lang-btn{border:1.5px solid var(--line);background:#fff;color:var(--ink-sub);border-radius:999px;padding:3px 10px;font-size:12px;font-weight:800}
    .lang-btn.active{background:#0f172a;color:#fff;border-color:#0f172a}
    .bridge-wrap{display:inline-flex;align-items:center;gap:6px;font-size:12px;font-weight:700;color:var(--ink-sub)}
    .bridge-select{font:inherit;font-size:12px;font-weight:700;padding:3px 8px;border-radius:8px;border:1.5px solid var(--line)}
    .pill{display:inline-flex;align-items:center;font-size:11.5px;font-weight:800;padding:2px 8px;border-radius:999px;background:#f8fafc;border:1px solid var(--line)}
    .pill-draft{background:#fffbeb;color:#b45309;border-color:#fde68a}
    main{padding:12px 0 42px} .stack{display:flex;flex-direction:column;gap:14px}
    .card,.section-card{background:var(--bg-card);border:1px solid #dbe3ef;border-radius:16px;padding:14px 16px;box-shadow:0 3px 12px -4px rgba(15,23,42,.06)}
    .section-card h2{margin:0 0 10px;font-size:15.5px;font-weight:800}
    .hero-card{background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px}
    .hero-grid{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:12px;align-items:center}
    .hero-img-box{border-radius:12px;overflow:hidden;border:1px solid var(--line);background:#f8fafc}
    .hero-title{margin:0 0 6px;font-size:clamp(16px,3.5vw,20px);font-weight:900}
    .takehome{margin:0 0 8px;font-size:13.5px;color:var(--text-body);font-weight:700}
    .verse-box{background:#fffbeb;border:1px solid #fde68a;border-radius:12px;padding:10px 12px}
    .verse-ref{font-size:12px;font-weight:800;color:#92400e}
    .verse-text{margin:4px 0 0;font-size:14px;font-weight:700;line-height:1.55}
    .bridge-sub{display:block;margin-top:4px;font-size:12px;color:#64748b;font-weight:600}
    .badge-worship{display:inline-block;margin:6px 0 8px;padding:6px 10px;border-radius:10px;background:#f5f3ff;border:1px solid #c4b5fd;font-size:12.5px;font-weight:700;color:#5b21b6}
    .micro-card{margin-top:8px;padding:10px 12px;border-radius:12px;background:linear-gradient(135deg,#eff6ff,#ecfdf5);border:1px solid #93c5fd;font-size:13px;font-weight:600}
    .tabs-sticky{position:sticky;top:0;z-index:40;background:rgba(241,245,249,.97);padding:8px 0 10px;margin:0 0 12px;backdrop-filter:blur(8px);border-bottom:1px solid var(--line);box-shadow:0 2px 10px rgba(15,23,42,.05)}
    .tabs-grid{display:flex;gap:8px;overflow-x:auto;-webkit-overflow-scrolling:touch;scrollbar-width:none;padding-bottom:2px}
    .tabs-grid::-webkit-scrollbar{display:none}
    .tab-btn{flex:0 0 auto;min-width:max-content;border:2px solid var(--line);background:#fff;color:var(--ink-sub);border-radius:14px;padding:10px 14px;font-size:13.5px;font-weight:800;box-shadow:0 2px 6px rgba(15,23,42,.04)}
    .tab-btn[data-tab=\"standard\"].active{background:var(--c-std);color:#fff;border-color:var(--c-std)}
    .tab-btn[data-tab=\"child\"].active{background:var(--c-cld);color:#fff;border-color:var(--c-cld)}
    .tab-btn[data-tab=\"advance\"].active{background:var(--c-adv);color:#fff;border-color:var(--c-adv)}
    .tab-btn[data-tab=\"appendix\"].active{background:var(--c-app);color:#fff;border-color:var(--c-app)}
    .tab-btn[data-tab=\"fourlang\"].active{background:var(--c-4l);color:#fff;border-color:var(--c-4l)}
    .panel{display:none}.panel.active{display:flex;flex-direction:column;gap:14px}
    .block-hint{margin:0 0 10px;font-size:12.5px;font-weight:700;color:#64748b}
    .grid-2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
    .grid-3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
    .box-soft{background:#f8fafc;border:1px solid var(--line);border-radius:10px;padding:10px}
    .box-tint-blue{background:#eff6ff;border:1px solid #bfdbfe;border-radius:10px;padding:10px}
    .box-tint-green{background:#ecfdf5;border:1px solid #a7f3d0;border-radius:10px;padding:10px}
    .box-tint-amber{background:#fffbeb;border:1px solid #fde68a;border-radius:10px;padding:10px}
    .box-tint-indigo{background:#eef2ff;border:1px solid #c7d2fe;border-radius:10px;padding:10px}
    .btn-sm{border:1.5px solid var(--line);background:#fff;border-radius:999px;padding:5px 12px;font-size:12.5px;font-weight:800;color:var(--ink-sub)}
    .btn-sm.primary{background:#1d4ed8;color:#fff;border-color:#1d4ed8}
    .turn-stage{border-radius:16px;padding:14px;transition:background .4s,border-color .4s;border:2px solid #cbd5e1}
    .turn-stage.tone-mist{background:linear-gradient(135deg,#f1f5f9,#e2e8f0)}
    .turn-stage.tone-pause{background:linear-gradient(135deg,#fff7ed,#ffedd5);border-color:#fdba74}
    .turn-stage.tone-dawn{background:linear-gradient(135deg,#fffbeb,#ecfdf5);border-color:#fcd34d}
    .turn-pills{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}
    .turn-pill{border:1.5px solid var(--line);background:#fff;border-radius:999px;padding:5px 12px;font-size:12px;font-weight:800}
    .turn-pill.active{background:#1d4ed8;color:#fff;border-color:#1d4ed8}
  .range-row{margin:10px 0} input[type=range]{width:100%}
  .child-card{border-color:#6ee7b7;background:linear-gradient(180deg,#ecfdf5,#fff)}
  .adv-card{border-color:#a5b4fc;background:linear-gradient(180deg,#eef2ff,#fff)}
  .app-card{border-color:#cbd5e1}
  .story-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
  .story-panel{border:1px solid var(--line);border-radius:12px;padding:10px;background:#fff;font-size:13px;font-weight:700}
  .story-num{display:inline-block;background:#065f46;color:#fff;font-size:11px;font-weight:800;padding:2px 8px;border-radius:999px;margin-bottom:6px}
  .bar-track{height:8px;background:#d1fae5;border-radius:999px;overflow:hidden}
  .bar-fill{height:100%;background:#059669;border-radius:999px;transition:width .25s}
  .theo-card,.excuse-card{border:1px solid #e2e8f0;border-radius:12px;padding:10px 12px;background:#fff;margin:6px 0}
  .theo-card .w{color:#dc2626;font-weight:800;font-size:13px}.theo-card .t{color:#047857;font-weight:700;font-size:13px;margin-top:4px}
  .excuse-card .q{font-weight:800;color:#1e3a8a}.excuse-card .a{margin-top:6px;font-size:13px;color:#334155;font-weight:600}
  .hymn-card{padding:10px 12px;border:1px solid #ddd6fe;background:#f5f3ff;border-radius:10px;margin-top:8px;font-size:13px}
  .lang4-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
  .lang4-card{border:1px solid var(--line);border-radius:12px;padding:10px;background:#fff}
  .lang4-filters{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 10px;font-size:12.5px;font-weight:800}
  .lang4-guide{margin:0 0 10px;padding:10px 12px;border-radius:12px;background:#ecfdf5;border:1px solid #99f6e4;font-size:13px;font-weight:700;color:#0f766e}
  .mother-foreign-hint{font-size:12.5px;font-weight:800;color:#b45309;margin:0 0 8px}
  .redbox{border:2px solid #fca5a5;background:#fef2f2;border-radius:12px;padding:10px 12px;font-size:13px;font-weight:600;color:#991b1b}
  .input-box,textarea{width:100%;font:inherit;border:1.5px solid var(--line);border-radius:10px;padding:8px 10px}
  table{width:100%;border-collapse:collapse;font-size:13px} th,td{border:1px solid #e2e8f0;padding:6px 8px;vertical-align:top} th{background:#f8fafc}
  .diag-bar{margin-top:14px;padding:10px 12px;border-radius:12px;background:#ecfdf5;border:1px solid #a7f3d0;font-size:12.5px}
  .diag-bar[hidden]{display:none!important}
  @media(max-width:680px){.hero-grid,.grid-2,.grid-3,.story-grid,.lang4-grid{grid-template-columns:1fr}}
"""

PAGE_JS = r"""
(function () {
  var LESSON = "T4-T1-L2";
  var pack = (window.B100_T4_STUDY_PACKS || {})[LESSON];
  if (!pack) { console.error("pack missing"); return; }
  window.B100_STUDY_PACK = pack;
  var SH = window.B100V2Shell || {};
  var tObj = SH.tObj || function (o, lang) {
    if (!o) return "";
    if (typeof o === "string") return o;
    return o[lang] || o["zh-Hant"] || o.en || "";
  };
  var escapeHtml = SH.escapeHtml || function (s) {
    return String(s || "").replace(/[&<>"']/g, function (c) {
      return ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c];
    });
  };
  function withBridge(obj) {
    if (SH.withBridge) return SH.withBridge(obj, state.lang, state.bridge);
    var main = tObj(obj, state.lang);
    if (state.bridge === "off" || state.bridge === state.lang) return escapeHtml(main);
    var sub = tObj(obj, state.bridge);
    if (!sub || sub === main) return escapeHtml(main);
    return escapeHtml(main) + '<span class="bridge-sub">' + escapeHtml(sub) + "</span>";
  }
  var UI = {
    "zh-Hant": {
      draft: "AI 暫譯｜待人審", canon: "🔒 正式譯本鎖定（CUV／KJV／VI 1934／ID AYT）", bridge: "雙語橋",
      back: "← 回 T1 過福音橋", progress: "第 2／6 課", prev: "← 上一課", next: "下一課 →", more: "⋯ 更多資源 ▾",
      jumpRead: "📖 跳至完整課文（靜心讀）↓", save: "儲存", yes: "是", no: "否",
      matchOk: "✓ 配對成功！", matchNo: "再試一次～", matchReset: "再玩一次",
      tabs: { standard: "📘 標準版", child: "🧒 兒童版", advance: "🔎 進深版", appendix: "📋 教師附錄", fourlang: "🌐 四語對照" },
      hdr: {
        turn: "🔄 180° 轉向光互動", sin2: "🎯 罪的兩面", repent: "🪜 悔改五步", gest: "✋ 本課手勢（6 步）",
        action: "🎯 帶走一個行動", pray: "🙏 禱告", hymn: "🎵 詩歌提示", quiz: "🪞 自我回顧（非考試）",
        story: "🎨 四格故事", acts: "🎮 活動", climb: "⭐ 是非集星", match: "🧩 配對", life: "🏠 生活行動",
        ctx: "① 經文與歷史脈絡", words: "② 原文字詞研究", theo: "③ 系統神學對照 & 信仰張力",
        heal: "④ 錯誤神觀醫治", reflect: "⑤ 思辨提問", extend: "⑥ 延伸查考",
        sched: "⏱️ 帶課節奏", worship: "⛪ 主日敬拜對照", props: "🧰 道具", stick: "💬 卡點話術",
        excuse: "🔎 藉口拆解", red: "🛡️ 牧養紅框", safety: "🆘 安全界線", note: "本機備課筆記",
        childLead: "🧒 兒童遊戲帶領心法", verse4: "🌐 本課經文四語", take4: "🗣️ 帶走一句", step4: "✋ 手勢四語表"
      }
    },
    en: {
      draft: "AI Draft · Review", canon: "🔒 Canon locked (CUV / KJV / VI 1934 / ID AYT)", bridge: "Bridge",
      back: "← Back to T1 Bridge", progress: "Lesson 2 / 6", prev: "← Prev", next: "Next →", more: "⋯ More ▾",
      jumpRead: "📖 Jump to full reading ↓", save: "Save", yes: "Yes", no: "No",
      matchOk: "✓ Matched!", matchNo: "Try again", matchReset: "Play again",
      tabs: { standard: "📘 Standard", child: "🧒 Child", advance: "🔎 Advance", appendix: "📋 Teacher", fourlang: "🌐 4-Lang" },
      hdr: {
        turn: "🔄 180° Turnaround", sin2: "🎯 Two Sides of Sin", repent: "🪜 Five Steps", gest: "✋ Gestures (6)",
        action: "🎯 One Action", pray: "🙏 Prayer", hymn: "🎵 Hymn cue", quiz: "🪞 Self-check",
        story: "🎨 4-Frame Story", acts: "🎮 Activities", climb: "⭐ Yes/No Stars", match: "🧩 Matching", life: "🏠 Life Action",
        ctx: "① Context", words: "② Word Study", theo: "③ Theology & Tension",
        heal: "④ Healing False Views", reflect: "⑤ Reflection", extend: "⑥ Further Study",
        sched: "⏱️ Schedule", worship: "⛪ Worship Bridge", props: "🧰 Props", stick: "💬 Sticking Points",
        excuse: "🔎 Excuses", red: "🛡️ Red Box", safety: "🆘 Safety", note: "Local teacher note",
        childLead: "🧒 Kids facilitation", verse4: "🌐 Lesson verses (4 langs)", take4: "🗣️ Take-home", step4: "✋ Gesture table"
      }
    },
    vi: {
      draft: "Bản nháp AI · Chờ duyệt", canon: "🔒 Bản dịch chính thức (CUV／KJV／VI 1934／ID AYT)", bridge: "Song ngữ",
      back: "← Về T1 Cầu Phúc Âm", progress: "Bài 2／6", prev: "← Trước", next: "Sau →", more: "⋯ Thêm ▾",
      jumpRead: "📖 Nhảy tới bài đọc ↓", save: "Lưu", yes: "Có", no: "Không",
      matchOk: "✓ Ghép đúng!", matchNo: "Thử lại", matchReset: "Chơi lại",
      tabs: { standard: "📘 Chuẩn", child: "🧒 Thiếu nhi", advance: "🔎 Chuyên sâu", appendix: "📋 Giáo viên", fourlang: "🌐 4 Ngôn ngữ" },
      hdr: {
        turn: "🔄 Quay 180°", sin2: "🎯 Hai mặt tội lỗi", repent: "🪜 Năm bước", gest: "✋ Động tác (6)",
        action: "🎯 Hành động", pray: "🙏 Cầu nguyện", hymn: "🎵 Thánh ca", quiz: "🪞 Tự ôn",
        story: "🎨 Truyện 4 khung", acts: "🎮 Hoạt động", climb: "⭐ Có/Không", match: "🧩 Ghép đôi", life: "🏠 Sống đạo",
        ctx: "① Bối cảnh", words: "② Từ ngữ gốc", theo: "③ Thần học & căng thẳng",
        heal: "④ Chữa quan điểm sai", reflect: "⑤ Suy ngẫm", extend: "⑥ Tra cứu thêm",
        sched: "⏱️ Nhịp dạy", worship: "⛪ Thờ phượng", props: "🧰 Đạo cụ", stick: "💬 Kẹt điểm",
        excuse: "🔎 Bao biện", red: "🛡️ Khung đỏ", safety: "🆘 An toàn", note: "Ghi chú giáo viên",
        childLead: "🧒 Dẫn dắt thiếu nhi", verse4: "🌐 Kinh văn 4 ngữ", take4: "🗣️ Mang về", step4: "✋ Bảng động tác"
      }
    },
    id: {
      draft: "Draf AI · Menunggu tinjauan", canon: "🔒 Terjemahan resmi (CUV／KJV／VI 1934／ID AYT)", bridge: "Dwibahasa",
      back: "← Kembali ke Jembatan T1", progress: "Pelajaran 2／6", prev: "← Sebelumnya", next: "Berikutnya →", more: "⋯ Lainnya ▾",
      jumpRead: "📖 Loncat ke bacaan ↓", save: "Simpan", yes: "Ya", no: "Tidak",
      matchOk: "✓ Cocok!", matchNo: "Coba lagi", matchReset: "Main lagi",
      tabs: { standard: "📘 Standar", child: "🧒 Anak", advance: "🔎 Lanjutan", appendix: "📋 Guru", fourlang: "🌐 4 Bahasa" },
      hdr: {
        turn: "🔄 Berbalik 180°", sin2: "🎯 Dua Sisi Dosa", repent: "🪜 Lima Langkah", gest: "✋ Gestur (6)",
        action: "🎯 Satu Tindakan", pray: "🙏 Doa", hymn: "🎵 Nyanyian", quiz: "🪞 Renungan",
        story: "🎨 Cerita 4 bingkai", acts: "🎮 Aktivitas", climb: "⭐ Ya/Tidak", match: "🧩 Mencocokkan", life: "🏠 Aksi hidup",
        ctx: "① Konteks", words: "② Studi kata", theo: "③ Teologi & ketegangan",
        heal: "④ Menyembuhkan pandangan salah", reflect: "⑤ Refleksi", extend: "⑥ Studi lanjut",
        sched: "⏱️ Jadwal", worship: "⛪ Ibadah", props: "🧰 Alat", stick: "💬 Kendala",
        excuse: "🔎 Alasan", red: "🛡️ Kotak merah", safety: "🆘 Keamanan", note: "Catatan guru",
        childLead: "🧒 Fasilitasi anak", verse4: "🌐 Ayat 4 bahasa", take4: "🗣️ Bawa pulang", step4: "✋ Tabel gestur"
      }
    }
  };
  function listWithBridge(itemsByLang) {
    var mains = (itemsByLang && itemsByLang[state.lang]) || (itemsByLang && itemsByLang["zh-Hant"]) || [];
    return mains.map(function (x, i) {
      var obj = {};
      ["zh-Hant", "en", "vi", "id"].forEach(function (lg) {
        var arr = (itemsByLang && itemsByLang[lg]) || [];
        obj[lg] = arr[i] != null ? arr[i] : x;
      });
      return '<li class="data-interactive">' + withBridge(obj) + "</li>";
    }).join("");
  }
  function extCapsules(links, guardText) {
    if (!links || !links.length) return "";
    var html = '<div class="ext-capsule">' + links.map(function (l) {
      return '<a href="' + escapeHtml(l.href) + '" target="_blank" rel="noopener">' + withBridge(l.title || {}) + "</a>";
    }).join("") + "</div>";
    if (guardText) html += '<p class="ext-guard">' + escapeHtml(guardText) + "</p>";
    return html;
  }
  var state = {
    lang: (SH.getSiteLang && SH.getSiteLang()) || "zh-Hant",
    bridge: (SH.getSiteBridge && SH.getSiteBridge()) || "off",
    tab: "standard",
    turnIdx: 0
  };
  var pc = pack.proto_content || {};
  var matchSel = null;

  function canonMap(lang) {
    return { "zh-Hant": "cuv", en: "kjv", vi: "vi1934", id: "id_ayt" }[lang] || "cuv";
  }
  function verseFromKey(key, lang) {
    var row = (window.B100CanonVerses && B100CanonVerses.get) ? B100CanonVerses.get(key) : null;
    if (!row) return { ref: key, text: "" };
    var ck = canonMap(lang);
    return { ref: row["ref_" + (lang === "zh-Hant" ? "zh" : lang)] || row.ref_zh || key, text: row[ck] || "" };
  }

  function turnFromSlider(val) {
    var v = Number(val);
    if (v >= 135) return 2;
    if (v >= 45) return 1;
    return 0;
  }

  function renderTurnaround() {
    var stages = pc.turnaround_stages || [];
    var st = stages[state.turnIdx] || stages[0] || {};
    var box = document.getElementById("turnStage");
    if (box) {
      box.className = "turn-stage card data-interactive tone-" + (st.tone || "mist");
    }
    var el;
    el = document.getElementById("turnLabel"); if (el) el.innerHTML = withBridge(st.label || {});
    el = document.getElementById("turnHeadline"); if (el) el.innerHTML = withBridge(st.headline || {});
    el = document.getElementById("turnDesc"); if (el) el.innerHTML = withBridge(st.desc || {});
    var vk = st.verse_key || pack.scripture_primary.key;
    var vv = verseFromKey(vk, state.lang);
    el = document.getElementById("turnVerseRef"); if (el) el.textContent = vv.ref;
    el = document.getElementById("turnVerseText"); if (el) {
      var vt = escapeHtml(vv.text);
      if (state.bridge !== "off" && state.bridge !== state.lang) {
        var vb = verseFromKey(vk, state.bridge);
        vt += '<span class="bridge-sub">' + escapeHtml(vb.ref + ": " + vb.text) + "</span>";
      }
      el.innerHTML = vt;
    }
    document.querySelectorAll(".turn-pill").forEach(function (b) {
      b.classList.toggle("active", Number(b.getAttribute("data-turn")) === state.turnIdx);
    });
    var slider = document.getElementById("turnSlider");
    if (slider && document.activeElement !== slider) {
      var ang = (st.angle != null) ? st.angle : (state.turnIdx === 2 ? 180 : state.turnIdx === 1 ? 90 : 0);
      slider.value = String(ang);
    }
  }

  function renderQuiz() {
    var quiz = pack.quiz || [];
    var box = document.getElementById("quizList");
    if (!box) return;
    box.innerHTML = quiz.map(function (q, qi) {
      var opts = q.options;
      var optList = Array.isArray(opts) ? opts : (opts && (opts[state.lang] || opts["zh-Hant"])) || [];
      return '<div class="card data-interactive" style="margin-bottom:8px;"><div style="font-weight:800;margin-bottom:6px;">' + withBridge(q.question || q.q) +
        '</div>' + optList.map(function (op, oi) {
          return '<button type="button" class="btn-sm quiz-opt" data-qi="' + qi + '" data-oi="' + oi + '" style="margin:3px;">' + withBridge(typeof op === "string" ? { "zh-Hant": op, en: op, vi: op, id: op } : op) + "</button>";
        }).join("") + '<div class="quiz-tip" data-qi="' + qi + '" style="font-size:12.5px;margin-top:6px;color:#047857;"></div></div>';
    }).join("");
  }

  function renderChild() {
    var ui = UI[state.lang] || UI["zh-Hant"];
    var c = pc.child || {};
    var tip = document.getElementById("childParentTip");
    if (tip) tip.innerHTML = withBridge(c.parent_tip || {});
    var g = c.goals || {};
    var elg;
    elg = document.getElementById("goalStory"); if (elg) elg.innerHTML = withBridge(g.story || {});
    elg = document.getElementById("goalClimb"); if (elg) elg.innerHTML = withBridge(g.climb || {});
    elg = document.getElementById("goalMatch"); if (elg) elg.innerHTML = withBridge(g.match || {});
    var chBox = document.getElementById("childStoryHeroBox");
    if (chBox) {
      var chSrc = (pack.assets && pack.assets.hero_images && pack.assets.hero_images.child) || "";
      if (chSrc) {
        chBox.hidden = false;
        if (!chBox.querySelector("img") || chBox.querySelector("img").getAttribute("src") !== chSrc) {
          chBox.innerHTML = '<img id="childStoryImg" src="' + escapeHtml(chSrc) + '" alt="" />';
        }
      } else {
        chBox.hidden = true;
        chBox.innerHTML = "";
      }
    }
    var sg = document.getElementById("storyGrid");
    if (sg) {
      sg.innerHTML = (c.story_frames || []).map(function (fr, i) {
        return '<article class="story-panel card data-interactive"><span class="story-num">' + (i + 1) + '/4</span><div>' + withBridge(fr) + "</div></article>";
      }).join("");
    }
    var act = document.getElementById("childActivities");
    if (act) act.innerHTML = "<ul>" + (c.activities || []).map(function (x) { return "<li class=\"card data-interactive\">" + withBridge(x) + "</li>"; }).join("") + "</ul>";
    var climb = document.getElementById("childClimbList");
    if (climb) {
      climb.innerHTML = (c.climb_qs || []).map(function (item, i) {
        return '<div class="box-soft data-interactive" data-climb="' + i + '"><div style="font-weight:800;margin-bottom:6px;">' + withBridge(item.q) +
          '</div><button type="button" class="btn-sm climb-yes" data-i="' + i + '" data-yn="1">' + escapeHtml(ui.yes) + "</button> " +
          '<button type="button" class="btn-sm climb-no" data-i="' + i + '" data-yn="0">' + escapeHtml(ui.no) + "</button>" +
          '<div class="climb-fb" data-i="' + i + '" style="font-size:12px;margin-top:4px;"></div></div>';
      }).join("");
    }
    renderChildStars();
    renderMatch();
    var el = document.getElementById("childAction"); if (el) el.innerHTML = withBridge(c.action || {});
    el = document.getElementById("childReassure"); if (el) el.innerHTML = withBridge(c.reassurance || {});
    var resetBtn = document.getElementById("btnMatchReset");
    if (resetBtn) resetBtn.textContent = ui.matchReset;
  }

  function renderChildStars() {
    var c = pc.child || {};
    var saved = JSON.parse(localStorage.getItem("b100_l2_climb_stars") || "{}");
    var total = (c.climb_qs || []).length;
    var done = 0;
    (c.climb_qs || []).forEach(function (item, i) { if (saved["c" + i]) done++; });
    var el = document.getElementById("childStarScore");
    if (!el || !total) return;
    var msgs = { "zh-Hant": "⭐ 集星：", en: "⭐ Stars: ", vi: "⭐ Sao: ", id: "⭐ Bintang: " };
    el.textContent = (msgs[state.lang] || msgs.en) + done + " / " + total;
  }

  function renderMatch() {
    var pairs = (pc.child && pc.child.match_pairs) || [];
    var left = document.getElementById("matchLeft");
    var right = document.getElementById("matchRight");
    if (!left || !right) return;
    left.innerHTML = pairs.map(function (p) {
      return '<button type="button" class="btn-sm match-left card data-interactive" data-id="' + p.id + '">' + withBridge(p.left) + "</button>";
    }).join("");
    var rights = pairs.slice().sort(function () { return Math.random() - 0.5; });
    right.innerHTML = rights.map(function (p) {
      return '<button type="button" class="btn-sm match-right card data-interactive" data-id="' + p.id + '">' + withBridge(p.right) + "</button>";
    }).join("");
    matchSel = null;
    var fb = document.getElementById("matchFeedback"); if (fb) fb.textContent = "";
  }

  function renderAdvance() {
    var adv = pc.advance || {};
    var guard = tObj(adv.ext_guard || {}, state.lang);
    var el = document.getElementById("advContext"); if (el) el.innerHTML = "<p class=\"card data-interactive\">" + withBridge(adv.context || {}) + "</p>";
    var ws = document.getElementById("wordStudyList");
    if (ws) ws.innerHTML = (adv.word_study || []).map(function (w) {
      return '<div class="box-tint-indigo card data-interactive theo-card"><strong>' + escapeHtml(w.term) + "</strong><p style=\"margin:4px 0 0;font-size:13px;\">" +
        withBridge(w.gloss || {}) + "</p><p style=\"margin:6px 0 0;font-size:12.5px;color:#475569;\">" + withBridge(w.note || {}) + "</p>" +
        extCapsules(w.links, guard) + "</div>";
    }).join("");
    var tn = document.getElementById("tensionsBox");
    if (tn) tn.innerHTML = (adv.tensions || []).map(function (t) {
      return '<div class="card data-interactive"><strong>' + withBridge(t.title || {}) + "</strong><p style=\"margin:6px 0 0;\">" + withBridge(t.body || {}) + "</p>" +
        extCapsules(t.links, guard) + "</div>";
    }).join("");
    filterTheo();
    var rq = document.getElementById("reflectQs");
    if (rq) {
      rq.innerHTML = "<ol>" + (adv.reflection_qs || []).map(function (q) {
        return "<li class=\"card data-interactive\">" + withBridge(q) + "</li>";
      }).join("") + "</ol>" + extCapsules(adv.reflection_links, guard);
    }
    var links = document.getElementById("cRadiantLinks");
    if (links) links.innerHTML = (adv.c_radiant_links || []).map(function (l) {
      return '<a class="btn-sm" href="' + escapeHtml(l.href) + '" target="_blank" rel="noopener">' + withBridge(l.title || {}) + "</a> ";
    }).join("") + (guard ? '<p class="ext-guard">' + escapeHtml(guard) + "</p>" : "");
  }

  function filterTheo() {
    var adv = pc.advance || {};
    var q = ((document.getElementById("theoFilter") || {}).value || "").toLowerCase();
    var box = document.getElementById("theoList");
    if (!box) return;
    box.innerHTML = (adv.god_views || []).filter(function (p) {
      if (!q) return true;
      var blob = [tObj(p.w, state.lang), tObj(p.t, state.lang)].join(" ").toLowerCase();
      return blob.indexOf(q) >= 0;
    }).map(function (p) {
      return '<div class="theo-card data-interactive" data-interactive><div class="w">❌ ' + withBridge(p.w || {}) +
        '</div><div class="t">✅ ' + withBridge(p.t || {}) + "</div></div>";
    }).join("");
  }

  function renderAppendix() {
    var app = pc.appendix || {};
    var cf = document.getElementById("childFacilitation");
    if (cf) cf.innerHTML = withBridge(app.child_facilitation || {});
    var sch = document.getElementById("appSchedule");
    if (sch) sch.innerHTML = "<ul>" + (app.schedule || []).map(function (x) { return "<li class=\"card data-interactive\">" + withBridge(x) + "</li>"; }).join("") + "</ul>";
    var el = document.getElementById("appWorship"); if (el) el.innerHTML = withBridge(app.worship_guide || {});
    el = document.getElementById("appProps"); if (el) el.innerHTML = withBridge(app.props || {});
    var sp = document.getElementById("stickingPoints");
    if (sp) sp.innerHTML = (app.sticking_points || []).map(function (x) {
      return '<details class="card data-interactive"><summary>' + withBridge(x.q) + "</summary><p style=\"margin:8px 0 0;\">" + withBridge(x.a) + "</p></details>";
    }).join("");
    filterExcuses();
    el = document.getElementById("redBox"); if (el) el.innerHTML = withBridge(app.do_not_use_redbox || {});
    var sl = document.getElementById("safetyLines");
    if (sl) sl.innerHTML = "<ul>" + (app.safety_lines || []).map(function (x) { return "<li class=\"card data-interactive\">" + withBridge(x) + "</li>"; }).join("") + "</ul>";
  }

  function filterExcuses() {
    var app = pc.appendix || {};
    var q = ((document.getElementById("excuseSearch") || {}).value || "").toLowerCase();
    var box = document.getElementById("excuseList");
    if (!box) return;
    box.innerHTML = (app.excuses || []).filter(function (x) {
      if (!q) return true;
      return [tObj(x.q, state.lang), tObj(x.a, state.lang)].join(" ").toLowerCase().indexOf(q) >= 0;
    }).map(function (x) {
      return '<div class="excuse-card data-interactive" data-interactive><div class="q">' + withBridge(x.q) +
        '</div><div class="a">' + withBridge(x.a) + "</div></div>";
    }).join("");
  }

  function renderFourlang() {
    var langsAll = ["zh-Hant", "en", "vi", "id"];
    var langs = langsAll.filter(function (lg) {
      var cb = document.querySelector('#lang4Filters input[data-lang4="' + lg + '"]');
      return !cb || cb.checked;
    });
    if (!langs.length) langs = langsAll.slice();
    var srcLabel = { "zh-Hant": "CUV", en: "KJV", vi: "VI 1934", id: "ID AYT" };
    var lessonVerses = (SH.getLessonVerses) ? SH.getLessonVerses(LESSON) :
      ((window.B100CanonVerses && B100CanonVerses.getForLesson) ? B100CanonVerses.getForLesson(LESSON) : []);
    var grid = document.getElementById("verse4Grid");
    if (grid) {
      grid.innerHTML = lessonVerses.map(function (item) {
        var row = item.data || {};
        return '<div class="lang4-card" style="grid-column:1/-1;"><strong>' + escapeHtml((SH.pickCanonRef ? SH.pickCanonRef(row, "zh-Hant") : (row.ref_zh || item.key))) +
          '</strong><div class="lang4-grid" style="margin-top:8px;">' + langs.map(function (lg) {
            var txt = SH.pickCanonText ? SH.pickCanonText(row, lg) : "";
            return '<div data-lang4-col="' + lg + '"><h3 style="margin:0 0 4px;font-size:12px;">' + lg + " · " + (srcLabel[lg] || "") +
              '</h3><p style="margin:0;font-size:13px;font-weight:700;">' + escapeHtml(txt) + "</p></div>";
          }).join("") + "</div></div>";
      }).join("");
    }
    var take = document.getElementById("take4Box");
    if (take) take.innerHTML = langs.map(function (lg) {
      return "<p data-lang4-col=\"" + lg + "\"><strong>" + lg + ":</strong> " + escapeHtml(tObj(pc.take_home, lg)) + "</p>";
    }).join("");
    var steps = pc.gestures || [];
    var head = "<tr><th>#</th>" + langs.map(function (lg) { return "<th>" + lg + "</th>"; }).join("") + "</tr>";
    var thead = document.querySelector("#panel-fourlang table thead");
    if (thead) thead.innerHTML = head;
    var body = document.getElementById("steps4Body");
    if (body) body.innerHTML = steps.map(function (s, i) {
      return "<tr><td>" + (s.step || (i + 1)) + "</td>" + langs.map(function (lg) {
        return "<td>" + escapeHtml(tObj(s.title, lg) + " — " + tObj(s.cue, lg)) + "</td>";
      }).join("") + "</tr>";
    }).join("");
  }

  function applyMotherFold() {
    var isZh = state.lang === "zh-Hant";
    var sec = document.getElementById("sec-reading");
    if (sec) {
      sec.classList.toggle("mother-fold-foreign", !isZh);
      if (!isZh) sec.open = false;
    }
    ["details-child-mother", "details-advance-mother", "details-appendix-mother"].forEach(function (id) {
      var d = document.getElementById(id);
      if (!d) return;
      d.classList.toggle("mother-fold-foreign", !isZh);
      if (!isZh) d.open = false;
    });
    ["stdMotherHint", "childMotherHint", "advMotherHint", "appMotherHint"].forEach(function (id) {
      var el = document.getElementById(id); if (el) el.hidden = isZh;
    });
  }

  function mountMothers() {
    [["child", "mount-child-mother"], ["advance", "mount-advance-mother"], ["appendix", "mount-appendix-mother"]].forEach(function (pair) {
      var tpl = document.getElementById("b100-tab-" + pair[0]);
      var mount = document.getElementById(pair[1]);
      if (tpl && mount) mount.innerHTML = tpl.innerHTML;
    });
  }

  function syncChromeLabels(ui) {
    var map = {
      btnBackPillar: ui.back, lessonProgress: ui.progress, btnPrev: ui.prev, btnNext: ui.next,
      btnMore: ui.more, jumpReading: ui.jumpRead, lblBridge: ui.bridge, btnSaveNote: ui.save,
      badgeCanon: ui.canon, badgeDraftTeach: ui.draft
    };
    Object.keys(map).forEach(function (id) {
      var el = document.getElementById(id);
      if (el && map[id]) el.textContent = map[id];
    });
    var hdr = ui.hdr || {};
    Object.keys(hdr).forEach(function (k) {
      var el = document.getElementById("hdr-" + k);
      if (el) el.textContent = hdr[k];
    });
    var draftTeach = document.getElementById("badgeDraftTeach");
    if (draftTeach) draftTeach.hidden = state.lang === "zh-Hant";
  }

  function renderAll() {
    var ui = UI[state.lang] || UI["zh-Hant"];
    syncChromeLabels(ui);
    document.querySelectorAll(".lang-btn").forEach(function (b) {
      b.classList.toggle("active", b.getAttribute("data-lang") === state.lang);
    });
    document.querySelectorAll(".tab-btn").forEach(function (b) {
      var id = b.getAttribute("data-tab");
      b.textContent = (ui.tabs && ui.tabs[id]) || b.textContent;
      b.classList.toggle("active", id === state.tab);
      var panel = document.getElementById("panel-" + id);
      if (panel) panel.classList.toggle("active", id === state.tab);
    });
    document.getElementById("bridgeSelect").value = state.bridge;
    document.getElementById("heroTitle").innerHTML = withBridge(pack.title);
    document.getElementById("heroLead").innerHTML = withBridge(pc.hero_lead || {});
    document.getElementById("heroTakeHome").innerHTML = withBridge(pc.take_home || {});
    document.getElementById("worshipBridge").innerHTML = withBridge(pc.worship_bridge || {});
    document.getElementById("microTheater").innerHTML = withBridge(pc.micro_theater || {});
    var img = document.getElementById("heroImg");
    if (img) {
      var src = (SH.resolveHeroSrc && SH.resolveHeroSrc(pack.assets, state.tab)) ||
        (pack.assets && (pack.assets.hero_webp || (pack.assets.hero_images && pack.assets.hero_images.default))) || "";
      if (src) img.src = src;
    }
    var pk = pack.scripture_primary.key;
    var pv = verseFromKey(pk, state.lang);
    document.getElementById("verseRef").textContent = pv.ref;
    var vt = escapeHtml(pv.text);
    if (state.bridge !== "off" && state.bridge !== state.lang) {
      var pb = verseFromKey(pk, state.bridge);
      vt += '<span class="bridge-sub">' + escapeHtml(pb.ref + ": " + pb.text) + "</span>";
    }
    document.getElementById("verseText").innerHTML = vt;

    var two = pc.sin_two_sides || {};
    document.getElementById("sinCommTitle").innerHTML = withBridge(two.commission_title || {});
    document.getElementById("sinCommList").innerHTML = "<ul>" + listWithBridge(two.commission_items) + "</ul>";
    document.getElementById("sinOmitTitle").innerHTML = withBridge(two.omission_title || {});
    document.getElementById("sinOmitList").innerHTML = "<ul>" + listWithBridge(two.omission_items) + "</ul>";

    document.getElementById("repentSteps").innerHTML = (pc.repent_five_steps || []).map(function (s) {
      return '<div class="card data-interactive"><strong>' + withBridge(s.name || {}) + "</strong> <span style=\"font-size:12px;color:#1d4ed8;\">" + escapeHtml(s.verse || "") +
        '</span><p style="margin:6px 0 0;font-size:13px;">' + withBridge(s.desc || {}) + "</p></div>";
    }).join("");
    document.getElementById("graceNote").innerHTML = withBridge(pc.grace_order_note || {});

    document.getElementById("gesturesGrid").innerHTML = (pc.gestures || []).map(function (g) {
      return '<div class="box-tint-blue card data-interactive"><strong>' + withBridge(g.title || {}) + "</strong><p style=\"margin:4px 0 0;font-size:12.5px;color:#1d4ed8;\">" +
        escapeHtml(g.cue ? tObj(g.cue, state.lang) : "") + " · " + escapeHtml(g.verse_ref || "") + '</p><p style="margin:4px 0 0;">' + withBridge(g.desc || {}) + "</p></div>";
    }).join("");

    document.getElementById("oneAction").innerHTML = withBridge(pc.one_action || {});
    document.getElementById("prayerStd").innerHTML = withBridge(pc.prayer_std || {});
    document.getElementById("prayerShort").innerHTML = withBridge(pc.prayer_short || {});
    document.getElementById("hymnBox").innerHTML = (pack.hymn_refs || []).map(function (h) {
      var title = state.lang === "zh-Hant" ? (h.title_zh || h.title_en) : (h.title_en || h.title_zh);
      return '<div class="hymn-card data-interactive"><strong>🎵 ' + escapeHtml(title || "") + "</strong></div>";
    }).join("");

    renderTurnaround();
    renderQuiz();
    renderChild();
    renderAdvance();
    renderAppendix();
    renderFourlang();
    applyMotherFold();
    if (SH.syncLangButtons) SH.syncLangButtons(state.lang);
    if (SH.syncTabs) SH.syncTabs(state.tab);
    if (SH.syncForeign) SH.syncForeign(state.lang);
    if (SH.syncReadingI18n) SH.syncReadingI18n(LESSON, state.lang);
    if (window.B100ThinShell) {
      window.B100ThinShell.syncForeignDetails(state.lang);
      window.B100ThinShell.hardenExternalLinks();
      window.B100ThinShell.applyDebugBarGate();
    }
    if (SH.mountCourseChrome) SH.mountCourseChrome({ pillar: "t1", lessonId: LESSON, lang: state.lang });
  }

  function bind() {
    document.querySelectorAll(".lang-btn").forEach(function (b) {
      b.addEventListener("click", function () {
        state.lang = b.getAttribute("data-lang");
        if (SH.setSiteLang) SH.setSiteLang(state.lang);
        renderAll();
      });
    });
    document.getElementById("bridgeSelect").addEventListener("change", function (e) {
      state.bridge = e.target.value;
      if (SH.setSiteBridge) SH.setSiteBridge(state.bridge);
      renderAll();
    });
    document.querySelectorAll(".tab-btn").forEach(function (b) {
      b.addEventListener("click", function () {
        state.tab = b.getAttribute("data-tab");
        renderAll();
        window.scrollTo({ top: 0, behavior: "smooth" });
      });
    });
    document.querySelectorAll(".turn-pill").forEach(function (b) {
      b.addEventListener("click", function () {
        state.turnIdx = Number(b.getAttribute("data-turn"));
        renderTurnaround();
      });
    });
    var slider = document.getElementById("turnSlider");
    if (slider) slider.addEventListener("input", function () {
      state.turnIdx = turnFromSlider(slider.value);
      renderTurnaround();
    });
    document.getElementById("quizList").addEventListener("click", function (e) {
      var btn = e.target.closest(".quiz-opt");
      if (!btn) return;
      var qi = Number(btn.getAttribute("data-qi"));
      var oi = Number(btn.getAttribute("data-oi"));
      var q = (pack.quiz || [])[qi];
      var ok = oi === (q && q.answer_index);
      var tip = document.querySelector('.quiz-tip[data-qi="' + qi + '"]');
      if (tip) tip.innerHTML = withBridge((q && q.explanation) || {}) + (ok ? " ✓" : "");
    });
    document.getElementById("childClimbList").addEventListener("click", function (e) {
      var y = e.target.closest(".climb-yes");
      var n = e.target.closest(".climb-no");
      if (!y && !n) return;
      var i = Number((y || n).getAttribute("data-i"));
      var v = (y || n).getAttribute("data-yn") === "1";
      var item = (pc.child.climb_qs || [])[i];
      var ok = item && item.ans === v;
      var saved = JSON.parse(localStorage.getItem("b100_l2_climb_stars") || "{}");
      if (ok) saved["c" + i] = true;
      localStorage.setItem("b100_l2_climb_stars", JSON.stringify(saved));
      var fb = document.querySelector('.climb-fb[data-i="' + i + '"]');
      if (fb) fb.textContent = ok ? "⭐" : "…";
      renderChildStars();
    });
    document.getElementById("matchLeft").addEventListener("click", function (e) {
      var b = e.target.closest(".match-left");
      if (!b || b.classList.contains("matched")) return;
      matchSel = b.getAttribute("data-id");
      document.querySelectorAll(".match-left").forEach(function (x) { x.classList.remove("primary"); });
      b.classList.add("primary");
    });
    document.getElementById("matchRight").addEventListener("click", function (e) {
      var b = e.target.closest(".match-right");
      if (!b || !matchSel || b.classList.contains("matched")) return;
      var ui = UI[state.lang] || UI["zh-Hant"];
      var ok = b.getAttribute("data-id") === matchSel;
      var fb = document.getElementById("matchFeedback");
      if (fb) fb.textContent = ok ? ui.matchOk : ui.matchNo;
      if (ok) {
        b.classList.add("matched");
        b.disabled = true;
        var leftBtn = document.querySelector('.match-left[data-id="' + matchSel + '"]');
        if (leftBtn) { leftBtn.classList.add("matched"); leftBtn.disabled = true; leftBtn.classList.remove("primary"); }
        matchSel = null;
      }
    });
    var resetBtn = document.getElementById("btnMatchReset");
    if (resetBtn) resetBtn.addEventListener("click", function () { renderMatch(); });
    document.getElementById("excuseSearch").addEventListener("input", filterExcuses);
    document.getElementById("theoFilter").addEventListener("input", filterTheo);
    document.querySelectorAll("#lang4Filters input").forEach(function (cb) {
      cb.addEventListener("change", renderFourlang);
    });
    var noteKey = "b100_teacher_note_" + LESSON;
    var ta = document.getElementById("teacherNote");
    if (ta) {
      try { ta.value = localStorage.getItem(noteKey) || ""; } catch (err) {}
      document.getElementById("btnSaveNote").addEventListener("click", function () {
        try { localStorage.setItem(noteKey, ta.value); } catch (err) {}
        document.getElementById("noteStatus").textContent = "✓";
        setTimeout(function () { document.getElementById("noteStatus").textContent = ""; }, 1200);
      });
    }
  }

  if (SH.ensureScrollTopOnEntry) SH.ensureScrollTopOnEntry();
  if (SH.applyPillar) SH.applyPillar("t1");
  mountMothers();
  bind();
  renderAll();
  window.B100FormalV2 = { renderAll: renderAll };
})();
"""

BODY = f"""
<header class="b100-v21-chrome site-header">
  <div class="b100-v22-sticky" id="b100V22Sticky">
    <div class="b100-v21-row1">
      <div class="b100-v21-home">
        <a class="b100-v21-back" id="btnBackPillar" href="../../t4_t1_landing.html">← 回 T1 過福音橋</a>
        <details class="b100-v21-lesson-dd" id="lessonPicker">
          <summary id="lessonProgress">第 2／6 課 ▾</summary>
          <div class="b100-v21-lesson-panel" id="lessonPickerPanel" data-lang-exempt></div>
        </details>
      </div>
      <div class="b100-v21-nav">
        <a class="btn-sm" id="btnPrev" href="T4-T1-L1.html">← 上一課</a>
        <a class="btn-sm" id="btnNext" href="T4-T1-L3.html">下一課 →</a>
        <details class="b100-v21-more">
          <summary id="btnMore">⋯ 更多 ▾</summary>
          <div class="b100-v21-more-panel" id="morePanel" data-lang-exempt></div>
        </details>
      </div>
    </div>
    <div class="b100-v21-sticky-row2">
      <nav class="b100-v2-tabs tabs-grid" aria-label="Lesson tabs">
        <button type="button" class="tab-btn active" data-tab="standard" data-short="標準">📘 標準版</button>
        <button type="button" class="tab-btn" data-tab="child" data-short="兒童">🧒 兒童版</button>
        <button type="button" class="tab-btn" data-tab="advance" data-short="進深">🔎 進深版</button>
        <button type="button" class="tab-btn" data-tab="appendix" data-short="教師">📋 教師附錄</button>
        <button type="button" class="tab-btn" data-tab="fourlang" data-short="四語">🌐 四語對照</button>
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
  </div>
  <section class="b100-v21-hero hero-card card">
    <div class="hero-grid container" style="max-width:960px;margin:0 auto;">
      <div class="hero-img-box"><img id="heroImg" src="assets/t1/T4-T1-L2_hero_notext.webp" alt="" /></div>
      <div>
        <h1 class="hero-title" id="heroTitle" style="font-size:clamp(16px,3.5vw,20px);margin:0 0 6px;"></h1>
        <p class="takehome" id="heroLead"></p>
        <p class="takehome" id="heroTakeHome"></p>
        <div class="badge-worship" id="worshipBridge"></div>
        <div class="micro-card" id="microTheater"></div>
        <div class="verse-box">
          <div class="verse-ref" id="verseRef"></div>
          <p class="verse-text" id="verseText"></p>
        </div>
      </div>
    </div>
  </section>
</header>

<main class="container stack">
  <section class="panel active" id="panel-standard">
    <a class="jump-reading" id="jumpReading" href="#sec-reading">📖 跳至完整課文（靜心讀）↓</a>
    <div id="turnStage" class="turn-stage card data-interactive">
      <h2 id="hdr-turn">🔄 180° 轉向光互動</h2>
      <p class="block-hint" id="turnHint" data-i18n-zh="拖曳滑桿或點三個停靠站，聯動經文與色溫。" data-i18n-en="Drag the slider or tap a stop to sync verse and tone." data-i18n-vi="Kéo thanh trượt hoặc chạm điểm dừng để đồng bộ câu Kinh và tông màu." data-i18n-id="Geser slider atau ketuk titik berhenti untuk menyelaraskan ayat dan warna."></p>
      <div class="turn-pills">
        <button type="button" class="turn-pill" data-turn="0">0°</button>
        <button type="button" class="turn-pill" data-turn="1">90°</button>
        <button type="button" class="turn-pill" data-turn="2">180°</button>
      </div>
      <div class="range-row"><input type="range" id="turnSlider" min="0" max="180" value="0" aria-label="Turnaround angle" /></div>
      <p id="turnLabel" style="font-weight:800;margin:8px 0 4px;"></p>
      <h3 id="turnHeadline" style="margin:0 0 6px;font-size:15px;"></h3>
      <p id="turnDesc" style="margin:0 0 8px;font-size:13.5px;"></p>
      <div class="verse-box"><div id="turnVerseRef" class="verse-ref"></div><p id="turnVerseText" class="verse-text"></p></div>
    </div>
    {READING_STUB}
    <div class="section-card">
      <h2 id="hdr-sin2">🎯 罪的兩面</h2>
      <div class="grid-2">
        <div><h3 id="sinCommTitle" style="margin:0 0 6px;font-size:14px;"></h3><div id="sinCommList"></div></div>
        <div><h3 id="sinOmitTitle" style="margin:0 0 6px;font-size:14px;"></h3><div id="sinOmitList"></div></div>
      </div>
    </div>
    <div class="section-card">
      <h2 id="hdr-repent">🪜 悔改五步</h2>
      <div id="repentSteps" class="stack" style="gap:8px;"></div>
      <p id="graceNote" class="box-tint-amber" style="margin-top:10px;font-size:13px;font-weight:700;"></p>
    </div>
    <div class="section-card">
      <h2 id="hdr-gest">✋ 本課手勢（6 步）</h2>
      <div id="gesturesGrid" class="grid-3"></div>
    </div>
    <p class="mother-foreign-hint" id="stdMotherHint" hidden>📄 外語模式：完整中文課文已收合在下方。</p>
    <div class="section-card"><h2 id="hdr-action">🎯 帶走一個行動</h2><p id="oneAction" class="card data-interactive"></p></div>
    <div class="section-card grid-2">
      <div><h2 id="hdr-pray">🙏 禱告</h2><p id="prayerStd" class="card data-interactive"></p><p id="prayerShort" class="card data-interactive" style="margin-top:8px;font-size:13px;"></p></div>
      <div><h2 id="hdr-hymn">🎵 詩歌提示</h2><div id="hymnBox"></div></div>
    </div>
    <div class="section-card"><h2 id="hdr-quiz">🪞 自我回顧（非考試）</h2><div id="quizList"></div></div>
  </section>

  <section class="panel" id="panel-child">
    <p class="child-parent-tip" id="childParentTip"></p>
    <div class="section-card child-card"><p class="child-goal" id="goalStory"></p><h2 id="hdr-story">🎨 四格故事</h2><div class="child-story-hero" id="childStoryHeroBox" hidden></div><div id="storyGrid" class="story-grid"></div></div>
    <div class="section-card child-card"><h2 id="hdr-acts">🎮 活動</h2><div id="childActivities"></div></div>
    <div class="section-card child-card">
      <p class="child-goal" id="goalClimb"></p>
      <h2 id="hdr-climb">⭐ 是非集星</h2>
      <div id="childClimbList"></div>
      <div id="childStarScore" style="font-weight:800;color:#047857;margin-top:8px;"></div>
    </div>
    <div class="section-card child-card">
      <p class="child-goal" id="goalMatch"></p>
      <h2 id="hdr-match">🧩 配對</h2>
      <div class="grid-2"><div id="matchLeft" class="stack"></div><div id="matchRight" class="stack"></div></div>
      <p id="matchFeedback" style="font-weight:800;margin-top:6px;"></p>
      <button type="button" class="btn-sm" id="btnMatchReset">再玩一次</button>
    </div>
    <div class="section-card child-card"><h2 id="hdr-life">🏠 生活行動</h2><p id="childAction" class="card data-interactive"></p><p id="childReassure" class="card data-interactive" style="margin-top:8px;"></p></div>
    <div class="section-card child-card">
      <p class="mother-foreign-hint" id="childMotherHint" hidden>📄 中文兒童長文已收合。</p>
      <details id="details-child-mother" class="zh-mother-details"><summary id="hdrChildMother">📖 兒童長文（中文）</summary><div id="mount-child-mother"></div></details>
    </div>
  </section>

  <section class="panel" id="panel-advance">
    <div class="section-card adv-card"><h2 id="hdr-ctx">① 經文與歷史脈絡</h2><div id="advContext"></div></div>
    <div class="section-card adv-card"><h2 id="hdr-words">② 原文字詞研究</h2><div id="wordStudyList" class="stack"></div></div>
    <div class="section-card adv-card"><h2 id="hdr-theo">③ 系統神學對照 &amp; 信仰張力</h2><div id="tensionsBox" class="stack"></div></div>
    <div class="section-card adv-card">
      <h2 id="hdr-heal">④ 錯誤神觀醫治</h2>
      <input id="theoFilter" class="input-box" type="search" placeholder="Filter…" />
      <div id="theoList"></div>
    </div>
    <div class="section-card adv-card"><h2 id="hdr-reflect">⑤ 思辨提問</h2><div id="reflectQs"></div></div>
    <div class="section-card adv-card"><h2 id="hdr-extend">⑥ 延伸查考</h2><div id="cRadiantLinks"></div></div>
    <div class="section-card adv-card">
      <p class="mother-foreign-hint" id="advMotherHint" hidden>📄 中文進深長文已收合。</p>
      <details id="details-advance-mother" class="zh-mother-details"><summary id="hdrAdvMother">🔎 進深長文（中文）</summary><div id="mount-advance-mother"></div></details>
    </div>
  </section>

  <section class="panel" id="panel-appendix">
    <div class="section-card app-card"><h2 id="hdr-childLead">🧒 兒童遊戲帶領心法</h2><p id="childFacilitation" class="card data-interactive"></p></div>
    <div class="section-card app-card"><h2 id="hdr-sched">⏱️ 帶課節奏</h2><div id="appSchedule"></div></div>
    <div class="section-card app-card"><h2 id="hdr-worship">⛪ 主日敬拜對照</h2><p id="appWorship" class="card data-interactive"></p></div>
    <div class="section-card app-card"><h2 id="hdr-props">🧰 道具</h2><p id="appProps" class="card data-interactive"></p></div>
    <div class="section-card app-card"><h2 id="hdr-stick">💬 卡點話術</h2><div id="stickingPoints"></div></div>
    <div class="section-card app-card">
      <h2 id="hdr-excuse">🔎 藉口拆解</h2>
      <input id="excuseSearch" class="input-box" type="search" placeholder="Search…" />
      <div id="excuseList"></div>
    </div>
    <div class="section-card app-card"><h2 id="hdr-red">🛡️ 牧養紅框</h2><div id="redBox" class="redbox data-interactive"></div></div>
    <div class="section-card app-card"><h2 id="hdr-safety">🆘 安全界線</h2><div id="safetyLines"></div></div>
    <div class="section-card app-card">
      <label id="hdr-note" style="font-weight:800;font-size:13px;">本機備課筆記</label>
      <textarea id="teacherNote" rows="4"></textarea>
      <button type="button" class="btn-sm" id="btnSaveNote">儲存</button> <span id="noteStatus"></span>
    </div>
    <div class="section-card app-card">
      <p class="mother-foreign-hint" id="appMotherHint" hidden>📄 中文教師長文已收合。</p>
      <details id="details-appendix-mother" class="zh-mother-details"><summary id="hdrAppMother">📋 教師長文（中文）</summary><div id="mount-appendix-mother"></div></details>
    </div>
  </section>

  <section class="panel" id="panel-fourlang">
    <p class="lang4-guide">四語對照頁供備課速查；可用勾選篩選語種。經文為 CUV／KJV／VI 1934／ID AYT 正式譯本。</p>
    <div class="lang4-filters" id="lang4Filters">
      <label><input type="checkbox" data-lang4="zh-Hant" checked /> 繁中 · CUV</label>
      <label><input type="checkbox" data-lang4="en" checked /> EN · KJV</label>
      <label><input type="checkbox" data-lang4="vi" checked /> VI · VI 1934</label>
      <label><input type="checkbox" data-lang4="id" checked /> ID · AYT</label>
    </div>
    <div class="section-card"><h2 id="hdr-verse4">🌐 本課經文四語 <span class="pill pill-canon" id="badgeCanon">🔒 正式譯本鎖定（CUV／KJV／VI 1934／ID AYT）</span></h2><div class="lang4-grid" id="verse4Grid"></div></div>
    <div class="section-card"><h2 id="hdr-take4">🗣️ 帶走一句 <span class="pill pill-draft" id="badgeDraftTeach" hidden>AI 暫譯｜待人審</span></h2><div id="take4Box"></div></div>
    <div class="section-card"><h2 id="hdr-step4">✋ 手勢四語表 <span class="pill pill-draft">AI 暫譯｜待人審</span></h2>
      <div style="overflow-x:auto;"><table><thead><tr><th>#</th><th>ZH</th><th>EN</th><th>VI</th><th>ID</th></tr></thead><tbody id="steps4Body"></tbody></table></div>
    </div>
  </section>

  {TABS_STUB}

  <div id="self-check-bar" class="diag-bar" hidden></div>
</main>

<script src="shared/t4_course_nav.js"></script>
<script src="shared/t4_thin_shell.js"></script>
<script src="shared/t4_v2_shell.js"></script>
<script src="packs/T4-T1-L2_study_pack.js"></script>
<script src="packs/T4-T1-L2_reading_i18n.js"></script>
<script src="../../../js/b100_canon_verses.js"></script>
<script>
{PAGE_JS}
</script>
"""

def main() -> None:
    html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>T4-T1-L2｜罪與悔改：隔離與歸回</title>
  <link rel="stylesheet" href="shared/t4_v2_shell.css" />
  <style>{INLINE_CSS}</style>
</head>
<body>
{BODY}
</body>
</html>
"""
    OUT.write_text(html, encoding="utf-8")
    print(f"Wrote {OUT} ({len(html.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
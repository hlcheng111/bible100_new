# -*- coding: utf-8 -*-
"""Reusable declarative page builder for T4 (Spiritual Armor · Armor Rack, L1–L10).

Each lesson n (1..10) only needs a compact entry in LESSON_META (title_zh, gest, hdr_a, hdr_b,
widget_a, widget_b). Widget types:
  - ("stage", "<pc_key>") : multi-position selector cards + live detail card (worship / steps / join)
  - ("flip",  "<pc_key>") : interactive 2-column flip-card grid + optional care_note
  - ("prompt","<pc_key>") : reflection intro paragraph above the local confession/question note box
  - ("grad",  "grad_card"): L10 graduation relay block (T3 -> T4) + hides Next button
"""
from __future__ import annotations

from pathlib import Path

import gen_t4_t1_l2_v2_page as base

from _t4_parity_packs import ARMOR, LESSONS as T4_LESSONS, _DRAFT
from _t4_parity_scenes import get_scene

ROOT = Path(__file__).resolve().parents[1]
PAGE_DIR = ROOT / "languages" / "interactive" / "t4"

T4_CSS = """
    :root { --c-t4:#c2410c; --c-t4b:#1d4ed8; --c-t4soft:#ffedd5; }
    .brand-logo{background:linear-gradient(135deg,#c2410c,#1d4ed8)!important}
    .brand-sub{color:var(--c-t4)!important}
    .t3-stage{border-radius:16px;padding:14px;border:2px solid #fdba74;background:linear-gradient(135deg,#ffedd5,#eff6ff)}
    .t3-pos-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:8px;margin:10px 0}
    .t3-pos-card{border:2px solid #fed7aa;border-radius:14px;padding:11px 12px;background:#fff;cursor:pointer;text-align:left;min-height:78px;transition:border-color .15s,box-shadow .15s}
    .t3-pos-card.on{border-color:#c2410c;background:linear-gradient(180deg,#ffedd5,#fff);box-shadow:0 0 0 2px rgba(194,65,12,.18)}
    .t3-detail{border:2px solid #93c5fd;border-radius:14px;padding:12px 14px;background:#f8fafc;margin-top:8px}
    .t3-detail p{margin:6px 0;font-size:13.5px}
    .t3-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin:10px 0}
    .t3-card{border:2px solid #fed7aa;border-radius:14px;padding:12px;background:#fff;cursor:pointer;text-align:left;min-height:86px;transition:border-color .15s,background .15s}
    .t3-card.on,.t3-card.open{border-color:#c2410c;background:linear-gradient(180deg,#fff7ed,#fff);box-shadow:0 0 0 2px rgba(194,65,12,.14)}
    .t3-card .flip-back{display:none;margin-top:8px;font-size:13px;font-weight:700;color:#1e293b}
    .t3-card.open .flip-back{display:block}
    .confess-box{border:2px dashed #fb923c;border-radius:14px;padding:12px;background:#fff7ed;margin-top:10px}
    .confess-box textarea{width:100%;min-height:72px;border:1px solid #fdba74;border-radius:8px;padding:8px;font:inherit;background:#fff}
    .action48{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin-top:8px}
    .highlight-card{border-top:5px solid #c2410c}
    .source-note{border-left:5px solid #1d4ed8;padding:10px 12px;background:#eff6ff;border-radius:0 12px 12px 0;margin:8px 0;font-size:13px;font-weight:700}
    .t4-coach-wrap{margin:10px 0;border-radius:14px;overflow:hidden;border:2px solid #fed7aa;background:#fff}
    .t4-coach-wrap svg{display:block;width:100%;max-width:100%;height:auto}
    @media(max-width:680px){.t3-grid,.t3-pos-grid{grid-template-columns:1fr}}
"""

CONFESS_BOX_HTML = """
      <div class="confess-box data-interactive">
        <h3 id="prayerCardTitle" style="margin:0 0 6px;font-size:15px;"></h3>
        <label id="prayerCardPrompt" for="prayerCardInput" style="font-weight:800;font-size:13px;display:block;margin-bottom:4px;"></label>
        <textarea id="prayerCardInput" rows="3"></textarea>
        <p id="prayerCardHint" class="block-hint" style="margin-top:6px;"></p>
        <p id="prayerCardCare" style="font-size:13px;font-weight:700;color:#3730a3;"></p>
        <button type="button" class="btn-sm primary" id="btnSavePrayer">儲存</button>
        <span id="prayerSaveStatus" style="font-weight:800;color:#047857;margin-left:6px;"></span>
      </div>
"""

HIGHLIGHT_BODY = """
    <div class="section-card">
      <h2 id="hdr-highlights">✨ 三張重點卡</h2>
      <div id="highlightGrid" class="grid-3"></div>
    </div>
    <div class="section-card">
      <h2 id="hdr-action48">✅ 48 小時行動</h2>
      <div class="action48">
        <button type="button" class="btn-sm primary" id="btnAction48">打卡</button>
        <span id="action48Status" style="font-weight:800;"></span>
      </div>
    </div>
"""

CHILD_EXTRA = """
    <div class="section-card child-card data-interactive" id="childReplayBox">
      <h2 id="hdr-childReplay">🔄 再玩一次</h2>
      <p id="childReplayHint" class="block-hint"></p>
      <button type="button" class="btn-sm primary" id="btnChildReplay">再玩一次</button>
    </div>
"""


def _widget_html(slot: str, kind: str, hdr_zh: str, include_confess: bool = False) -> str:
    hdr_id = f"hdr-stage{slot}"
    intro_id = f"intro{slot}"
    grid_id = f"grid{slot}"
    care_id = f"care{slot}"
    detail_id = f"detail{slot}"
    tail = CONFESS_BOX_HTML if include_confess else ""
    if kind == "stage":
        cls = "t3-stage card data-interactive" if slot == "A" else "section-card data-interactive"
        return f"""
    <div id="boxStage{slot}" class="{cls}">
      <h2 id="{hdr_id}">{hdr_zh}</h2>
      <p id="{intro_id}" class="block-hint"></p>
      <div class="t3-pos-grid" id="{grid_id}"></div>
      <div id="armorCoachWrap" class="t4-coach-wrap data-interactive" aria-live="polite"><!--COACH-SVG--></div>
      <div class="t3-detail" id="{detail_id}"></div>
      <p id="{care_id}" class="source-note" hidden></p>{tail}
    </div>
"""
    if kind == "flip":
        cls = "t3-stage card data-interactive" if slot == "A" else "section-card data-interactive"
        return f"""
    <div id="boxStage{slot}" class="{cls}">
      <h2 id="{hdr_id}">{hdr_zh}</h2>
      <p id="{intro_id}" class="block-hint"></p>
      <div class="t3-grid" id="{grid_id}"></div>
      <p id="{care_id}" class="source-note" hidden></p>{tail}
    </div>
"""
    if kind == "prompt":
        return f"""
    <div id="boxStage{slot}" class="section-card data-interactive">
      <h2 id="{hdr_id}">{hdr_zh}</h2>
      <p id="{intro_id}" class="block-hint"></p>{tail}
    </div>
"""
    if kind == "grad":
        return f"""
    <div id="boxStage{slot}" class="section-card data-interactive">
      <h2 id="{hdr_id}">{hdr_zh}</h2>
      <p id="{intro_id}" class="block-hint"></p>
      <p class="action48">
        <a class="btn-sm" id="linkBackT3" href="../../t4_t3_landing.html">回看 T3 認信路</a>
        <a class="btn-sm primary" id="linkGoT4" href="../../t4_t4_landing.html">前往 T4 穿戴架</a>
      </p>{tail}
    </div>
"""
    raise ValueError(f"Unknown widget kind: {kind}")


def _widget_js(slot: str, kind: str, pc_key: str) -> tuple[str, str, str]:
    """Return (fn_def_js, call_js, bind_js) for slot 'A' or 'B'."""
    intro_id = f"intro{slot}"
    grid_id = f"grid{slot}"
    care_id = f"care{slot}"
    detail_id = f"detail{slot}"
    fn_name = f"renderWidget{slot}"
    if kind == "stage":
        state_key = f"pos{slot}"
        attr = f"pos-{slot.lower()}"
        fn_js = f"""
  function {fn_name}() {{
    var src = pc.{pc_key} || {{}};
    var intro = document.getElementById("{intro_id}");
    if (intro) intro.innerHTML = withBridge(src.intro || {{}});
    var list = src.positions || [];
    if (!state.{state_key} && list.length) state.{state_key} = list[0].id;
    var grid = document.getElementById("{grid_id}");
    if (grid) {{
      grid.innerHTML = list.map(function (p) {{
        var on = state.{state_key} === p.id ? " on" : "";
        var badge = p.badge ? '<div style="font-size:11.5px;font-weight:800;color:#4338ca;margin-bottom:3px;">' + withBridge(p.badge) + "</div>" : "";
        return '<button type="button" class="t3-pos-card' + on + '" data-{attr}="' + escapeHtml(p.id) + '">' +
          badge + '<strong>' + escapeHtml(p.icon || "") + " " + withBridge(p.label || {{}}) + "</strong></button>";
      }}).join("");
    }}
    var cur = list.filter(function (p) {{ return p.id === state.{state_key}; }})[0] || list[0] || {{}};
    var detail = document.getElementById("{detail_id}");
    if (detail) {{
      var rows = [];
      if (cur.creed) rows.push('<p><strong>📜</strong> ' + withBridge(cur.creed) + "</p>");
      if (cur.steps) rows.push('<p><strong>✋</strong> ' + withBridge(cur.steps) + "</p>");
      if (cur.worship) rows.push('<p><strong>⛪</strong> ' + withBridge(cur.worship) + "</p>");
      if (cur.join) rows.push('<p><strong>🙋</strong> ' + withBridge(cur.join) + "</p>");
      detail.innerHTML = rows.join("");
    }}
    var idx = 0;
    for (var xi = 0; xi < list.length; xi++) {{ if (list[xi].id === state.{state_key}) idx = xi; }}
    updateArmorCoach(idx);
    var care = document.getElementById("{care_id}");
    if (care) {{
      if (src.care_note) {{ care.hidden = false; care.innerHTML = withBridge(src.care_note); }}
      else {{ care.hidden = true; }}
    }}
  }}
"""
        bind_js = f"""
    var elGrid{slot} = document.getElementById("{grid_id}");
    if (elGrid{slot}) elGrid{slot}.addEventListener("click", function (e) {{
      var btn = e.target.closest("[data-{attr}]");
      if (!btn) return;
      state.{state_key} = btn.getAttribute("data-{attr}");
      {fn_name}();
    }});
"""
        return fn_js, f"{fn_name}();", bind_js

    if kind == "flip":
        state_key = f"flip{slot}"
        attr = f"flip-{slot.lower()}"
        fn_js = f"""
  function {fn_name}() {{
    var src = pc.{pc_key} || {{}};
    var intro = document.getElementById("{intro_id}");
    if (intro) intro.innerHTML = withBridge(src.intro || {{}});
    var grid = document.getElementById("{grid_id}");
    if (grid) {{
      grid.innerHTML = (src.items || []).map(function (card) {{
        var open = (state.{state_key} || {{}})[card.id] ? " open" : "";
        return '<button type="button" class="t3-card' + open + '" data-{attr}="' + escapeHtml(card.id) + '">' +
          '<div style="font-weight:900;font-size:15.5px;">' + withBridge(card.front || {{}}) + "</div>" +
          '<div class="flip-back">' + withBridge(card.back || {{}}) + "</div></button>";
      }}).join("");
    }}
    var care = document.getElementById("{care_id}");
    if (care) {{
      if (src.care_note) {{ care.hidden = false; care.innerHTML = withBridge(src.care_note); }}
      else {{ care.hidden = true; }}
    }}
  }}
"""
        bind_js = f"""
    var elGrid{slot} = document.getElementById("{grid_id}");
    if (elGrid{slot}) elGrid{slot}.addEventListener("click", function (e) {{
      var btn = e.target.closest("[data-{attr}]");
      if (!btn) return;
      state.{state_key} = state.{state_key} || {{}};
      var id = btn.getAttribute("data-{attr}");
      state.{state_key}[id] = !state.{state_key}[id];
      {fn_name}();
    }});
"""
        return fn_js, f"{fn_name}();", bind_js

    if kind == "prompt":
        fn_js = f"""
  function {fn_name}() {{
    var src = pc.{pc_key} || {{}};
    var intro = document.getElementById("{intro_id}");
    if (intro) intro.innerHTML = withBridge(src.intro || {{}});
  }}
"""
        return fn_js, f"{fn_name}();", ""

    if kind == "grad":
        fn_js = f"""
  function {fn_name}() {{
    var g = pc.{pc_key} || {{}};
    var intro = document.getElementById("{intro_id}");
    if (intro) intro.innerHTML = withBridge(g.intro || {{}});
    var b3 = document.getElementById("linkBackT3");
    if (b3) {{
      b3.textContent = tObj(g.back_t3 || {{}}, state.lang) || b3.textContent;
      if (g.href_t3) b3.setAttribute("href", g.href_t3);
    }}
    var g4 = document.getElementById("linkGoT4");
    if (g4) {{
      g4.textContent = tObj(g.go_t4 || {{}}, state.lang) || g4.textContent;
      if (g.href_t4) g4.setAttribute("href", g.href_t4);
    }}
    var nxt = document.getElementById("btnNext");
    if (nxt) {{ nxt.hidden = true; nxt.style.display = "none"; }}
  }}
"""
        return fn_js, f"{fn_name}();", ""

    raise ValueError(f"Unknown widget kind: {kind}")


LESSON_META: dict[int, dict] = {
    1: {
        "title_zh": "爭戰本質與穿戴總覽",
        "gest": (
            "✋ 全套 7 步・由頭到手穿戴圖",
            "✋ Full 7-Step Armor · Head to Hands",
            "✋ Trọn 7 bước · Mặc giáp từ đầu đến tay",
            "✋ 7 Langkah · Perlengkapan kepala ke tangan",
        ),
        "hdr_a": (
            "🛡️ 八個步驟 × 主日敬拜穿戴橋",
            "🛡️ Eight Steps × Sunday Worship Bridge",
            "🛡️ Tám bước × Cầu nối thờ phượng Chúa Nhật",
            "🛡️ Delapan Langkah × Jembatan Ibadah Minggu",
        ),
        "hdr_b": (
            "🎯 五防一攻 × 迷思拆解（點卡翻面）",
            "🎯 Five Defend · One Attack × Myth Busters (Flip)",
            "🎯 Năm phòng · Một tấn công × Gỡ hiểu lầm (Lật thẻ)",
            "🎯 Lima Lindung · Satu Serang × Membongkar Mitis (Balik kartu)",
        ),
        "widget_a": ("stage", "armor_steps"),
        "widget_b": ("flip", "armor_truths"),
        "progress": ("第 1／10 課", "Lesson 1 / 10", "Bài 1／10", "Pelajaran 1／10"),
        "hero_img": "../../images/t4/t4/v3/v3_s039_five_plus_one.jpg",
        "prev": "../../t4_t4_landing.html",
        "next": "T4-T4-L2.html",
    },
}


def register_lesson(n: int, meta: dict) -> None:
    """Allow batch scripts for L2–L10 to register compact lesson configs cleanly."""
    LESSON_META[n] = meta


def _hdr_stage_sub(n: int, d: dict) -> tuple[tuple[str, str, str, str], tuple[str, str, str, str]]:
    game = d.get("game_label", "本課走位").split("｜")[-1].strip()
    ha = (
        f"🛡️ {game} × 主日敬拜橋",
        f"🛡️ {game} × Sunday Worship Bridge",
        f"🛡️ {game} × Cầu nối Chúa Nhật",
        f"🛡️ {game} × Jembatan Ibadah Minggu",
    )
    hb = (
        "🎯 重點真理 × 常見藉口（點卡翻面）",
        "🎯 Key Truths × Pushbacks (Flip Cards)",
        "🎯 Lẽ thật × Lời biện minh (Lật thẻ)",
        "🎯 Kebenaran × Alasan Umum (Balik kartu)",
    )
    if n == 10:
        hb = (
            "🎓 T4 十課結業 → 繼續每日穿戴",
            "🎓 T4 Complete · Daily Practice",
            "🎓 Hoàn thành T4 · Tập hàng ngày",
            "🎓 Selesai T4 · Latihan harian",
        )
    return ha, hb


def _gest_tuple(n: int, d: dict) -> tuple[str, str, str, str]:
    if n in (1, 10):
        return (
            "✋ 全套 7 步・由頭到手穿戴圖" if n == 1 else "✋ 全套 7 步・一生穿戴操練",
            "✋ Full 7-Step Armor · Head to Hands" if n == 1 else "✋ Full 7 Steps · Lifetime Practice",
            "✋ Trọn 7 bước · Mặc giáp từ đầu đến tay" if n == 1 else "✋ Trọn 7 bước · Tập suốt đời",
            "✋ 7 Langkah · Perlengkapan kepala ke tangan" if n == 1 else "✋ 7 Langkah · Latihan seumur hidup",
        )
    if n == 8:
        return (
            "✋ 經文次序・六件互補走位",
            "✋ Scripture Order · Six Pieces Together",
            "✋ Thứ tự Kinh Thánh · Sáu món bổ khuyết",
            "✋ Urutan Alkitab · Enam bagian saling melengkapi",
        )
    focus = {2: 1, 3: 2, 4: 3, 5: 4, 6: 5, 7: 6, 9: 7}.get(n, 1)
    zh, _g, en, vi, _ = ARMOR[focus]
    return (
        f"✋ 第 {focus} 步・{zh}",
        f"✋ Step {focus} · {en}",
        f"✋ Bước {focus} · {zh}",
        f"✋ Langkah {focus} · {en}",
    )


def _bootstrap_lesson_meta_2_10() -> None:
    for n in range(2, 11):
        d = _DRAFT[n]
        ha, hb = _hdr_stage_sub(n, d)
        prev_h = "../../t4_t4_landing.html" if n == 1 else f"T4-T4-L{n - 1}.html"
        next_h = "../../t4_t4_landing.html" if n == 10 else f"T4-T4-L{n + 1}.html"
        widget_b: tuple[str, str] = ("grad", "grad_card") if n == 10 else ("flip", "armor_truths")
        LESSON_META[n] = {
            "title_zh": d["title"],
            "gest": _gest_tuple(n, d),
            "hdr_a": ha,
            "hdr_b": hb,
            "widget_a": ("stage", "armor_steps"),
            "widget_b": widget_b,
            "progress": (f"第 {n}／10 課", f"Lesson {n} / 10", f"Bài {n}／10", f"Pelajaran {n}／10"),
            "hero_img": d.get("hero_img", "../../images/t4/t4/v3/v3_s039_five_plus_one.jpg"),
            "prev": prev_h,
            "next": next_h,
        }


_bootstrap_lesson_meta_2_10()


def replace_between(text: str, start: str, end: str, replacement: str) -> str:
    i = text.find(start)
    j = text.find(end, i)
    if i < 0 or j < 0:
        raise ValueError(f"replace_between failed: {start!r} .. {end!r}")
    return text[:i] + replacement + text[j:]


def build_page_js(n: int, coach_js: str = "") -> str:
    meta = LESSON_META[n]
    unit = f"T4-T4-L{n}"
    prog = meta.get(
        "progress",
        (f"第 {n}／10 課", f"Lesson {n} / 10", f"Bài {n}／10", f"Pelajaran {n}／10"),
    )
    gest = meta["gest"]
    ha, hb = meta["hdr_a"], meta["hdr_b"]
    wa_kind, wa_key = meta["widget_a"]
    wb_kind, wb_key = meta["widget_b"]

    wa_fn, wa_call, wa_bind = _widget_js("A", wa_kind, wa_key)
    wb_fn, wb_call, wb_bind = _widget_js("B", wb_kind, wb_key)

    key_note = f"b100_t4_l{n}_note"
    key_act = f"b100_t4_l{n}_action48"
    key_stars = f"b100_t4_l{n}_climb_stars"

    js = base.PAGE_JS
    js = js.replace('var LESSON = "T4-T1-L2";', f'var LESSON = "{unit}";')
    js = js.replace('pillar: "t1"', 'pillar: "t4"')
    js = js.replace('applyPillar("t1")', 'applyPillar("t4")')
    js = js.replace('b100_l2_climb_stars', key_stars)
    js = js.replace('progress: "第 2／6 課"', f'progress: "{prog[0]}"')
    js = js.replace('progress: "Lesson 2 / 6"', f'progress: "{prog[1]}"')
    js = js.replace('progress: "Bài 2／6"', f'progress: "{prog[2]}"')
    js = js.replace('progress: "Pelajaran 2／6"', f'progress: "{prog[3]}"')
    js = js.replace('back: "← 回 T1 過福音橋"', 'back: "← 回 T4 穿戴架"')
    js = js.replace('back: "← Back to T1 Bridge"', 'back: "← Back to T4 Armor Rack"')
    js = js.replace('back: "← Về T1 Cầu Phúc Âm"', 'back: "← Về T4 Giá Trang Bị"')
    js = js.replace('back: "← Kembali ke Jembatan T1"', 'back: "← Kembali ke Rak Perlengkapan T4"')
    js = js.replace('gest: "✋ 本課手勢（6 步）"', f'gest: "{gest[0]}"')
    js = js.replace('gest: "✋ Gestures (6)"', f'gest: "{gest[1]}"')
    js = js.replace('gest: "✋ Động tác (6)"', f'gest: "{gest[2]}"')
    js = js.replace('gest: "✋ Gestur (6)"', f'gest: "{gest[3]}"')

    headers = {
        'turn: "🔄 180° 轉向光互動", sin2: "🎯 罪的兩面", repent: "🪜 悔改五步"':
            f'stageA: "{ha[0]}", stageB: "{hb[0]}", highlights: "✨ 三張重點卡", action48: "✅ 48 小時行動", childReplay: "🔄 再玩一次"',
        'turn: "🔄 180° Turnaround", sin2: "🎯 Two Sides of Sin", repent: "🪜 Five Steps"':
            f'stageA: "{ha[1]}", stageB: "{hb[1]}", highlights: "✨ Three Highlights", action48: "✅ 48-hour action", childReplay: "🔄 Play again"',
        'turn: "🔄 Quay 180°", sin2: "🎯 Hai mặt tội lỗi", repent: "🪜 Năm bước"':
            f'stageA: "{ha[2]}", stageB: "{hb[2]}", highlights: "✨ Ba điểm chính", action48: "✅ Hành động 48 giờ", childReplay: "🔄 Chơi lại"',
        'turn: "🔄 Berbalik 180°", sin2: "🎯 Dua Sisi Dosa", repent: "🪜 Lima Langkah"':
            f'stageA: "{ha[3]}", stageB: "{hb[3]}", highlights: "✨ Tiga sorotan", action48: "✅ Aksi 48 jam", childReplay: "🔄 Main lagi"',
    }
    for old, new in headers.items():
        js = js.replace(old, new)

    # Harden climb_stars localStorage in renderChildStars & bind against Gate 13 storage errors
    js = js.replace(
        f'var saved = JSON.parse(localStorage.getItem("{key_stars}") || "{{}}");',
        f'var saved = (state.climbSaved || {{}}); try {{ saved = JSON.parse(localStorage.getItem("{key_stars}") || "{{}}"); }} catch (err) {{}}',
    )
    js = js.replace(
        f'if (ok) saved["c" + i] = true;\n      localStorage.setItem("{key_stars}", JSON.stringify(saved));',
        f'if (ok) {{ saved["c" + i] = true; state.climbSaved = saved; }}\n      try {{ localStorage.setItem("{key_stars}", JSON.stringify(saved)); }} catch (err) {{}}',
    )

    # Normalize Advance & Appendix field aliases so compact packs never leave empty containers
    js = js.replace(
        "escapeHtml(w.term)",
        '(typeof w.term === "object" ? withBridge(w.term) : escapeHtml(w.term))',
    )
    js = js.replace("(adv.reflection_qs || [])", "(adv.reflection_qs || adv.reflect || [])")
    js = js.replace("withBridge(app.child_facilitation || {})", "withBridge(app.child_facilitation || app.child_lead || {})")
    js = js.replace("withBridge(app.worship_guide || {})", "withBridge(app.worship_guide || app.worship_notes || {})")
    js = js.replace(
        'el = document.getElementById("appProps"); if (el) el.innerHTML = withBridge(app.props || {});',
        'el = document.getElementById("appProps"); if (el) { el.innerHTML = Array.isArray(app.props) ? '
        '("<ul>" + app.props.map(function (p) { return "<li>" + withBridge(p) + "</li>"; }).join("") + "</ul>") : '
        'withBridge(app.props || {}); }',
    )

    coach_block = f"""
  function updateArmorCoach(stepIdx) {{
    var i = typeof stepIdx === "number" ? stepIdx : 0;
    try {{
{coach_js}
    }} catch (err) {{}}
  }}
"""
    helper_js = coach_block + f"""
  function _confessSrc() {{
    return pc.confess_card || pc.prayer_card || {{}};
  }}
  function loadConfessCard() {{
    var key = _confessSrc().storage_key || "{key_note}";
    try {{ return localStorage.getItem(key) || ""; }} catch (err) {{ return ""; }}
  }}
  function saveConfessCard(text) {{
    var key = _confessSrc().storage_key || "{key_note}";
    try {{ localStorage.setItem(key, text || ""); return true; }} catch (err) {{ return false; }}
  }}
  function loadAction48() {{
    var key = (pc.action48 && pc.action48.storage_key) || "{key_act}";
    try {{ return localStorage.getItem(key) === "1"; }} catch (err) {{ return false; }}
  }}
  function saveAction48(on) {{
    var key = (pc.action48 && pc.action48.storage_key) || "{key_act}";
    try {{ localStorage.setItem(key, on ? "1" : "0"); }} catch (err) {{}}
  }}
{wa_fn}
{wb_fn}
  function renderConfessCardUI() {{
    var ui = UI[state.lang] || UI["zh-Hant"];
    var card = _confessSrc();
    var title = document.getElementById("prayerCardTitle");
    if (title) title.innerHTML = withBridge(card.title || {{}});
    var prompt = document.getElementById("prayerCardPrompt");
    if (prompt) prompt.innerHTML = withBridge(card.prompt || {{}});
    var input = document.getElementById("prayerCardInput");
    if (input && document.activeElement !== input) {{
      input.value = loadConfessCard() || tObj(card.placeholder || {{}}, state.lang);
      input.setAttribute("placeholder", tObj(card.placeholder || {{}}, state.lang));
    }}
    var hint = document.getElementById("prayerCardHint");
    if (hint) hint.innerHTML = withBridge(card.save_hint || {{}});
    var care = document.getElementById("prayerCardCare");
    if (care) care.innerHTML = withBridge(card.care_note || {{}});
    var btn = document.getElementById("btnSavePrayer");
    if (btn) btn.textContent = ui.save;
  }}
  function renderHighlights() {{
    var box = document.getElementById("highlightGrid");
    if (!box) return;
    box.innerHTML = (pc.highlight_cards || []).map(function (h) {{
      return '<div class="box-soft highlight-card data-interactive"><strong>' + withBridge(h.title || {{}}) +
        '</strong><p style="margin:6px 0 0;font-size:13px;font-weight:700;">' + withBridge(h.body || {{}}) + "</p></div>";
    }}).join("");
  }}
  function renderAction48() {{
    var a = pc.action48 || {{}};
    var on = loadAction48();
    var status = document.getElementById("action48Status");
    if (status) status.innerHTML = withBridge(on ? (a.done || {{}}) : (a.todo || {{}}));
    var btn = document.getElementById("btnAction48");
    if (btn) btn.textContent = tObj(a.label || {{}}, state.lang) || "48h";
  }}
  function renderChildReplayUI() {{
    var ui = UI[state.lang] || UI["zh-Hant"];
    var c = pc.child || {{}};
    var btn = document.getElementById("btnChildReplay");
    if (btn) btn.textContent = ui.matchReset;
    var hint = document.getElementById("childReplayHint");
    if (hint) hint.innerHTML = withBridge(c.replay_hint || c.parent_tip || {{}});
  }}
"""
    js = js.replace(
        "  function listWithBridge(itemsByLang) {",
        helper_js + "\n  function listWithBridge(itemsByLang) {",
    )

    render_calls = f"{wa_call}\n    {wb_call}\n    renderConfessCardUI();\n    renderHighlights();\n    renderAction48();\n    renderChildReplayUI();"
    js = js.replace(
        '    document.getElementById("microTheater").innerHTML = withBridge(pc.micro_theater || {});',
        '    var micro = document.getElementById("microTheater"); if (micro) micro.innerHTML = withBridge(pc.micro_theater || {});\n'
        f"    {render_calls}",
    )

    marker = "    var two = pc.sin_two_sides || {};"
    end_marker = '    document.getElementById("gesturesGrid").innerHTML = (pc.gestures || []).map(function (g) {'
    i = js.find(marker)
    j = js.find(end_marker)
    if i >= 0 and j > i:
        js = (
            js[:i]
            + '    var gGrid = document.getElementById("gesturesGrid");\n'
            + "    if (gGrid) { gGrid.innerHTML = (pc.gestures || []).map(function (g) {\n"
            + js[j + len(end_marker) :]
        )
        js = js.replace(
            'escapeHtml(g.cue ? tObj(g.cue, state.lang) : "") + " · " + escapeHtml(g.verse_ref || "") + \'</p><p style="margin:4px 0 0;">\' + withBridge(g.desc || {}) + "</p></div>";\n'
            '    }).join("");',
            'escapeHtml(g.cue ? tObj(g.cue, state.lang) : "") + (g.verse_ref ? " · " + escapeHtml(g.verse_ref) : "") + \'</p><p style="margin:4px 0 0;">\' + withBridge(g.desc || {}) + "</p></div>";\n'
            '      }).join(""); }\n',
            1,
        )

    js = js.replace(
        'var title = state.lang === "zh-Hant" ? (h.title_zh || h.title_en) : (h.title_en || h.title_zh);\n'
        '      return \'<div class="hymn-card data-interactive"><strong>🎵 \' + escapeHtml(title || "") + "</strong></div>";',
        'return \'<div class="hymn-card data-interactive"><strong>🎵 \' + (h["zh-Hant"] ? withBridge(h) : escapeHtml((state.lang === "zh-Hant" ? h.title_zh : h.title_en) || "")) + "</strong></div>";',
    )
    js = js.replace("    renderTurnaround();\n", f"    // turnaround unused on {unit}\n", 1)

    bind_extra = (
        wa_bind
        + wb_bind
        + f"""
    var btnSavePrayer = document.getElementById("btnSavePrayer");
    if (btnSavePrayer) btnSavePrayer.addEventListener("click", function () {{
      var input = document.getElementById("prayerCardInput");
      var ok = saveConfessCard(input ? input.value : "");
      var st = document.getElementById("prayerSaveStatus");
      if (st) {{
        st.textContent = ok ? "✓" : "!";
        setTimeout(function () {{ st.textContent = ""; }}, 1400);
      }}
    }});
    var btnAction48 = document.getElementById("btnAction48");
    if (btnAction48) btnAction48.addEventListener("click", function () {{
      saveAction48(!loadAction48());
      renderAction48();
    }});
    var btnReplay = document.getElementById("btnChildReplay");
    if (btnReplay) btnReplay.addEventListener("click", function () {{
      state.climbSaved = {{}};
      try {{ localStorage.removeItem("{key_stars}"); }} catch (err) {{}}
      renderChild();
    }});
"""
    )
    js = js.replace("  function bind() {", "  function bind() {" + bind_extra)
    return js


def build_body(n: int, page_js: str, *, coach_svg: str = "") -> str:
    meta = LESSON_META[n]
    unit = f"T4-T4-L{n}"
    prev_href = meta.get("prev", "../../t4_t4_landing.html" if n == 1 else f"T4-T4-L{n - 1}.html")
    next_href = meta.get("next", f"T4-T4-L{min(n + 1, 10)}.html")
    prog_zh = meta.get("progress", (f"第 {n}／10 課",))[0]
    hero_img = meta.get("hero_img", "../../images/t4/t4/v3/v3_s039_five_plus_one.jpg")

    wa_kind, _ = meta["widget_a"]
    wb_kind, _ = meta["widget_b"]
    body_main = _widget_html("A", wa_kind, meta["hdr_a"][0], include_confess=False) + _widget_html(
        "B", wb_kind, meta["hdr_b"][0], include_confess=True
    )

    reading_stub = f"""<!-- B100-READING:START 由 docs/curriculum/t4/L{n}.md 經 scripts/inject_curriculum_reading.py --track t4 產生；請改 .md 再重跑，勿直接改此區 -->
<details class="b100-reading zh-mother-details" id="sec-reading">
<summary><span>📖 完整課文（靜心讀）</span><span class="b100r-meta">點此展開</span></summary>
<div class="b100r-body"><p>完整閱讀將在下次編修後同步至本區。</p></div>
</details>
<!-- B100-READING:END -->
<!-- B100-READING-ANCHOR：inject_curriculum_reading.py 插入點；勿刪 -->"""
    tabs_stub = f"""<!-- B100-TABS:START 由 docs/curriculum/t4/L{n}.child.md、docs/curriculum/t4/L{n}.advance.md、docs/curriculum/t4/L{n}.teacher.md 經 scripts/inject_curriculum_reading.py --track t4 產生；請改 .md 再重跑，勿直接改此區 -->
<!-- B100-TABS:END -->"""

    body = base.BODY
    body = body.replace(base.READING_STUB, reading_stub).replace(base.TABS_STUB, tabs_stub)
    body = body.replace(base.PAGE_JS, page_js)
    body = body.replace('id="lessonProgress">第 2／6 課', f'id="lessonProgress">{prog_zh}')
    body = body.replace('href="../../t4_t1_landing.html">← 回 T1 過福音橋', 'href="../../t4_t4_landing.html">← 回 T4 穿戴架')
    body = body.replace('id="btnPrev" href="T4-T1-L1.html"', f'id="btnPrev" href="{prev_href}"')
    body = body.replace('id="btnNext" href="T4-T1-L3.html"', f'id="btnNext" href="{next_href}"')
    if meta.get("hide_next") or n == 10:
        body = body.replace('id="btnNext"', 'id="btnNext" hidden')
    body = body.replace("assets/t1/T4-T1-L2_hero_notext.webp", hero_img)
    body = body.replace("✋ 本課手勢（6 步）", meta["gest"][0])
    body = replace_between(body, '    <div id="turnStage"', f"    {reading_stub}", body_main)
    body = replace_between(
        body,
        '    <div class="section-card">\n      <h2 id="hdr-sin2"',
        '    <div class="section-card">\n      <h2 id="hdr-gest"',
        HIGHLIGHT_BODY,
    )
    body = body.replace(
        '    <div class="section-card child-card"><h2 id="hdr-acts">🎮 活動</h2><div id="childActivities"></div></div>',
        '    <div class="section-card child-card"><h2 id="hdr-acts">🎮 活動</h2><div id="childActivities"></div></div>'
        + CHILD_EXTRA,
    )
    body = body.replace("packs/T4-T1-L2_study_pack.js", f"packs/{unit}_study_pack.js")
    body = body.replace("packs/T4-T1-L2_reading_i18n.js", f"packs/{unit}_reading_i18n.js")
    if coach_svg:
        body = body.replace("<!--COACH-SVG-->", coach_svg)
    return body


def generate_lesson(n: int) -> Path:
    meta = LESSON_META[n]
    unit = f"T4-T4-L{n}"
    out = PAGE_DIR / f"{unit}.html"
    lesson = T4_LESSONS.get(unit)
    if not lesson:
        raise KeyError(f"Missing parity lesson payload: {unit}")
    coach_svg, coach_js = get_scene(lesson)
    page_js = build_page_js(n, coach_js)
    body = build_body(n, page_js, coach_svg=coach_svg)
    css = base.INLINE_CSS + T4_CSS
    html = f"""<!DOCTYPE html>
<html lang="zh-Hant" data-pillar="t4" data-lesson="{unit}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{unit}｜{meta["title_zh"]}</title>
  <link rel="stylesheet" href="shared/t4_v2_shell.css" />
  <style>{css}</style>
</head>
<body>
{body}
</body>
</html>
"""
    out.write_text(html, encoding="utf-8")
    print(f"Wrote {out} ({len(html.encode('utf-8'))} bytes)")
    return out

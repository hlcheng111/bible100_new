# -*- coding: utf-8 -*-
"""Upgrade T4 lessons (except golden T1-L1) to L1-like thick shell chrome.

Views: A動作核 | B層跟進 | C層工具 | 實戰問答 | 三語
Layers: 標準 | 兒童 | 進深 | 教師
Policy: 課後實戰檢核 ∈ A；實戰問答 → 短答＋連 C
"""
from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "languages" / "interactive" / "t4"
SCRIPTS = Path(__file__).resolve().parent
SKIP = {
    "T4-T1-L1",  # handcrafted gold
    # T1 L2–L6 dual-pane gold — regenerate via scripts/gen_t4_t1_full_parity.py
    "T4-T1-L2",
    "T4-T1-L3",
    "T4-T1-L4",
    "T4-T1-L5",
    "T4-T1-L6",
    # T2 L1–L8 gold — scripts/gen_t4_t2_full_parity.py
    "T4-T2-L1",
    "T4-T2-L2",
    "T4-T2-L3",
    "T4-T2-L4",
    "T4-T2-L5",
    "T4-T2-L6",
    "T4-T2-L7",
    "T4-T2-L8",
    # T3/T4 L1–L8 gold — scripts/gen_t4_t34_full_parity.py
    "T4-T3-L1",
    "T4-T3-L2",
    "T4-T3-L3",
    "T4-T3-L4",
    "T4-T3-L5",
    "T4-T3-L6",
    "T4-T3-L7",
    "T4-T3-L8",
    "T4-T4-L1",
    "T4-T4-L2",
    "T4-T4-L3",
    "T4-T4-L4",
    "T4-T4-L5",
    "T4-T4-L6",
    "T4-T4-L7",
    "T4-T4-L8",
}


def _load(mod_name: str, filename: str):
    path = SCRIPTS / filename
    spec = importlib.util.spec_from_file_location(mod_name, path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


CSS = r"""
:root {
  --ink:#0f172a; --muted:#475569; --bg:#f1f5f9; --card:#fff; --line:#cbd5e1;
  --accent:#d68910; --c1:#1d4ed8; --c2:#047857; --c3:#7c3aed; --c4:#b45309;
}
*{box-sizing:border-box}
body{margin:0;font-family:"Microsoft JhengHei","Microsoft YaHei",sans-serif;background:var(--bg);color:var(--ink);font-size:14px;line-height:1.55}
.wrap{max-width:960px;margin:0 auto;padding:12px 16px 32px}
.site-header{position:sticky;top:0;z-index:40;background:rgba(255,255,255,.97);border-bottom:1px solid var(--line);box-shadow:0 2px 8px rgba(15,23,42,.06);margin:0 -16px 12px;padding:8px 16px}
.header-top{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px}
.brand{display:flex;align-items:center;gap:8px}
.brand-logo{width:34px;height:34px;border-radius:10px;color:#fff;font-weight:800;font-size:11px;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg,#1d4ed8,#4338ca)}
.brand-logo.t2{background:linear-gradient(135deg,#047857,#0f766e)}
.brand-logo.t3{background:linear-gradient(135deg,#7c3aed,#5b21b6)}
.brand-logo.t4{background:linear-gradient(135deg,#b45309,#92400e)}
.brand-sub{font-size:10.5px;font-weight:700;color:var(--c1)}
.brand-sub.t2{color:var(--c2)}.brand-sub.t3{color:var(--c3)}.brand-sub.t4{color:var(--c4)}
.brand-title{margin:0;font-size:15px;font-weight:800}
.pill-strip{display:flex;flex-wrap:wrap;gap:6px}
.mini-tab{display:inline-flex;padding:4px 10px;border-radius:999px;font-size:12px;font-weight:800;border:1.5px solid var(--line);background:#f8fafc;color:var(--muted);text-decoration:none;cursor:pointer;font-family:inherit}
.mini-tab.active{background:var(--c1);color:#fff;border-color:var(--c1)}
.mini-tab.active.t2{background:var(--c2);border-color:var(--c2)}
.mini-tab.active.t3{background:var(--c3);border-color:var(--c3)}
.mini-tab.active.t4{background:var(--c4);border-color:var(--c4)}
.course-chrome{display:flex;flex-wrap:wrap;align-items:center;gap:8px;font-size:11.5px;font-weight:700;color:var(--muted);padding:6px 0 2px;border-bottom:1px dashed var(--line);margin-top:6px}
.course-chrome a{color:#1d4ed8;text-decoration:none;font-weight:800}
.tag-a{background:#e7f6ed;color:#1b5e3b;border-radius:999px;padding:2px 8px;font-size:10px;font-weight:800}
.tag-b{background:#eef2f7;color:#334155;border-radius:999px;padding:2px 8px;font-size:10px;font-weight:800}
.tip{background:#eff6ff;border:1px solid #93c5fd;border-radius:10px;padding:10px 12px;font-size:12.5px;margin:0 0 12px;color:#1e3a8a}
.view{display:none}.view.active{display:block}
.card{background:var(--card);border-radius:12px;padding:16px 18px;box-shadow:0 2px 10px rgba(0,0,0,.06);margin-bottom:12px}
h2{font-size:15px;color:#9a7b0a;margin:14px 0 8px}h2:first-child{margin-top:0}
.flash{background:#fff8e6;border-left:4px solid var(--accent);padding:10px 12px;border-radius:6px;margin:10px 0}
.vi{background:#f0fdf4;border:1px solid #86efac;border-radius:8px;padding:8px 12px;font-size:12.5px;margin:8px 0;color:#14532d}
.legacy-quote{border-left:4px solid #b45309;background:#fffbeb;padding:10px 12px;border-radius:0 10px 10px 0;font-size:13.5px;margin:8px 0}
.legacy-quote cite{display:block;margin-top:6px;font-size:11.5px;color:#92400e;font-style:normal}
table{width:100%;border-collapse:collapse;font-size:12px;margin:8px 0 12px}
th,td{border:1px solid #e8e0cc;padding:7px 8px;vertical-align:top;text-align:left}th{background:#fff4d6}
.thumb-row{display:grid;grid-template-columns:repeat(auto-fill,minmax(120px,1fr));gap:8px;margin:8px 0}
.thumb-row a{display:block;border:1px solid var(--line);border-radius:10px;overflow:hidden;background:#f8fafc;text-decoration:none}
.thumb-row img{width:100%;height:auto;display:block}
.thumb-row span{display:block;font-size:10px;color:#64748b;padding:4px 6px;text-align:center}
.nav-row{display:flex;justify-content:space-between;gap:10px;margin-top:14px;flex-wrap:wrap}
.nav-row a{color:#1d4ed8;text-decoration:none;font-size:13px;font-weight:800}
textarea{width:100%;min-height:80px;border:1px solid #ddd;border-radius:8px;padding:8px;font-family:inherit;font-size:13px}
.tools{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}
.tools button{font-family:inherit;font-size:12px;border:0;border-radius:8px;padding:8px 12px;background:#1a3a52;color:#fff;cursor:pointer}
ul{margin:6px 0;padding-left:18px}
.ext a{font-size:12px;font-weight:700;color:#1d4ed8;text-decoration:none;background:#eff6ff;border:1px solid #93c5fd;border-radius:8px;padding:6px 10px;margin:0 6px 6px 0;display:inline-block}
.check label{display:block;margin:6px 0;font-size:13px}
.hidden{display:none !important}
.svg-coach{background:#f8fafc;border:1px solid #e2e8f0;border-radius:12px;padding:12px;margin:12px 0}
.svg-coach button{font-family:inherit;font-size:12px;border:1px solid #cbd5e1;border-radius:8px;padding:6px 10px;background:#fff;cursor:pointer;font-weight:700;margin:2px}
.svg-coach button.primary{background:#047857;color:#fff;border-color:#047857}
.svg-coach button.primary.t3{background:#7c3aed;border-color:#7c3aed}
.svg-coach button.primary.t4{background:#92400e;border-color:#92400e}
@media print{.site-header .pill-strip,.tools,.nav-row{display:none !important}.view{display:block !important}}
"""


def gallery_thumbs(pillar: str, lesson_first: list[tuple[str, str]] | None = None, legacy_n: int = 12) -> list[tuple[str, str]]:
    """Build gallery: preferred lesson imgs + first N legacy files."""
    out: list[tuple[str, str]] = []
    seen: set[str] = set()
    for lab, src in lesson_first or []:
        if src not in seen:
            out.append((lab, src))
            seen.add(src)
    legacy_dir = ROOT / "languages" / "images" / "t4" / pillar / "legacy"
    if legacy_dir.is_dir():
        files = sorted(legacy_dir.glob("image*"))[:legacy_n]
        for f in files:
            rel = f"../../images/t4/{pillar}/legacy/{f.name}"
            if rel not in seen:
                out.append((f.stem, rel))
                seen.add(rel)
    lesson_dir = ROOT / "languages" / "images" / "t4" / pillar / "lesson"
    if lesson_dir.is_dir() and len(out) < 8:
        for f in sorted(lesson_dir.glob("*.jpg"))[:6]:
            rel = f"../../images/t4/{pillar}/lesson/{f.name}"
            if rel not in seen:
                out.append((f.stem[:12], rel))
                seen.add(rel)
    return out


def _cls(pillar: str) -> str:
    return f" {pillar}" if pillar in ("t2", "t3", "t4") else ""


def render(cfg: dict) -> str:
    pillar = cfg.get("pillar", "t1")
    lc = _cls(pillar)
    active = {f"t{i}": "" for i in range(1, 5)}
    active[pillar] = " active" + lc
    layer_tag = "tag-a" if cfg.get("layer") == "A" else "tag-b"
    steps = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in cfg["steps"])
    quotes = "".join(f'<blockquote class="legacy-quote">{q}<cite>{src}</cite></blockquote>' for q, src in cfg.get("quotes", []))
    thumbs = ""
    if cfg.get("thumbs"):
        items = "".join(
            f'<a href="{src}" target="_blank" rel="noopener"><img src="{src}" alt="{lab}" loading="lazy"><span>{lab}</span></a>'
            for lab, src in cfg["thumbs"]
        )
        thumbs = f'<h2>🗂 本課圖廊</h2><div class="thumb-row">{items}</div><p style="font-size:12px;color:#64748b;">圖在 <code>languages/images/t4/</code>；之後可再補全廊。</p>'
    truths = "".join(f"<li>{t}</li>" for t in cfg.get("truths", []))
    quiz_checks = "".join(f'<label><input type="checkbox"> {q}</label>' for q in cfg.get("quiz", []))
    quiz_li = "".join(f"<li>{q}</li>" for q in cfg.get("quiz", []))
    child_do = "".join(f"<li>{x}</li>" for x in cfg.get("child_do", []))
    advance = "".join(f"<li>{x}</li>" for x in cfg.get("advance", []))
    teacher = "".join(f"<li>{x}</li>" for x in cfg.get("teacher", []))
    c_links = "".join(f'<a class="ext" href="{h}">{lab}</a>' for lab, h in cfg.get("c_links", []))
    ext = "".join(
        f'<a class="ext" href="{h}" target="_blank" rel="noopener">{lab}</a>' for lab, h in cfg.get("ext_links", [])
    )
    vi = cfg.get("vi") or "（本課越文橋待補；正式多語稍後。）"
    extra = cfg.get("extra_html") or ""
    tip = (
        "本課主畫面＝<strong>A 動作核</strong>："
        "溫暖教導 → 動作表 → <strong>課後實戰檢核</strong> → 圖廊 → 備課筆記。"
        "延伸問答請用上方「實戰問答」或「C 層工具」，避免和小測混在一起。"
    )
    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{cfg['id']}｜{cfg['title']}（{cfg['layer']}）</title>
  <style>{CSS}</style>
</head>
<body>
<div class="wrap">
  <header class="site-header">
    <div class="header-top">
      <div class="brand">
        <div class="brand-logo{lc}">{cfg['logo']}</div>
        <div>
          <div class="brand-sub{lc}">信仰四寶 · {cfg['logo']} · {cfg['layer']} · 厚殼</div>
          <h1 class="brand-title">{cfg['id']}｜{cfg['title']}</h1>
        </div>
      </div>
      <div class="pill-strip">
        <a class="mini-tab{active['t1']}" href="../../t4_t1_landing.html">T1 316</a>
        <a class="mini-tab{active['t2']}" href="../../t4_t2_landing.html">T2 主禱文</a>
        <a class="mini-tab{active['t3']}" href="../../t4_t3_landing.html">T3 信經</a>
        <a class="mini-tab{active['t4']}" href="../../t4_t4_landing.html">T4 軍裝</a>
      </div>
    </div>
    <div class="course-chrome">
      <span class="{layer_tag}">{cfg['layer']}</span>
      <span>{cfg['id']}</span>
      <a href="../../t4_landing.html">T 總覽</a>
      <a href="{cfg['landing']}">{cfg['logo']} 導覽</a>
      <a href="curriculum_table.html">課綱表</a>
      <a href="../radiant/t4_index.html">C 工具箱</a>
      <a href="{cfg['old_ch']}">{cfg.get('old_label','舊頁')}</a>
      <span style="flex:1 1 auto;"></span>
      <a href="{cfg['next']}">{cfg['next_label']}</a>
    </div>
    <div class="pill-strip" style="margin-top:8px;" id="layerBar">
      <button type="button" class="mini-tab active" data-layer="standard">標準版</button>
      <button type="button" class="mini-tab" data-layer="child">兒童版</button>
      <button type="button" class="mini-tab" data-layer="advance">進深版</button>
      <button type="button" class="mini-tab" data-layer="appendix">教師版</button>
    </div>
    <div class="pill-strip" style="margin-top:6px;" id="viewBar">
      <button type="button" class="mini-tab active" data-view="a">A 動作核</button>
      <button type="button" class="mini-tab" data-view="b">B 層跟進</button>
      <button type="button" class="mini-tab" data-view="c">C 層工具</button>
      <button type="button" class="mini-tab" data-view="practice">實戰問答</button>
      <button type="button" class="mini-tab" data-view="tri">三語對照</button>
    </div>
  </header>

  <div id="layer-standard">
    <div class="tip">{tip}</div>

    <section class="view active" data-view-panel="a">
      <div class="card">
        <h2>本課一句話</h2>
        <p>{cfg['one']}</p>
        <div class="flash"><strong>閃卡口訣：</strong>{cfg['cue']}</div>
        <div class="vi"><strong>越文橋（草稿）：</strong>{vi}</div>
        <h2>課目標</h2>
        <p>{cfg['goal']}</p>
        <h2>經文</h2>
        <p>{cfg['scripture']}</p>
        <h2>銜接</h2>
        <p>{cfg['link_a']}</p>
      </div>
      <div class="card">
        <h2>動作／節點表</h2>
        <table><thead><tr><th>#</th><th>動作／節點</th><th>意義</th><th>備註</th></tr></thead><tbody>{steps}</tbody></table>
        {extra}
      </div>
      <div class="card">
        <h2>📜 舊課溫暖教導</h2>
        {quotes if quotes else '<p class="muted">（待補舊頁摘錄）</p>'}
        <h2>真理要點</h2>
        <ul>{truths}</ul>
      </div>
      <div class="card">
        <h2>✅ 課後實戰檢核</h2>
        <p style="font-size:13px;color:#64748b;">上完本課就勾選（留在 A，不跟「實戰問答」混用）。</p>
        <div class="check">{quiz_checks}</div>
      </div>
      <div class="card">
        {thumbs if thumbs else '<h2>🗂 本課圖廊</h2><p>圖位預留；可從舊頁／圖庫補入。</p>'}
      </div>
      <div class="card">
        <h2>📝 教師備課筆記（本機）</h2>
        <textarea id="notes" placeholder="只存在本機瀏覽器"></textarea>
        <div class="tools"><button type="button" id="btnSave">儲存筆記</button></div>
        <div class="ext">{ext}</div>
      </div>
    </section>

    <section class="view" data-view-panel="b">
      <div class="card">
        <h2>B 層跟進（本課延伸）</h2>
        <p>這裡是<strong>本課</strong>的跟進提示，不是下一課取代。下一課請用頂部「下一課」。</p>
        <ul>{advance}</ul>
        <p><a href="{cfg['next']}">{cfg['next_label']}</a></p>
      </div>
    </section>

    <section class="view" data-view-panel="c">
      <div class="card">
        <h2>C 層工具</h2>
        <p>工具箱不塞進主線課文。需要時再打開：</p>
        <div class="ext">{c_links}<a class="ext" href="../radiant/t4_index.html">C 放射首頁</a><a class="ext" href="../../t4_landing.html#tools">總覽·工具箱 Tab</a></div>
      </div>
    </section>

    <section class="view" data-view-panel="practice">
      <div class="card">
        <h2>實戰問答（延伸）</h2>
        <p>與「課後實戰檢核」分開：這裡放討論／情境；細節進 C。</p>
        <ul>{quiz_li}</ul>
        <p><a class="ext" href="../radiant/t4_index.html">更多問答 → 工具箱</a></p>
      </div>
    </section>

    <section class="view" data-view-panel="tri">
      <div class="card">
        <h2>三語對照</h2>
        <div class="vi"><strong>VI：</strong>{vi}</div>
        <p>完整中／英／越表以二川摘錄與總覽為準；本欄先放口訣級橋接。</p>
        <p class="muted">正式多語站：CN 30 課人審後再鏡像。</p>
      </div>
    </section>
  </div>

  <div id="layer-child" class="hidden">
    <div class="card">
      <h2>兒童版</h2>
      <p>{cfg.get('child_one','')}</p>
      <ul>{child_do}</ul>
      <button type="button" class="mini-tab" id="backStd1">← 回標準版</button>
    </div>
  </div>
  <div id="layer-advance" class="hidden">
    <div class="card">
      <h2>進深版</h2>
      <ul>{advance}</ul>
      <p><strong>【牧者】</strong>{cfg.get('pastor','')}</p>
      <button type="button" class="mini-tab" id="backStd2">← 回標準版</button>
    </div>
  </div>
  <div id="layer-appendix" class="hidden">
    <div class="card">
      <h2>教師附錄</h2>
      <ul>{teacher}</ul>
      <p>舊頁：<a href="{cfg['old_ch']}">{cfg.get('old_label','舊頁')}</a></p>
      <button type="button" class="mini-tab" id="backStd3">← 回標準版</button>
    </div>
  </div>

  <div class="nav-row">
    <a href="{cfg['prev']}">{cfg['prev_label']}</a>
    <a href="{cfg['landing']}">{cfg['logo']} 導覽</a>
    <a href="{cfg['next']}">{cfg['next_label']}</a>
  </div>
</div>
<script>
(function(){{
  var key='bible100_t4_{cfg['id']}_notes';
  var notes=document.getElementById('notes');
  try{{notes.value=localStorage.getItem(key)||'';}}catch(e){{}}
  document.getElementById('btnSave').onclick=function(){{
    try{{localStorage.setItem(key,notes.value);alert('已儲存於本機');}}catch(e){{alert('無法儲存');}}
  }};
  function showView(name){{
    document.querySelectorAll('[data-view-panel]').forEach(function(p){{p.classList.toggle('active',p.getAttribute('data-view-panel')===name);}});
    document.querySelectorAll('#viewBar .mini-tab').forEach(function(b){{b.classList.toggle('active',b.getAttribute('data-view')===name);}});
  }}
  document.querySelectorAll('#viewBar .mini-tab').forEach(function(b){{
    b.addEventListener('click',function(){{showView(b.getAttribute('data-view'));}});
  }});
  function showLayer(name){{
    ['standard','child','advance','appendix'].forEach(function(id){{
      var el=document.getElementById('layer-'+id);
      if(el) el.classList.toggle('hidden', id!==name);
    }});
    document.querySelectorAll('#layerBar .mini-tab').forEach(function(b){{b.classList.toggle('active',b.getAttribute('data-layer')===name);}});
  }}
  document.querySelectorAll('#layerBar .mini-tab').forEach(function(b){{
    b.addEventListener('click',function(){{showLayer(b.getAttribute('data-layer'));}});
  }});
  ['backStd1','backStd2','backStd3'].forEach(function(id){{
    var el=document.getElementById(id); if(el) el.onclick=function(){{showLayer('standard');}};
  }});
}})();
</script>
</body>
</html>
"""


# A-pillar interactive SVG coaches (thicken per lesson over time)
SVG_T2 = r"""
<div class="svg-coach" id="t2-svg-coach">
  <strong>✋ 主禱文走位（可點高亮）</strong>
  <p style="margin:6px 0;font-size:13px;color:#64748b;">四區：父 → 尊名 → 國度／旨意 → 求＋頌讚</p>
  <svg viewBox="0 0 640 200" style="width:100%;max-width:640px;height:auto;background:#ecfdf5;border-radius:12px;border:1px solid #a7f3d0;">
    <rect id="t2p0" x="16" y="36" width="130" height="110" rx="14" fill="#d1fae5" stroke="#047857" stroke-width="3"/>
    <text x="81" y="95" text-anchor="middle" font-size="13" font-weight="800">1 天上的父</text>
    <rect id="t2p1" x="168" y="36" width="130" height="110" rx="14" fill="#fff" stroke="#94a3b8" stroke-width="2"/>
    <text x="233" y="95" text-anchor="middle" font-size="13" font-weight="800">2 尊名為聖</text>
    <rect id="t2p2" x="320" y="36" width="130" height="110" rx="14" fill="#fff" stroke="#94a3b8" stroke-width="2"/>
    <text x="385" y="90" text-anchor="middle" font-size="12" font-weight="800">3 國度／旨意</text>
    <rect id="t2p3" x="472" y="36" width="150" height="110" rx="14" fill="#fff" stroke="#94a3b8" stroke-width="2"/>
    <text x="547" y="90" text-anchor="middle" font-size="12" font-weight="800">4 求＋頌讚</text>
  </svg>
  <div style="margin-top:8px;">
    <button type="button" class="primary" onclick="t2Pos(0)">1 父</button>
    <button type="button" onclick="t2Pos(1)">2 尊名</button>
    <button type="button" onclick="t2Pos(2)">3 國度／旨意</button>
    <button type="button" onclick="t2Pos(3)">4 求／頌讚</button>
  </div>
  <p id="t2cap" style="font-weight:700;font-size:13.5px;">第1位：按胸＋指天——我們在天上的父。</p>
</div>
<script>
var T2CAPS=["第1位：按胸＋指天——我們在天上的父。","第2位：合掌再分開——願人都尊你的名為聖。","第3位：國度降臨／旨意成就——神掌權，我順服。","第4區：飲食、赦免、試探、頌讚——把求帶來，榮耀歸祂。"];
function t2Pos(i){for(var k=0;k<4;k++){var el=document.getElementById("t2p"+k);if(!el)continue;el.setAttribute("stroke",k===i?"#047857":"#94a3b8");el.setAttribute("stroke-width",k===i?"4":"2");}document.getElementById("t2cap").textContent=T2CAPS[i];}
</script>
"""

SVG_T3 = r"""
<div class="svg-coach" id="t3-svg-coach">
  <strong>✋ 信經地圖走位（可點高亮）</strong>
  <p style="margin:6px 0;font-size:13px;color:#64748b;">四段：父 → 子 → 靈／教會 → 盼望</p>
  <svg viewBox="0 0 640 200" style="width:100%;max-width:640px;height:auto;background:#f5f3ff;border-radius:12px;border:1px solid #ddd6fe;">
    <rect id="t3p0" x="16" y="36" width="140" height="110" rx="14" fill="#ede9fe" stroke="#7c3aed" stroke-width="3"/>
    <text x="86" y="95" text-anchor="middle" font-size="13" font-weight="800">1 我信父</text>
    <rect id="t3p1" x="172" y="36" width="140" height="110" rx="14" fill="#fff" stroke="#94a3b8" stroke-width="2"/>
    <text x="242" y="95" text-anchor="middle" font-size="13" font-weight="800">2 我信子</text>
    <rect id="t3p2" x="328" y="36" width="140" height="110" rx="14" fill="#fff" stroke="#94a3b8" stroke-width="2"/>
    <text x="398" y="90" text-anchor="middle" font-size="12" font-weight="800">3 靈／教會</text>
    <rect id="t3p3" x="484" y="36" width="140" height="110" rx="14" fill="#fff" stroke="#94a3b8" stroke-width="2"/>
    <text x="554" y="90" text-anchor="middle" font-size="12" font-weight="800">4 復活永生</text>
  </svg>
  <div style="margin-top:8px;">
    <button type="button" class="primary t3" onclick="t3Pos(0)">1 父</button>
    <button type="button" onclick="t3Pos(1)">2 子</button>
    <button type="button" onclick="t3Pos(2)">3 靈／教會</button>
    <button type="button" onclick="t3Pos(3)">4 盼望</button>
  </div>
  <p id="t3cap" style="font-weight:700;font-size:13.5px;">第1段：我信上帝，全能的父，創造天地的主。</p>
</div>
<script>
var T3CAPS=["第1段：我信上帝，全能的父，創造天地的主。","第2段：我信耶穌基督——降生、十架、復活、再來。","第3段：我信聖靈；聖而公之教會；聖徒相通；罪得赦免。","第4段：我信身體復活；我信永生。阿們。"];
function t3Pos(i){for(var k=0;k<4;k++){var el=document.getElementById("t3p"+k);if(!el)continue;el.setAttribute("stroke",k===i?"#7c3aed":"#94a3b8");el.setAttribute("stroke-width",k===i?"4":"2");}document.getElementById("t3cap").textContent=T3CAPS[i];}
</script>
"""

SVG_T4 = r"""
<div class="svg-coach" id="t4-svg-coach">
  <strong>✋ 軍裝總覽走位（可點高亮）</strong>
  <p style="margin:6px 0;font-size:13px;color:#64748b;">先站穩，再點名六件；細練 L2–L7，全劇收在 L8。</p>
  <svg viewBox="0 0 720 200" style="width:100%;max-width:720px;height:auto;background:#fff7ed;border-radius:12px;border:1px solid #fed7aa;">
    <rect id="t4p0" x="8" y="30" width="95" height="100" rx="12" fill="#ffedd5" stroke="#b45309" stroke-width="3"/>
    <text x="55" y="85" text-anchor="middle" font-size="12" font-weight="800">站穩</text>
    <rect id="t4p1" x="112" y="30" width="90" height="100" rx="12" fill="#fff" stroke="#94a3b8" stroke-width="2"/>
    <text x="157" y="85" text-anchor="middle" font-size="11" font-weight="800">帶子</text>
    <rect id="t4p2" x="210" y="30" width="90" height="100" rx="12" fill="#fff" stroke="#94a3b8" stroke-width="2"/>
    <text x="255" y="85" text-anchor="middle" font-size="11" font-weight="800">護心</text>
    <rect id="t4p3" x="308" y="30" width="90" height="100" rx="12" fill="#fff" stroke="#94a3b8" stroke-width="2"/>
    <text x="353" y="85" text-anchor="middle" font-size="11" font-weight="800">鞋</text>
    <rect id="t4p4" x="406" y="30" width="90" height="100" rx="12" fill="#fff" stroke="#94a3b8" stroke-width="2"/>
    <text x="451" y="85" text-anchor="middle" font-size="11" font-weight="800">盾</text>
    <rect id="t4p5" x="504" y="30" width="90" height="100" rx="12" fill="#fff" stroke="#94a3b8" stroke-width="2"/>
    <text x="549" y="85" text-anchor="middle" font-size="11" font-weight="800">盔</text>
    <rect id="t4p6" x="602" y="30" width="100" height="100" rx="12" fill="#fff" stroke="#94a3b8" stroke-width="2"/>
    <text x="652" y="85" text-anchor="middle" font-size="11" font-weight="800">劍</text>
  </svg>
  <div style="margin-top:8px;">
    <button type="button" class="primary t4" onclick="t4Pos(0)">站穩</button>
    <button type="button" onclick="t4Pos(1)">帶子</button>
    <button type="button" onclick="t4Pos(2)">護心</button>
    <button type="button" onclick="t4Pos(3)">鞋</button>
    <button type="button" onclick="t4Pos(4)">盾</button>
    <button type="button" onclick="t4Pos(5)">盔</button>
    <button type="button" onclick="t4Pos(6)">劍</button>
  </div>
  <p id="t4cap" style="font-weight:700;font-size:13.5px;">開場：雙腳站穩——先靠主，再穿戴。</p>
</div>
<script>
var T4CAPS=["開場：雙腳站穩——先靠主，再穿戴。","1 真理帶子——束腰站在真實裡。","2 公義護心——心歸基督。","3 平安福音鞋——走出去。","4 信心盾牌——滅火箭。","5 救恩頭盔——心思守護。","6 聖靈寶劍——神話語。"];
function t4Pos(i){for(var k=0;k<7;k++){var el=document.getElementById("t4p"+k);if(!el)continue;el.setAttribute("stroke",k===i?"#b45309":"#94a3b8");el.setAttribute("stroke-width",k===i?"4":"2");}document.getElementById("t4cap").textContent=T4CAPS[i];}
</script>
"""

A_PILLAR = [
    dict(
        id="T4-T2-L1", pillar="t2", logo="T2", layer="A", title="主禱文全劇＋天上的父",
        landing="../../t4_t2_landing.html", old_ch="../../cn/T4/chapters/chapter5.html", old_label="舊 ch5",
        prev="../../t4_t2_landing.html", prev_label="← T2 導覽", next="T4-T2-L2.html", next_label="下一課 L2 →",
        one="主禱文全劇走位：先認識「我們在天上的父」，再走進七求。",
        goal="能做開場走位，並背出「我們在天上的父」。",
        scripture="「所以，你們禱告要這樣說：我們在天上的父……」（太 6:9–13）",
        cue="天上的父——我們一起向祂禱告。",
        vi="Cha chúng ta, Đấng ngự trên trời…（草稿）",
        link_a="本柱 A 全劇；B 課拆各願／各求。",
        steps=[
            ("1", "按胸＋指天：我們／父", "關係", "開場"),
            ("2", "走位預告七求", "地圖", "全劇"),
            ("3", "口說：我們在天上的父", "宣認", "禱文"),
            ("4", "指向尊名（L2）", "銜接", "第一願"),
        ],
        quotes=[("主禱文是耶穌親授的禱告骨架：先對準父，再求、再頌讚。", "舊 ch5／綱目")],
        thumbs=gallery_thumbs(
            "t2",
            [
                ("主禱文", "../../images/t4/t2/lesson/1ed1e2b3-991f-41d5-8235-e0448971b649.jpg"),
                ("國度", "../../images/t4/t2/lesson/441e0085-ffb7-4946-a53f-3b25739e620c.jpg"),
            ],
            legacy_n=14,
        ),
        truths=["先稱父，再提求。", "全劇可教、可走。", "兒童：天父聽我們說話。"],
        quiz=["開場一句？　我們在天上的父", "本課層？　A 全劇", "下一願？　尊名為聖"],
        child_one="我們一起跟天父說話。",
        child_do=["指天說「天父」。", "拍手說阿們。"],
        advance=["ACTS 禱告法→C。", "神的名字系列→C。"],
        pastor="勿比較誰禱告比較屬靈。",
        teacher=["時間：10′全劇 · 15′父 · 10′互教 · 5′禱", "道具：位置標記", "陷阱：勿一次塞七求細節。"],
        c_links=[("C 工具箱", "../radiant/t4_index.html")], ext_links=[],
        extra_html=SVG_T2,
    ),
    dict(
        id="T4-T3-L1", pillar="t3", logo="T3", layer="A", title="信經總覽",
        landing="../../t4_t3_landing.html", old_ch="../../cn/T4/chapters/chapter9.html", old_label="舊 ch9",
        prev="../../t4_t3_landing.html", prev_label="← T3 導覽", next="T4-T3-L2.html", next_label="下一課 L2 →",
        one="使徒信經＝信仰地圖：我信父、子、靈，直到永生。",
        goal="能概覽全篇走位，明白信經是認信不是考試。",
        scripture="「我信上帝，全能的父……我信永生。阿們。」",
        cue="我信——把信仰走成一條路。",
        vi="Tôi tin… Amen.（草稿）",
        link_a="本柱 A；B 課拆各句。",
        steps=[
            ("1", "舉手：我信", "認信", "開場"),
            ("2", "三段：父／子／靈與教會盼望", "地圖", "全劇"),
            ("3", "口說首尾句", "背誦", "統一"),
            ("4", "指向「我信父」（L2）", "銜接", "B"),
        ],
        quotes=[("信經是崇拜認信、教導大綱、辨別的試金石。", "舊 ch9")],
        thumbs=gallery_thumbs(
            "t3",
            [
                ("信經", "../../images/t4/t3/lesson/0e960a71-bc62-446e-aebb-f49b7f6dfcbf.jpg"),
                ("復活", "../../images/t4/t3/lesson/16dc7461-8155-4e57-9b9e-8bcfc6e68b0e.jpg"),
            ],
            legacy_n=14,
        ),
        truths=["信經是地圖。", "先全劇再節點。", "兒童：我們一起說我信。"],
        quiz=["本課？　信經總覽", "下節？　我信父", "用途？　認信地圖"],
        child_one="我們一起說：我相信天父。",
        child_do=["舉手說我信。", "畫一條小路寫信經。"],
        advance=["信經歷史一句。", "宗派差異【牧】淺。"],
        pastor="勿用信經羞辱未背熟者。",
        teacher=["時間：10′全劇 · 15′地圖 · 10′互教 · 5′禱", "道具：信經卡", "陷阱：勿灌系統神學。"],
        c_links=[("C 工具箱", "../radiant/t4_index.html")], ext_links=[],
        extra_html=SVG_T3,
    ),
    dict(
        id="T4-T4-L1", pillar="t4", logo="T4", layer="A", title="爭戰觀與穿戴總覽",
        landing="../../t4_t4_landing.html", old_ch="../../cn/T4/chapters/chapter13.html", old_label="舊 ch13",
        prev="../../t4_t4_landing.html", prev_label="← T4 導覽", next="T4-T4-L2.html", next_label="下一課 L2 →",
        one="靠主站穩，穿戴全副軍裝——先有爭戰觀，再一件件穿。",
        goal="能說出弗 6 全劇順序，並做出「站穩」開場。",
        scripture="「要穿戴神所賜的全副軍裝，就能抵擋魔鬼的詭計。」（弗 6:11）",
        cue="站穩——先靠主，再穿戴。",
        vi="Hãy đứng vững… trang bị đầy đủ áo giáp.（草稿）",
        link_a="本柱 A；L2–L7 六件；L8 再串全劇。",
        steps=[
            ("1", "雙腳站穩", "靠主", "開場"),
            ("2", "點名六件順序", "地圖", "全劇"),
            ("3", "口說弗 6:11", "宣言", "經文"),
            ("4", "指向帶子（L2）", "銜接", "第一件"),
        ],
        quotes=[("先在主裡剛強，再穿戴全副軍裝。爭戰真實，但焦點不是獵巫。", "舊 ch13／綱目")],
        thumbs=gallery_thumbs(
            "t4",
            [
                ("軍裝", "../../images/t4/t4/lesson/1f3afc77-ef50-4168-b28a-75c6016a613a.jpg"),
                ("全套", "../../images/t4/t4/lesson/fc8fc9eb-6119-4096-9db3-f41407d3e52a.jpg"),
            ],
            legacy_n=8,
        ),
        truths=["站穩先於技巧。", "六件可教。", "兒童：穿好盔甲跟耶穌。"],
        quiz=["開場？　站穩靠主", "下件？　真理帶子", "全劇收束課？　L8"],
        child_one="我們靠著主，站得穩穩的。",
        child_do=["跺腳說站穩。", "數六件手指。"],
        advance=["爭戰觀；反獵巫【牧】。", "靈戰細則→C。"],
        pastor="精神疾病轉介；勿恐嚇兒童。",
        teacher=["時間：10′觀 · 15′六件點名 · 10′互教 · 5′禱", "道具：六件圖卡", "陷阱：勿變軍訓秀。"],
        c_links=[("C 工具箱", "../radiant/t4_index.html")], ext_links=[],
        extra_html=SVG_T4,
    ),
]


def collect_lessons():
    w3 = _load("gen_t4_wave3_b", "gen_t4_wave3_b.py")
    w4 = _load("gen_t4_wave4_l5_l8", "gen_t4_wave4_l5_l8.py")
    lessons = []
    lessons.extend(getattr(w3, "T1", []))
    lessons.extend(getattr(w3, "T2", []))
    lessons.extend(getattr(w3, "T3", []))
    lessons.extend(getattr(w3, "T4", []))
    lessons.extend(getattr(w4, "T2", []))
    lessons.extend(getattr(w4, "T3", []))
    lessons.extend(getattr(w4, "T4", []))
    lessons.extend(A_PILLAR)
    # fix stale L4 next if still pointing landing-only (wave3 originals)
    by_id = {}
    for cfg in lessons:
        by_id[cfg["id"]] = cfg
    # Prefer wave4 versions when duplicate ids
    return list(by_id.values())


def main() -> None:
    lessons = collect_lessons()
    # stable order
    def key(c):
        return c["id"]

    n = 0
    for cfg in sorted(lessons, key=key):
        if cfg["id"] in SKIP:
            print("skip", cfg["id"])
            continue
        # fix next for wave3 L4 if needed
        if cfg["id"] == "T4-T2-L4":
            cfg = dict(cfg)
            cfg["next"] = "T4-T2-L5.html"
            cfg["next_label"] = "下一課 L5 →"
        if cfg["id"] == "T4-T3-L4":
            cfg = dict(cfg)
            cfg["next"] = "T4-T3-L5.html"
            cfg["next_label"] = "下一課 L5 →"
        if cfg["id"] == "T4-T4-L4":
            cfg = dict(cfg)
            cfg["next"] = "T4-T4-L5.html"
            cfg["next_label"] = "下一課 L5 →"
        path = OUT / f"{cfg['id']}.html"
        path.write_text(render(cfg), encoding="utf-8")
        print("thick", path.name)
        n += 1
    print("done", n, "pages (skipped", len(SKIP), ")")


if __name__ == "__main__":
    main()

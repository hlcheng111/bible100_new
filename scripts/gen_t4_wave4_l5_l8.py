# -*- coding: utf-8 -*-
"""Wave 4: T2/T3/T4 L5–L8 (+ T4-L8 A SVG); patch L4 next links; VI bridge lines."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "languages" / "interactive" / "t4"

CSS = r"""
    :root {
      --c-t1: #1d4ed8; --accent: #d68910; --ink: #0f172a; --muted: #475569;
      --bg: #f1f5f9; --card: #fff; --line: #cbd5e1;
    }
    * { box-sizing: border-box; }
    body { margin: 0; font-family: "Microsoft JhengHei", "Microsoft YaHei", sans-serif; background: var(--bg); color: var(--ink); font-size: 14px; line-height: 1.55; }
    .wrap { max-width: 920px; margin: 0 auto; padding: 12px 16px 28px; }
    .site-header { position: sticky; top: 0; z-index: 40; background: rgba(255,255,255,.97); border-bottom: 1px solid var(--line); box-shadow: 0 2px 8px rgba(15,23,42,.06); margin: 0 -16px 14px; padding: 8px 16px; }
    .header-top { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px; }
    .brand { display: flex; align-items: center; gap: 8px; }
    .brand-logo { width: 32px; height: 32px; border-radius: 9px; background: linear-gradient(135deg,#1d4ed8,#4338ca); color:#fff; font-weight:800; font-size:11px; display:flex; align-items:center; justify-content:center; }
    .brand-logo.t2 { background: linear-gradient(135deg,#047857,#0f766e); }
    .brand-logo.t3 { background: linear-gradient(135deg,#7c3aed,#5b21b6); }
    .brand-logo.t4 { background: linear-gradient(135deg,#b45309,#92400e); }
    .brand-sub { font-size: 10.5px; font-weight: 700; color: var(--c-t1); }
    .brand-sub.t2 { color: #047857; }
    .brand-sub.t3 { color: #7c3aed; }
    .brand-sub.t4 { color: #b45309; }
    .brand-title { margin: 0; font-size: 14.5px; font-weight: 800; }
    .pill-strip { display: flex; flex-wrap: wrap; gap: 6px; }
    .mini-tab { display: inline-flex; padding: 4px 10px; border-radius: 999px; font-size: 12px; font-weight: 800; border: 1.5px solid var(--line); background: #f8fafc; color: var(--muted); text-decoration: none; }
    .mini-tab.active { background: var(--c-t1); color: #fff; border-color: var(--c-t1); }
    .mini-tab.active.t2 { background: #047857; border-color: #047857; }
    .mini-tab.active.t3 { background: #7c3aed; border-color: #7c3aed; }
    .mini-tab.active.t4 { background: #b45309; border-color: #b45309; }
    .course-chrome { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; font-size: 11.5px; font-weight: 700; color: var(--muted); padding: 6px 0 2px; border-bottom: 1px dashed var(--line); margin-top: 6px; }
    .course-chrome a { color: #1d4ed8; text-decoration: none; font-weight: 800; }
    .tag-a { background: #e7f6ed; color: #1b5e3b; border-radius: 999px; padding: 2px 8px; font-size: 10px; font-weight: 800; }
    .tag-b { background: #eef2f7; color: #334155; border-radius: 999px; padding: 2px 8px; font-size: 10px; font-weight: 800; }
    .draft-bar { background: #fff8e6; color: #555; border: 1px dashed #f0c36d; border-radius: 8px; padding: 8px 12px; font-size: 12px; margin-bottom: 12px; }
    .vi-bridge { background: #f0fdf4; border: 1px solid #86efac; border-radius: 8px; padding: 8px 12px; font-size: 12.5px; margin: 8px 0 12px; color: #14532d; }
    .tabs { display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 12px; }
    .tabs button { border: 1px solid #e0c878; background: #fff; color: #7a6500; border-radius: 999px; padding: 7px 12px; cursor: pointer; font-size: 12px; font-family: inherit; }
    .tabs button.active { background: var(--accent); color: #fff; border-color: var(--accent); }
    .panel { display: none; background: var(--card); border-radius: 12px; padding: 16px 18px; box-shadow: 0 2px 10px rgba(0,0,0,.06); }
    .panel.active { display: block; }
    h2 { font-size: 15px; color: #9a7b0a; margin: 14px 0 8px; }
    h2:first-child { margin-top: 0; }
    table { width: 100%; border-collapse: collapse; font-size: 12px; margin: 8px 0 12px; }
    th, td { border: 1px solid #e8e0cc; padding: 7px 8px; vertical-align: top; text-align: left; }
    th { background: #fff4d6; }
    .flash { background: #fff8e6; border-left: 4px solid var(--accent); padding: 10px 12px; border-radius: 6px; margin: 10px 0; }
    .legacy-quote { border-left: 4px solid #b45309; background: #fffbeb; padding: 10px 12px; border-radius: 0 10px 10px 0; font-size: 13.5px; margin: 8px 0; }
    .legacy-quote cite { display:block; margin-top:6px; font-size:11.5px; color:#92400e; font-style:normal; }
    .thumb-row { display:grid; grid-template-columns: repeat(auto-fill,minmax(120px,1fr)); gap:8px; margin:8px 0 12px; }
    .thumb-row a { display:block; border:1px solid var(--line); border-radius:10px; overflow:hidden; background:#f8fafc; text-decoration:none; }
    .thumb-row img { width:100%; height:auto; display:block; }
    .thumb-row span { display:block; font-size:10px; color:#64748b; padding:4px 6px; text-align:center; }
    .ext-row { display: flex; flex-wrap: wrap; gap: 8px; margin: 8px 0 12px; }
    .ext-row a { font-size: 12px; font-weight: 700; color: #1d4ed8; text-decoration: none; background: #eff6ff; border: 1px solid #93c5fd; border-radius: 8px; padding: 6px 10px; }
    .nav-row { display: flex; justify-content: space-between; gap: 10px; margin-top: 14px; flex-wrap: wrap; }
    .nav-row a { color: #1d4ed8; text-decoration: none; font-size: 13px; font-weight: 800; }
    textarea { width: 100%; min-height: 80px; border: 1px solid #ddd; border-radius: 8px; padding: 8px; font-family: inherit; font-size: 13px; }
    .tools { display: flex; flex-wrap: wrap; gap: 8px; margin: 10px 0; }
    .tools button { font-family: inherit; font-size: 12px; border: 0; border-radius: 8px; padding: 8px 12px; background: #1a3a52; color: #fff; cursor: pointer; }
    ul { margin: 6px 0; padding-left: 18px; }
    details.pastor { background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 8px 10px; margin-top: 8px; }
    details.pastor summary { cursor: pointer; font-weight: 700; color: #7f1d1d; }
    .svg-coach { background:#f8fafc; border:1px solid #e2e8f0; border-radius:12px; padding:12px; margin:12px 0; }
    .svg-coach button { font-family:inherit; font-size:12px; border:1px solid #cbd5e1; border-radius:8px; padding:6px 10px; background:#fff; cursor:pointer; font-weight:700; }
    .svg-coach button.primary { background:#92400e; color:#fff; border-color:#92400e; }
    @media print {
      .tabs, .tools, .draft-bar, .print-hide, .nav-row, .site-header { display: none !important; }
      .panel { display: block !important; box-shadow: none; page-break-after: always; }
    }
"""


def logo_cls(pillar: str) -> str:
    return f" {pillar}" if pillar in ("t2", "t3", "t4") else ""


def render_page(cfg: dict) -> str:
    pillar = cfg.get("pillar", "t1")
    lc = logo_cls(pillar)
    active = {f"t{i}": "" for i in range(1, 5)}
    active[pillar] = " active" + lc
    steps_rows = "".join(
        f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in cfg["steps"]
    )
    truths = "".join(f"<li>{t}</li>" for t in cfg["truths"])
    quiz = "".join(f"<li>{q}</li>" for q in cfg["quiz"])
    child_do = "".join(f"<li>{x}</li>" for x in cfg["child_do"])
    advance = "".join(f"<li>{x}</li>" for x in cfg["advance"])
    teacher = "".join(f"<li>{x}</li>" for x in cfg["teacher"])
    c_links = "".join(f'<a href="{h}">{lab}</a>' for lab, h in cfg["c_links"])
    ext = "".join(
        f'<a href="{h}" target="_blank" rel="noopener noreferrer">{lab}</a>' for lab, h in cfg.get("ext_links", [])
    )
    quotes = "".join(
        f'<blockquote class="legacy-quote">{q}<cite>{src}</cite></blockquote>' for q, src in cfg.get("quotes", [])
    )
    thumbs = ""
    if cfg.get("thumbs"):
        items = "".join(
            f'<a href="{src}" target="_blank" rel="noopener"><img src="{src}" alt="{lab}" loading="lazy"><span>{lab}</span></a>'
            for lab, src in cfg["thumbs"]
        )
        thumbs = f'<h2>本課參考圖</h2><div class="thumb-row">{items}</div>'
    vi = ""
    if cfg.get("vi"):
        vi = f'<div class="vi-bridge"><strong>越文橋（草稿）：</strong>{cfg["vi"]}</div>'
    extra = cfg.get("extra_html", "")
    layer_tag = "tag-a" if cfg["layer"] == "A" else "tag-b"
    landing = cfg["landing"]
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
    <header class="site-header print-hide">
      <div class="header-top">
        <div class="brand">
          <div class="brand-logo{lc}">{cfg['logo']}</div>
          <div>
            <div class="brand-sub{lc}">信仰四寶 · {cfg['logo']} · 層級 {cfg['layer']} · 波4</div>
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
        <a href="{landing}">{cfg['logo']} Landing</a>
        <a href="curriculum_table.html">課綱表</a>
        {c_links}
        <span style="flex:1 1 auto;"></span>
        <a href="{cfg['next']}">{cfg['next_label']}</a>
      </div>
    </header>

    <div class="draft-bar">母版狀態：<strong>draft</strong> · 波4 L5–L8（二川母庫＋舊 ch 血肉＋越文橋草稿）· C 只錨點 · 一課一焦點。</div>

    <div class="tabs print-hide" role="tablist">
      <button type="button" class="active" data-tab="standard">標準版</button>
      <button type="button" data-tab="child">兒童版</button>
      <button type="button" data-tab="advance">進階</button>
      <button type="button" data-tab="appendix">教師附錄</button>
    </div>

    <section id="standard" class="panel active">
      <h2>本課一句話</h2>
      <p>{cfg['one']}</p>
      <div class="flash"><strong>閃卡口訣：</strong>{cfg['cue']}</div>
      {vi}
      <h2>課目標</h2>
      <p>{cfg['goal']}</p>
      <h2>經文</h2>
      <p>{cfg['scripture']}</p>
      <h2>銜接 A／前後課</h2>
      <p>{cfg['link_a']}</p>
      <h2>動作／節點表</h2>
      <table>
        <thead><tr><th>#</th><th>動作／節點</th><th>意義</th><th>備註</th></tr></thead>
        <tbody>{steps_rows}</tbody>
      </table>
      {extra}
      <h2>溫暖教導（舊頁／二川）</h2>
      {quotes}
      {thumbs}
      <h2>真理要點</h2>
      <ul>{truths}</ul>
      <h2>複習問答</h2>
      <ul>{quiz}</ul>
      <div class="ext-row">{ext}</div>
      <h2>本機筆記</h2>
      <textarea id="notes" placeholder="備課筆記（只存本機）"></textarea>
      <div class="tools">
        <button type="button" id="btnSave">儲存筆記</button>
        <button type="button" id="btnQuiz">顯示／隱藏小測提示</button>
      </div>
      <div id="quiz" style="display:none;" class="flash">小測答案見「複習問答」列。</div>
    </section>

    <section id="child" class="panel">
      <h2>兒童一句話</h2>
      <p>{cfg['child_one']}</p>
      <h2>一起做</h2>
      <ul>{child_do}</ul>
    </section>

    <section id="advance" class="panel">
      <h2>進階／放射</h2>
      <ul>{advance}</ul>
      <details class="pastor"><summary>【牧者審核】敏感區</summary><p>{cfg['pastor']}</p></details>
    </section>

    <section id="appendix" class="panel">
      <h2>教師附錄</h2>
      <ul>{teacher}</ul>
      <p>舊章：<a href="{cfg['old_ch']}">{cfg['old_label']}</a> · 摘錄：<code>docs/curriculum/legacy_extracts/{cfg['extract']}</code></p>
      <p>二川對表：<code>docs/curriculum/legacy_extracts/ERCHUAN_4T_MAP_V1.md</code></p>
    </section>

    <div class="nav-row print-hide">
      <a href="{cfg['prev']}">{cfg['prev_label']}</a>
      <a href="{landing}">{cfg['logo']} Landing</a>
      <a href="{cfg['next']}">{cfg['next_label']}</a>
    </div>
  </div>
  <script>
    (function () {{
      var key = 'bible100_t4_{cfg['id']}_notes';
      var notes = document.getElementById('notes');
      try {{ notes.value = localStorage.getItem(key) || ''; }} catch (e) {{}}
      document.getElementById('btnSave').onclick = function () {{
        try {{ localStorage.setItem(key, notes.value); alert('已儲存於本機'); }} catch (e) {{ alert('無法儲存'); }}
      }};
      document.getElementById('btnQuiz').onclick = function () {{
        var q = document.getElementById('quiz');
        q.style.display = q.style.display === 'none' ? 'block' : 'none';
      }};
      document.querySelectorAll('.tabs button').forEach(function (btn) {{
        btn.addEventListener('click', function () {{
          document.querySelectorAll('.tabs button').forEach(function (b) {{ b.classList.remove('active'); }});
          document.querySelectorAll('.panel').forEach(function (p) {{ p.classList.remove('active'); }});
          btn.classList.add('active');
          document.getElementById(btn.getAttribute('data-tab')).classList.add('active');
        }});
      }});
    }})();
  </script>
</body>
</html>
"""


T4_L8_SVG = """
<div class="svg-coach" id="t4-armor-coach">
  <strong>✋ 穿戴全劇簡易 SVG（波4 · T4-L8 A；T4-L1 厚 SVG 可後加）</strong>
  <p style="margin:6px 0;font-size:13px;color:#64748b;">六件＋禱告：點按鈕高亮。standard 不做靈戰操作手冊。</p>
  <svg viewBox="0 0 720 200" style="width:100%;max-width:720px;height:auto;background:#fff7ed;border-radius:12px;border:1px solid #fed7aa;">
    <rect id="a0" x="8" y="30" width="100" height="100" rx="12" fill="#ffedd5" stroke="#b45309" stroke-width="3"/>
    <text x="58" y="85" text-anchor="middle" font-size="12" font-weight="800">帶子</text>
    <rect id="a1" x="118" y="30" width="100" height="100" rx="12" fill="#ffedd5" stroke="#94a3b8" stroke-width="2"/>
    <text x="168" y="85" text-anchor="middle" font-size="12" font-weight="800">護心</text>
    <rect id="a2" x="228" y="30" width="100" height="100" rx="12" fill="#ffedd5" stroke="#94a3b8" stroke-width="2"/>
    <text x="278" y="85" text-anchor="middle" font-size="12" font-weight="800">鞋</text>
    <rect id="a3" x="338" y="30" width="100" height="100" rx="12" fill="#ffedd5" stroke="#94a3b8" stroke-width="2"/>
    <text x="388" y="85" text-anchor="middle" font-size="12" font-weight="800">盾牌</text>
    <rect id="a4" x="448" y="30" width="100" height="100" rx="12" fill="#ffedd5" stroke="#94a3b8" stroke-width="2"/>
    <text x="498" y="85" text-anchor="middle" font-size="12" font-weight="800">頭盔</text>
    <rect id="a5" x="558" y="30" width="100" height="100" rx="12" fill="#ffedd5" stroke="#94a3b8" stroke-width="2"/>
    <text x="608" y="85" text-anchor="middle" font-size="12" font-weight="800">寶劍</text>
    <text x="360" y="175" text-anchor="middle" font-size="12" font-weight="700" fill="#9a3412" id="aCap">1 真理帶子 — 束腰站穩</text>
  </svg>
  <div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:8px;">
    <button type="button" class="primary" onclick="t4Arm(0)">1 帶子</button>
    <button type="button" onclick="t4Arm(1)">2 護心</button>
    <button type="button" onclick="t4Arm(2)">3 鞋</button>
    <button type="button" onclick="t4Arm(3)">4 盾牌</button>
    <button type="button" onclick="t4Arm(4)">5 頭盔</button>
    <button type="button" onclick="t4Arm(5)">6 寶劍</button>
    <button type="button" onclick="t4Arm(6)">7 禱告</button>
  </div>
</div>
<script>
  const T4CAPS=["1 真理帶子 — 束腰站穩","2 公義護心 — 心歸基督","3 平安福音鞋 — 走出去","4 信心盾牌 — 滅火箭","5 救恩頭盔 — 心思守護","6 聖靈寶劍 — 神話語","7 靠聖靈多方禱告 — 站穩得勝"];
  function t4Arm(i){
    for(let k=0;k<6;k++){
      const el=document.getElementById("a"+k);
      if(!el) continue;
      el.setAttribute("stroke", k===i ? "#b45309" : "#94a3b8");
      el.setAttribute("stroke-width", k===i ? "4" : "2");
    }
    document.getElementById("aCap").textContent=T4CAPS[i]||T4CAPS[6];
  }
</script>
"""


T2 = [
    dict(
        id="T4-T2-L5", pillar="t2", logo="T2", layer="B", title="日用的飲食",
        landing="../../t4_t2_landing.html", old_ch="../../cn/T4/chapters/chapter5.html", old_label="舊 ch5",
        extract="t2_ch5_extract.md · erchuan_T2_prayer_action.md",
        prev="T4-T2-L4.html", prev_label="← 上一課 L4", next="T4-T2-L6.html", next_label="下一課 L6 →",
        one="第一求：求日用飲食——倚靠與感恩，不是囤積焦慮。",
        goal="能做「飲食」手勢，並用感恩禱告面對「今日」的供應。",
        scripture="「我們日用的飲食，今日賜給我們。」（太 6:11）｜「你們要先求他的國和他的義……」（太 6:33）",
        cue="日用飲食——今日倚靠，感謝領受。",
        vi="Cho chúng tôi miếng ăn hằng ngày / Xin cho chúng con hôm nay đồ ăn đủ ngày.（草稿）",
        link_a="三願之後進入「求」；接旨意，開飲食→赦免→試探→頌讚。",
        steps=[
            ("1", "一手放在口前（飲食）", "求供應", "動作"),
            ("2", "口說：日用的飲食，今日賜給我們", "宣言", "禱文"),
            ("3", "雙手打開：感恩已有的一份", "感恩", "應用"),
            ("4", "對照：焦慮囤積 vs 今日倚靠", "分辨", "淺"),
            ("5", "指向下課「免債」", "銜接", "L6"),
        ],
        quotes=[
            ("一手放在口前，（飲食）——我們日用的飲食，今日賜給我們。日用＝Daily bread：求今日所需，學習倚靠。", "舊 ch5／二川 T2 動作版"),
            ("先求神的國與義；飲食求是兒女的倚靠，不是成功神學口號。", "綱目護欄"),
        ],
        thumbs=[
            ("主禱文圖", "../../images/t4/t2/lesson/1ed1e2b3-991f-41d5-8235-e0448971b649.jpg"),
            ("暫存表圖", "../../images/t4/canon_vi_erchuan/4t_table/image005.jpg"),
        ],
        truths=["求的是日用，不是無限欲望清單。", "感恩與分享同屬倚靠。", "兒童：謝謝天父給我們飯。"],
        quiz=["第一求？　日用飲食今日賜給", "手勢？　一手在口前", "勿變？　成功神學"],
        child_one="謝謝天父，給我們今天的飯和菜。",
        child_do=["做吃飯手勢說謝謝。", "飯前一起說這句禱文。"],
        advance=["醫治／財富細節→C。", "貧窮與正義關懷可進放射。"],
        pastor="勿用「信心不夠所以缺乏」羞辱人；物質困境轉介關懷。",
        teacher=["時間：5′旨意 · 15′飲食動作 · 10′感恩 · 10′互教 · 5′禱", "道具：餅／圖卡", "陷阱：反成功神學。"],
        c_links=[("C 工具箱", "../radiant/t4_index.html")], ext_links=[],
    ),
    dict(
        id="T4-T2-L6", pillar="t2", logo="T2", layer="B", title="免我們的債",
        landing="../../t4_t2_landing.html", old_ch="../../cn/T4/chapters/chapter5.html", old_label="舊 ch5",
        extract="t2_ch5_extract.md · erchuan_T2_prayer_action.md",
        prev="T4-T2-L5.html", prev_label="← 上一課 L5", next="T4-T2-L7.html", next_label="下一課 L7 →",
        one="第二求：免我們的債，如同我們免了人的債——被饒恕的人去饒恕。",
        goal="能做雙向「免債」動作；分辨饒恕與復和界線（淺）。",
        scripture="「免我們的債，如同我們免了人的債。」（太 6:12）｜「……彼此饒恕，正如神在基督裡饒恕了你們。」（弗 4:32）",
        cue="免債——神免我，我也免人。",
        vi="Và tha thứ cho chúng tôi… như chúng tôi tha thứ… / Xin tha tội lỗi…（草稿）",
        link_a="接飲食；饒恕是關係的「日用」。",
        steps=[
            ("1", "一手向外揮：神免我的債", "領受赦免", "動作"),
            ("2", "另一手向外揮：我免人的債", "饒恕他人", "動作"),
            ("3", "口說太 6:12", "宣言", "禱文"),
            ("4", "安靜：有誰需要我去求饒／去饒恕？", "應用", "本週"),
            ("5", "指向試探／兇惡（L7）", "銜接", "護欄"),
        ],
        quotes=[
            ("一手揮出（免我的罪），另一手揮出（免人的罪）。我們先要免了別人的債……正如神在基督裡饒恕了你們。", "舊 ch5／二川"),
            ("復和有界：饒恕是內心交託；安全界線與家暴等個案【牧】，主課不做法庭。", "綱目護欄"),
        ],
        thumbs=[
            ("legacy", "../../images/t4/t2/legacy/image020.jpg"),
            ("暫存", "../../images/t4/canon_vi_erchuan/4t_table/image006.jpg"),
        ],
        truths=["饒恕根於已被饒恕。", "勿羞辱受害者「你必須立刻擁抱」。", "兒童：對不起／原諒你。"],
        quiz=["第二求？　免我們的債如同我們免人", "雙揮手？　神免我／我免人", "敏感個案？　轉介牧者"],
        child_one="天父原諒我，我也學習說：我原諒你。",
        child_do=["兩手向外揮兩次。", "練習「對不起／沒關係」。"],
        advance=["復和與界線【牧】。", "去識別案例只進教師附錄。"],
        pastor="家暴／虐待勿逼「立刻和好」；轉介專業與牧養。",
        teacher=["時間：5′飲食 · 15′免債 · 10′安靜 · 10′互教 · 5′禱", "道具：兩張「債」紙撕掉", "陷阱：勿公開點名債務。"],
        c_links=[("C 工具箱", "../radiant/t4_index.html")], ext_links=[],
    ),
    dict(
        id="T4-T2-L7", pillar="t2", logo="T2", layer="B", title="不遇試探／脫離兇惡",
        landing="../../t4_t2_landing.html", old_ch="../../cn/T4/chapters/chapter5.html", old_label="舊 ch5",
        extract="t2_ch5_extract.md · erchuan_T2_prayer_action.md",
        prev="T4-T2-L6.html", prev_label="← 上一課 L6", next="T4-T2-L8.html", next_label="下一課 L8 →",
        one="主軸＝兩求合一淺教：求不遇試探、救我們脫離兇惡——儆醒離開，不獵巫。",
        goal="能做「轉頭離開」動作；分清遇見 vs 尋見試探；趕鬼細則→C。",
        scripture="「不叫我們遇見試探；救我們脫離兇惡。」（太 6:13）｜「各人被試探，乃是被自己的私欲牽引……」（雅 1:14–15）",
        cue="離開試探，求主救我們脫離兇惡。",
        vi="Xin đừng để chúng tôi bị cám dỗ, nhưng cứu chúng tôi khỏi điều ác.（草稿）",
        link_a="免債之後的護欄；收束前的屬靈清醒。",
        steps=[
            ("1", "頭側向一面：遇見試探", "警覺", "動作"),
            ("2", "轉身離開：不尋見、不懷胎", "逃離", "應用"),
            ("3", "雙手推開：脫離兇惡", "救拔", "動作"),
            ("4", "口說兩求合一", "宣言", "禱文"),
            ("5", "指向頌讚 L8", "銜接", "國度權柄榮耀"),
        ],
        quotes=[
            ("頭側向另一面（見試探）……遇見(被動) vs 尋見(主動)；儆醒禱告，有試探時不可容讓意念懷胎。", "舊 ch5／二川"),
            ("standard 不寫趕鬼步驟；靈戰操作細則→C【牧】。", "綱目易過載"),
        ],
        thumbs=[
            ("legacy", "../../images/t4/t2/legacy/image024.jpg"),
            ("暫存", "../../images/t4/canon_vi_erchuan/4t_table/image007.jpg"),
        ],
        truths=["兩求可合一淺教。", "多數試探從私欲。", "兒童：走開不好的引誘。"],
        quiz=["兩求？　不遇試探／脫離兇惡", "遇見vs尋見？　被動vs主動", "趕鬼細則？　進C"],
        child_one="不好的引誘來了，我們走開，求耶穌保護。",
        child_do=["轉身說「走開」。", "雙手推開說「求主救我」。"],
        advance=["趕鬼／靈戰操作→C【牧】。", "成癮轉介。"],
        pastor="兒童攔截恐嚇圖像；勿把情緒問題一律當鬼附。",
        teacher=["時間：5′免債 · 15′兩求 · 10′案例淺 · 10′互教 · 5′禱", "道具：箭頭「離開」", "陷阱：勿變獵巫課。"],
        c_links=[("C 工具箱", "../radiant/t4_index.html")], ext_links=[],
    ),
    dict(
        id="T4-T2-L8", pillar="t2", logo="T2", layer="B", title="國度權柄榮耀＋禱告生活",
        landing="../../t4_t2_landing.html", old_ch="../../cn/T4/chapters/chapter5.html", old_label="舊 ch5",
        extract="t2_ch5_extract.md · erchuan_T2_prayer_action.md",
        prev="T4-T2-L7.html", prev_label="← 上一課 L7", next="../../t4_t2_landing.html", next_label="回 T2 Landing →",
        one="頌讚收束：國度、權柄、榮耀全是你的——並把主禱文落成一週禱告節奏。",
        goal="能做王冠／握拳／舉手三段；訂一週簡表（禁食復興→C）。",
        scripture="「因為國度、權柄、榮耀，全是你的，直到永遠。阿們。」（太 6:13）",
        cue="國度・權柄・榮耀——全是你的。",
        vi="Vì Vương quốc… sức mạnh… vinh quang. Mãi mãi. Amen. / Vì nước, quyền, vinh hiển…（草稿）",
        link_a="七求憑據＝神真有國度能力榮耀；T2 柱結業回 Landing／可進 T3。",
        steps=[
            ("1", "兩手指作王冠：國度", "主權", "動作"),
            ("2", "兩手握拳：權柄", "能力", "動作"),
            ("3", "兩手向上：榮耀", "頌讚", "動作"),
            ("4", "串念全文主禱文一遍", "收束", "全劇回顧"),
            ("5", "寫一週三個禱告時段", "生活", "SOP"),
        ],
        quotes=[
            ("兩手指作王冠（國度）；兩手握拳（權柄）；兩手伸向上（榮耀）——因為國度、權柄、榮耀全是你的。", "舊 ch5／二川"),
            ("國度：上帝掌管一切；權柄：執行能力；榮耀：配得頌讚——七大祈求的憑據。", "舊 ch5"),
        ],
        thumbs=[
            ("國度圖", "../../images/t4/t2/lesson/441e0085-ffb7-4946-a53f-3b25739e620c.jpg"),
            ("暫存", "../../images/t4/canon_vi_erchuan/4t_table/image008.jpg"),
        ],
        truths=["頌讚把祈求錨在神自己。", "禱告生活＝小步節奏。", "禁食／復興細節→C。"],
        quiz=["三段動作？　國度權柄榮耀", "憑據意義？　神真有國／能／榮", "本週作業？　三個禱告時段"],
        child_one="我們拍手讚美：國度、能力、榮耀都是天父的！",
        child_do=["王冠／握拳／舉手各一次。", "一起說阿們。"],
        advance=["禁食／復興聚會→C。", "ACTS 禱告法可連舊頁。"],
        pastor="勿用「你沒有榮耀神」羞辱；結業溫柔祝福。",
        teacher=["時間：5′試探 · 15′頌讚三段 · 10′全文 · 10′一週表 · 5′祝福", "道具：冠卡片", "陷阱：勿變表演賽。"],
        c_links=[("C 工具箱", "../radiant/t4_index.html"), ("T3 Landing", "../../t4_t3_landing.html")],
        ext_links=[],
    ),
]

T3 = [
    dict(
        id="T4-T3-L5", pillar="t3", logo="T3", layer="B", title="我信聖靈",
        landing="../../t4_t3_landing.html", old_ch="../../cn/T4/chapters/chapter9.html", old_label="舊 ch9",
        extract="t3_ch9_extract.md · erchuan_T3_creed_action.md",
        prev="T4-T3-L4.html", prev_label="← 上一課 L4", next="T4-T3-L6.html", next_label="下一課 L6 →",
        one="我信聖靈——位格與同在（淺）：聖靈幫助我信、助我活。",
        goal="能做「鴿子降落」手勢；一句話說明聖靈是神、與我同在。",
        scripture="「我信聖靈。」｜「保惠師……要引導你們明白一切的真理。」（約 16:13）",
        cue="我信聖靈——祂與我同在、幫助我。",
        vi="Tôi tin Thánh Linh.（草稿）",
        link_a="基督段後進入聖靈段；爭議細節【牧】／C。",
        steps=[
            ("1", "雙手拇指勾、掌心外、從頭撥至胸前", "聖靈降臨", "動作"),
            ("2", "口說：我信聖靈", "認信", "信經"),
            ("3", "按胸：祂幫助我禱告／遵行", "同在", "應用"),
            ("4", "勿灌恩賜清單大戰", "護欄", "淺"),
            ("5", "指向教會（L6）", "銜接", "家"),
        ],
        quotes=[
            ("高舉雙手……雙掌撥動向下——喻意聖靈如鴿子降落。Tôi tin Thánh Linh.", "二川 T3 動作版"),
            ("聖靈論爭議標【牧】；主課先穩「同在與幫助」。", "綱目"),
        ],
        thumbs=[
            ("信經圖", "../../images/t4/t3/lesson/0e960a71-bc62-446e-aebb-f49b7f6dfcbf.jpg"),
            ("暫存", "../../images/t4/canon_vi_erchuan/4t_table/image015.png"),
        ],
        truths=["聖靈是神的位格，不是氣氛。", "兒童：聖靈幫助我。", "恩賜辯論不進 standard。"],
        quiz=["口訣？　我信聖靈", "動作意象？　鴿子降臨", "爭議？　進牧者／C"],
        child_one="聖靈像好幫手，住在信耶穌的人心裡。",
        child_do=["做撥手動作。", "說：聖靈幫助我。"],
        advance=["聖靈論爭議【牧】。", "恩賜與果子→C。"],
        pastor="勿製造「沒方言＝沒聖靈」羞辱。",
        teacher=["時間：5′再來 · 15′聖靈 · 10′背誦 · 10′互教 · 5′禱", "道具：白鴿圖", "陷阱：勿灌系統神學。"],
        c_links=[("C 工具箱", "../radiant/t4_index.html")], ext_links=[],
    ),
    dict(
        id="T4-T3-L6", pillar="t3", logo="T3", layer="B", title="聖而公之教會",
        landing="../../t4_t3_landing.html", old_ch="../../cn/T4/chapters/chapter9.html", old_label="舊 ch9",
        extract="t3_ch9_extract.md · erchuan_T3_creed_action.md",
        prev="T4-T3-L5.html", prev_label="← 上一課 L5", next="T4-T3-L7.html", next_label="下一課 L7 →",
        one="我信聖而公之教會——蒙召群體，不只是建築物。",
        goal="能做「屋頂／家」手勢；連到自己的地方教會生活。",
        scripture="「我信聖而公之教會。」｜「……永生神的教會。」（提前 3:15）",
        cue="教會是家——我們同屬基督的身體。",
        vi="Tôi tin Hội Thánh thánh và công giáo（傳統用語；草稿需人校）。",
        link_a="聖靈之後是群體；catholic＝普世／大公，非某品牌廣告。",
        steps=[
            ("1", "雙手過頭中指相觸如屋頂", "教會是家", "動作"),
            ("2", "口說：我信聖而公之教會", "認信", "信經"),
            ("3", "圈出「我的小組／教會」", "在地", "應用"),
            ("4", "一（unity）淺點：同信一主", "合一", "淺"),
            ("5", "指向相通＋赦罪", "銜接", "L7"),
        ],
        quotes=[
            ("兩手高舉過頭，中指互碰如屋頂——喻意教會是一個家。", "二川／舊 ch9"),
            ("教會論細辯→進階；主課連地方教會生活。", "綱目"),
        ],
        thumbs=[
            ("教會", "../../images/t4/t3/lesson/be3382e4-8cc4-4e15-ab50-bcf79e3902b4.jpg"),
            ("暫存", "../../images/t4/canon_vi_erchuan/4t_table/image016.png"),
        ],
        truths=["教會＝蒙召群體。", "兒童：我們是一家。", "勿攻擊其他宗派作主菜。"],
        quiz=["動作？　屋頂／家", "焦點？　蒙召群體", "下節？　相通與赦罪"],
        child_one="教會像一個家，我們一起信耶穌。",
        child_do=["比屋頂。", "說出一個教會好朋友的名字。"],
        advance=["教會論／宗派【牧】淺。", "連 CM 教育旅程可選。"],
        pastor="「公教」用語向小白解釋＝普世大公，避免誤會。",
        teacher=["時間：5′聖靈 · 15′教會家 · 10′在地連結 · 10′互教 · 5′禱", "道具：小屋圖", "陷阱：勿變教會政治課。"],
        c_links=[("C 工具箱", "../radiant/t4_index.html")], ext_links=[],
    ),
    dict(
        id="T4-T3-L7", pillar="t3", logo="T3", layer="B", title="聖徒相通＋罪得赦免",
        landing="../../t4_t3_landing.html", old_ch="../../cn/T4/chapters/chapter9.html", old_label="舊 ch9",
        extract="t3_ch9_extract.md · erchuan_T3_creed_action.md",
        prev="T4-T3-L6.html", prev_label="← 上一課 L6", next="T4-T3-L8.html", next_label="下一課 L8 →",
        one="相通＋赦罪：一起信、被原諒——生命共同體與清潔良心。",
        goal="能做相交與「甩脫罪」動作；紀律細節【牧】。",
        scripture="「我信聖徒相通；我信罪得赦免。」｜「我們若認自己的罪……」（約壹 1:9）",
        cue="相通分享；罪得赦免——甩開重擔。",
        vi="Tôi tin sự cảm thông của thánh đồ; Tôi tin sự tha tội.（草稿）",
        link_a="教會生活的縱向（與神）與橫向（與人）。",
        steps=[
            ("1", "雙手相握／分享姿：相通", "團契", "動作"),
            ("2", "雙手大力甩脫：罪得赦免", "釋放", "動作"),
            ("3", "口說兩句信經", "認信", "統一"),
            ("4", "本週：一個相交＋一次認罪清潔", "應用", "雙向"),
            ("5", "指向復活＋永生", "銜接", "L8"),
        ],
        quotes=[
            ("「相通」＝互通有無、團契、生命共同體……然後兩手大力甩脫，喻意罪得赦免。", "舊 ch9／二川"),
            ("紀律與除名【牧】；主課先穩恩典與相交。", "綱目"),
        ],
        thumbs=[
            ("legacy", "../../images/t4/t3/legacy/image020.png"),
            ("暫存", "../../images/t4/canon_vi_erchuan/4t_table/image021.png"),
        ],
        truths=["相通有縱有橫。", "赦免根於十架。", "兒童：一起信、被原諒。"],
        quiz=["兩句？　聖徒相通／罪得赦免", "甩手？　赦免", "紀律細則？　牧者"],
        child_one="我們一起做朋友信耶穌；做錯就說對不起，天父赦免。",
        child_do=["握手＋甩手。", "說：耶穌赦免我。"],
        advance=["教會紀律【牧】。", "約壹 1 相交深讀。"],
        pastor="公開認罪尺度謹慎；羞恥創傷轉介。",
        teacher=["時間：5′教會 · 15′雙動作 · 10′應用 · 10′互教 · 5′禱", "道具：重物紙再扔掉", "陷阱：勿逼公開隱私。"],
        c_links=[("C 工具箱", "../radiant/t4_index.html")], ext_links=[],
    ),
    dict(
        id="T4-T3-L8", pillar="t3", logo="T3", layer="B", title="身體復活＋永生",
        landing="../../t4_t3_landing.html", old_ch="../../cn/T4/chapters/chapter9.html", old_label="舊 ch9",
        extract="t3_ch9_extract.md · erchuan_T3_creed_action.md",
        prev="T4-T3-L7.html", prev_label="← 上一課 L7", next="../../t4_t3_landing.html", next_label="回 T3 Landing →",
        one="身體復活＋永生——末世盼望：將來身體也好，永遠與神同在。",
        goal="能做「倒下再起來／望天」動作；異端末世→C。",
        scripture="「我信身體復活；我信永生。」｜「……那些義人要往永生裏去。」（太 25:46）",
        cue="身體復活；我信永生——永遠與主同在。",
        vi="Tôi tin sự sống lại của thân thể; Tôi tin sự sống đời đời.（草稿）",
        link_a="信經結業；可回 T3 Landing 或進 T4 軍裝柱。",
        steps=[
            ("1", "彎腰手下垂如死，再起來：身體復活", "盼望", "動作"),
            ("2", "雙手向上望天：永生", "永遠同在", "動作"),
            ("3", "口說兩句＋阿們", "認信", "結業"),
            ("4", "串念信經全文一遍（可分段）", "全劇回顧", "A 呼應"),
            ("5", "祝福：今生已開始永生", "應用", "約5:24"),
        ],
        quotes=[
            ("彎下如死去，再伸起上身望天——身體復活與永生。永生是永遠與神同在；信主後今生已開始。", "舊 ch9／二川"),
            ("異端末世時間表→C【牧】；兒童用盼望語言。", "綱目"),
        ],
        thumbs=[
            ("復活", "../../images/t4/t3/lesson/16dc7461-8155-4e57-9b9e-8bcfc6e68b0e.jpg"),
            ("暫存", "../../images/t4/canon_vi_erchuan/4t_table/image022.png"),
        ],
        truths=["復活是身體與盼望。", "永生有始無終與神同在。", "勿恐嚇兒童。"],
        quiz=["兩句？　身體復活／永生", "今生？　已出死入生", "異端細節？　C"],
        child_one="將來我們的身體也會好好的；我們永遠和耶穌在一起。",
        child_do=["倒下再起來。", "舉手說「永生」。"],
        advance=["末世異端→C【牧】。", "新天新地一瞥。"],
        pastor="喪慟學員温柔陪伴；勿用地獄細節驚嚇兒童班。",
        teacher=["時間：5′赦罪 · 15′雙動作 · 10′全文 · 10′祝福 · 5′結業", "道具：空墳墓圖", "陷阱：勿時間表辯論。"],
        c_links=[("C 工具箱", "../radiant/t4_index.html"), ("T4 Landing", "../../t4_t4_landing.html")],
        ext_links=[],
    ),
]

T4 = [
    dict(
        id="T4-T4-L5", pillar="t4", logo="T4", layer="B", title="信心盾牌",
        landing="../../t4_t4_landing.html", old_ch="../../cn/T4/chapters/chapter13.html", old_label="舊 ch13",
        extract="t4_ch13_extract.md · erchuan_T4_armor_action.md",
        prev="T4-T4-L4.html", prev_label="← 上一課 L4", next="T4-T4-L6.html", next_label="下一課 L6 →",
        one="信心盾牌——滅盡惡者火箭：信靠勝過眼見恐嚇。",
        goal="能舉盾動作；說出「憑信心不憑眼見」一句。",
        scripture="「此外，又拿著信德當作籐牌，可以滅盡那惡者一切的火箭。」（弗 6:16）",
        cue="信心盾牌——舉起「我信」，滅火箭。",
        vi="Lấy thêm đức tin làm thuẫn… dập tắt được các tên lửa của kẻ dữ.（草稿）",
        link_a="鞋之後第四件；疑懼與焦慮轉介附錄。",
        steps=[
            ("1", "前臂橫舉如盾", "防衛", "動作"),
            ("2", "口說：信德當作籐牌", "宣言", "經文"),
            ("3", "點名火箭：謊言／恐懼／控告（淺）", "辨識", "應用"),
            ("4", "用一句應許頂住", "信靠", "操練"),
            ("5", "指向頭盔", "銜接", "L6"),
        ],
        quotes=[
            ("信德＝信心或信實……行事為人不是憑眼見，而是憑信心；信心使我們勝過世界。", "舊 ch13／二川"),
            ("祂成為我們大小的盾牌（詩 91）。", "舊 ch13"),
        ],
        thumbs=[
            ("軍裝", "../../images/t4/t4/lesson/1f3afc77-ef50-4168-b28a-75c6016a613a.jpg"),
            ("暫存", "../../images/t4/canon_vi_erchuan/4t_table/image030.png"),
        ],
        truths=["盾牌是信靠基督。", "兒童：舉牌我信。", "焦慮嚴重轉介。"],
        quiz=["盾牌？　信心／信德", "滅什麼？　惡者火箭", "下件？　救恩頭盔"],
        child_one="我們舉起「我相信耶穌」的盾牌。",
        child_do=["舉臂當盾。", "說：我相信耶穌。"],
        advance=["疑懼／靈命低潮。", "約壹 5:4。"],
        pastor="臨床焦慮／恐慌勿只靠口號；轉介關懷。",
        teacher=["時間：5′鞋 · 15′盾 · 10′應許卡 · 10′互教 · 5′禱", "道具：紙盾", "陷阱：勿羞辱恐懼。"],
        c_links=[("C 工具箱", "../radiant/t4_index.html")], ext_links=[],
    ),
    dict(
        id="T4-T4-L6", pillar="t4", logo="T4", layer="B", title="救恩頭盔",
        landing="../../t4_t4_landing.html", old_ch="../../cn/T4/chapters/chapter13.html", old_label="舊 ch13",
        extract="t4_ch13_extract.md · erchuan_T4_armor_action.md",
        prev="T4-T4-L5.html", prev_label="← 上一課 L5", next="T4-T4-L7.html", next_label="下一課 L7 →",
        one="救恩頭盔——心思守護：記得我屬耶穌，拒絕控告。",
        goal="能做戴盔動作；宣告「我是神兒女／有永生」兩句。",
        scripture="「並戴上救恩的頭盔。」（弗 6:17）｜「……叫你們知道自己有永生。」（約壹 5:13）",
        cue="救恩頭盔——守護心思，記得我屬祂。",
        vi="Lấy sự cứu chuộc làm mão trụ / Đội mão trụ cứu rỗi.（草稿）",
        link_a="第五件；媒體／意念操練在附錄。",
        steps=[
            ("1", "雙手戴盔於頭", "守護", "動作"),
            ("2", "口說：救恩的頭盔", "宣言", "經文"),
            ("3", "宣告：我是神的兒女", "身分", "應用"),
            ("4", "本週：限制一句毒媒體／毒念頭", "操練", "媒體"),
            ("5", "指向寶劍", "銜接", "L7"),
        ],
        quotes=[
            ("頭盔保護頭部，也是部隊標誌……救恩：過去、現在、將來祂都拯救。", "舊 ch13／二川"),
            ("宣告已是神兒女、已擁有永生、以基督的心為心。", "二川操練點"),
        ],
        thumbs=[
            ("頭盔", "../../images/t4/t4/lesson/5dc3f88c-282a-43ec-a4d0-db4d76c133d2.jpg"),
            ("暫存", "../../images/t4/canon_vi_erchuan/4t_table/image031.jpg"),
        ],
        truths=["頭盔＝救恩身分。", "兒童：記得我屬耶穌。", "意念爭戰不恐嚇。"],
        quiz=["頭盔？　救恩", "宣告？　神兒女／有永生", "下件？　聖靈寶劍"],
        child_one="戴上頭盔：我是天父的孩子！",
        child_do=["雙手戴頭。", "說：我屬耶穌。"],
        advance=["意念爭戰／媒體齋戒。", "林後 10:5 淺。"],
        pastor="強迫觀念／自傷意念立即轉介專業。",
        teacher=["時間：5′盾 · 15′盔 · 10′宣告 · 10′媒體約 · 5′禱", "道具：紙盔", "陷阱：勿比較屬靈程度。"],
        c_links=[("C 工具箱", "../radiant/t4_index.html")], ext_links=[],
    ),
    dict(
        id="T4-T4-L7", pillar="t4", logo="T4", layer="B", title="聖靈寶劍",
        landing="../../t4_t4_landing.html", old_ch="../../cn/T4/chapters/chapter13.html", old_label="舊 ch13",
        extract="t4_ch13_extract.md · erchuan_T4_armor_action.md",
        prev="T4-T4-L6.html", prev_label="← 上一課 L6", next="T4-T4-L8.html", next_label="下一課 L8 全劇 →",
        one="聖靈的寶劍＝神的道——緊抓、善用、不誤用經文傷人。",
        goal="能持劍姿＋背一句經文；解經誤用進 advance。",
        scripture="「拿著聖靈的寶劍，就是神的道。」（弗 6:17）｜「神的道是活潑的……」（來 4:12）",
        cue="聖靈寶劍——神話語，一句就夠用。",
        vi="Cầm gươm của Đức Thánh Linh, là lời Đức Chúa Trời.（草稿）",
        link_a="第六件；下節 L8 串全劇。",
        steps=[
            ("1", "雙手向前如持劍／持經", "裝備", "動作"),
            ("2", "口說：聖靈的寶劍就是神的道", "宣言", "經文"),
            ("3", "選一句本週背誦卡", "操練", "背經"),
            ("4", "提醒：用得好造就，亂砍傷人", "護欄", "應用"),
            ("5", "指向 L8 全劇", "銜接", "穿戴 SOP"),
        ],
        quotes=[
            ("寶劍是攻擊性武器，用得好發揮果效；用不好傷人害己。耶穌用經文抵擋試探（太 4）。", "舊 ch13／二川"),
            ("緊抓神的話；隨聖靈運用；按神話語禱告。", "二川操練"),
        ],
        thumbs=[
            ("寶劍", "../../images/t4/t4/lesson/abe988bb-6b60-4119-844e-255dc8feb201.jpg"),
            ("暫存", "../../images/t4/canon_vi_erchuan/4t_table/image032.jpg"),
        ],
        truths=["劍＝神話語。", "兒童：一句經文。", "勿武器化經文攻擊人。"],
        quiz=["寶劍是？　神的道", "本週作業？　一句背誦", "下節？　全劇穿戴"],
        child_one="聖經的話像寶劍，幫助我們走對的路。",
        child_do=["持經姿勢。", "背一句短經文。"],
        advance=["解經誤用案例。", "太4試探對讀。"],
        pastor="勿鼓勵人用經文咒罵他人。",
        teacher=["時間：5′盔 · 15′劍 · 10′背經 · 10′互教 · 5′禱", "道具：經文卡", "陷阱：勿背誦競賽羞辱。"],
        c_links=[("C 工具箱", "../radiant/t4_index.html")], ext_links=[],
    ),
    dict(
        id="T4-T4-L8", pillar="t4", logo="T4", layer="A", title="穿戴操練與得勝生活",
        landing="../../t4_t4_landing.html", old_ch="../../cn/T4/chapters/chapter13.html", old_label="舊 ch13",
        extract="t4_ch13_extract.md · erchuan_T4_armor_action.md",
        prev="T4-T4-L7.html", prev_label="← 上一課 L7", next="../../t4_t4_landing.html", next_label="回 T4 Landing →",
        one="第二個 A：六件串全劇＋日常精簡 SOP——靠主站穩，多方禱告。",
        goal="能依序穿戴六件並以禱告收束；訂 7 日微操練（21日細表→附錄／C）。",
        scripture="「要穿戴神所賜的全副軍裝……靠著聖靈，隨時多方禱告祈求。」（弗 6:11,18）",
        cue="全副穿上——站穩，禱告，得勝生活。",
        vi="Trang bị đầy đủ áo giáp… nhờ Đức Thánh Linh… cầu nguyện.（草稿）",
        link_a="呼應 T4-L1 全劇；L2–L7 節點合成可教流程。靈戰操作細則→C【牧】。",
        steps=[
            ("1", "束帶子→護心→鞋", "前三件", "複習"),
            ("2", "盾→盔→劍", "後三件", "複習"),
            ("3", "舉手：靠聖靈多方禱告", "收束", "弗6:18"),
            ("4", "兩兩互教全劇 3 分鐘", "教得出", "A"),
            ("5", "訂 7 日：每日一件＋一句經文", "SOP", "生活"),
        ],
        quotes=[
            ("穿戴神所賜的全副軍裝，抵擋魔鬼的詭計，站立得穩……先在主裡剛強，再穿戴。", "舊 ch13"),
            ("standard 不做靈戰操作手冊；得勝是倚靠與操練，不是表演。", "綱目護欄"),
        ],
        thumbs=[
            ("全套", "../../images/t4/t4/lesson/fc8fc9eb-6119-4096-9db3-f41407d3e52a.jpg"),
            ("Why&How暫存", "../../images/t4/canon_vi_erchuan/whyhow_pptx/image1.jpeg"),
        ],
        truths=["全劇可教、可練。", "禱告是作戰維生。", "兒童：全套律動。"],
        quiz=["六件順序？　帶護鞋盾盔劍", "收束？　多方禱告", "細則靈戰？　C"],
        child_one="我們一件一件穿上，跟著耶穌站得穩。",
        child_do=["六個動作律動一遍。", "說：靠著主，我站穩。"],
        advance=["21日表→附錄／C。", "靈戰操作細則【牧】→C。"],
        pastor="反獵巫；精神疾病轉介；勿承諾「穿完就無苦難」。",
        teacher=["時間：10′串六件 · 15′互教 · 10′7日表 · 10′禱告 · 5′結業祝福", "道具：六件圖卡", "陷阱：勿變成軍訓口號秀。"],
        c_links=[("C 工具箱", "../radiant/t4_index.html"), ("T 總覽", "../../t4_landing.html")],
        ext_links=[],
        extra_html=T4_L8_SVG,
    ),
]


def patch_l4_next() -> None:
    patches = {
        "T4-T2-L4.html": (
            r'href="\.\./\.\./t4_t2_landing\.html">回 T2 課表[^<]*',
            'href="T4-T2-L5.html">下一課 L5 →',
        ),
        "T4-T3-L4.html": (
            r'href="\.\./\.\./t4_t3_landing\.html">回 T3 課表[^<]*',
            'href="T4-T3-L5.html">下一課 L5 →',
        ),
        "T4-T4-L4.html": (
            r'href="\.\./\.\./t4_t4_landing\.html">回 T4 課表[^<]*',
            'href="T4-T4-L5.html">下一課 L5 →',
        ),
    }
    for name, (pat, repl) in patches.items():
        path = OUT / name
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        text2, n = re.subn(pat, repl, text)
        # also fix nav-row duplicate landing-only next
        text2, n2 = re.subn(
            r'(next_label|下一課[^<]*)',
            lambda m: m.group(0),
            text2,
        )
        if n:
            path.write_text(text2, encoding="utf-8")
            print("patched next links in", name, "count", n)
        else:
            # fallback plain replace of known stub phrases
            for old in (
                "回 T2 課表（L5+ 產線中）→",
                "回 T3 課表（L5+ 產線中）→",
                "回 T4 課表（L5+ 產線中）→",
            ):
                if old in text:
                    pillar = name[5:7]  # T2/T3/T4
                    text = text.replace(f'href="../../t4_{pillar.lower()}_landing.html">{old}', f'href="T4-{pillar}-L5.html">下一課 L5 →')
                    # chrome + nav may differ
                    text = text.replace(old, "下一課 L5 →")
                    # fix hrefs that still point landing for next
                    text = text.replace(
                        f'href="../../t4_{pillar.lower()}_landing.html">下一課 L5 →',
                        f'href="T4-{pillar}-L5.html">下一課 L5 →',
                    )
                    path.write_text(text, encoding="utf-8")
                    print("patched stub phrase in", name)
                    break
            else:
                print("WARN no L4 next patch", name)


def main() -> None:
    for cfg in T2 + T3 + T4:
        path = OUT / f"{cfg['id']}.html"
        path.write_text(render_page(cfg), encoding="utf-8")
        print("wrote", path.relative_to(ROOT))
    patch_l4_next()


if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / "languages"

T2 = r'''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8"/><meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>T2｜主禱文 · 禱告屋平面</title>
<style>
:root{--ink:#18202C;--muted:#3d4a5c;--wall:#5b4632;--floor:#fffaf3}
*{box-sizing:border-box}
body{margin:0;font-family:"Microsoft JhengHei","Noto Sans TC",sans-serif;background:linear-gradient(180deg,#f3e7d3,#FAF8F5 40%);color:var(--ink);font-size:15px;line-height:1.55}
a{color:#0f766e}
.wrap{max-width:980px;margin:0 auto;padding:12px 14px 56px}
.nav{display:flex;flex-wrap:wrap;gap:10px;margin-bottom:12px;font-size:13px;font-weight:800}
.nav a{text-decoration:none;color:var(--muted)}.nav a.on{color:#0f766e;background:#fff;padding:4px 10px;border-radius:999px;border:1px solid #99f6e4}
.top{background:#fff;border:2px solid #d6c4a8;border-radius:18px;padding:16px 18px;margin-bottom:14px}
.top .k{font-size:12px;font-weight:900;color:#0f766e}
.top h1{margin:6px 0;font-size:clamp(22px,4vw,30px);font-weight:900;line-height:1.2}
.top p{margin:0 0 10px;color:var(--muted);max-width:42em}
.lens{display:flex;flex-wrap:wrap;gap:8px;font-size:12.5px;font-weight:800}
.lens span{background:#ecfdf5;border:1px solid #6ee7b7;border-radius:999px;padding:5px 10px;color:#065f46}
.cta{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
.btn{display:inline-flex;padding:11px 14px;border-radius:12px;font-weight:900;text-decoration:none!important;font-size:14px}
.btn-main{background:#f59e0b;color:#111}.btn-ghost{background:#fff;border:2px solid #0f766e;color:#0f766e}
h2{margin:18px 0 8px;font-size:19px}.hint{margin:0 0 12px;color:var(--muted);font-size:14px}
.plan{margin:10px 0 20px;padding:16px;background:#e8dcc8;border:4px solid var(--wall);border-radius:8px;box-shadow:inset 0 0 0 2px #c4b091}
.plan .title{text-align:center;font-weight:900;font-size:14px;color:var(--wall);margin-bottom:10px;letter-spacing:.08em}
.floor{display:grid;grid-template-columns:1.1fr 1fr 1fr;grid-template-rows:auto auto;gap:0;background:var(--floor);border:3px solid var(--wall);min-height:320px}
@media(max-width:720px){.floor{grid-template-columns:1fr;min-height:0}}
.room{display:block;text-decoration:none;color:var(--ink);padding:14px 12px;position:relative;border:2px solid var(--wall);min-height:140px}
.room:hover{background:#fff7e6}
.doorway{position:absolute;background:#FAF8F5;border:2px dashed #c47a12;font-size:10px;font-weight:900;color:#9a3412;padding:2px 6px}
.hall{grid-column:1;grid-row:1/span 2;background:linear-gradient(180deg,#ecfdf5,#fff)}
.wish{grid-column:2;grid-row:1;background:linear-gradient(180deg,#fef9c3,#fff)}
.ask{grid-column:3;grid-row:1;background:linear-gradient(180deg,#e0e7ff,#fff)}
.porch{grid-column:2/span 2;grid-row:2;background:linear-gradient(90deg,#ffe4e6,#fff)}
@media(max-width:720px){.hall,.wish,.ask,.porch{grid-column:auto;grid-row:auto}}
.who{font-size:11px;font-weight:900;color:#0f766e}
.room h3{margin:6px 0;font-size:17px}
.job{margin:0;font-size:13px;font-weight:700;line-height:1.4}
.symptom{margin:10px 0 0;font-size:12.5px;color:#9a3412;font-weight:700;background:rgba(254,243,199,.7);padding:8px;border-radius:8px}
.lessons{margin:8px 0 0;font-size:12px;font-weight:800;color:var(--muted)}
.flowline{margin:0 0 16px;padding:12px 14px;background:#18202C;color:#fff7ed;border-radius:12px;font-size:13.5px;font-weight:700}
.flowline ol{margin:8px 0 0;padding-left:18px}.flowline li{margin:4px 0}
.checks{display:grid;gap:8px;margin-bottom:16px}
.checks article{background:#fff;border-left:5px solid #0f766e;padding:12px 14px;border-radius:0 12px 12px 0}
.checks b{display:block;font-size:12px;color:#0f766e}.checks p{margin:4px 0 0;font-weight:650;font-size:13.5px}
.scholar{background:#fff;border:2px solid #99f6e4;border-radius:14px;padding:12px 14px}
.scholar summary{font-weight:900;cursor:pointer;color:#0f766e}
.scholar p{margin:10px 0 0;font-size:13.5px;line-height:1.55}
.list{margin-top:14px;display:grid;gap:8px}
.row{display:grid;grid-template-columns:52px 1fr 72px;gap:10px;align-items:center;background:#fff;border:1px solid #d6c4a8;border-radius:12px;padding:10px 12px;text-decoration:none;color:inherit}
.ln{width:40px;height:40px;border-radius:10px;background:#0f766e;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:12px}
.row h4{margin:0;font-size:14px}.row p{margin:2px 0 0;font-size:12.5px;color:var(--muted)}
.rm{font-size:11px;font-weight:900;color:#7c5c3a;text-align:right}
.foot{margin-top:18px;font-size:12px;color:var(--muted)}
</style>
</head>
<body>
<div class="wrap">
<nav class="nav">
<a href="t4_landing.html">💎 四寶總覽</a>
<a href="t4_t1_landing.html">T1 過橋</a>
<a class="on" href="t4_t2_landing.html">T2 禱告屋</a>
<a href="t4_t3_landing.html">T3 認信路</a>
<a href="t4_t4_landing.html">T4 穿戴架</a>
</nav>
<header class="top">
<div class="k">T2 · 版面＝建築平面圖（不是課表卡片）</div>
<h1>禱告卡住很正常——可能你一進門就急著拿清單</h1>
<p>這柱把主禱文做成<strong>一間有四區的家</strong>：先在父的廳站穩，再進三願室對齊神的心意，才進三求室交託需要，最後從頌讚門廊走回日常。</p>
<div class="lens">
<span>⏱ 今天 3 分鐘：找出你卡在哪一間</span>
<span>小白：對照「症狀」</span>
<span>進深／帶組：展開太 6 結構</span>
</div>
<div class="cta">
<a class="btn btn-main" href="interactive/t4/T4-T2-L1.html">▶ 先按門鈴：L1 稱父</a>
<a class="btn btn-ghost" href="#plan">看屋內平面</a>
</div>
</header>
<h2>流動：玄關稱父 → 三願 → 三求 → 門廊頌讚</h2>
<p class="hint">下面是<strong>平面圖</strong>：厚牆＝房間邊界。點房間進課。</p>
<div class="plan" id="plan">
<div class="title">⌂ 主禱文 · 禱告屋平面 PLAN</div>
<div class="floor">
<a class="room hall" href="interactive/t4/T4-T2-L1.html">
<span class="doorway" style="top:12px;right:12px">入口</span>
<div class="who">空間 ①</div><h3>父的廳</h3>
<p class="job">先稱「我們在天上的父」。沒有關係，祈求就只剩購物。</p>
<p class="symptom">症狀：一開口就「求你給我…」</p>
<p class="lessons">課：L1</p>
</a>
<a class="room wish" href="interactive/t4/T4-T2-L2.html">
<div class="who">空間 ②</div><h3>三願室</h3>
<p class="job">尊名為聖 → 國度降臨 → 旨意成就。先對準「你的」。</p>
<p class="symptom">症狀：禱告很忙，卻很少想到神的名與國</p>
<p class="lessons">課：L2–L4</p>
</a>
<a class="room ask" href="interactive/t4/T4-T2-L5.html">
<div class="who">空間 ③</div><h3>三求室</h3>
<p class="job">飲食、免債、脫離試探。把生活真實地帶到父面前。</p>
<p class="symptom">症狀：卡在苦毒、焦慮、或不敢求日用</p>
<p class="lessons">課：L5–L7</p>
</a>
<a class="room porch" href="interactive/t4/T4-T2-L8.html">
<span class="doorway" style="bottom:12px;right:16px">出門</span>
<div class="who">空間 ④</div><h3>頌讚門廊</h3>
<p class="job">國度、權柄、榮耀——禱告的出口，也是帶回一週生活的門。</p>
<p class="symptom">症狀：求完就走，很少停留讚美</p>
<p class="lessons">課：L8</p>
</a>
</div>
</div>
<div class="flowline">建議走動（可慢，不可亂）：
<ol>
<li>L1 在父的廳站穩（全劇地圖）</li>
<li>L2→L4 走完三願</li>
<li>L5→L7 進三求；免債／試探可多停</li>
<li>L8 從門廊出去：頌讚＋一週三個具體禱告點</li>
</ol>
</div>
<h2>過關怎麼驗</h2>
<div class="checks">
<article><b>開門</b><p>能做按胸→指天→雙手向天，自然說出「我們在天上的父」。</p></article>
<article><b>認房</b><p>能指出自己現在最常卡在哪一間（願／求／門廊）。</p></article>
<article><b>帶回</b><p>能寫下一週三個具體禱告點，並願意互禱一次。</p></article>
</div>
<details class="scholar">
<summary>學者／帶組 · 太 6 結構張力（點開）</summary>
<p>主禱文先以「我們的父」建立關係與群體性；中段「三個你的」（名／國／旨意）對齊神的心意；再轉「三個我們的」（飲食／免債／試探）承接日常；結尾頌讚把主權歸回。靈修＝依房間走動，不是一次背完整段當畢業。</p>
</details>
<h2>八課對應哪一間</h2>
<div class="list">
<a class="row" href="interactive/t4/T4-T2-L1.html"><div class="ln">L1</div><div><h4>全劇＋天上的父</h4><p>學會敲門</p></div><div class="rm">父的廳</div></a>
<a class="row" href="interactive/t4/T4-T2-L2.html"><div class="ln">L2</div><div><h4>尊名為聖</h4><p>言語與敬拜</p></div><div class="rm">三願室</div></a>
<a class="row" href="interactive/t4/T4-T2-L3.html"><div class="ln">L3</div><div><h4>國度降臨</h4><p>求神掌權</p></div><div class="rm">三願室</div></a>
<a class="row" href="interactive/t4/T4-T2-L4.html"><div class="ln">L4</div><div><h4>旨意成就</h4><p>在地如同在天</p></div><div class="rm">三願室</div></a>
<a class="row" href="interactive/t4/T4-T2-L5.html"><div class="ln">L5</div><div><h4>日用飲食</h4><p>依賴與感恩</p></div><div class="rm">三求室</div></a>
<a class="row" href="interactive/t4/T4-T2-L6.html"><div class="ln">L6</div><div><h4>免我們的債</h4><p>先被免，再免人</p></div><div class="rm">三求室</div></a>
<a class="row" href="interactive/t4/T4-T2-L7.html"><div class="ln">L7</div><div><h4>試探／兇惡</h4><p>儆醒離開陷阱</p></div><div class="rm">三求室</div></a>
<a class="row" href="interactive/t4/T4-T2-L8.html"><div class="ln">L8</div><div><h4>頌讚＋禱告生活</h4><p>國權榮＋一週表</p></div><div class="rm">門廊</div></a>
</div>
<p class="foot">舊 ch5：<a href="cn/T4/chapters/chapter5.html">chapter5.html</a> · T1 是過橋傳福音；T2 是回家禱告。</p>
</div>
</body>
</html>
'''

(OUT/"t4_t2_landing.html").write_text(T2, encoding="utf-8")
print("T2", (OUT/"t4_t2_landing.html").stat().st_size)

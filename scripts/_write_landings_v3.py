# -*- coding: utf-8 -*-
"""Hand-crafted distinct T1–T4 + hub landings (v3). Not color-swapped stubs."""
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "languages"

T1 = r"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>T1｜約 3:16 · 過橋地圖</title>
  <style>
    :root{ --ink:#0f172a; --muted:#475569; }
    *{box-sizing:border-box}
    body{margin:0;color:var(--ink);font-size:15px;line-height:1.55;font-family:"Microsoft JhengHei","Noto Sans TC",sans-serif;background:linear-gradient(180deg,#dbeafe 0%,#eff6ff 28%,#f8fafc 100%)}
    a{color:#1d4ed8}
    .wrap{max-width:820px;margin:0 auto;padding:12px 14px 48px}
    .nav{display:flex;flex-wrap:wrap;gap:10px;background:#0f172a;color:#e2e8f0;border-radius:12px;padding:10px 14px;margin-bottom:14px;font-size:13px}
    .nav a{color:#93c5fd;font-weight:700;text-decoration:none}.nav a.on{color:#fde68a}
    .hero{position:relative;overflow:hidden;border-radius:20px;color:#fff;background:radial-gradient(ellipse at 20% 20%,#1e40af,#0f172a 60%);padding:22px 18px 20px;margin-bottom:16px}
    .hero::after{content:"";position:absolute;left:8%;right:8%;bottom:18px;height:10px;background:linear-gradient(90deg,#92400e,#fbbf24,#92400e);border-radius:6px;opacity:.85}
    .hero .tag{font-size:12px;font-weight:900;color:#fde68a}
    .hero h1{margin:8px 0;font-size:clamp(24px,5vw,32px);font-weight:900;line-height:1.2;max-width:16em}
    .hero .promise{margin:0 0 14px;font-size:15px;max-width:34em;opacity:.96}
    .cta{display:flex;flex-wrap:wrap;gap:8px;position:relative;z-index:1;margin-bottom:18px}
    .btn{display:inline-flex;align-items:center;padding:12px 16px;border-radius:12px;font-weight:900;font-size:14px;text-decoration:none!important}
    .btn-main{background:#fbbf24;color:#111}.btn-ghost{background:rgba(255,255,255,.12);color:#fff;border:1px solid rgba(255,255,255,.28)}
    h2{margin:0 0 6px;font-size:19px}.lead{margin:0 0 14px;color:var(--muted);font-size:14px}
    .pass{display:grid;gap:10px;margin:0 0 18px}
    .pass article{background:#fff;border-left:5px solid #1d4ed8;border-radius:0 14px 14px 0;padding:14px 16px;box-shadow:0 4px 14px rgba(15,23,42,.06)}
    .pass b{display:block;color:#1d4ed8;font-size:12px;margin-bottom:4px}
    .pass p{margin:0;font-size:14.5px;font-weight:650;line-height:1.55}
    .flow-title{display:flex;align-items:baseline;justify-content:space-between;gap:8px;flex-wrap:wrap}
    .flow-title span{font-size:12.5px;font-weight:800;color:#1e3a8a}
    .bridge{margin:10px 0 18px;padding:16px 12px 8px;border-radius:18px;background:linear-gradient(180deg,#1e3a8a,#0f172a);color:#e2e8f0}
    .banks{display:flex;justify-content:space-between;font-size:12px;font-weight:900;color:#fde68a;margin-bottom:8px;padding:0 4px}
    .steps{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:6px}
    @media(max-width:720px){.steps{grid-template-columns:repeat(3,minmax(0,1fr))}}
    .steps a{display:block;text-decoration:none;color:#fff;background:rgba(255,255,255,.08);border:1px solid rgba(251,191,36,.45);border-radius:12px;padding:10px 6px;text-align:center;min-height:92px}
    .steps a:hover{background:rgba(251,191,36,.2)}
    .steps .n{display:block;font-size:11px;font-weight:900;color:#fbbf24}
    .steps strong{display:block;font-size:13px;margin:4px 0;line-height:1.25}
    .steps em{display:block;font-style:normal;font-size:11px;opacity:.85;line-height:1.3}
    .list{display:grid;gap:12px}
    .stop{display:grid;grid-template-columns:120px 1fr;gap:0;background:#fff;border-radius:16px;overflow:hidden;border:1px solid #dbeafe;text-decoration:none;color:inherit;box-shadow:0 3px 12px rgba(15,23,42,.05)}
    .stop:hover{border-color:#60a5fa}.stop .vis{background:#0f172a}
    .stop img{width:100%;height:100%;min-height:130px;object-fit:contain;display:block;background:#0f172a}
    .stop .txt{padding:12px 14px}.stop .k{font-size:11px;font-weight:900;color:#1d4ed8}
    .stop h3{margin:4px 0;font-size:16px}.stop .why{margin:0;font-size:13.5px;color:var(--muted);line-height:1.45}
    .stop .out{margin:8px 0 0;font-size:13px;font-weight:800;color:#0f172a}
    .foot{margin-top:18px;font-size:12px;color:var(--muted)}
    @media(max-width:520px){.stop{grid-template-columns:1fr}}
  </style>
</head>
<body>
  <div class="wrap">
    <nav class="nav">
      <a href="t4_landing.html">💎 四寶總覽</a>
      <a class="on" href="t4_t1_landing.html">T1 過橋</a>
      <a href="t4_t2_landing.html">T2 禱告屋</a>
      <a href="t4_t3_landing.html">T3 認信路</a>
      <a href="t4_t4_landing.html">T4 穿戴架</a>
    </nav>
    <header class="hero">
      <div class="tag">T1 · 約 3:16 · 隱喻：過橋</div>
      <h1>這柱不是背經文比賽——是帶人過一座橋</h1>
      <p class="promise">一邊是「找不著路的人」，一邊是「能把這好消息講清楚的人」。中間六站：先用身體走完，再用嘴巴說出。</p>
      <div class="cta">
        <a class="btn btn-main" href="interactive/t4/T4-T1-L1.html">▶ 先踏上 L1（全劇）</a>
        <a class="btn btn-ghost" href="#stops">看六站怎麼過</a>
      </div>
    </header>
    <section>
      <h2>上完這柱，你真的會什麼？</h2>
      <p class="lead">不講空口號。用可檢查的句子：</p>
      <div class="pass">
        <article><b>過關 1 · 身體</b><p>能不看講義，把「神愛→賜下獨生子→信→得永生」用手勢走完一遍，旁人看得出順序。</p></article>
        <article><b>過關 2 · 真心</b><p>能用自己的話說：罪造成真實隔閡，十架是橋，不是「做個好人就能跳過去」。</p></article>
        <article><b>過關 3 · 出口</b><p>能對一位朋友講完約 3:16 主線（L5），並指出信之後這週要活出的一小步（L6）。</p></article>
      </div>
    </section>
    <section>
      <div class="flow-title"><h2>流動路線（本柱獨有）</h2><span>迷路岸 → 橋面六站 → 能講岸</span></div>
      <p class="lead">T1 的路是<strong>過橋</strong>，不是「進房間」也不是「穿盔甲」。請照站序走；跳站會變成只會背、不會講。</p>
      <div class="bridge" aria-label="過橋流動">
        <div class="banks"><span>此岸：尋找者</span><span>彼岸：能講的人</span></div>
        <div class="steps">
          <a href="interactive/t4/T4-T1-L1.html"><span class="n">站1</span><strong>全劇</strong><em>先看見整座橋</em></a>
          <a href="interactive/t4/T4-T1-L2.html"><span class="n">站2</span><strong>轉向</strong><em>承認鴻溝</em></a>
          <a href="interactive/t4/T4-T1-L3.html"><span class="n">站3</span><strong>十架</strong><em>橋面鋪好</em></a>
          <a href="interactive/t4/T4-T1-L4.html"><span class="n">站4</span><strong>信入</strong><em>走過去</em></a>
          <a href="interactive/t4/T4-T1-L5.html"><span class="n">站5</span><strong>能講</strong><em>帶別人過</em></a>
          <a href="interactive/t4/T4-T1-L6.html"><span class="n">站6</span><strong>新生活</strong><em>過橋後怎麼走</em></a>
        </div>
      </div>
    </section>
    <section id="stops">
      <h2>六站詳情</h2>
      <p class="lead">每站只問一件事：<strong>過了這站，你多了什麼能力？</strong></p>
      <div class="list">
        <a class="stop" href="interactive/t4/T4-T1-L1.html"><div class="vis"><img src="cn/T4/image_t1/image_t1_01.png" alt="" loading="lazy"></div><div class="txt"><div class="k">L1 · A 全劇</div><h3>先建立身體記憶</h3><p class="why">還沒拆「罪／十架」前，先讓雙手記住整段順序——後面每站才有地圖可回。</p><p class="out">帶走：能示範全劇走位一次。</p></div></a>
        <a class="stop" href="interactive/t4/T4-T1-L2.html"><div class="vis"><img src="cn/T4/image_t1/image_t1_04.png" alt="" loading="lazy"></div><div class="txt"><div class="k">L2 · 轉向者</div><h3>看見鴻溝，願意轉身</h3><p class="why">不過這站，後面的「愛」會變成勵志口號。本站主視覺刻意不是 316 尋找者圖。</p><p class="out">帶走：能說出「我需要轉向」一句＋動作。</p></div></a>
        <a class="stop" href="interactive/t4/T4-T1-L3.html"><div class="vis"><img src="cn/T4/image_t1/image_t1_03.png" alt="" loading="lazy"></div><div class="txt"><div class="k">L3 · 賜予者</div><h3>十架把兩岸接起來</h3><p class="why">橋不是人的努力搭的。本站把「獨生子／十架」做成可走的節點。</p><p class="out">帶走：能用手勢完成「暗場→成橋」。</p></div></a>
        <a class="stop" href="interactive/t4/T4-T1-L4.html"><div class="vis"><img src="cn/T4/image_t1/image_t1_05.png" alt="" loading="lazy"></div><div class="txt"><div class="k">L4 · 領受者</div><h3>信，是走過去，不是旁觀</h3><p class="why">懂了橋卻不走，仍停在此岸。本站練習「信而得永生」的進入。</p><p class="out">帶走：能區分「知道」與「信入」。</p></div></a>
        <a class="stop" href="interactive/t4/T4-T1-L5.html"><div class="vis"><img src="cn/T4/image_t1/image_t1_06.png" alt="" loading="lazy"></div><div class="txt"><div class="k">L5 · 見證者 · A</div><h3>你也能帶人過橋</h3><p class="why">把前面四站收成「對人說得出口」的一套流程。</p><p class="out">帶走：能對一人完整講完主線。</p></div></a>
        <a class="stop" href="interactive/t4/T4-T1-L6.html"><div class="vis"><img src="cn/T4/image_t1/image_t1_08.png" alt="" loading="lazy"></div><div class="txt"><div class="k">L6 · 傳揚者</div><h3>過橋之後的腳步</h3><p class="why">信了不是結束。四拍門訓把「新生活」做成可跟做的節奏。</p><p class="out">帶走：本週一個可檢查的生活小步。</p></div></a>
      </div>
    </section>
    <p class="foot">舊講義：<a href="cn/T4/chapters/chapter1.html">ch1</a> · 下一柱是另一條路：<a href="t4_t2_landing.html">T2＝進禱告屋</a>，不是繼續過橋。</p>
  </div>
</body>
</html>
"""

T2 = r"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>T2｜主禱文 · 禱告屋</title>
  <style>
    :root{ --ink:#0f172a; --muted:#475569; --wood:#14532d; }
    *{box-sizing:border-box}
    body{margin:0;color:var(--ink);font-size:15px;line-height:1.55;font-family:"Microsoft JhengHei","Noto Sans TC",sans-serif;background:linear-gradient(180deg,#d1fae5,#ecfdf5 30%,#f8fafc)}
    a{color:#047857}
    .wrap{max-width:860px;margin:0 auto;padding:12px 14px 48px}
    .nav{display:flex;flex-wrap:wrap;gap:10px;background:#022c22;color:#e2e8f0;border-radius:12px;padding:10px 14px;margin-bottom:14px;font-size:13px}
    .nav a{color:#6ee7b7;font-weight:700;text-decoration:none}.nav a.on{color:#fde68a}
    .hero{border-radius:20px;padding:22px 18px;margin-bottom:16px;color:#fff;background:linear-gradient(135deg,#022c22,#047857 55%,#0f766e)}
    .hero .tag{font-size:12px;font-weight:900;color:#bbf7d0}
    .hero h1{margin:8px 0;font-size:clamp(24px,5vw,32px);font-weight:900;line-height:1.2;max-width:18em}
    .hero p{margin:0 0 14px;max-width:36em;opacity:.96}
    .cta{display:flex;flex-wrap:wrap;gap:8px}
    .btn{display:inline-flex;padding:12px 16px;border-radius:12px;font-weight:900;font-size:14px;text-decoration:none!important}
    .btn-main{background:#fbbf24;color:#111}.btn-ghost{background:rgba(255,255,255,.12);color:#fff;border:1px solid rgba(255,255,255,.28)}
    h2{margin:0 0 6px;font-size:19px}.lead{margin:0 0 12px;color:var(--muted);font-size:14px}
    .pass{display:grid;gap:10px;margin-bottom:18px}
    .pass article{background:#fff;border-radius:14px;padding:14px 16px;border:1px solid #a7f3d0;box-shadow:0 3px 12px rgba(6,95,70,.06)}
    .pass b{display:block;color:#047857;font-size:12px;margin-bottom:4px}
    .pass p{margin:0;font-weight:650;font-size:14.5px}
    .house{margin:12px 0 20px;padding:14px;border-radius:18px;background:#fff;border:2px solid #059669;box-shadow:0 8px 24px rgba(4,120,87,.12)}
    .roof{text-align:center;font-weight:900;font-size:14px;color:#065f46;margin-bottom:10px}
    .rooms{display:grid;grid-template-columns:1fr 1fr;gap:10px}
    @media(max-width:560px){.rooms{grid-template-columns:1fr}}
    .room{display:block;text-decoration:none;color:inherit;border-radius:14px;padding:14px 12px;min-height:110px;border:2px dashed #6ee7b7;background:linear-gradient(160deg,#ecfdf5,#fff)}
    .room:hover{border-style:solid;border-color:#059669}
    .room .door{font-size:11px;font-weight:900;color:#047857}
    .room strong{display:block;font-size:16px;margin:6px 0 4px}
    .room span{display:block;font-size:12.5px;color:var(--muted);line-height:1.4}
    .room.r1{background:linear-gradient(160deg,#d1fae5,#fff)}
    .room.r2{background:linear-gradient(160deg,#fef3c7,#fff);border-color:#fcd34d}
    .room.r3{background:linear-gradient(160deg,#e0e7ff,#fff);border-color:#a5b4fc}
    .room.r4{background:linear-gradient(160deg,#ffe4e6,#fff);border-color:#fda4af}
    .seq{margin:0 0 16px;padding:12px 14px;background:#022c22;color:#ecfdf5;border-radius:12px;font-size:13.5px;font-weight:700;line-height:1.5}
    .seq ol{margin:8px 0 0;padding-left:18px}.seq li{margin:4px 0}
    .lessons{display:grid;gap:10px}
    .row{display:grid;grid-template-columns:auto 1fr auto;gap:12px;align-items:center;background:#fff;border-radius:14px;padding:12px 14px;border:1px solid #d1fae5;text-decoration:none;color:inherit}
    .row:hover{border-color:#059669}
    .row .ln{width:46px;height:46px;border-radius:12px;background:#047857;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:900}
    .row h3{margin:0;font-size:15px}.row p{margin:4px 0 0;font-size:13px;color:var(--muted)}
    .row .roomtag{font-size:11px;font-weight:900;color:#065f46;white-space:nowrap}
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
    <header class="hero">
      <div class="tag">T2 · 主禱文 · 隱喻：一間有四房間的禱告屋</div>
      <h1>先敲門稱「父」，再一間一間走進去</h1>
      <p>主禱文不是一次背完整段就畢業。這柱把禱告做成<strong>可走進的四個房間</strong>：父的廳、三願的廳、三求的廳、頌讚的門廊——最後把禱告帶回日常。</p>
      <div class="cta">
        <a class="btn btn-main" href="interactive/t4/T4-T2-L1.html">▶ 先按門鈴：L1 稱父</a>
        <a class="btn btn-ghost" href="#house">看四個房間</a>
      </div>
    </header>
    <section>
      <h2>上完這柱，你真的會什麼？</h2>
      <p class="lead">檢查方式很具體——不是「更會禱告」這種虛的：</p>
      <div class="pass">
        <article><b>過關 1 · 開門</b><p>能做「按胸→指天→雙手向天」，並自然說出「我們在天上的父」——先有關係，再提要求。</p></article>
        <article><b>過關 2 · 逛屋</b><p>能指出自己現在卡在哪一間：尊名？國度？旨意？飲食？免債？試探？還是還沒學會頌讚？</p></article>
        <article><b>過關 3 · 帶回</b><p>L8 之後，能寫下一週「三個具體禱告點」（不是空泛「求祝福」），並願意跟人互禱一次。</p></article>
      </div>
    </section>
    <section id="house">
      <h2>流動路線（本柱獨有）</h2>
      <p class="lead">T2 的路是<strong>進屋子</strong>。不是 T1 的過橋，也不是 T4 的穿盔甲。</p>
      <div class="house">
        <div class="roof">⌂ 主禱文禱告屋 · 點房間進入</div>
        <div class="rooms">
          <a class="room r1" href="interactive/t4/T4-T2-L1.html"><span class="door">房間 ① · L1</span><strong>父的廳</strong><span>先稱「我們在天上的父」。沒稱父，後面的求都像購物清單。</span></a>
          <a class="room r2" href="interactive/t4/T4-T2-L2.html"><span class="door">房間 ② · L2–L4</span><strong>三願的廳</strong><span>尊名為聖 → 國度降臨 → 旨意成就。先對準神的事，再談我的需要。</span></a>
          <a class="room r3" href="interactive/t4/T4-T2-L5.html"><span class="door">房間 ③ · L5–L7</span><strong>三求的廳</strong><span>飲食、免債、脫離試探。把生活真實地帶到父面前。</span></a>
          <a class="room r4" href="interactive/t4/T4-T2-L8.html"><span class="door">房間 ④ · L8</span><strong>頌讚門廊</strong><span>國度、權柄、榮耀——禱告的出口，也是帶回日常的門。</span></a>
        </div>
      </div>
      <div class="seq">建議走動順序（可慢，不可亂）：
        <ol>
          <li>L1 在父的廳站穩（全劇地圖）</li>
          <li>L2→L4 走完三願，學會先求神的名／國／旨意</li>
          <li>L5→L7 才進三求；卡住免債或試探就多停一課</li>
          <li>L8 從門廊出去：頌讚＋一週禱告表</li>
        </ol>
      </div>
    </section>
    <section>
      <h2>八課＝你在哪一間？</h2>
      <p class="lead">每課告訴你：這週要練習哪一種禱告動作。</p>
      <div class="lessons">
        <a class="row" href="interactive/t4/T4-T2-L1.html"><div class="ln">L1</div><div><h3>全劇＋天上的父</h3><p>學會敲門：我們／在天上／父。</p></div><div class="roomtag">父的廳</div></a>
        <a class="row" href="interactive/t4/T4-T2-L2.html"><div class="ln">L2</div><div><h3>尊名為聖</h3><p>言語與敬拜：把「神的名」當一回事。</p></div><div class="roomtag">三願</div></a>
        <a class="row" href="interactive/t4/T4-T2-L3.html"><div class="ln">L3</div><div><h3>國度降臨</h3><p>求神掌權，多過求自己舒服。</p></div><div class="roomtag">三願</div></a>
        <a class="row" href="interactive/t4/T4-T2-L4.html"><div class="ln">L4</div><div><h3>旨意成就</h3><p>練習順服：在地如同在天。</p></div><div class="roomtag">三願</div></a>
        <a class="row" href="interactive/t4/T4-T2-L5.html"><div class="ln">L5</div><div><h3>日用飲食</h3><p>依賴與感恩：今天的供應。</p></div><div class="roomtag">三求</div></a>
        <a class="row" href="interactive/t4/T4-T2-L6.html"><div class="ln">L6</div><div><h3>免我們的債</h3><p>饒恕：先被免，再免人。</p></div><div class="roomtag">三求</div></a>
        <a class="row" href="interactive/t4/T4-T2-L7.html"><div class="ln">L7</div><div><h3>試探／兇惡</h3><p>儆醒：離開陷阱，不是硬碰。</p></div><div class="roomtag">三求</div></a>
        <a class="row" href="interactive/t4/T4-T2-L8.html"><div class="ln">L8</div><div><h3>頌讚＋禱告生活</h3><p>國權榮收束，訂一週禱告小步。</p></div><div class="roomtag">門廊</div></a>
      </div>
    </section>
    <p class="foot">舊講義：<a href="cn/T4/chapters/chapter5.html">ch5</a> · 上一柱是過橋（傳福音），這一柱是進屋子（怎麼禱告）。</p>
  </div>
</body>
</html>
"""

T3 = r"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>T3｜使徒信經 · 認信路</title>
  <style>
    :root{ --ink:#0f172a; --muted:#475569; }
    *{box-sizing:border-box}
    body{margin:0;color:var(--ink);font-size:15px;line-height:1.55;font-family:"Microsoft JhengHei","Noto Sans TC",sans-serif;background:linear-gradient(180deg,#ffedd5,#fff7ed 25%,#f8fafc)}
    a{color:#b45309}
    .wrap{max-width:820px;margin:0 auto;padding:12px 14px 48px}
    .nav{display:flex;flex-wrap:wrap;gap:10px;background:#431407;color:#e2e8f0;border-radius:12px;padding:10px 14px;margin-bottom:14px;font-size:13px}
    .nav a{color:#fdba74;font-weight:700;text-decoration:none}.nav a.on{color:#fde68a}
    .hero{border-radius:20px;padding:22px 18px;margin-bottom:16px;color:#fff;background:linear-gradient(145deg,#431407,#9a3412 50%,#c2410c)}
    .hero .tag{font-size:12px;font-weight:900;color:#fed7aa}
    .hero h1{margin:8px 0;font-size:clamp(24px,5vw,32px);font-weight:900;line-height:1.2;max-width:17em}
    .hero p{margin:0 0 14px;max-width:36em}
    .cta{display:flex;flex-wrap:wrap;gap:8px}
    .btn{display:inline-flex;padding:12px 16px;border-radius:12px;font-weight:900;font-size:14px;text-decoration:none!important}
    .btn-main{background:#fde68a;color:#431407}.btn-ghost{background:rgba(255,255,255,.12);color:#fff;border:1px solid rgba(255,255,255,.28)}
    h2{margin:0 0 6px;font-size:19px}.lead{margin:0 0 12px;color:var(--muted);font-size:14px}
    .pass{display:grid;gap:10px;margin-bottom:18px}
    .pass article{background:#fff;border-radius:14px;padding:14px 16px;border:1px solid #fdba74}
    .pass b{display:block;color:#c2410c;font-size:12px;margin-bottom:4px}
    .pass p{margin:0;font-weight:650;font-size:14.5px}
    .path{position:relative;margin:14px 0 20px;padding:8px 0 8px 28px}
    .path::before{content:"";position:absolute;left:10px;top:8px;bottom:8px;width:4px;background:linear-gradient(#c2410c,#f59e0b,#b45309);border-radius:4px}
    .node{position:relative;display:grid;grid-template-columns:1fr;gap:4px;margin:0 0 12px;background:#fff;border-radius:14px;padding:12px 14px 12px 16px;border:1px solid #fed7aa;text-decoration:none;color:inherit}
    .node::before{content:"";position:absolute;left:-24px;top:18px;width:14px;height:14px;border-radius:50%;background:#c2410c;border:3px solid #fff;box-shadow:0 0 0 2px #c2410c}
    .node .i{font-size:11px;font-weight:900;color:#c2410c;letter-spacing:.06em}
    .node strong{font-size:16px}.node p{margin:0;font-size:13.5px;color:var(--muted)}
    .node .bring{margin-top:6px;font-size:13px;font-weight:800;color:#0f172a}
    .chant{margin:0 0 16px;padding:14px;border-radius:14px;background:#431407;color:#ffedd5;font-size:14px;font-weight:700;line-height:1.6}
    .foot{margin-top:18px;font-size:12px;color:var(--muted)}
  </style>
</head>
<body>
  <div class="wrap">
    <nav class="nav">
      <a href="t4_landing.html">💎 四寶總覽</a>
      <a href="t4_t1_landing.html">T1 過橋</a>
      <a href="t4_t2_landing.html">T2 禱告屋</a>
      <a class="on" href="t4_t3_landing.html">T3 認信路</a>
      <a href="t4_t4_landing.html">T4 穿戴架</a>
    </nav>
    <header class="hero">
      <div class="tag">T3 · 使徒信經 · 隱喻：一條認信路</div>
      <h1>每走一步，就再說一次「我信」</h1>
      <p>信經不是用來考倒人的條文，也不是取代聖經的第二本經。它是<strong>一條可以走的認信路</strong>：從父、到子、到靈與教會、到赦罪與永生——身體記得，口才跟得上。</p>
      <div class="cta">
        <a class="btn btn-main" href="interactive/t4/T4-T3-L1.html">▶ 先看全路地圖 L1</a>
        <a class="btn btn-ghost" href="#path">沿路八站</a>
      </div>
    </header>
    <section>
      <h2>上完這柱，你真的會什麼？</h2>
      <p class="lead">小白可以這樣自測；老師可以這樣驗收：</p>
      <div class="pass">
        <article><b>過關 1 · 地圖</b><p>能用自己的話指出信經四大段：父／子／靈與教會／盼望——不是背給人聽，是講得出「這段在說什麼」。</p></article>
        <article><b>過關 2 · 認信</b><p>能在聚會中跟著說「我信…」而不慌；知道這是崇拜中的認信，不是小考。</p></article>
        <article><b>過關 3 · 界線</b><p>知道哪些細題（三一爭議、末世恐嚇）要進進深／牧者，不在主日學用恐懼催逼小孩。</p></article>
      </div>
    </section>
    <div class="chant">路上的口令只有兩個字：<strong>「我信」</strong>。<br>
      每到一站先舉手說「我信」，再做該站動作。整條路走完，才回頭談「為什麼這樣信」。</div>
    <section id="path">
      <h2>流動路線（本柱獨有）</h2>
      <p class="lead">T3 是<strong>朝聖小路</strong>：站與站有先後。父站穩了，才走子；子的十架與復活走完，才談聖靈與教會。</p>
      <div class="path">
        <a class="node" href="interactive/t4/T4-T3-L1.html"><div class="i">站 0 · L1 地圖</div><strong>舉起「我信」，先看見全路</strong><p>還沒拆句前，先知道這條路通往哪裡：永生的盼望。</p><div class="bring">帶走：能畫出／指出信經四段。</div></a>
        <a class="node" href="interactive/t4/T4-T3-L2.html"><div class="i">站 1 · L2 父</div><strong>我信創造天地的父</strong><p>先認創造主與護理，再談救贖。兒童：天父造世界，也顧念我。</p><div class="bring">帶走：托天地＋按胸護理。</div></a>
        <a class="node" href="interactive/t4/T4-T3-L3.html"><div class="i">站 2 · L3 子（前）</div><strong>降生到十架</strong><p>道成肉身不是故事點綴；這站走到「為我死」。</p><div class="bring">帶走：降生→十架時間線手勢。</div></a>
        <a class="node" href="interactive/t4/T4-T3-L4.html"><div class="i">站 3 · L4 子（後）</div><strong>復活 · 升天 · 再來</strong><p>活的主。兒童焦點是「耶穌活了」，不是恐嚇式審判。</p><div class="bring">帶走：三段盼望動作。</div></a>
        <a class="node" href="interactive/t4/T4-T3-L5.html"><div class="i">站 4 · L5 靈</div><strong>我信聖靈</strong><p>同在與幫助——不是抽象理論課。</p><div class="bring">帶走：同在手勢＋一句求助禱告。</div></a>
        <a class="node" href="interactive/t4/T4-T3-L6.html"><div class="i">站 5 · L6 教會</div><strong>聖而公之教會</strong><p>信仰是「我們」：屋頂之下的家。</p><div class="bring">帶走：屋頂之家手勢＋「我屬於」一句。</div></a>
        <a class="node" href="interactive/t4/T4-T3-L7.html"><div class="i">站 6 · L7 相通＋赦罪</div><strong>一起信，也被原諒</strong><p>握手相通；甩開罪債。牧養敏感個案不公開點名。</p><div class="bring">帶走：相通＋赦免兩個動作。</div></a>
        <a class="node" href="interactive/t4/T4-T3-L8.html"><div class="i">站 7 · L8 盼望</div><strong>身體復活＋永生</strong><p>路的盡頭是盼望，不是焦慮。倒下再起，望天。</p><div class="bring">帶走：復活＋望天；回望全路再說一次「我信」。</div></a>
      </div>
    </section>
    <p class="foot">舊講義：<a href="cn/T4/chapters/chapter9.html">ch9</a> · 這柱教「我們信什麼」；要學「怎麼禱告」請回 <a href="t4_t2_landing.html">T2 禱告屋</a>。</p>
  </div>
</body>
</html>
"""

T4 = r"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>T4｜屬靈軍裝 · 穿戴架</title>
  <style>
    :root{ --ink:#0f172a; --muted:#475569; }
    *{box-sizing:border-box}
    body{margin:0;color:var(--ink);font-size:15px;line-height:1.55;font-family:"Microsoft JhengHei","Noto Sans TC",sans-serif;background:linear-gradient(180deg,#ede9fe,#f5f3ff 20%,#fff7ed 70%,#f8fafc)}
    a{color:#6d28d9}
    .wrap{max-width:860px;margin:0 auto;padding:12px 14px 48px}
    .nav{display:flex;flex-wrap:wrap;gap:10px;background:#1e1b4b;color:#e2e8f0;border-radius:12px;padding:10px 14px;margin-bottom:14px;font-size:13px}
    .nav a{color:#c4b5fd;font-weight:700;text-decoration:none}.nav a.on{color:#fde68a}
    .hero{border-radius:20px;padding:22px 18px;margin-bottom:16px;color:#fff;background:linear-gradient(135deg,#1e1b4b,#5b21b6 45%,#9a3412)}
    .hero .tag{font-size:12px;font-weight:900;color:#ddd6fe}
    .hero h1{margin:8px 0;font-size:clamp(24px,5vw,32px);font-weight:900;line-height:1.2;max-width:18em}
    .hero p{margin:0 0 14px;max-width:38em}
    .cta{display:flex;flex-wrap:wrap;gap:8px}
    .btn{display:inline-flex;padding:12px 16px;border-radius:12px;font-weight:900;font-size:14px;text-decoration:none!important}
    .btn-main{background:#fbbf24;color:#111}.btn-ghost{background:rgba(255,255,255,.12);color:#fff;border:1px solid rgba(255,255,255,.28)}
    h2{margin:0 0 6px;font-size:19px}.lead{margin:0 0 12px;color:var(--muted);font-size:14px}
    .warn{margin:0 0 16px;padding:12px 14px;border-radius:12px;background:#fff7ed;border:1px solid #fdba74;font-size:13.5px;font-weight:700;color:#9a3412}
    .pass{display:grid;gap:10px;margin-bottom:18px}
    .pass article{background:#fff;border-radius:14px;padding:14px 16px;border:1px solid #c4b5fd}
    .pass b{display:block;color:#6d28d9;font-size:12px;margin-bottom:4px}
    .pass p{margin:0;font-weight:650;font-size:14.5px}
    .rack{display:grid;grid-template-columns:1.1fr 1fr;gap:14px;margin:12px 0 20px}
    @media(max-width:700px){.rack{grid-template-columns:1fr}}
    .figure{
      background:#0f172a;color:#e2e8f0;border-radius:18px;padding:16px;min-height:280px;
      display:flex;flex-direction:column;justify-content:space-between;
    }
    .figure h3{margin:0 0 8px;font-size:15px;color:#fde68a}
    .slots{display:grid;gap:8px}
    .slot{display:flex;gap:10px;align-items:center;padding:8px 10px;border-radius:10px;background:rgba(255,255,255,.06);border:1px solid rgba(196,181,253,.35);text-decoration:none;color:#e2e8f0;font-size:13px;font-weight:700}
    .slot:hover{background:rgba(251,191,36,.15)}
    .slot i{font-style:normal;width:22px;height:22px;border-radius:6px;background:#7c3aed;display:inline-flex;align-items:center;justify-content:center;font-size:11px}
    .order{background:#fff;border-radius:18px;padding:16px;border:1px solid #ddd6fe}
    .order ol{margin:8px 0 0;padding-left:18px;font-size:14px;font-weight:650}
    .order li{margin:8px 0}
    .pieces{display:grid;gap:10px}
    .piece{display:grid;grid-template-columns:72px 1fr;gap:12px;align-items:center;background:#fff;border-radius:14px;padding:10px;border:1px solid #e9d5ff;text-decoration:none;color:inherit}
    .piece:hover{border-color:#7c3aed}
    .piece img{width:72px;height:72px;object-fit:contain;background:#0f172a;border-radius:10px}
    .piece h3{margin:0;font-size:15px}.piece p{margin:4px 0 0;font-size:13px;color:var(--muted)}
    .piece .out{margin-top:6px;font-size:12.5px;font-weight:800}
    .foot{margin-top:18px;font-size:12px;color:var(--muted)}
  </style>
</head>
<body>
  <div class="wrap">
    <nav class="nav">
      <a href="t4_landing.html">💎 四寶總覽</a>
      <a href="t4_t1_landing.html">T1 過橋</a>
      <a href="t4_t2_landing.html">T2 禱告屋</a>
      <a href="t4_t3_landing.html">T3 認信路</a>
      <a class="on" href="t4_t4_landing.html">T4 穿戴架</a>
    </nav>
    <header class="hero">
      <div class="tag">T4 · 屬靈軍裝 · 隱喻：穿戴架（先站穩，再一件件穿）</div>
      <h1>爭戰真實，但今天先學會「穿上」——不是獵巫</h1>
      <p>這一柱像更衣室前的<strong>盔甲架</strong>：雙腳先站穩，再依順序穿帶子、護心、鞋、盾、盔、劍，最後用禱告把全副收進日常。焦點是靠主站穩，不是恐嚇小孩、也不是把情緒問題一律當鬼附。</p>
      <div class="cta">
        <a class="btn btn-main" href="interactive/t4/T4-T4-L1.html">▶ 先站穩：L1 總覽</a>
        <a class="btn btn-ghost" href="#rack">看穿戴順序</a>
      </div>
    </header>
    <p class="warn">牧者護欄（寫在門口）：精神疾病與創傷請轉介；兒童班用「站穩、穿好、跟耶穌」語言，不用驚嚇取得順服。</p>
    <section>
      <h2>上完這柱，你真的會什麼？</h2>
      <div class="pass">
        <article><b>過關 1 · 順序</b><p>能按弗 6 順序點名六件，並說出「先靠主站穩，再穿戴」——不是先表演動作。</p></article>
        <article><b>過關 2 · 一件一用</b><p>六件各能對應一個生活檢核（例如帶子＝說實話；鞋＝本週一步和好／分享）。</p></article>
        <article><b>過關 3 · 日常 SOP</b><p>L8 之後，能寫下「早晨／遇壓力時」的簡短穿戴＋禱告流程，並實際用一週。</p></article>
      </div>
    </section>
    <section id="rack">
      <h2>流動路線（本柱獨有）</h2>
      <p class="lead">T4 是<strong>穿衣順序</strong>。不是過橋，不是進屋子，不是朝聖小路。</p>
      <div class="rack">
        <div class="figure">
          <h3>穿戴架 · 點名上身</h3>
          <div class="slots">
            <a class="slot" href="interactive/t4/T4-T4-L1.html"><i>0</i> 雙腳站穩（開場）</a>
            <a class="slot" href="interactive/t4/T4-T4-L2.html"><i>1</i> 真理帶子 · 束腰</a>
            <a class="slot" href="interactive/t4/T4-T4-L3.html"><i>2</i> 公義護心鏡</a>
            <a class="slot" href="interactive/t4/T4-T4-L4.html"><i>3</i> 平安福音鞋</a>
            <a class="slot" href="interactive/t4/T4-T4-L5.html"><i>4</i> 信心盾牌</a>
            <a class="slot" href="interactive/t4/T4-T4-L6.html"><i>5</i> 救恩頭盔</a>
            <a class="slot" href="interactive/t4/T4-T4-L7.html"><i>6</i> 聖靈寶劍</a>
            <a class="slot" href="interactive/t4/T4-T4-L8.html"><i>★</i> 全副串穿＋禱告</a>
          </div>
        </div>
        <div class="order">
          <strong>建議怎麼教（老師）</strong>
          <ol>
            <li>L1 只做「站穩＋六件點名」，不要一次講完神學。</li>
            <li>L2–L7 一件一週；每件都要有「本週一個生活檢核」。</li>
            <li>有人卡住「怕鬼／自責」→ 先牧養與轉介，不要加碼恐嚇。</li>
            <li>L8 把六件收成日常 SOP；能慢、能短，但不能沒有。</li>
          </ol>
        </div>
      </div>
    </section>
    <section>
      <h2>六件＋兩堂全劇</h2>
      <div class="pieces">
        <a class="piece" href="interactive/t4/T4-T4-L1.html"><img src="images/t4/t4/lesson/1f3afc77-ef50-4168-b28a-75c6016a613a.jpg" alt=""><div><h3>L1 爭戰觀與穿戴總覽</h3><p>先站穩，再點名。全劇地圖。</p><div class="out">帶走：站穩姿＋六件順序。</div></div></a>
        <a class="piece" href="interactive/t4/T4-T4-L2.html"><img src="images/t4/t4/lesson/cdff2b8b-486d-4eae-80ab-090eb7661007.jpg" alt=""><div><h3>L2 真理帶子</h3><p>說實話、站在真實裡。</p><div class="out">帶走：本週一個「不說謊／不自欺」檢核。</div></div></a>
        <a class="piece" href="interactive/t4/T4-T4-L3.html"><img src="images/t4/t4/lesson/27299743-2126-48d5-a5f2-3d1607c8db9a.jpg" alt=""><div><h3>L3 公義護心鏡</h3><p>先披上基督的義，再談正直生活。</p><div class="out">帶走：護心動作＋一句稱義確認。</div></div></a>
        <a class="piece" href="interactive/t4/T4-T4-L4.html"><img src="images/t4/t4/lesson/33ab4861-d0a3-4805-96fb-149fb5f85ecc.jpg" alt=""><div><h3>L4 平安福音鞋</h3><p>預備走路：和平，不是好勝。</p><div class="out">帶走：本週「一人／一句／一個和好」。</div></div></a>
        <a class="piece" href="interactive/t4/T4-T4-L5.html"><img src="images/t4/t4/lesson/79a0e0a6-b2a5-4cab-91d0-db5ac7b887f7.jpg" alt=""><div><h3>L5 信心盾牌</h3><p>滅火箭：憑信心不憑眼見。</p><div class="out">帶走：一句應許＋舉盾動作。</div></div></a>
        <a class="piece" href="interactive/t4/T4-T4-L6.html"><img src="images/t4/t4/lesson/5dc3f88c-282a-43ec-a4d0-db4d76c133d2.jpg" alt=""><div><h3>L6 救恩頭盔</h3><p>心思記得：我是神的兒女。</p><div class="out">帶走：身份宣告一句。</div></div></a>
        <a class="piece" href="interactive/t4/T4-T4-L7.html"><img src="images/t4/t4/lesson/abe988bb-6b60-4119-844e-255dc8feb201.jpg" alt=""><div><h3>L7 聖靈寶劍</h3><p>神的道：會用一句就夠。</p><div class="out">帶走：本週一句經文可用。</div></div></a>
        <a class="piece" href="interactive/t4/T4-T4-L8.html"><img src="images/t4/t4/lesson/fc8fc9eb-6119-4096-9db3-f41407d3e52a.jpg" alt=""><div><h3>L8 穿戴操練全劇</h3><p>六件串穿＋禱告，收成日常。</p><div class="out">帶走：一週 SOP 表。</div></div></a>
      </div>
    </section>
    <p class="foot">舊講義：<a href="cn/T4/chapters/chapter13.html">ch13</a> · 若你還不會講福音，建議先走 <a href="t4_t1_landing.html">T1 過橋</a>；若卡在禱告，走 <a href="t4_t2_landing.html">T2 禱告屋</a>。</p>
  </div>
</body>
</html>
"""

HUB = r"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>信仰四寶 · 總覽｜選你的路</title>
  <style>
    :root{ --ink:#0f172a; --muted:#475569; }
    *{box-sizing:border-box}
    body{margin:0;color:var(--ink);font-size:15px;line-height:1.55;font-family:"Microsoft JhengHei","Noto Sans TC",sans-serif;background:#0b1220;color:#e2e8f0}
    a{color:#93c5fd}
    .wrap{max-width:920px;margin:0 auto;padding:14px 14px 56px}
    .top{font-size:13px;margin-bottom:12px}
    .top a{color:#93c5fd;margin-right:12px;font-weight:700;text-decoration:none}
    .hero{padding:28px 18px 24px;border-radius:22px;margin-bottom:18px;background:
      radial-gradient(ellipse at 10% 0%,rgba(251,191,36,.25),transparent 50%),
      radial-gradient(ellipse at 90% 20%,rgba(59,130,246,.2),transparent 45%),
      linear-gradient(160deg,#0f172a,#1e293b)}
    .hero .eyebrow{font-size:12px;font-weight:900;color:#fde68a;letter-spacing:.04em}
    .hero h1{margin:10px 0 8px;font-size:clamp(26px,5.5vw,36px);font-weight:900;line-height:1.15;color:#fff}
    .hero p{margin:0 0 16px;max-width:38em;color:#cbd5e1;font-size:15.5px}
    .ask{display:grid;gap:10px;margin:18px 0}
    .ask h2{margin:0;font-size:18px;color:#f8fafc}
    .ask p{margin:0;color:#94a3b8;font-size:13.5px}
    .doors{display:grid;grid-template-columns:1fr 1fr;gap:12px}
    @media(max-width:700px){.doors{grid-template-columns:1fr}}
    .door{display:block;text-decoration:none;color:#fff;border-radius:18px;padding:16px;min-height:168px;position:relative;overflow:hidden;border:1px solid rgba(255,255,255,.12)}
    .door:hover{transform:translateY(-2px);box-shadow:0 12px 28px rgba(0,0,0,.35)}
    .door.t1{background:linear-gradient(145deg,#1e3a8a,#0f172a)}
    .door.t2{background:linear-gradient(145deg,#047857,#022c22)}
    .door.t3{background:linear-gradient(145deg,#c2410c,#431407)}
    .door.t4{background:linear-gradient(145deg,#6d28d9,#1e1b4b 60%,#9a3412)}
    .door .meta{font-size:11px;font-weight:900;opacity:.9;letter-spacing:.04em}
    .door h3{margin:8px 0 6px;font-size:20px}
    .door .metaphor{margin:0 0 8px;font-size:13px;font-weight:800;color:#fde68a}
    .door .need{margin:0;font-size:13.5px;color:#e2e8f0;line-height:1.45;opacity:.95}
    .door .go{margin-top:12px;font-size:13px;font-weight:900;color:#fbbf24}
    .how{margin:22px 0;padding:16px;border-radius:16px;background:rgba(255,255,255,.04);border:1px solid rgba(148,163,184,.25)}
    .how h2{margin:0 0 8px;font-size:17px;color:#f8fafc}
    .how ol{margin:8px 0 0;padding-left:18px;color:#cbd5e1}
    .how li{margin:6px 0}
    .relate{margin:18px 0;padding:16px;border-radius:16px;background:#111827;border:1px solid #334155}
    .relate h2{margin:0 0 8px;font-size:17px}
    .relate table{width:100%;border-collapse:collapse;font-size:13px}
    .relate th,.relate td{border-bottom:1px solid #334155;padding:8px 6px;text-align:left;vertical-align:top}
    .relate th{color:#fbbf24;font-weight:900}
    .relate td{color:#cbd5e1}
    .quick{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
    .quick a{display:inline-flex;padding:10px 14px;border-radius:10px;background:#fbbf24;color:#111;font-weight:900;text-decoration:none;font-size:13px}
    .quick a.sec{background:transparent;color:#93c5fd;border:1px solid #475569}
    .foot{margin-top:20px;font-size:12px;color:#64748b}
  </style>
</head>
<body>
  <div class="wrap">
    <nav class="top">
      <a href="landP_cn.html">🏠 聖經百步</a>
      <a href="ot_landing.html">舊約</a>
      <a href="nt_landing.html">新約</a>
      <a href="t4_landing.html">信仰四寶</a>
    </nav>
    <header class="hero">
      <div class="eyebrow">信仰四寶 · 總門</div>
      <h1>四條不同的路——先選你今天最需要的那一扇門</h1>
      <p>四寶不是四本講義排排坐，也不是同一套版面換顏色。它們是<strong>四種生活能力</strong>：會講福音、會禱告、站得住認信、穿得上爭戰裝備。柱與柱可任選；柱內請照那柱自己的流動走。</p>
      <div class="quick">
        <a href="#doors">選我的門</a>
        <a class="sec" href="interactive/t4/T4-T1-L1.html">不選了，先從約 3:16 第一課</a>
        <a class="sec" href="interactive/radiant/t4_index.html">我要工具箱 C</a>
      </div>
    </header>

    <section class="ask" id="doors">
      <h2>你現在比較像哪一種需要？</h2>
      <p>點門進去。每扇門的<strong>隱喻與流動都不一樣</strong>——進門後請跟那柱的地圖走，不要用別柱的習慣硬套。</p>
      <div class="doors">
        <a class="door t1" href="t4_t1_landing.html">
          <div class="meta">T1 · 6 課</div>
          <h3>約 3:16</h3>
          <p class="metaphor">隱喻：過橋</p>
          <p class="need">「我想把福音講清楚——或帶一個還在找路的人。」迷路岸 → 六站橋面 → 能講岸。</p>
          <div class="go">進 T1 過橋地圖 →</div>
        </a>
        <a class="door t2" href="t4_t2_landing.html">
          <div class="meta">T2 · 8 課</div>
          <h3>主禱文</h3>
          <p class="metaphor">隱喻：禱告屋</p>
          <p class="need">「我禱告常卡住，或只會購物式祈求。」先稱父，再進三願／三求房間，最後從頌讚門廊出去。</p>
          <div class="go">進 T2 禱告屋 →</div>
        </a>
        <a class="door t3" href="t4_t3_landing.html">
          <div class="meta">T3 · 8 課</div>
          <h3>使徒信經</h3>
          <p class="metaphor">隱喻：認信路</p>
          <p class="need">「我想搞清楚我們到底信什麼——不是考試，是能在崇拜中認信。」每站再說一次「我信」。</p>
          <div class="go">進 T3 認信路 →</div>
        </a>
        <a class="door t4" href="t4_t4_landing.html">
          <div class="meta">T4 · 8 課</div>
          <h3>屬靈軍裝</h3>
          <p class="metaphor">隱喻：穿戴架</p>
          <p class="need">「我生活壓力大、易受攪擾——想學靠主站穩，一件件穿上。」先站穩，再穿六件，收成日常 SOP。</p>
          <div class="go">進 T4 穿戴架 →</div>
        </a>
      </div>
    </section>

    <section class="how">
      <h2>第一次來，怎麼走才不暈？</h2>
      <ol>
        <li>用上面四扇門，選<strong>今天最痛／最需要</strong>的那一柱（不必四柱同時開）。</li>
        <li>進柱 Landing 後，先看該柱的<strong>流動圖</strong>（橋／屋／路／架），再點第一課。</li>
        <li>課內固定習慣：左邊看懂主題圖，右邊按「▶ 演示」跟做；頂層可切兒童／進深／教師。</li>
        <li>需要補充材料、AI 草稿、放射主題 → 再進 <a href="interactive/radiant/t4_index.html">C 工具箱</a>，不要把 C 當主線。</li>
      </ol>
    </section>

    <section class="relate">
      <h2>四柱怎麼互相幫忙？（不是重複）</h2>
      <table>
        <thead><tr><th>若你…</th><th>先走</th><th>為什麼</th></tr></thead>
        <tbody>
          <tr><td>還不會把福音講完整</td><td>T1 過橋</td><td>先有「能講的骨架」，禱告與認信才有內容可說</td></tr>
          <tr><td>會講但不會禱告／只會求</td><td>T2 禱告屋</td><td>先對準父與三願，再談自己的需要</td></tr>
          <tr><td>常被問「你們到底信什麼」</td><td>T3 認信路</td><td>有一條可走的認信地圖，崇拜與教導才齊</td></tr>
          <tr><td>信了卻常被嚇／被攪／站不穩</td><td>T4 穿戴架</td><td>用可檢查的穿戴與禱告，焦點靠主不是獵巫</td></tr>
        </tbody>
      </table>
    </section>

    <p class="foot">課綱總表（工程索引）：<a href="interactive/t4/curriculum_table.html">curriculum_table.html</a> ·
      舊教材 chapter 仍在各柱 Landing 底欄雙軌保留。</p>
  </div>
</body>
</html>
"""

FILES = {
    "t4_t1_landing.html": T1,
    "t4_t2_landing.html": T2,
    "t4_t3_landing.html": T3,
    "t4_t4_landing.html": T4,
    "t4_landing.html": HUB,
}


def main() -> None:
    for name, html in FILES.items():
        path = OUT / name
        path.write_text(html, encoding="utf-8")
        checks = {
            "t4_t1_landing.html": ["過橋", "過關 1", "迷路岸"],
            "t4_t2_landing.html": ["禱告屋", "房間", "三願"],
            "t4_t3_landing.html": ["認信路", "我信", "朝聖"],
            "t4_t4_landing.html": ["穿戴架", "獵巫", "站穩"],
            "t4_landing.html": ["四扇門", "過橋", "禱告屋", "認信路", "穿戴架"],
        }[name]
        miss = [c for c in checks if c not in html]
        # ensure NOT the old jargon chips
        bad = [b for b in ["8課定案", "金標全 Tab", "四層＋五窗", "本柱三句"] if b in html]
        print(f"OK {name} bytes={path.stat().st_size} miss={miss or '-'} jargon={bad or '-'}")


if __name__ == "__main__":
    main()

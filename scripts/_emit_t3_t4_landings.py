# -*- coding: utf-8 -*-
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "languages"

T3 = """<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8"/><meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>T3｜使徒信經 · 豎向認信路</title>
<style>
:root{--ink:#18202C;--muted:#3d4a5c;--navy:#1e3a5f}
*{box-sizing:border-box}
body{margin:0;font-family:"Microsoft JhengHei","Noto Sans TC",sans-serif;background:radial-gradient(ellipse at 50% 0%,#dbeafe 0%,transparent 45%),linear-gradient(180deg,#FFFEFA,#f3f0e8);color:var(--ink);font-size:15px;line-height:1.55}
a{color:#1d4ed8}
.wrap{max-width:860px;margin:0 auto;padding:12px 14px 56px}
.nav{display:flex;flex-wrap:wrap;gap:10px;margin-bottom:12px;font-size:13px;font-weight:800}
.nav a{text-decoration:none;color:var(--muted)}.nav a.on{color:#9a3412;background:#fff;padding:4px 10px;border-radius:999px;border:1px solid #fdba74}
.top{background:#fff;border:2px solid #fdba74;border-radius:18px;padding:16px 18px;margin-bottom:14px}
.top .k{font-size:12px;font-weight:900;color:#c2410c}
.top h1{margin:6px 0;font-size:clamp(22px,4vw,30px);font-weight:900;line-height:1.2}
.top p{margin:0 0 10px;color:var(--muted);max-width:42em}
.lens{display:flex;flex-wrap:wrap;gap:8px;font-size:12.5px;font-weight:800}
.lens span{background:#fff7ed;border:1px solid #fdba74;border-radius:999px;padding:5px 10px;color:#9a3412}
.cta{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
.btn{display:inline-flex;padding:11px 14px;border-radius:12px;font-weight:900;text-decoration:none!important;font-size:14px}
.btn-main{background:#f59e0b;color:#111}.btn-ghost{background:#fff;border:2px solid #c2410c;color:#9a3412}
h2{margin:18px 0 8px;font-size:19px}.hint{margin:0 0 12px;color:var(--muted);font-size:14px}
.calm{margin:0 0 16px;padding:12px 14px;background:#eff6ff;border:2px solid #93c5fd;border-radius:12px;font-size:14px;font-weight:700;color:#1e3a8a}
.spine{position:relative;margin:12px auto 24px;max-width:720px}
.spine::before{content:"";position:absolute;left:50%;top:0;bottom:0;width:6px;margin-left:-3px;background:linear-gradient(#1e3a5f,#c2410c,#b45309,#1e3a5f);border-radius:6px}
@media(max-width:640px){.spine::before{left:18px;margin-left:0}}
.station{position:relative;display:grid;grid-template-columns:1fr 1fr;gap:24px;margin:0 0 18px}
@media(max-width:640px){.station{grid-template-columns:1fr;padding-left:40px;gap:8px}}
.dot{position:absolute;left:50%;top:28px;width:22px;height:22px;margin-left:-11px;border-radius:50%;background:#c2410c;border:4px solid #FFFEFA;box-shadow:0 0 0 3px #1e3a5f;z-index:2}
@media(max-width:640px){.dot{left:18px;margin-left:-11px}}
.credo,.echo{background:#fff;border:2px solid #e7e0d4;border-radius:16px;padding:14px;text-decoration:none;color:inherit;box-shadow:0 4px 0 #e7e0d4}
.echo{background:#fffaf5}
.station:nth-child(odd) .credo{justify-self:end}
.station:nth-child(even) .credo{justify-self:start;grid-column:2}
.station:nth-child(even) .echo{justify-self:end;grid-column:1;grid-row:1}
@media(max-width:640px){.station:nth-child(odd) .credo,.station:nth-child(even) .credo,.station:nth-child(even) .echo{justify-self:stretch;grid-column:auto;grid-row:auto}}
.credo .i{font-size:11px;font-weight:900;color:#c2410c;letter-spacing:.08em}
.credo strong{display:block;margin:4px 0;font-size:16px}
.say{display:inline-block;margin:6px 0;padding:4px 10px;border-radius:999px;background:#1e3a5f;color:#fff;font-size:12px;font-weight:900}
.credo p{margin:0;font-size:13px;color:var(--muted)}
.echo .lab{font-size:11px;font-weight:900;color:#b45309}
.echo p{margin:4px 0 0;font-size:13px;font-weight:650;line-height:1.45}
.checks{display:grid;gap:8px;margin:14px 0}
.checks article{background:#fff;border-top:5px solid #1e3a5f;border-radius:12px;padding:12px 14px}
.checks b{color:#1e3a5f;font-size:12px}.checks p{margin:4px 0 0;font-weight:650;font-size:13.5px}
.scholar{background:#fff;border:2px solid #c7d2fe;border-radius:14px;padding:12px 14px}
.scholar summary{font-weight:900;cursor:pointer;color:#3730a3}
.scholar p{margin:10px 0 0;font-size:13.5px;line-height:1.55}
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
<header class="top">
<div class="k">T3 · 版面＝豎向朝聖軸（不是橫向卡片列）</div>
<h1>每走一站，重新說一次「我信」</h1>
<p>認信不是考試卷，也不是神學辯論賽。這是一條<strong>朝聖小路</strong>：在風浪裡校準腳步——知道自己跟誰站在一起、主日說「我信」時心裡踏實。</p>
<div class="lens">
<span>⏱ 今天 3 分鐘：沿中軸往下走兩站</span>
<span>小白：看左邊宣告</span>
<span>進深／帶組：看右邊牧養界線</span>
</div>
<div class="cta">
<a class="btn btn-main" href="interactive/t4/T4-T3-L1.html">▶ 先看全路地圖 L1</a>
<a class="btn btn-ghost" href="#spine">沿階梯往下</a>
</div>
</header>
<p class="calm">看不懂教義名詞怎麼辦？沒關係。這條路不是要你變成辯論家，而是讓你一起說「我信」時，知道自己在說什麼。</p>
<h2>流動：豎向逐站 · 每站回聲「我信」</h2>
<p class="hint">中央石軸貫穿；一側＝宣告，一側＝牧養／生活回聲。點宣告進課。</p>
<div class="spine" id="spine">
"""

STATIONS = [
    ("interactive/t4/T4-T3-L1.html", "站 0 · L1", "舉起「我信」，先看見全路", "還沒拆句前，先知道路通往永生的盼望。", "牧養回聲", "勿用信經羞辱未背熟者。先地圖，再細節。"),
    ("interactive/t4/T4-T3-L2.html", "站 1 · L2 父", "我信創造天地的父", "先認創造與護理，再談救贖。", "生活回聲", "兒童：天父造世界，也顧念我。托天地＋按胸。"),
    ("interactive/t4/T4-T3-L3.html", "站 2 · L3 子（前）", "降生到十架", "道成肉身走到「為我死」。", "牧養界線", "兒童班不細述酷刑；焦點是愛與拯救。"),
    ("interactive/t4/T4-T3-L4.html", "站 3 · L4 子（後）", "復活 · 升天 · 再來", "活的主；盼望多於恐嚇。", "牧養界線", "勿用末世恐嚇催逼小孩；成人可溫柔談公義。"),
    ("interactive/t4/T4-T3-L5.html", "站 4 · L5 靈", "我信聖靈", "同在與幫助——不是抽象理論課。", "生活回聲", "同在手勢＋一句求助禱告即可過關。"),
    ("interactive/t4/T4-T3-L6.html", "站 5 · L6 教會", "聖而公之教會", "信仰是「我們」：屋頂下的家。", "生活回聲", "屋頂手勢＋「我屬於」一句。"),
    ("interactive/t4/T4-T3-L7.html", "站 6 · L7", "聖徒相通＋罪得赦免", "一起信，也被原諒。", "牧養界線", "敏感個案不公開點名；教義不作定罪棍子。"),
    ("interactive/t4/T4-T3-L8.html", "站 7 · L8", "身體復活＋永生", "路的盡頭是盼望。倒下再起，望天。", "收束", "回望全路，再齊聲說一次「我信」。阿們。"),
]

for href, i, title, desc, lab, echo in STATIONS:
    T3 += f"""<div class="station">
<div class="dot"></div>
<a class="credo" href="{href}">
<div class="i">{i}</div>
<strong>{title}</strong>
<span class="say">我信</span>
<p>{desc}</p>
</a>
<div class="echo"><div class="lab">{lab}</div><p>{echo}</p></div>
</div>
"""

T3 += """</div>
<h2>過關怎麼驗</h2>
<div class="checks">
<article><b>地圖</b><p>能用自己的話指出四段：父／子／靈與教會／盼望。</p></article>
<article><b>認信</b><p>能在聚會中跟著說「我信…」而不慌——知道這是崇拜認信。</p></article>
<article><b>界線</b><p>知道三一爭議、末世恐嚇屬進深／牧者，不在主日學用恐懼催逼。</p></article>
</div>
<details class="scholar">
<summary>學者／帶組 · 三一朝聖脈絡（點開）</summary>
<p>使徒信經可讀成朝聖順序：聖父創造與護理 → 聖子降生、十架、復活、升天與再來 → 聖靈與教會／聖徒相通／赦罪 → 身體復活與永生。核心認信與牧養應用要分開：前者是「我們站在哪裡」，後者是「怎麼溫柔陪伴人」，避免把教義變成標籤或定罪工具。</p>
</details>
<p class="foot">舊 ch9：<a href="cn/T4/chapters/chapter9.html">chapter9.html</a> · 要學怎麼禱告 → <a href="t4_t2_landing.html">T2 禱告屋</a></p>
</div>
</body>
</html>
"""

T4 = """<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8"/><meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>T4｜屬靈軍裝 · 穿戴架工坊</title>
<style>
:root{--ink:#18202C;--muted:#3d4a5c;--steel:#334155;--orange:#ea580c;--sky:#0284c7}
*{box-sizing:border-box}
body{margin:0;font-family:"Microsoft JhengHei","Noto Sans TC",sans-serif;background:linear-gradient(180deg,#fff7ed,#FFFEFA 35%,#e0f2fe 100%);color:var(--ink);font-size:15px;line-height:1.55}
a{color:#0369a1}
.wrap{max-width:980px;margin:0 auto;padding:12px 14px 56px}
.nav{display:flex;flex-wrap:wrap;gap:10px;margin-bottom:12px;font-size:13px;font-weight:800}
.nav a{text-decoration:none;color:var(--muted)}.nav a.on{color:#9a3412;background:#fff;padding:4px 10px;border-radius:999px;border:1px solid #fdba74}
.top{background:#fff;border:2px solid #fb923c;border-radius:18px;padding:16px 18px;margin-bottom:14px}
.top .k{font-size:12px;font-weight:900;color:#c2410c}
.top h1{margin:6px 0;font-size:clamp(22px,4vw,30px);font-weight:900;line-height:1.2}
.top p{margin:0 0 10px;color:var(--muted);max-width:44em}
.lens{display:flex;flex-wrap:wrap;gap:8px;font-size:12.5px;font-weight:800}
.lens span{background:#ffedd5;border:1px solid #fdba74;border-radius:999px;padding:5px 10px;color:#9a3412}
.cta{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
.btn{display:inline-flex;padding:11px 14px;border-radius:12px;font-weight:900;text-decoration:none!important;font-size:14px}
.btn-main{background:#f59e0b;color:#111}.btn-ghost{background:#fff;border:2px solid #0284c7;color:#0369a1}
.warn{margin:0 0 16px;padding:12px 14px;background:#fff7ed;border:2px solid #fb923c;border-radius:12px;font-size:13.5px;font-weight:700;color:#9a3412}
h2{margin:18px 0 8px;font-size:19px}.hint{margin:0 0 12px;color:var(--muted);font-size:14px}
/* THREE STAGE WORKSHOP */
.stages{display:grid;gap:14px;margin-bottom:18px}
.stage{background:#fff;border:2px solid #cbd5e1;border-radius:16px;padding:14px;position:relative}
.stage .num{position:absolute;top:-12px;left:16px;background:#ea580c;color:#fff;font-size:12px;font-weight:900;padding:4px 10px;border-radius:999px}
.stage h3{margin:8px 0 8px;font-size:17px}
.feet{display:flex;gap:12px;align-items:center;flex-wrap:wrap}
.feet .pad{flex:1;min-width:180px;background:#f1f5f9;border:2px dashed #64748b;border-radius:12px;padding:14px;text-align:center;font-weight:900}
.feet a{display:inline-flex;padding:10px 14px;background:#0284c7;color:#fff;border-radius:10px;font-weight:900;text-decoration:none}
.rack-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
@media(max-width:700px){.rack-grid{grid-template-columns:1fr 1fr}}
@media(max-width:480px){.rack-grid{grid-template-columns:1fr}}
.piece{display:block;text-decoration:none;color:inherit;border:2px solid #e2e8f0;border-radius:14px;overflow:hidden;background:#f8fafc}
.piece:hover{border-color:#0284c7}
.piece img{width:100%;height:88px;object-fit:contain;background:#0f172a;display:block}
.piece .bx{padding:10px}
.piece .n{font-size:11px;font-weight:900;color:#ea580c}
.piece strong{display:block;font-size:14px;margin:2px 0}
.piece .where{font-size:12px;font-weight:800;color:#0369a1}
.piece .chk{margin:6px 0 0;font-size:12.5px;color:var(--muted);line-height:1.4}
.sop{display:grid;grid-template-columns:1fr 1fr;gap:10px}
@media(max-width:640px){.sop{grid-template-columns:1fr}}
.sop .box{background:#ecfdf5;border:2px solid #34d399;border-radius:12px;padding:12px}
.sop .box.b2{background:#e0f2fe;border-color:#38bdf8}
.sop h4{margin:0 0 6px;font-size:14px}.sop ul{margin:0;padding-left:18px;font-size:13px;font-weight:650}
.sop li{margin:4px 0}
.checks{display:grid;gap:8px;margin:14px 0}
.checks article{background:#fff;border-left:5px solid #ea580c;padding:12px 14px;border-radius:0 12px 12px 0}
.checks b{font-size:12px;color:#c2410c}.checks p{margin:4px 0 0;font-weight:650;font-size:13.5px}
.scholar{background:#fff;border:2px solid #7dd3fc;border-radius:14px;padding:12px 14px}
.scholar summary{font-weight:900;cursor:pointer;color:#0369a1}
.scholar p{margin:10px 0 0;font-size:13.5px;line-height:1.55}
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
<header class="top">
<div class="k">T4 · 版面＝工坊三段式（站穩 → 架上六件 → 日常 SOP）</div>
<h1>先站穩腳步，再一件件穿上——焦點靠主，不是獵巫</h1>
<p>以弗所書 6 章最容易被讀成天天打仗、處處防備。這一柱做成<strong>明亮工坊的穿戴架</strong>：底座站穩 → 六件點名上身（每件有「穿在哪／今天怎麼檢查」）→ 收成 L8 日常 SOP。</p>
<div class="lens">
<span>⏱ 今天 3 分鐘：看三段標題就夠</span>
<span>小白：每件的「今天怎麼檢查」</span>
<span>進深／帶組：展開弗 6 全書位置</span>
</div>
<div class="cta">
<a class="btn btn-main" href="interactive/t4/T4-T4-L1.html">▶ 先站穩：開 L1</a>
<a class="btn btn-ghost" href="#stages">看穿戴三段</a>
</div>
</header>
<p class="warn">門口護欄：精神疾病與創傷請轉介；兒童用「站穩、穿好、跟耶穌」——不用驚嚇取得順服。</p>
<h2>流動：站穩 → 六件點名 → 日常 SOP</h2>
<p class="hint">這不是過橋，也不是進屋子或爬階梯。這是<strong>更衣室前的裝備架</strong>。</p>
<div class="stages" id="stages">
<section class="stage">
<div class="num">第 1 段</div>
<h3>底座：雙腳站穩</h3>
<div class="feet">
<div class="pad">先靠主、倚賴祂的大能大力<br>——再談技巧</div>
<a href="interactive/t4/T4-T4-L1.html">開 L1 總覽／點名六件</a>
</div>
</section>
<section class="stage">
<div class="num">第 2 段</div>
<h3>穿戴架：六件點名上身</h3>
<div class="rack-grid">
<a class="piece" href="interactive/t4/T4-T4-L2.html"><img src="images/t4/t4/lesson/cdff2b8b-486d-4eae-80ab-090eb7661007.jpg" alt=""/><div class="bx"><div class="n">L2 · 腰</div><strong>真理帶子</strong><div class="where">穿在：說話與自我對話</div><div class="chk">今天檢查：有沒有一句謊言／自欺要認？</div></div></a>
<a class="piece" href="interactive/t4/T4-T4-L3.html"><img src="images/t4/t4/lesson/27299743-2126-48d5-a5f2-3d1607c8db9a.jpg" alt=""/><div class="bx"><div class="n">L3 · 胸</div><strong>公義護心鏡</strong><div class="where">穿在：良心與身分</div><div class="chk">今天檢查：先靠基督的義，還是靠表現？</div></div></a>
<a class="piece" href="interactive/t4/T4-T4-L4.html"><img src="images/t4/t4/lesson/33ab4861-d0a3-4805-96fb-149fb5f85ecc.jpg" alt=""/><div class="bx"><div class="n">L4 · 腳</div><strong>平安福音鞋</strong><div class="where">穿在：出門與關係</div><div class="chk">今天檢查：一人／一句／一個和好？</div></div></a>
<a class="piece" href="interactive/t4/T4-T4-L5.html"><img src="images/t4/t4/lesson/79a0e0a6-b2a5-4cab-91d0-db5ac7b887f7.jpg" alt=""/><div class="bx"><div class="n">L5 · 臂</div><strong>信心盾牌</strong><div class="where">穿在：焦慮來襲時</div><div class="chk">今天檢查：手上有沒有一句應許可舉？</div></div></a>
<a class="piece" href="interactive/t4/T4-T4-L6.html"><img src="images/t4/t4/lesson/5dc3f88c-282a-43ec-a4d0-db4d76c133d2.jpg" alt=""/><div class="bx"><div class="n">L6 · 頭</div><strong>救恩頭盔</strong><div class="where">穿在：自我對話與身分</div><div class="chk">今天檢查：是否記得「我是神的兒女」？</div></div></a>
<a class="piece" href="interactive/t4/T4-T4-L7.html"><img src="images/t4/t4/lesson/abe988bb-6b60-4119-844e-255dc8feb201.jpg" alt=""/><div class="bx"><div class="n">L7 · 手</div><strong>聖靈寶劍</strong><div class="where">穿在：需要分辨／回答時</div><div class="chk">今天檢查：有沒有一句經文真的會用？</div></div></a>
</div>
</section>
<section class="stage">
<div class="num">第 3 段</div>
<h3>收進日常：L8 SOP</h3>
<div class="sop">
<div class="box">
<h4>早晨 2 分鐘</h4>
<ul>
<li>雙腳站穩／靠主一句</li>
<li>快速點名六件（可只做手勢）</li>
<li>為今天一件關係或任務禱告</li>
</ul>
</div>
<div class="box b2">
<h4>壓力來時 60 秒</h4>
<ul>
<li>停：先站穩呼吸</li>
<li>舉盾：讀一句應許</li>
<li>穿鞋或持劍：下一步具體小行動</li>
</ul>
<p style="margin:8px 0 0;font-weight:900"><a href="interactive/t4/T4-T4-L8.html">打開 L8 全劇操練 →</a></p>
</div>
</div>
</section>
</div>
<h2>過關怎麼驗</h2>
<div class="checks">
<article><b>順序</b><p>能按弗 6 點名六件，並說「先靠主站穩，再穿戴」。</p></article>
<article><b>一件一用</b><p>六件各能對應一個生活檢核（如上卡「今天檢查」）。</p></article>
<article><b>SOP</b><p>能寫下早晨／遇壓力時的短流程，並實際用一週。</p></article>
</div>
<details class="scholar">
<summary>學者／帶組 · 弗 6 在全書的位置（點開）</summary>
<p>以弗所書先談恩典、合一與新生命的群體生活，最後才收束到「靠著主、倚賴祂的大能大力站立得住」。軍裝不是全書起點，而是恩典群體之後的站立姿態。單課從 L1 點名，柱末 L8 把裝備收成可重複的日常節奏，形成閉環——焦點始終是靠主，不是獵巫或情緒化緊張。</p>
</details>
<p class="foot">舊 ch13：<a href="cn/T4/chapters/chapter13.html">chapter13.html</a> · 還不會講福音先走 <a href="t4_t1_landing.html">T1 過橋</a>；禱告卡住走 <a href="t4_t2_landing.html">T2 禱告屋</a>。</p>
</div>
</body>
</html>
"""

(OUT / "t4_t3_landing.html").write_text(T3, encoding="utf-8")
(OUT / "t4_t4_landing.html").write_text(T4, encoding="utf-8")
print("T3", (OUT / "t4_t3_landing.html").stat().st_size)
print("T4", (OUT / "t4_t4_landing.html").stat().st_size)

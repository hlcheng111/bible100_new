# -*- coding: utf-8 -*-
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "languages" / "t4_landing.html"

OUT.write_text(
    """<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>信仰四寶 · 總覽｜門徒塑造軸線</title>
  <style>
    :root{
      --bg:#FAF8F5; --ink:#18202C; --muted:#3d4a5c; --line:#d9d2c5;
      --gold:#c47a12; --teal:#0f766e; --indigo:#1d4ed8; --coral:#c2410c; --amber:#b45309;
    }
    *{box-sizing:border-box}
    body{margin:0;font-family:"Microsoft JhengHei","Noto Sans TC",sans-serif;background:var(--bg);color:var(--ink);font-size:15px;line-height:1.55}
    a{color:var(--indigo)}
    .wrap{max-width:960px;margin:0 auto;padding:14px 16px 56px}
    .crumb{font-size:13px;font-weight:700;margin-bottom:12px}
    .crumb a{margin-right:12px;text-decoration:none;color:var(--muted);font-weight:800}
    .crumb a:hover{color:var(--ink)}
    .axis-intro{background:#fff;border:2px solid #e8dfcf;border-radius:18px;padding:18px;margin-bottom:18px;box-shadow:0 4px 0 #e8dfcf}
    .axis-intro .k{font-size:12px;font-weight:900;color:var(--gold);letter-spacing:.04em}
    .axis-intro h1{margin:6px 0 10px;font-size:clamp(22px,4.2vw,30px);line-height:1.25;font-weight:900}
    .axis-intro .lead{margin:0 0 14px;color:var(--muted);max-width:46em;font-size:14.5px}
    .formula{margin:0 0 14px;padding:12px 14px;border-radius:12px;background:#18202C;color:#fff7ed;font-size:14px;font-weight:800;line-height:1.5;text-align:center}
    .axis-track{display:flex;flex-wrap:wrap;align-items:stretch;gap:6px;margin:0 0 14px}
    .axis-track a{flex:1 1 140px;text-decoration:none;color:inherit;background:#faf6ef;border:2px solid var(--line);border-radius:14px;padding:12px 10px;text-align:center;min-width:120px}
    .axis-track a:hover{border-color:#c47a12;background:#fff7e6}
    .axis-track .n{display:block;font-size:11px;font-weight:900;letter-spacing:.04em}
    .axis-track .t1 .n{color:var(--indigo)}.axis-track .t2 .n{color:var(--teal)}.axis-track .t3 .n{color:var(--coral)}.axis-track .t4 .n{color:var(--amber)}
    .axis-track strong{display:block;font-size:15px;margin:4px 0 2px}
    .axis-track span{display:block;font-size:12px;color:var(--muted);font-weight:700}
    .axis-arrow{display:flex;align-items:center;justify-content:center;font-weight:900;color:var(--gold);padding:0 2px}
    @media(max-width:640px){.axis-arrow{display:none}}
    .pillars{display:grid;gap:8px;margin:0 0 12px}
    .pillars details{background:#faf6ef;border:1px solid #e8dfcf;border-radius:12px;padding:10px 14px}
    .pillars summary{cursor:pointer;font-weight:900;font-size:14.5px;color:var(--ink);list-style:none;display:flex;flex-wrap:wrap;gap:8px;align-items:baseline}
    .pillars summary::-webkit-details-marker{display:none}
    .pillars summary::before{content:"▸ ";color:var(--gold)}
    .pillars details[open] summary::before{content:"▾ "}
    .pillars .tag{font-size:11px;font-weight:900;padding:2px 8px;border-radius:999px;color:#fff}
    .pillars .t1{background:var(--indigo)}.pillars .t2{background:var(--teal)}.pillars .t3{background:var(--coral)}.pillars .t4{background:var(--amber)}
    .pillars .body{margin:10px 0 0;padding-top:10px;border-top:1px dashed #e8dfcf;font-size:13.5px}
    .pillars .body p{margin:0 0 8px;color:var(--muted)}
    .pillars .body b{color:var(--ink)}
    .pillars ul{margin:6px 0 0;padding-left:18px}
    .pillars li{margin:4px 0}
    .tips{margin-top:12px;padding:12px 14px;border-radius:12px;background:#fff7e6;border:1px solid #f0d9a8}
    .tips h3{margin:0 0 8px;font-size:14px;color:#7a4e00}
    .tips ol{margin:0;padding-left:18px;font-size:13.5px;font-weight:650}
    .tips li{margin:6px 0}
    .guard{margin:10px 0 0;font-size:12.5px;font-weight:700;color:#9a3412}
    .pulse{background:#fff;border:2px solid #e8dfcf;border-radius:16px;padding:16px 18px;margin-bottom:16px;box-shadow:0 4px 0 #e8dfcf}
    .pulse .k{font-size:12px;font-weight:900;color:var(--gold);letter-spacing:.04em}
    .pulse h2{margin:6px 0 8px;font-size:clamp(20px,3.5vw,26px);line-height:1.25;font-weight:900}
    .pulse p{margin:0;color:var(--muted);max-width:42em}
    .minute{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:12px 0 0;font-size:13px;font-weight:800}
    .minute span{background:#fff7e6;border:1px solid #f0d9a8;border-radius:999px;padding:6px 12px;color:#7a4e00}
    .doors{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:18px 0}
    @media(max-width:720px){.doors{grid-template-columns:1fr}}
    .door{display:block;text-decoration:none;color:var(--ink);background:#fff;border-radius:18px;overflow:hidden;min-height:200px;border:2px solid var(--line)}
    .door:hover{transform:translateY(-3px);box-shadow:0 12px 28px rgba(24,32,44,.12)}
    .door .glyph{height:80px;display:flex;align-items:flex-end;justify-content:center;padding:0 12px 8px}
    .door.t1 .glyph{background:linear-gradient(180deg,#dbeafe,#fff)}
    .door.t2 .glyph{background:linear-gradient(180deg,#d1fae5,#fff)}
    .door.t3 .glyph{background:linear-gradient(180deg,#ffedd5,#fff)}
    .door.t4 .glyph{background:linear-gradient(180deg,#ffedd5,#e0f2fe 60%,#fff)}
    .door .body{padding:12px 16px 16px}
    .door .meta{font-size:11px;font-weight:900;letter-spacing:.05em}
    .door.t1 .meta{color:var(--indigo)}.door.t2 .meta{color:var(--teal)}.door.t3 .meta{color:var(--coral)}.door.t4 .meta{color:var(--amber)}
    .door h3{margin:4px 0 6px;font-size:20px}
    .door .sub{margin:0 0 8px;font-size:13px;font-weight:800;color:var(--muted)}
    .door .need{margin:0;font-size:13.5px;color:var(--muted);line-height:1.45}
    .door .axis{margin:10px 0 0;font-size:12px;font-weight:700;background:#f4f1ea;border-radius:8px;padding:8px 10px}
    .door .go{margin-top:10px;font-size:13px;font-weight:900}
    .door.t1 .go{color:var(--indigo)}.door.t2 .go{color:var(--teal)}.door.t3 .go{color:var(--coral)}.door.t4 .go{color:var(--amber)}
    .sil{width:100%;max-width:220px;height:64px}
    .theater{margin:22px 0;background:#fff;border:2px solid var(--line);border-radius:16px;padding:16px}
    .theater h3{margin:0 0 10px;font-size:18px}
    .scenes{display:grid;gap:10px}
    .scene{display:grid;grid-template-columns:110px 1fr auto;gap:12px;align-items:center;padding:12px;border-radius:12px;background:#faf6ef;border:1px solid #e8dfcf}
    @media(max-width:640px){.scene{grid-template-columns:1fr}}
    .scene .tag{font-size:12px;font-weight:900;padding:6px 8px;border-radius:8px;text-align:center;color:#fff}
    .scene .t1{background:var(--indigo)}.scene .t2{background:var(--teal)}.scene .t3{background:var(--coral)}.scene .t4{background:var(--amber)}
    .scene p{margin:0;font-size:13.5px;font-weight:650}
    .scene a{font-size:13px;font-weight:900;white-space:nowrap;text-decoration:none}
    .how{margin:18px 0;padding:16px;border-radius:16px;background:#fff;border:2px dashed #c47a12}
    .how h3{margin:0 0 8px}.how ol{margin:0;padding-left:18px}.how li{margin:6px 0;font-weight:650}
    .foot{margin-top:18px;font-size:12px;color:var(--muted)}
  </style>
</head>
<body>
  <div class="wrap">
    <nav class="crumb">
      <a href="landP_cn.html">🏠 聖經百步</a>
      <a href="ot_landing.html">舊約</a>
      <a href="nt_landing.html">新約</a>
      <a href="t4_landing.html">信仰四寶</a>
    </nav>

    <section class="axis-intro" aria-label="門徒塑造軸線">
      <div class="k">信仰四寶 · 推介</div>
      <h1>一條完整的門徒塑造軸線</h1>
      <p class="lead">剛踏入信仰世界時，最怕把基督教看成一堆零散的規矩或難懂的名詞。信仰四寶不是彼此孤立的四本小冊子，而是一套有呼吸、有次序的成長路徑：先被愛與救恩接住，再學會向天父說話；接著在群體裡說出自己信什麼；最後在日常風浪中靠主站立得住。</p>
      <div class="formula">領受救恩（T1） → 回應天父（T2） → 告白信仰（T3） → 日常站立（T4）</div>
      <div class="axis-track" aria-label="四支點軸線">
        <a class="t1" href="t4_t1_landing.html"><span class="n">支點 1 · T1 · 6課</span><strong>領受救恩</strong><span>約 3:16</span></a>
        <div class="axis-arrow" aria-hidden="true">→</div>
        <a class="t2" href="t4_t2_landing.html"><span class="n">支點 2 · T2 · 8課</span><strong>回應天父</strong><span>主禱文</span></a>
        <div class="axis-arrow" aria-hidden="true">→</div>
        <a class="t3" href="t4_t3_landing.html"><span class="n">支點 3 · T3 · 8課</span><strong>告白信仰</strong><span>使徒信經</span></a>
        <div class="axis-arrow" aria-hidden="true">→</div>
        <a class="t4" href="t4_t4_landing.html"><span class="n">支點 4 · T4 · 8課</span><strong>日常站立</strong><span>屬靈軍裝</span></a>
      </div>
      <div class="pillars">
        <details>
          <summary><span class="tag t1">T1</span> 領受救恩 · 約 3:16 — 一切門徒生命的起點</summary>
          <div class="body">
            <p><b>軸線定位：</b>先看清人與神之間的隔絕、基督十字架的救贖，以及「信而得永生」帶來的真實轉變，再學習把這份恩典分享出去並走進門訓。</p>
            <p><b>核心張力：</b>個人領受 ↔ 群體見證／門訓；罪的隔絕 ↔ 十字架代贖（修復關係，不是只「補一條通道」）。</p>
            <p><b>初信怎麼走：</b></p>
            <ul>
              <li>先 <a href="t4_t1_landing.html">T1 導覽</a> 與 <a href="interactive/t4/T4-T1-L1.html">L1 動作總覽</a>，用身體記住救恩輪廓。</li>
              <li>再走 <a href="interactive/t4/T4-T1-L2.html">L2 罪與悔改</a>、<a href="interactive/t4/T4-T1-L3.html">L3 獨生子與十架</a>、<a href="interactive/t4/T4-T1-L4.html">L4 信而得永生</a>。</li>
              <li>收束於 <a href="interactive/t4/T4-T1-L5.html">L5 佈道法</a> 與 <a href="interactive/t4/T4-T1-L6.html">L6 新生活門訓</a>。</li>
            </ul>
          </div>
        </details>
        <details>
          <summary><span class="tag t2">T2</span> 回應天父 · 主禱文 — 回家向父說話</summary>
          <div class="body">
            <p><b>軸線定位：</b>領受救恩之後，學習從「天上的父」出發：先對齊神的心意，再把日常需要、饒恕與試探交託給祂。</p>
            <p><b>核心張力：</b>「我們的父」的親密 ↔ 群體共禱；神國已然臨在 ↔ 尚未完全成全（在限制中仰望）。</p>
            <p><b>初信怎麼走：</b></p>
            <ul>
              <li><a href="t4_t2_landing.html">T2 導覽</a> 與 <a href="interactive/t4/T4-T2-L1.html">L1 稱父</a>：禱告是回到天父面前，不是背誦儀式。</li>
              <li>L2–L4 三願（尊名／國度／旨意）→ L5–L8 四求（飲食／免債／試探／兇惡）→ <a href="interactive/t4/T4-T2-L9.html">L9 頌讚＋阿們</a> → <a href="interactive/t4/T4-T2-L10.html">L10 禱告生活</a>。</li>
            </ul>
          </div>
        </details>
        <details>
          <summary><span class="tag t3">T3</span> 告白信仰 · 使徒信經 — 清楚說出我信什麼</summary>
          <div class="body">
            <p><b>軸線定位：</b>信仰不只停留在感覺，還要知道我們信的是哪一位神、站在哪個傳統裡。認信是「我信、我們信」的宣告，不是考試。</p>
            <p><b>核心張力：</b>三一整全結構（父創造／子救贖／靈與教會）；信仰告白的堅定 ↔ 牧養關懷的分寸（不作定罪工具）。</p>
            <p><b>初信怎麼走：</b></p>
            <ul>
              <li><a href="t4_t3_landing.html">T3 導覽</a> 與 <a href="interactive/t4/T4-T3-L1.html">L1 信經總覽</a>。</li>
              <li>L2 父 → L3–L4 子 → L5 靈 → L6–L8 教會／相通赦罪／復活永生。</li>
            </ul>
          </div>
        </details>
        <details>
          <summary><span class="tag t4">T4</span> 日常站立 · 屬靈軍裝 — 靠主站穩、活得出來</summary>
          <div class="body">
            <p><b>軸線定位：</b>回到工作壓力、人際摩擦、情緒低潮與抉擇時刻：先靠主站穩，再一件件穿上真理、公義、平安、信心、救恩與神的話，收成日常 SOP。</p>
            <p><b>核心張力：</b>恩典群體中的站立 ↔ 個人／情緒化爭戰（勿獵巫）；裝備象徵 ↔ 生活行為檢核（避免空口號）。</p>
            <p><b>初信怎麼走：</b></p>
            <ul>
              <li><a href="t4_t4_landing.html">T4 導覽</a> 與 <a href="interactive/t4/T4-T4-L1.html">L1 站穩＋六件點名</a>。</li>
              <li>L2–L7 六件各抓一個生活檢核 → <a href="interactive/t4/T4-T4-L8.html">L8 日常 SOP</a>。</li>
            </ul>
          </div>
        </details>
      </div>
      <div class="tips">
        <h3>初信者怎麼挑起點？3 個建議</h3>
        <ol>
          <li><b>不用一次全看完</b>——先挑今天最需要的一步。可先走完 T1 再建骨架，再 T2→T3→T4；禱告常卡住也可先從 T2 開始。</li>
          <li><b>每課抓「1 個畫面＋1 個生活行動」</b>——能用自己的話講重點、並做一件小事，就算有收穫。</li>
          <li><b>情緒困擾、創傷或心理壓力</b>——尋求專業與牧養陪伴；信仰操練帶來盼望，卻不取代專業協助。</li>
        </ol>
        <p class="guard">護欄：身心創傷與精神健康議題，請同時尋求牧養與專業協助。</p>
      </div>
    </section>

    <header class="pulse">
      <div class="k">信仰四寶 · 總樞紐</div>
      <h2>今天心裡最需要的是：講得清、禱告通、信得明，還是站得穩？</h2>
      <p>四寶是四種不同的<strong>門徒動作</strong>——領受救恩、回應天父、告白信仰、日常站立。先挑一把今天順手的鑰匙，不是做程度測驗。</p>
      <div class="minute">
        <span>⏱ 今天 3 分鐘：只選一扇門</span>
        <span>小白：看生活句</span>
        <span>進深／帶組：看門上「神學軸」</span>
      </div>
    </header>

    <section class="doors" aria-label="四扇門">
      <a class="door t1" href="t4_t1_landing.html">
        <div class="glyph" aria-hidden="true">
          <svg class="sil" viewBox="0 0 220 70" fill="none">
            <path d="M8 48h40M172 48h40" stroke="#1d4ed8" stroke-width="6" stroke-linecap="round"/>
            <path d="M48 48 L70 28 H150 L172 48" stroke="#c47a12" stroke-width="5" fill="#fef3c7"/>
            <circle cx="90" cy="38" r="5" fill="#1d4ed8"/><circle cx="110" cy="38" r="5" fill="#1d4ed8"/><circle cx="130" cy="38" r="5" fill="#1d4ed8"/>
          </svg>
        </div>
        <div class="body">
          <div class="meta">T1 · 6 課 · 支點一</div>
          <h3>領受救恩</h3>
          <p class="sub">約 3:16 · 把福音路指清楚</p>
          <p class="need">朋友問福音時詞窮？先學把一條清楚的路指給人看——不必先變口才高手。</p>
          <p class="axis">神學軸：約 3:16 救恩核心 · 罪→十架→信→永生 · 門訓銜接</p>
          <div class="go">進入 T1 導覽 →</div>
        </div>
      </a>
      <a class="door t2" href="t4_t2_landing.html">
        <div class="glyph" aria-hidden="true">
          <svg class="sil" viewBox="0 0 220 70" fill="none">
            <path d="M40 58 V28 L110 8 L180 28 V58 Z" stroke="#0f766e" stroke-width="4" fill="#ecfdf5"/>
            <rect x="55" y="34" width="40" height="24" rx="3" fill="#fff" stroke="#0f766e" stroke-width="2"/>
            <rect x="125" y="34" width="40" height="24" rx="3" fill="#fff" stroke="#0f766e" stroke-width="2"/>
          </svg>
        </div>
        <div class="body">
          <div class="meta">T2 · 10 課 · 支點二</div>
          <h3>回應天父</h3>
          <p class="sub">主禱文 · 回家向父說話</p>
          <p class="need">禱告只剩列清單？很常見——先回到「我們的父」，再談需要。</p>
          <p class="axis">神學軸：太 6 ·「你的」三願 →「我們的」四求 → 頌讚收束</p>
          <div class="go">進入 T2 導覽 →</div>
        </div>
      </a>
      <a class="door t3" href="t4_t3_landing.html">
        <div class="glyph" aria-hidden="true">
          <svg class="sil" viewBox="0 0 220 70" fill="none">
            <path d="M110 62 V12" stroke="#c2410c" stroke-width="5" stroke-linecap="round"/>
            <rect x="88" y="48" width="44" height="12" rx="2" fill="#ffedd5" stroke="#9a3412" stroke-width="2"/>
            <rect x="92" y="34" width="36" height="12" rx="2" fill="#fff7ed" stroke="#9a3412" stroke-width="2"/>
            <rect x="96" y="20" width="28" height="12" rx="2" fill="#fff" stroke="#9a3412" stroke-width="2"/>
          </svg>
        </div>
        <div class="body">
          <div class="meta">T3 · 8 課 · 支點三</div>
          <h3>告白信仰</h3>
          <p class="sub">使徒信經 · 清楚說出我信什麼</p>
          <p class="need">主日念信經像背書？讓你知道自己站在誰那邊——不是神學辯論賽。</p>
          <p class="axis">神學軸：三一認信 · 父／子／靈與教會／盼望 · 牧養界線</p>
          <div class="go">進入 T3 導覽 →</div>
        </div>
      </a>
      <a class="door t4" href="t4_t4_landing.html">
        <div class="glyph" aria-hidden="true">
          <svg class="sil" viewBox="0 0 220 70" fill="none">
            <ellipse cx="110" cy="58" rx="36" ry="6" fill="#e2e8f0"/>
            <path d="M110 54 V22" stroke="#334155" stroke-width="4"/>
            <rect x="86" y="24" width="48" height="10" rx="2" fill="#fdba74" stroke="#9a3412" stroke-width="2"/>
            <circle cx="110" cy="18" r="8" fill="#fde68a" stroke="#b45309" stroke-width="2"/>
          </svg>
        </div>
        <div class="body">
          <div class="meta">T4 · 8 課 · 支點四</div>
          <h3>日常站立</h3>
          <p class="sub">屬靈軍裝 · 靠主站穩、一件件穿上</p>
          <p class="need">壓力大、心浮氣躁？學靠主站穩與可檢查的日常穿戴——不是獵巫恐嚇。</p>
          <p class="axis">神學軸：弗 6 收束 · 恩典群體之後的站立 · 六件＋SOP</p>
          <div class="go">進入 T4 導覽 →</div>
        </div>
      </a>
    </section>

    <section class="theater">
      <h3>真實小劇場 · 對號入座再選門</h3>
      <div class="scenes">
        <div class="scene">
          <div class="tag t1">詞窮現場</div>
          <p>咖啡廳裡朋友忽然問：「你們信什麼啊？」腦中一片空白，只擠出「就是……信耶穌」。</p>
          <a href="t4_t1_landing.html">走 T1 領受救恩 →</a>
        </div>
        <div class="scene">
          <div class="tag t2">購物禱告</div>
          <p>一跪下來就開始列清單：考試、工作、健康……禱完才發現沒叫過「父」。</p>
          <a href="t4_t2_landing.html">走 T2 回應天父 →</a>
        </div>
        <div class="scene">
          <div class="tag t3">背書認信</div>
          <p>崇拜一起念「我信……」，嘴在動，心在想午餐；被問教義時只會說「教會都這樣念」。</p>
          <a href="t4_t3_landing.html">走 T3 告白信仰 →</a>
        </div>
        <div class="scene">
          <div class="tag t4">心浮氣躁</div>
          <p>一週被訊息與衝突追著跑，靈修變成自責或恐嚇自己「是不是被攻擊」。</p>
          <a href="t4_t4_landing.html">走 T4 日常站立 →</a>
        </div>
      </div>
    </section>

    <section class="how">
      <h3>第一次來，怎麼走才不暈？</h3>
      <ol>
        <li>先讀上方<strong>軸線推介</strong>，知道四寶是一條路；需要細節再展開各支點。</li>
        <li>用<strong>總樞紐四扇門</strong>或<strong>小劇場</strong>，選今天最需要的一柱（不必四柱同時開）。</li>
        <li>進柱頁後看該柱流動圖，再點第一課；工具進 <a href="interactive/radiant/t4_index.html">C 工具箱</a>。</li>
      </ol>
    </section>
    <p class="foot">課綱索引：<a href="interactive/t4/curriculum_table.html">curriculum_table.html</a> · 舊 chapter 在各柱底欄雙軌保留 · NotebookLM 軸線圖可後掛</p>
  </div>
</body>
</html>
""",
    encoding="utf-8",
)

t = OUT.read_text(encoding="utf-8")
need = ["門徒塑造軸線", "領受救恩", "回應天父", "告白信仰", "日常站立", "信仰四寶 · 總樞紐", "真實小劇場", "初信者怎麼挑起點"]
print("OK", OUT.name, OUT.stat().st_size)
print("miss", [n for n in need if n not in t] or "-")
print("old", [b for b in ["過橋", "禱告屋", "認信路", "穿戴架"] if b in t] or "-")

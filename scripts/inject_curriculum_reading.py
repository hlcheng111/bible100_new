# -*- coding: utf-8 -*-
"""把 docs/curriculum/t{n}/*.md（完整課文母稿＝唯一真相）注入信仰四寶 T1–T4 導覽與課頁。

每份 .md 的 front matter `target:` 指定目標 HTML；課文寫在
<!-- B100-READING:START --> … <!-- B100-READING:END --> 標記之間，重跑結果不變。
位置一律由 ANCHORS 決定（課文先於演示／溫習卡）。

母稿慣例：
  > [素材預留位｜…]          同工備課素材位（頁面預設隱藏）
  > [解說性圖片預留位｜…]    課本插圖還沒做好時的佔位（頁面預設隱藏）
  ![圖說](相對於目標 HTML 的路徑)   插圖做好後，用這行取代上面的佔位
  {{English}}                    標題／關鍵名詞後的細字英譯（不計入字數）

分頁正文：front matter 加 `tab: child | advance | names | appendix`（如 L2.child.md），
`names` 等額外分頁須先在生成腳本的 EXTRA_TABS 登記，頁面才會出現該按鈕；
會以 <template id="b100-tab-…"> 放進 <!-- B100-TABS:START --> 區塊；
頁面切到該分頁時顯示在最前，原有小遊戲／清單接在後面。
重跑生成腳本（gen_t4_t1_full_parity.py、gen_t4_t2_full_parity.py…）後，課文會被蓋掉——
這些腳本結尾已自動呼叫本檔；其他舊腳本重跑後請手動再跑一次。

Run:   python scripts/inject_curriculum_reading.py --track t2
Check: python scripts/inject_curriculum_reading.py --track t2 --check   （有頁面未同步則 exit 1）
       --track all 一次處理四軌；母稿資料夾還不存在的軌直接略過。
"""
from __future__ import annotations

import argparse
import html
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CURRICULUM = ROOT / "docs" / "curriculum"
TRACKS = ("t1", "t2", "t3", "t4")

MARK_START = "<!-- B100-READING:START"
MARK_END = "<!-- B100-READING:END -->"
BLOCK_RE = re.compile(r"[ \t]*<!-- B100-READING:START.*?<!-- B100-READING:END -->\n?", re.S)
TABS_START = "<!-- B100-TABS:START"
TABS_END = "<!-- B100-TABS:END -->"
TABS_RE = re.compile(r"[ \t]*<!-- B100-TABS:START.*?<!-- B100-TABS:END -->\n?", re.S)
TABS_ANCHOR = r"^[ \t]*</main>"
TAB_ORDER = ["child", "advance", "names", "appendix"]

# 課文插在演示／溫習卡之前（生成頁緊接「3 秒看懂卡」）；檔名跨軌唯一，四軌共用一表
LANDING_ANCHOR = [r"^[ \t]*<h2>過關怎麼驗"]
ANCHORS: dict[str, list[str]] = {
    "T4-T1-L1.html": [
        r'^[ \t]*<!-- B100-READING-ANCHOR',
        r'id="shortPackRead"',
        r"^[ \t]*<!-- 舊頁封面大圖",
        r"^[ \t]*<!-- 316 救恩圖",
    ],
    "T4-T1-L2.html": [
        r'^[ \t]*<!-- B100-READING-ANCHOR',
        r'^[ \t]*<p class="mother-foreign-hint" id="stdMotherHint"',
        r'id="oneAction"',
    ],
    "T4-T1-L3.html": [
        r'^[ \t]*<!-- B100-READING-ANCHOR',
        r'^[ \t]*<div class="section-card">\s*\n[ \t]*<h2 id="hdr-highlights"',
        r'^[ \t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T1-L4.html": [
        r'^[ \t]*<!-- B100-READING-ANCHOR',
        r'^[ \t]*<div class="section-card">\s*\n[ \t]*<h2 id="hdr-highlights"',
        r'^[ \t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T1-L5.html": [
        r'^[ \t]*<!-- B100-READING-ANCHOR',
        r'^[ \t]*<div class="section-card">\s*\n[ \t]*<h2 id="hdr-highlights"',
        r'^[ \t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T1-L6.html": [
        r'^[ \t]*<!-- B100-READING-ANCHOR',
        r'^[ \t]*<div class="section-card">\s*\n[ \t]*<h2 id="hdr-highlights"',
        r'^[ \t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T2-L1.html": [
        r'^[ \t]*<!-- B100-READING-ANCHOR',
        r'^[ \t]*<div class="section-card">\s*\n[ \t]*<h2 id="hdr-highlights"',
        r'^[ \t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T2-L2.html": [
        r'^[ \t]*<!-- B100-READING-ANCHOR',
        r'^[ \t]*<div class="section-card">\s*\n[ \t]*<h2 id="hdr-highlights"',
        r'^[ \t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T2-L3.html": [
        r'^[ \t]*<!-- B100-READING-ANCHOR',
        r'^[ \t]*<div class="section-card">\s*\n[ \t]*<h2 id="hdr-highlights"',
        r'^[ \t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T2-L4.html": [
        r'^[ \t]*<!-- B100-READING-ANCHOR',
        r'^[ \t]*<div class="section-card">\s*\n[ \t]*<h2 id="hdr-highlights"',
        r'^[ \t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T2-L5.html": [
        r'^[ \t]*<!-- B100-READING-ANCHOR',
        r'^[ \t]*<div class="section-card">\s*\n[ \t]*<h2 id="hdr-highlights"',
        r'^[ \t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T2-L6.html": [
        r'^[ \t]*<!-- B100-READING-ANCHOR',
        r'^[ \t]*<div class="section-card">\s*\n[ \t]*<h2 id="hdr-highlights"',
        r'^[ \t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T2-L7.html": [
        r'^[ \t]*<!-- B100-READING-ANCHOR',
        r'^[ \t]*<div class="section-card">\s*\n[ \t]*<h2 id="hdr-highlights"',
        r'^[ \t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T2-L8.html": [
        r'^[ \t]*<!-- B100-READING-ANCHOR',
        r'^[ \t]*<div class="section-card">\s*\n[ \t]*<h2 id="hdr-highlights"',
        r'^[ \t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T2-L9.html": [
        r'^[ \t]*<!-- B100-READING-ANCHOR',
        r'^[ \t]*<div class="section-card">\s*\n[ \t]*<h2 id="hdr-highlights"',
        r'^[ \t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T2-L10.html": [
        r'^[ \t]*<!-- B100-READING-ANCHOR',
        r'^[ \t]*<div class="section-card">\s*\n[ \t]*<h2 id="hdr-highlights"',
        r'^[ \t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T3-L1.html": [
        r'^[ \t]*<!-- B100-READING-ANCHOR',
        r'^[ \t]*<div class="section-card">\s*\n[ \t]*<h2 id="hdr-highlights"',
        r'^[ \t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T4-L1.html": [
        r'^[ \t]*<!-- B100-READING-ANCHOR',
        r'^[ \t]*<div class="section-card">\s*\n[ \t]*<h2 id="hdr-highlights"',
        r'^[ \t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    **{
        f"T4-T4-L{n}.html": [
            r'^[ \t]*<!-- B100-READING-ANCHOR',
            r'^[ \t]*<div class="section-card">\s*\n[ \t]*<h2 id="hdr-highlights"',
            r'^[ \t]*<p class="mother-foreign-hint" id="stdMotherHint"',
        ]
        for n in range(2, 11)
    },
    "T4-T3-L2.html": [
        r'^[ \t]*<!-- B100-READING-ANCHOR',
        r'^[ \t]*<div class="section-card">\s*\n[ \t]*<h2 id="hdr-highlights"',
        r'^[ \t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T3-L3.html": [
        r'^[ \t]*<!-- B100-READING-ANCHOR',
        r'^[ \t]*<div class="section-card">\s*\n[ \t]*<h2 id="hdr-highlights"',
        r'^[ \t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T3-L4.html": [
        r'^[ \t]*<!-- B100-READING-ANCHOR',
        r'^[ \t]*<div class="section-card">\s*\n[ \t]*<h2 id="hdr-highlights"',
        r'^[ \t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T3-L5.html": [
        r'^[ \t]*<!-- B100-READING-ANCHOR',
        r'^[ \t]*<div class="section-card">\s*\n[ \t]*<h2 id="hdr-highlights"',
        r'^[ \t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T3-L6.html": [
        r'^[ \t]*<!-- B100-READING-ANCHOR',
        r'^[ \t]*<div class="section-card">\s*\n[ \t]*<h2 id="hdr-highlights"',
        r'^[ \t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T3-L7.html": [
        r'^[ \t]*<!-- B100-READING-ANCHOR',
        r'^[ \t]*<div class="section-card">\s*\n[ \t]*<h2 id="hdr-highlights"',
        r'^[ \t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T3-L8.html": [
        r'^[ \t]*<!-- B100-READING-ANCHOR',
        r'^[ \t]*<div class="section-card">\s*\n[ \t]*<h2 id="hdr-highlights"',
        r'^[ \t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T3-L9.html": [
        r'^[ \t]*<!-- B100-READING-ANCHOR',
        r'^[ \t]*<div class="section-card">\s*\n[ \t]*<h2 id="hdr-highlights"',
        r'^[ \t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    "T4-T3-L10.html": [
        r'^[ \t]*<!-- B100-READING-ANCHOR',
        r'^[ \t]*<div class="section-card">\s*\n[ \t]*<h2 id="hdr-highlights"',
        r'^[ \t]*<p class="mother-foreign-hint" id="stdMotherHint"',
    ],
    **{f"t4_{t}_landing.html": LANDING_ANCHOR for t in TRACKS},
}
DEFAULT_ANCHORS = [r'^[ \t]*<div class="card stack"[^>]*id="sec-coach">']

EN_RE = re.compile(r"\s*\{\{(.+?)\}\}")

TONES = [
    (("敬拜",), "tone-worship"),
    (("牧養", "張力", "卡點", "叮嚀", "界線", "辨別", "實用"), "tone-care"),
    (("經文", "脈絡", "思辨", "綱要", "教義"), "tone-word"),
    (("怎麼走", "小活動", "小行動", "帶組節奏"), "tone-walk"),
]

STYLE = """
<style>
.b100-reading{background:#fffdf7;border:2px solid #fcd34d;border-left:8px solid #1d4ed8;border-radius:16px;padding:0;margin:4px 0;color:#0f172a;box-shadow:0 4px 14px -6px rgba(15,23,42,.12);overflow-wrap:anywhere}
.b100-reading>summary{list-style:none;cursor:pointer;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:6px 12px;padding:14px 16px;font-weight:900;font-size:17px;color:#1e3a8a}
.b100-reading>summary::-webkit-details-marker{display:none}
.b100-reading>summary .b100r-meta{font-size:12.5px;font-weight:800;color:#92400e;background:#fef3c7;border:1px solid #fcd34d;border-radius:999px;padding:3px 10px}
.b100-reading>summary .b100r-meta::after{content:" · 點此收合 ▲"}
.b100-reading:not([open])>summary .b100r-meta::after{content:" · 點此展開 ▼"}
.b100r-body{padding:0 16px 16px;font-size:16px;line-height:1.9;font-weight:400;color:#1e293b;letter-spacing:.015em}
.b100r-tools{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 10px}
.b100r-tools button{font:inherit;font-size:13px;font-weight:800;padding:6px 12px;border-radius:10px;border:2px solid #93c5fd;background:#fff;color:#1d4ed8;cursor:pointer}
.b100r-tools button:hover{background:#eff6ff}
.b100r-body h2{margin:0 0 10px;font-size:20px;font-weight:900;color:#0f172a;line-height:1.35}
.b100r-sec{border-radius:14px;padding:14px 16px;margin:18px 0;border:1px solid #dbe4f0;background:#fff;box-shadow:0 1px 3px rgba(15,23,42,.05)}
.b100r-sec h3{margin:0 0 12px;font-size:17.5px;font-weight:900;line-height:1.45;padding:6px 10px;border-left:5px solid #1d4ed8;border-radius:6px;background:linear-gradient(90deg,#eff6ff,rgba(255,255,255,0));color:#1e3a8a}
.b100r-sec>h3+p{font-size:1.05em;font-weight:600;color:#0f172a}
.b100r-sec.tone-word{background:#f0f7ff;border-color:#bfdbfe}
.b100r-sec.tone-word h3{background:linear-gradient(90deg,#dbeafe,rgba(255,255,255,0))}
.b100r-sec.tone-walk{background:#ecfdf5;border-color:#a7f3d0}
.b100r-sec.tone-walk h3{border-left-color:#059669;color:#065f46;background:linear-gradient(90deg,#d1fae5,rgba(255,255,255,0))}
.b100r-sec.tone-care{background:#fff7ed;border-color:#fdba74}
.b100r-sec.tone-care h3{border-left-color:#ea580c;color:#9a3412;background:linear-gradient(90deg,#ffedd5,rgba(255,255,255,0))}
.b100r-sec.tone-worship{background:#f5f3ff;border-color:#c4b5fd}
.b100r-sec.tone-worship h3{border-left-color:#7c3aed;color:#5b21b6;background:linear-gradient(90deg,#ede9fe,rgba(255,255,255,0))}
.b100r-en{font-size:.72em;font-weight:500;color:#94a3b8;letter-spacing:.01em;margin-left:.4em;white-space:normal}
h2 .b100r-en,h3 .b100r-en,h4 .b100r-en{display:block;margin:2px 0 0;font-size:12.5px;font-weight:700}
.b100r-body p{margin:0 0 14px}
.b100r-body ul,.b100r-body ol{margin:0 0 10px;padding-left:1.4em}
.b100r-body li{margin:0 0 10px}
.b100r-body li::marker{color:#2563eb}
.b100r-body strong{color:#0f172a;font-weight:800;background:linear-gradient(transparent 62%,#fde68a 62%);padding:0 .08em}
.b100r-body h2 strong,.b100r-body h3 strong,.b100r-verse strong{background:none;padding:0}
.b100r-verse{margin:10px 0 16px;padding:12px 16px;border-radius:10px;background:#fef9c3;border-left:5px solid #ca8a04;font-size:1.04em;font-weight:800;line-height:1.8;color:#422006}
.b100-reading:not(.show-assets) .b100r-asset{display:none}
.b100r-tools button[aria-pressed="true"]{background:#fef3c7;border-color:#f59e0b;color:#92400e}
.b100r-asset{margin:10px 0 12px;padding:10px 14px;border-radius:12px;border:2px dashed #f59e0b;background:#fffbeb;color:#78350f;font-size:13.5px;line-height:1.65}
.b100r-asset .b100r-asset-k{font-weight:900;color:#b45309;margin:0 0 4px}
.b100r-asset p{margin:0 0 4px}
.b100r-asset.b100r-illus{border-color:#3b82f6;background:#eff6ff;color:#1e3a8a}
.b100r-asset.b100r-illus .b100r-asset-k{color:#1d4ed8}
.b100r-fig{margin:12px 0;text-align:center}
.b100r-fig img{max-width:100%;height:auto;border-radius:12px;border:2px solid #bfdbfe;background:#fff}
.b100r-fig figcaption{margin-top:6px;font-size:13.5px;font-weight:800;color:#1e3a8a}
.b100r-map{margin:12px 0 16px;overflow-x:auto;-webkit-overflow-scrolling:touch}
.b100r-map table{width:100%;border-collapse:collapse;font-size:13.5px;line-height:1.55}
.b100r-map th,.b100r-map td{border:1px solid #dbe4f0;padding:8px 10px;vertical-align:top;text-align:left}
.b100r-map th{background:#eff6ff;color:#1e3a8a;font-weight:800}
.b100r-map tr:nth-child(even) td{background:#f8fafc}
.b100r-map .map-band-father td:first-child{box-shadow:inset 4px 0 0 #f59e0b}
.b100r-map .map-band-son td:first-child{box-shadow:inset 4px 0 0 #3b82f6}
.b100r-map .map-band-spirit td:first-child{box-shadow:inset 4px 0 0 #8b5cf6}
.b100r-map .map-band-church td:first-child{box-shadow:inset 4px 0 0 #10b981}
.b100r-map .map-band-hope td:first-child{box-shadow:inset 4px 0 0 #eab308}
.b100r-map tr[id^="r"],.b100r-map tr[id^="hb"]{scroll-margin-top:72px}
.b100r-map-do,.b100r-map-warn{display:block;margin:4px 0 0;padding:6px 8px;border-radius:8px;font-size:13px;line-height:1.55}
.b100r-handbook-embed{margin:12px 0 20px}
.b100r-handbook-note{font-size:13.5px;line-height:1.65;color:#334155;background:#f8fafc;border:1px solid #e2e8f0;border-radius:12px;padding:10px 14px}
.b100r-handbook-nav{position:sticky;top:0;z-index:5;margin:0 0 14px;padding:10px 12px;border-radius:12px;border:1px solid #c4b5fd;background:linear-gradient(180deg,#f5f3ff,#fff);box-shadow:0 2px 10px rgba(15,23,42,.08)}
.b100r-hb-navlabel{font-size:12px;font-weight:900;color:#5b21b6;margin:0 0 6px}
.b100r-hb-navrow{display:flex;flex-wrap:wrap;gap:6px}
.b100r-hb-navpill{display:inline-block;font-size:12px;font-weight:800;padding:5px 10px;border-radius:999px;border:1px solid #a5b4fc;background:#eef2ff;color:#3730a3;text-decoration:none}
.b100r-hb-navpill:hover{background:#dbeafe}
.b100-handbook-fold{margin:12px 0 18px;border:2px solid #c7d2fe;border-radius:14px;background:#eef2ff;padding:8px 10px}
.b100-handbook-fold>summary{cursor:pointer;list-style:none;font-weight:900;font-size:15px;color:#312e81;padding:8px 6px}
.b100-handbook-fold>summary::-webkit-details-marker{display:none}
.b100r-handbook-details{margin:0 0 14px;border:1px solid #dbe4f0;border-radius:14px;background:#fff;overflow:hidden}
.b100r-handbook-details>summary{cursor:pointer;list-style:none;padding:12px 14px;font-weight:900;font-size:16px;color:#1e3a8a;background:linear-gradient(90deg,#eff6ff,#fff)}
.b100r-handbook-details>summary::-webkit-details-marker{display:none}
.b100r-handbook-body{padding:4px 12px 14px}
.b100r-map tr.map-zebra-0 td{background:#fff}
.b100r-map tr.map-zebra-1 td{background:#f1f5f9}
.b100r-ext-cell{font-size:12px;line-height:1.5;min-width:9em}
a.b100r-ext{display:inline-block;margin:1px 2px;padding:2px 7px;border-radius:999px;background:#ecfeff;border:1px solid #a5f3fc;color:#0e7490;font-weight:800;text-decoration:none;font-size:11.5px}
a.b100r-ext:hover{background:#cffafe}
.b100r-map-do{background:#ecfdf5;color:#065f46;border:1px solid #a7f3d0}
.b100r-map-warn{background:#fff7ed;color:#9a3412;border:1px solid #fdba74}
.b100r-map-meta{display:block;margin-top:6px;font-size:12px;font-weight:700;color:#64748b}
@media(max-width:600px){
.b100r-body{padding:0 12px 12px;font-size:15.5px;line-height:1.9}
.b100r-sec{padding:12px 13px;margin:14px 0}
.b100r-sec h3{font-size:16.5px}
.b100-reading>summary{padding:12px}
.b100r-map{overflow:visible}
.b100r-map table,.b100r-map thead,.b100r-map tbody,.b100r-map th,.b100r-map td,.b100r-map tr{display:block;width:100%;border:0}
.b100r-map thead{display:none}
.b100r-map tr{margin:0 0 12px;padding:12px 12px 10px;border:1px solid #dbe4f0;border-radius:12px;background:#fff;box-shadow:0 1px 3px rgba(15,23,42,.06)}
.b100r-map tr:nth-child(even) td{background:transparent}
.b100r-map .map-band-father{border-left:5px solid #f59e0b}
.b100r-map .map-band-son{border-left:5px solid #3b82f6}
.b100r-map .map-band-spirit{border-left:5px solid #8b5cf6}
.b100r-map .map-band-church{border-left:5px solid #10b981}
.b100r-map .map-band-hope{border-left:5px solid #eab308}
.b100r-map td{padding:2px 0;border:0}
.b100r-map td:first-child{font-size:15.5px;font-weight:900;color:#0f172a;margin-bottom:4px}
.b100r-map td:nth-child(n+4){font-size:12.5px;color:#64748b}
}
</style>"""

SCRIPT = """
<script>
(function(){
  var box=document.getElementById("sec-reading");if(!box)return;
  var btn=box.querySelector("[data-b100r-copy]"),src=document.getElementById("b100-reading-md");
  if(btn&&src){var label=btn.textContent;btn.addEventListener("click",function(){
    var t=src.textContent;
    function done(ok){btn.textContent=ok?"已複製 ✓":"複製失敗，請手動選取";setTimeout(function(){btn.textContent=label;},1600);}
    function fallback(){var ta=document.createElement("textarea");ta.value=t;ta.style.position="fixed";ta.style.opacity="0";document.body.appendChild(ta);ta.select();var ok=false;try{ok=document.execCommand("copy");}catch(e){}document.body.removeChild(ta);done(ok);}
    if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(t).then(function(){done(true);},fallback);}else{fallback();}
  });}
  var ab=box.querySelector("[data-b100r-assets]"),KEY="b100_reading_show_assets";
  if(ab){
    function setAssets(on){box.classList.toggle("show-assets",on);ab.setAttribute("aria-pressed",on?"true":"false");ab.textContent=on?"🖼 隱藏素材／插圖位":"🖼 顯示素材／插圖位（備課用）";}
    var saved=false;try{saved=localStorage.getItem(KEY)==="1";}catch(e){}
    setAssets(saved);
    ab.addEventListener("click",function(){var on=!box.classList.contains("show-assets");setAssets(on);try{localStorage.setItem(KEY,on?"1":"0");}catch(e){}});
  }
  window.addEventListener("load",function(){
    var bar=document.getElementById("self-check-bar");if(!bar)return;
    var n=box.querySelector(".b100r-body").textContent.replace(/\\s/g,"").length,ok=n>=300;
    var s=document.createElement("span");s.style.cssText="font-weight:800;color:"+(ok?"#047857":"#b91c1c");
    s.textContent=" · 課文 "+(ok?"✓ "+n+" 字":"✗ 未植入");bar.appendChild(s);
  });
})();
</script>"""


def split_front_matter(text: str) -> tuple[dict[str, str], str]:
    meta: dict[str, str] = {}
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            for line in text[3:end].strip().splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip()
            text = text[end + 4:].lstrip("\n")
    return meta, text


def inline(s: str) -> str:
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\*\w])\*(?!\s)(.+?)(?<!\s)\*(?![\*\w])", r"<em>\1</em>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    s = re.sub(r"\[(.+?)\]\((\S+?)\)", r'<a href="\2">\1</a>', s)
    s = EN_RE.sub(r'<small class="b100r-en" lang="en">\1</small>', s)
    return s


def tone_for(heading: str) -> str:
    for keys, tone in TONES:
        if any(k in heading for k in keys):
            return tone
    return "tone-plain"


def render_quote(lines: list[str]) -> str:
    if lines and "預留位" in lines[0]:
        illus = "解說性圖片" in lines[0]
        icon = "🧭" if illus else "🖼"
        cls = "b100r-asset b100r-illus" if illus else "b100r-asset"
        rows = [f'<p class="b100r-asset-k">{icon} {inline(lines[0].strip("[]"))}</p>']
        for ln in lines[1:]:
            if "：" in ln:
                k, v = ln.split("：", 1)
                rows.append(f"<p><strong>{inline(k)}：</strong>{inline(v)}</p>")
            else:
                rows.append(f"<p>{inline(ln)}</p>")
        return f'<div class="{cls}" role="note">' + "".join(rows) + "</div>"
    return '<blockquote class="b100r-verse">' + "<br>".join(inline(x) for x in lines) + "</blockquote>"


def _map_band(cell0: str) -> str:
    m = re.search(r"R(\d+)", cell0)
    if m:
        n = int(m.group(1))
        if n <= 3:
            return "map-band-father"
        if n <= 12:
            return "map-band-son"
        if n == 13:
            return "map-band-spirit"
        if n <= 16:
            return "map-band-church"
        return "map-band-hope"
    if any(k in cell0 for k in ("父", "Father")):
        return "map-band-father"
    if any(k in cell0 for k in ("子", "Son")):
        return "map-band-son"
    if any(k in cell0 for k in ("靈", "Spirit")):
        return "map-band-spirit"
    if any(k in cell0 for k in ("教會", "Church")):
        return "map-band-church"
    if any(k in cell0 for k in ("盼望", "Hope")):
        return "map-band-hope"
    return ""


def _split_table_row(line: str) -> list[str]:
    raw = line.strip().strip("|")
    return [c.strip() for c in raw.split("|")]


def _is_table_sep(line: str) -> bool:
    cells = _split_table_row(line)
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", c or "-") for c in cells)


def _render_md_table(rows: list[str]) -> str:
    body_rows = [r for r in rows if not _is_table_sep(r)]
    if len(body_rows) < 2:
        return ""
    heads = _split_table_row(body_rows[0])
    thead = "<thead><tr>" + "".join(f"<th>{inline(h)}</th>" for h in heads) + "</tr></thead>"
    trs: list[str] = []
    for r in body_rows[1:]:
        cells = _split_table_row(r)
        while len(cells) < len(heads):
            cells.append("")
        band = _map_band(cells[0] if cells else "")
        cls = f' class="{band}"' if band else ""
        rid_m = re.search(r"\bR(\d+)\b", cells[0] if cells else "", re.I)
        rid = f' id="r{int(rid_m.group(1))}"' if rid_m else ""
        tds = "".join(f"<td>{inline(c)}</td>" for c in cells[: len(heads)])
        trs.append(f"<tr{rid}{cls}>{tds}</tr>")
    return f'<div class="b100r-map"><table>{thead}<tbody>{"".join(trs)}</tbody></table></div>'


_HANDBOOK_MARKERS = {
    "<!-- B100-HANDBOOK-FULL -->": "docs/curriculum/t3/_handbook_embed_full.html",
    "<!-- B100-HANDBOOK-PRACTICE -->": "docs/curriculum/t3/_handbook_embed_practice.html",
}


def md_to_html(md: str) -> str:
    out: list[str] = []
    para: list[str] = []
    items: list[tuple[str, list[str]]] = []
    list_tag = ""
    quote: list[str] = []
    table_rows: list[str] = []
    in_sec = False

    def render_item(text: str, children: list[str]) -> str:
        sub = "<ul>" + "".join(f"<li>{inline(c)}</li>" for c in children) + "</ul>" if children else ""
        return f"<li>{inline(text)}{sub}</li>"

    def flush_table() -> None:
        if table_rows:
            html_tbl = _render_md_table(table_rows)
            if html_tbl:
                out.append(html_tbl)
            table_rows.clear()

    def flush() -> None:
        nonlocal list_tag
        flush_table()
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para.clear()
        if items:
            out.append(f"<{list_tag}>" + "".join(render_item(t, c) for t, c in items) + f"</{list_tag}>")
            items.clear()
            list_tag = ""
        if quote:
            out.append(render_quote(quote))
            quote.clear()

    for raw in md.splitlines():
        line = raw.strip()
        if not line:
            flush()
            continue
        if line in _HANDBOOK_MARKERS:
            flush()
            embed = ROOT / _HANDBOOK_MARKERS[line]
            if embed.exists():
                out.append(embed.read_text(encoding="utf-8"))
            else:
                out.append(f'<p class="b100r-handbook-note">（缺少嵌入檔 {embed.name}，請先跑 scripts/build_t3_handbook_embed.py）</p>')
            continue
        if line.startswith("|") and "|" in line[1:]:
            if para or items or quote:
                flush()
            table_rows.append(line)
            continue
        if table_rows:
            flush_table()
        li = re.match(r"^(\s*)([-*]|\d+\.) (.*)$", raw)
        if li:
            indent = len(li.group(1).expandtabs(4))
            text = li.group(3).strip()
            if indent >= 2 and items:
                items[-1][1].append(text)
                continue
            tag = "ol" if li.group(2)[0].isdigit() else "ul"
            if para or quote or (list_tag and list_tag != tag):
                flush()
            list_tag = tag
            items.append((text, []))
            continue
        if line.startswith("## "):
            flush()
            if in_sec:
                out.append("</section>")
            head = line[3:].strip()
            out.append(f'<section class="b100r-sec {tone_for(head)}"><h3>{inline(head)}</h3>')
            in_sec = True
        elif line.startswith("### "):
            flush()
            out.append(f"<h4>{inline(line[4:].strip())}</h4>")
        elif line.startswith("# "):
            flush()
            out.append(f"<h2>{inline(line[2:].strip())}</h2>")
        elif re.match(r"^!\[.*?\]\(\S+?\)$", line):
            flush()
            alt, src = re.match(r"^!\[(.*?)\]\((\S+?)\)$", line).groups()
            cap = f"<figcaption>{inline(alt)}</figcaption>" if alt else ""
            out.append(
                f'<figure class="b100r-fig"><img src="{html.escape(src)}" alt="{html.escape(alt)}" loading="lazy">{cap}</figure>'
            )
        elif line.startswith(">"):
            if para or items:
                flush()
            quote.append(line.lstrip(">").strip())
        else:
            if items or quote:
                flush()
            para.append(line)
    flush()
    if in_sec:
        out.append("</section>")
    return "\n".join(out)


def tool_cmd(src: Path) -> str:
    return f"scripts/inject_curriculum_reading.py --track {src.parent.name}"


def count_chars(md: str) -> int:
    return len(re.sub(r"[\s#>*`\-\[\]()|]", "", EN_RE.sub("", md)))


def build_block(src: Path, body_md: str, target_name: str = "") -> str:
    n = count_chars(body_md)
    minutes = max(1, math.ceil(n / 400))
    rel = src.relative_to(ROOT).as_posix()
    raw = body_md.replace("</script", "<\\/script")
    asset_btn = (
        '<button type="button" data-b100r-assets aria-pressed="false">🖼 顯示素材／插圖位（備課用）</button>'
        if "預留位" in body_md
        else ""
    )
    # 柱導覽 landing：預設收合；單課維持 open
    is_landing = "landing" in (target_name or "").lower()
    open_attr = "" if is_landing else " open"
    summary_zh = "📖 本柱導讀長文" if is_landing else "📖 完整課文（靜心讀）"
    summary_en = "Pillar Reading" if is_landing else "Full Lesson Text"
    return (
        f"{MARK_START} 由 {rel} 經 {tool_cmd(src)} 產生；請改 .md 再重跑，勿直接改此區 -->\n"
        f"{STYLE}\n"
        f'<details class="b100-reading" id="sec-reading"{open_attr}>\n'
        f'<summary><span>{summary_zh}<small class="b100r-en" lang="en">{summary_en}</small></span><span class="b100r-meta">約 {n} 字 · 約 {minutes} 分鐘</span></summary>\n'
        f'<div class="b100r-body">\n'
        f'<div class="b100r-tools"><button type="button" data-b100r-copy>📋 複製 Markdown 原稿</button>{asset_btn}</div>\n'
        f"{md_to_html(body_md)}\n"
        f"</div>\n</details>\n"
        f'<script type="text/markdown" id="b100-reading-md">\n{raw}</script>'
        f"{SCRIPT}\n"
        f"{MARK_END}\n"
    )


TABS_SCRIPT = """
<script>
window.addEventListener("load",function(){
  var bar=document.getElementById("self-check-bar");if(!bar)return;
  var n=document.querySelectorAll("template[id^='b100-tab-']").length;
  var s=document.createElement("span");s.style.cssText="font-weight:800;color:#047857";
  s.textContent=" · 分頁正文 ✓ "+n;bar.appendChild(s);
});
</script>"""


def build_tabs_block(tabs: list[tuple[str, Path, str]]) -> str:
    rels = "、".join(src.relative_to(ROOT).as_posix() for _, src, _ in tabs)
    tpls = "".join(
        f'<template id="b100-tab-{tab}"><div class="b100r-body b100-tabtext">\n{md_to_html(body)}\n</div></template>\n'
        for tab, _, body in tabs
    )
    return (
        f"{TABS_START} 由 {rels} 經 {tool_cmd(tabs[0][1])} 產生；請改 .md 再重跑，勿直接改此區 -->\n"
        f"{STYLE}\n"
        "<style>.b100-tabtext{padding:4px 0 6px;color:#0f172a;overflow-wrap:anywhere}</style>\n"
        f"{tpls}"
        f"{TABS_SCRIPT}\n"
        f"{TABS_END}\n"
    )


def insert_at(page: str, block: str, patterns: list[str], target_name: str) -> str:
    for pat in patterns:
        m = re.search(pat, page, re.M)
        if m:
            return page[: m.start()] + block + page[m.start():]
    raise SystemExit(f"找不到插入點：{target_name}（請在 ANCHORS 補規則）")


def apply_block(page: str, block: str, target_name: str) -> str:
    page = BLOCK_RE.sub("", page)
    return insert_at(page, block, ANCHORS.get(target_name, DEFAULT_ANCHORS), target_name)


def apply_tabs(page: str, tabs: list[tuple[str, Path, str]], target_name: str) -> str:
    page = TABS_RE.sub("", page)
    if not tabs:
        return page
    return insert_at(page, build_tabs_block(tabs), [TABS_ANCHOR], target_name)


def sources(src_dir: Path) -> dict[Path, dict]:
    groups: dict[Path, dict] = {}
    for src in sorted(src_dir.glob("*.md")):
        meta, body = split_front_matter(src.read_text(encoding="utf-8"))
        if not meta.get("target"):
            continue
        g = groups.setdefault(ROOT / meta["target"], {"reading": None, "tabs": []})
        tab = meta.get("tab")
        if tab:
            if tab not in TAB_ORDER:
                raise SystemExit(f"{src.name}：tab 只能是 {'/'.join(TAB_ORDER)}")
            g["tabs"].append((tab, src, body))
        else:
            g["reading"] = (src, body)
    for g in groups.values():
        g["tabs"].sort(key=lambda t: TAB_ORDER.index(t[0]))
    return groups


def _lesson_tool_row_count(body: str) -> int | None:
    """本課工具小卡：回傳資料列數；無此區塊則 None。"""
    m = re.search(r"##[^\n]*本課工具[\s\S]*?(?=\n## |\Z)", body)
    if not m:
        return None
    rows = [ln for ln in m.group(0).splitlines() if ln.startswith("|") and not _is_table_sep(ln)]
    return max(0, len(rows) - 1) if rows else 0


def inject_all(check: bool = False, track: str = "t1") -> int:
    src_dir = CURRICULUM / track
    if not src_dir.is_dir():
        print(f"- {track}：尚無母稿資料夾 {src_dir.relative_to(ROOT).as_posix()}，略過")
        return 0
    stale = 0
    for target, g in sources(src_dir).items():
        rel = target.relative_to(ROOT).as_posix()
        if not target.exists():
            print(f"✗ 目標不存在：{rel}")
            stale += 1
            continue
        for tab, src, body in g["tabs"]:
            n = _lesson_tool_row_count(body)
            if n is not None and n > 5:
                print(f"✗ {src.name}：本課工具列數 {n} > 5")
                stale += 1
        page = target.read_text(encoding="utf-8")
        new = page
        if g["reading"]:
            src, body = g["reading"]
            new = apply_block(new, build_block(src, body, target.name), target.name)
        new = apply_tabs(new, g["tabs"], target.name)
        names = ([g["reading"][0].name] if g["reading"] else []) + [s.name for _, s, _ in g["tabs"]]
        if new == page:
            print(f"= {rel}（已同步）")
        elif check:
            print(f"✗ {rel} 與 {'、'.join(names)} 不同步")
            stale += 1
        else:
            target.write_text(new, encoding="utf-8")
            print(f"✓ {rel} ← {'、'.join(names)}")
    return stale


def main(argv: list[str] | None = None, default_track: str = "t1") -> int:
    ap = argparse.ArgumentParser(description="母稿 .md → 四寶課頁（B100-READING / B100-TABS）")
    ap.add_argument("--track", choices=[*TRACKS, "all"], default=default_track)
    ap.add_argument("--check", action="store_true", help="只檢查，不寫檔；不同步則 exit 1")
    args = ap.parse_args(argv)
    tracks = TRACKS if args.track == "all" else (args.track,)
    stale = sum(inject_all(check=args.check, track=t) for t in tracks)
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main())

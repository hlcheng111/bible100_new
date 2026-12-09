# -*- coding: utf-8 -*-
"""Dramatic SVG coaches for T1 L2–L6 (316-like: scene changes per step)."""
from __future__ import annotations

# Each scene: svg_html (static markup with ids), js_apply (function body using `i` step index)


def scene_l2() -> tuple[str, str]:
    svg = r"""
<svg viewBox="0 0 640 280" class="ix-svg" aria-label="罪與悔改走位圖">
  <defs>
    <linearGradient id="gTop" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#dbeafe"/><stop offset="100%" stop-color="#bfdbfe"/></linearGradient>
    <linearGradient id="gBot" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#fecaca"/><stop offset="100%" stop-color="#fee2e2"/></linearGradient>
  </defs>
  <rect x="12" y="12" width="616" height="100" rx="14" fill="url(#gTop)" stroke="#93c5fd"/>
  <text x="320" y="34" text-anchor="middle" font-size="15" font-weight="800" fill="#1e3a8a">本課形狀：上下兩層（下沉／轉向）</text>
  <text x="320" y="54" text-anchor="middle" font-size="18" font-weight="900" fill="#1e40af">上部：與神同在</text>
  <rect x="12" y="168" width="616" height="100" rx="14" fill="url(#gBot)" stroke="#fca5a5"/>
  <text x="320" y="255" text-anchor="middle" font-size="18" font-weight="900" fill="#991b1b">下部：隔離 · 無法自救</text>
  <path id="sc-chasm" d="M40 145 L120 130 L220 155 L320 128 L420 158 L520 132 L600 148" fill="none" stroke="#dc2626" stroke-width="4" opacity="0.25"/>
  <text id="sc-chasm-lab" x="320" y="152" text-anchor="middle" font-size="18" font-weight="900" fill="#991b1b" opacity="0.4">罪的鴻溝</text>
  <g id="sc-god" transform="translate(160,70)">
    <circle r="28" fill="#1d4ed8" stroke="#fbbf24" stroke-width="3"/>
    <text y="6" text-anchor="middle" fill="#fff" font-size="16" font-weight="900">神</text>
  </g>
  <g id="sc-man" transform="translate(280,70)">
    <circle r="26" fill="#0d9488" stroke="#99f6e4" stroke-width="3"/>
    <text y="6" text-anchor="middle" fill="#fff" font-size="16" font-weight="900">人</text>
    <g id="sc-sin" opacity="0" transform="translate(0,36)">
      <rect x="-22" y="0" width="44" height="22" rx="4" fill="#7f1d1d"/>
      <text x="0" y="17" text-anchor="middle" fill="#fff" font-size="14" font-weight="800">罪書</text>
    </g>
  </g>
  <g id="sc-arrows" opacity="0">
    <path d="M200 220 L200 185" stroke="#ea580c" stroke-width="3" marker-end="url(#arr)"/>
    <text x="200" y="240" text-anchor="middle" font-size="14" font-weight="800" fill="#9a3412">自救✕</text>
  </g>
  <defs><marker id="arr" markerWidth="7" markerHeight="7" refX="5" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6Z" fill="#ea580c"/></marker></defs>
  <g id="sc-turn" opacity="0">
    <path d="M260 200 Q320 160 380 70" fill="none" stroke="#059669" stroke-width="3.5" stroke-dasharray="6 4"/>
    <text x="360" y="120" font-size="16" font-weight="900" fill="#047857">轉向！</text>
  </g>
</svg>"""
    js = r"""
  var man=document.getElementById('sc-man');
  var sin=document.getElementById('sc-sin');
  var ch=document.getElementById('sc-chasm');
  var cl=document.getElementById('sc-chasm-lab');
  var ar=document.getElementById('sc-arrows');
  var tu=document.getElementById('sc-turn');
  // i: 0同在 1下沉 2工價 3撞壁 4轉向 5指向十架
  var pos=[[280,70],[200,210],[120,210],[240,210],[300,90],[340,70]];
  var p=pos[Math.min(i,pos.length-1)];
  man.setAttribute('transform','translate('+p[0]+','+p[1]+')');
  sin.setAttribute('opacity', (i>=1&&i<=3)?1:0);
  ch.setAttribute('opacity', i>=1?1:0.25);
  cl.setAttribute('opacity', i>=1?1:0.35);
  ar.setAttribute('opacity', i===3?1:0);
  tu.setAttribute('opacity', i>=4?1:0);
"""
    return svg, js


def scene_l3() -> tuple[str, str]:
    svg = r"""
<svg viewBox="0 0 640 280" class="ix-svg" aria-label="十架橋走位圖">
  <rect x="12" y="12" width="616" height="256" rx="16" fill="#0f172a"/>
  <text x="320" y="32" text-anchor="middle" fill="#93c5fd" font-size="14" font-weight="700">本課形狀：暗場＋十架橋（左右岸）</text>
  <text x="320" y="54" text-anchor="middle" fill="#fde68a" font-size="18" font-weight="900">獨生子賜下 · 十架成橋</text>
  <path id="sc-gap" d="M80 160 L560 160" stroke="#64748b" stroke-width="2" stroke-dasharray="4 6" opacity="0.5"/>
  <text id="sc-gap-lab" x="320" y="150" text-anchor="middle" fill="#94a3b8" font-size="15">鴻溝（人過不去）</text>
  <g id="sc-god" transform="translate(120,200)"><circle r="32" fill="#1d4ed8"/><text y="7" text-anchor="middle" fill="#fff" font-size="16" font-weight="900">神</text></g>
  <g id="sc-man" transform="translate(520,200)"><circle r="30" fill="#0d9488"/><text y="7" text-anchor="middle" fill="#fff" font-size="16" font-weight="900">人</text></g>
  <g id="sc-cross" opacity="0.2">
    <circle cx="320" cy="150" r="58" fill="#fbbf24" opacity="0.28"/>
    <rect x="304" y="78" width="32" height="144" rx="6" fill="#ef4444"/>
    <rect x="255" y="128" width="130" height="28" rx="6" fill="#ef4444"/>
    <text x="320" y="148" text-anchor="middle" fill="#fff" font-size="16" font-weight="900">十架</text>
  </g>
  <text id="sc-gift" x="320" y="58" text-anchor="middle" fill="#fde68a" font-size="18" font-weight="900" opacity="0">賜下獨生子</text>
  <text id="sc-msg" x="320" y="255" text-anchor="middle" fill="#e2e8f0" font-size="16" font-weight="800">不是我爬回去——是祂下來接我</text>
</svg>"""
    js = r"""
  var cross=document.getElementById('sc-cross');
  var gift=document.getElementById('sc-gift');
  var gap=document.getElementById('sc-gap-lab');
  var god=document.getElementById('sc-god');
  var man=document.getElementById('sc-man');
  // 0隔離 1十架 2橋接 3恩典 4邀請
  cross.setAttribute('opacity', i===0?0.15: i===1?0.55:1);
  gift.setAttribute('opacity', i>=1?1:0);
  gap.textContent = i>=2 ? '橋接：唯一的路' : '鴻溝（人過不去）';
  gap.setAttribute('fill', i>=2?'#86efac':'#94a3b8');
  if(i>=2){ god.setAttribute('transform','translate(260,160)'); man.setAttribute('transform','translate(380,160)'); }
  else { god.setAttribute('transform','translate(120,200)'); man.setAttribute('transform','translate(520,200)'); }
"""
    return svg, js


def scene_l4() -> tuple[str, str]:
    svg = r"""
<svg viewBox="0 0 640 280" class="ix-svg" aria-label="相信投靠門卡圖">
  <rect x="12" y="12" width="280" height="256" rx="16" fill="#f1f5f9" stroke="#94a3b8"/>
  <text x="152" y="28" text-anchor="middle" font-size="13" font-weight="800" fill="#94a3b8">本課形狀：左門右圈</text>
  <text x="152" y="50" text-anchor="middle" font-size="17" font-weight="900" fill="#64748b">門外：只是知道</text>
  <g id="sc-out" opacity="1">
    <rect x="60" y="80" width="180" height="70" rx="12" fill="#fff" stroke="#cbd5e1"/>
    <text x="150" y="120" text-anchor="middle" font-size="16" font-weight="700">聽過故事</text>
  </g>
  <circle id="sc-life" cx="460" cy="140" r="100" fill="#ecfdf5" stroke="#047857" stroke-width="6" opacity="0.35"/>
  <text x="460" y="128" text-anchor="middle" font-size="20" font-weight="900" fill="#047857">生命圈</text>
  <text x="460" y="156" text-anchor="middle" font-size="14" font-weight="700" fill="#065f46">不至滅亡 · 反得永生</text>
  <g id="sc-hand" opacity="0.3" transform="translate(460,210)">
    <path d="M-28,0 L-28,-18 L-10,-18 L-10,-28 L5,-28 L5,-18 L18,-18 L18,8 C18,18 8,24 0,24 C-12,24 -28,16 -28,0Z" fill="#fef08a" stroke="#ca8a04"/>
    <text y="42" text-anchor="middle" font-size="14" font-weight="800" fill="#854d0e">敞開領受</text>
  </g>
  <text id="sc-gate" x="320" y="270" text-anchor="middle" font-size="17" font-weight="800" fill="#1e293b">知道 ≠ 相信投靠</text>
</svg>"""
    js = r"""
  var life=document.getElementById('sc-life');
  var hand=document.getElementById('sc-hand');
  var gate=document.getElementById('sc-gate');
  var out=document.getElementById('sc-out');
  // steps emphasize entering by faith
  var inLife = i>=2;
  life.setAttribute('opacity', inLife?1:0.35);
  hand.setAttribute('opacity', i>=3?1:0.3);
  out.setAttribute('opacity', inLife?0.35:1);
  gate.textContent = inLife ? '因信進入：投靠祂' : '門卡：知道故事還在門外';
"""
    return svg, js


def scene_l5() -> tuple[str, str]:
    svg = r"""
<svg viewBox="0 0 720 340" class="ix-svg" aria-label="佈道四節拍牌匾">
  <rect x="8" y="8" width="704" height="324" rx="20" fill="#1e3a8a"/>
  <text x="360" y="40" text-anchor="middle" fill="#fde68a" font-size="22" font-weight="900">本課＝四張「方牌」（不是圓圈四拍）</text>
  <text x="360" y="64" text-anchor="middle" fill="#93c5fd" font-size="14" font-weight="700">形狀：方塊牌匾 · 用途：串講一套</text>
  <g id="sc-k0"><rect x="28" y="84" width="150" height="150" rx="12" fill="#dbeafe" stroke="#fbbf24" stroke-width="5"/><text x="103" y="155" text-anchor="middle" font-size="42" font-weight="900" fill="#1d4ed8">愛</text><text x="103" y="195" text-anchor="middle" font-size="16" font-weight="800" fill="#1e3a8a">開場</text></g>
  <g id="sc-k1"><rect x="198" y="84" width="150" height="150" rx="12" fill="#fff" stroke="#94a3b8" stroke-width="3"/><text x="273" y="155" text-anchor="middle" font-size="36" font-weight="900" fill="#334155">賜下</text><text x="273" y="195" text-anchor="middle" font-size="16" font-weight="800" fill="#64748b">十架</text></g>
  <g id="sc-k2"><rect x="368" y="84" width="150" height="150" rx="12" fill="#fff" stroke="#94a3b8" stroke-width="3"/><text x="443" y="155" text-anchor="middle" font-size="42" font-weight="900" fill="#334155">信</text><text x="443" y="195" text-anchor="middle" font-size="16" font-weight="800" fill="#64748b">投靠</text></g>
  <g id="sc-k3"><rect x="538" y="84" width="150" height="150" rx="12" fill="#fff" stroke="#94a3b8" stroke-width="3"/><text x="613" y="155" text-anchor="middle" font-size="34" font-weight="900" fill="#334155">永生</text><text x="613" y="195" text-anchor="middle" font-size="16" font-weight="800" fill="#64748b">收束</text></g>
  <text id="sc-flow" x="360" y="275" text-anchor="middle" fill="#e2e8f0" font-size="17" font-weight="800">開場 → 罪 → 十架 → 信 → 邀請（只練一套）</text>
  <text id="sc-verse" x="360" y="308" text-anchor="middle" fill="#fde68a" font-size="15" font-weight="700">神愛世人……反得永生（約 3:16）</text>
</svg>"""
    js = r"""
  for (var k=0;k<4;k++){
    var g=document.getElementById('sc-k'+k);
    if(!g) continue;
    var r=g.querySelector('rect');
    var on=(k===Math.min(i,3)) || (i>=4 && k<=3 && i!==5);
    if(i>=4) on=true;
    if(i===5) on=(k===i%4);
    r.setAttribute('stroke', on?'#fbbf24':'#94a3b8');
    r.setAttribute('stroke-width', on?'4':'2');
    r.setAttribute('fill', on?'#fef3c7':'#fff');
  }
  var flow=document.getElementById('sc-flow');
  var msgs=['先對準「愛」開場','帶到「賜下」十架','邀請「信」投靠','收在「永生」確據','串講全套 5 分鐘','兩兩互教：你會了嗎？'];
  flow.textContent=msgs[Math.min(i,msgs.length-1)];
"""
    return svg, js


def scene_l6() -> tuple[str, str]:
    svg = r"""
<svg viewBox="0 0 760 360" class="ix-svg" aria-label="新生活四拍走位圖">
  <defs>
    <linearGradient id="pathG" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#93c5fd"/><stop offset="100%" stop-color="#6ee7b7"/>
    </linearGradient>
  </defs>
  <rect x="6" y="6" width="748" height="348" rx="22" fill="#ecfdf5" stroke="#6ee7b7" stroke-width="3"/>
  <text x="380" y="40" text-anchor="middle" font-size="22" font-weight="900" fill="#065f46">本課＝四個「大圓」（不是 L5 方牌）</text>
  <text id="sc-hint" x="380" y="70" text-anchor="middle" font-size="16" font-weight="800" fill="#115e59">形狀：圓圈舉手 · 用途：生活四拍</text>
  <path d="M90 185 H670" stroke="url(#pathG)" stroke-width="16" stroke-linecap="round" opacity="0.5"/>
  <g id="sc-b0" class="beat">
    <circle cx="130" cy="185" r="62" fill="#dbeafe" stroke="#1d4ed8" stroke-width="6"/>
    <text x="130" y="175" text-anchor="middle" font-size="34" font-weight="900" fill="#1d4ed8">1</text>
    <text x="130" y="205" text-anchor="middle" font-size="18" font-weight="900" fill="#1e3a8a">讀經</text>
    <text x="130" y="270" text-anchor="middle" font-size="15" font-weight="800" fill="#334155">舉一指</text>
  </g>
  <g id="sc-b1" class="beat">
    <circle cx="300" cy="185" r="62" fill="#fff" stroke="#94a3b8" stroke-width="4"/>
    <text x="300" y="175" text-anchor="middle" font-size="34" font-weight="900" fill="#334155">2</text>
    <text x="300" y="205" text-anchor="middle" font-size="18" font-weight="900" fill="#334155">禱告</text>
    <text x="300" y="270" text-anchor="middle" font-size="15" font-weight="800" fill="#334155">舉二指</text>
  </g>
  <g id="sc-b2" class="beat">
    <circle cx="470" cy="185" r="62" fill="#fff" stroke="#94a3b8" stroke-width="4"/>
    <text x="470" y="175" text-anchor="middle" font-size="34" font-weight="900" fill="#334155">3</text>
    <text x="470" y="205" text-anchor="middle" font-size="18" font-weight="900" fill="#334155">團契</text>
    <text x="470" y="270" text-anchor="middle" font-size="15" font-weight="800" fill="#334155">舉三指</text>
  </g>
  <g id="sc-b3" class="beat">
    <circle cx="640" cy="185" r="62" fill="#fff" stroke="#94a3b8" stroke-width="4"/>
    <text x="640" y="172" text-anchor="middle" font-size="30" font-weight="900" fill="#334155">4</text>
    <text x="640" y="200" text-anchor="middle" font-size="16" font-weight="900" fill="#334155">帶一人</text>
    <text x="640" y="270" text-anchor="middle" font-size="14" font-weight="800" fill="#334155">溫柔說名字</text>
  </g>
  <g id="sc-hand" transform="translate(40,310)">
    <text id="sc-fingers" font-size="40" font-weight="900" fill="#0f766e">☝️</text>
  </g>
  <g id="sc-t2" opacity="0.4">
    <rect x="560" y="300" width="170" height="40" rx="12" fill="#1d4ed8"/>
    <text x="645" y="326" text-anchor="middle" fill="#fff" font-size="16" font-weight="900">下一站 T2 →</text>
  </g>
</svg>"""
    js = r"""
  var colors=['#1d4ed8','#7c3aed','#059669','#b45309'];
  var fills=['#dbeafe','#ede9fe','#d1fae5','#ffedd5'];
  var fingers=['☝️','✌️','🤟','✋＋一人'];
  var hints=['複習：福音仍是根基','舉一指：天天讀神話語','舉二指：跟天父說話','舉三指：與同伴同行','第四拍：溫柔關心一個人（不是說教）','向前：進 T2 主禱文柱'];
  for(var k=0;k<4;k++){
    var g=document.getElementById('sc-b'+k);
    if(!g) continue;
    var c=g.querySelector('circle');
    if(i===0){ c.setAttribute('stroke','#94a3b8'); c.setAttribute('stroke-width','4'); c.setAttribute('fill','#fff'); }
    else if(i>=1 && i<=4){
      var on=(k===i-1);
      c.setAttribute('stroke', on?colors[k]:'#94a3b8');
      c.setAttribute('stroke-width', on?'8':'4');
      c.setAttribute('fill', on?fills[k]:'#fff');
    } else {
      c.setAttribute('stroke', colors[k]); c.setAttribute('stroke-width','6'); c.setAttribute('fill', fills[k]);
    }
  }
  var fi=document.getElementById('sc-fingers');
  if(i>=1 && i<=4) fi.textContent=fingers[i-1];
  else if(i===5) fi.textContent='🙏→T2';
  else fi.textContent='✋';
  document.getElementById('sc-hint').textContent=hints[Math.min(i,hints.length-1)];
  document.getElementById('sc-t2').setAttribute('opacity', i===5?1:0.4);
"""
    return svg, js


SCENES = {
    "T4-T1-L2": scene_l2,
    "T4-T1-L3": scene_l3,
    "T4-T1-L4": scene_l4,
    "T4-T1-L5": scene_l5,
    "T4-T1-L6": scene_l6,
}


def get_scene(uid: str) -> tuple[str, str]:
    fn = SCENES.get(uid)
    if not fn:
        return "<svg class='ix-svg' viewBox='0 0 640 120'></svg>", ""
    return fn()

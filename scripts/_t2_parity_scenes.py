# -*- coding: utf-8 -*-
"""Dramatic SVG coaches for T2 L1–L10 (distinct shapes; not T1 clones)."""
from __future__ import annotations


def scene_l1() -> tuple[str, str]:
    """全劇四區＋稱父。"""
    svg = r"""
<svg viewBox="0 0 760 360" class="ix-svg" aria-label="主禱文全劇四區圖">
  <rect x="8" y="8" width="744" height="344" rx="20" fill="#ecfdf5" stroke="#059669" stroke-width="3"/>
  <text x="380" y="40" text-anchor="middle" font-size="20" font-weight="900" fill="#065f46">本課形狀：四區地圖＋稱父三拍</text>
  <text id="sc-hint" x="380" y="68" text-anchor="middle" font-size="15" font-weight="800" fill="#047857">A 全劇：先稱「我們在天上的父」</text>
  <g id="sc-z0"><rect x="40" y="100" width="150" height="120" rx="16" fill="#a7f3d0" stroke="#059669" stroke-width="5"/><text x="115" y="150" text-anchor="middle" font-size="22" font-weight="900" fill="#065f46">1 父</text><text x="115" y="180" text-anchor="middle" font-size="13" font-weight="700">我們／天上／父</text></g>
  <g id="sc-z1"><rect x="210" y="100" width="150" height="120" rx="16" fill="#fff" stroke="#94a3b8" stroke-width="3"/><text x="285" y="150" text-anchor="middle" font-size="22" font-weight="900" fill="#334155">2 願</text><text x="285" y="180" text-anchor="middle" font-size="12" font-weight="700">尊名／國度／旨意</text></g>
  <g id="sc-z2"><rect x="380" y="100" width="150" height="120" rx="16" fill="#fff" stroke="#94a3b8" stroke-width="3"/><text x="455" y="150" text-anchor="middle" font-size="22" font-weight="900" fill="#334155">4 求</text><text x="455" y="180" text-anchor="middle" font-size="11" font-weight="700">飲食／免債／試探／兇惡</text></g>
  <g id="sc-z3"><rect x="550" y="100" width="150" height="120" rx="16" fill="#fff" stroke="#94a3b8" stroke-width="3"/><text x="625" y="150" text-anchor="middle" font-size="22" font-weight="900" fill="#334155">4 頌</text><text x="625" y="180" text-anchor="middle" font-size="12" font-weight="700">國・權・榮</text></g>
  <text id="sc-father" x="380" y="270" text-anchor="middle" font-size="18" font-weight="900" fill="#1d4ed8">按胸 → 指天 → 雙手向天</text>
  <text id="sc-msg" x="380" y="310" text-anchor="middle" font-size="15" font-weight="800" fill="#9a3412">先建骨架；細節在 L2–L10</text>
</svg>"""
    js = r"""
  var hints=['第1步：稱父','第2步：尊名','第3步：國度','第4步：旨意','第5步：飲食','第6步：免債','第7步：試探','第8步：兇惡','第9步：頌讚','第10步：阿們'];
  var msgs=['位置① 父的廳','位置② 三願室','位置② 三願室','位置② 三願室','位置③ 四求室','位置③ 四求室','位置③ 四求室','位置③ 四求室','位置④ 頌讚門廊','四位置中間'];
  var zones=[0,1,1,1,2,2,2,2,3,0];
  for(var k=0;k<4;k++){
    var r=document.getElementById('sc-z'+k).querySelector('rect');
    var z=zones[Math.min(i,zones.length-1)];
    var on=(k===z)||(i===9);
    r.setAttribute('stroke', on?'#059669':'#94a3b8');
    r.setAttribute('stroke-width', on?'5':'3');
    r.setAttribute('fill', on?(k===z?'#a7f3d0':'#d1fae5'):'#fff');
  }
  document.getElementById('sc-hint').textContent=hints[Math.min(i,hints.length-1)];
  document.getElementById('sc-msg').textContent=msgs[Math.min(i,msgs.length-1)];
  var ft=['按胸→指天→雙手向天','合掌上下分開（尊名）','王冠：頭頂→腹（國度）','在地分開→在天相合','口前→腹（飲食）','交叉按胸→雙甩（免債）','掌外併＋側頭（試探）','舉盾擋開（兇惡）','國·權·榮→到永遠','合十：阿們'];
  document.getElementById('sc-father').textContent=ft[Math.min(i,ft.length-1)];
"""
    return svg, js


def scene_l2() -> tuple[str, str]:
    """尊名：合掌 → 上下分開。"""
    svg = r"""
<svg viewBox="0 0 720 340" class="ix-svg" aria-label="尊名為聖走位圖">
  <rect x="8" y="8" width="704" height="324" rx="20" fill="#eef2ff" stroke="#6366f1" stroke-width="3"/>
  <text x="360" y="40" text-anchor="middle" font-size="20" font-weight="900" fill="#312e81">本課形狀：合掌（尊）→ 分開（聖）</text>
  <text id="sc-hint" x="360" y="68" text-anchor="middle" font-size="15" font-weight="800" fill="#4338ca">第一願：願人都尊你的名為聖</text>
  <g id="sc-join">
    <circle cx="220" cy="180" r="78" fill="#c7d2fe" stroke="#4f46e5" stroke-width="6"/>
    <text x="220" y="170" text-anchor="middle" font-size="28" font-weight="900" fill="#312e81">合</text>
    <text x="220" y="200" text-anchor="middle" font-size="18" font-weight="800" fill="#3730a3">尊</text>
  </g>
  <path id="sc-split" d="M320 180 H400" stroke="#4f46e5" stroke-width="6" stroke-dasharray="6 6" opacity="0.4"/>
  <g id="sc-up">
    <circle cx="500" cy="120" r="52" fill="#fff" stroke="#94a3b8" stroke-width="4"/>
    <text x="500" y="126" text-anchor="middle" font-size="20" font-weight="900" fill="#334155">頭↑</text>
  </g>
  <g id="sc-down">
    <circle cx="500" cy="250" r="52" fill="#fff" stroke="#94a3b8" stroke-width="4"/>
    <text x="500" y="256" text-anchor="middle" font-size="20" font-weight="900" fill="#334155">腹↓</text>
  </g>
  <text id="sc-msg" x="360" y="310" text-anchor="middle" font-size="16" font-weight="800" fill="#9a3412">口與生活都把神的名分別出來</text>
</svg>"""
    js = r"""
  var split=document.getElementById('sc-split');
  var up=document.getElementById('sc-up').querySelector('circle');
  var down=document.getElementById('sc-down').querySelector('circle');
  var hint=document.getElementById('sc-hint');
  var msg=document.getElementById('sc-msg');
  var hints=['從「天上的父」走到第一願','合掌：尊','上下分開：分別為聖','口說：願人都尊你的名為聖','本週：言語／玩笑檢核','指向國度：王冠升降'];
  var msgs=['第一願先對準神','把神放最高','聖別＝分別出來','不是口頭禪','溫柔更新即可','下一課迎王'];
  hint.textContent=hints[Math.min(i,hints.length-1)];
  msg.textContent=msgs[Math.min(i,msgs.length-1)];
  split.setAttribute('opacity', i>=2?1:0.35);
  up.setAttribute('stroke', i>=2?'#4f46e5':'#94a3b8');
  up.setAttribute('fill', i>=2?'#e0e7ff':'#fff');
  down.setAttribute('stroke', i>=2?'#4f46e5':'#94a3b8');
  down.setAttribute('fill', i>=2?'#e0e7ff':'#fff');
"""
    return svg, js


def scene_l3() -> tuple[str, str]:
    """國度：王冠升 → 降。"""
    svg = r"""
<svg viewBox="0 0 720 340" class="ix-svg" aria-label="國度降臨走位圖">
  <rect x="8" y="8" width="704" height="324" rx="20" fill="#fffbeb" stroke="#f59e0b" stroke-width="3"/>
  <text x="360" y="40" text-anchor="middle" font-size="20" font-weight="900" fill="#92400e">本課形狀：王冠升起 → 降臨</text>
  <text id="sc-hint" x="360" y="68" text-anchor="middle" font-size="15" font-weight="800" fill="#b45309">第二願：願你的國降臨</text>
  <g id="sc-crown">
    <path d="M300 90 L330 140 L360 100 L390 140 L420 90 L410 160 H310 Z" fill="#fbbf24" stroke="#b45309" stroke-width="3"/>
    <text x="360" y="150" text-anchor="middle" font-size="14" font-weight="900" fill="#78350f">王冠</text>
  </g>
  <line id="sc-path" x1="360" y1="170" x2="360" y2="250" stroke="#64748b" stroke-width="4" stroke-dasharray="6 6"/>
  <ellipse id="sc-land" cx="360" cy="280" rx="120" ry="28" fill="#fef3c7" stroke="#d97706" stroke-width="3"/>
  <text x="360" y="286" text-anchor="middle" font-size="14" font-weight="800" fill="#78350f">臨到我心／家／城</text>
  <text id="sc-msg" x="360" y="325" text-anchor="middle" font-size="15" font-weight="800" fill="#9a3412">神掌權，我降服——國度≠地盤擴張</text>
</svg>"""
    js = r"""
  var crown=document.getElementById('sc-crown');
  var land=document.getElementById('sc-land');
  var hint=document.getElementById('sc-hint');
  var msg=document.getElementById('sc-msg');
  var hints=['從尊名進入第二願','王冠舉至頭頂：王國','降至肚腹：降臨','口說：願你的國降臨','代求：家／教會／社區','反省：哪裡我還自己作王？'];
  var msgs=['先尊名再迎王','神的統治','先臨到我','願＝降服心志','國度≠政黨','下一課：旨意'];
  hint.textContent=hints[Math.min(i,hints.length-1)];
  msg.textContent=msgs[Math.min(i,msgs.length-1)];
  var y = i<=1 ? 0 : (i===2 ? 40 : 90);
  crown.setAttribute('transform','translate(0,'+y+')');
  land.setAttribute('stroke', i>=3?'#fbbf24':'#94a3b8');
  land.setAttribute('fill', i>=3?'#422006':'#1e293b');
"""
    return svg, js


def scene_l4() -> tuple[str, str]:
    """旨意：腹前托經 → 左右「在地」→ 升至額「在天」。"""
    svg = r"""
<svg viewBox="0 0 720 340" class="ix-svg" aria-label="旨意成就走位圖">
  <rect x="8" y="8" width="704" height="324" rx="20" fill="#f8fafc" stroke="#93c5fd" stroke-width="3"/>
  <text x="360" y="40" text-anchor="middle" font-size="20" font-weight="900" fill="#1e3a8a">本課形狀：托經 → 在地 → 在天</text>
  <text id="sc-hint" x="360" y="68" text-anchor="middle" font-size="15" font-weight="800" fill="#475569">第三願：願你的旨意行在地上，如同行在天上</text>
  <rect x="40" y="100" width="200" height="180" rx="16" fill="#eff6ff" stroke="#3b82f6" stroke-width="3"/>
  <text x="140" y="140" text-anchor="middle" font-size="16" font-weight="900" fill="#1d4ed8">1 托住</text>
  <text x="140" y="168" text-anchor="middle" font-size="14" fill="#334155">雙掌向上 · 腹前</text>
  <text x="140" y="200" text-anchor="middle" font-size="28" font-weight="900" fill="#1e40af">📖</text>
  <text x="140" y="250" text-anchor="middle" font-size="13" font-weight="700" fill="#64748b">領受已知旨意</text>
  <rect id="sc-earth" x="260" y="100" width="200" height="180" rx="16" fill="#fff" stroke="#94a3b8" stroke-width="3"/>
  <text x="360" y="140" text-anchor="middle" font-size="16" font-weight="900" fill="#334155">2 在地</text>
  <text x="360" y="168" text-anchor="middle" font-size="14" fill="#334155">掌左右分開</text>
  <text x="360" y="210" text-anchor="middle" font-size="22" font-weight="900" fill="#0f766e">🌍 ← →</text>
  <text x="360" y="250" text-anchor="middle" font-size="13" font-weight="700" fill="#64748b">行在地上</text>
  <rect id="sc-heaven" x="480" y="100" width="200" height="180" rx="16" fill="#fff" stroke="#94a3b8" stroke-width="3"/>
  <text x="580" y="140" text-anchor="middle" font-size="16" font-weight="900" fill="#334155">3 在天</text>
  <text x="580" y="168" text-anchor="middle" font-size="14" fill="#334155">掌升額再合</text>
  <text x="580" y="210" text-anchor="middle" font-size="22" font-weight="900" fill="#7c3aed">☁️ 合</text>
  <text x="580" y="250" text-anchor="middle" font-size="13" font-weight="700" fill="#64748b">如同在天上</text>
  <text id="sc-msg" x="360" y="310" text-anchor="middle" font-size="16" font-weight="800" fill="#9a3412">先順服「已經清楚的話」，不是占卜神意</text>
</svg>"""
    js = r"""
  var earth=document.getElementById('sc-earth');
  var heaven=document.getElementById('sc-heaven');
  var hint=document.getElementById('sc-hint');
  var msg=document.getElementById('sc-msg');
  var hints=['複習：三願收束——尊名→國度→旨意','雙掌托住：領受聖經已知的話','左右分開：願行在地上','升合：如同在天上','點名：主權／認知／寬容（只記名）','本週一句：我願順服已知的認知旨意'];
  var msgs=['不是抽籤問神','先聽、先做已寫明的','地上也要聽話','天上怎樣，地上也怎樣','細辯進進深版','帶走：一件要順服的事'];
  hint.textContent=hints[Math.min(i,hints.length-1)];
  msg.textContent=msgs[Math.min(i,msgs.length-1)];
  earth.setAttribute('stroke', i>=2?'#0d9488':'#94a3b8');
  earth.setAttribute('stroke-width', i>=2?'5':'3');
  earth.setAttribute('fill', i>=2?'#ecfdf5':'#fff');
  heaven.setAttribute('stroke', i>=3?'#7c3aed':'#94a3b8');
  heaven.setAttribute('stroke-width', i>=3?'5':'3');
  heaven.setAttribute('fill', i>=3?'#f5f3ff':'#fff');
"""
    return svg, js


def scene_l5() -> tuple[str, str]:
    """飲食：口前 → 劃向肚腹「賜給」→ 感恩打開。"""
    svg = r"""
<svg viewBox="0 0 720 340" class="ix-svg" aria-label="日用飲食走位圖">
  <rect x="8" y="8" width="704" height="324" rx="20" fill="#fffbeb" stroke="#f59e0b" stroke-width="3"/>
  <text x="360" y="40" text-anchor="middle" font-size="20" font-weight="900" fill="#92400e">本課形狀：口前飲食 → 賜給 → 感恩</text>
  <text id="sc-hint" x="360" y="68" text-anchor="middle" font-size="15" font-weight="800" fill="#78350f">第一求：我們日用的飲食，今日賜給我們</text>
  <g id="sc-mouth">
    <circle cx="160" cy="180" r="70" fill="#fef3c7" stroke="#d97706" stroke-width="6"/>
    <text x="160" y="175" text-anchor="middle" font-size="28" font-weight="900" fill="#b45309">口</text>
    <text x="160" y="205" text-anchor="middle" font-size="16" font-weight="800" fill="#92400e">飲食</text>
  </g>
  <path id="sc-arc" d="M230 160 Q360 90 480 180" fill="none" stroke="#ea580c" stroke-width="5" stroke-dasharray="8 6" opacity="0.35"/>
  <g id="sc-belly">
    <ellipse cx="520" cy="200" rx="90" ry="70" fill="#fff" stroke="#94a3b8" stroke-width="4"/>
    <text x="520" y="195" text-anchor="middle" font-size="26" font-weight="900" fill="#334155">腹</text>
    <text x="520" y="225" text-anchor="middle" font-size="15" font-weight="800" fill="#64748b">今日賜給</text>
  </g>
  <text id="sc-thanks" x="360" y="300" text-anchor="middle" font-size="17" font-weight="900" fill="#047857" opacity="0.4">雙手打開：謝謝已有的一份</text>
  <text id="sc-msg" x="360" y="325" text-anchor="middle" font-size="14" font-weight="700" fill="#9a3412">日用 ≠ 欲望清單；今日 ≠ 一輩子囤積</text>
</svg>"""
    js = r"""
  var arc=document.getElementById('sc-arc');
  var belly=document.getElementById('sc-belly').querySelector('ellipse');
  var thanks=document.getElementById('sc-thanks');
  var hint=document.getElementById('sc-hint');
  var msg=document.getElementById('sc-msg');
  var hints=['從三願進入「求」：先國與義，再飲食','一手放口前：說出日用飲食','劃向肚腹：今日賜給','雙手打開：感恩已有','對照：焦慮囤積 vs 今日倚靠','指向下課：免我們的債'];
  var msgs=['兒女求供應，不是成功神學','求基本所需','今日：一天一天信靠','感恩與分享','勿羞辱貧窮','饒恕是下一課的「日用」'];
  hint.textContent=hints[Math.min(i,hints.length-1)];
  msg.textContent=msgs[Math.min(i,msgs.length-1)];
  arc.setAttribute('opacity', i>=2?1:0.35);
  belly.setAttribute('stroke', i>=2?'#ea580c':'#94a3b8');
  belly.setAttribute('fill', i>=2?'#ffedd5':'#fff');
  thanks.setAttribute('opacity', i>=3?1:0.35);
"""
    return svg, js


def scene_l6() -> tuple[str, str]:
    """免債：按胸 → 雙揮。"""
    svg = r"""
<svg viewBox="0 0 720 340" class="ix-svg" aria-label="免債走位圖">
  <rect x="8" y="8" width="704" height="324" rx="20" fill="#fdf2f8" stroke="#db2777" stroke-width="3"/>
  <text x="360" y="40" text-anchor="middle" font-size="20" font-weight="900" fill="#9d174d">本課形狀：按胸債 → 雙揮免</text>
  <text id="sc-hint" x="360" y="68" text-anchor="middle" font-size="15" font-weight="800" fill="#be185d">第二求：免我們的債，如同我們免了人的債</text>
  <g id="sc-chest">
    <circle cx="360" cy="160" r="70" fill="#fce7f3" stroke="#db2777" stroke-width="6"/>
    <text x="360" y="155" text-anchor="middle" font-size="26" font-weight="900" fill="#9d174d">✕胸</text>
    <text x="360" y="185" text-anchor="middle" font-size="15" font-weight="800" fill="#9f1239">罪債</text>
  </g>
  <g id="sc-me" opacity="0.35">
    <path d="M200 200 L120 140" stroke="#059669" stroke-width="8" stroke-linecap="round"/>
    <text x="140" y="250" text-anchor="middle" font-size="18" font-weight="900" fill="#047857">神免我</text>
  </g>
  <g id="sc-you" opacity="0.35">
    <path d="M520 200 L600 140" stroke="#2563eb" stroke-width="8" stroke-linecap="round"/>
    <text x="580" y="250" text-anchor="middle" font-size="18" font-weight="900" fill="#1d4ed8">我免人</text>
  </g>
  <text id="sc-msg" x="360" y="300" text-anchor="middle" font-size="16" font-weight="800" fill="#9a3412">饒恕有界：安全優先，勿逼立刻擁抱</text>
</svg>"""
    js = r"""
  var me=document.getElementById('sc-me');
  var you=document.getElementById('sc-you');
  var hint=document.getElementById('sc-hint');
  var msg=document.getElementById('sc-msg');
  var hints=['從飲食進入免債','雙手交叉按胸：罪債','一手揮出：神免我','另一手揮出：我免人','安靜：一個名字（可私密）','指向試探／兇惡'];
  var msgs=['關係也是日用','謙卑承認需要','先被饒恕','靠主去饒','不公開點名','下一課警醒'];
  hint.textContent=hints[Math.min(i,hints.length-1)];
  msg.textContent=msgs[Math.min(i,msgs.length-1)];
  me.setAttribute('opacity', i>=2?1:0.35);
  you.setAttribute('opacity', i>=3?1:0.35);
"""
    return svg, js


def scene_l7() -> tuple[str, str]:
    """試探：掌心外相併 → 轉頭 → 看見→喜愛→行動 的門口。"""
    svg = r"""
<svg viewBox="0 0 720 340" class="ix-svg" aria-label="不遇見試探走位圖">
  <rect x="8" y="8" width="704" height="324" rx="20" fill="#f1f5f9" stroke="#475569" stroke-width="3"/>
  <text x="360" y="40" text-anchor="middle" font-size="20" font-weight="900" fill="#1e293b">本課形狀：掌心向外 → 轉頭 → 守住門口</text>
  <text id="sc-hint" x="360" y="68" text-anchor="middle" font-size="15" font-weight="800" fill="#334155">第三求：不叫我們遇見試探</text>
  <g id="sc-block">
    <rect x="50" y="105" width="170" height="140" rx="16" fill="#fff" stroke="#94a3b8" stroke-width="4"/>
    <text x="135" y="168" text-anchor="middle" font-size="22" font-weight="900" fill="#1e293b">✋✋ 向外</text>
    <text x="135" y="205" text-anchor="middle" font-size="14" font-weight="700" fill="#64748b">求不遇見</text>
  </g>
  <g id="sc-turn" opacity="0.35">
    <rect x="275" y="105" width="170" height="140" rx="16" fill="#fff" stroke="#94a3b8" stroke-width="4"/>
    <text x="360" y="168" text-anchor="middle" font-size="22" font-weight="900" fill="#1e293b">↪ 轉頭</text>
    <text x="360" y="205" text-anchor="middle" font-size="14" font-weight="700" fill="#64748b">不多看一眼</text>
  </g>
  <g id="sc-door" opacity="0.35">
    <rect x="500" y="105" width="170" height="140" rx="16" fill="#fff" stroke="#94a3b8" stroke-width="4"/>
    <text x="585" y="160" text-anchor="middle" font-size="15" font-weight="900" fill="#1e293b">看見→喜愛→行動</text>
    <text x="585" y="198" text-anchor="middle" font-size="20" font-weight="900" fill="#b91c1c">🚪 守門口</text>
  </g>
  <text id="sc-msg" x="360" y="295" text-anchor="middle" font-size="16" font-weight="800" fill="#9a3412">被試探不是罪；在門口就轉身</text>
</svg>"""
    js = r"""
  var ids=['sc-block','sc-turn','sc-door'];
  var hints=['從免債走到警醒','兩手心向外相併：不遇見','頭側向另一面：不多看','看見→喜愛→行動：三步鏈','指向門口：在第一步就轉身','下一課：救我們脫離兇惡'];
  var msgs=['饒恕之後要警醒','求神保守我的路','轉頭也是禱告','鏈子要在第一環斷','神必開出路（林前 10:13）','盾牌在下一課'];
  document.getElementById('sc-hint').textContent=hints[Math.min(i,hints.length-1)];
  document.getElementById('sc-msg').textContent=msgs[Math.min(i,msgs.length-1)];
  var lit=[0,0,1,2,2,2][Math.min(i,5)];
  for(var k=0;k<3;k++){
    var g=document.getElementById(ids[k]);
    var on=k<=lit;
    g.setAttribute('opacity', on?1:0.35);
    var r=g.querySelector('rect');
    r.setAttribute('stroke', on?'#334155':'#94a3b8');
    r.setAttribute('fill', on?'#e2e8f0':'#fff');
  }
"""
    return svg, js


def scene_l8() -> tuple[str, str]:
    """兇惡：盾牌 → 翅膀環抱 → 站穩。"""
    svg = r"""
<svg viewBox="0 0 720 340" class="ix-svg" aria-label="脫離兇惡走位圖">
  <rect x="8" y="8" width="704" height="324" rx="20" fill="#ecfeff" stroke="#0891b2" stroke-width="3"/>
  <text x="360" y="40" text-anchor="middle" font-size="20" font-weight="900" fill="#155e75">本課形狀：盾牌 → 翅膀 → 站穩</text>
  <text id="sc-hint" x="360" y="68" text-anchor="middle" font-size="15" font-weight="800" fill="#0e7490">第四求：救我們脫離兇惡</text>
  <g id="sc-shield">
    <path d="M140 100 L220 130 L220 210 L140 250 L60 210 L60 130 Z" fill="#cffafe" stroke="#0891b2" stroke-width="4"/>
    <text x="140" y="185" text-anchor="middle" font-size="20" font-weight="900" fill="#155e75">盾</text>
  </g>
  <g id="sc-wing" opacity="0.35">
    <path d="M290 200 Q360 90 430 200" fill="none" stroke="#d97706" stroke-width="8"/>
    <circle cx="360" cy="195" r="18" fill="#fde68a"/>
    <text x="360" y="240" text-anchor="middle" font-size="18" font-weight="900" fill="#92400e">翅膀遮蔽</text>
  </g>
  <g id="sc-stand" opacity="0.35">
    <rect x="510" y="110" width="150" height="130" rx="16" fill="#ecfdf5" stroke="#059669" stroke-width="4"/>
    <text x="585" y="170" text-anchor="middle" font-size="28">🦶🦶</text>
    <text x="585" y="210" text-anchor="middle" font-size="18" font-weight="900" fill="#065f46">站穩</text>
  </g>
  <text id="sc-msg" x="360" y="295" text-anchor="middle" font-size="15" font-weight="800" fill="#9f1239">求救，不是怕；不獵巫、不恐嚇</text>
</svg>"""
    js = r"""
  var ids=['sc-shield','sc-wing','sc-stand'];
  var hints=['從試探走到兇惡','一手如盾擋在前','雙手如翅膀環抱','舉起盾牌：信心','雙腳站穩：靠主得勝','下一課：國度、權柄、榮耀'];
  var msgs=['四求的最後一求','神是我的盾牌','藏在祂翅膀下（詩 91:4）','信德當作盾牌（弗 6:16）','不是靠自己硬撐','從求救轉向頌讚'];
  document.getElementById('sc-hint').textContent=hints[Math.min(i,hints.length-1)];
  document.getElementById('sc-msg').textContent=msgs[Math.min(i,msgs.length-1)];
  var lit=[0,0,1,1,2,2][Math.min(i,5)];
  for(var k=0;k<3;k++){
    document.getElementById(ids[k]).setAttribute('opacity', k<=lit?1:0.35);
  }
"""
    return svg, js


def scene_l9() -> tuple[str, str]:
    """頌讚三段＋永遠＋阿們。"""
    svg = r"""
<svg viewBox="0 0 760 340" class="ix-svg" aria-label="頌讚與阿們走位圖">
  <rect x="8" y="8" width="744" height="324" rx="20" fill="#fff7ed" stroke="#ea580c" stroke-width="3"/>
  <text x="380" y="40" text-anchor="middle" font-size="20" font-weight="900" fill="#9a3412">本課形狀：國 → 權 → 榮 → 永遠 → 阿們</text>
  <text id="sc-hint" x="380" y="68" text-anchor="middle" font-size="15" font-weight="800" fill="#c2410c">因為國度、權柄、榮耀，全是你的，直到永遠。阿們！</text>
  <g id="sc-b0"><rect x="30" y="100" width="130" height="140" rx="16" fill="#fff" stroke="#94a3b8" stroke-width="3"/><text x="95" y="160" text-anchor="middle" font-size="32">👑</text><text x="95" y="205" text-anchor="middle" font-size="20" font-weight="900" fill="#9a3412">國度</text></g>
  <g id="sc-b1"><rect x="175" y="100" width="130" height="140" rx="16" fill="#fff" stroke="#94a3b8" stroke-width="3"/><text x="240" y="160" text-anchor="middle" font-size="32">✊</text><text x="240" y="205" text-anchor="middle" font-size="20" font-weight="900" fill="#9a3412">權柄</text></g>
  <g id="sc-b2"><rect x="320" y="100" width="130" height="140" rx="16" fill="#fff" stroke="#94a3b8" stroke-width="3"/><text x="385" y="160" text-anchor="middle" font-size="32">🙌</text><text x="385" y="205" text-anchor="middle" font-size="20" font-weight="900" fill="#9a3412">榮耀</text></g>
  <g id="sc-b3"><rect x="465" y="100" width="130" height="140" rx="16" fill="#fff" stroke="#94a3b8" stroke-width="3"/><text x="530" y="160" text-anchor="middle" font-size="28">👍↔</text><text x="530" y="205" text-anchor="middle" font-size="18" font-weight="900" fill="#9a3412">直到永遠</text></g>
  <g id="sc-b4"><rect x="610" y="100" width="120" height="140" rx="16" fill="#fff" stroke="#94a3b8" stroke-width="3"/><text x="670" y="160" text-anchor="middle" font-size="32">🙏</text><text x="670" y="205" text-anchor="middle" font-size="20" font-weight="900" fill="#047857">阿們</text></g>
  <text id="sc-msg" x="380" y="295" text-anchor="middle" font-size="16" font-weight="900" fill="#047857">禱告從神開始，也在神裡結束</text>
</svg>"""
    js = r"""
  var hints=['兩手指作王冠：國度','兩手握拳：權柄','兩手伸向上：榮耀','拇指相併→左右分開：直到永遠','站中間，兩手合十：阿們','10 步串念一次'];
  var msgs=['國度是你的','權柄是你的','榮耀是你的','沒有結束的一天','阿們＝是的，誠心所願','太 6:9-13 全文'];
  document.getElementById('sc-hint').textContent=hints[Math.min(i,hints.length-1)];
  document.getElementById('sc-msg').textContent=msgs[Math.min(i,msgs.length-1)];
  for(var k=0;k<5;k++){
    var r=document.getElementById('sc-b'+k).querySelector('rect');
    var on=(i>=5) || k===Math.min(i,4);
    r.setAttribute('stroke', on?(k===4?'#059669':'#ea580c'):'#94a3b8');
    r.setAttribute('stroke-width', on?'5':'3');
    r.setAttribute('fill', on?(k===4?'#d1fae5':'#ffedd5'):'#fff');
  }
"""
    return svg, js


def scene_l10() -> tuple[str, str]:
    """禱告生活：10 步串珠 ＋ 三時段。"""
    nodes = "".join(
        f'<g id="sc-n{k}"><circle cx="{60 + k * 71}" cy="140" r="24" fill="#fff" stroke="#94a3b8" stroke-width="3"/>'
        f'<text x="{60 + k * 71}" y="147" text-anchor="middle" font-size="16" font-weight="900" fill="#334155">{k + 1}</text></g>'
        for k in range(10)
    )
    slots = "".join(
        f'<g id="sc-t{k}"><rect x="{120 + k * 180}" y="200" width="160" height="60" rx="14" fill="#fff" stroke="#94a3b8" stroke-width="3"/>'
        f'<text x="{200 + k * 180}" y="237" text-anchor="middle" font-size="18" font-weight="900" fill="#334155">{lbl}</text></g>'
        for k, lbl in enumerate(["🌅 早上", "🍚 飯前", "🌙 睡前"])
    )
    svg = (
        r"""
<svg viewBox="0 0 760 340" class="ix-svg" aria-label="禱告生活走位圖">
  <rect x="8" y="8" width="744" height="324" rx="20" fill="#ecfdf5" stroke="#047857" stroke-width="3"/>
  <text x="380" y="40" text-anchor="middle" font-size="20" font-weight="900" fill="#065f46">本課形狀：10 步串成一條 → 放進每天的時段</text>
  <text id="sc-hint" x="380" y="80" text-anchor="middle" font-size="15" font-weight="800" fill="#047857">禱告是向父說話，不是背誦表演</text>
  """
        + nodes
        + slots
        + r"""
  <text id="sc-msg" x="380" y="305" text-anchor="middle" font-size="16" font-weight="800" fill="#9a3412">一天一次也算數；小步也算得勝</text>
</svg>"""
    )
    js = r"""
  var hints=['向父說話：禱告是關係','獨立做完 10 步','選一個時段：早上／飯前／睡前','把一個名字放進禱告','神的回應：好／不／等','學完 T2：指向 T3 或回導覽'];
  var msgs=['不是背誦表演','四個位置都走到','固定比長短重要','為別人代求','都是父的愛','繼續每天說話'];
  document.getElementById('sc-hint').textContent=hints[Math.min(i,hints.length-1)];
  document.getElementById('sc-msg').textContent=msgs[Math.min(i,msgs.length-1)];
  for(var k=0;k<10;k++){
    var c=document.getElementById('sc-n'+k).querySelector('circle');
    var on=i>=1;
    c.setAttribute('stroke', on?'#059669':'#94a3b8');
    c.setAttribute('fill', on?'#a7f3d0':'#fff');
  }
  for(var t=0;t<3;t++){
    var r=document.getElementById('sc-t'+t).querySelector('rect');
    var on2=i>=2 && (i>=4 || t===0);
    r.setAttribute('stroke', on2?'#059669':'#94a3b8');
    r.setAttribute('stroke-width', on2?'5':'3');
    r.setAttribute('fill', on2?'#d1fae5':'#fff');
  }
"""
    return svg, js


SCENES = {
    "T4-T2-L1": scene_l1,
    "T4-T2-L2": scene_l2,
    "T4-T2-L3": scene_l3,
    "T4-T2-L4": scene_l4,
    "T4-T2-L5": scene_l5,
    "T4-T2-L6": scene_l6,
    "T4-T2-L7": scene_l7,
    "T4-T2-L8": scene_l8,
    "T4-T2-L9": scene_l9,
    "T4-T2-L10": scene_l10,
}


def get_scene(uid: str) -> tuple[str, str]:
    fn = SCENES.get(uid)
    if not fn:
        return "<svg class='ix-svg' viewBox='0 0 640 120'></svg>", ""
    return fn()

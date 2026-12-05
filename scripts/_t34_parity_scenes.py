# -*- coding: utf-8 -*-
"""Distinct SVG coaches for T3/T4 gold pages (shape differs per lesson)."""
from __future__ import annotations

import json


def _box_scene(title: str, labels: list[str], accent: str, hint0: str) -> tuple[str, str]:
    """3–4 labeled panels that light up by step."""
    n = min(4, max(3, len(labels)))
    labels = (labels + ["—"] * 4)[:n]
    w = 640 if n == 3 else 720
    gap = 16
    bw = (w - 40 - gap * (n - 1)) // n
    panels = []
    for i, lab in enumerate(labels):
        x = 20 + i * (bw + gap)
        panels.append(
            f'<g id="sc-k{i}"><rect x="{x}" y="90" width="{bw}" height="160" rx="16" '
            f'fill="#fff" stroke="#94a3b8" stroke-width="3"/>'
            f'<text x="{x+bw//2}" y="170" text-anchor="middle" font-size="20" font-weight="900" fill="#334155">{lab}</text></g>'
        )
    svg = f"""
<svg viewBox="0 0 {w} 320" class="ix-svg" aria-label="{title}">
  <rect x="8" y="8" width="{w-16}" height="304" rx="18" fill="#f8fafc" stroke="{accent}" stroke-width="3"/>
  <text x="{w//2}" y="40" text-anchor="middle" font-size="18" font-weight="900" fill="#0f172a">{title}</text>
  <text id="sc-hint" x="{w//2}" y="68" text-anchor="middle" font-size="14" font-weight="800" fill="#475569">{hint0}</text>
  {''.join(panels)}
  <text id="sc-msg" x="{w//2}" y="290" text-anchor="middle" font-size="15" font-weight="800" fill="#9a3412">跟著演示 · 形狀記住本課</text>
</svg>"""
    hints = [hint0] + [f"重點：{lab}" for lab in labels] + ["串起來再說一次", "帶走一小步"]
    hints_js = "[" + ", ".join(json.dumps(h, ensure_ascii=False) for h in hints) + "]"
    msgs_js = '["開始","看清楚這一格","下一格","再下一格","連起來","本週應用"]'
    js = f"""
  var n={n};
  var hints={hints_js};
  var msgs={msgs_js};
  document.getElementById('sc-hint').textContent=hints[Math.min(i,hints.length-1)];
  document.getElementById('sc-msg').textContent=msgs[Math.min(i,msgs.length-1)];
  for(var k=0;k<n;k++){{
    var r=document.getElementById('sc-k'+k).querySelector('rect');
    var on=(k===Math.min(i,n-1)) || i>=n;
    if(i===0) on=(k===0);
    r.setAttribute('stroke', on?'{accent}':'#94a3b8');
    r.setAttribute('stroke-width', on?'5':'3');
    r.setAttribute('fill', on?'#fef3c7':'#fff');
  }}
"""
    return svg, js


SCENES: dict[str, tuple[str, str]] = {
    "T4-T3-L1": _box_scene("信經全劇地圖", ["父", "子", "靈＋教會", "盼望"], "#7c3aed", "我信——先看地圖"),
    "T4-T3-L2": _box_scene("全能的父", ["我信", "托天地", "護理我"], "#1d4ed8", "創造天地的主"),
    "T4-T3-L3": _box_scene("降生到十架", ["降生", "在地", "十架", "埋葬"], "#b91c1c", "為我來、為我死"),
    "T4-T3-L4": _box_scene("復活升天再來", ["復活", "升天", "再來"], "#059669", "活的主"),
    "T4-T3-L5": _box_scene("我信聖靈", ["降臨", "我信", "幫助我"], "#0d9488", "同在與幫助"),
    "T4-T3-L6": _box_scene("聖而公之教會", ["屋頂家", "認信", "我的教會"], "#ca8a04", "蒙召群體"),
    "T4-T3-L7": _box_scene("相通＋赦罪", ["握手相通", "甩脫赦免", "清潔"], "#db2777", "一起信、被原諒"),
    "T4-T3-L8": _box_scene("復活＋永生", ["倒下", "起來", "望天永生"], "#4f46e5", "永遠與主同在"),
    "T4-T4-L1": _box_scene("軍裝全劇", ["站穩", "六件點名", "弗6:11"], "#b45309", "先靠主再穿戴"),
    "T4-T4-L2": _box_scene("真理帶子", ["束腰", "說實話", "檢核"], "#1d4ed8", "綁在真實裡"),
    "T4-T4-L3": _box_scene("公義護心鏡", ["護胸", "稱義", "正直"], "#be123c", "心歸耶穌"),
    "T4-T4-L4": _box_scene("平安福音鞋", ["穿鞋", "踏出", "一步"], "#059669", "走出去帶和平"),
    "T4-T4-L5": _box_scene("信心盾牌", ["舉盾", "滅火箭", "應許"], "#7c3aed", "憑信心不憑眼見"),
    "T4-T4-L6": _box_scene("救恩頭盔", ["戴盔", "神兒女", "守護"], "#0f766e", "心思記得我屬祂"),
    "T4-T4-L7": _box_scene("聖靈寶劍", ["持經", "神的道", "善用"], "#b45309", "一句就夠用"),
    "T4-T4-L8": _box_scene("全副穿戴", ["前三件", "後三件", "禱告"], "#9a3412", "串全劇＋日常 SOP"),
}


def get_scene(uid: str) -> tuple[str, str]:
    return SCENES.get(uid, _box_scene("本課走位", ["1", "2", "3"], "#334155", "跟演示"))

# -*- coding: utf-8 -*-
"""T3 SVG coach: the five-position triangle (本課本建議・待校對); lights up per step."""
from __future__ import annotations

import json

# 位置座標：1 上角（父）、2 左下角（子）、3 右下角（聖靈）、4 三角中間、5 三角外
_POS = {1: (320, 78), 2: (150, 252), 3: (490, 252), 4: (320, 196), 5: (320, 322)}
_LAB = {1: "1 父", 2: "2 子", 3: "3 靈", 4: "4 同在", 5: "5 外展"}


def triangle_scene(title: str, positions: list[int], hints: list[str], accent: str) -> tuple[str, str]:
    """positions[i] = 1..5 lights that position at step i; 0 lights all five."""
    dots = "".join(
        f'<circle id="sc-p{k}" cx="{x}" cy="{y}" r="28" fill="#fff" stroke="{accent}" stroke-width="3"/>'
        f'<text id="sc-t{k}" x="{x}" y="{y + 6}" text-anchor="middle" font-size="15" font-weight="900" fill="#334155">{_LAB[k]}</text>'
        for k, (x, y) in _POS.items()
    )
    svg = f"""
<svg viewBox="0 0 640 360" class="ix-svg" aria-label="{title}">
  <rect x="6" y="6" width="628" height="348" rx="18" fill="#f8fafc" stroke="{accent}" stroke-width="3"/>
  <text id="sc-hint" x="320" y="34" text-anchor="middle" font-size="16" font-weight="900" fill="#0f172a">{title}</text>
  <polygon points="320,78 150,252 490,252" fill="#fffbeb" stroke="#94a3b8" stroke-width="3" stroke-dasharray="8 6"/>
  {dots}
  <text x="620" y="346" text-anchor="end" font-size="11" font-weight="700" fill="#64748b">位置分配：本課本建議・待校對</text>
</svg>"""
    js = f"""
  var pos={json.dumps(positions)};
  var hints={json.dumps(hints, ensure_ascii=False)};
  document.getElementById('sc-hint').textContent=hints[Math.min(i,hints.length-1)];
  var p=pos[Math.min(i,pos.length-1)];
  for(var k=1;k<=5;k++){{
    var on=(p===k)||(p===0);
    document.getElementById('sc-p'+k).setAttribute('fill', on?'{accent}':'#fff');
    document.getElementById('sc-p'+k).setAttribute('stroke-width', on?'5':'3');
    document.getElementById('sc-t'+k).setAttribute('fill', on?'#fff':'#334155');
  }}
"""
    return svg, js


def get_scene(lesson: dict) -> tuple[str, str]:
    steps = lesson["steps"]
    return triangle_scene(
        lesson["game_label"].replace("本課遊戲｜", ""),
        [s["pos"] for s in steps],
        [s["title"] for s in steps],
        lesson["quick"][3],
    )

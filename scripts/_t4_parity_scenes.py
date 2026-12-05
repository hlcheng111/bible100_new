# -*- coding: utf-8 -*-
"""T4 SVG coach: a mirrored body figure (本課本建議・待校對); lights up per step.

pos 0 = 站穩（地面）、1 頭、2 胸、3 腰、4 腳、5 左手、6 右手、7 全身（禱告）。
人形像照鏡子：學員的左手在畫面左邊。
"""
from __future__ import annotations

import json

_PARTS = {
    0: '<rect id="sc-p0" x="230" y="334" width="180" height="10" rx="5" fill="#fff" stroke="{a}" stroke-width="3"/>',
    1: '<circle id="sc-p1" cx="320" cy="70" r="30" fill="#fff" stroke="{a}" stroke-width="3"/>',
    2: '<rect id="sc-p2" x="286" y="108" width="68" height="66" rx="12" fill="#fff" stroke="{a}" stroke-width="3"/>',
    3: '<rect id="sc-p3" x="280" y="178" width="80" height="20" rx="6" fill="#fff" stroke="{a}" stroke-width="3"/>',
    4: ('<g id="sc-p4" fill="#fff" stroke="{a}" stroke-width="3">'
        '<ellipse cx="298" cy="318" rx="22" ry="11"/><ellipse cx="342" cy="318" rx="22" ry="11"/></g>'),
    5: ('<g id="sc-p5" fill="#fff" stroke="{a}" stroke-width="3">'
        '<path d="M190 132 h56 v44 q0 26 -28 40 q-28 -14 -28 -40 z"/></g>'),
    6: ('<g id="sc-p6" fill="#fff" stroke="{a}" stroke-width="3">'
        '<rect x="404" y="120" width="44" height="34" rx="4"/><line x1="426" y1="120" x2="426" y2="154"/>'
        '<line x1="448" y1="137" x2="486" y2="137" stroke-linecap="round"/></g>'),
}
_LAB = {
    0: (320, 356, "0 站穩"),
    1: (400, 64, "1 頭・頭盔"),
    2: (215, 112, "2 胸・護心鏡"),
    3: (400, 192, "3 腰・帶子"),
    4: (400, 300, "4 腳・鞋"),
    5: (150, 236, "5 左手・盾牌"),
    6: (490, 176, "6 右手・寶劍"),
}
_BODY = """
  <g stroke="#94a3b8" stroke-width="10" stroke-linecap="round" fill="none">
    <line x1="300" y1="198" x2="298" y2="306"/><line x1="340" y1="198" x2="342" y2="306"/>
    <line x1="290" y1="118" x2="246" y2="160"/><line x1="350" y1="118" x2="404" y2="140"/>
  </g>"""


def body_scene(title: str, positions: list[int], hints: list[str], accent: str) -> tuple[str, str]:
    """positions[i] = 0..7 lights that part at step i; 7 lights all parts."""
    parts = "".join(p.format(a=accent) for p in _PARTS.values())
    labels = "".join(
        f'<text id="sc-t{k}" x="{x}" y="{y}" text-anchor="middle" font-size="14" font-weight="900" fill="#334155">{t}</text>'
        for k, (x, y, t) in _LAB.items()
    )
    svg = f"""
<svg viewBox="0 0 640 370" class="ix-svg" aria-label="{title}">
  <rect x="6" y="6" width="628" height="358" rx="18" fill="#f8fafc" stroke="{accent}" stroke-width="3"/>
  <text id="sc-hint" x="24" y="34" font-size="16" font-weight="900" fill="#0f172a">{title}</text>
  {_BODY}
  {parts}
  {labels}
  <text x="620" y="30" text-anchor="end" font-size="11" font-weight="700" fill="#64748b">像照鏡子・手勢：本課本建議・待校對</text>
</svg>"""
    js = f"""
  var pos={json.dumps(positions)};
  var hints={json.dumps(hints, ensure_ascii=False)};
  document.getElementById('sc-hint').textContent=hints[Math.min(i,hints.length-1)];
  var p=pos[Math.min(i,pos.length-1)];
  for(var k=0;k<=6;k++){{
    var on=(p===k)||(p===7&&k>0);
    var el=document.getElementById('sc-p'+k);
    el.setAttribute('fill', on?'{accent}':'#fff');
    el.setAttribute('stroke-width', on?'5':'3');
    document.getElementById('sc-t'+k).setAttribute('fill', on?'{accent}':'#334155');
  }}
"""
    return svg, js


def get_scene(lesson: dict) -> tuple[str, str]:
    steps = lesson["steps"]
    return body_scene(
        lesson["game_label"].replace("本課遊戲｜", ""),
        [s["pos"] for s in steps],
        [s["title"] for s in steps],
        lesson["quick"][3],
    )

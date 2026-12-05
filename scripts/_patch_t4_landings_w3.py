# -*- coding: utf-8 -*-
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
pairs_by_file = {
    "languages/t4_t2_landing.html": [
        (
            'T4-T2-L2</code></td><td>B</td><td>尊名為聖</td><td><span style="color:#94a3b8;">產線中</span></td>',
            'T4-T2-L2</code></td><td>B</td><td>尊名為聖</td><td><a href="interactive/t4/T4-T2-L2.html">開課</a></td>',
        ),
        (
            'T4-T2-L3</code></td><td>B</td><td>國度降臨</td><td><span style="color:#94a3b8;">產線中</span></td>',
            'T4-T2-L3</code></td><td>B</td><td>國度降臨</td><td><a href="interactive/t4/T4-T2-L3.html">開課</a></td>',
        ),
        (
            'T4-T2-L4</code></td><td>B</td><td>旨意成就</td><td><span style="color:#94a3b8;">產線中</span></td>',
            'T4-T2-L4</code></td><td>B</td><td>旨意成就</td><td><a href="interactive/t4/T4-T2-L4.html">開課</a></td>',
        ),
    ],
    "languages/t4_t3_landing.html": [
        (
            'T4-T3-L2</code></td><td>B</td><td>我信上帝</td><td><span style="color:#94a3b8;">產線中</span></td>',
            'T4-T3-L2</code></td><td>B</td><td>我信上帝</td><td><a href="interactive/t4/T4-T3-L2.html">開課</a></td>',
        ),
        (
            'T4-T3-L3</code></td><td>B</td><td>降生到十架</td><td><span style="color:#94a3b8;">產線中</span></td>',
            'T4-T3-L3</code></td><td>B</td><td>降生到十架</td><td><a href="interactive/t4/T4-T3-L3.html">開課</a></td>',
        ),
        (
            'T4-T3-L4</code></td><td>B</td><td>復活升天再來</td><td><span style="color:#94a3b8;">產線中</span></td>',
            'T4-T3-L4</code></td><td>B</td><td>復活升天再來</td><td><a href="interactive/t4/T4-T3-L4.html">開課</a></td>',
        ),
    ],
    "languages/t4_t4_landing.html": [
        (
            'T4-T4-L2</code></td><td>B</td><td>真理帶子</td><td><span style="color:#94a3b8;">產線中</span></td>',
            'T4-T4-L2</code></td><td>B</td><td>真理帶子</td><td><a href="interactive/t4/T4-T4-L2.html">開課</a></td>',
        ),
        (
            'T4-T4-L3</code></td><td>B</td><td>公義護心鏡</td><td><span style="color:#94a3b8;">產線中</span></td>',
            'T4-T4-L3</code></td><td>B</td><td>公義護心鏡</td><td><a href="interactive/t4/T4-T4-L3.html">開課</a></td>',
        ),
        (
            'T4-T4-L4</code></td><td>B</td><td>平安福音鞋</td><td><span style="color:#94a3b8;">產線中</span></td>',
            'T4-T4-L4</code></td><td>B</td><td>平安福音鞋</td><td><a href="interactive/t4/T4-T4-L4.html">開課</a></td>',
        ),
    ],
}

for rel, pairs in pairs_by_file.items():
    path = ROOT / rel
    text = path.read_text(encoding="utf-8")
    for old, new in pairs:
        if old not in text:
            print("MISS", rel, old[:50])
        else:
            text = text.replace(old, new)
            print("OK", rel, old.split("</code")[0])
    path.write_text(text, encoding="utf-8")

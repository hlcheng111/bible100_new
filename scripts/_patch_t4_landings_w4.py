# -*- coding: utf-8 -*-
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

LANDING_PAIRS = {
    "languages/t4_t2_landing.html": [
        (
            'T4-T2-L5</code></td><td>B</td><td>日用飲食</td><td><span style="color:#94a3b8;">產線中</span></td>',
            'T4-T2-L5</code></td><td>B</td><td>日用飲食</td><td><a href="interactive/t4/T4-T2-L5.html">開課</a></td>',
        ),
        (
            'T4-T2-L6</code></td><td>B</td><td>免我們的債</td><td><span style="color:#94a3b8;">產線中</span></td>',
            'T4-T2-L6</code></td><td>B</td><td>免我們的債</td><td><a href="interactive/t4/T4-T2-L6.html">開課</a></td>',
        ),
        (
            'T4-T2-L7</code></td><td>B</td><td>試探／兇惡</td><td><span style="color:#94a3b8;">產線中</span></td>',
            'T4-T2-L7</code></td><td>B</td><td>試探／兇惡</td><td><a href="interactive/t4/T4-T2-L7.html">開課</a></td>',
        ),
        (
            'T4-T2-L8</code></td><td>B</td><td>頌讚＋禱告生活</td><td><span style="color:#94a3b8;">產線中</span></td>',
            'T4-T2-L8</code></td><td>B</td><td>頌讚＋禱告生活</td><td><a href="interactive/t4/T4-T2-L8.html">開課</a></td>',
        ),
    ],
    "languages/t4_t3_landing.html": [
        (
            'T4-T3-L5</code></td><td>B</td><td>我信聖靈</td><td><span style="color:#94a3b8;">產線中</span></td>',
            'T4-T3-L5</code></td><td>B</td><td>我信聖靈</td><td><a href="interactive/t4/T4-T3-L5.html">開課</a></td>',
        ),
        (
            'T4-T3-L6</code></td><td>B</td><td>聖而公之教會</td><td><span style="color:#94a3b8;">產線中</span></td>',
            'T4-T3-L6</code></td><td>B</td><td>聖而公之教會</td><td><a href="interactive/t4/T4-T3-L6.html">開課</a></td>',
        ),
        (
            'T4-T3-L7</code></td><td>B</td><td>聖徒相通＋赦罪</td><td><span style="color:#94a3b8;">產線中</span></td>',
            'T4-T3-L7</code></td><td>B</td><td>聖徒相通＋赦罪</td><td><a href="interactive/t4/T4-T3-L7.html">開課</a></td>',
        ),
        (
            'T4-T3-L8</code></td><td>B</td><td>身體復活＋永生</td><td><span style="color:#94a3b8;">產線中</span></td>',
            'T4-T3-L8</code></td><td>B</td><td>身體復活＋永生</td><td><a href="interactive/t4/T4-T3-L8.html">開課</a></td>',
        ),
    ],
    "languages/t4_t4_landing.html": [
        (
            'T4-T4-L5</code></td><td>B</td><td>信心盾牌</td><td><span style="color:#94a3b8;">產線中</span></td>',
            'T4-T4-L5</code></td><td>B</td><td>信心盾牌</td><td><a href="interactive/t4/T4-T4-L5.html">開課</a></td>',
        ),
        (
            'T4-T4-L6</code></td><td>B</td><td>救恩頭盔</td><td><span style="color:#94a3b8;">產線中</span></td>',
            'T4-T4-L6</code></td><td>B</td><td>救恩頭盔</td><td><a href="interactive/t4/T4-T4-L6.html">開課</a></td>',
        ),
        (
            'T4-T4-L7</code></td><td>B</td><td>聖靈寶劍</td><td><span style="color:#94a3b8;">產線中</span></td>',
            'T4-T4-L7</code></td><td>B</td><td>聖靈寶劍</td><td><a href="interactive/t4/T4-T4-L7.html">開課</a></td>',
        ),
        (
            'T4-T4-L8</code></td><td>A</td><td>穿戴操練全劇</td><td><span style="color:#94a3b8;">產線中</span></td>',
            'T4-T4-L8</code></td><td>A</td><td>穿戴操練全劇</td><td><a href="interactive/t4/T4-T4-L8.html">開課（A 全劇）</a></td>',
        ),
    ],
}

CURRICULUM = [
    ("T4-T2-L5", "日用飲食（醫治細則→C）"),
    ("T4-T2-L6", "免債／饒恕 · adv 復和界線【牧】"),
    ("T4-T2-L7", "試探／兇惡 · <em>靈戰操作→C【牧】</em>"),
    ("T4-T2-L8", "頌讚＋禱告生活"),
    ("T4-T3-L5", "我信聖靈"),
    ("T4-T3-L6", "聖而公之教會"),
    ("T4-T3-L7", "聖徒相通＋赦罪"),
    ("T4-T3-L8", "身體復活＋永生 · 異端→C【牧】"),
    ("T4-T4-L5", "信心盾牌"),
    ("T4-T4-L6", "救恩頭盔"),
    ("T4-T4-L7", "聖靈寶劍"),
    ("T4-T4-L8", "<strong>穿戴全劇</strong> · 靈戰細則→C【牧】"),
]


def main() -> None:
    for rel, pairs in LANDING_PAIRS.items():
        path = ROOT / rel
        text = path.read_text(encoding="utf-8")
        for old, new in pairs:
            if old not in text:
                print("MISS landing", rel, old[:50])
            else:
                text = text.replace(old, new)
                print("OK landing", old.split("</code")[0])
        path.write_text(text, encoding="utf-8")

    ct = ROOT / "languages/interactive/t4/curriculum_table.html"
    text = ct.read_text(encoding="utf-8")
    for uid, title in CURRICULUM:
        # match either A or B span rows ending with 產線中
        for layer in ("A", "B"):
            old = (
                f'<tr><td>{uid}</td><td><span class="{layer}">{layer}</span></td>'
                f"<td>{title}</td><td><span class=\"soon\">產線中</span></td></tr>"
            )
            new = (
                f'<tr><td>{uid}</td><td><span class="{layer}">{layer}</span></td>'
                f'<td>{title}</td><td><a href="{uid}.html">開課</a></td></tr>'
            )
            if old in text:
                text = text.replace(old, new)
                print("OK curriculum", uid)
                break
        else:
            print("MISS curriculum", uid)
    ct.write_text(text, encoding="utf-8")

    # fix L8 thumb ext
    l8 = ROOT / "languages/interactive/t4/T4-T4-L8.html"
    t = l8.read_text(encoding="utf-8")
    t2 = t.replace(
        "canon_vi_erchuan/whyhow_pptx/image1.png",
        "canon_vi_erchuan/whyhow_pptx/image1.jpeg",
    )
    if t2 != t:
        l8.write_text(t2, encoding="utf-8")
        print("fixed L8 jpeg")
    # also fix generator source for next run
    gen = ROOT / "scripts/gen_t4_wave4_l5_l8.py"
    g = gen.read_text(encoding="utf-8")
    if "image1.png" in g:
        gen.write_text(g.replace("whyhow_pptx/image1.png", "whyhow_pptx/image1.jpeg"), encoding="utf-8")
        print("fixed generator jpeg")


if __name__ == "__main__":
    main()

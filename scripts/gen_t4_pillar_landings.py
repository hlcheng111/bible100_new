# -*- coding: utf-8 -*-
"""Generate T1–T4 pillar landing stubs (wave 0b)."""
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "languages"

PILLARS = [
    {
        "file": "t4_t1_landing.html",
        "code": "T1",
        "title": "約 3:16 佈道法",
        "accent": "#1d4ed8",
        "grad": "linear-gradient(135deg,#0f172a,#1e3a8a)",
        "lessons": [
            ("T4-T1-L1", "A", "動作版總覽（正式課・10 步）", "interactive/t4/T4-T1-L1.html", True),
            ("T4-T1-L2", "B", "罪與悔改", "interactive/t4/T4-T1-L2.html", True),
            ("T4-T1-L3", "B", "獨生子與十字架", "interactive/t4/T4-T1-L3.html", True),
            ("T4-T1-L4", "B", "信而得永生", "interactive/t4/T4-T1-L4.html", True),
            ("T4-T1-L5", "A", "佈道法精選全劇", "interactive/t4/T4-T1-L5.html", True),
            ("T4-T1-L6", "B", "新生活與門訓", "interactive/t4/T4-T1-L6.html", True),
        ],
        "legacy": ("舊 ch1", "cn/T4/chapters/chapter1.html"),
        "blurb": "第一關：記得住、想得通、教得出的救恩骨架。A＝全劇走位；B＝罪／十架／確據／門訓特寫。",
        "media": "媒體位：316 走位圖／overview 短片／PPT 封面（NotebookLM 產出後掛 languages/images/t4/）",
    },
    {
        "file": "t4_t2_landing.html",
        "code": "T2",
        "title": "主禱文",
        "accent": "#059669",
        "grad": "linear-gradient(135deg,#064e3b,#059669)",
        "lessons": [
            ("T4-T2-L1", "A", "全劇＋天上的父（遷 ch5）", "#", False),
            ("T4-T2-L2", "B", "尊名為聖", "#", False),
            ("T4-T2-L3", "B", "國度降臨", "#", False),
            ("T4-T2-L4", "B", "旨意成就", "#", False),
            ("T4-T2-L5", "B", "日用飲食", "#", False),
            ("T4-T2-L6", "B", "免我們的債", "#", False),
            ("T4-T2-L7", "B", "試探／兇惡", "#", False),
            ("T4-T2-L8", "B", "頌讚＋禱告生活", "#", False),
        ],
        "legacy": ("舊 ch5", "cn/T4/chapters/chapter5.html"),
        "blurb": "敬拜禱告柱：A＝全劇；B＝句句跟進。互動殼將套用 T1-L1 樣板（波2）。",
        "media": "媒體位：主禱文全劇圖／影片（待掛）",
    },
    {
        "file": "t4_t3_landing.html",
        "code": "T3",
        "title": "使徒信經",
        "accent": "#d97706",
        "grad": "linear-gradient(135deg,#78350f,#d97706)",
        "lessons": [
            ("T4-T3-L1", "A", "信經總覽（遷 ch9）", "#", False),
            ("T4-T3-L2", "B", "我信上帝", "#", False),
            ("T4-T3-L3", "B", "降生到十架", "#", False),
            ("T4-T3-L4", "B", "復活升天再來", "#", False),
            ("T4-T3-L5", "B", "我信聖靈", "#", False),
            ("T4-T3-L6", "B", "聖而公之教會", "#", False),
            ("T4-T3-L7", "B", "聖徒相通＋赦罪", "#", False),
            ("T4-T3-L8", "B", "身體復活＋永生", "#", False),
        ],
        "legacy": ("舊 ch9", "cn/T4/chapters/chapter9.html"),
        "blurb": "教導教義柱：信經＝地圖非取代聖經。A 遷舊 ch9；B 按信條節點。",
        "media": "媒體位：信經走位圖／影片（待掛）",
    },
    {
        "file": "t4_t4_landing.html",
        "code": "T4",
        "title": "屬靈軍裝",
        "accent": "#6d28d9",
        "grad": "linear-gradient(135deg,#4c1d95,#6d28d9)",
        "lessons": [
            ("T4-T4-L1", "A", "爭戰／穿戴總覽（遷 ch13）", "#", False),
            ("T4-T4-L2", "B", "真理帶子", "#", False),
            ("T4-T4-L3", "B", "公義護心鏡", "#", False),
            ("T4-T4-L4", "B", "平安福音鞋", "#", False),
            ("T4-T4-L5", "B", "信心盾牌", "#", False),
            ("T4-T4-L6", "B", "救恩頭盔", "#", False),
            ("T4-T4-L7", "B", "聖靈寶劍", "#", False),
            ("T4-T4-L8", "A", "穿戴操練全劇", "#", False),
        ],
        "legacy": ("舊 ch13", "cn/T4/chapters/chapter13.html"),
        "blurb": "牧養團契柱：A＝總覽＋穿戴全劇；B＝六件特寫。靈戰細則進 C【牧】。",
        "media": "媒體位：六件裝備圖／影片（待掛）",
    },
]


def render(p):
    rows = []
    for uid, layer, title, href, ready in p["lessons"]:
        link = f'<a href="{href}">開課</a>' if ready else '<span style="color:#94a3b8;">產線中</span>'
        rows.append(
            f"<tr><td><code>{uid}</code></td><td>{layer}</td><td>{title}</td><td>{link}</td></tr>"
        )
    legacy_name, legacy_href = p["legacy"]
    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{p['code']}｜{p['title']} · 柱 Landing</title>
  <style>
    body {{ margin:0; font-family:"Microsoft JhengHei","Microsoft YaHei",sans-serif; background:#f1f5f9; color:#0f172a; font-size:14px; line-height:1.55; }}
    .wrap {{ max-width:920px; margin:0 auto; padding:16px; }}
    .nav {{ background:#1a3a52; color:#fff; border-radius:10px; padding:10px 14px; margin-bottom:14px; font-size:12px; }}
    .nav a {{ color:#a8d4ff; margin-right:12px; text-decoration:none; }}
    .hero {{ background:{p['grad']}; color:#fff; border-radius:14px; padding:22px 18px; margin-bottom:14px; }}
    .hero h1 {{ margin:0 0 8px; font-size:22px; }}
    .hero p {{ margin:0; opacity:.95; }}
    .card {{ background:#fff; border-radius:12px; padding:16px; margin-bottom:12px; box-shadow:0 2px 10px rgba(15,23,42,.06); }}
    h2 {{ margin:0 0 10px; font-size:16px; color:{p['accent']}; }}
    table {{ width:100%; border-collapse:collapse; font-size:13px; }}
    th, td {{ border:1px solid #e2e8f0; padding:8px; text-align:left; vertical-align:top; }}
    th {{ background:#f8fafc; }}
    .media {{ background:#fffbeb; border:1px dashed #f59e0b; border-radius:10px; padding:12px; font-size:12px; color:#92400e; }}
    .btn {{ display:inline-block; background:{p['accent']}; color:#fff !important; padding:10px 14px; border-radius:8px; text-decoration:none; font-size:13px; font-weight:700; }}
    .muted {{ color:#64748b; font-size:12px; }}
  </style>
</head>
<body>
  <div class="wrap">
    <nav class="nav">
      <a href="t4_landing.html">💎 T 總覽</a>
      <a href="t4_t1_landing.html">T1</a>
      <a href="t4_t2_landing.html">T2</a>
      <a href="t4_t3_landing.html">T3</a>
      <a href="t4_t4_landing.html">T4</a>
      <a href="interactive/radiant/t4_index.html">C 工具箱</a>
    </nav>
    <div class="hero">
      <h1>{p['code']}｜{p['title']}</h1>
      <p>{p['blurb']}</p>
    </div>
    <div class="card">
      <h2>本柱課程序列</h2>
      <table>
        <thead><tr><th>unit</th><th>層</th><th>主題</th><th>互動</th></tr></thead>
        <tbody>
          {''.join(rows)}
        </tbody>
      </table>
      <p class="muted" style="margin-top:10px;">舊頁雙軌：<a href="{legacy_href}">{legacy_name}</a> · 工程規劃 <a href="../docs/curriculum/T4_ENGINEERING_PLAN_V1.md">T4_ENGINEERING_PLAN_V1.md</a></p>
    </div>
    <div class="card">
      <h2>路線圖（本柱）</h2>
      <p>先上 A 課上手勢全劇 → 再走 B 跟進 → 需要工具／AI 時進 C。細節見總覽 A／B／C 說明。</p>
      <div class="media" style="margin-top:10px;">{p['media']}</div>
    </div>
    <p><a class="btn" href="{p['lessons'][0][3] if p['lessons'][0][4] else '#'}">▶ 從本柱第 1 課開始</a></p>
  </div>
</body>
</html>
"""


def main():
    for p in PILLARS:
        path = root / p["file"]
        path.write_text(render(p), encoding="utf-8")
        print("wrote", path)


if __name__ == "__main__":
    main()

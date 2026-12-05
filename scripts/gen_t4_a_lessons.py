# -*- coding: utf-8 -*-
"""Generate T2/T3/T4 A-lessons (L1) with legacy text + image galleries from images/t4/."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "languages" / "interactive" / "t4"
IMG = ROOT / "languages" / "images" / "t4"

LESSONS = {
    "T4-T2-L1": {
        "pillar": "t2",
        "logo": "T2",
        "title": "主禱文全劇＋天上的父",
        "layer": "A",
        "old_ch": "../../cn/T4/chapters/chapter5.html",
        "old_label": "舊 ch5",
        "landing": "../../t4_t2_landing.html",
        "next": "../../t4_t2_landing.html",
        "next_label": "回 T2 課表（B 課產線中）",
        "prev": None,
        "verse": "「所以，你們禱告要這樣說：我們在天上的父……」（太 6:9）",
        "hero": "用身體走位把主禱文做成可教的全劇：先認「天上的父」，再走進尊名、國度、日用、赦免與試探。",
        "quotes": [
            ("站在第一個位置。一手按胸部（我們），另一手指向天（在天上），再兩手伸向天（父）。這是一個宣言：我們在天上的父——慈愛、寬容、無條件為兒女犧牲；關係在乎神的揀選。", "舊 ch5｜天上的父"),
            ("對比：我們本是卑微，但被神揀選、救贖；神是極其偉大，我們是極其微小——對神應有正確的態度。", "舊 ch5｜父的真義"),
            ("第二位置：兩手掌一上一下合上（尊），再上下分開至頭及腹處（分別為聖）——願人都尊你的名為聖。", "舊 ch5｜尊名為聖"),
            ("可用四張椅子（或地面標記）擺四個位置，分段走完主禱文，邊做邊默想禱文真義。", "舊 ch5｜走位教學"),
        ],
        "steps": [
            "天上的父：按胸＋指天＋雙手向天",
            "尊你的名為聖：雙手合／分開",
            "國度降臨／旨意行在地上：走位進入「國度」位",
            "日用飲食：雙手領受",
            "免我們的債：伸手赦免／相擁",
            "不叫我們遇見試探：擋／推開",
            "救我們脫離凶惡：護衛姿勢",
            "國度、權柄、榮耀：雙手高舉頌讚",
        ],
        "ref_topics": ["主禱文默想", "詩歌《我們的父親》", "分段椅子走位圖", "越南／多語默想素材"],
        "extract": "t2_ch5_extract.md",
    },
    "T4-T3-L1": {
        "pillar": "t3",
        "logo": "T3",
        "title": "使徒信經全劇總覽",
        "layer": "A",
        "old_ch": "../../cn/T4/chapters/chapter9.html",
        "old_label": "舊 ch9",
        "landing": "../../t4_t3_landing.html",
        "next": "../../t4_t3_landing.html",
        "next_label": "回 T3 課表（B 課產線中）",
        "prev": None,
        "verse": "「我信上帝，全能的父，創造天地的主……我信永生。阿們。」",
        "hero": "使徒信經動作版＝信仰大綱可走位：統一認信、教導大綱、辨異端試金石。本課先跑完全劇骨架。",
        "quotes": [
            ("使徒信經（動作版）目的：讓口中的「我信」配上身體記憶，成為崇拜中的統一認信、教導中的信仰大綱、辨別異端的試金石。", "舊 ch9｜目的"),
            ("基本布局與三角位置有其意義與教導；三位一體是一神的概念，三一神住在信徒裡。", "舊 ch9｜布局／三一"),
            ("為何要讀使徒信經？它把創造、基督、聖靈、教會、赦罪、復活、永生串成一條可教之路。", "舊 ch9｜意義"),
            ("常與十誡、主禱文並列——信、行、禱三柱互相守望。", "舊 ch9｜信經×十誡×主禱文"),
        ],
        "steps": [
            "我信上帝全能的父／創造天地",
            "我信耶穌基督／降生受苦",
            "釘十字架／埋葬／降在陰間",
            "第三天復活／升天／再來審判",
            "我信聖靈",
            "聖而公之教會／聖徒相通",
            "罪得赦免",
            "肉身復活／永生 · 阿們",
        ],
        "ref_topics": ["使徒信經基本真理教導", "三一神住在信徒裡", "辨異端試金石段落", "多語信經對照"],
        "extract": "t3_ch9_extract.md",
    },
    "T4-T4-L1": {
        "pillar": "t4",
        "logo": "T4",
        "title": "屬靈軍裝：爭戰觀與穿戴總覽",
        "layer": "A",
        "old_ch": "../../cn/T4/chapters/chapter13.html",
        "old_label": "舊 ch13",
        "landing": "../../t4_t4_landing.html",
        "next": "../../t4_t4_landing.html",
        "next_label": "回 T4 課表（B 課產線中）",
        "prev": None,
        "verse": "「我的弟兄們，你們要在主裡，靠著他的大能大力作剛強的人。要穿戴神所賜的全副軍裝……」（弗 6:10-11）",
        "hero": "先建立爭戰觀：靠主站穩，不是靠自己硬撐。本課走完整套穿戴總覽；各件裝備細講見 L2–L7，全劇操練見 L8。",
        "quotes": [
            ("以弗所書 6:10-18 是軍裝課的經文脊骨：先「在主裡剛強」，再「穿戴全副軍裝」，好抵擋魔鬼的詭計。", "舊 ch13｜經文"),
            ("動作＋宣言＋解釋三段式：每件裝備先做、再說、再懂——避免只聽理論卻穿不上。", "舊 ch13｜教學節奏"),
            ("爭戰是真實的，但焦點不是獵巫找鬼，而是靠主站穩、以真理帶子束腰，活出福音的平安。", "綱目護欄｜牧者審"),
            ("穿戴是操練：日日讀經禱告、彼此守望，把「盔甲」變成生活習慣，而不是一次性表演。", "舊頁精神｜應用"),
        ],
        "steps": [
            "在主裡剛強（姿勢：站穩）",
            "真理的帶子",
            "公義的護心鏡",
            "平安福音的鞋",
            "信德的盾牌",
            "救恩的頭盔",
            "聖靈的寶劍（神的道）",
            "多方禱告／警醒",
        ],
        "ref_topics": ["六件裝備分圖", "弗 6 多語經文", "穿戴全劇（接 L8）", "反獵巫／牧養提醒"],
        "extract": "t4_ch13_extract.md",
    },
}


def list_imgs(pillar: str, slot: str) -> list[str]:
    d = IMG / pillar / slot
    if not d.exists():
        return []
    return sorted(
        p.name
        for p in d.iterdir()
        if p.suffix.lower() in {".jpg", ".jpeg", ".png", ".gif", ".webp"}
    )


def gallery_js(names: list[str]) -> str:
    return "[" + ",".join(f'"{n}"' for n in names) + "]"


def render_lesson(unit: str, cfg: dict) -> str:
    pillar = cfg["pillar"]
    legacy = list_imgs(pillar, "legacy")
    lesson = list_imgs(pillar, "lesson")
    cover = list_imgs(pillar, "cover")
    # if no cover, use first 2 lesson imgs as hero visuals
    hero_imgs = cover[:2] if cover else lesson[:2]
    hero_slot = "cover" if cover else "lesson"

    quotes_html = "\n".join(
        f'<blockquote class="legacy-quote">{q}<cite>來源：{src}</cite></blockquote>'
        for q, src in cfg["quotes"]
    )
    steps_html = "\n".join(f"<li>{s}</li>" for s in cfg["steps"])
    refs_html = "\n".join(f"<li>{t}</li>" for t in cfg["ref_topics"])
    hero_figs = "\n".join(
        f'<figure style="margin:0;"><img src="../../images/t4/{pillar}/{hero_slot}/{n}" alt="{n}" loading="lazy"></figure>'
        for n in hero_imgs
    )
    next_label = cfg.get("next_label", "下一課 →")
    next_link = f'<a class="btn btn-primary" href="{cfg["next"]}">{next_label}</a>' if cfg["next"] else ""
    active = {f"t{i}": "" for i in range(1, 5)}
    active[pillar] = " active"

    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{unit}｜{cfg["title"]}</title>
  <meta name="bible100-unit" content="{unit}" />
  <link rel="stylesheet" href="css/t4-lesson-shell.css" />
</head>
<body>
  <header class="site-header">
    <div class="container header-inner">
      <div class="header-top">
        <div class="brand">
          <div class="brand-logo">{cfg["logo"]}</div>
          <div>
            <div class="brand-sub">信仰四寶 · {cfg["logo"]} 第一課（{cfg["layer"]}）· 舊頁遷入</div>
            <h1 class="brand-title">{unit}｜{cfg["title"]}</h1>
          </div>
        </div>
        <div class="pill-strip" role="group" aria-label="四寶切換">
          <a href="../../t4_t1_landing.html" class="mini-tab t1{active['t1']}" style="text-decoration:none;">T1 316</a>
          <a href="../../t4_t2_landing.html" class="mini-tab t2{active['t2']}" style="text-decoration:none;">T2 主禱文</a>
          <a href="../../t4_t3_landing.html" class="mini-tab t3{active['t3']}" style="text-decoration:none;">T3 信經</a>
          <a href="../../t4_t4_landing.html" class="mini-tab t4{active['t4']}" style="text-decoration:none;">T4 軍裝</a>
        </div>
      </div>
      <div class="course-chrome">
        <span class="tag-a">{cfg["layer"]}</span>
        <span>{unit}</span>
        <a href="../../t4_landing.html">T 總覽</a>
        <a href="{cfg["landing"]}">{cfg["logo"]} Landing</a>
        <a href="curriculum_table.html">課綱表</a>
        <a href="../radiant/t4_index.html">C 工具箱</a>
        <a href="{cfg["old_ch"]}">{cfg["old_label"]}</a>
        <span style="flex:1 1 auto;"></span>
        {next_link}
      </div>
    </div>
  </header>

  <main class="container stack" style="padding: 16px 0 28px;">
    <section class="hero">
      <h2>{cfg["title"]}</h2>
      <p>{cfg["hero"]}</p>
      <div class="hero-verse">{cfg["verse"]}</div>
    </section>

    <section class="card stack">
      <strong>🖼 課頁主圖（系統圖庫 {pillar}/{hero_slot}）</strong>
      <div class="cover-strip">{hero_figs if hero_figs else '<div class="media-slot">尚無封面圖 · 請放入 languages/images/t4/' + pillar + '/cover/</div>'}</div>
    </section>

    <section class="card stack">
      <strong>✋ 本課走位骨架（A · 口訣勿自創改寫）</strong>
      <ol style="margin:0; padding-left:1.2em; font-size:14px;">{steps_html}</ol>
      <div class="media-slot">互動 SVG 全劇動畫：波 2 先完成「文＋圖遷入」；動畫細節可後續比照 T1-L1 加厚。</div>
    </section>

    <section class="card stack">
      <div style="display:flex; flex-wrap:wrap; justify-content:space-between; gap:8px;">
        <strong>📜 舊課溫暖教導（自 {cfg["old_label"]}）</strong>
        <a href="{cfg["old_ch"]}">開舊頁全文 ↗</a>
      </div>
      <div class="grid-2">{quotes_html}</div>
    </section>

    <section class="card stack">
      <strong>🗂 本課圖廊（legacy 全圖＋lesson PPT 圖）</strong>
      <p style="margin:0; font-size:13px; color:#64748b;">圖庫：<code>languages/images/t4/{pillar}/</code> · 定案 <a href="../../../docs/curriculum/T4_IMAGE_LIBRARY_V1.md">T4_IMAGE_LIBRARY_V1.md</a></p>
      <div><strong style="font-size:13px;">Legacy（{len(legacy)}）</strong><div id="gallery-legacy" class="gallery-grid" style="margin-top:8px;"></div></div>
      <div><strong style="font-size:13px;">Lesson（{len(lesson)}）</strong><div id="gallery-lesson" class="gallery-grid" style="margin-top:8px;"></div></div>
    </section>

    <section class="card stack">
      <strong>📎 無處可塞 → 參考庫</strong>
      <ul style="margin:0; padding-left:1.2em; font-size:13.5px;">{refs_html}</ul>
      <p style="margin:0; font-size:13px;">摘錄：<a href="../../../docs/curriculum/legacy_extracts/{cfg['extract']}">docs/curriculum/legacy_extracts/{cfg['extract']}</a></p>
    </section>

    <div class="footer-nav">
      <a class="btn" href="{cfg["landing"]}">← 回 {cfg["logo"]} Landing</a>
      <a class="btn" href="T4-T1-L1.html">看 T1-L1 範本</a>
      {next_link}
    </div>
  </main>

  <script>
    const BASE = "../../images/t4/{pillar}/";
    const LEGACY = {gallery_js(legacy)};
    const LESSON = {gallery_js(lesson)};
    function fill(id, folder, names) {{
      const el = document.getElementById(id);
      if (!el) return;
      el.innerHTML = names.map(n => {{
        const src = BASE + folder + "/" + n;
        return `<a href="${{src}}" target="_blank" rel="noopener"><img src="${{src}}" alt="${{n}}" loading="lazy"><figcaption>${{n}}</figcaption></a>`;
      }}).join("");
    }}
    document.addEventListener("DOMContentLoaded", () => {{
      fill("gallery-legacy", "legacy", LEGACY);
      fill("gallery-lesson", "lesson", LESSON);
    }});
  </script>
</body>
</html>
"""


def main() -> None:
    for unit, cfg in LESSONS.items():
        path = OUT / f"{unit}.html"
        path.write_text(render_lesson(unit, cfg), encoding="utf-8")
        print("wrote", path.relative_to(ROOT), "legacy", len(list_imgs(cfg["pillar"], "legacy")), "lesson", len(list_imgs(cfg["pillar"], "lesson")))


if __name__ == "__main__":
    main()

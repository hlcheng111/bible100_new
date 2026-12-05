# -*- coding: utf-8 -*-
"""Wave-5 style pillar landings: journey cards + 三句 + FAQ + media strip.

Not bare tables. Pattern follows languages/t4_t1_landing.html (吸入地圖).
Run: python scripts/gen_t4_pillar_landings_v2.py
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "languages"

# img paths relative to languages/
PILLARS = [
    {
        "file": "t4_t1_landing.html",
        "code": "T1",
        "title": "約 3:16 佈道法",
        "eyebrow": "信仰四寶 · T1 · 約 3:16",
        "hero_h1": "六課地圖：先全劇，再拆點，最後能講",
        "hero_p": "每課<strong>主視覺不同</strong>；進課後是<strong>左圖＋右走位</strong>。L2 不用 L1「尋找者／愛」那張。",
        "accent": "#1d4ed8",
        "grad": "linear-gradient(135deg,#0f172a,#1e3a8a 55%,#0e7490)",
        "bg": "linear-gradient(180deg,#e8eefc,#f8fafc 40%,#ecfeff)",
        "chip_n": "6",
        "route": "L1→L2–4→L5→L6",
        "start": "interactive/t4/T4-T1-L1.html",
        "legacy": ("舊 ch1", "cn/T4/chapters/chapter1.html"),
        "three": [
            "記得住：身體先走約 3:16 全劇。",
            "想得通：罪→十架→信→永生，一條線。",
            "教得出：L5 能講一套，L6 能帶生活。",
        ],
        "faq": [
            ("一定要從 L1 開始？", "建議是。L1 建骨架；後面才拆點。"),
            ("課內怎麼用？", "左看整張主視覺，右點「▶ 演示」跟走位。"),
            ("兒童／進深在哪？", "進課後頂層四色分層；不要在 Landing 塞長文。"),
            ("舊講義還在嗎？", "保留雙軌：本頁底有舊 ch 連結。"),
        ],
        "media_note": "封面／短片位：本機已掛課圖；YouTube／Drive 外連可後補，不塞大檔。",
        "media_imgs": [
            "cn/T4/image_t1/image_t1_01.png",
            "cn/T4/image_t1/image_t1_04.png",
            "cn/T4/image_t1/image_t1_03.png",
            "cn/T4/image_t1/image_t1_05.png",
        ],
        "lessons": [
            ("L1", "A", "動作版總覽", "尋找者 · 先建身體記憶", "遊戲形：10 步金範本", "s-gold",
             "cn/T4/image_t1/image_t1_01.png", "interactive/t4/T4-T1-L1.html", "A · 建議先走這課 →"),
            ("L2", "B", "罪與悔改", "轉向者 · 圖＝04（非 316）", "遊戲形：上下鴻溝", "s-drop",
             "cn/T4/image_t1/image_t1_04.png", "interactive/t4/T4-T1-L2.html", "開課：左圖＋右走位 →"),
            ("L3", "B", "獨生子與十架", "賜予者 · 圖＝03", "遊戲形：暗場十架橋", "s-bridge",
             "cn/T4/image_t1/image_t1_03.png", "interactive/t4/T4-T1-L3.html", "開課：左圖＋右成橋 →"),
            ("L4", "B", "信而得永生", "領受者 · 圖＝05", "遊戲形：門外／生命圈", "s-door",
             "cn/T4/image_t1/image_t1_05.png", "interactive/t4/T4-T1-L4.html", "開課：左圖＋右進門 →"),
            ("L5", "A", "佈道法一套", "見證者 · 圖＝06", "遊戲形：四牌", "s-cards",
             "cn/T4/image_t1/image_t1_06.png", "interactive/t4/T4-T1-L5.html", "開課：左圖＋右四牌 →"),
            ("L6", "B", "新生活門訓", "傳揚者 · 圖＝08", "遊戲形：舉手四拍", "s-beat",
             "cn/T4/image_t1/image_t1_08.png", "interactive/t4/T4-T1-L6.html", "開課：左圖＋右四拍 →"),
        ],
        "howto": [
            '先開 <a href="interactive/t4/T4-T1-L1.html">L1 全劇</a>。',
            "L2 起：看<strong>左邊整張主視覺</strong>＋右邊<strong>會動的走位</strong>。",
            "L5 練講一套，L6 練生活四拍。",
        ],
    },
    {
        "file": "t4_t2_landing.html",
        "code": "T2",
        "title": "主禱文",
        "eyebrow": "信仰四寶 · T2 · 主禱文",
        "hero_h1": "八課地圖：先稱父，再走進七求",
        "hero_p": "A＝全劇骨架；B＝一句一課。<strong>金標全 Tab</strong>：左圖右走位＋四層五窗。",
        "accent": "#059669",
        "grad": "linear-gradient(135deg,#064e3b,#059669 55%,#0f766e)",
        "bg": "linear-gradient(180deg,#ecfdf5,#f8fafc 40%,#f0fdf4)",
        "chip_n": "8",
        "route": "L1→願→求→頌 L8",
        "start": "interactive/t4/T4-T2-L1.html",
        "legacy": ("舊 ch5", "cn/T4/chapters/chapter5.html"),
        "three": [
            "先稱「我們在天上的父」，再提求。",
            "七求拆開教：身體記得住比一次背完整段穩。",
            "L8 收束頌讚，並帶回日常禱告表。",
        ],
        "faq": [
            ("A 課跟 B 課差在哪？", "A＝全劇地圖；B＝句句跟進加深。"),
            ("一定要背完整主禱文？", "先穩開場與本課口訣；全文可分段。"),
            ("兒童怎麼教？", "進課選「兒童」層：短句＋動作即可。"),
            ("舊 ch5？", "底欄雙軌保留，備查用。"),
        ],
        "media_note": "媒體位已掛本柱 lesson／legacy 圖；overview 短片可外連。",
        "media_imgs": [
            "images/t4/t2/lesson/1ed1e2b3-991f-41d5-8235-e0448971b649.jpg",
            "images/t4/t2/lesson/14e7b101-54dc-419c-8b5c-1c6d043209c9.jpg",
            "images/t4/t2/lesson/441e0085-ffb7-4946-a53f-3b25739e620c.jpg",
            "images/t4/t2/lesson/d2ae55d6-1035-4064-ac6c-06ab82d3a322.jpg",
        ],
        "lessons": [
            ("L1", "A", "全劇＋天上的父", "兒女／尋求者", "遊戲：四區＋稱父三拍", "s-gold",
             "images/t4/t2/lesson/1ed1e2b3-991f-41d5-8235-e0448971b649.jpg", "interactive/t4/T4-T2-L1.html", "A · 建議先走這課 →"),
            ("L2", "B", "尊名為聖", "高舉者", "遊戲：合掌→分開", "s-cards",
             "images/t4/t2/lesson/14e7b101-54dc-419c-8b5c-1c6d043209c9.jpg", "interactive/t4/T4-T2-L2.html", "開課·金標全 Tab →"),
            ("L3", "B", "國度降臨", "迎王者", "遊戲：王冠升降", "s-bridge",
             "images/t4/t2/lesson/441e0085-ffb7-4946-a53f-3b25739e620c.jpg", "interactive/t4/T4-T2-L3.html", "開課·金標全 Tab →"),
            ("L4", "B", "旨意成就", "順服者", "遊戲：托經→在地→在天", "s-door",
             "images/t4/t2/lesson/d2ae55d6-1035-4064-ac6c-06ab82d3a322.jpg", "interactive/t4/T4-T2-L4.html", "開課·金標全 Tab →"),
            ("L5", "B", "日用飲食", "倚靠者", "遊戲：口前→賜給→感恩", "s-beat",
             "images/t4/t2/lesson/479435ea-c087-4367-9cd6-0de02380e30b.jpg", "interactive/t4/T4-T2-L5.html", "開課·金標全 Tab →"),
            ("L6", "B", "免我們的債", "饒恕者", "遊戲：雙揮免債", "s-drop",
             "images/t4/t2/legacy/image020.jpg", "interactive/t4/T4-T2-L6.html", "開課·金標全 Tab →"),
            ("L7", "B", "試探／兇惡", "儆醒者", "遊戲：離開＋盾", "s-bridge",
             "images/t4/t2/legacy/image024.jpg", "interactive/t4/T4-T2-L7.html", "開課·金標全 Tab →"),
            ("L8", "B", "頌讚＋禱告生活", "頌讚者", "遊戲：國權榮三段", "s-gold",
             "images/t4/t2/lesson/962f5ca6-3c7b-4a0a-8fc8-3a000654840d.jpg", "interactive/t4/T4-T2-L8.html", "開課·金標全 Tab →"),
        ],
        "howto": [
            '先開 <a href="interactive/t4/T4-T2-L1.html">L1 全劇</a>。',
            "L2–L7 一句一課；每課口訣上白板。",
            "L8 串頌讚，訂一週禱告小行動。",
        ],
    },
    {
        "file": "t4_t3_landing.html",
        "code": "T3",
        "title": "使徒信經",
        "eyebrow": "信仰四寶 · T3 · 使徒信經",
        "hero_h1": "八課地圖：信經是認信路，不是考試",
        "hero_p": "A＝全劇地圖；B＝父／子／靈／教會／盼望節點。<strong>金標全 Tab</strong>已齊。",
        "accent": "#d97706",
        "grad": "linear-gradient(135deg,#78350f,#d97706 55%,#b45309)",
        "bg": "linear-gradient(180deg,#fff7ed,#f8fafc 40%,#fffbeb)",
        "chip_n": "8",
        "route": "L1地圖→節點→L8盼望",
        "start": "interactive/t4/T4-T3-L1.html",
        "legacy": ("舊 ch9", "cn/T4/chapters/chapter9.html"),
        "three": [
            "信經＝崇拜認信＋教導大綱，不是羞辱未背熟者的工具。",
            "先全劇，再拆「我信父／子／靈…」。",
            "兒童用短句；異端細圖只進進深／牧者。",
        ],
        "faq": [
            ("信經會取代聖經嗎？", "不會。它是地圖，幫助記得核心認信。"),
            ("一定要一次背完？", "先跟走位與口訣；長文可分段。"),
            ("三一／異端怎麼講？", "標準版不灌；細節進進深／C／牧者。"),
            ("舊 ch9？", "底欄雙軌保留。"),
        ],
        "media_note": "媒體位已掛信經／復活等課圖；短片可外連。",
        "media_imgs": [
            "images/t4/t3/lesson/0e960a71-bc62-446e-aebb-f49b7f6dfcbf.jpg",
            "images/t4/t3/legacy/image010.jpg",
            "images/t4/t3/lesson/16dc7461-8155-4e57-9b9e-8bcfc6e68b0e.jpg",
            "images/t4/t3/lesson/be3382e4-8cc4-4e15-ab50-bcf79e3902b4.jpg",
        ],
        "lessons": [
            ("L1", "A", "信經總覽", "認信者", "遊戲：三段地圖", "s-gold",
             "images/t4/t3/lesson/0e960a71-bc62-446e-aebb-f49b7f6dfcbf.jpg", "interactive/t4/T4-T3-L1.html", "A · 建議先走這課 →"),
            ("L2", "B", "我信上帝（父）", "敬拜創造主", "遊戲：托住天地", "s-cards",
             "images/t4/t3/lesson/7526b73d-ed8e-4a2a-a3a6-0e97e97cc31c.jpg", "interactive/t4/T4-T3-L2.html", "開課·金標全 Tab →"),
            ("L3", "B", "降生到十架", "仰望十架者", "遊戲：降生→十架線", "s-drop",
             "images/t4/t3/legacy/image010.jpg", "interactive/t4/T4-T3-L3.html", "開課·金標全 Tab →"),
            ("L4", "B", "復活升天再來", "盼望者", "遊戲：復活→升天→再來", "s-door",
             "images/t4/t3/lesson/16dc7461-8155-4e57-9b9e-8bcfc6e68b0e.jpg", "interactive/t4/T4-T3-L4.html", "開課·金標全 Tab →"),
            ("L5", "B", "我信聖靈", "同行者", "遊戲：鴿子降臨", "s-bridge",
             "images/t4/t3/lesson/68d748af-48fa-4405-9d6a-7f69938085f9.jpg", "interactive/t4/T4-T3-L5.html", "開課·金標全 Tab →"),
            ("L6", "B", "聖而公之教會", "家中一員", "遊戲：屋頂之家", "s-beat",
             "images/t4/t3/lesson/be3382e4-8cc4-4e15-ab50-bcf79e3902b4.jpg", "interactive/t4/T4-T3-L6.html", "開課·金標全 Tab →"),
            ("L7", "B", "聖徒相通＋赦罪", "相交／得赦", "遊戲：握手＋甩脫", "s-cards",
             "images/t4/t3/legacy/image020.png", "interactive/t4/T4-T3-L7.html", "開課·金標全 Tab →"),
            ("L8", "B", "身體復活＋永生", "永生盼望者", "遊戲：倒下再起＋望天", "s-gold",
             "images/t4/t3/lesson/f6b53c38-4f05-458d-82ff-1fa9a1964c1d.jpg", "interactive/t4/T4-T3-L8.html", "開課·金標全 Tab →"),
        ],
        "howto": [
            '先開 <a href="interactive/t4/T4-T3-L1.html">L1 信經地圖</a>。',
            "L2–L8 按節點走；兒童用短句。",
            "爭議／異端細節：進深或牧者區，不公開羞辱。",
        ],
    },
    {
        "file": "t4_t4_landing.html",
        "code": "T4",
        "title": "屬靈軍裝",
        "eyebrow": "信仰四寶 · T4 · 全副軍裝",
        "hero_h1": "八課地圖：先站穩，再一件件穿",
        "hero_p": "A＝爭戰觀＋六件點名；B＝帶子到寶劍；L8 串全劇。<strong>金標全 Tab</strong>已齊。",
        "accent": "#6d28d9",
        "grad": "linear-gradient(135deg,#4c1d95,#7c3aed 55%,#b45309)",
        "bg": "linear-gradient(180deg,#f5f3ff,#f8fafc 40%,#fff7ed)",
        "chip_n": "8",
        "route": "站穩→六件→L8全劇",
        "start": "interactive/t4/T4-T4-L1.html",
        "legacy": ("舊 ch13", "cn/T4/chapters/chapter13.html"),
        "three": [
            "先在主裡剛強，再穿戴——焦點不是獵巫。",
            "六件可教可走：帶子、護心、鞋、盾、盔、劍。",
            "L8 把操練收成日常 SOP＋禱告。",
        ],
        "faq": [
            ("靈戰會不會嚇到小孩？", "兒童層用「站穩、穿好跟耶穌」；勿恐嚇。"),
            ("精神疾病怎麼辦？", "轉介牧養／專業；勿一律當鬼附。"),
            ("一定要一次穿完六件？", "L1 點名地圖；L2–L7 一件一課；L8 再串。"),
            ("舊 ch13？", "底欄雙軌保留。"),
        ],
        "media_note": "媒體位已掛六件課圖；示範片可外連 YouTube／Drive。",
        "media_imgs": [
            "images/t4/t4/lesson/1f3afc77-ef50-4168-b28a-75c6016a613a.jpg",
            "images/t4/t4/lesson/27299743-2126-48d5-a5f2-3d1607c8db9a.jpg",
            "images/t4/t4/lesson/33ab4861-d0a3-4805-96fb-149fb5f85ecc.jpg",
            "images/t4/t4/lesson/fc8fc9eb-6119-4096-9db3-f41407d3e52a.jpg",
        ],
        "lessons": [
            ("L1", "A", "爭戰觀與穿戴總覽", "站穩者", "遊戲：站穩＋六件點名", "s-gold",
             "images/t4/t4/lesson/1f3afc77-ef50-4168-b28a-75c6016a613a.jpg", "interactive/t4/T4-T4-L1.html", "A · 建議先走這課 →"),
            ("L2", "B", "真理帶子", "束腰者", "遊戲：束帶子", "s-cards",
             "images/t4/t4/lesson/cdff2b8b-486d-4eae-80ab-090eb7661007.jpg", "interactive/t4/T4-T4-L2.html", "開課·金標全 Tab →"),
            ("L3", "B", "公義護心鏡", "護心者", "遊戲：護心鏡", "s-drop",
             "images/t4/t4/lesson/27299743-2126-48d5-a5f2-3d1607c8db9a.jpg", "interactive/t4/T4-T4-L3.html", "開課·金標全 Tab →"),
            ("L4", "B", "平安福音鞋", "使者", "遊戲：穿鞋踏出", "s-door",
             "images/t4/t4/lesson/33ab4861-d0a3-4805-96fb-149fb5f85ecc.jpg", "interactive/t4/T4-T4-L4.html", "開課·金標全 Tab →"),
            ("L5", "B", "信心盾牌", "舉盾者", "遊戲：舉盾滅火", "s-bridge",
             "images/t4/t4/lesson/79a0e0a6-b2a5-4cab-91d0-db5ac7b887f7.jpg", "interactive/t4/T4-T4-L5.html", "開課·金標全 Tab →"),
            ("L6", "B", "救恩頭盔", "戴盔者", "遊戲：戴盔守護", "s-beat",
             "images/t4/t4/lesson/5dc3f88c-282a-43ec-a4d0-db4d76c133d2.jpg", "interactive/t4/T4-T4-L6.html", "開課·金標全 Tab →"),
            ("L7", "B", "聖靈寶劍", "持劍者", "遊戲：持劍／持經", "s-cards",
             "images/t4/t4/lesson/abe988bb-6b60-4119-844e-255dc8feb201.jpg", "interactive/t4/T4-T4-L7.html", "開課·金標全 Tab →"),
            ("L8", "A", "穿戴操練全劇", "全副穿戴者", "遊戲：六件串穿＋禱告", "s-gold",
             "images/t4/t4/lesson/fc8fc9eb-6119-4096-9db3-f41407d3e52a.jpg", "interactive/t4/T4-T4-L8.html", "開課·金標全 Tab →"),
        ],
        "howto": [
            '先開 <a href="interactive/t4/T4-T4-L1.html">L1 站穩＋六件</a>。',
            "L2–L7 一件一課，每週帶走一小步。",
            "L8 串全劇，寫下日常穿戴 SOP。",
        ],
    },
]


CSS = """
    :root{ --ink:#0f172a; --muted:#475569; --line:#dbe3f0; --accent:ACCENT; }
    *{box-sizing:border-box}
    body{
      margin:0; color:var(--ink); font-size:15px; line-height:1.5;
      font-family:"Microsoft JhengHei","Noto Sans TC","Segoe UI",sans-serif;
      background:BG;
    }
    a{color:var(--accent)}
    .wrap{max-width:760px; margin:0 auto; padding:12px 12px 40px}
    .nav{
      display:flex; flex-wrap:wrap; gap:8px 12px; align-items:center;
      background:#0f172a; color:#e2e8f0; border-radius:12px; padding:10px 12px; margin-bottom:12px; font-size:13px;
    }
    .nav a{color:#93c5fd; font-weight:700; text-decoration:none}
    .nav a.on{color:#fde68a}
    .hero{
      border-radius:18px; color:#fff; margin-bottom:14px;
      background:GRAD;
      padding:18px 16px 16px;
    }
    .hero .eyebrow{font-size:12px; font-weight:800; color:#fde68a; margin-bottom:6px}
    .hero h1{margin:0 0 8px; font-size:clamp(22px,5vw,28px); line-height:1.25; font-weight:900}
    .hero p{margin:0 0 12px; font-size:14.5px; opacity:.95}
    .cta{display:flex; flex-wrap:wrap; gap:8px}
    .btn{
      display:inline-flex; align-items:center; border-radius:10px; padding:11px 14px;
      font-weight:800; font-size:14px; text-decoration:none !important; border:0;
    }
    .btn-gold{background:#fbbf24; color:#111}
    .btn-ghost{background:rgba(255,255,255,.14); color:#fff; border:1px solid rgba(255,255,255,.25)}
    .chips{display:flex; flex-wrap:wrap; gap:8px; margin:0 0 14px}
    .chip{
      background:#fff; border:1px solid var(--line); border-radius:999px;
      padding:7px 12px; font-size:13px; font-weight:800; color:#1e3a8a;
    }
    .chip b{color:var(--accent); margin-right:4px}
    h2{margin:0 0 4px; font-size:18px}
    .sub{margin:0 0 12px; color:var(--muted); font-size:13.5px}
    .three{
      display:grid; gap:8px; margin:0 0 14px;
      grid-template-columns:repeat(3,minmax(0,1fr));
    }
    @media(max-width:640px){.three{grid-template-columns:1fr}}
    .three .cell{
      background:#fff; border:1px solid var(--line); border-radius:14px; padding:12px;
      font-size:13.5px; font-weight:700; line-height:1.45;
      box-shadow:0 2px 8px rgba(15,23,42,.04);
    }
    .three .cell b{display:block; font-size:11px; color:var(--accent); margin-bottom:4px; font-weight:900}
    .journey{display:grid; gap:12px}
    .lesson{
      display:grid; grid-template-columns:148px 1fr; gap:0; align-items:stretch;
      background:#fff; border:2px solid var(--line); border-radius:16px; overflow:hidden;
      text-decoration:none !important; color:inherit;
      box-shadow:0 3px 12px rgba(15,23,42,.05);
    }
    .lesson:hover{border-color:#93c5fd; transform:translateY(-1px)}
    .lesson .pic{
      background:#0f172a; display:flex; flex-direction:column; min-height:168px;
      border-right:1px solid #1e293b;
    }
    .lesson .pic img{
      width:100%; flex:1; min-height:110px; object-fit:contain; object-position:center top;
      background:#0f172a; display:block;
    }
    .lesson .shape{
      padding:8px 6px; text-align:center; font-size:11px; font-weight:900; color:#fff;
      line-height:1.3;
    }
    .s-gold{background:#b45309}
    .s-drop{background:#b91c1c}
    .s-bridge{background:#1e3a8a}
    .s-door{background:#047857}
    .s-cards{background:#1d4ed8}
    .s-beat{background:#c2410c}
    .lesson .info{padding:12px 14px; display:flex; flex-direction:column; justify-content:center; gap:4px}
    .lesson .badge{
      display:inline-block; align-self:flex-start; background:var(--accent); color:#fff;
      font-size:12px; font-weight:900; padding:3px 8px; border-radius:8px;
    }
    .lesson .layer{font-size:11px; font-weight:800; color:var(--muted)}
    .lesson strong{font-size:17px; line-height:1.3}
    .lesson .meta{font-size:13px; color:var(--muted)}
    .lesson .go{font-size:13px; font-weight:800; color:var(--accent); margin-top:4px}
    .howto,.faq,.media{
      margin-top:16px; background:#fff; border:1px solid var(--line); border-radius:14px; padding:14px;
    }
    .howto ol{margin:8px 0 0; padding-left:20px; font-size:14px}
    .howto li{margin:6px 0}
    .faq details{border-top:1px solid var(--line); padding:10px 0}
    .faq details:first-of-type{border-top:0; padding-top:4px}
    .faq summary{font-weight:800; cursor:pointer; color:#0f172a}
    .faq p{margin:8px 0 0; font-size:13.5px; color:var(--muted); line-height:1.5}
    .media-strip{display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:8px; margin-top:10px}
    @media(max-width:560px){.media-strip{grid-template-columns:1fr 1fr}}
    .media-strip figure{margin:0; background:#0f172a; border-radius:10px; overflow:hidden; border:1px solid #1e293b}
    .media-strip img{width:100%; height:88px; object-fit:contain; display:block; background:#0f172a}
    .foot{margin-top:14px; font-size:12px; color:var(--muted)}
    @media(max-width:480px){
      .lesson{grid-template-columns:1fr}
      .lesson .pic{min-height:200px; border-right:0; border-bottom:1px solid #1e293b}
      .lesson .pic img{min-height:160px}
    }
"""


def render(p: dict) -> str:
    css = (
        CSS.replace("ACCENT", p["accent"])
        .replace("BG", p["bg"])
        .replace("GRAD", p["grad"])
    )
    code = p["code"]
    nav = f"""
    <nav class="nav">
      <a href="t4_landing.html">💎 T 總覽</a>
      <a href="t4_t1_landing.html" class="{'on' if code=='T1' else ''}">T1</a>
      <a href="t4_t2_landing.html" class="{'on' if code=='T2' else ''}">T2</a>
      <a href="t4_t3_landing.html" class="{'on' if code=='T3' else ''}">T3</a>
      <a href="t4_t4_landing.html" class="{'on' if code=='T4' else ''}">T4</a>
      <a href="interactive/radiant/t4_index.html">C 工具</a>
    </nav>"""

    three = "".join(
        f'<div class="cell"><b>本柱 {i}</b>{t}</div>'
        for i, t in enumerate(p["three"], 1)
    )
    cards = []
    for ln, layer, title, meta, shape, sc, img, href, go in p["lessons"]:
        cards.append(
            f"""
        <a class="lesson" href="{href}">
          <div class="pic">
            <img src="{img}" alt="{ln} 主視覺" loading="lazy">
            <div class="shape {sc}">{shape}</div>
          </div>
          <div class="info">
            <span class="badge">{ln}</span>
            <span class="layer">{layer} · 金標全 Tab</span>
            <strong>{title}</strong>
            <div class="meta">{meta}</div>
            <div class="go">{go}</div>
          </div>
        </a>"""
        )
    howto = "".join(f"<li>{x}</li>" for x in p["howto"])
    faq = "".join(
        f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in p["faq"]
    )
    media = "".join(
        f'<figure><img src="{src}" alt="媒體預覽" loading="lazy"></figure>'
        for src in p["media_imgs"]
    )
    leg_label, leg_href = p["legacy"]
    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{code}｜{p['title']} · 柱 Landing</title>
  <style>
{css}
  </style>
</head>
<body>
  <div class="wrap">
{nav}

    <header class="hero">
      <div class="eyebrow">{p['eyebrow']}</div>
      <h1>{p['hero_h1']}</h1>
      <p>{p['hero_p']}</p>
      <div class="cta">
        <a class="btn btn-gold" href="{p['start']}">▶ 從 L1 開始</a>
        <a class="btn btn-ghost" href="#map">看課程序列</a>
      </div>
    </header>

    <div class="chips">
      <span class="chip"><b>{p['chip_n']}</b>課定案</span>
      <span class="chip"><b>路線</b>{p['route']}</span>
      <span class="chip"><b>課內</b>左圖右走位</span>
      <span class="chip"><b>附</b>四層＋五窗</span>
    </div>

    <section aria-label="本柱三句">
      <h2>本柱三句</h2>
      <p class="sub">進課前先對齊這三句；細節在課裡做。</p>
      <div class="three">{three}</div>
    </section>

    <section id="map">
      <h2>吸入地圖（點卡片開課）</h2>
      <p class="sub">左欄＝整張主視覺（object-fit:contain，不裁半截）；色條＝本課遊戲形狀。</p>
      <div class="journey">{''.join(cards)}</div>
    </section>

    <div class="howto">
      <strong>小白三步</strong>
      <ol>{howto}</ol>
    </div>

    <div class="faq">
      <strong>常見問答</strong>
      {faq}
    </div>

    <div class="media">
      <strong>媒體預覽</strong>
      <p class="sub" style="margin:6px 0 0">{p['media_note']}</p>
      <div class="media-strip">{media}</div>
    </div>

    <p class="foot">舊頁雙軌：<a href="{leg_href}">{leg_label}</a> ·
      規劃 <a href="../docs/curriculum/T4_ENGINEERING_PLAN_V1.md">T4_ENGINEERING_PLAN_V1</a> ·
      <a href="t4_landing.html">回 T 總覽</a></p>
  </div>
</body>
</html>
"""


def main() -> None:
    for p in PILLARS:
        path = OUT / p["file"]
        html = render(p)
        path.write_text(html, encoding="utf-8")
        need = ["吸入地圖", "本柱三句", "常見問答", "媒體預覽", "journey", "object-fit:contain"]
        miss = [n for n in need if n not in html]
        print(f"OK {path.name} bytes={path.stat().st_size} miss={miss or '-'}")


if __name__ == "__main__":
    main()

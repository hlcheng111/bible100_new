# -*- coding: utf-8 -*-
from pagekit import *

FILE = "0-3-levels-pedagogy-assessment.html"

L_BLOOM = W("英維基 Bloom's taxonomy", "Bloom's_taxonomy")
L_CONG = W("英維基 Congregational singing", "Congregational_singing")
L_ABIDE = W("英維基 Abide with Me", "Abide_with_Me")
L_SURVEY = W("英維基 When I Survey the Wondrous Cross", "When_I_Survey_the_Wondrous_Cross")
L_LOGY = W("英維基 Hymnology", "Hymnology")
B_1COR = bib("林前 14:15", "1 Corinthians 14:15")


def build():
    p = dict(code="0.3", door="INTRO", zh="課程分級、教學法與評估", en="Levels, Pedagogy & Assessment", type_label="INTRO 導論型",
             lens_badge="看法 13 學習 · 14 公共", route_badge="站內路線：新手第一站（待編號）")
    p["lead"] = ("同一首詩，初學的人問「好不好唱」，進深的人問「為什麼這樣寫」，領詩的人問「怎樣帶人唱」。"
                 "這一科把本站的學習分成初階、中階、高階三級，說明怎樣教、怎樣量，並借用教育學的 Bloom 分類法作對照。")
    hook = "我們唱「與主同住」的時候，同一首詩，每個人看到的東西不一樣——這就是「分級」要幫你理清的事。"
    p["opening"] = opening(
        hook,
        '<blockquote>Abide with me; fast falls the eventide;<br>The darkness deepens; Lord, with me abide.<br>When other helpers fail and comforts flee,<br>Help of the helpless, O abide with me.</blockquote>'
        '<p class="zh-t">Henry Francis Lyte（1847）第一節（英文原詞，公有領域）。站內詩頁題為「與主同住」。</p>',
        '<p style="margin:0 0 6px">%s %s St. Olaf Cantorei 與會眾合唱《Abide With Me》</p>'
        '<p class="zh-t">先聽一遍，不要看譜。再聽第二遍：你聽到幾個聲部？歌詞是哪一句最打動你？這兩個問題的難度不同，就是「級」。</p>'
        '<div class="player" data-player></div>' % (yt_btn("kkXI-8no9ZE"), med("YouTube", yt_url("kkXI-8no9ZE"))),
        '<blockquote>這卻怎麼樣呢？我要用靈禱告，也要用悟性禱告；我要用靈歌唱，也要用悟性歌唱。<br>—— 林前 14:15（和合本）</blockquote>' + B_1COR,
        '<span class="pending">名人引文待補</span>'
        '<blockquote>Despite its broad application, the taxonomy has also faced criticism, particularly regarding the hierarchical structure of cognitive skills and its implications for teaching and assessment practices.</blockquote>'
        '<p class="zh-t"><b>這是維基對 Bloom 分類法的評述，不是某位名人的話。</b>意譯：雖然應用很廣，分類法也受到批評，主要是針對認知技能的層級結構，以及它對教學與評估的影響。</p>'
        + L_BLOOM)

    neighbors = [
        dict(label="0.1 甚麼是實用聖詩學", sub="先認識三個詞", href="0-1-what-is-practical-hymnology.html"),
        dict(label="0.2 學習地圖", sub="十五種看法", href="0-2-learning-map-15-lenses.html"),
        dict(label="D02.9 會眾音樂教育", sub="教會裡怎樣教唱", href="D02-9-congregational-music-education.html"),
        dict(label="D01.4 領詩", sub="帶領會眾唱", href="D01-4-song-leading.html"),
        dict(label="F01 一曲多科", sub="綜合練習", href="F01-one-song-many-disciplines-workshop.html"),
        dict(label="F04 畢業製作", sub="最高階的作品", href="F04-capstone-project-hymn-resource-book.html"),
    ]
    intro = ('<p>本站把學習分成三級：<strong>初階賞析</strong>（唱得出、說得出感受）、<strong>中階分析</strong>（看得出詞、曲、經文與歷史）、'
             '<strong>高階創作與領導</strong>（能選詩、帶人唱、寫作或編輯）。<b>這三級是本站的設計，屬詮釋，不是學術標準。</b>'
             '教學評估則借用教育學的 <strong>Bloom 分類法</strong>作對照，幫助老師把「要學生做到什麼」說清楚。</p>')
    three = [
        ("為什麼要分級", "初學的人和教會領袖需要的東西不同。分級讓小白不被嚇到，也讓進深的人有路可走。"),
        ("學完你能做什麼", "能說出三級各學什麼；能為一首詩設計三個不同難度的問題；知道怎樣用日記、報告、作品集評估學習。"),
        ("這科不做什麼", "不給學員打分數標準答案；評分表仍待編（見 5.4）；不取代教會或學校自己的評估制度。"),
    ]
    who = [("小白", "先看第 2 段的三級樓梯，找出你在哪一級。"),
           ("教者", "備課時用 3.2 的三級對照表，為同一首詩設計三個問題。"),
           ("學者", "想查 Bloom 分類法與評估，請看第 5 段的證據三層與資料清單。")]
    s1 = std_s1("d1", "0.3", "課程分級、教學法與評估", "你在這裡 · 怎樣學、怎樣量", neighbors, DOORS["INTRO"]["c"],
                "導論的第三站：0.1 認識詞，0.2 看地圖，0.3 決定怎樣走、怎樣量。方塊都可以點。", intro, three, who)

    stairs = """<svg viewBox="0 0 640 260" role="img" aria-labelledby="d2aT d2aD" width="640">
<title id="d2aT">三級學習樓梯</title>
<desc id="d2aD">三級階梯由左下往右上：初階賞析、中階分析、高階創作與領導，每級下面寫著可以做的事。</desc>
<g font-family="inherit" text-anchor="middle">
<rect x="20" y="170" width="190" height="70" rx="10" fill="#ecfdf5" stroke="#15803d" stroke-width="2.4"/>
<text x="115" y="198" font-size="17" font-weight="800" fill="#166534">初階 · 賞析</text><text x="115" y="222" font-size="12" fill="#166534">唱得出 · 說得出感受</text>
<rect x="225" y="110" width="190" height="130" rx="10" fill="#fef3c7" stroke="#b45309" stroke-width="2.4"/>
<text x="320" y="150" font-size="17" font-weight="800" fill="#92400e">中階 · 分析</text><text x="320" y="176" font-size="12" fill="#78350f">看得出詞、曲、經文、歷史</text>
<rect x="430" y="50" width="190" height="190" rx="10" fill="#ede9fe" stroke="#6d28d9" stroke-width="2.4"/>
<text x="525" y="100" font-size="17" font-weight="800" fill="#5b21b6">高階 · 創作與領導</text><text x="525" y="126" font-size="12" fill="#4c1d95">能選詩、帶人唱、寫與編</text>
</g>
<text x="320" y="24" font-size="13" fill="#5b4fa3" text-anchor="middle">同一首詩，每一級問不同的問題</text>
</svg>"""
    domains = """<svg viewBox="0 0 640 170" role="img" aria-labelledby="d2bT d2bD" width="640">
<title id="d2bT">唱詩同時用到想、感、唱三種學習</title>
<desc id="d2bD">三個方塊並排：想（認知）、感（情意）、唱（動作），中間以加號連接，下面是林前 14:15 的連結。</desc>
<g font-family="inherit" text-anchor="middle">
<rect x="14" y="30" width="190" height="92" rx="14" fill="#ecfeff" stroke="#0e7490" stroke-width="2.4"/>
<text x="109" y="68" font-size="18" font-weight="800" fill="#155e75">想</text><text x="109" y="92" font-size="12" fill="#155e75">認知 Cognitive</text><text x="109" y="110" font-size="11" fill="#155e75">悟性歌唱</text>
<rect x="225" y="30" width="190" height="92" rx="14" fill="#fff1f2" stroke="#be185d" stroke-width="2.4"/>
<text x="320" y="68" font-size="18" font-weight="800" fill="#9d174d">感</text><text x="320" y="92" font-size="12" fill="#9d174d">情意 Affective</text><text x="320" y="110" font-size="11" fill="#9d174d">靈裡歌唱</text>
<rect x="436" y="30" width="190" height="92" rx="14" fill="#fef3c7" stroke="#b45309" stroke-width="2.4"/>
<text x="531" y="68" font-size="18" font-weight="800" fill="#92400e">唱</text><text x="531" y="92" font-size="12" fill="#92400e">動作 Psychomotor</text><text x="531" y="110" font-size="11" fill="#92400e">開口、呼吸、節奏</text>
<text x="214" y="82" font-size="22" font-weight="800" fill="#6d28d9">+</text><text x="425" y="82" font-size="22" font-weight="800" fill="#6d28d9">+</text>
<text x="320" y="152" font-size="12" fill="#5b4fa3">三個領域是 Bloom 的分法（維基）；與「唱詩」的對應是本站詮釋</text>
</g></svg>"""
    s2 = '<div class="dgrid">\n' + figure(stairs, "<b>圖 A · 三級：</b>每一級問的問題不同；高階不是「更好」，而是責任更大。三級是本站設計，不是外部標準。") + "\n" + figure(
        domains, "<b>圖 B · 三種學習：</b>Bloom 分類法把學習目標分成認知、情意、動作三個領域。唱詩同時用到三者；林前 14:15「用靈歌唱、也用悟性歌唱」可作討論起點，但這是本站詮釋。") + "\n</div>"
    s2 += callout("小提醒：", "維基記載 Bloom 分類法也受批評，特別是認知層級是否真的由低到高。本站只借它「把目標說清楚」的用處，不把它當定律。", "warn")

    t = tree("課程分級", [
        ("三級", ["初階賞析", "中階分析", "高階創作領導"]),
        ("怎麼教", ["同一首詩三問", "會眾參與", "示範與跟唱"]),
        ("怎麼量", ["唱詩日記", "稜鏡報告", "作品集", "實習"]),
    ])
    r31 = [
        ["分級<div class=\"en-s\">Levels</div>", "不知道自己從哪一級開始", "林前 14:15", "與主同住", evc(1, [L_BLOOM, B_1COR])],
        ["學習目標<div class=\"en-s\">Learning objectives</div>", "只說「要學好」，不知道學到什麼", "—", "—", evc(1, [L_BLOOM])],
        ["會眾教唱<div class=\"en-s\">Congregational singing</div>", "不清楚會眾怎樣參與、怎樣學唱", "—", "—", evc(1, [L_CONG])],
        ["唱詩日記<div class=\"en-s\">Hymn journal</div>", "不知道日記寫什麼", "—", "與主同住", evc(2, [], "本站設計，待細化")],
        ["稜鏡報告<div class=\"en-s\">Prism report</div>", "怎樣用十五看法寫一份報告", "—", "—", evc(2, [], "本站設計，待細化")],
        ["作品集與實習<div class=\"en-s\">Portfolio &amp; practicum</div>", "高階怎樣證明學會", "—", "—", evc(3, [], "評分表待編")],
    ]
    r32 = [
        ["初階<br>賞析", "唱得出；說得出感受；知道詩的名字與出處", "「第一句是向誰說的？哪一句最打動你？」", "唱詩日記（一段話）", "記得、理解（約略對應 Remember / Understand，詮釋）", evc(1, [L_BLOOM], "Bloom 的名稱可核對")],
        ["中階<br>分析", "看得出詞、曲、經文、歷史；能用十五看法分析", "「作者是誰？曲調哪一年？背後是哪段經文？」", "稜鏡報告（對一首詩寫一頁）", "應用、分析（約略對應 Apply / Analyze，詮釋）", evc(1, [L_BLOOM, L_ABIDE], "名稱與史實可核對")],
        ["高階<br>創作領導", "能選詩、帶人唱、寫作或編輯；為教會作決定", "「這個主日該選哪首？怎樣帶會眾唱？」", "作品集與實習（待編評分表）", "評估、創造（約略對應 Evaluate / Create，詮釋）", evc(2, [L_BLOOM], "對應為詮釋")],
    ]
    sub32 = sub("3.2 三級對照表（INTRO 導論型）",
                "<p>Bloom 分類法的名稱取自維基；「三級」的內容與對應是本站設計，可以討論、調整。</p>"
                + table(["級別", "學習者能做什麼", "例題（以《與主同住》）", "怎樣評估", "對照 Bloom", "證據 · 查證連結"], r32)
                + callout("界線：", "Bloom 在 2001 年修訂版把「Synthesis」改為「Create」，並重排最高兩級。本站只借名稱，不要求每首詩都走完六級。", "warn"),
                block_tag="科型專屬 · INTRO")
    p["s3"] = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("與主同住", "Abide with Me · Eventide", "hymn_most_0095", [
        ("曲調", "EVENTIDE（W. H. Monk，1861）"), ("詞", "Henry Francis Lyte（1847）"), ("經文背景", "路 24:29"), ("格律", "10 10 10 10")],
        vf("曲名、年份、經文背景") + "：見 " + L_ABIDE,
        extra_note="維基記：Vaughan Williams 為 1925 年《Songs of Praise》所寫的加花聲部（descant）。")
    c2 = hymn_card("每逢思念奇妙十架", "When I Survey the Wondrous Cross", "hymn_most_0045", [
        ("詞", "Isaac Watts（1707）"), ("經文背景", "加 6:14")],
        vf("作者、年份、經文背景") + "：見 " + L_SURVEY,
        extra_note="用來示範第二個三級問題；是否在你們教會常唱，請自己判斷。")
    r41 = [
        ["初階：唱得出", "第一節哪一句最打動你？", "說得出感受即可，不需對錯", evc(2, [], "教學問題（本站設計）")],
        ["中階：看得出", "Lyte 在哪一年寫這首詩？Monk 的曲調叫什麼名字？背後是哪段經文？", "答案：1847；EVENTIDE（1861）；路 24:29", evc(1, [L_ABIDE])],
        ["高階：帶得出", "如果主日要唱，你會怎樣介紹？要不要加花聲部？誰來領？", "沒有標準答案；須由牧者與同工判斷", evc(2, [L_ABIDE], "教學問題（本站設計）")],
        ["對照：Hymnology 的看法", "維基（Hymnology）：1885 年 James King 調查 52 本聖公宗詩集，《Abide with Me》出現在其中 49 本", "說明這首詩流傳很廣；但流傳廣不等於一定適合你的會眾", evc(1, [L_LOGY])],
    ]
    f4 = flow(steps4(("初階", "唱、說感受"), ("中階", "查詞曲經文"), ("高階", "選詩帶人"), ("評估", "日記・報告・作品集")), "#c2410c")
    sub41 = sub("4.1 同一首詩，三級問題", table(["級別", "問題", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>同一首詩可以問三種問題。</strong>問題越深，需要的準備越多。<span class="ev l2">詮釋（本站設計）</span></li>
<li><strong>評估要先寫目標。</strong>Bloom 分類法的用處是讓老師先說清楚「要學生做到什麼」。<span class="ev l1">可核對</span></li>
<li><strong>會眾教唱不只是教師的事。</strong>維基說會眾詩「largely the invention of the Protestant Reformation」（見 Congregational singing，屬維基的概括說法），所以教唱本身也有歷史。<span class="ev l1">可核對</span></li>
</ol>""")
    p["s4"] = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "Bloom 分類法的名稱、年份、三個領域與 2001 年修訂（英維基）；Abide with Me 的作者、年份、曲調與經文背景（英維基）；林前 14:15 經文（和合本）。",
        "三級（初階／中階／高階）的內容與對應；Bloom 與唱詩的對照；唱詩日記與稜鏡報告的作法。",
        "三級是否適合各年齡與各教會；稜鏡報告與作品集的評分表；實習怎樣安排。",
        ['<a href="0-1-what-is-practical-hymnology.html">0.1 甚麼是實用聖詩學（站內）</a>', '<a href="0-2-learning-map-15-lenses.html">0.2 學習地圖（站內）</a>',
         '<a href="../Applied-Hymnology/index.html">8 週工作坊（站內）</a>', '<a href="../prisms/prism_13_learning.html">十五看法 · 13 學習（站內）</a>',
         '<a href="../units/index.html">12 課單元（站內）</a>'],
        [wiki_li("Bloom's taxonomy", "Bloom's_taxonomy", OK), wiki_li("Congregational singing", "Congregational_singing", OK),
         wiki_li("Abide with Me", "Abide_with_Me", OK), wiki_li("When I Survey the Wondrous Cross", "When_I_Survey_the_Wondrous_Cross"),
         wiki_li("Hymnology", "Hymnology"),
         ext_li("BibleGateway 和合本：林前 14 章", bg_url("1 Corinthians 14"))],
        [yt_li("kkXI-8no9ZE", "St. Olaf Cantorei and Congregation：Abide With Me")],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "唱詩日記與稜鏡報告範本 %s" % ev(3, "待製作"), "三級評分表 %s" % ev(3, "待編")],
        ["分級 · Levels", "賞析 · Appreciation", "分析 · Analysis", "創作與領導 · Creation & leadership", "學習目標 · Learning objectives",
         "Bloom 分類法 · Bloom's taxonomy", "評估 · Assessment", "唱詩日記 · Hymn journal", "作品集 · Portfolio", "實習 · Practicum"],
        ["三級是本站設計，不是學術或教會標準；各神學院、教會有自己的課程制度。",
         "Bloom 分類法也受批評；本站只借用它的名稱，不假設認知由低到高必然成立。",
         '<span class="pending">待核</span> 三級評分表、唱詩日記範本、稜鏡報告範本。'])

    s6 = std_s6(steps4(("看", "練習 A：三問題"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：為一首詩寫三個問題 · 5 分鐘 · 個人", "選一首你最熟的詩，為它寫三個問題：一個初階、一個中階、一個高階。",
                 "初階：……中階：……高階：……"),
                ("② 配對小遊戲：這個動作在哪一級？", "答案是本站設計的三級對照（3.2），屬第二層「詮釋」。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你們教會的教唱，目前停在哪一級？下一步要往哪裡走？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "為一課聖詩設計一張「三級問題卡」：每級至少兩題，並寫下怎樣評估。"),
                '<a href="../Applied-Hymnology/index.html">打開 8 週工作坊 →</a>',
                [("本站的三級是什麼？", "初階賞析、中階分析、高階創作與領導；是本站設計，不是學術標準。"),
                 ("Bloom 分類法的三個領域是什麼？", "認知（knowledge-based）、情意（emotion-based）、動作（action-based）。"),
                 ("2001 年修訂版把最高層改成什麼？", "Create（原來是 Synthesis），並與 Evaluate 的順序對調。"),
                 ("為什麼三級還不能直接用來打分？", "評分表仍待編；三級只是學習方向，不是成績制度。")],
                [("0-1-what-is-practical-hymnology.html", "同門 · 上一科", "0.1 甚麼是實用聖詩學", "回到三個詞"),
                 ("0-2-learning-map-15-lenses.html", "同門 · 地圖", "0.2 學習地圖", "十五種看法"),
                 ("D01-4-song-leading.html", "跨門 · 教會", "D01.4 領詩", "把教學用到帶領上")] + STD_NEXT_TAIL)
    pairs = [("唱得出、說得出感受", "初階 賞析"), ("看得出詞、曲、經文、歷史", "中階 分析"),
             ("能選詩、帶人唱、寫作或編輯", "高階 創作領導"), ("Bloom 的三個領域之一，代表知識", "認知"),
             ("Bloom 2001 修訂版新的最高層", "Create")]
    opts = ["初階 賞析", "中階 分析", "高階 創作領導", "認知", "Create"]
    return finish(p, s1, s2, p["s3"], p["s4"], s5, s6, pairs, opts)

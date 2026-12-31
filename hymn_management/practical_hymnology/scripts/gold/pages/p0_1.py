# -*- coding: utf-8 -*-
from pagekit import *

FILE = "0-1-what-is-practical-hymnology.html"

L_HYMN = W("英維基 Hymn", "Hymn")
L_LOGY = W("英維基 Hymnology", "Hymnology")
L_BOOK = W("英維基 Hymnal", "Hymnal")
L_OGOD = W("英維基 O God, Our Help in Ages Past", "O_God,_Our_Help_in_Ages_Past")
L_JOY = W("英維基 Joy to the World", "Joy_to_the_World")
L_WATTS = W("英維基 Isaac Watts", "Isaac_Watts")
B_COL = bib("西 3:16", "Colossians 3:16")
B_EPH = bib("弗 5:19", "Ephesians 5:19")


def build():
    p = dict(code="0.1", door="INTRO", zh="甚麼是實用聖詩學", en="What Is Practical Hymnology?", type_label="INTRO 導論型",
             lens_badge="看法 01–15 · 入門總覽", route_badge="站內路線：新手第一站（待編號）")
    p["lead"] = ("每個禮拜我們都在唱詩，卻很少停下來問：唱詩、寫詩、教人唱詩，到底算是一門什麼學問？"
                 "這一科用三個英文詞（hymn、hymnody、hymnology）說清楚，再告訴你本站「實用」兩個字的意思：唱得懂、教得出、帶得動、寫得來。")
    hook = "我們唱「千古保障」的時候，唱的是三百年前一位牧師寫的詩篇改寫——這首詩從哪來、為什麼這樣唱，就是這一科要問的事。"
    p["opening"] = opening(
        hook,
        '<blockquote>O God, our help in ages past,<br>Our hope for years to come,<br>Our shelter from the stormy blast,<br>And our eternal home.</blockquote>'
        '<p class="zh-t">Isaac Watts 的詩篇 90 編寫（英文原詞，公有領域）。站內詩頁題為「千古保障」。</p>',
        '<p style="margin:0 0 6px">%s %s St. Olaf Cantorei 與會眾合唱《Abide With Me》</p>'
        '<p style="margin:0 0 6px">%s %s Hymn History：Olney Hymns、Newton 與 Cowper <span class="pending">頻道與內容待標</span></p>'
        '<p class="zh-t">先聽第一個：這是會眾與詩班一起唱的聖詩。第二個是講聖詩歷史的影片，不是詩的演唱。</p>'
        '<div class="player" data-player></div>' % (
            yt_btn("kkXI-8no9ZE"), med("YouTube", yt_url("kkXI-8no9ZE")),
            yt_btn("0LjEfJ8xJ1A"), med("YouTube", yt_url("0LjEfJ8xJ1A"))),
        '<blockquote>當用各樣的智慧，把基督的道理豐豐富富的存在心裡，用詩章、頌詞、靈歌，彼此教導，互相勸戒，心被恩感，歌頌神。<br>—— 西 3:16（和合本）</blockquote>'
        + B_COL,
        '<blockquote>In all periods of the Church\'s history, the theology of the people has been chiefly molded by their hymns.</blockquote>'
        '<p class="zh-t"><b>意譯：</b>在教會歷史的每個時期，信徒的神學主要是被他們唱的詩塑造的。<br>'
        '—— 禮儀學者 Massey H. Shepherd；<b>此句由英維基 Hymnal 條目引述，原書出處本站未核對</b> <span class="pending">原書頁碼待補</span></p>'
        + L_BOOK)

    neighbors = [
        dict(label="0.2 學習地圖", sub="十五種看法一覽", href="0-2-learning-map-15-lenses.html"),
        dict(label="0.3 分級與評估", sub="怎樣教、怎樣量", href="0-3-levels-pedagogy-assessment.html"),
        dict(label="A06.1 聖詩風格", sub="聖詩有哪幾種樣子", href="A06-1-hymn-styles.html"),
        dict(label="B01.1 文學賞析", sub="把詞當詩來讀", href="B01-1-literary-appreciation.html"),
        dict(label="C02.1 神論", sub="詩裡的神觀", href="C02-1-doctrine-of-god.html"),
        dict(label="D01.3 詩歌選擇", sub="敬拜選詩原則", href="D01-3-song-selection.html"),
        dict(label="F01 一曲多科", sub="把各科合起來", href="F01-one-song-many-disciplines-workshop.html"),
    ]
    intro = ('<p><strong>實用聖詩學</strong>是本站的用語。維基上對應的詞條是<strong>聖詩學（Hymnology）</strong>，意思是對聖詩的學術研究；'
             '本站加上「實用」，是要把這門學問接到教會的日常：<strong>唱、教、帶、寫</strong>。這一科不教技術，只幫你認清三個詞和一張地圖。</p>')
    three = [
        ("為什麼要先讀這科", "很多人把「詩歌」「聖詩」「讚美詩」混著用。先分清三個詞，後面 110 科才不會迷路。"),
        ("學完你能做什麼", "能用一句話分別說出 hymn、hymnody、hymnology、hymnal；知道自己最想從哪一扇門開始。"),
        ("這科不做什麼", "不評哪種詩歌比較屬靈；不教讀譜或神學細節（分別見 A01.1、C 區）；不代替牧者的牧養判斷。"),
    ]
    who = [("小白", "先看第 2 段的三個詞圖，再聽開場的詩，想一想你最熟的一首。"),
           ("教者", "備課要向新同工介紹「為什麼要學聖詩」時，可直接用 3.2 的用語表。"),
           ("學者", "想查來源，請看第 5 段的證據三層與資料清單。")]
    s1 = std_s1("d1", "0.1", "甚麼是實用聖詩學", "你在這裡 · 總覽入口", neighbors, DOORS["INTRO"]["c"],
                "導論像山脈的山口：往音樂、文字、信仰、教會、人生、綜合六個方向都從這裡走出去。方塊都可以點。",
                intro, three, who)

    svg = """<svg viewBox="0 0 640 230" role="img" aria-labelledby="d2aT d2aD" width="640">
<title id="d2aT">聖詩、聖詩實踐、聖詩學的關係</title>
<desc id="d2aD">左邊一首聖詩，中間是唱與寫的實踐，右邊是研究；下面是詩集把許多首聖詩收在一起。三者用箭頭相連。</desc>
<defs><marker id="d2ar" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#c2410c"/></marker></defs>
<g font-family="inherit" text-anchor="middle">
<rect x="14" y="40" width="170" height="92" rx="14" fill="#fff7ed" stroke="#c2410c" stroke-width="2.4"/>
<text x="99" y="76" font-size="18" font-weight="800" fill="#9a3412">聖詩</text><text x="99" y="98" font-size="13" fill="#7c2d12">Hymn</text><text x="99" y="120" font-size="12" fill="#7c2d12">讚美神的歌</text>
<rect x="235" y="40" width="170" height="92" rx="14" fill="#fef3c7" stroke="#b45309" stroke-width="2.4"/>
<text x="320" y="76" font-size="18" font-weight="800" fill="#92400e">聖詩實踐</text><text x="320" y="98" font-size="13" fill="#78350f">Hymnody</text><text x="320" y="120" font-size="12" fill="#78350f">唱與寫的實踐</text>
<rect x="456" y="40" width="170" height="92" rx="14" fill="#ede9fe" stroke="#6d28d9" stroke-width="2.4"/>
<text x="541" y="76" font-size="18" font-weight="800" fill="#5b21b6">聖詩學</text><text x="541" y="98" font-size="13" fill="#4c1d95">Hymnology</text><text x="541" y="120" font-size="12" fill="#4c1d95">學術研究</text>
<rect x="150" y="168" width="340" height="46" rx="12" fill="#ecfeff" stroke="#0e7490" stroke-width="2.4"/>
<text x="320" y="196" font-size="15" font-weight="800" fill="#155e75">詩集 Hymnal · 把許多首聖詩收成一本</text>
</g>
<g stroke="#c2410c" stroke-width="3" fill="none" marker-end="url(#d2ar)"><line x1="186" y1="86" x2="230" y2="86"/><line x1="407" y1="86" x2="451" y2="86"/><line x1="320" y1="134" x2="320" y2="164"/></g>
<text x="208" y="76" font-size="11" fill="#9a3412" text-anchor="middle">唱、寫</text><text x="429" y="76" font-size="11" fill="#5b21b6" text-anchor="middle">研究</text>
</svg>"""
    steps = steps4(("唱", "會眾詩、詩班、獨唱：先唱得出"), ("懂", "詞、曲、經文、歷史：再看懂"),
                   ("帶", "選詩、領詩、教人唱：能帶人"), ("寫", "改寫、翻譯、創作：能寫出來"))
    s2 = figure(svg, "<b>圖 A · 三個詞：</b>維基把「唱或寫聖詩」稱為 hymnody，把「研究聖詩」稱為 hymnology，把「許多首聖詩收成的書」稱為 hymnal。"
                "箭頭是本站的教學順序，不是維基的定義。") + "\n" + flow(steps, "#c2410c")
    s2 += callout("小提醒：", "「實用」兩個字是本站加的；維基的條目是 Hymnology。四個動作「唱、懂、帶、寫」是本站的教學框架，屬詮釋，可以討論。", "warn")

    t = tree("實用聖詩學", [
        ("是什麼", ["聖詩 Hymn", "聖詩實踐 Hymnody", "聖詩學 Hymnology", "詩集 Hymnal"]),
        ("為誰", ["小白會眾", "教者與帶領人", "學者與研究者", "牧長與教會"]),
        ("怎麼用", ["唱：唱得懂", "教：教得出", "帶：帶得動", "寫：寫得來"]),
    ])
    r31 = [
        ["聖詩<div class=\"en-s\">Hymn</div>", "分不清聖詩、詩歌、讚美詩", "西 3:16", "千古保障", evc(1, [L_HYMN, B_COL])],
        ["聖詩學<div class=\"en-s\">Hymnology</div>", "以為是很深的專門學問", "—", "—", evc(1, [L_LOGY])],
        ["詩集<div class=\"en-s\">Hymnal</div>", "不知道詩本怎樣編出來", "—", "—", evc(1, [L_BOOK])],
        ["聖經與聖詩<div class=\"en-s\">Scripture &amp; hymn</div>", "不知道教會為什麼唱詩", "弗 5:19", "普世歡騰", evc(1, [L_HYMN, B_EPH])],
        ["詩篇改寫<div class=\"en-s\">Psalm paraphrase</div>", "不知道西方聖詩怎樣來自詩篇", "詩 90、98", "千古保障；普世歡騰", evc(1, [L_OGOD, L_JOY])],
        ["華人處境<div class=\"en-s\">Chinese context</div>", "華語聖詩的來源與翻譯", "—", "—", evc(3, [], "本頁未逐條查證，待補")],
    ]
    r32 = [
        ["hymn", "聖詩", "維基：為崇拜或禱告而寫的歌，常是向神的讚美", "「A hymn is a type of song … specifically written for the purpose of adoration or prayer」", evc(1, [L_HYMN])],
        ["hymnody", "聖詩實踐", "唱或寫聖詩這件事", "「The singing or composition of hymns is called hymnody」", evc(1, [L_HYMN])],
        ["hymnal", "詩集", "把聖詩收成冊（常有譜）", "「A hymnal … is a collection of hymns, usually in the form of a book」", evc(1, [L_BOOK])],
        ["hymnist／hymnodist", "寫詩的人", "維基：寫聖詩的人", "「A writer of hymns is known as a hymnist or hymnodist」", evc(1, [L_HYMN])],
        ["hymnology", "聖詩學", "對宗教歌曲的學術研究", "維基：研究聖詩的歷史、詩人、詞曲關係、詞曲演變與風格爭論", evc(1, [L_LOGY])],
        ["實用聖詩學", "本站用語", "把聖詩學接到唱、教、帶、寫", "（本站定義，維基沒有此詞）", evc(2, [], "詮釋")],
    ]
    sub32 = sub("3.2 用語對照（INTRO 導論型）",
                "<p>左欄是詞，右欄是維基怎麼說。引號內為維基英文原句（節錄），中文為本站意譯。</p>"
                + table(["詞", "一句話", "意思", "維基原句／說明", "證據 · 查證連結"], r32)
                + callout("界線：", "維基也提醒：hymnology 並不是一門有自己概念與術語的獨立學科，而是「研究文字」與「研究音樂」兩條路的合稱。"
                          "所以本站不假設「學聖詩學」只有一種方法。", "warn"), block_tag="科型專屬 · INTRO")
    p["s3"] = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("千古保障", "O God, Our Help in Ages Past", "hymn_most_0084", [
        ("詞", "Isaac Watts（1708 年的詩篇 90 編寫）"), ("曲調", "ST. ANNE（William Croft，1708）"),
        ("格律", "C.M. 86.86"), ("經文背景", "詩 90")],
        vf("作者、年份、曲調、第一句由 Our 改為 O 的來歷") + "：見 " + L_OGOD,
        extra_note="維基記：此詩收在 Watts《The Psalms of David Imitated in the Language of the New Testament》（1719）；1738 年 John Wesley 把第一句由「Our God」改成「O God」。")
    c2 = hymn_card("普世歡騰，救主降臨", "Joy to the World", "hymn_most_0029", [
        ("詞", "Isaac Watts（1719）"), ("曲調", "ANTIOCH（Lowell Mason 1848 編，傳為 Handel 曲調）"),
        ("經文背景", "詩 98；創 3"), ("原題", "The Messiah's Coming and Kingdom")],
        vf("作者、年份、原題、經文背景、曲調歸屬") + "：見 " + L_JOY,
        extra_note="維基說曲調「傳為 Handel」，Mason 只是 1848 年的編曲；歸屬是否確實本站不下定論。")
    r41 = [
        ["hymn（詩本身）", "Watts 的文字是詩篇 90 的基督徒式改寫", "維基：收在 1719 年詩集，其中他改寫了整本詩篇（除十二篇外）", evc(1, [L_OGOD])],
        ["hymnody（唱與寫）", "加拿大等地的陣亡將士紀念日禮拜常唱此詩", "維基記載為 Remembrance Day 常用", evc(1, [L_OGOD])],
        ["hymnal（編詩集）", "1738 年 Wesley 的詩集把「Our」改成「O」", "一句之差，就是編輯怎樣改詩", evc(1, [L_OGOD])],
        ["hymnology（研究）", "詞曲怎麼配起來的？St. Anne 本來為詩篇 62 的版本而寫", "詞與曲後來才相遇", evc(1, [L_OGOD])],
    ]
    sub41 = sub("4.1 用四個詞看同一首詩", table(["看法", "在《千古保障》裡的例子", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>同一首詩可以用四個詞來問。</strong>是什麼詩？怎麼唱？怎麼編進詩集？怎麼研究？<span class="ev l1">可核對</span></li>
<li><strong>西方聖詩常來自詩篇。</strong>《千古保障》（詩 90）與《普世歡騰》（詩 98）都是 Watts 的詩篇改寫，維基都有記載。<span class="ev l1">可核對</span></li>
<li><strong>學問不離會眾。</strong>詩要被唱，才是聖詩；研究的目的是幫人唱得更明白（本站觀察）。<span class="ev l2">詮釋</span></li>
</ol>""")
    f4 = flow(steps4(("hymn", "這是什麼詩？"), ("hymnody", "怎麼唱、怎麼寫？"), ("hymnal", "怎麼編進詩本？"), ("hymnology", "怎麼研究它？")), "#c2410c")
    p["s4"] = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "Hymn、Hymnology、Hymnal 的定義與原句（英維基）；《千古保障》與《普世歡騰》的作者、年份、經文背景與曲調（英維基）；西 3:16、弗 5:19 經文（和合本）。",
        "「唱、懂、帶、寫」四個動作的教學順序；「實用聖詩學」這個詞的定義；Shepherd 之言與聖詩教導信仰的推論。",
        "Shepherd 原句的原書出處；華語聖詩的歷史與翻譯；站內十五看法與本科的對應是否需要調整。",
        ['<a href="../learn_landing.html">科目庫 · 七門總覽（站內）</a>', '<a href="0-2-learning-map-15-lenses.html">0.2 學習地圖（站內）</a>',
         '<a href="0-3-levels-pedagogy-assessment.html">0.3 課程分級、教學法與評估（站內）</a>',
         '<a href="../prisms/index.html">十五種看法（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Hymn", "Hymn", OK), wiki_li("Hymnology", "Hymnology", OK), wiki_li("Hymnal", "Hymnal", OK),
         wiki_li("O God, Our Help in Ages Past", "O_God,_Our_Help_in_Ages_Past", OK),
         wiki_li("Joy to the World", "Joy_to_the_World", OK), wiki_li("Isaac Watts", "Isaac_Watts"),
         ext_li("BibleGateway 和合本：西 3 章", bg_url("Colossians 3")),
         ext_li("The Hymn Society in the United States and Canada", "https://thehymnsociety.org/"),
         ext_li("The Hymn Society of Great Britain and Ireland", "https://hymnsocietygbi.org.uk/")],
        [yt_li("kkXI-8no9ZE", "St. Olaf Cantorei and Congregation：Abide With Me"),
         yt_btn("0LjEfJ8xJ1A") + ' <a href="%s" target="_blank" rel="noopener">Hymn History：Olney Hymns, Newton and Cowper</a> %s <span class="pending">頻道待標</span>' % (yt_url("0LjEfJ8xJ1A"), OK)],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "三個詞對照卡（可列印） %s" % ev(3, "待製作")],
        ["聖詩 · Hymn", "聖詩實踐 · Hymnody", "聖詩學 · Hymnology", "詩集 · Hymnal", "詩人 · Hymnist", "詩篇改寫 · Psalm paraphrase", "詩本編輯 · Hymnal editing", "會眾詩 · Congregational hymn"],
        ["各教會對「聖詩」「詩歌」「敬拜歌曲」的用詞不同；本站並列，不以單一用語為準。",
         "維基記載某些傳統（如 exclusive psalmody）只唱詩篇、不唱人寫的詩；是否採用屬教會立場，本站不下結論。",
         '<span class="pending">待核</span> Shepherd 原句出處；華語聖詩的歷史條目。'])

    s6 = std_s6(steps4(("看", "練習 A：三個詞說一首"), ("玩", "配對小遊戲"), ("說", "練習 B：小組討論"), ("備", "練習 C：備課")),
                ("① 練習 A：用三個詞說一首詩 · 5 分鐘 · 個人", "選一首你最熟的詩，分別用 hymn、hymnody、hymnology 各寫一句話。",
                 "這首詩是……我們怎麼唱它……如果要研究它，我會問……"),
                ("② 配對小遊戲：這句話在說哪個詞？", "答案取自 3.2 的維基定義（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你們教會裡，「選詩的人」「領詩的人」「編詩集的人」是同一批人嗎？各自需要懂什麼？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 5 分鐘的「三個詞」開場，給新同工聽：先唱一段，再用三個詞各問一個問題。"),
                '<a href="0-2-learning-map-15-lenses.html">打開 0.2 學習地圖 →</a>',
                [("hymn 和 hymnody 有什麼不同？", "hymn 是那首歌；hymnody 是唱或寫聖詩的實踐。"),
                 ("維基怎樣說 hymnology 是什麼？", "對宗教歌曲的學術研究，涵蓋歷史、詩人、詞曲關係與風格爭論；它其實包含研究文字與研究音樂兩條路。"),
                 ("「實用」兩個字是誰加的？", "本站加的，意思是把學問接到教會日常；維基沒有「實用聖詩學」這個詞條。"),
                 ("為什麼不能只靠 AI 起草的內容？", "AI 草稿未經人審，須由老師或牧者審閱後才可作教材。")],
                [("0-2-learning-map-15-lenses.html", "同門 · 下一科", "0.2 學習地圖", "十五種看法怎樣看一首詩"),
                 ("0-3-levels-pedagogy-assessment.html", "同門 · 教學", "0.3 分級與評估", "怎樣分級、教、評量"),
                 ("A06-1-hymn-styles.html", "跨門 · 音樂", "A06.1 聖詩風格", "聖詩有哪幾種樣子")] + STD_NEXT_TAIL)
    pairs = [("唱或寫聖詩這件事", "聖詩實踐 Hymnody"), ("對聖詩的學術研究", "聖詩學 Hymnology"),
             ("把許多首聖詩收成一本書", "詩集 Hymnal"), ("為崇拜或禱告而寫、讚美神的歌", "聖詩 Hymn"),
             ("寫聖詩的人", "詩人 Hymnist")]
    opts = ["聖詩 Hymn", "聖詩實踐 Hymnody", "詩集 Hymnal", "聖詩學 Hymnology", "詩人 Hymnist"]
    return finish(p, s1, s2, p["s3"], p["s4"], s5, s6, pairs, opts)

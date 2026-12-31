# -*- coding: utf-8 -*-
from pagekit import *

FILE = "C02-3-pneumatology.html"

L_HS = W("英維基 Holy Spirit in Christianity", "Holy_Spirit_in_Christianity")
L_COME = W("英維基 Come Down, O Love Divine", "Come_Down,_O_Love_Divine")
L_BREATHE = W("英維基 Breathe on Me, Breath of God", "Breathe_on_Me,_Breath_of_God")
L_VENI = W("英維基 Veni Creator Spiritus", "Veni_Creator_Spiritus")
B_JOHN = bib("約 20:22", "John 20:22")
B_GEN = bib("創 2:7", "Genesis 2:7")
B_ACTS = bib("徒 2:4", "Acts 2:4")
YT_SEARCH = "https://www.youtube.com/results?search_query=Breathe+on+me+Breath+of+God+hymn"


def build():
    p = dict(code="C02.3", door="THEO", zh="聖靈論", en="Pneumatology", type_label="THEO 信仰概念型",
             lens_badge="看法 02 神學 · 01 聖經", route_badge="站內路線：信仰與神學（待編號）")
    p["lead"] = ("聖靈論問的是：聖靈是誰？聖詩裡有許多祈求聖靈降臨的禱告。這一科用兩首站內的詩，"
                 "看詩怎樣用「氣息」「愛」來稱呼聖靈，並知道主流與非三一論的看法不同。")
    hook = "我們唱「靈氣吹我」的時候，詩人 Hatch 想的是創世記裡神吹氣造人，以及五旬節的靈：維基說他用簡單的字，指向這兩個故事。"
    p["opening"] = opening(
        hook,
        '<blockquote>Breathe on me, Breath of God,<br>Fill me with life anew,<br>That I may love what Thou dost love,<br>And do what Thou wouldst do.</blockquote>'
        '<p class="zh-t">Edwin Hatch 的詞（1876；公有領域）第一節。站內詩頁題為「靈氣吹我」。</p>',
        '<p style="margin:0 0 6px">%s <a href="%s" target="_blank" rel="noopener">到 YouTube 搜尋這首詩</a></p>'
        '<p class="zh-t"><span class="pending">影片待補</span>本站尚未挑選可核對的演唱版本；請搜尋後自行判斷。</p>' % (med("YouTube", YT_SEARCH), YT_SEARCH),
        '<blockquote>說了這話，就向他們吹一口氣，說：你們受聖靈！<br>—— 約 20:22（和合本）</blockquote>' + B_JOHN + ' ' + B_GEN,
        '<span class="pending">名人引文待補</span>'
        '<blockquote>In Christian theology, pneumatology is the study of the Holy Spirit.</blockquote>'
        '<p class="zh-t"><b>這是維基對「聖靈論」的描述，不是名人金句。</b>意譯：在基督教神學中，聖靈論是研究聖靈的學問。</p>' + L_HS)

    neighbors = [
        dict(label="C02.1 神論", sub="一位神", href="C02-1-doctrine-of-god.html"),
        dict(label="C02.2 基督論", sub="耶穌是誰", href="C02-2-christology.html"),
        dict(label="C02.4 救恩論", sub="得救的意義", href="C02-4-soteriology.html"),
        dict(label="C02.5 教會論", sub="教會是什麼", href="C02-5-ecclesiology.html"),
        dict(label="C02.8 禱告", sub="向神說話", href="C02-8-prayer.html"),
        dict(label="D01.9 節期與教會年曆", sub="五旬節在哪裡", href="D01-9-church-year-festivals.html"),
    ]
    intro = ('<p><strong>聖靈論（Pneumatology）</strong>這一科問的是：聖靈是誰？維基說，在主流的三一論基督教中，聖靈是三位一體的第三位格；不接受三一論的基督徒，對聖靈的看法則有很大分別。'
             '本科只做三件事：<b>看詩怎樣稱呼聖靈、看詩的經文背景、知道有不同的看法</b>。</p>')
    three = [
        ("為什麼要學", "許多詩是向聖靈的禱告；知道詩用什麼字稱呼聖靈，才能唱得明白。"),
        ("學完你能做什麼", "能說出聖靈論是什麼；能在詩裡找出「氣息」「愛」等稱呼；知道不同傳統有不同的看法。"),
        ("這科不做什麼", "不判斷哪個宗派對聖靈的教導對；不教屬靈恩賜的全部；不取代牧者或神學老師。"),
    ]
    who = [("小白", "先看開場《靈氣吹我》與約 20:22，再看 3.2。"),
           ("教者", "帶人讀詩時，用 4.1 的兩首詩看「氣息」與「愛」。"),
           ("學者", "想查來源，請看第 5 段與英維基各條目。")]
    s1 = std_s1("d1", "C02.3", "聖靈論", "你在這裡 · 聖靈是誰", neighbors, DOORS["THEO"]["c"],
                "聖靈論在信仰門的教義區：前面是神論、基督論，後面是救恩論、教會論。方塊都可以點。", intro, three, who)

    f2 = flow(steps4(("讀詩", "詩怎樣稱呼聖靈"), ("找經文", "氣息、風、火"), ("看節期", "五旬節"), ("再核對", "各傳統說法")), "#b45309")
    s2 = f2 + "\n" + callout("小提醒：", "維基說，不接受三一論的基督徒，對聖靈的看法和主流有很大分別。本頁只列維基的描述，不作裁決；請按你所屬教會的教導，並與牧者討論。", "warn")

    t = tree("聖靈論", [
        ("稱呼", ["聖靈", "保惠師", "基督的靈"]),
        ("象徵", ["氣息", "風", "愛"]),
        ("詩歌", ["靈氣吹我", "神愛，懇求降臨", "五旬節"]),
    ])
    r31 = [
        ["聖靈論<div class=\"en-s\">Pneumatology</div>", "研究聖靈的學問", "徒 2:4", "—", evc(1, [L_HS, B_ACTS])],
        ["第三位格<div class=\"en-s\">Third Person</div>", "主流三一論中的聖靈", "—", "—", evc(1, [L_HS])],
        ["保惠師<div class=\"en-s\">Paraclete</div>", "新約中聖靈的稱呼之一", "—", "—", evc(1, [L_HS])],
        ["氣息<div class=\"en-s\">Breath</div>", "創造與五旬節的象徵", "創 2:7；約 20:22", "靈氣吹我", evc(1, [L_BREATHE, B_GEN, B_JOHN])],
        ["愛<div class=\"en-s\">Love</div>", "向聖靈的呼求", "—", "神愛，懇求降臨", evc(1, [L_COME])],
        ["五旬節<div class=\"en-s\">Pentecost</div>", "紀念聖靈降臨的節期", "徒 2:4", "神愛，懇求降臨", evc(1, [L_COME, B_ACTS])],
    ]
    r32 = [
        ["聖靈論<div class=\"en-s\">Pneumatology</div>", "維基：基督教神學中，研究聖靈的學問", "—", "—", evc(1, [L_HS], "可核對")],
        ["三位一體<div class=\"en-s\">Trinity</div>", "維基：主流三一論中，聖靈是三位一體的第三位格", "—", "—", evc(1, [L_HS], "可核對")],
        ["不同看法<div class=\"en-s\">Nontrinitarian views</div>", "維基：不接受三一論的基督徒，對聖靈的看法與主流有很大分別", "—", "—", evc(1, [L_HS], "可核對")],
        ["聖靈的稱呼<div class=\"en-s\">Names</div>", "維基：新約稱聖靈為基督的靈、真理的靈、保惠師（Paraclete）", "—", "—", evc(1, [L_HS], "可核對")],
        ["詩呼求聖靈<div class=\"en-s\">Invocation</div>", "維基：《神愛，懇求降臨》通常在五旬節唱，是向神求進入信徒心裡的呼求", "—", "神愛，懇求降臨", evc(1, [L_COME], "可核對")],
        ["詩指向創造與五旬節<div class=\"en-s\">Creation and Pentecost</div>", "維基：《靈氣吹我》的用字指向創世記造人，與五旬節的氣息", "創 2:7；約 20:22", "靈氣吹我", evc(1, [L_BREATHE, B_GEN, B_JOHN], "可核對")],
    ]
    sub32 = sub("3.2 聖靈論五詞（THEO 信仰概念型）",
                "<p>下表取自英維基對各條目的描述；<b>不是完整的聖靈論，只列讀聖詩最常用的幾個詞</b>。</p>"
                + table(["詞", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "各宗派對聖靈的工作與恩賜看法不同；本表不評價，也不取代教會的教導。", "warn"),
                block_tag="科型專屬 · THEO")
    s3 = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("靈氣吹我", "Breathe on Me, Breath of God", "hymn_most_0126", [
        ("詞", "Edwin Hatch；英國國教牧師與古典學教授（維基）"), ("出版", "私下出版約 1876–1878 年（維基兩處年份略有出入），1886 年公開出版"),
        ("曲", "站內詩庫標 TRENTHAM；維基：Robert Jackson 的曲，但有評論者批評用此曲"), ("經文", "指向創造與五旬節的氣息（維基）")],
        vf("Hatch、1886 公開出版、Trentham、創造與五旬節") + "：見 " + L_BREATHE,
        extra_note="私下出版的年份維基有兩個說法，教學時請說「約 1876–1878 年」，不要說死某一年。")
    c2 = hymn_card("神愛，懇求降臨", "Come Down, O Love Divine", "hymn_most_0059", [
        ("詞", "意大利詩 Discendi amor santo；Bianco da Siena（1350–1399）（維基）"), ("英譯", "Richard Frederick Littledale；1861 年譯，1867 年出版（維基）"),
        ("曲", "DOWN AMPNEY；Ralph Vaughan Williams，1906 年 The English Hymnal（維基）"), ("用在", "通常在五旬節唱（維基）")],
        vf("Bianco、Littledale 1861/1867、Vaughan Williams 1906、五旬節") + "：見 " + L_COME,
        extra_note="維基說這是一首向神求「進入信徒心裡」的呼求，不是對聖靈的教義說明。")
    r41 = [
        ["靈氣吹我（0126）", "「氣息」：指向創 2:7 與約 20:22", "英維基 Breathe on Me", evc(1, [L_BREATHE])],
        ["神愛，懇求降臨（0059）", "「愛」：向神的呼求；五旬節", "英維基 Come Down, O Love Divine", evc(1, [L_COME])],
        ["古老的聖靈詩：Veni Creator", "維基：傳統上歸於 Rabanus Maurus；路德以它為基礎寫了 1524 年的詩", "英維基 Veni Creator Spiritus", evc(1, [L_VENI])],
    ]
    sub41 = sub("4.1 站內兩首（與一首古詩）：聖靈在詩裡", table(["聖詩", "聖靈論上的看點", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>詩可以用「氣息」稱呼聖靈。</strong>維基說《靈氣吹我》的用字指向創世記與五旬節。<span class="ev l1">可核對</span></li>
<li><strong>詩也可以是向神的呼求。</strong>維基說《神愛，懇求降臨》是求神進入信徒心裡。<span class="ev l1">可核對</span></li>
<li><strong>五旬節與聖靈詩常連在一起。</strong>維基說兩首都與五旬節有關；各教會是否以此為主要節期，本頁不作討論。<span class="ev l2">詮釋</span></li>
</ol>""")
    f4 = flow(steps4(("讀", "讀這首詩"), ("找稱呼", "氣息？愛？"), ("找經文", "創 2:7、約 20:22"), ("比傳統", "各自怎樣用")), "#b45309")
    s4 = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "Holy Spirit in Christianity、Come Down O Love Divine、Breathe on Me Breath of God、Veni Creator Spiritus（英維基）；約 20:22、創 2:7、徒 2:4（和合本）。",
        "「氣息」「愛」等稱呼的比較；詩例與聖靈論概念的對應。",
        "各宗派的聖靈論表述；屬靈恩賜；詩句的神學分析；中譯詩本與英文原詩的差異。",
        ['<a href="C02-2-christology.html">C02.2 基督論（站內）</a>', '<a href="C02-5-ecclesiology.html">C02.5 教會論（站內）</a>',
         '<a href="D01-9-church-year-festivals.html">D01.9 節期與教會年曆（站內）</a>', '<a href="../prisms/prism_02_theology.html">十五看法 · 02 神學（站內）</a>',
         '<a href="../prisms/prism_01_scripture.html">十五看法 · 01 聖經（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Holy Spirit in Christianity", "Holy_Spirit_in_Christianity", OK), wiki_li("Come Down, O Love Divine", "Come_Down,_O_Love_Divine", OK),
         wiki_li("Breathe on Me, Breath of God", "Breathe_on_Me,_Breath_of_God", OK), wiki_li("Veni Creator Spiritus", "Veni_Creator_Spiritus", OK),
         ext_li("BibleGateway 和合本：約翰福音 20 章", bg_url("John 20"))],
        ['<span class="pending">影片待補</span> 《靈氣吹我》演唱版本待挑選'],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "聖靈稱呼對照卡（可列印） %s" % ev(3, "待製作")],
        ["聖靈論 · Pneumatology", "聖靈 · Holy Spirit", "三位一體 · Trinity", "保惠師 · Paraclete", "氣息 · Breath", "五旬節 · Pentecost",
         "呼求 · Invocation", "創造 · Creation", "愛 · Love", "禱告 · Prayer"],
        ["各宗派對聖靈的看法不同；本頁不作裁決。",
         "「氣息」「愛」的比較是教學歸納，不是維基的原話。",
         '<span class="pending">待核</span> 各宗派的聖靈論；中文詩本與英文原詩的差異。'])

    s6 = std_s6(steps4(("看", "練習 A：找稱呼"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：找稱呼 · 5 分鐘 · 個人", "讀《靈氣吹我》第一節，找出詩怎樣稱呼聖靈；再讀約 20:22 和創 2:7，看看哪些字是相同的。",
                 "我找到的字是……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Holy Spirit in Christianity、Breathe on Me、Come Down O Love Divine（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你教會唱哪些詩來向聖靈禱告？有沒有在五旬節唱？你希望多唱哪一首？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘小活動：讓學員讀約 20:22，再唱《靈氣吹我》，指出詩裡哪些字對應經文。"),
                '<a href="C02-4-soteriology.html">打開 C02.4 救恩論 →</a>',
                [("聖靈論研究什麼？", "聖靈。"),
                 ("主流三一論中，聖靈是第幾位格？", "第三位格。"),
                 ("《靈氣吹我》的詞作者是誰？", "Edwin Hatch。"),
                 ("《神愛，懇求降臨》通常在哪個節期唱？", "五旬節。")],
                [("C02-4-soteriology.html", "同門 · 下一科", "C02.4 救恩論", "得救的意義"),
                 ("C02-2-christology.html", "同門 · 回看", "C02.2 基督論", "耶穌是誰"),
                 ("D01-9-church-year-festivals.html", "跨門 · 敬拜", "D01.9 節期與教會年曆", "五旬節在哪裡")] + STD_NEXT_TAIL)
    pairs = [("基督教神學中，研究聖靈的學問", "聖靈論"), ("主流三一論中，聖靈是三位一體的第幾位格？", "第三位格"),
             ("《靈氣吹我》的詞作者", "Hatch"), ("《神愛，懇求降臨》通常在哪個節期唱？", "五旬節"),
             ("新約稱聖靈為「幫助者」，這個詞的英文是", "Paraclete")]
    opts = ["聖靈論", "第三位格", "Hatch", "五旬節", "Paraclete"]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)

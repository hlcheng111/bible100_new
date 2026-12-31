# -*- coding: utf-8 -*-
from pagekit import *

FILE = "C02-2-christology.html"

L_CHR = W("英維基 Christology", "Christology")
L_NAME = W("英維基 At the Name of Jesus", "At_the_Name_of_Jesus")
L_CROWN = W("英維基 Crown Him with Many Crowns", "Crown_Him_with_Many_Crowns")
L_RISEN = W("英維基 Christ the Lord Is Risen Today", "Christ_the_Lord_Is_Risen_Today")
B_PHIL = bib("腓 2:5-11", "Philippians 2:5-11")
B_JOHN = bib("約 1:14", "John 1:14")
YT_SEARCH = "https://www.youtube.com/results?search_query=At+the+Name+of+Jesus+hymn"


def build():
    p = dict(code="C02.2", door="THEO", zh="基督論", en="Christology", type_label="THEO 信仰概念型",
             lens_badge="看法 02 神學 · 01 聖經", route_badge="站內路線：信仰與神學（待編號）")
    p["lead"] = ("基督論問的是：耶穌是誰？聖詩不是教科書，卻天天在唱這個問題的答案。這一科用兩首站內的詩，"
                 "看詩怎樣說耶穌是誰，並知道各宗派對「耶穌的性情」有不同的表述，本頁不作裁決。")
    hook = "我們唱「崇拜聖名歌」的時候，是在唱腓立比書 2:5-11 的故事：維基說，這首詩部分根據這段經文，描述耶穌的道成肉身、受死與被高舉。"
    p["opening"] = opening(
        hook,
        '<blockquote>At the name of Jesus<br>Every knee shall bow,<br>Every tongue confess Him<br>King of glory now.</blockquote>'
        '<p class="zh-t">Caroline Maria Noel 的詞（1870 年前後；公有領域）第一節。站內詩頁題為「崇拜聖名歌」。</p>',
        '<p style="margin:0 0 6px">%s <a href="%s" target="_blank" rel="noopener">到 YouTube 搜尋這首詩</a></p>'
        '<p class="zh-t"><span class="pending">影片待補</span>本站尚未挑選可核對的演唱版本；請搜尋後自行判斷。</p>' % (med("YouTube", YT_SEARCH), YT_SEARCH),
        '<blockquote>你們當以基督耶穌的心為心：他本有神的形像，不以自己與神同等為強奪的；反倒虛己，取了奴僕的形像，成為人的樣式。<br>—— 腓 2:5-7（和合本）</blockquote>' + B_PHIL,
        '<span class="pending">名人引文待補</span>'
        '<blockquote>Christology is a branch of Christian theology that concerns the nature of Jesus.</blockquote>'
        '<p class="zh-t"><b>這是維基對「基督論」的開場描述，不是名人金句。</b>意譯：基督論是基督教神學中研究耶穌本性的分支。</p>' + L_CHR)

    neighbors = [
        dict(label="C02.1 神論", sub="一位神", href="C02-1-doctrine-of-god.html"),
        dict(label="C02.3 聖靈論", sub="聖靈是誰", href="C02-3-pneumatology.html"),
        dict(label="C02.4 救恩論", sub="十字架的意義", href="C02-4-soteriology.html"),
        dict(label="C03.1 信經", sub="教會怎樣信", href="C03-1-creeds.html"),
        dict(label="C03.3 詩歌與教義對話", sub="詩怎樣說教義", href="C03-3-hymn-doctrine-dialogue.html"),
        dict(label="C01.5 聖經釋義", sub="怎樣讀經文", href="C01-5-exegesis.html"),
    ]
    intro = ('<p><strong>基督論（Christology）</strong>這一科問的是：耶穌是誰？維基說基督論是基督教神學中關於耶穌本性的分支，歷代有許多辯論，'
             '到公元 451 年的迦克墩大公會議，提出「神性與人性聯合，沒有混合也沒有分割」的表述。維基也說，各宗派的看法不同，有時互相排斥。'
             '本科只做三件事：<b>看詩怎樣稱呼耶穌、看詩的經文根據、知道有不同的表述</b>。</p>')
    three = [
        ("為什麼要學", "我們天天唱耶穌；知道詩怎樣稱呼祂，才能看出這首詩在說什麼。"),
        ("學完你能做什麼", "能說出「基督論」是什麼；能在詩裡找出對耶穌的稱號；知道不同傳統有不同的表述。"),
        ("這科不做什麼", "不判斷哪個宗派的基督論對；不教系統神學的全部；不取代牧者或神學老師。"),
    ]
    who = [("小白", "先看開場《崇拜聖名歌》與腓 2:5-7，再看 3.2。"),
           ("教者", "帶人讀詩時，用 4.1 的兩首詩看「稱號」與「經文根據」。"),
           ("學者", "想查來源，請看第 5 段與英維基各條目。")]
    s1 = std_s1("d1", "C02.2", "基督論", "你在這裡 · 耶穌是誰", neighbors, DOORS["THEO"]["c"],
                "基督論在信仰門的教義區：前面是神論，後面是聖靈論、救恩論。方塊都可以點。", intro, three, who)

    f2 = flow(steps4(("讀詩", "詩怎樣稱呼耶穌"), ("找經文", "詩的根據在哪"), ("看稱號", "王、主、基督"), ("再核對", "各宗派說法")), "#b45309")
    s2 = f2 + "\n" + callout("小提醒：", "維基說，各宗派對耶穌性情的看法不同，有時互相排斥。本頁只列維基的描述，不作裁決；請按你所屬教會的教導，並與牧者討論。", "warn")

    t = tree("基督論", [
        ("稱號", ["人子", "神子", "基督", "主"]),
        ("性情", ["神性", "人性", "聯合"]),
        ("詩歌", ["崇拜聖名歌", "來擁戴主為王", "復活"]),
    ])
    r31 = [
        ["基督論<div class=\"en-s\">Christology</div>", "關於耶穌本性的神學分支", "約 1:14", "—", evc(1, [L_CHR, B_JOHN])],
        ["迦克墩<div class=\"en-s\">Council of Chalcedon</div>", "451 年，提出神性人性聯合的表述", "—", "—", evc(1, [L_CHR])],
        ["稱號<div class=\"en-s\">Titles</div>", "人子、神子、基督、主（Kyrios）", "—", "—", evc(1, [L_CHR])],
        ["道成肉身<div class=\"en-s\">Incarnation</div>", "耶穌成為人", "腓 2:5-7", "崇拜聖名歌", evc(1, [L_NAME, B_PHIL])],
        ["被高舉<div class=\"en-s\">Exaltation</div>", "所有膝都要屈", "腓 2:9-11", "崇拜聖名歌", evc(1, [L_NAME, B_PHIL])],
        ["君王<div class=\"en-s\">King</div>", "詩稱耶穌為君王", "—", "來擁戴主為王", evc(1, [L_CROWN])],
    ]
    r32 = [
        ["基督論<div class=\"en-s\">Christology</div>", "維基：基督教神學中，關於耶穌本性的分支", "約 1:14", "—", evc(1, [L_CHR, B_JOHN], "可核對")],
        ["迦克墩定義<div class=\"en-s\">Chalcedonian definition</div>", "維基：451 年的表述，神性與人性「聯合，沒有混合也沒有分割」", "—", "—", evc(1, [L_CHR], "可核對")],
        ["稱號<div class=\"en-s\">Titles of Jesus</div>", "維基：基督教文獻稱耶穌為人子、神子、基督（彌賽亞）和主（Kyrios）", "—", "—", evc(1, [L_CHR], "可核對")],
        ["不同宗派<div class=\"en-s\">Denominational views</div>", "維基：各宗派看法不同，有時互相排斥", "—", "—", evc(1, [L_CHR], "可核對")],
        ["詩的經文根據<div class=\"en-s\">Scriptural basis</div>", "維基：《崇拜聖名歌》部分根據腓 2:5-11，描述道成肉身、受死與被高舉", "腓 2:5-11", "崇拜聖名歌", evc(1, [L_NAME, B_PHIL], "可核對")],
        ["詩稱君王<div class=\"en-s\">Hymn of kingship</div>", "維基：《來擁戴主為王》1851 年，Bridges 與 Thring 的詞，曲 DIADEMATA（Elvey）", "—", "來擁戴主為王", evc(1, [L_CROWN], "可核對")],
    ]
    sub32 = sub("3.2 基督論五詞（THEO 信仰概念型）",
                "<p>下表取自英維基對各條目的描述；<b>不是完整的基督論，只列讀聖詩最常用的幾個詞</b>。</p>"
                + table(["詞", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "各宗派對耶穌的本性與使命有不同的表述；本表不評價，也不取代教會的教導。", "warn"),
                block_tag="科型專屬 · THEO")
    s3 = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("崇拜聖名歌", "At the Name of Jesus", "hymn_most_0055", [
        ("詞", "Caroline Maria Noel；維基：1870 年擴充版收錄，她的原詩集 1861 年出版"), ("根據", "部分根據腓 2:5-11（維基）"),
        ("格律", "6.5.6.5.D；原有八節（維基）"), ("特色", "維基：載於 200 多本詩本，配過許多不同曲調")],
        vf("Noel、1870、腓 2:5-11、6.5.6.5.D、八節") + "：見 " + L_NAME,
        extra_note="維基：Noel 長年患病，她的詩集原是為「病人與孤單者」寫的；這是作者的背景，不是詩的教義。")
    c2 = hymn_card("來擁戴主為王", "Crown Him with Many Crowns", "hymn_most_0056", [
        ("詞", "Matthew Bridges（前六節）與 Godfrey Thring（後六節）；1851 年（維基）"), ("曲", "DIADEMATA；Sir George Job Elvey（維基）"),
        ("節數", "完整十二節，有兩個六節版本，詞與神學重點不同（維基）"), ("特色", "載於多個宗派的詩本（維基）")],
        vf("Bridges／Thring、1851、十二節、DIADEMATA") + "：見 " + L_CROWN,
        extra_note="兩個六節版本的神學重點不同；教學時請說明你用的是哪一個版本。")
    r41 = [
        ["崇拜聖名歌（0055）", "道成肉身、受死與被高舉；根據腓 2:5-11", "英維基 At the Name of Jesus", evc(1, [L_NAME])],
        ["來擁戴主為王（0056）", "稱耶穌為君王；有兩個六節版本", "英維基 Crown Him with Many Crowns", evc(1, [L_CROWN])],
        ["比較重點", "一首根據經文敘述，一首以稱號敬拜", "站內比較", ev(2, "詮釋")],
    ]
    sub41 = sub("4.1 站內兩首：基督論在詩裡", table(["聖詩", "基督論上的看點", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>詩可以跟著一段經文走。</strong>維基說《崇拜聖名歌》部分根據腓 2:5-11。<span class="ev l1">可核對</span></li>
<li><strong>同一首詩可以有不同版本。</strong>維基說《來擁戴主為王》有兩個六節版本，神學重點不同。<span class="ev l1">可核對</span></li>
<li><strong>詩的用詞可以看出重點。</strong>例如稱「王」還是稱「主」；這是教學觀察，不是維基的說法。<span class="ev l2">詮釋</span></li>
</ol>""")
    f4 = flow(steps4(("讀", "讀這首詩"), ("找稱號", "耶穌被稱為什麼"), ("找經文", "詩的根據"), ("比版本", "你用哪一個")), "#b45309")
    s4 = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "基督論、At the Name of Jesus、Crown Him with Many Crowns、Christ the Lord Is Risen Today（英維基）；約 1:14、腓 2:5-11（和合本）。",
        "「稱號」「經文根據」「版本」等教學觀察；詩例與基督論概念的對應。",
        "各宗派的基督論表述；迦克墩定義的細節與各教會的看法；詩句的神學分析。",
        ['<a href="C02-1-doctrine-of-god.html">C02.1 神論（站內）</a>', '<a href="C02-4-soteriology.html">C02.4 救恩論（站內）</a>',
         '<a href="C03-1-creeds.html">C03.1 信經（站內）</a>', '<a href="../prisms/prism_02_theology.html">十五看法 · 02 神學（站內）</a>',
         '<a href="../prisms/prism_01_scripture.html">十五看法 · 01 聖經（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Christology", "Christology", OK), wiki_li("At the Name of Jesus", "At_the_Name_of_Jesus", OK),
         wiki_li("Crown Him with Many Crowns", "Crown_Him_with_Many_Crowns", OK), wiki_li("Christ the Lord Is Risen Today", "Christ_the_Lord_Is_Risen_Today", OK),
         ext_li("BibleGateway 和合本：腓立比書 2 章", bg_url("Philippians 2"))],
        ['<span class="pending">影片待補</span> 《崇拜聖名歌》演唱版本待挑選'],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "稱號對照卡（可列印） %s" % ev(3, "待製作")],
        ["基督論 · Christology", "迦克墩 · Chalcedon", "道成肉身 · Incarnation", "稱號 · Titles", "人子 · Son of Man", "神子 · Son of God",
         "基督 · Christ", "主 · Kyrios", "高舉 · Exaltation", "君王 · King"],
        ["各宗派對耶穌性情的看法不同；本頁不作裁決。",
         "「稱號」「經文根據」的比較是教學歸納，不是維基的原話。",
         '<span class="pending">待核</span> 各宗派的基督論表述；中文詩本的詞句與英文原詩的差異。'])

    s6 = std_s6(steps4(("看", "練習 A：找稱號"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：找稱號 · 5 分鐘 · 個人", "讀《崇拜聖名歌》或《來擁戴主為王》，把詩裡稱呼耶穌的字都圈出來，再想想：哪個稱號你最少用？",
                 "我圈出的稱號是……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Christology、At the Name of Jesus、Crown Him（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你平常怎樣稱呼耶穌？詩歌裡的稱呼，有沒有改變你對耶穌的想法？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘小活動：讓學員讀腓 2:5-11，再唱《崇拜聖名歌》，指出詩裡哪些句子對應經文。"),
                '<a href="C02-3-pneumatology.html">打開 C02.3 聖靈論 →</a>',
                [("基督論研究什麼？", "耶穌的本性。"),
                 ("451 年的迦克墩會議提出什麼表述？", "神性與人性聯合，沒有混合也沒有分割。"),
                 ("《崇拜聖名歌》部分根據哪段經文？", "腓立比書 2:5-11。"),
                 ("《來擁戴主為王》有幾個版本？", "兩個六節版本，詞與神學重點不同。")],
                [("C02-3-pneumatology.html", "同門 · 下一科", "C02.3 聖靈論", "聖靈是誰"),
                 ("C02-1-doctrine-of-god.html", "同門 · 回看", "C02.1 神論", "一位神"),
                 ("C03-3-hymn-doctrine-dialogue.html", "同門 · 延伸", "C03.3 詩歌與教義對話", "詩怎樣說教義")] + STD_NEXT_TAIL)
    pairs = [("基督教神學中，關於耶穌本性的分支", "基督論"), ("451 年提出神性與人性聯合表述的會議", "迦克墩"),
             ("《崇拜聖名歌》部分根據的經文，是腓立比書第幾章？", "腓 2"), ("《來擁戴主為王》的曲調名", "DIADEMATA"),
             ("維基說，各宗派對耶穌性情的看法，常常是怎樣的？", "不同")]
    opts = ["基督論", "迦克墩", "腓 2", "DIADEMATA", "不同"]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)

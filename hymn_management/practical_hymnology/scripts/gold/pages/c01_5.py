# -*- coding: utf-8 -*-
from pagekit import *

FILE = "C01-5-exegesis.html"

L_HERM = W("英維基 Biblical hermeneutics", "Biblical_hermeneutics")
L_EXEG = W("英維基 Exegesis", "Exegesis")
L_EISEG = W("英維基 Eisegesis", "Eisegesis")
L_SURVEY = W("英維基 When I Survey the Wondrous Cross", "When_I_Survey_the_Wondrous_Cross")
L_JOY = W("英維基 Joy to the World", "Joy_to_the_World")
B_GAL = bib("加 6:14", "Galatians 6:14")
B_NEH = bib("尼 8:8", "Nehemiah 8:8")
B_2TIM = bib("提後 2:15", "2 Timothy 2:15")
YT_SEARCH = "https://www.youtube.com/results?search_query=When+I+Survey+the+Wondrous+Cross"


def build():
    p = dict(code="C01.5", door="THEO", zh="聖經釋義", en="Exegesis", type_label="THEO 信仰概念型",
             lens_badge="看法 01 聖經 · 02 神學", route_badge="站內路線：聖經與神學（待編號）")
    p["lead"] = ("釋義就是問：這段經文原本說什麼？怎樣才不把自己的想法讀進去？這一科用兩首詩做例子，"
                 "看詩人怎樣轉述或解讀經文，並學會分辨「讀出來」與「讀進去」。")
    hook = "我們唱「每逢思念奇妙十架」的時候，第二節的前兩行，其實是在轉述加拉太書 6:14 上半（維基）。"
    p["opening"] = opening(
        hook,
        '<blockquote>When I survey the wondrous cross<br>On which the Prince of glory died,<br>My richest gain I count but loss,<br>And pour contempt on all my pride.</blockquote>'
        '<p class="zh-t">Isaac Watts 的詞（1707；公有領域）第一節。站內詩頁題為「每逢思念奇妙十架」。</p>',
        '<p style="margin:0 0 6px">%s <a href="%s" target="_blank" rel="noopener">到 YouTube 搜尋這首詩</a></p>'
        '<p class="zh-t"><span class="pending">影片待補</span>本站尚未挑選可核對的演唱版本；請搜尋後自行判斷。</p>' % (med("YouTube", YT_SEARCH), YT_SEARCH),
        '<blockquote>但我斷不以別的誇口，只誇我們主耶穌基督的十字架。<br>—— 加 6:14 上半（和合本）</blockquote>' + B_GAL,
        '<span class="pending">名人引文待補</span>'
        '<blockquote>Exegesis is drawing out a text\'s meaning in accordance with the author\'s context and discoverable meaning.</blockquote>'
        '<p class="zh-t"><b>這是維基對「釋義」的描述，不是名人金句。</b>意譯：釋義是依照作者的處境與可以查考的意思，把經文的意思「引出來」。</p>' + L_EISEG)

    neighbors = [
        dict(label="C01.1 聖經背景", sub="經文的處境", href="C01-1-biblical-background.html"),
        dict(label="C01.2 聖經神學", sub="整本聖經的主題", href="C01-2-biblical-theology.html"),
        dict(label="C01.3 聖經詩歌文學", sub="聖經的詩", href="C01-3-biblical-poetry.html"),
        dict(label="C01.4 詩篇", sub="詩篇怎樣讀", href="C01-4-psalms.html"),
        dict(label="C01.6 經文互文", sub="經文引經文", href="C01-6-intertextuality.html"),
        dict(label="B01.2 詩學與詩體", sub="詩的結構", href="B01-2-poetics-poetic-forms.html"),
    ]
    intro = ('<p><strong>聖經釋義（Exegesis）</strong>這一科問的是：怎樣把經文的意思「引出來」，而不是把自己的想法「放進去」？維基說釋義是對文本的批判性解釋，傳統上用於聖經；'
             '它可以包括作者與原讀者的歷史文化背景、文體分類、文法分析等。本科取三個基本詞：<b>釋義、讀入、解經原則</b>。<b>經文背景與互文</b>見 C01.1、C01.6。</p>')
    three = [
        ("為什麼要學", "詩歌常轉述或解讀經文；知道釋義，才能分辨一首詩是照經文唱，還是加了詩人的解讀。"),
        ("學完你能做什麼", "能說出釋義與讀入的分別；能在一首詩裡找出轉述的經文；知道不同傳統對「讀入」的指控可以是雙向的。"),
        ("這科不做什麼", "不判斷哪個傳統的解經對；不教原文語言；不取代牧者或神學老師。"),
    ]
    who = [("小白", "先看開場《每逢思念奇妙十架》與加 6:14，再看 3.2。"),
           ("教者", "帶人讀詩時，用 4.1 的兩首詩分辨「轉述」與「解讀」。"),
           ("學者", "想查來源，請看第 5 段與英維基各條目。")]
    s1 = std_s1("d1", "C01.5", "聖經釋義", "你在這裡 · 把意思引出來", neighbors, DOORS["THEO"]["c"],
                "釋義在信仰門的聖經區：前面是背景、神學、詩歌文學，後面是經文互文。方塊都可以點。", intro, three, who)

    f2 = flow(steps4(("讀經文", "先讀懂這段"), ("問處境", "誰說、對誰說"), ("看詩人", "轉述還是解讀"), ("再核對", "回到經文")), "#b45309")
    s2 = f2 + "\n" + callout("小提醒：", "維基說，不同傳統之間常互相指控對方「讀入」，例如有猶太人認為基督徒把希伯來聖經讀成預示耶穌；本頁不作裁決。", "warn")

    t = tree("聖經釋義", [
        ("釋義", ["處境", "文體", "文法"]),
        ("讀入", ["先入為主", "確認己見", "提醒"]),
        ("詩歌", ["轉述", "解讀", "再核對"]),
    ])
    r31 = [
        ["聖經釋義學<div class=\"en-s\">Biblical hermeneutics</div>", "研究解釋聖經書卷的原則", "提後 2:15", "—", evc(1, [L_HERM, B_2TIM])],
        ["釋義<div class=\"en-s\">Exegesis</div>", "對文本的批判性解釋；傳統上用於聖經", "尼 8:8", "每逢思念奇妙十架", evc(1, [L_EXEG, B_NEH, L_SURVEY])],
        ["讀入<div class=\"en-s\">Eisegesis</div>", "把自己的前設放進文本", "—", "—", evc(1, [L_EISEG])],
        ["轉述<div class=\"en-s\">Paraphrase</div>", "詩把經文的話改寫", "加 6:14", "每逢思念奇妙十架", evc(1, [L_SURVEY, B_GAL])],
        ["基督教解讀<div class=\"en-s\">Christian interpretation</div>", "詩人對經文的解讀", "—", "普世歡騰", evc(1, [L_JOY])],
        ["背景<div class=\"en-s\">Historical context</div>", "作者與原讀者的處境", "—", "—", evc(1, [L_EXEG])],
    ]
    r32 = [
        ["釋義<div class=\"en-s\">Exegesis</div>", "維基：從希臘文「引出來」而來；是對文本的批判性解釋", "尼 8:8", "—", evc(1, [L_EXEG, B_NEH], "可核對")],
        ["釋義包括什麼<div class=\"en-s\">What exegesis includes</div>", "維基：作者與原讀者的背景、文體分類、文法與句法分析", "—", "—", evc(1, [L_EXEG], "可核對")],
        ["讀入<div class=\"en-s\">Eisegesis</div>", "維基：把自己的前設、立場或偏見帶進文本；常被當作貶義詞", "—", "—", evc(1, [L_EISEG], "可核對")],
        ["釋義與讀入的對比<div class=\"en-s\">Exegesis vs eisegesis</div>", "維基：釋義是「引出來」，讀入是「放進去」", "—", "—", evc(1, [L_EXEG, L_EISEG], "可核對")],
        ["詩轉述經文<div class=\"en-s\">Hymn as paraphrase</div>", "維基：《每逢思念奇妙十架》第二節前兩行轉述加 6:14 上半，第四節後兩行轉述下半", "加 6:14", "每逢思念奇妙十架", evc(1, [L_SURVEY, B_GAL], "可核對")],
        ["詩篇的基督教解讀<div class=\"en-s\">Christian reading of a psalm</div>", "維基：Watts 認為詩篇 96–98 指向基督降生；這是他的解讀", "—", "普世歡騰", evc(1, [L_JOY], "可核對")],
    ]
    sub32 = sub("3.2 釋義五詞（THEO 信仰概念型）",
                "<p>下表取自英維基對各條目的描述；<b>不是完整的釋義學，只列讀聖詩最常用的幾個詞</b>。</p>"
                + table(["詞", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "各傳統對「怎樣才算合宜的解經」看法不同；本頁只列維基的描述，不評價誰對誰錯。", "warn"),
                block_tag="科型專屬 · THEO")
    s3 = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("每逢思念奇妙十架", "When I Survey the Wondrous Cross", "hymn_most_0045", [
        ("詞", "Isaac Watts；1707 年 Hymns and Spiritual Songs（維基）"), ("經文", "第二節前兩行轉述加 6:14 上半；第四節後兩行轉述下半（維基）"),
        ("特色", "維基：突破早期英語聖詩只用經文意譯的風格"), ("曲", "常配 Rockingham 或 Hamburg（維基）")],
        vf("Watts 1707、加 6:14 的轉述、不只用經文意譯") + "：見 " + L_SURVEY,
        extra_note="維基：第四節常被略去，從 George Whitefield 1757 年開始；教學時請看你手上的詩本是否有第四節。")
    c2 = hymn_card("普世歡騰，救主降臨！", "Joy to the World", "hymn_most_0029", [
        ("詞", "Isaac Watts；1719 年；詩篇 98 篇與創世記 3 章的基督教解讀（維基）"), ("書名", "The Psalms of David: Imitated in the Language of the New Testament"),
        ("解讀", "Watts 認為詩篇 96–98 指向基督降生與福音國度（維基）"), ("提醒", "這是詩人的解讀，不是經文本身所說")],
        vf("1719、基督教解讀、詩篇 98 與創 3") + "：見 " + L_JOY,
        extra_note="分辨：「轉述」是跟著經文改寫；「解讀」是詩人加上自己對經文的理解。兩者都可以，但要知道分別。")
    r41 = [
        ["每逢思念奇妙十架（0045）", "第二、四節轉述加 6:14；屬於「轉述」", "英維基 When I Survey", evc(1, [L_SURVEY])],
        ["普世歡騰（0029）", "詩篇 98 的基督教解讀；屬於「解讀」", "英維基 Joy to the World", evc(1, [L_JOY])],
        ["比較重點", "轉述與解讀的分別", "站內比較", ev(2, "詮釋")],
    ]
    sub41 = sub("4.1 站內兩首：釋義怎樣用", table(["聖詩", "釋義上的看點", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>詩可以直接轉述經文。</strong>維基指出《每逢思念奇妙十架》有兩處轉述加 6:14。<span class="ev l1">可核對</span></li>
<li><strong>詩也可以是詩人的解讀。</strong>維基說 Watts 把詩篇 98 讀成指向基督。<span class="ev l1">可核對</span></li>
<li><strong>釋義是要回到經文再核對。</strong>這是教學原則；不同傳統對「回到經文」的方式不同。<span class="ev l2">詮釋</span></li>
</ol>""")
    f4 = flow(steps4(("找經文", "詩裡有哪句"), ("對照", "和經文對看"), ("分辨", "轉述還是解讀"), ("再問", "傳統怎樣看")), "#b45309")
    s4 = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "聖經釋義學、釋義、讀入、When I Survey the Wondrous Cross、Joy to the World（英維基）；加 6:14、尼 8:8、提後 2:15（和合本）。",
        "「轉述 vs 解讀」「釋義四步」等教學歸納；詩例與釋義概念的對應。",
        "各傳統的解經原則；原文語言；詩篇 96–98 的各種解讀；經文與傳統的關係。",
        ['<a href="C01-1-biblical-background.html">C01.1 聖經背景（站內）</a>', '<a href="C01-4-psalms.html">C01.4 詩篇（站內）</a>',
         '<a href="C01-6-intertextuality.html">C01.6 經文互文（站內）</a>', '<a href="../prisms/prism_01_scripture.html">十五看法 · 01 聖經（站內）</a>',
         '<a href="../prisms/prism_02_theology.html">十五看法 · 02 神學（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Biblical hermeneutics", "Biblical_hermeneutics", OK), wiki_li("Exegesis", "Exegesis", OK), wiki_li("Eisegesis", "Eisegesis", OK),
         wiki_li("When I Survey the Wondrous Cross", "When_I_Survey_the_Wondrous_Cross", OK), wiki_li("Joy to the World", "Joy_to_the_World", OK),
         ext_li("BibleGateway 和合本：加拉太書 6 章", bg_url("Galatians 6"))],
        ['<span class="pending">影片待補</span> 《每逢思念奇妙十架》演唱版本待挑選'],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "釋義四步卡（可列印） %s" % ev(3, "待製作")],
        ["釋義 · Exegesis", "讀入 · Eisegesis", "釋義學 · Hermeneutics", "轉述 · Paraphrase", "處境 · Context", "文體 · Genre",
         "文法 · Grammar", "原讀者 · Original audience", "解讀 · Interpretation", "經文 · Scripture"],
        ["各傳統對「合宜解經」的看法不同；本頁不評價誰對誰錯。",
         "「轉述」與「解讀」的分別是教學用的區分，不是維基的原話。",
         '<span class="pending">待核</span> 各傳統的解經原則；各詩本中詩句與經文的對照。'])

    s6 = std_s6(steps4(("看", "練習 A：找經文"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：找經文 · 5 分鐘 · 個人", "讀加 6:14，再讀《每逢思念奇妙十架》第二節，把詩裡轉述經文的字句畫出來。",
                 "我畫出的字句是……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Exegesis、Eisegesis、When I Survey（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "我們唱過的詩，有哪些句子是照經文唱，哪些是詩人的解讀？我們怎樣分辨？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘小活動：給學員一首詩和一段經文，讓他們找出「轉述」與「解讀」。"),
                '<a href="C01-6-intertextuality.html">打開 C01.6 經文互文 →</a>',
                [("釋義的原意是什麼？", "從希臘文「引出來」而來。"),
                 ("讀入是什麼？", "把自己的前設放進文本。"),
                 ("《每逢思念奇妙十架》轉述了哪一節經文？", "加 6:14。"),
                 ("《普世歡騰》根據哪一篇詩篇？", "詩篇 98 篇的基督教解讀。")],
                [("C01-6-intertextuality.html", "同門 · 下一科", "C01.6 經文互文", "經文引經文"),
                 ("C01-4-psalms.html", "同門 · 回看", "C01.4 詩篇", "詩篇怎樣讀"),
                 ("B01-2-poetics-poetic-forms.html", "跨門 · 文字", "B01.2 詩學與詩體", "詩的結構")] + STD_NEXT_TAIL)
    pairs = [("把文本的意思「引出來」的解釋方法", "釋義"), ("把自己的前設或立場放進文本", "讀入"),
             ("研究解釋聖經書卷的原則的學問", "釋義學"), ("《每逢思念奇妙十架》轉述的經文，是加拉太書第幾章第幾節？", "加 6:14"),
             ("Watts 把詩篇 98 篇寫成《普世歡騰》，屬於轉述還是解讀？", "解讀")]
    opts = ["釋義", "讀入", "釋義學", "加 6:14", "解讀"]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)

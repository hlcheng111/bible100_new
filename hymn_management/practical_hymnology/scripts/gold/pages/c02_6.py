# -*- coding: utf-8 -*-
from pagekit import *

FILE = "C02-6-eschatology.html"

L_ESC = W("英維基 Christian eschatology", "Christian_eschatology")
L_SC = W("英維基 Second Coming", "Second_Coming")
L_LO = W("英維基 Lo! He comes with clouds descending", "Lo_He_comes_with_clouds_descending")
L_AC = W("英維基 Andraé Crouch", "Andraé_Crouch")
L_CW = W("英維基 Charles Wesley", "Charles_Wesley")
B_REV1 = bib("啟 1:7", "Revelation 1:7")
B_REV21 = bib("啟 21:4", "Revelation 21:4")
B_MT24 = bib("太 24:36", "Matthew 24:36")


def build():
    p = dict(code="C02.6", door="THEO", zh="末世論", en="Eschatology", type_label="THEO 信仰概念型",
             lens_badge="看法 02 神學 · 01 經文", route_badge="站內路線：聖經與神學（待編號）")
    p["lead"] = ("聖詩裡有許多「盼望」的歌：基督再來、新天新地、不再有眼淚。這一科只講五樣：末世論、再來、審判、新天新地、盼望；"
                 "再用站內兩首詩，看看詩人怎樣把「終局」唱成盼望。")
    hook = "我們唱「基督再臨」的時候，唱的是 Wesley 的《Lo! He comes with clouds descending》：維基說，這首詩多在將臨期唱，內容取自啟示錄的審判圖像。"
    p["opening"] = opening(
        hook,
        '<blockquote>Lo! He comes with clouds descending</blockquote>'
        '<p class="zh-t">Charles Wesley 詩的第一行（公有領域）。站內詩頁題為「基督再臨」。</p>',
        '<p style="margin:0 0 6px">%s</p>'
        '<p class="zh-t"><span class="pending">影片待補</span> 本科暫無已核實的影片；請按上方連結在 YouTube 搜尋，聽聽將臨期的這首詩。</p>'
        % med("YouTube 搜尋", "https://www.youtube.com/results?search_query=Lo+He+comes+with+clouds+descending+Helmsley"),
        '<blockquote>看哪，他駕雲降臨！眾目要看見他，連刺他的人也要看見他；地上的萬族都要因他哀哭。這話是真實的。阿們！<br>—— 啟 1:7（和合本）</blockquote>' + B_REV1,
        '<span class="pending">名人引文待補</span>'
        '<blockquote>Christian eschatology is a branch of study within Christian theology which deals with the doctrine of the "last things".</blockquote>'
        '<p class="zh-t"><b>這是維基對「基督教末世論」的描述，不是名人金句。</b>意譯：基督教末世論是基督教神學的一個分支，研究「末後的事」。</p>' + L_ESC)

    neighbors = [
        dict(label="C02.2 基督論", sub="耶穌是誰", href="C02-2-christology.html"),
        dict(label="C02.4 救恩論", sub="怎樣得救", href="C02-4-soteriology.html"),
        dict(label="C02.5 教會論", sub="教會是什麼", href="C02-5-ecclesiology.html"),
        dict(label="C03.1 信經", sub="信仰的宣告", href="C03-1-creeds.html"),
        dict(label="D01.9 節期與教會年曆", sub="將臨期等節期", href="D01-9-church-year-festivals.html"),
        dict(label="E03.6 苦難與盼望", sub="困難中的指望", href="E03-6-suffering-hope.html"),
    ]
    intro = ('<p><strong>末世論（Eschatology）</strong>這一科問的是：聖詩怎樣唱「末後的事」？維基說，基督教末世論研究「末後的事」，特別是耶穌基督的再來（Second Coming），'
             '也包括死後的生命、天堂與地獄、復活、最後審判、新天新地等。本科只取五樣：<b>末世論、再來、審判、新天新地、盼望</b>。'
             '救恩見 C02.4，將臨期見 D01.9，苦難中的盼望見 E03.6。</p>')
    three = [
        ("為什麼要學", "許多聖詩（尤其將臨期與喪禮）都在唱末世的盼望；懂得這個主題，才不會只唱字面。"),
        ("學完你能做什麼", "能說出五個末世詞各是什麼意思；知道各傳統在哪裡看法不同；能指出一首詩裡的盼望。"),
        ("這科不做什麼", "不判斷哪種千禧年觀正確；不推算時間；不取代牧者的教導。"),
    ]
    who = [("小白", "先看開場詩的第一行，想想「再來」是什麼意思。"),
           ("教者", "用 4.1 的兩首詩，讓學員說說「盼望」在詩裡怎樣出現。"),
           ("學者", "想核對，請看第 5 段與英維基各條目。")]
    s1 = std_s1("d1", "C02.6", "末世論", "你在這裡 · 末後的盼望", neighbors, DOORS["THEO"]["c"],
                "末世論在信仰門的教義區：旁邊是基督論、救恩論、教會論，也連到節期與苦難中的盼望。方塊都可以點。", intro, three, who)

    f2 = flow(steps4(("讀", "讀盼望詞"), ("問", "是什麼意思"), ("比", "各傳統差異"), ("唱", "詩怎樣說")), "#c2410c")
    s2 = f2 + "\n" + callout("小提醒：", "各傳統對末世的細節（如千禧年、被提、大災難）看法不同。本科只列維基所述的基本意思，不作裁決；耶穌也說那日子那時辰沒有人知道（太 24:36）。", "warn")

    t = tree("末世論", [
        ("個人", ["死後的生命", "復活"]),
        ("世界", ["再來", "審判", "新天新地"]),
        ("心態", ["盼望", "儆醒"]),
    ])
    r31 = [
        ["末世論<div class=\"en-s\">Eschatology</div>", "研究「末後的事」的神學分支", "—", "—", evc(1, [L_ESC])],
        ["再來<div class=\"en-s\">Second Coming</div>", "基督教（與伊斯蘭）相信耶穌基督將再回到地上", "啟 1:7", "基督再臨", evc(1, [L_SC, B_REV1, L_LO])],
        ["審判<div class=\"en-s\">Judgment</div>", "最後審判；啟示錄的審判圖像", "啟 1:7", "基督再臨", evc(1, [L_ESC, L_LO, B_REV1])],
        ["新天新地<div class=\"en-s\">New Heaven and Earth</div>", "來世的新天新地", "啟 21:4", "—", evc(1, [L_ESC, B_REV21])],
        ["盼望<div class=\"en-s\">Hope</div>", "對將來的指望", "啟 21:4", "快了，非常近了", evc(2, [B_REV21], "詮釋")],
    ]
    r32 = [
        ["末世論", "維基：研究「末後的事」，特別是再來；也談死亡與來世、天堂地獄、復活、最後審判、新天新地等", "—", "—", evc(1, [L_ESC], "可核對")],
        ["再來", "維基：基督教與伊斯蘭相信耶穌基督升天後將再回到地上；多數基督教末世論的一部分", "啟 1:7", "基督再臨", evc(1, [L_SC, B_REV1], "可核對")],
        ["Parousia", "維基：希臘文 parousia 意為「來到、臨到、同在」；新約中用 24 次，其中 17 次指基督", "—", "—", evc(1, [L_SC], "可核對")],
        ["千禧年觀", "維基：包括前千禧年、後千禧年等，各傳統的看法不同", "—", "—", evc(1, [L_ESC], "可核對")],
        ["新天新地", "維基：基督教末世論的課題之一：來世的新天新地", "啟 21:4", "—", evc(1, [L_ESC, B_REV21], "可核對")],
    ]
    sub32 = sub("3.2 末世五詞（THEO 信仰概念型）",
                "<p>下表取自英維基；<b>只取最基本的意思</b>，不是完整的末世論。</p>"
                + table(["詞", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], r32)
                + callout("界線：", "本表不判斷各種千禧年觀、被提、大災難的看法；「盼望」一欄是本站的教學詮釋，不是維基的定義。", "warn"),
                block_tag="科型專屬 · THEO")
    s3 = t + "\n" + table31(r31) + "\n" + sub32

    c1 = hymn_card("基督再臨", "Lo! He Comes with Clouds Descending", "hymn_most_0097", [
        ("詞", "Charles Wesley，改寫自 John Cennick 的 Lo! He cometh, countless Trumpets（1752）；Wesley 版 1758 年出版（維基）"),
        ("經文根據", "維基：詩題與內容取自啟 1:7"),
        ("用途", "維基：多在將臨期唱"), ("曲", "維基：最常配 Helmsley 曲，1763 年首次出版")],
        vf("詞的來源與用途") + "：見 " + L_LO + " 與 " + L_CW,
        extra_note="維基記載：這首詩的第二節曾被批評帶有反猶意味。教會使用時應留意，本站不作裁決。")
    c2 = hymn_card("快了，非常近了", "Soon and Very Soon", "hymn_most_0098", [
        ("詞曲", "Andraé Crouch（本站詩庫；維基列為他的名曲之一）"),
        ("狀態", "本科暫無該詩專屬的可核對條目"),
        ("維基說", "Crouch 以《Soon and Very Soon》等作品聞名，並與多位藝人合作"),
        ("盼望", "詩的主題與啟 21:4 相近（本站的詮釋）")],
        vf("作者的名曲") + "：見 " + L_AC,
        extra_note="維基只列這首為 Crouch 的名曲之一，沒有詳述詩的內容；其餘請看站內詩頁。")
    r41 = [
        ["基督再臨（0097）", "唱「再來」與審判的圖像；多在將臨期", "維基：詩題與內容取自啟 1:7", evc(1, [L_LO, B_REV1])],
        ["快了，非常近了（0098）", "唱對來世的盼望；與啟 21:4 的畫面相近", "本科只有作者的條目", evc(2, [L_AC, B_REV21], "詮釋")],
    ]
    sub41 = sub("4.1 站內兩首：再來與盼望", table(["聖詩", "末世上的看點", "備註", "證據 · 查證連結"], r41))
    sub42 = sub("4.2 三個觀察重點", """<ol>
<li><strong>將臨期的詩常唱「再來」。</strong>維基說《基督再臨》多在將臨期唱。<span class="ev l1">可核對</span></li>
<li><strong>盼望有安慰的一面。</strong>啟 21:4 說神要擦去他們一切的眼淚；把它與《快了，非常近了》並讀，是詮釋。<span class="ev l2">詮釋</span></li>
<li><strong>詩的字句可以有爭議。</strong>維基說《基督再臨》的第二節曾被批評；教會可考慮用不同版本。<span class="ev l1">可核對</span></li>
</ol>""")
    f4 = flow(steps4(("讀", "讀詩句"), ("找", "找盼望詞"), ("問", "指向什麼"), ("比", "與經文並讀")), "#c2410c")
    s4 = f4 + "\n" + c1 + "\n" + c2 + "\n" + sub41 + "\n" + sub42

    s5 = std_s5(
        "Christian eschatology、Second Coming、Lo! He comes with clouds descending、Andraé Crouch、Charles Wesley（英維基）；啟 1:7、啟 21:4、太 24:36（和合本）。",
        "「盼望有安慰的一面」等教學說明；《快了，非常近了》與啟 21:4 的並讀；詩例與末世概念的對應。",
        "各傳統千禧年觀、被提與大災難的看法；《快了，非常近了》的寫作背景；各詩本的詩文差異；影片；教學的課時安排。",
        ['<a href="C02-2-christology.html">C02.2 基督論（站內）</a>', '<a href="C02-4-soteriology.html">C02.4 救恩論（站內）</a>',
         '<a href="D01-9-church-year-festivals.html">D01.9 節期與教會年曆（站內）</a>', '<a href="../prisms/prism_02_theology.html">十五看法 · 02 神學（站內）</a>',
         '<a href="../prisms/prism_01_scripture.html">十五看法 · 01 經文（站內）</a>', '<a href="../yt_library.html">聖詩影音庫（站內）</a>'],
        [wiki_li("Christian eschatology", "Christian_eschatology", OK), wiki_li("Second Coming", "Second_Coming", OK),
         wiki_li("Lo! He comes with clouds descending", "Lo_He_comes_with_clouds_descending", OK),
         wiki_li("Andraé Crouch", "Andraé_Crouch", OK), wiki_li("Charles Wesley", "Charles_Wesley", OK)],
        ['<a href="https://www.youtube.com/results?search_query=Lo+He+comes+with+clouds+descending+Helmsley" target="_blank" rel="noopener">YouTube 搜尋：Lo! He comes with clouds descending</a> %s <span class="pending">影片待補</span>' % OK],
        ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "末世詞對照卡（可列印） %s" % ev(3, "待製作")],
        ["末世論 · Eschatology", "再來 · Second Coming", "Parousia", "審判 · Judgment", "新天新地 · New Heaven and Earth",
         "千禧年 · Millennium", "復活 · Resurrection", "將臨期 · Advent", "盼望 · Hope", "啟示錄 · Revelation"],
        ["尚未有已核實的影片；請自行搜尋判斷。",
         "各傳統的千禧年、被提、大災難觀，本站不作裁決；請向牧者查詢。",
         '<span class="pending">待核</span> 《快了，非常近了》的寫作背景；各詩本的詩文差異。'])

    s6 = std_s6(steps4(("看", "練習 A：找盼望詞"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
                ("① 練習 A：找盼望詞 · 5 分鐘 · 個人", "選一首關於再來或來世的詩，找出它用了哪些盼望的詞，寫下這些詞給你什麼感覺。",
                 "我選的詩與盼望詞……"),
                ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Christian eschatology、Second Coming、Lo! He comes（第一層「可核對」）。"),
                ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "為什麼耶穌說那日子那時辰沒有人知道？這對我們唱再來的詩有什麼提醒？", "我們的討論記錄……"),
                ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：在將臨期用《基督再臨》與啟 21:4，帶學員說說「盼望」。結尾說明：各傳統的細節可請教牧者。"),
                '<a href="E03-6-suffering-hope.html">打開 E03.6 苦難與盼望 →</a>',
                [("末世論研究什麼？", "末後的事（last things）。"),
                 ("維基說《基督再臨》的詩題取自哪一節經文？", "啟示錄 1:7。"),
                 ("維基說《基督再臨》最常配哪一首曲？", "Helmsley。"),
                 ("維基說 parousia 的意思是什麼？", "來到、臨到、同在。")],
                [("E03-6-suffering-hope.html", "跨門 · 人生", "E03.6 苦難與盼望", "困難中的指望"),
                 ("D01-9-church-year-festivals.html", "跨門 · 教會", "D01.9 節期與教會年曆", "將臨期等節期"),
                 ("C03-1-creeds.html", "同門 · 延伸", "C03.1 信經", "信仰的宣告")] + STD_NEXT_TAIL)
    pairs = [("研究「末後的事」的神學分支", "末世論"), ("維基說《基督再臨》的詩題取自哪一節經文？", "啟示錄 1:7"),
             ("維基說《基督再臨》最常配哪一首曲？", "Helmsley"), ("希臘文 parousia 的意思之一", "來到"),
             ("《基督再臨》多在哪個節期唱？", "將臨期")]
    opts = ["末世論", "啟示錄 1:7", "Helmsley", "來到", "將臨期"]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)

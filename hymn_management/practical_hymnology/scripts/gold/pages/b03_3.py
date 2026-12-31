# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "B03-3-cross-cultural-communication.html"

L_TR = W("英維基 Translation", "Translation")
L_BT = W("英維基 Bible translations", "Bible_translations")
L_INC = W("英維基 Inculturation", "Inculturation")
L_TONE = W("英維基 Tone (linguistics)", "Tone_(linguistics)")
L_MISS = W("英維基 Missiology", "Missiology")
L_CW = W("英維基 Catherine Winkworth", "Catherine_Winkworth")
L_NOW = W("英維基 Now Thank We All Our God", "Now_Thank_We_All_Our_God")
L_HGW = W("英維基 Holy God, We Praise Thy Name", "Holy_God,_We_Praise_Thy_Name")
B_REV5 = bib("啟 5:9", "Revelation 5:9")


def build():
    S = dict(
        code="B03.3", door="TEXT", zh="跨文化傳播", en="Cross-Cultural Communication", type="TEXT 文字技術型", typezh="文字技術型",
        lens="看法 11 翻譯 · 10 宣教", route="站內路線：文字技術（待編號）",
        lead="一首詩從一種語言、一個文化，走到另一個語言、另一個文化，會發生什麼事？這一科只講五樣：翻譯、聖經翻譯、本色化、聲調語言、宣教學；再用站內兩首由德文翻成英文的詩，看看跨語言的路。",
        hook="我們唱「今齊來感謝神」的時候，維基說，英文是 Winkworth 從德文翻譯來的，德文原詩約 1636 年由 Rinkart 所寫。",
        w1=("Now thank we all our God", "站內詩頁題為「今齊來感謝神」，曲 NUN DANKET（本站詩庫）。只引首句，不引全文。"),
        yt="Now+Thank+We+All+Our+God+Nun+danket+alle+Gott", ytname="Nun danket alle Gott",
        w3=("他們唱新歌，說：你配拿書卷，配揭開七印", "啟 5:9", B_REV5),
        w4=("Translation is the communication of the meaning of a source-language text by means of an equivalent target-language text.",
            "翻譯，是用目標語言的對等文字，傳達源語言文字的意思。", L_TR), w4name="翻譯",
        nb=[("B03.1 詩歌翻譯", "翻譯的基本功", "B03-1-hymn-translation.html"), ("B03.2 本色化", "文字的本色化", "B03-2-indigenization.html"),
            ("D03.5 跨文化宣教", "宣教的路", "D03-5-cross-cultural-mission.html"), ("D03.6 本土詩歌與翻譯", "本色化", "D03-6-indigenous-hymnody-translation.html"),
            ("E02.1 華人教會與華人詩歌", "華人的歌", "E02-1-chinese-church-chinese-hymnody.html"), ("E02.7 文化神學", "文化與信仰", "E02-7-theology-of-culture.html")],
        center="你在這裡 · 跨文化傳播", caption="跨文化傳播在文字門的翻譯區：旁邊是聖詩翻譯、本色化，也連到跨文化宣教、本土詩歌、華人教會與文化神學。方塊都可以點。",
        intro=("<p><strong>跨文化傳播（Cross-Cultural Communication）</strong>這一科問的是：一首詩跨過語言與文化，會得到什麼，又會失去什麼？"
               "啟 5:9 說：「他們唱新歌」，而這新歌是從各族、各民中來的。本科只取五樣：<b>翻譯、聖經翻譯、本色化、聲調語言、宣教學</b>。聖詩翻譯的基本功見 B03.1。</p>"),
        three=[("為什麼要學", "詩歌要走到另一個語言，不只是換字；知道翻譯與本色化的差別，才不會把外來的詩硬塞給另一個文化。"),
               ("學完你能做什麼", "能說出翻譯與本色化各是什麼；能說出為什麼聲調語言的詩歌翻譯特別難；能說出一首由德文翻成英文的詩是怎樣傳下來的。"),
               ("這科不做什麼", "不替任何翻譯版本評高下；不論哪種語言的詩歌「更好」；不替任何宣教策略定論。")],
        who=[("小白", "先把一首你熟悉的詩的第一句，用另一種語言讀一遍，說說哪裡變了。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「翻譯的人做了什麼選擇」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("讀", "讀原文"), ("比", "比譯文"), ("問", "問聽眾"), ("試", "試本色化")),
        warn="跨文化的選擇沒有唯一標準；本頁只列維基的基本事實，不替任何譯本、任何語言、任何宣教策略評高下。凡引維基的事實，都可點開核對。",
        t32="跨文化傳播五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是翻譯學教材。",
        tree=[("翻譯", ["文字", "聖經"]), ("文化", ["本色化", "聲調"]), ("詩例", ["德譯英", "兩首"])],
        r31=[
            ["翻譯<div class=\"en-s\">Translation</div>", "維基：用目標語言的對等文字，傳達源語言文字的意思", "啟 5:9", "今齊來感謝神", evc(1, [L_TR, B_REV5])],
            ["聖經翻譯<div class=\"en-s\">Bible translations</div>", "維基：聖經從希伯來文、亞蘭文與希臘文，被翻成許多語言", "—", "—", evc(1, [L_BT])],
            ["本色化<div class=\"en-s\">Inculturation</div>", "維基：基督教的教導與實踐適應各文化；維基提到保羅在雅典亞略巴古的講話可視為例子", "—", "—", evc(1, [L_INC])],
            ["聲調語言<div class=\"en-s\">Tone (linguistics)</div>", "維基：在聲調語言裡，音高與音高的變化，用來區分詞義", "—", "—", evc(1, [L_TONE])],
            ["各族的新歌", "啟 5:9 說新歌從各族、各民中來；連到詩歌的跨文化傳播，是教學上的詮釋", "啟 5:9", "—", evc(2, [B_REV5], "詮釋")],
        ],
        r32=[
            ["宣教學<div class=\"en-s\">Missiology</div>", "維基：研究基督教宣教的歷史與方法的學術領域，十九世紀起發展成一門學科", "—", "—", evc(1, [L_MISS], "可核對")],
            ["Winkworth 的工作", "維基：把德文聖詩傳統翻成英文，1854 年左右出版 Lyra Germanica", "—", "—", evc(1, [L_CW], "可核對")],
            ["今齊來感謝神的來歷", "維基：Winkworth 翻自德文 Nun danket alle Gott，約 1636 年 Rinkart 所寫；曲於 1647 年由 Crüger 出版", "—", "今齊來感謝神", evc(1, [L_NOW], "可核對")],
            ["赞美真神的來歷", "維基：Ignaz Franz 1771 年的德文詞，是《感恩頌》的意譯；1858 年 Walworth 譯成英文", "—", "赞美真神", evc(1, [L_HGW], "可核對")],
            ["聲調對歌唱的影響", "聲調語言用音高區分詞義，所以旋律的起伏可能與詞的聲調相衝；這是教學上的提醒（維基只說明聲調的定義）", "—", "—", evc(2, [L_TONE], "詮釋")],
        ],
        bound_h="界線：", bound_t="本頁只取維基的基本事實，不替任何譯本、語言或宣教策略評高下；「聲調與旋律的衝突」只是教學提醒，不是維基的結論。",
        cards=[
            dict(zh="今齊來感謝神", en="Now Thank We All Our God", id="hymn_most_0103", rows=[
                ("題目", "Now Thank We All Our God（本站詩庫題中文「今齊來感謝神」）"),
                ("原詩", "德文 Nun danket alle Gott，約 1636 年，Martin Rinkart（維基）"),
                ("英譯", "Catherine Winkworth（維基）"),
                ("曲", "NUN DANKET（本站詩庫）；維基：1647 年 Johann Crüger 出版")],
                ver=vf("來歷") + "：見 " + L_NOW + " 與 " + L_CW + "。",
                note="維基說，這首詩原是德文，Winkworth 把它翻成英文；它是「德文傳統翻成英文」的例子。"),
            dict(zh="赞美真神", en="Holy God, We Praise Thy Name", id="hymn_most_0147", rows=[
                ("題目", "Holy God, We Praise Thy Name（本站詩庫題中文「赞美真神」）"),
                ("原詩", "德文 Großer Gott, wir loben dich，1771 年，Ignaz Franz（維基）"),
                ("英譯", "Clarence A. Walworth，1858 年（維基）"),
                ("曲", "GROSSER GOTT（本站詩庫）")],
                ver=vf("來歷") + "：見 " + L_HGW + "。",
                note="維基說，這首詩是《感恩頌》的德文意譯；1858 年譯成英文後傳到美國。"),
        ],
        t41="站內兩首：跨語言的路",
        r41=[["今齊來感謝神（0103）", "德文 → 英文；Winkworth 翻譯，Rinkart 原詩", "維基：Winkworth 翻自 Nun danket alle Gott", evc(1, [L_NOW, L_CW])],
             ["赞美真神（0147）", "德文 → 英文；Walworth 翻譯，Franz 原詩", "維基：1771 年德文，1858 年英譯", evc(1, [L_HGW])]],
        obs=[("詩歌會跨語言走。", "維基說，兩首詩都是先有德文原詩，後有英文譯本。", "l1"),
             ("聲調語言讓翻譯更難。", "維基說，聲調語言用音高區分詞義；這提醒我們旋律與詞的聲調要配合，是教學上的說明。", "l2"),
             ("新歌從各族來。", "把啟 5:9 連到詩歌的跨文化傳播，是教學上的詮釋，不是維基的記載。", "l2")],
        l1="Translation、Bible translations、Inculturation、Tone (linguistics)、Missiology、Catherine Winkworth、Now Thank We All Our God、Holy God, We Praise Thy Name（英維基）；啟 5:9（和合本）。",
        l2="「新歌從各族來」等教學說明；詩與跨文化練習的對應。",
        l3="詩庫中兩首詩的中文譯本來歷；各語言的具體翻譯策略；影片；教學的課時安排。",
        internal=[("B03-1-hymn-translation.html", "B03.1 詩歌翻譯（站內）"), ("B03-2-indigenization.html", "B03.2 本色化（站內）"),
                  ("D03-5-cross-cultural-mission.html", "D03.5 跨文化宣教（站內）"), ("../prisms/prism_11_translation.html", "十五看法 · 11 翻譯（站內）"),
                  ("../prisms/prism_10_mission.html", "十五看法 · 10 宣教（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Translation", "Translation"), ("Bible translations", "Bible_translations"), ("Inculturation", "Inculturation"), ("Tone (linguistics)", "Tone_(linguistics)"), ("Missiology", "Missiology")],
        card_name="跨文化傳播檢視卡（可列印）",
        terms=["跨文化 · Cross-cultural", "翻譯 · Translation", "聖經翻譯 · Bible translation", "本色化 · Inculturation", "聲調 · Tone", "宣教學 · Missiology",
               "源語言 · Source language", "目標語言 · Target language", "原詩 · Original text", "譯本 · Translation version"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "本頁不替任何譯本、語言評高下。",
                '<span class="pending">待核</span> 詩庫兩首詩的中文譯本來歷。'],
        f6=(("讀", "練習 A：比譯文"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：比譯文 · 5 分鐘 · 個人", "把〈今齊來感謝神〉的第一句，用英文與中文各讀一次，寫下一個不同，與一個你想問的問題。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Translation、Inculturation、Missiology（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "翻譯一首詩時，我們願意為了「好唱」犧牲哪些原文的意思？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用〈今齊來感謝神〉與〈赞美真神〉，帶學員找出「德文→英文→中文」的三個環節。結尾說明：翻譯沒有唯一標準。"),
            '<a href="B03-1-hymn-translation.html">打開 B03.1 詩歌翻譯 →</a>',
            [("B03-1-hymn-translation.html", "同區 · 前科", "B03.1 詩歌翻譯", "翻譯的基本功"),
             ("B03-2-indigenization.html", "同區 · 相關", "B03.2 本色化", "文字的本色化"),
             ("D03-5-cross-cultural-mission.html", "延伸", "D03.5 跨文化宣教", "宣教的路")]),
        qa=[("翻譯是什麼？", "用目標語言的對等文字，傳達源語言文字的意思。"), ("誰把 Nun danket alle Gott 翻成英文？", "Catherine Winkworth。"),
            ("什麼是聲調語言？", "用音高與音高變化區分詞義的語言。"), ("本頁替譯本評高下嗎？", "不評。")],
        pairs=[("傳達源語言文字的意思", "翻譯"), ("基督教適應各文化", "本色化"), ("用音高區分詞義", "聲調語言"),
               ("翻 Nun danket alle Gott 的人", "Winkworth"), ("研究宣教歷史與方法的學科", "宣教學")],
    )
    return mk(S)

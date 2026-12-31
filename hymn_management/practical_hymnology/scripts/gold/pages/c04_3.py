# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "C04-3-theology-of-hymnody.html"

L_LEX = W("英維基 Lex orandi, lex credendi", "Lex_orandi,_lex_credendi")
L_HYMN = W("英維基 Hymn", "Hymn")
L_HYMNOL = W("英維基 Hymnology", "Hymnology")
L_CM = W("英維基 Church music", "Church_music")
L_CS = W("英維基 Congregational singing", "Congregational_singing")
L_HHH = W("英維基 Holy, Holy, Holy!", "Holy,_Holy,_Holy")
L_TRI = W("英維基 Trinity", "Trinity")
L_ACIB = W("英維基 And Can It Be", "And_Can_It_Be")
B_COL316 = bib("西 3:16", "Colossians 3:16")


def build():
    S = dict(
        code="C04.3", door="THEO", zh="聖詩神學總論", en="Theology of Hymnody", type="THEO 信仰概念型", typezh="信仰概念型",
        lens="看法 02 神學 · 08 禮儀", route="站內路線：聖經與神學（待編號）",
        lead="基督徒為什麼要唱詩？這一科只講五樣：唱詩的根據、禱告與相信的關係、聖詩學、會眾歌唱、聖詩裡的教義；再用站內兩首詩，看看唱的同時怎樣在表達信仰。",
        hook="我們唱「聖哉！聖哉！聖哉！」的時候，維基說，這首詩是為三一主日寫的，用詩歌邀請敬拜者一起讚美三一神。",
        w1=("Holy, holy, holy! Lord God Almighty!", "站內詩頁題為「聖哉三一」，曲 NICAEA（本站詩庫）。只引首句，不引全文。"),
        yt="Holy+Holy+Holy+Lord+God+Almighty+hymn", ytname="Holy, Holy, Holy",
        w3=("當用各樣的智慧，把基督的道理豐豐富富地存在心裡，用詩章、頌詞、靈歌，彼此教導，互相勸戒，心被恩感，歌頌神。", "西 3:16", B_COL316),
        w4=("Lex orandi, lex credendi: the law of what is prayed is the law of what is believed.",
            "禱告的規則，就是相信的規則。意思是：禱告與相信彼此相連。", L_LEX), w4name="禱告與相信",
        nb=[("C04.1 以聖詩作靈修", "用詩靈修", "C04-1-hymn-based-devotion.html"), ("C04.2 靈修傳統", "靈修的路", "C04-2-spiritual-traditions.html"),
            ("C03.3 聖詩與教義對話", "詩與教義", "C03-3-hymn-doctrine-dialogue.html"), ("C02.1 神論", "一位神", "C02-1-doctrine-of-god.html"),
            ("D01.2 崇拜神學", "敬拜的神學", "D01-2-theology-of-worship.html"), ("A02.2 合唱", "一起唱", "A02-2-choral-singing.html")],
        center="你在這裡 · 聖詩神學總論", caption="聖詩神學總論在信仰門的聖詩神學區：旁邊是靈修、聖詩與教義對話、神論，也連到崇拜神學與合唱。方塊都可以點。",
        intro=("<p><strong>聖詩神學總論（Theology of Hymnody）</strong>這一科問的是：基督徒為什麼唱詩？唱的時候，在做什麼？"
               "西 3:16 說：「用詩章、頌詞、靈歌，彼此教導，互相勸戒」。本科只取五樣：<b>唱詩的根據、禱告與相信、聖詩學、會眾歌唱、聖詩裡的教義</b>。靈修見 C04.1，教義對話見 C03.3。</p>"),
        three=[("為什麼要學", "唱詩不只是氣氛；知道詩歌怎樣塑造信仰、教導教義，才能挑選好詩，也能提醒自己唱的是什麼。"),
               ("學完你能做什麼", "能說出唱詩的聖經根據之一；能說出「禱告與相信相連」的意思；能指出兩首詩裡的教義。"),
               ("這科不做什麼", "不替任何教派定聖詩神學；不評哪種風格才算敬拜；不把詩歌當成教義的唯一來源。")],
        who=[("小白", "先讀一遍西 3:16，再想想：你最近唱的一首詩，教了你什麼？"),
             ("教者", "用 4.1 的兩首詩，讓學員找出「這首詩在說關於神、關於人的什麼」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("讀", "讀經"), ("唱", "唱詩"), ("問", "問教義"), ("行", "活出來")),
        warn="這一科只談聖詩神學的基本問題；各教派對詩歌與敬拜的看法不同，本頁不替任何一方定論。凡引維基的事實，都可點開核對。",
        t32="聖詩神學五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是神學專論。",
        tree=[("根據", ["聖經", "傳統"]), ("功能", ["教導", "敬拜"]), ("詩例", ["三一", "恩典"])],
        r31=[
            ["唱詩的根據<div class=\"en-s\">Church music</div>", "維基：福音書記載門徒最後一次聚會唱詩；保羅鼓勵以弗所與歌羅西的信徒用詩章、頌詞、靈歌", "西 3:16", "—", evc(1, [L_CM, B_COL316])],
            ["禱告與相信<div class=\"en-s\">Lex orandi, lex credendi</div>", "維基：意思是禱告與相信彼此相連，敬拜不與神學分開", "—", "—", evc(1, [L_LEX])],
            ["聖詩<div class=\"en-s\">Hymn</div>", "維基：聖詩是為敬拜或禱告而寫的歌，通常向神獻上", "—", "聖哉三一", evc(1, [L_HYMN])],
            ["聖詩學<div class=\"en-s\">Hymnology</div>", "維基：研究宗教歌曲（聖詩）各方面的學問，特別是合唱與會眾歌唱", "—", "—", evc(1, [L_HYMNOL])],
            ["彼此教導", "西 3:16 說用詩歌彼此教導、勸戒；連到「詩歌也在教導教義」，是教學上的詮釋", "西 3:16", "—", evc(2, [B_COL316], "詮釋")],
        ],
        r32=[
            ["會眾歌唱<div class=\"en-s\">Congregational singing</div>", "維基：會眾一起參與教會音樂；與只由詩班或領唱者唱相對", "—", "—", evc(1, [L_CS], "可核對")],
            ["宗教改革與會眾歌唱", "維基：會眾歌唱很大程度上是宗教改革的發明；之前教堂歌唱多交給專業的人", "—", "—", evc(1, [L_CS], "可核對")],
            ["三一教義<div class=\"en-s\">Trinity</div>", "維基：一位神存在於三個位格：聖父、聖子、聖靈", "—", "聖哉三一", evc(1, [L_TRI], "可核對")],
            ["聖哉三一的背景", "維基：Heber 所作，為三一主日而寫，意譯啟示錄 4 章；1826 年身後出版", "—", "聖哉三一", evc(1, [L_HHH], "可核對")],
            ["怎能如此的背景", "維基：Wesley 1738 年為紀念自己的歸信而寫，主題是藉耶穌的死與復活得救", "—", "怎能如此", evc(1, [L_ACIB], "可核對")],
        ],
        bound_h="界線：", bound_t="各教派對詩歌與敬拜的看法不同，本頁不替任何一方定論；只取維基的基本事實，不把詩歌當成教義的唯一來源。",
        cards=[
            dict(zh="聖哉三一", en="Holy, Holy, Holy! Lord God Almighty!", id="hymn_most_0102", rows=[
                ("題目", "Holy, Holy, Holy! Lord God Almighty!（本站詩庫題中文「聖哉三一」）"),
                ("詞", "Reginald Heber，1826 年身後出版（維基）"),
                ("曲", "NICAEA，John Bacchus Dykes（維基）"),
                ("教義", "三一神；維基：為三一主日而寫，意譯啟示錄 4 章")],
                ver=vf("來歷") + "：見 " + L_HHH + " 與 " + L_TRI + "。",
                note="維基說，這首詩是為三一主日寫的；可以用它說明「詩歌怎樣表達三一教義」。"),
            dict(zh="怎能如此", en="And Can It Be That I Should Gain?", id="hymn_most_0122", rows=[
                ("題目", "And Can It Be That I Should Gain?（本站詩庫題為「怎能如此」）"),
                ("詞", "Charles Wesley，1738 年（維基）"),
                ("主題", "維基：個人藉耶穌的死與復活得救"),
                ("狀態", "維基有專條，可核對")],
                ver=vf("來歷") + "：見 " + L_ACIB + "。",
                note="維基說，這首詩是 Wesley 為紀念自己的歸信而寫；可以用它說明「詩歌怎樣表達個人的救恩經歷」。"),
        ],
        t41="站內兩首：詩怎樣表達教義",
        r41=[["聖哉三一（0102）", "表達三一神；為三一主日而寫", "維基：Heber 所作；意譯啟示錄 4 章", evc(1, [L_HHH, L_TRI])],
             ["怎能如此（0122）", "表達個人的救恩經歷；1738 年為紀念歸信而寫", "維基：Wesley 所作", evc(1, [L_ACIB])]],
        obs=[("唱詩有聖經的根據。", "維基說，保羅鼓勵以弗所與歌羅西的信徒用詩章、頌詞、靈歌；福音書也記載門徒唱詩。", "l1"),
             ("禱告與相信相連。", "維基說，Lex orandi, lex credendi 的意思是：禱告與相信彼此相連。", "l1"),
             ("詩歌也在教導。", "把西 3:16 連到「詩歌教導教義」，是教學上的詮釋，不是維基的記載。", "l2")],
        l1="Lex orandi, lex credendi、Hymn、Hymnology、Church music、Congregational singing、Trinity、Holy, Holy, Holy! Lord God Almighty、And Can It Be（英維基）；西 3:16（和合本）。",
        l2="「詩歌也在教導教義」等教學說明；詩與教義的對應。",
        l3="各教派對詩歌的神學立場；各詩的教義細節；影片；教學的課時安排。",
        internal=[("C04-1-hymn-based-devotion.html", "C04.1 以聖詩作靈修（站內）"), ("C03-3-hymn-doctrine-dialogue.html", "C03.3 聖詩與教義對話（站內）"),
                  ("C02-1-doctrine-of-god.html", "C02.1 神論（站內）"), ("../prisms/prism_02_theology.html", "十五看法 · 02 神學（站內）"),
                  ("../prisms/prism_08_liturgy.html", "十五看法 · 08 禮儀（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Lex orandi, lex credendi", "Lex_orandi,_lex_credendi"), ("Hymn", "Hymn"), ("Hymnology", "Hymnology"), ("Church music", "Church_music"), ("Congregational singing", "Congregational_singing")],
        card_name="聖詩神學檢視卡（可列印）",
        terms=["聖詩神學 · Theology of hymnody", "禱告與相信 · Lex orandi, lex credendi", "聖詩學 · Hymnology", "會眾歌唱 · Congregational singing", "三一 · Trinity",
               "詩章 · Psalms", "頌詞 · Hymns", "靈歌 · Spiritual songs", "教義 · Doctrine", "敬拜 · Worship"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "各教派的立場不同，本頁不替任何一方定論。",
                '<span class="pending">待核</span> 各教派對詩歌的神學立場。'],
        f6=(("讀", "練習 A：讀經"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：讀經 · 5 分鐘 · 個人", "讀西 3:16，寫下一首你最近唱過的詩，與它教了你的一件事。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Lex orandi, lex credendi、Hymn、Church music（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "如果一首詩的神學有問題，會眾唱久了會怎樣？我們該怎麼挑詩？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用〈聖哉三一〉與〈怎能如此〉，帶學員找出「這首詩在說神的什麼、人的什麼」。結尾說明：各教派看法不同。"),
            '<a href="C04-1-hymn-based-devotion.html">打開 C04.1 以聖詩作靈修 →</a>',
            [("C04-1-hymn-based-devotion.html", "同區 · 前科", "C04.1 以聖詩作靈修", "用詩靈修"),
             ("C03-3-hymn-doctrine-dialogue.html", "同區 · 相關", "C03.3 聖詩與教義對話", "詩與教義"),
             ("D01-2-theology-of-worship.html", "延伸", "D01.2 崇拜神學", "敬拜的神學")]),
        qa=[("西 3:16 說用什麼彼此教導？", "詩章、頌詞、靈歌。"), ("Lex orandi, lex credendi 的意思？", "禱告與相信彼此相連。"),
            ("聖哉三一表達什麼教義？", "三一神。"), ("本頁替教派定論嗎？", "不定論。")],
        pairs=[("禱告與相信相連", "Lex orandi"), ("研究聖詩的學問", "聖詩學"), ("一神三位格", "三一"),
               ("為三一主日而寫的詩", "聖哉三一"), ("Wesley 為紀念歸信而寫", "怎能如此")],
    )
    return mk(S)

# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "D01-5-congregational-participation.html"

L_CONG = W("英維基 Congregational singing", "Congregational_singing")
L_MET = W("英維基 Metrical psalter", "Metrical_psalter")
L_P100 = W("英維基 Psalm 100", "Psalm_100")
L_CHOIR = W("英維基 Choir", "Choir")
L_CANTOR = W("英維基 Cantor (Christianity)", "Cantor_(church)")
L_WGT = W("英維基 We Gather Together", "We_Gather_Together")
B_PS100 = bib("詩 100:1-2", "Psalm 100:1-2")
B_COL3 = bib("西 3:16", "Colossians 3:16")


def build():
    S = dict(
        code="D01.5", door="WORSHIP", zh="會眾參與", en="Congregational Participation", type="WORSHIP 教會禮儀型", typezh="教會禮儀型",
        lens="看法 08 禮儀 · 02 神學", route="站內路線：主日崇拜（待編號）",
        lead="崇拜是大家一起做的事，不是台上的人表演。這一科只講五樣：會眾歌唱、改革運動的轉變、詩篇歌、詩班與領唱、一起唱的理由；再用站內兩首詩，看看會眾怎樣一起唱。",
        hook="我們唱「普天之下萬民萬族」的時候，是會眾一起唱；詩篇 100 篇也勸人歌唱，而維基說，會眾歌唱大致是宗教改革的發明。",
        w1=("All people that on earth do dwell, sing to the Lord with cheerful voice", "站內詩頁題為「普天之下萬民萬族」，曲名 OLD HUNDREDTH（本站詩庫）；英文首句為公有領域。"),
        yt="All+People+That+on+Earth+Do+Dwell+Old+Hundredth+hymn", ytname="All People That on Earth Do Dwell",
        w3=("（稱謝詩。）普天下當向耶和華歡呼！你們當樂意事奉耶和華，當來向他歌唱！", "詩 100:1-2", B_PS100),
        w4=("Congregational singing is the practice of the congregation participating in the music of a church.",
            "會眾歌唱是指會眾參與教會音樂的做法。", L_CONG), w4name="會眾歌唱",
        nb=[("D01.1 崇拜程序與禮儀", "一堂崇拜的次序", "D01-1-order-of-worship-liturgy.html"), ("D01.3 詩歌選擇", "崇拜裡怎樣選", "D01-3-song-selection.html"),
            ("D01.4 領詩", "怎樣帶會眾唱", "D01-4-song-leading.html"), ("D01.6 詩歌與講道", "詩與道相連", "D01-6-hymns-preaching.html"),
            ("D02.1 詩班", "詩班的事奉", "D02-1-choir-ministry.html"), ("D02.9 會眾音樂教育", "教會眾人學唱", "D02-9-congregational-music-education.html")],
        center="你在這裡 · 大家一起唱", caption="會眾參與在教會門的主日崇拜區：旁邊是崇拜程序、選歌、領詩、詩與講道，也連到詩班與會眾音樂教育。方塊都可以點。",
        intro=("<p><strong>會眾參與（Congregational Participation）</strong>這一科問的是：會眾在崇拜裡怎樣一起唱？維基說，會眾歌唱是會眾參與教會音樂的做法，"
               "與只由詩班或領唱者唱的做法相對；它大致是宗教改革的發明。本科只取五樣：<b>會眾歌唱、改革運動的轉變、詩篇歌、詩班與領唱、一起唱的理由</b>。"
               "領詩見 D01.4，詩班見 D02.1。</p>"),
        three=[("為什麼要學", "選歌、領詩、編排崇拜，都要先想：會眾能不能一起唱？知道歷史，才明白為什麼要這樣做。"),
               ("學完你能做什麼", "能說出會眾歌唱與詩班獨唱的分別；能說出詩篇歌是什麼；能說出一首站內詩怎樣讓會眾一起唱；知道各教會的做法可以不同。"),
               ("這科不做什麼", "不規定各教會怎樣安排；不評論詩班與會眾哪個較重要；不教領詩技巧（見 D01.4）。")],
        who=[("小白", "先讀開場詩的第一行，想想這是「獨唱」還是「大家唱」。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「這首詩適合大家一起唱的原因」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("想", "會眾能唱嗎"), ("選", "選合適的詩"), ("帶", "怎樣帶領"), ("唱", "一起唱")),
        warn="會眾怎樣參與，各教會的習慣不同；本頁只說可以怎樣想，不是規定。請以牧者與教會的安排為準。",
        t32="會眾參與五詞", r32intro="下表取自英維基；<b>只取最基本的意思</b>，不是完整的崇拜學。",
        tree=[("會眾參與", ["會眾歌唱", "詩篇歌"]), ("對照", ["詩班", "領唱"]), ("理由", ["經文", "歷史"])],
        r31=[
            ["會眾歌唱<div class=\"en-s\">Congregational singing</div>", "會眾參與教會音樂的做法；與只由詩班或領唱者唱的做法相對", "詩 100:1-2", "普天之下萬民萬族", evc(1, [L_CONG, B_PS100])],
            ["改革的轉變<div class=\"en-s\">Reformation</div>", "維基：會眾歌唱大致是宗教改革的發明；之前教會歌唱多交給專業人士", "—", "—", evc(1, [L_CONG])],
            ["詩篇歌<div class=\"en-s\">Metrical psalter</div>", "把詩篇改寫成可唱的詩，在教會裡歌唱；是宗教改革的一大工程", "詩 100:1-2", "普天之下萬民萬族", evc(1, [L_MET, L_P100, B_PS100])],
            ["詩班與領唱<div class=\"en-s\">Choir &amp; cantor</div>", "詩班是歌唱者的團體；領唱者是教會的主要歌唱者與教導者", "—", "—", evc(1, [L_CHOIR, L_CANTOR])],
            ["一起唱的理由<div class=\"en-s\">Why sing together</div>", "經文勸人用詩章、頌詞、靈歌彼此教導，歌頌神", "西 3:16", "我们同心聚集", evc(2, [B_COL3, L_WGT], "詮釋")],
        ],
        r32=[
            ["會眾歌唱", "維基：會眾參與教會音樂；可以是聖詩、韻文詩篇、自由詩篇，或禮儀中的聖詠；與只由詩班或領唱者唱相對", "詩 100:1-2", "—", evc(1, [L_CONG, B_PS100], "可核對")],
            ["改革之前", "維基：改革之前，教會歌唱（尤其在大城市的教會）多由專業人士負責", "—", "—", evc(1, [L_CONG], "可核對")],
            ["改革之後", "維基：斯特拉斯堡的改革者把崇拜簡化為以講道為主，前後以會眾歌唱與禱告相夾", "—", "—", evc(1, [L_CONG], "可核對")],
            ["詩篇歌", "維基：詩篇歌是把詩篇的全部或一部分改寫成方言詩，供教會歌唱；加爾文主義特別盛行", "—", "—", evc(1, [L_MET], "可核對")],
            ["詩班與領唱", "維基：詩班是歌唱者的團體，常與教會相連；領唱者（cantor）是教會的主要歌唱者與教導者", "—", "—", evc(1, [L_CHOIR, L_CANTOR], "可核對")],
        ],
        bound_h="界線：", bound_t="本表不規定各教會怎樣安排，也不評論詩班與會眾哪個較重要；詩與會眾參與的連結屬第二層詮釋。",
        cards=[
            dict(zh="普天之下萬民萬族", en="All People That on Earth Do Dwell", id="hymn_most_0001", rows=[
                ("詩庫", "曲名 OLD HUNDREDTH（本站詩庫）"),
                ("與經文", "詩 100:1-2 勸人歌唱事奉；兩者主題相近是本站詮釋，詩是否改寫自詩 100 篇待查證"),
                ("與詩篇歌", "維基（詩篇歌條）：詩篇改寫成可唱的詩是宗教改革的一大工程"),
                ("狀態", "這首詩本身暫無可核對的英維基專條")],
                ver=vf("詩篇 100 篇") + "：見 " + L_P100 + "；" + vf("詩篇歌") + "：見 " + L_MET + "；<span class=\"ev l3\">待查證</span> 這首詩的作者與來歷。",
                note="這首詩的作者與背景，本站暫未核實；本站不替它作斷言。"),
            dict(zh="我们同心聚集", en="We Gather Together", id="hymn_most_0158", rows=[
                ("詞", "Adrianus Valerius，1597 年的荷蘭文詩〈Wilt heden nu treden〉（維基）"),
                ("背景", "維基：為慶祝荷蘭在 Turnhout 戰役勝西班牙而寫；當時荷蘭新教徒不得聚會敬拜"),
                ("曲", "維基：原配荷蘭民謠；英語世界稱 Kremser"),
                ("流傳", "維基：1626 年首次印行；在美國與感恩節相連")],
                ver=vf("詩的歷史") + "：見 " + L_WGT,
                note="維基說詩因當時新教徒不得聚會而特別有共鳴；詩如何應用於會眾聚集，是本站詮釋。"),
        ],
        t41="站內兩首：大家一起唱的詩",
        r41=[["普天之下萬民萬族（0001）", "主題與詩 100:1-2 相近；適合會眾一起唱（詮釋）", "本站詩庫：OLD HUNDREDTH；背景待查", evc(3, [L_P100], "待查證")],
             ["我们同心聚集（0158）", "以「我們」開始，表達聚集；1597 年的荷蘭詩", "維基：1597 年；1626 年印行", evc(1, [L_WGT])]],
        obs=[("會眾歌唱有它的歷史。", "維基說會眾歌唱大致是宗教改革的發明，之前多由專業人士負責。", "l1"),
             ("詩篇是會眾歌唱的重要材料。", "維基說詩篇歌是宗教改革的一大工程，加爾文主義特別盛行。", "l1"),
             ("「我們」的詩，容易讓會眾一起唱。", "《我们同心聚集》以「我們」開始，是教學上的觀察，不是維基的記載。", "l2")],
        l1="Congregational singing、Metrical psalter、Psalm 100、Choir、Cantor (Christianity)、We Gather Together（英維基）；詩 100:1-2、西 3:16（和合本）。",
        l2="「我們的詩容易一起唱」等教學說明；詩與會眾參與的對應。",
        l3="《普天之下萬民萬族》的作者與背景；各教會會眾歌唱的現況；各詩本的詩文差異；影片；教學的課時安排。",
        internal=[("D01-3-song-selection.html", "D01.3 詩歌選擇（站內）"), ("D01-4-song-leading.html", "D01.4 領詩（站內）"),
                  ("D02-1-choir-ministry.html", "D02.1 詩班（站內）"), ("../prisms/prism_08_liturgy.html", "十五看法 · 08 禮儀（站內）"),
                  ("../prisms/prism_02_theology.html", "十五看法 · 02 神學（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Congregational singing", "Congregational_singing"), ("Metrical psalter", "Metrical_psalter"), ("Psalm 100", "Psalm_100"),
              ("Choir", "Choir"), ("Cantor (Christianity)", "Cantor_(church)"), ("We Gather Together", "We_Gather_Together")],
        card_name="會眾參與檢視卡（可列印）",
        terms=["會眾歌唱 · Congregational singing", "詩篇歌 · Metrical psalter", "詩班 · Choir", "領唱 · Cantor", "宗教改革 · Reformation", "禮儀 · Liturgy",
               "聖詠 · Chant", "回應 · Response", "讚美 · Praise", "聚集 · Gathering"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "會眾怎樣參與，本站不規定；請以牧者與教會為準。",
                '<span class="pending">待核</span> 《普天之下萬民萬族》的作者與背景；各詩本的詩文差異。'],
        f6=(("想", "練習 A：想會眾"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：想會眾 · 5 分鐘 · 個人", "想想你教會上一個主日的詩歌：哪一首是大家一起唱得最大聲的？為什麼？", "我想到的詩與原因……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Congregational singing、Metrical psalter（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "會眾唱和詩班唱，各有什麼不同的作用？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用詩 100:1-2 與《我们同心聚集》，帶學員說說「一起唱」。結尾說明：各教會的安排請以牧者為準。"),
            '<a href="D02-1-choir-ministry.html">打開 D02.1 詩班 →</a>',
            [("D02-1-choir-ministry.html", "跨門 · 詩班", "D02.1 詩班", "詩班的事奉"),
             ("D01-4-song-leading.html", "同門 · 前一科", "D01.4 領詩", "怎樣帶會眾唱"),
             ("D01-6-hymns-preaching.html", "同門 · 下一科", "D01.6 詩歌與講道", "詩與道相連")]),
        qa=[("維基說會眾歌唱大致是什麼的發明？", "宗教改革。"), ("詩篇歌是什麼？", "把詩篇改寫成可唱的詩，供教會歌唱。"),
            ("《我们同心聚集》是哪一年的荷蘭文詩？", "1597 年。"), ("維基說領唱者（cantor）是什麼人？", "教會的主要歌唱者與教導者。")],
        pairs=[("會眾參與教會音樂的做法", "會眾歌唱"), ("維基說會眾歌唱大致是誰的發明", "宗教改革"), ("《我们同心聚集》的荷蘭文詩年份", "1597"),
               ("把詩篇改寫成可唱的詩", "詩篇歌"), ("教會的主要歌唱者與教導者", "領唱")],
    )
    return mk(S)

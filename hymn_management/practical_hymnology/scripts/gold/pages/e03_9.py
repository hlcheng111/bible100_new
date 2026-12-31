# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "E03-9-character-leadership.html"

L_INTEG = W("英維基 Integrity", "Integrity")
L_HUMIL = W("英維基 Humility", "Humility")
L_SERV = W("英維基 Servant leadership", "Servant_leadership")
L_VOC = W("英維基 Vocation", "Vocation")
L_FRUIT = W("英維基 Fruit of the Holy Spirit", "Fruit_of_the_Spirit")
L_GLAD = W("英維基 Washington Gladden", "Washington_Gladden")
L_FRH = W("英維基 Frances Ridley Havergal", "Frances_Ridley_Havergal")
B_MIC68 = bib("彌 6:8", "Micah 6:8")
B_GAL522 = bib("加 5:22-23", "Galatians 5:22-23")


def build():
    S = dict(
        code="E03.9", door="LIFE", zh="品格與領導", en="Character and Leadership", type="LIFE 歷史文化型", typezh="歷史文化型",
        lens="看法 12 牧養 · 13 教育", route="站內路線：教會歷史（待編號）",
        lead="帶領別人之前，先被帶領；品格比技巧更先。這一科只講五樣：品格、謙卑、僕人領導、呼召、聖靈的果子；再用站內兩首詩，看看詩歌怎樣談到服事。",
        hook="我們唱「與主偕行」的時候，維基說，作者 Gladden 是美國的牧者與社會福音早期領袖，這首詩已被收入約 470 本詩本。",
        w1=("O Master, let me walk with thee", "站內詩頁題為「與主偕行」，曲 MARYTON（本站詩庫）。Gladden 為十九世紀美國公理會牧師，此句屬公有領域，只引首句。"),
        yt="christian+character+servant+leadership+humility+hymn", ytname="品格與領導",
        w3=("世人哪，耶和華已指示你何為善，他向你所要的是什麼呢？只要你行公義，好憐憫，存謙卑的心，與你的神同行。", "彌 6:8", B_MIC68),
        w4=("Servant leadership is a leadership philosophy in which the goal of the leader is to serve.",
            "僕人領導，是一種領導哲學，領導者的目標是服事。", L_SERV), w4name="僕人領導",
        nb=[("E03.8 饒恕與感恩", "饒恕與感恩", "E03-8-forgiveness-gratitude.html"), ("E03.4 工作與金錢", "工作與金錢", "E03-4-work-money.html"),
            ("E03.10 時間管理", "時間管理", "E03-10-time-management.html"), ("E03.11 心理健康", "心理健康", "E03-11-mental-health-pastoral-care.html"),
            ("D02.6 領袖培訓", "領袖培訓", "D02-6-leadership-training.html"), ("D02.7 團隊合作", "團隊合作", "D02-7-teamwork.html")],
        center="你在這裡 · 品格與領導", caption="品格與領導在人生區：旁邊是饒恕與感恩、工作與金錢、時間管理，也連到心理健康、領袖培訓與團隊合作。方塊都可以點。",
        intro=("<p><strong>品格與領導（Character and Leadership）</strong>這一科問的是：帶領別人的人，需要什麼樣的生命？"
               "彌 6:8 說：「只要你行公義，好憐憫，存謙卑的心，與你的神同行」。本科只取五樣：<b>品格、謙卑、僕人領導、呼召、聖靈的果子</b>。領袖培訓見 D02.6，團隊合作見 D02.7。</p>"),
        three=[("為什麼要學", "唱詩的人、帶領的人，生命都在被看見；品格是服事最長久的根基。"),
               ("學完你能做什麼", "能說出謙卑、僕人領導的基本意思；能說出聖靈的果子；能舉出兩首與服事有關的詩。"),
               ("這科不做什麼", "不替任何領導風格背書；不評價任何人的屬靈狀況；不提供領導技巧培訓。")],
        who=[("小白", "先想一個你敬佩的人，他哪一個品格最讓你難忘。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「這首詩怎樣談到服事」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("看", "看品格"), ("讀", "讀經文"), ("問", "問自己"), ("行", "試著做")),
        warn="品格與領導屬於個人的生命與信仰，本頁只列維基的基本定義與經文，不評價任何人，也不提供領導技巧培訓。",
        t32="品格與領導五件事", r32intro="下表取自英維基與經文；<b>只取最基本的定義</b>，不是領導學課程。",
        tree=[("品格", ["誠信", "謙卑"]), ("領導", ["僕人", "呼召"]), ("果子", ["仁愛", "節制"])],
        r31=[
            ["品格 · 誠信<div class=\"en-s\">Integrity</div>", "維基：誠實、始終一致、堅守道德原則與價值的特質；可與虛偽相對", "彌 6:8", "—", evc(1, [L_INTEG, B_MIC68])],
            ["謙卑<div class=\"en-s\">Humility</div>", "維基：謙遜而善良；較新的定義強調對自己有準確的看法", "彌 6:8", "與主偕行", evc(1, [L_HUMIL, B_MIC68])],
            ["僕人領導<div class=\"en-s\">Servant leadership</div>", "維基：領導者的目標是服事；提出者是 Robert K. Greenleaf", "—", "與主偕行", evc(1, [L_SERV])],
            ["呼召<div class=\"en-s\">Vocation</div>", "維基：原指一個人被吸引或適合的職業；其意思最早出現於基督教，字源拉丁文是「召喚」", "—", "—", evc(1, [L_VOC])],
            ["聖靈的果子", "維基：加拉太書 5 章所列九種品格的總稱，與肉體的行為相對", "加 5:22-23", "—", evc(1, [L_FRUIT, B_GAL522])],
        ],
        r32=[
            ["Gladden 的詩", "維基：作者為牧者，也是社會福音早期領袖；〈與主偕行〉已被收入約 470 本詩本", "—", "與主偕行", evc(1, [L_GLAD], "可核對")],
            ["Greenleaf 的提問", "維基：僕人領導者應關注：被服事的人是否成長，是否變得更健康、更有智慧、更自由？", "—", "—", evc(1, [L_SERV], "可核對")],
            ["謙卑的新定義", "維基：1998 年的牛津字典說是「對自己評價低」；較新的定義強調「對自己有準確的看法」", "—", "—", evc(1, [L_HUMIL], "可核對")],
            ["Havergal 與她的詩", "維基：英國詩人與聖詩作者，她的詩被列為較重要的詩歌之一", "—", "主，懇求你向我說話", evc(1, [L_FRH], "可核對")],
            ["教會中的品格與領導實務", "各教會怎樣培育品格與領導，各有不同；本頁沒有可核對的專條", "—", "—", evc(3, [], "待查證")],
        ],
        bound_h="界線：", bound_t="品格與領導涉及個人與信仰的生命，本頁不評價任何人；教會中的實務各有不同，暫無可核對的專條，標為待查證。",
        cards=[
            dict(zh="與主偕行", en="O Master, Let Me Walk with Thee", id="hymn_most_0071", rows=[
                ("題目", "O Master, Let Me Walk with Thee（本站詩庫題中文「與主偕行」）"),
                ("詞", "Washington Gladden（1836–1918），美國公理會牧師（維基）"),
                ("特色", "維基：這首詩已被收入約 470 本詩本"),
                ("曲", "MARYTON（本站詩庫）")],
                ver=vf("作者與流傳") + "：見 " + L_GLAD + "。",
                note="維基沒有這首詩單獨的條目；以上來自作者條目。詩的內容與服事、同行有關，連到品格與領導是教學上的詮釋。"),
            dict(zh="主，懇求你向我說話", en="Lord, Speak to Me, That I May Speak", id="hymn_most_0128", rows=[
                ("題目", "Lord, Speak to Me, That I May Speak（本站詩庫題中文「主，懇求你向我說話」）"),
                ("詞", "Frances R. Havergal（1836–1879），英國詩人與聖詩作者（維基）"),
                ("曲", "CAN（本站詩庫）"),
                ("詩的來歷", "<span class=\"ev l3\">待查證</span>")],
                ver=vf("作者") + "：見 " + L_FRH + "；<span class=\"ev l3\">待查證</span> 詩本身的寫作背景。",
                note="維基沒有這首詩的專條；詩的寫作背景未核實，請自行查證。"),
        ],
        t41="站內兩首：服事的心",
        r41=[["與主偕行（0071）", "求主同行", "維基：Gladden；約 470 本詩本", evc(1, [L_GLAD])],
             ["主，懇求你向我說話（0128）", "求主說話，使人能向人說話（詩庫題目）", "維基：作者條目；詩本身待查", evc(1, [L_FRH])]],
        obs=[("僕人領導是領導者的目標是服事。", "維基說，僕人領導是領導者的目標是服事的領導哲學。", "l1"),
             ("謙卑是對自己有準確的看法。", "維基說，較新的定義強調對自己有準確的看法。", "l1"),
             ("唱詩與品格的關係。", "詩如何塑造品格，是教學上的詮釋，需要更多資料。", "l2")],
        l1="Integrity、Humility、Servant leadership、Vocation、Fruit of the Holy Spirit、Washington Gladden、Frances Ridley Havergal（英維基）；彌 6:8、加 5:22-23（和合本）。",
        l2="「唱詩與品格的關係」等教學說明；詩與服事的對應。",
        l3="教會中培育品格與領導的實務；Havergal 這首詩的寫作背景；影片。",
        internal=[("E03-8-forgiveness-gratitude.html", "E03.8 饒恕與感恩（站內）"), ("D02-6-leadership-training.html", "D02.6 領袖培訓（站內）"),
                  ("D02-7-teamwork.html", "D02.7 團隊合作（站內）"), ("../prisms/prism_12_pastoral.html", "十五看法 · 12 牧養（站內）"),
                  ("../prisms/prism_13_learning.html", "十五看法 · 13 教育（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Integrity", "Integrity"), ("Humility", "Humility"), ("Servant leadership", "Servant_leadership"), ("Vocation", "Vocation"), ("Fruit of the Holy Spirit", "Fruit_of_the_Spirit"), ("Washington Gladden", "Washington_Gladden"), ("Frances Ridley Havergal", "Frances_Ridley_Havergal")],
        card_name="品格與領導檢視卡（可列印）",
        terms=["品格 · Character", "誠信 · Integrity", "謙卑 · Humility", "僕人領導 · Servant leadership", "呼召 · Vocation", "聖靈的果子 · Fruit of the Spirit",
               "忠心 · Faithfulness", "良善 · Goodness", "服事 · Service", "同行 · Walking with God"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "品格與領導屬個人的生命，本頁不評價任何人。",
                '<span class="pending">待核</span> 教會中的品格與領導實務；0128 的寫作背景。'],
        f6=(("想", "練習 A：回想"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：回想 · 5 分鐘 · 個人", "讀彌 6:8，寫下你最近一次「與神同行」的小事。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Integrity、Humility、Servant leadership（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "你見過的好領導，有哪些共同的品格？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用彌 6:8 與一首詩，請學員說出自己最想學的一個品格。結尾說明：不評價任何人。"),
            '<a href="D02-6-leadership-training.html">打開 D02.6 領袖培訓 →</a>',
            [("E03-10-time-management.html", "同區 · 下一科", "E03.10 時間管理", "時間"),
             ("D02-6-leadership-training.html", "延伸", "D02.6 領袖培訓", "領袖"),
             ("E03-8-forgiveness-gratitude.html", "同區 · 前科", "E03.8 饒恕與感恩", "饒恕")]),
        qa=[("僕人領導是什麼？", "領導者的目標是服事。"), ("彌 6:8 說什麼？", "行公義，好憐憫，存謙卑的心，與神同行。"),
            ("聖靈的果子有幾種？", "加拉太書 5 章列出九種。"), ("本頁評價任何人嗎？", "不評價。")],
        pairs=[("領導者的目標是服事", "僕人領導"), ("誠實、始終一致", "誠信"), ("對自己有準確的看法", "謙卑"),
               ("九種品格的總稱", "聖靈的果子"), ("行公義，好憐憫，存謙卑", "彌 6:8")],
    )
    return mk(S)

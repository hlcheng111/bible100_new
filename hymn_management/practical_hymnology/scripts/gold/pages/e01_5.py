# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "E01-5-social-history.html"

L_SG = W("英維基 Social Gospel", "Social_Gospel")
L_ABOL = W("英維基 Abolitionism", "Abolitionism")
L_GLAD = W("英維基 Washington Gladden", "Washington_Gladden")
L_SPIR = W("英維基 Spirituals", "Spirituals")
L_NEWTON = W("英維基 John Newton", "John_Newton")
L_OLNEY = W("英維基 Olney Hymns", "Olney_Hymns")
L_BALM = W("英維基 There Is a Balm in Gilead", "There_Is_a_Balm_in_Gilead")
L_ABOLUK = W("英維基 Abolitionism in the United Kingdom", "Abolitionism_in_the_United_Kingdom")
B_AMOS524 = bib("摩 5:24", "Amos 5:24")


def build():
    S = dict(
        code="E01.5", door="LIFE", zh="社會史", en="Social History", type="LIFE 歷史文化型", typezh="歷史文化型",
        lens="看法 07 歷史 · 14 公共信仰", route="站內路線：教會歷史（待編號）",
        lead="聖詩不只在崇拜中被唱，也常出現在社會改革的時代。這一科只講五樣：社會福音、廢奴運動、勞工關懷、靈歌、公義；再用站內兩首詩，看看詩與社會的關係。",
        hook="我們唱「與主偕行」的時候，維基說，作者 Gladden 是美國社會福音運動的早期領袖，他的這首詩已被收入約 470 本詩本。",
        w1=("O Master, let me walk with thee", "站內詩頁題為「與主偕行」，曲 MARYTON（本站詩庫）。Gladden 為十九世紀美國公理會牧師，此句屬公有領域，只引首句。"),
        yt="hymns+social+history+abolition+social+gospel", ytname="聖詩與社會史",
        w3=("惟願公平如大水滾滾，使公義如江河滔滔。", "摩 5:24", B_AMOS524),
        w4=("The Social Gospel is a social movement within Protestantism that aims to apply Christian ethics to social problems, especially issues of social justice.",
            "社會福音，是新教內部的社會運動，目的是把基督教倫理應用到社會問題，特別是社會公義的議題。", L_SG), w4name="社會福音",
        nb=[("E01.1 教會史", "教會史", "E01-1-church-history.html"), ("E01.2 世界史", "世界史", "E01-2-world-history.html"),
            ("E01.4 宣教史", "宣教史", "E01-4-mission-history.html"), ("E01.6 聖詩作為歷史資料", "歷史資料", "E01-6-hymns-as-historical-sources.html"),
            ("E03.4 工作與金錢", "工作", "E03-4-work-money.html"), ("E03.6 苦難與盼望", "苦難與盼望", "E03-6-suffering-hope.html")],
        center="你在這裡 · 社會史", caption="社會史在教會歷史區：旁邊是教會史、世界史、宣教史，也連到聖詩作為歷史資料、工作與金錢，以及苦難與盼望。方塊都可以點。",
        intro=("<p><strong>社會史（Social History）</strong>這一科問的是：聖詩與社會的關係，在歷史中留下了什麼？"
               "摩 5:24 說：「惟願公平如大水滾滾，使公義如江河滔滔」。本科只取五樣：<b>社會福音、廢奴運動、勞工關懷、靈歌、公義</b>。聖詩作為歷史資料見 E01.6，工作與金錢見 E03.4。</p>"),
        three=[("為什麼要學", "聖詩不是真空中的產物；知道它出現在什麼時代、回應什麼問題，才能更誠實地唱它。"),
               ("學完你能做什麼", "能說出社會福音與廢奴運動的基本意思；能說出靈歌是什麼；能舉出兩首與社會議題有關的詩。"),
               ("這科不做什麼", "不替任何政治立場背書；不評價歷史人物的全部功過；不把受苦者的歌當成消費材料。")],
        who=[("小白", "先想一首你唱過的詩，它的作者生活在怎樣的時代。"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「這首詩回應了什麼社會處境」。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("看", "看時代"), ("讀", "讀詩"), ("問", "問處境"), ("行", "想行動")),
        warn="社會史涉及奴隸制度、勞工與種族等沉重議題，本頁只列維基的基本事實與經文，不評價任何立場，也不替任何人物定論。",
        t32="社會史五件事", r32intro="下表取自英維基與經文；<b>只取最基本的事實</b>，不是歷史教材。",
        tree=[("運動", ["社會福音", "廢奴"]), ("人物", ["牧者", "作者"]), ("詩例", ["同行", "乳香"])],
        r31=[
            ["社會福音<div class=\"en-s\">Social Gospel</div>", "維基：新教內部的社會運動，把基督教倫理應用到貧窮、童工、缺乏工會等社會問題；20 世紀初在美加最為突出", "摩 5:24", "與主偕行", evc(1, [L_SG, B_AMOS524])],
            ["廢奴運動<div class=\"en-s\">Abolitionism</div>", "維基：結束奴隸制度、解放被奴役者的政治運動，18、19 世紀在西方國家聲勢漸大", "—", "—", evc(1, [L_ABOL])],
            ["勞工關懷", "維基：Gladden 可能是美國第一位公開支持工人組織工會的重要宗教人物，也反對種族隔離", "—", "與主偕行", evc(1, [L_GLAD])],
            ["靈歌<div class=\"en-s\">Spirituals</div>", "維基：與非裔美國人相關的基督教音樂類型，融合非洲文化與被奴役的經歷", "—", "基列乳香", evc(1, [L_SPIR])],
            ["公義", "摩 5:24：惟願公平如大水滾滾，使公義如江河滔滔", "摩 5:24", "—", evc(1, [B_AMOS524])],
        ],
        r32=[
            ["Gladden 的詩", "維基：他的〈與主偕行〉已被收入約 470 本詩本", "—", "與主偕行", evc(1, [L_GLAD], "可核對")],
            ["Newton 與廢奴", "維基：Newton 曾參與奴隸貿易，後來成為廢奴運動的積極支持者，並看到 1807 年英國廢除奴隸貿易", "—", "—", evc(1, [L_NEWTON, L_ABOLUK], "可核對")],
            ["《奧爾尼詩集》", "維基：1779 年由 Newton 與 Cowper 合著，為鄉村教區的貧窮信徒而寫；至 1836 年已有 37 個版本", "—", "—", evc(1, [L_OLNEY], "可核對")],
            ["「基列乳香」的來歷", "維基：傳統的非裔美國人靈歌，至少可追溯到 19 世紀；詞與耶利米書 8:22 有關", "—", "基列乳香", evc(1, [L_BALM], "可核對")],
            ["各地運動與詩歌的關係", "不同地區的社會運動與詩歌的關係各有不同，也有不同評價；本頁沒有可核對的專條", "—", "—", evc(3, [], "待查證")],
        ],
        bound_h="界線：", bound_t="社會史議題沉重，本頁不替任何立場背書，也不評價人物的全部功過；各地運動與詩歌的關係暫無可核對的專條，標為待查證。",
        cards=[
            dict(zh="與主偕行", en="O Master, Let Me Walk with Thee", id="hymn_most_0071", rows=[
                ("題目", "O Master, Let Me Walk with Thee（本站詩庫題中文「與主偕行」）"),
                ("詞", "Washington Gladden（1836–1918），美國公理會牧師，社會福音的早期領袖（維基）"),
                ("特色", "維基：這首詩已被收入約 470 本詩本"),
                ("曲", "MARYTON（本站詩庫）")],
                ver=vf("作者與流傳") + "：見 " + L_GLAD + "。",
                note="維基沒有這首詩單獨的條目；以上來自作者條目。詩的內容與服事、同行有關，連到社會關懷是教學上的詮釋。"),
            dict(zh="基列乳香", en="There Is a Balm in Gilead", id="hymn_most_0123", rows=[
                ("題目", "There Is a Balm in Gilead（本站詩庫題中文「基列乳香」）"),
                ("類型", "維基：傳統的非裔美國人靈歌，至少可追溯到 19 世紀"),
                ("經文", "維基：「基列的乳香」出自耶利米書 8:22"),
                ("曲", "BALM IN GILEAD（本站詩庫）")],
                ver=vf("來歷") + "：見 " + L_BALM + "、" + L_SPIR + "。",
                note="維基說，這首靈歌的詞與一首 1854 年的詩有關，而後者又大致根據 Newton 的早期作品；教學時請以尊重的態度對待靈歌背後的歷史。"),
        ],
        t41="站內兩首：詩與時代",
        r41=[["與主偕行（0071）", "作者是社會福音的早期領袖", "維基：Gladden；約 470 本詩本", evc(1, [L_GLAD])],
             ["基列乳香（0123）", "非裔美國人靈歌", "維基：19 世紀；耶 8:22", evc(1, [L_BALM])]],
        obs=[("社會福音是把信仰應用到社會問題。", "維基說，社會福音是新教內部的社會運動，應用基督教倫理到社會問題。", "l1"),
             ("廢奴運動是結束奴隸制度。", "維基說，廢奴運動是結束奴隸制度的政治運動。", "l1"),
             ("唱詩與行動的關係。", "詩如何影響或反映社會行動，是教學上的詮釋，需要更多資料。", "l2")],
        l1="Social Gospel、Abolitionism、Abolitionism in the United Kingdom、Washington Gladden、Spirituals、John Newton、Olney Hymns、There Is a Balm in Gilead（英維基）；摩 5:24（和合本）。",
        l2="「唱詩與行動的關係」等教學說明；詩與社會處境的對應。",
        l3="各地運動與詩歌的關係；各人物的完整評價；影片；本地教會的社會參與歷史。",
        internal=[("E01-1-church-history.html", "E01.1 教會史（站內）"), ("E01-6-hymns-as-historical-sources.html", "E01.6 聖詩作為歷史資料（站內）"),
                  ("E03-6-suffering-hope.html", "E03.6 苦難與盼望（站內）"), ("../prisms/prism_07_history.html", "十五看法 · 07 歷史（站內）"),
                  ("../prisms/prism_14_public.html", "十五看法 · 14 公共信仰（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Social Gospel", "Social_Gospel"), ("Abolitionism", "Abolitionism"), ("Abolitionism in the UK", "Abolitionism_in_the_United_Kingdom"), ("Washington Gladden", "Washington_Gladden"), ("Spirituals", "Spirituals"), ("John Newton", "John_Newton"), ("Olney Hymns", "Olney_Hymns"), ("There Is a Balm in Gilead", "There_Is_a_Balm_in_Gilead")],
        card_name="社會史檢視卡（可列印）",
        terms=["社會福音 · Social Gospel", "廢奴 · Abolition", "靈歌 · Spirituals", "公義 · Justice", "勞工 · Labor", "工會 · Union",
               "改革 · Reform", "處境 · Context", "見證 · Witness", "歷史 · History"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "社會史議題沉重，本頁不替任何立場背書。",
                '<span class="pending">待核</span> 各地運動與詩歌的關係。'],
        f6=(("想", "練習 A：回想"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：回想 · 5 分鐘 · 個人", "想一首你常唱的詩，寫下作者生活的時代，與當時社會的一個問題。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Social Gospel、Abolitionism、Spirituals（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "今天的社會有哪些問題，我們的詩歌有沒有談到？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用摩 5:24 讀一首詩，請學員說出詩回應的處境。結尾說明：不替任何立場背書。"),
            '<a href="E01-6-hymns-as-historical-sources.html">打開 E01.6 聖詩作為歷史資料 →</a>',
            [("E02-1-chinese-church-chinese-hymnody.html", "下一區 · 各地教會", "E02.1 華人詩歌", "華人"),
             ("E01-4-mission-history.html", "同區 · 前科", "E01.4 宣教史", "宣教"),
             ("E01-6-hymns-as-historical-sources.html", "延伸", "E01.6 聖詩作為歷史資料", "資料")]),
        qa=[("社會福音是什麼？", "新教內部把基督教倫理應用到社會問題的運動。"), ("廢奴運動是什麼？", "結束奴隸制度的政治運動。"),
            ("靈歌是什麼？", "與非裔美國人相關的基督教音樂類型。"), ("本頁替立場背書嗎？", "不背書。")],
        pairs=[("應用基督教倫理到社會問題", "社會福音"), ("結束奴隸制度的運動", "廢奴運動"), ("與非裔美國人相關的音樂", "靈歌"),
               ("公義如江河滔滔", "摩 5:24"), ("約 470 本詩本收錄", "與主偕行")],
    )
    return mk(S)

# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "E02-7-theology-of-culture.html"

L_INCULT = W("英維基 Inculturation", "Inculturation")
L_CONTEXT = W("英維基 Contextual theology", "Contextual_theology")
L_AREO = W("英維基 Areopagus sermon", "Areopagus_sermon")
L_HERM = W("英維基 Biblical hermeneutics", "Biblical_hermeneutics")
L_GREAT = W("英維基 Great Commission", "Great_Commission")
L_OLD100 = W("英維基 Old 100th", "Old_Hundredth")
L_PENT = W("英維基 Pentecost", "Pentecost")
B_ACTS1726 = bib("徒 17:26-28", "Acts 17:26-28")


def build():
    S = dict(
        code="E02.7", door="LIFE", zh="文化神學", en="Theology of Culture", type="LIFE 歷史文化型", typezh="歷史文化型",
        lens="看法 02 神學 · 10 宣教", route="站內路線：各地教會（待編號）",
        lead="信仰怎樣進入一個文化，又不失去自己？這一科只講五樣：多元合一、處境化、本土化、雅典講道、萬民；再用站內兩首詩，看看詩歌怎樣談到萬族。",
        hook="我們唱「普天之下萬民萬族」的時候，維基說，這首詩的曲調 Old 100th 是日內瓦詩篇集的曲調，至今仍是許多西方基督教傳統中最著名的旋律之一。",
        w1=("All people that on earth do dwell", "站內詩頁題為「普天之下萬民萬族」（本站詩庫）。這是 Kethe 對詩篇 100 的譯詞，屬公有領域，只引首句。"),
        yt="theology+of+culture+inculturation+hymn+nations+worship", ytname="文化神學與聖詩",
        w3=("他從一本造出萬族的人，居住在全地上，並且豫先定准他們的年限和所住的疆界，", "徒 17:26", B_ACTS1726),
        w4=("Contextual theology refers to theology which has responded to the dynamics of a particular context.",
            "處境神學，指回應某個特定處境動態的神學。", L_CONTEXT), w4name="處境神學",
        nb=[("E02.1 華人詩歌", "華人", "E02-1-chinese-church-chinese-hymnody.html"), ("E02.6 民族音樂學", "民族音樂學", "E02-6-ethnomusicology.html"),
            ("E01.4 宣教史", "宣教史", "E01-4-mission-history.html"), ("D03.6 本土詩歌與翻譯", "本土", "D03-6-indigenous-hymnody-translation.html"),
            ("C04.3 聖詩神學總論", "聖詩神學", "C04-3-theology-of-hymnody.html"), ("D03.5 跨文化宣教", "跨文化宣教", "D03-5-cross-cultural-mission.html")],
        center="你在這裡 · 文化神學", caption="文化神學在各地教會區：旁邊是華人詩歌、民族音樂學、宣教史，也連到本土詩歌、神學方法與跨文化宣教。方塊都可以點。",
        intro=("<p><strong>文化神學（Theology of Culture）</strong>這一科問的是：信仰怎樣與文化相遇？"
               "徒 17:26 說：神「從一本造出萬族的人，居住在全地上」。本科只取五樣：<b>多元合一、處境化、本土化、雅典講道、萬民</b>。本土詩歌與翻譯見 D03.6，民族音樂學見 E02.6。</p>"),
        three=[("為什麼要學", "不同的文化唱不同的歌；了解文化與信仰的關係，才能不輕易批評，也不輕易照搬。"),
               ("學完你能做什麼", "能說出處境化與本土化的基本意思；能說出雅典講道的位置；能舉出兩首談到萬族的詩。"),
               ("這科不做什麼", "不替任何文化定高下；不把某一種表達當成標準；不處理神學派別之爭。")],
        who=[("小白", "先想一想：你的教會有哪些唱法是來自你的文化，而不是詩本？"),
             ("教者", "用 4.1 的兩首詩，讓學員說說「萬族」在詩中怎樣出現。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("看", "看文化"), ("讀", "讀經文"), ("問", "問處境"), ("唱", "試著唱")),
        warn="文化與信仰的關係有不同神學立場，本頁只列維基的基本定義與經文，不替任何立場定論。",
        t32="文化神學五件事", r32intro="下表取自英維基與經文；<b>只取最基本的定義</b>，不是神學專論。",
        tree=[("概念", ["處境化", "本土化"]), ("經文", ["雅典講道", "萬族"]), ("詩例", ["萬民", "萬方"])],
        r31=[
            ["多元合一", "徒 17:26：神從一本造出萬族的人，居住在全地上", "徒 17:26", "普天之下萬民萬族", evc(2, [B_ACTS1726], "詮釋")],
            ["處境神學<div class=\"en-s\">Contextual theology</div>", "維基：回應某個特定處境動態的神學", "—", "—", evc(1, [L_CONTEXT])],
            ["本土化<div class=\"en-s\">Inculturation</div>", "維基：把基督教教導與做法適應各個文化；天主教與東正教較常用此詞，新教較常用「處境神學」", "—", "—", evc(1, [L_INCULT])],
            ["雅典講道<div class=\"en-s\">Areopagus sermon</div>", "維基：保羅在雅典亞略巴古的講道，記載於徒 17:16–34", "徒 17:22-33", "—", evc(1, [L_AREO, B_ACTS1726])],
            ["萬民", "詩 86:9 與徒 17:26 都談到萬族萬民", "徒 17:26", "—", evc(1, [B_ACTS1726])],
        ],
        r32=[
            ["本土化的先例", "維基：有說法認為保羅在亞略巴古的講話可視為最早的本土化例子", "徒 17:22-33", "—", evc(1, [L_INCULT], "可核對")],
            ["耶路撒冷會議", "維基：約主後 50 年，會議決定外邦人不必先成為猶太人也可以成為基督徒", "—", "—", evc(1, [L_INCULT], "可核對")],
            ["處境神學的名稱", "維基：此詞由 Shoki Coe 在宣教學中使用；後來也被福音派與天主教採用", "—", "—", evc(1, [L_CONTEXT], "可核對")],
            ["「Old 100th」的曲調", "維基：長音格律的詩歌曲調，出自日內瓦詩篇集；通常認為是 Bourgeois 所作", "—", "普天之下萬民萬族", evc(1, [L_OLD100], "可核對")],
            ["詩歌是否反映文化差異", "不同文化的詩歌如何談到萬族，各有不同；本頁沒有可核對的專條", "—", "—", evc(3, [], "待查證")],
        ],
        bound_h="界線：", bound_t="文化神學有不同立場，本頁只列定義與經文；詩歌如何反映文化差異，暫無可核對的專條，標為待查證。",
        cards=[
            dict(zh="普天之下萬民萬族", en="All People That on Earth Do Dwell", id="hymn_most_0001", rows=[
                ("題目", "All People That on Earth Do Dwell（本站詩庫題中文「普天之下萬民萬族」）"),
                ("詞", "維基：William Kethe 對詩篇 100 的翻譯"),
                ("曲", "維基：Old 100th 與此譯詞相關；本站詩庫另標 GENEVAN 134、OLD 與 TRURO（不一致，請以詩本為準）"),
                ("經文", "詩篇 100")],
                ver=vf("曲調") + "：見 " + L_OLD100 + "。",
                note="維基沒有這首詩單獨的條目；以上來自 Old 100th 條目。「萬民萬族」連到徒 17:26 是教學上的詮釋。"),
            dict(zh="萬方團契", en="In Christ There Is No East or West", id="hymn_most_0066", rows=[
                ("題目", "In Christ There Is No East or West（本站詩庫題中文「萬方團契」）"),
                ("詞", "John Oxenham（本站詩庫）"),
                ("曲", "MC KEE（本站詩庫）"),
                ("歷史", "<span class=\"ev l3\">待查證</span>")],
                ver=vf("詞曲資料") + "：<span class=\"ev l3\">待查證</span> 本頁沒有可核對的維基條目。",
                note="只有本站詩庫資料；詩的歷史與用途未核實。若要引用，請自行查證。"),
        ],
        t41="站內兩首：萬族與合一",
        r41=[["普天之下萬民萬族（0001）", "詩篇 100 的譯詞", "維基：Kethe；Old 100th", evc(1, [L_OLD100])],
             ["萬方團契（0066）", "合一的詩", "本站詩庫；歷史待查證", evc(3, [], "待查證")]],
        obs=[("處境神學是回應處境的神學。", "維基說，處境神學回應某個特定處境的動態。", "l1"),
             ("本土化是把信仰適應文化。", "維基說，本土化是把基督教教導與做法適應各個文化。", "l1"),
             ("多元與合一。", "把徒 17:26 與詩歌的萬族連起來，是教學上的詮釋。", "l2")],
        l1="Inculturation、Contextual theology、Areopagus sermon、Old 100th（英維基）；徒 17:26（和合本）。",
        l2="「多元合一」等教學說明；詩與文化神學的對應。",
        l3="各地詩歌與文化的關係；萬方團契的歷史；影片；個別神學立場的比較。",
        internal=[("E02-6-ethnomusicology.html", "E02.6 民族音樂學（站內）"), ("D03-6-indigenous-hymnody-translation.html", "D03.6 本土詩歌與翻譯（站內）"),
                  ("D03-5-cross-cultural-mission.html", "D03.5 跨文化宣教（站內）"), ("../prisms/prism_02_theology.html", "十五看法 · 02 神學（站內）"),
                  ("../prisms/prism_10_mission.html", "十五看法 · 10 宣教（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Inculturation", "Inculturation"), ("Contextual theology", "Contextual_theology"), ("Areopagus sermon", "Areopagus_sermon"), ("Biblical hermeneutics", "Biblical_hermeneutics"), ("Great Commission", "Great_Commission"), ("Old 100th", "Old_Hundredth"), ("Pentecost", "Pentecost")],
        card_name="文化神學檢視卡（可列印）",
        terms=["文化 · Culture", "處境化 · Contextualization", "本土化 · Inculturation", "多元 · Diversity", "合一 · Unity", "萬民 · Nations",
               "雅典講道 · Areopagus", "詮釋 · Hermeneutics", "宣教 · Mission", "敬拜 · Worship"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "文化神學有不同立場，本頁不替任何立場定論。",
                '<span class="pending">待核</span> 萬方團契的歷史；詩歌與文化差異的關係。'],
        f6=(("想", "練習 A：回想"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：回想 · 5 分鐘 · 個人", "想一件你教會裡的事，是來自你的文化而不是聖經，寫下來。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Inculturation、Contextual theology、Areopagus sermon（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "哪些文化的表達值得保留？哪些需要更新？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：讀徒 17:26，請學員說說「萬族」在今天教會的意思。結尾說明：不替任何立場定論。"),
            '<a href="E02-6-ethnomusicology.html">打開 E02.6 民族音樂學 →</a>',
            [("E02-6-ethnomusicology.html", "同區 · 前科", "E02.6 民族音樂學", "民族音樂學"),
             ("D03-6-indigenous-hymnody-translation.html", "延伸", "D03.6 本土詩歌與翻譯", "本土"),
             ("E03-1-life-values-life-issues.html", "下一區 · 人生", "E03.1 人生價值", "人生")]),
        qa=[("處境神學是什麼？", "回應特定處境動態的神學。"), ("本土化是什麼？", "把基督教教導與做法適應各個文化。"),
            ("徒 17:26 說什麼？", "神從一本造出萬族的人。"), ("本頁替立場定論嗎？", "不定論。")],
        pairs=[("回應特定處境的神學", "處境神學"), ("把信仰適應文化", "本土化"), ("保羅在雅典的講道", "雅典講道"),
               ("神從一本造出萬族", "徒 17:26"), ("Old 100th 曲調", "萬民萬族")],
    )
    return mk(S)

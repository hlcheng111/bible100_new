# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "C01-2-biblical-theology.html"

L_BT = W("英維基 Biblical theology", "Biblical_theology")
L_COV = W("英維基 Covenant (biblical)", "Covenant_(biblical)")
L_ABR = W("英維基 Covenant of the pieces", "Abrahamic_covenant")
L_OTT = W("英維基 Old Testament theology", "Old_Testament_theology")
L_GOA = W("英維基 The God of Abraham Praise", "The_God_of_Abraham_Praise")
L_YIG = W("英維基 Yigdal", "Yigdal")
B_GEN17 = bib("創 17:7", "Genesis 17:7")
B_HEB1 = bib("來 1:1-2", "Hebrews 1:1-2")


def build():
    S = dict(
        code="C01.2", door="THEO", zh="聖經神學", en="Biblical Theology", type="THEO 信仰概念型", typezh="信仰概念型",
        lens="看法 02 神學 · 01 經文", route="站內路線：聖經與神學（待編號）",
        lead="聖經神學是順著聖經本身的發展來讀神學。這一科只講五樣：聖經神學是什麼、舊約神學、新約神學、約、詩與約；再用站內兩首詩，看看詩歌怎樣唱出神與亞伯拉罕的約。",
        hook="我們唱「亞伯拉罕的神」的時候，唱的是猶太詩〈Yigdal〉改寫的英文詩；維基說，它由 Thomas Olivers 改寫，標題取自出埃及記「我是你父親的神，亞伯拉罕的神」。",
        w1=("The God of Abraham praise", "站內詩頁題為「亞伯拉罕的神」（本站詩庫），曲名 LEONI；英文首句為公有領域，只引首句，不引全文。"),
        yt="The+God+of+Abraham+Praise+Leoni+hymn", ytname="The God of Abraham Praise",
        w3=("我要與你並你世世代代的後裔堅立我的約，作永遠的約，是要作你和你後裔的神。", "創 17:7", B_GEN17),
        w4=("Biblical theology is the study of the Bible's teachings as organic developments through biblical history.",
            "聖經神學是把聖經的教導，當作貫穿聖經歷史、有機發展的內容來研究。", L_BT), w4name="聖經神學",
        nb=[("C01.1 聖經背景", "聖經的背景", "C01-1-biblical-background.html"), ("C01.3 聖經詩歌", "聖經裡的詩", "C01-3-biblical-poetry.html"),
            ("C01.4 詩篇", "詩篇的歌", "C01-4-psalms.html"), ("C01.5 釋經", "怎樣讀經", "C01-5-exegesis.html"),
            ("C01.6 經文互引", "經文互相引用", "C01-6-intertextuality.html"), ("C02.1 神論", "一位神", "C02-1-doctrine-of-god.html")],
        center="你在這裡 · 聖經的整體", caption="聖經神學在信仰門的聖經與神學區：旁邊是聖經背景、聖經詩歌、詩篇、釋經與經文互引，也連到神論。方塊都可以點。",
        intro=("<p><strong>聖經神學（Biblical Theology）</strong>這一科問的是：聖經作為一個整體，怎樣一步一步說出神的作為？維基說，聖經神學這個詞各家用法不同，向來難下定義；"
               "它常被描述為研究聖經教導怎樣貫穿聖經歷史、逐步展開。本科只取五樣：<b>聖經神學是什麼、舊約神學、新約神學、約、詩與約</b>。"
               "釋經見 C01.5，神論見 C02.1。</p>"),
        three=[("為什麼要學", "唱詩常把整本聖經的主題濃縮在一首詩裡；知道聖經神學的基本想法，才讀得懂詩裡的「約」「應許」。"),
               ("學完你能做什麼", "能說出聖經神學大概是什麼；能分辨舊約神學與新約神學；能說出「約」是什麼；能說出一首站內詩與亞伯拉罕的約的連結。"),
               ("這科不做什麼", "不替各宗派的約神學、時代論等定論；不教完整的神學系統（見 C02）；不評論學者。")],
        who=[("小白", "先讀開場詩的第一行，想想「亞伯拉罕的神」是在說誰。"),
             ("教者", "用 4.1 的兩首詩，讓學員找詩裡與經文相呼應的句子。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("讀", "讀經文"), ("連", "連到整體"), ("分", "舊約新約"), ("唱", "唱一首詩")),
        warn="約神學與聖經神學的各種流派看法不一；本頁只列維基的基本說明，不替任何學派定論。",
        t32="聖經神學五件事", r32intro="下表取自英維基；<b>只取最基本的意思</b>，不是完整的聖經神學。",
        tree=[("聖經神學", ["舊約神學", "新約神學"]), ("約", ["亞伯拉罕", "新約"]), ("詩歌", ["猶太詩", "基督教改寫"])],
        r31=[
            ["聖經神學<div class=\"en-s\">Biblical theology</div>", "維基：研究聖經的教導怎樣有機地貫穿聖經歷史；用法各家不同，向來難定義", "來 1:1-2", "—", evc(1, [L_BT, B_HEB1])],
            ["舊約神學<div class=\"en-s\">Old Testament theology</div>", "維基：聖經神學的分支；專注於舊約或希伯來聖經", "—", "—", evc(1, [L_OTT, L_BT])],
            ["約<div class=\"en-s\">Covenant</div>", "維基：希伯來聖經記載多個與神所立的約，如挪亞、亞伯拉罕、以色列人、大衛", "創 17:7", "亞伯拉罕的神", evc(1, [L_COV, B_GEN17])],
            ["亞伯拉罕的約<div class=\"en-s\">Covenant with Abraham</div>", "維基說這是神與列祖所立的一系列約中的第一個；神應許亞伯拉罕的後裔承受那地", "創 17:7", "亞伯拉罕的神", evc(1, [L_ABR, B_GEN17])],
            ["詩與約<div class=\"en-s\">Hymn &amp; covenant</div>", "站內〈亞伯拉罕的神〉標題指向亞伯拉罕；詩與創 17:7 的連結屬詮釋", "創 17:7", "亞伯拉罕的神", evc(2, [L_GOA, B_GEN17], "詮釋")],
        ],
        r32=[
            ["聖經神學", "維基：研究聖經的教導，當作貫穿聖經歷史、逐步展開的有機發展；有人把它當作一種方法，也有人指它的內容", "來 1:1-2", "—", evc(1, [L_BT, B_HEB1], "可核對")],
            ["學科的分支", "維基：分成舊約神學與新約神學；舊約神學原是基督教的工作，20 世紀起納入女性與猶太學者的聲音", "—", "—", evc(1, [L_BT, L_OTT], "可核對")],
            ["福音派的用法", "維基：福音派強調啟示是漸進的；聖經神學描述啟示的展開過程，而不是定出最後的教義", "—", "—", evc(1, [L_BT], "可核對")],
            ["約", "維基：希伯來聖經有多個約，包括挪亞約、亞伯拉罕約、以色列民、祭司、大衛家的約；形式與古代近東的條約相似", "創 17:7", "—", evc(1, [L_COV, B_GEN17], "可核對")],
            ["〈亞伯拉罕的神〉", "維基：Thomas Olivers 把猶太詩〈Yigdal〉改寫並基督教化，1772 年首次出版；標題取自出埃及記的經文", "—", "亞伯拉罕的神", evc(1, [L_GOA, L_YIG], "可核對")],
        ],
        bound_h="不作裁決：", bound_t="新約是舊約的「取代」還是「成全」，或兩約並行，維基說基督徒意見不一；本頁不作裁決，只列各約的基本記載。",
        cards=[
            dict(zh="亞伯拉罕的神", en="The God of Abraham Praise", id="hymn_most_0013", rows=[
                ("詞", "維基：Thomas Olivers 改寫猶太詩〈Yigdal〉並基督教化，1772 年首次出版"),
                ("曲", "維基：曲調 Leoni，取名自會堂的領唱者 Myer Lyon，旋律取自猶太曲調"),
                ("原詩", "〈Yigdal〉：猶太教晨禱開首與晚禱結束的詩，據 Maimonides 的十三信條（維基）"),
                ("標題", "維基：取自出埃及記的經文「我是你父親的神，亞伯拉罕的神」")],
                ver=vf("詩的歷史") + "：見 " + L_GOA + "、" + L_YIG,
                note="維基有關年份的說法略有出入（開頭說 1770 年訪問，內文說 1772 年）；本站不作裁決。本站詩庫標作者為 Daniel ben Judah，與維基〈Yigdal〉條說有人認為 Daniel ben Judah 為原詩作者相合，但維基也說作者有爭議。"),
            dict(zh="萬福源頭", en="Come, Thou Fount", id="hymn_most_0100", rows=[
                ("題目", "Come, Thou Fount（本站詩庫）"),
                ("作者", "Robert Robinson（本站詩庫標記）"),
                ("曲", "NETTLETON（本站詩庫）"),
                ("狀態", "這首詩暫無可核對的專條")],
                ver=vf("詩的背景") + "：<span class=\"ev l3\">待查證</span>",
                note="本站只列詩庫資料；詩的寫作背景暫未核實，亦不採用未經核實的說法。"),
        ],
        t41="站內兩首：與約有關的詩",
        r41=[["亞伯拉罕的神（0013）", "標題直指亞伯拉罕；詩來自猶太詩 Yigdal", "維基：Olivers，1772 年；Yigdal", evc(1, [L_GOA, L_YIG])],
             ["萬福源頭（0100）", "詩的主題與詩中的恩典相關（詮釋）；詩本身待查", "詩庫資料；詩本身待查", evc(3, [], "待查證")]],
        obs=[("詩常把整本聖經濃縮起來。", "維基說〈亞伯拉罕的神〉把猶太詩改寫為基督教的詩，並以經文註明每一行。", "l1"),
             ("約是聖經的主線之一。", "維基說希伯來聖經有多個約，亞伯拉罕的約是其中之一。", "l1"),
             ("詩與約的連結需要解釋。", "把詩連到創 17:7 與來 1:1-2 的主題，是教學上的連結，不是維基的記載。", "l2")],
        l1="Biblical theology、Old Testament theology、Covenant (biblical)、Covenant of the pieces、The God of Abraham Praise、Yigdal（英維基）；創 17:7、來 1:1-2（和合本）。",
        l2="「詩與約的連結」等教學說明；詩與聖經神學的對應。",
        l3="〈萬福源頭〉的寫作背景；〈亞伯拉罕的神〉年份的出入；各學派對約的詮釋；影片；教學的課時安排。",
        internal=[("C01-5-exegesis.html", "C01.5 釋經（站內）"), ("C01-6-intertextuality.html", "C01.6 經文互引（站內）"),
                  ("C02-1-doctrine-of-god.html", "C02.1 神論（站內）"), ("../prisms/prism_01_scripture.html", "十五看法 · 01 經文（站內）"),
                  ("../prisms/prism_02_theology.html", "十五看法 · 02 神學（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Biblical theology", "Biblical_theology"), ("Old Testament theology", "Old_Testament_theology"), ("Covenant (biblical)", "Covenant_(biblical)"),
              ("Covenant of the pieces", "Abrahamic_covenant"), ("The God of Abraham Praise", "The_God_of_Abraham_Praise"), ("Yigdal", "Yigdal")],
        card_name="聖經神學學習卡（可列印）",
        terms=["聖經神學 · Biblical theology", "舊約神學 · OT theology", "新約神學 · NT theology", "約 · Covenant", "亞伯拉罕 · Abraham", "啟示 · Revelation",
               "漸進 · Progressive", "系統神學 · Systematic theology", "詩 · Hymn", "應許 · Promise"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "各學派對約與新舊約關係的詮釋，本站不作裁決。",
                '<span class="pending">待核</span> 〈萬福源頭〉的寫作背景；〈亞伯拉罕的神〉年份的出入。'],
        f6=(("讀", "練習 A：讀經文"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：讀經文 · 5 分鐘 · 個人", "讀創 17:7 與來 1:1-2，各寫一句：神怎樣向人說話？再說說《亞伯拉罕的神》哪一句與它最近。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Biblical theology、Covenant（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "一首把舊約改寫成基督教詩的詩，我們可以怎樣用它來讀整本聖經？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用創 17:7 與《亞伯拉罕的神》，帶學員說說「約」。結尾說明：各學派對新舊約關係看法不一，本站不裁決。"),
            '<a href="C01-5-exegesis.html">打開 C01.5 釋經 →</a>',
            [("C01-3-biblical-poetry.html", "同區 · 下一科", "C01.3 聖經詩歌", "聖經裡的詩"),
             ("C01-5-exegesis.html", "同區 · 延伸", "C01.5 釋經", "怎樣讀經"),
             ("C02-1-doctrine-of-god.html", "同門 · 神學", "C02.1 神論", "一位神")]),
        qa=[("維基說聖經神學是研究什麼？", "聖經的教導怎樣貫穿聖經歷史、有機發展。"), ("聖經神學分為哪兩個分支？", "舊約神學與新約神學。"),
            ("〈亞伯拉罕的神〉是改寫自哪首猶太詩？", "Yigdal。"), ("誰把〈Yigdal〉改寫成英文詩？", "Thomas Olivers。")],
        pairs=[("聖經神學的兩個分支", "舊約與新約神學"), ("〈亞伯拉罕的神〉改寫自", "Yigdal"), ("〈亞伯拉罕的神〉的改寫者", "Thomas Olivers"),
               ("曲調 Leoni 的名字取自", "Myer Lyon"), ("〈亞伯拉罕的神〉首次出版的年份", "1772")],
    )
    return mk(S)

# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "C01-1-biblical-background.html"

L_BIBLE = W("英維基 Bible", "Bible")
L_OT = W("英維基 Old Testament", "Old Testament")
L_NT = W("英維基 New Testament", "New Testament")
L_CANON = W("英維基 Biblical canon", "Biblical_canon")
L_TRANS = W("英維基 Bible translations", "Bible_translations")
L_POET = W("英維基 Biblical poetry", "Biblical_poetry")
L_COW = W("英維基 God Moves in a Mysterious Way", "God_Moves_in_a_Mysterious_Way")
B_2TIM = bib("提後 3:16", "2 Timothy 3:16")
B_LUKE44 = bib("路 24:44", "Luke 24:44")


def build():
    S = dict(
        code="C01.1", door="THEO", zh="聖經背景", en="Biblical Background", type="THEO 信仰概念型", typezh="信仰概念型",
        lens="看法 01 經文 · 02 神學", route="站內路線：聖經與神學（待編號）",
        lead="詩歌唱的是聖經。這一科只講五樣：聖經是什麼、舊約、新約、正典、翻譯；再用站內兩首詩，看看詩歌怎樣從聖經的背景中長出來。",
        hook="我們唱「上主作為何等奧祕」的時候，唱的是 1773 年的詩；維基說，它出自英國詩人 William Cowper，原題是〈Light Shining out of Darkness〉，由朋友 John Newton 在 1774 年出版。",
        w1=("God moves in a mysterious way", "站內詩頁題為「上主作為何等奧祕」，標為 William Cowper（本站詩庫），曲 DUNDEE。只引首句；詩已屬公有領域，但本站只引首句。"),
        yt="God+Moves+in+a+Mysterious+Way+Cowper+hymn+Dundee", ytname="God Moves in a Mysterious Way",
        w3=("聖經都是神所默示的，於教訓、督責、使人歸正、教導人學義都是有益的，", "提後 3:16", B_2TIM),
        w4=("The Bible is an anthology of religious texts that are central to Judaism and Christianity.",
            "聖經是一部宗教文本的選集，對猶太教與基督教來說都是核心。", L_BIBLE), w4name="聖經",
        nb=[("C01.2 聖經神學", "聖經的主題", "C01-2-biblical-theology.html"), ("C01.3 聖經詩歌", "聖經裡的詩", "C01-3-biblical-poetry.html"),
            ("C01.4 詩篇", "詩篇與詩歌", "C01-4-psalms.html"), ("C01.5 釋經", "怎樣讀經文", "C01-5-exegesis.html"),
            ("C01.6 經文互文", "經文與經文", "C01-6-intertextuality.html"), ("C03.1 信經", "信仰的告白", "C03-1-creeds.html")],
        center="你在這裡 · 聖經背景", caption="聖經背景在信仰門的聖經區：旁邊是聖經神學、聖經詩歌、詩篇、釋經、經文互文，也連到信經。方塊都可以點。",
        intro=("<p><strong>聖經背景（Biblical Background）</strong>這一科問的是：詩歌所唱的聖經，是一本怎樣的書？維基說，聖經是一部宗教文本的選集，包含指示、故事、詩歌、書信、預言等不同體裁；"
               "由不同的宗教群體編成各種正典。本科只取五樣：<b>聖經是什麼、舊約、新約、正典、翻譯</b>。聖經詩歌見 C01.3，釋經見 C01.5。</p>"),
        three=[("為什麼要學", "詩歌的字句多半來自聖經；知道聖經是一部怎樣的書，才懂詩歌的根。"),
               ("學完你能做什麼", "能說出聖經包含哪些體裁；能說出舊約與新約的基本分別；能說出「正典」是什麼；能說出一首站內詩怎樣連到聖經。"),
               ("這科不做什麼", "不評各宗派的正典與詮釋；不寫完整的聖經導論；不替任何神學立場定論。")],
        who=[("小白", "先讀開場詩的第一行，再翻開聖經找一處你想到的經文。"),
             ("教者", "用 4.1 的兩首詩，讓學員找出詩裡的聖經影子。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("讀", "讀聖經"), ("分", "分舊約與新約"), ("識", "認識正典"), ("唱", "唱出來")),
        warn="各宗派對聖經的正典、默示與詮釋有不同的主張；本頁只列維基的基本事實，不評各宗派。",
        t32="聖經背景五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是完整的聖經導論。",
        tree=[("聖經", ["舊約", "新約"]), ("正典", ["各宗派"]), ("傳播", ["翻譯", "詩歌"])],
        r31=[
            ["聖經<div class=\"en-s\">Bible</div>", "宗教文本的選集，對猶太教與基督教是核心；包含指示、故事、詩歌、書信、預言", "提後 3:16", "上主作為何等奧祕", evc(1, [L_BIBLE, B_2TIM])],
            ["舊約<div class=\"en-s\">Old Testament</div>", "維基：基督教聖經的第一部分，主要以希伯來聖經的 24 卷書為基礎", "路 24:44", "—", evc(1, [L_OT, B_LUKE44])],
            ["新約<div class=\"en-s\">New Testament</div>", "維基：基督教聖經的第二部分，27 卷書，以希臘文寫成", "—", "—", evc(1, [L_NT])],
            ["正典<div class=\"en-s\">Biblical canon</div>", "維基：某個猶太或基督教群體視為聖經的書卷的集合", "—", "—", evc(1, [L_CANON])],
            ["翻譯<div class=\"en-s\">Bible translations</div>", "維基：聖經從希伯來文、亞蘭文、希臘文譯成許多語言", "—", "—", evc(1, [L_TRANS])],
        ],
        r32=[
            ["聖經是什麼", "維基：對猶太教與基督教是核心；各宗教群體編成不同的正典；信徒一般認為出於神的默示，但理解的方式各有不同", "提後 3:16", "—", evc(1, [L_BIBLE, B_2TIM], "可核對")],
            ["舊約", "維基：主要以 24 卷希伯來聖經為基礎；在書卷次序、經文傳統，有些傳統在內容上，與猶太正典有別；傳統分為四部分", "路 24:44", "—", evc(1, [L_OT, B_LUKE44], "可核對")],
            ["新約", "維基：27 卷書，以希臘文寫成；包括四福音、使徒行傳、書信與啟示錄；正典在最初幾個世紀逐漸形成", "—", "—", evc(1, [L_NT], "可核對")],
            ["正典", "維基：canon 源於希臘文 kanōn，意思是「尺」；各宗派的正典經過討論與同意而形成，有些書卷有爭議", "—", "—", evc(1, [L_CANON], "可核對")],
            ["聖經詩歌", "維基：古希伯來人在聖經中辨認出詩歌部分；詩歌的許多特色在翻譯成英文時失去", "—", "—", evc(1, [L_POET], "可核對")],
        ],
        bound_h="不作裁決：", bound_t="各宗派對正典的範圍、默示的方式與詮釋有不同主張；本頁只列維基的說明，不替任何一方定論。",
        cards=[
            dict(zh="上主作為何等奧祕", en="God Moves in a Mysterious Way", id="hymn_most_0012", rows=[
                ("詞", "William Cowper（1731–1800），1773 年；原題〈Light Shining out of Darkness〉（維基）"),
                ("出版", "維基：由朋友 John Newton 於 1774 年在 Twenty-six Letters on Religious Subjects 中發表"),
                ("曲", "DUNDEE（Ravenscroft）（本站詩庫）；維基說 Dundee 是常用的另一個曲調"),
                ("特色", "維基：共六節；是 Cowper 寫的最後一首聖詩")],
                ver=vf("詩的歷史") + "：見 " + L_COW,
                note="維基還提到 Cowper 寫這首詩的前後處境；本頁不引述那些個人細節，只列詩的出版事實。"),
            dict(zh="樂哉，救主為王", en="Rejoice, the Lord Is King", id="hymn_most_0057", rows=[
                ("題目", "Rejoice, the Lord Is King（本站詩庫）"),
                ("作者", "Charles Wesley（本站詩庫標記）"),
                ("曲", "DARWALL'S 148th（本站詩庫）"),
                ("狀態", "這首詩暫無可核對的專條")],
                ver=vf("詩的背景") + "：<span class=\"ev l3\">待查證</span>",
                note="本站只列詩庫資料；詩的寫作背景與所引的聖經經文暫未核實，也不採用未經核實的說法。"),
        ],
        t41="站內兩首：詩歌的聖經根",
        r41=[["上主作為何等奧祕（0012）", "有清楚的來歷：1773 年寫作，1774 年出版", "維基：Cowper；Newton", evc(1, [L_COW])],
             ["樂哉，救主為王（0057）", "標題表達「主作王」的宣告；詩本身待查", "詩庫資料；背景待查", evc(3, [], "待查證")]],
        obs=[("詩歌根植於聖經。", "把兩首詩連到聖經的背景，是教學上的連結；詩與經文的具體對應，請讀者自己對照。", "l2"),
             ("一首詩有自己的歷史。", "維基說〈上主作為何等奧祕〉寫於 1773 年，1774 年由 Newton 出版。", "l1"),
             ("聖經是一部選集。", "維基說聖經包含指示、故事、詩歌、書信、預言等不同體裁。", "l1")],
        l1="Bible、Old Testament、New Testament、Biblical canon、Bible translations、Biblical poetry、God Moves in a Mysterious Way（英維基）；提後 3:16、路 24:44（和合本）。",
        l2="「詩歌根植於聖經」等教學說明；詩與聖經的對應。",
        l3="〈樂哉，救主為王〉的背景；各宗派的正典與詮釋；影片；教學的課時安排。",
        internal=[("C01-2-biblical-theology.html", "C01.2 聖經神學（站內）"), ("C01-3-biblical-poetry.html", "C01.3 聖經詩歌（站內）"),
                  ("C01-5-exegesis.html", "C01.5 釋經（站內）"), ("../prisms/prism_01_scripture.html", "十五看法 · 01 經文（站內）"),
                  ("../prisms/prism_02_theology.html", "十五看法 · 02 神學（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Bible", "Bible"), ("Old Testament", "Old Testament"), ("New Testament", "New Testament"), ("Biblical canon", "Biblical_canon"),
              ("Bible translations", "Bible_translations"), ("Biblical poetry", "Biblical_poetry")],
        card_name="聖經背景檢視卡（可列印）",
        terms=["聖經 · Bible", "舊約 · Old Testament", "新約 · New Testament", "正典 · Canon", "希伯來文 · Hebrew", "希臘文 · Greek",
               "福音書 · Gospels", "書信 · Epistles", "翻譯 · Translation", "默示 · Inspiration"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "各宗派的正典範圍與詮釋，本站不作裁決。",
                '<span class="pending">待核</span> 〈樂哉，救主為王〉的背景。'],
        f6=(("想", "練習 A：找經文"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：找經文 · 5 分鐘 · 個人", "選一首你熟悉的詩，找出一句你覺得出自聖經的句子，並寫下是哪卷書。", "我的發現……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Bible、Old Testament、New Testament（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "知道聖經是一部有不同體裁的選集，對我們讀詩歌有什麼幫助？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用提後 3:16 與〈上主作為何等奧祕〉，帶學員認識聖經與詩歌的關係。結尾說明：各宗派的正典與詮釋不同，本站不作裁決。"),
            '<a href="C01-2-biblical-theology.html">打開 C01.2 聖經神學 →</a>',
            [("C01-2-biblical-theology.html", "同區 · 下一科", "C01.2 聖經神學", "聖經的主題"),
             ("C01-3-biblical-poetry.html", "同區 · 延伸", "C01.3 聖經詩歌", "聖經裡的詩"),
             ("C01-5-exegesis.html", "同區 · 延伸", "C01.5 釋經", "怎樣讀經文")]),
        qa=[("新約有多少卷書？", "27 卷。"), ("舊約主要以多少卷的希伯來聖經為基礎？", "24 卷。"),
            ("canon 源於希臘文的哪個字？", "kanōn（尺）。"), ("〈上主作為何等奧祕〉哪一年由誰出版？", "1774 年，John Newton。")],
        pairs=[("新約的卷數", "27"), ("希伯來聖經的卷數", "24"), ("新約書寫的語言", "希臘文"),
               ("〈上主作為何等奧祕〉的作者", "William Cowper"), ("正典的原意", "尺")],
    )
    return mk(S)

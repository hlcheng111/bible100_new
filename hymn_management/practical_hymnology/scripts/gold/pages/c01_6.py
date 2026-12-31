# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "C01-6-intertextuality.html"

L_INT = W("英維基 Intertextuality", "Intertextuality")
L_ALL = W("英維基 Allusion", "Allusion")
L_TYPE = W("英維基 Typology (theology)", "Typology_(theology)")
L_P22 = W("英維基 Psalm 22", "Psalm_22")
L_KING = W("英維基 The King of Love My Shepherd Is", "The_King_of_Love_My_Shepherd_Is")
L_BAKER = W("英維基 Henry Williams Baker", "Henry_Williams_Baker")
L_OT = W("英維基 Old Testament", "Old Testament")
B_LUKE27 = bib("路 24:27", "Luke 24:27")
B_PS22 = bib("詩 22:1", "Psalm 22:1")
B_MATT27 = bib("太 27:46", "Matthew 27:46")


def build():
    S = dict(
        code="C01.6", door="THEO", zh="經文互文", en="Intertextuality", type="THEO 信仰概念型", typezh="信仰概念型",
        lens="看法 01 經文 · 02 神學", route="站內路線：聖經與神學（待編號）",
        lead="經文與經文之間，常有回響。這一科只講五樣：互文、引用與暗示、預表、詩篇與新約、詩歌裡的經文；再用站內兩首詩，看看詩歌怎樣回應聖經。",
        hook="我們唱「仁愛君王是我善牧」的時候，唱的是詩篇 23 篇的回響；維基說，它是 1868 年 Henry Williams Baker 的詩，根據 Edmund Prys 的威爾斯文詩篇 23 篇。",
        w1=("The King of love my Shepherd is", "站內詩頁題為「仁愛君王是我善牧」，標為 H. W. Baker（本站詩庫），曲 ST. COLUMBA。只引首句；詩已屬公有領域，但本站只引首句。"),
        yt="The+King+of+Love+My+Shepherd+Is+hymn+St+Columba", ytname="The King of Love My Shepherd Is",
        w3=("於是從摩西和眾先知起，凡經上所指著自己的話都給他們講解明白了。", "路 24:27", B_LUKE27),
        w4=("Intertextuality is the shaping of a text's meaning by another text.",
            "互文性是指一個文本的意義，受另一個文本所塑造。", L_INT), w4name="互文性",
        nb=[("C01.1 聖經背景", "聖經是什麼", "C01-1-biblical-background.html"), ("C01.2 聖經神學", "聖經的主題", "C01-2-biblical-theology.html"),
            ("C01.3 聖經詩歌", "聖經裡的詩", "C01-3-biblical-poetry.html"), ("C01.4 詩篇", "詩篇與詩歌", "C01-4-psalms.html"),
            ("C01.5 釋經", "怎樣讀經文", "C01-5-exegesis.html"), ("C02.2 基督論", "經文指向基督", "C02-2-christology.html")],
        center="你在這裡 · 經文互文", caption="經文互文在信仰門的聖經區：旁邊是聖經背景、聖經神學、聖經詩歌、詩篇與釋經，也連到基督論。方塊都可以點。",
        intro=("<p><strong>經文互文（Intertextuality）</strong>這一科問的是：一段經文怎樣呼應另一段？維基說，互文性是指一個文本的意義，受另一個文本所塑造，方式包括引用、暗示、翻譯等；"
               "新約有許多暗示詩篇 22 篇的地方，主要在耶穌被釘十字架的記載中。本科只取五樣：<b>互文、引用與暗示、預表、詩篇與新約、詩歌裡的經文</b>。"
               "詩篇見 C01.4，釋經見 C01.5。</p>"),
        three=[("為什麼要學", "詩歌常常引用或暗示聖經；知道經文之間的回響，才能聽懂詩歌裡的聖經。"),
               ("學完你能做什麼", "能說出互文性是什麼；能分辨引用與暗示；能說出詩 22:1 與太 27:46 的關係；能說出一首站內詩怎樣回應詩篇。"),
               ("這科不做什麼", "不評各種詮釋方法的對錯；不替任何預表解釋定論；不寫完整的解經學導論。")],
        who=[("小白", "先讀開場詩的第一行，再翻開詩篇 23 篇，看看有什麼相同。"),
             ("教者", "用 4.1 的兩首詩，讓學員找出詩與經文的相同處。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("找", "找回響"), ("分", "分引用與暗示"), ("讀", "兩段並讀"), ("唱", "唱出來")),
        warn="各種預表與詮釋方法，各宗派有不同的主張；本頁只列維基的基本說明，不評任何一方。",
        t32="經文互文五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是完整的解經學。",
        tree=[("互文", ["引用", "暗示"]), ("舊約與新約", ["預表", "詩篇 22"]), ("詩歌", ["詩篇 23"])],
        r31=[
            ["互文性<div class=\"en-s\">Intertextuality</div>", "一個文本的意義，受另一個文本所塑造；方式包括引用、暗示、翻譯等", "路 24:27", "—", evc(1, [L_INT, B_LUKE27])],
            ["暗示<div class=\"en-s\">Allusion</div>", "維基：提及某人或某事而不說出名字，讓聽眾自己領會其中的連結", "—", "—", evc(1, [L_ALL])],
            ["預表<div class=\"en-s\">Typology</div>", "維基：舊約的事件、人物被視為預示新約中基督的事或層面", "路 24:27", "—", evc(1, [L_TYPE, B_LUKE27])],
            ["詩篇 22 與新約<div class=\"en-s\">Psalm 22</div>", "維基：新約多處暗示詩 22；第 1 節在可 15:34 與太 27:46 被引用", "詩 22:1", "—", evc(1, [L_P22, B_PS22, B_MATT27])],
            ["詩篇 23 與詩歌<div class=\"en-s\">Psalm 23</div>", "維基：〈仁愛君王是我善牧〉根據 Edmund Prys 的威爾斯文詩篇 23 篇", "—", "仁愛君王是我善牧", evc(1, [L_KING, L_BAKER])],
        ],
        r32=[
            ["互文性", "維基：一個文本的意義受另一個文本所塑造；可由作者刻意經營，也可由讀者察覺；不一定出於刻意", "路 24:27", "—", evc(1, [L_INT, B_LUKE27], "可核對")],
            ["暗示", "維基：不說出名字的提及，讓聽眾領會；若明確解釋連結，則多稱為「參照」", "—", "—", evc(1, [L_ALL], "可核對")],
            ["預表", "維基：基督教神學中，舊約的事件、人物或話語被視為預表，新約中基督的事或層面是其對應", "路 24:27", "—", evc(1, [L_TYPE, B_LUKE27], "可核對")],
            ["詩 22:1 與太 27:46", "維基：詩 22:1「我的神，我的神，為什麼離棄我」在可 15:34 與太 27:46 被引用", "詩 22:1", "—", evc(1, [L_P22, B_PS22, B_MATT27], "可核對")],
            ["〈仁愛君王是我善牧〉", "維基：1868 年 Baker 的詩，根據 Prys 的威爾斯文詩篇 23 篇；曲調有 Dominus Regit Me、St. Columba 等", "—", "仁愛君王是我善牧", evc(1, [L_KING], "可核對")],
        ],
        bound_h="不作裁決：", bound_t="哪些舊約經文是「預表」、新約怎樣引用舊約，學者與各宗派有不同看法；本頁只列維基的說明，不替任何一方定論。",
        cards=[
            dict(zh="仁愛君王是我善牧", en="The King of Love My Shepherd Is", id="hymn_most_0135", rows=[
                ("詞", "Henry Williams Baker，1868 年；根據 Edmund Prys 的威爾斯文詩篇 23 篇（維基）"),
                ("作者", "維基：Baker 是英國聖公會神父與詩歌作者（1821–1877）"),
                ("曲", "維基：常配 Dominus Regit Me（Dykes）或愛爾蘭曲調 St. Columba 等；本站詩庫標 ST. COLUMBA"),
                ("互文", "與詩篇 23 篇的關係，由維基確認；具體逐句的對應，請讀者自己對照")],
                ver=vf("詩的歷史") + "：見 " + L_KING + " 與 " + L_BAKER,
                note="維基只說明這首詩的來源；詩與詩篇 23 篇逐句的對應，本站不引全文，請讀者自己對照。"),
            dict(zh="基督今复活", en="Jesus Christ Is Risen Today", id="hymn_most_0149", rows=[
                ("題目", "Jesus Christ Is Risen Today（本站詩庫）"),
                ("作者", "Charles Wesley（本站詩庫標記）"),
                ("曲", "LLANFAIR（本站詩庫）"),
                ("狀態", "這首詩暫無可核對的專條；本站不把它與維基的〈Christ the Lord Is Risen Today〉混為一談")],
                ver=vf("詩的背景") + "：<span class=\"ev l3\">待查證</span>",
                note="本站詩庫的作者與曲名，與維基〈Christ the Lord Is Risen Today〉條是否為同一首詩，暫未核實，故不引用該條。"),
        ],
        t41="站內兩首：詩歌怎樣回應聖經",
        r41=[["仁愛君王是我善牧（0135）", "根據詩篇 23 篇的詩；有清楚的來源", "維基：Baker 1868；Prys 的威爾斯文詩篇", evc(1, [L_KING, L_BAKER])],
             ["基督今复活（0149）", "標題宣告復活；詩本身待查", "詩庫資料；背景待查", evc(3, [], "待查證")]],
        obs=[("詩歌可以是經文的回響。", "維基說〈仁愛君王是我善牧〉根據威爾斯文詩篇 23 篇而寫。", "l1"),
             ("新約引用詩篇。", "維基說新約多處暗示詩篇 22 篇，詩 22:1 在太 27:46 被引用。", "l1"),
             ("復活詩與舊約的連結。", "把路 24:27 連到詩歌，是教學上的連結，不是維基對這首詩的記載。", "l2")],
        l1="Intertextuality、Allusion、Typology (theology)、Psalm 22、The King of Love My Shepherd Is、Henry Williams Baker、Old Testament（英維基）；路 24:27、詩 22:1、太 27:46（和合本）。",
        l2="「復活詩與舊約的連結」等教學說明；詩與經文的對應。",
        l3="〈基督今复活〉的背景與所引經文；各種預表與詮釋方法；影片；教學的課時安排。",
        internal=[("C01-4-psalms.html", "C01.4 詩篇（站內）"), ("C01-5-exegesis.html", "C01.5 釋經（站內）"),
                  ("C02-2-christology.html", "C02.2 基督論（站內）"), ("../prisms/prism_01_scripture.html", "十五看法 · 01 經文（站內）"),
                  ("../prisms/prism_02_theology.html", "十五看法 · 02 神學（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Intertextuality", "Intertextuality"), ("Allusion", "Allusion"), ("Typology (theology)", "Typology_(theology)"),
              ("Psalm 22", "Psalm_22"), ("The King of Love My Shepherd Is", "The_King_of_Love_My_Shepherd_Is")],
        card_name="經文互文檢視卡（可列印）",
        terms=["互文 · Intertextuality", "引用 · Quotation", "暗示 · Allusion", "預表 · Type", "對應 · Antitype", "詩篇 · Psalms",
               "新約 · New Testament", "舊約 · Old Testament", "回響 · Echo", "釋經 · Exegesis"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "預表與各種詮釋方法，本站不作裁決。",
                '<span class="pending">待核</span> 〈基督今复活〉的背景與所引經文。'],
        f6=(("找", "練習 A：找回響"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：找回響 · 5 分鐘 · 個人", "並讀詩 22:1 與太 27:46，寫下它們相同與不同的地方各一處。", "我的發現……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Intertextuality、Psalm 22（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "一首詩引用或暗示聖經，怎樣幫助我們讀經？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用路 24:27 與〈仁愛君王是我善牧〉，帶學員找詩與詩篇 23 篇的回響。結尾說明：各種詮釋方法不同，本站不作裁決。"),
            '<a href="C01-4-psalms.html">打開 C01.4 詩篇 →</a>',
            [("C01-4-psalms.html", "同區 · 前科", "C01.4 詩篇", "詩篇與詩歌"),
             ("C01-5-exegesis.html", "同區 · 前科", "C01.5 釋經", "怎樣讀經文"),
             ("C02-2-christology.html", "同門 · 延伸", "C02.2 基督論", "經文指向基督")]),
        qa=[("互文性是什麼？", "一個文本的意義受另一個文本所塑造。"), ("〈仁愛君王是我善牧〉根據哪一篇詩篇？", "詩篇 23 篇。"),
            ("詩 22:1 在新約哪兩處被引用？", "可 15:34 與太 27:46。"), ("〈仁愛君王是我善牧〉是哪一年的詩？", "1868 年。")],
        pairs=[("一個文本的意義受另一個文本所塑造", "互文性"), ("〈仁愛君王是我善牧〉根據的詩篇", "詩篇 23 篇"), ("被太 27:46 引用的詩篇節", "詩 22:1"),
               ("不說出名字的提及", "暗示"), ("〈仁愛君王是我善牧〉的詩年", "1868")],
    )
    return mk(S)

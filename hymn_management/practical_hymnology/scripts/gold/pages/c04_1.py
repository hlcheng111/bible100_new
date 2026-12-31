# -*- coding: utf-8 -*-
from pagekit import *
from mini import mk

FILE = "C04-1-hymn-based-devotion.html"

L_QT = W("英維基 Quiet time", "Quiet_time")
L_MED = W("英維基 Christian meditation", "Christian_meditation")
L_LECTIO = W("英維基 Lectio Divina", "Lectio_Divina")
L_ABIDE = W("英維基 Abide with Me", "Abide_with_Me")
L_MATH = W("英維基 George Matheson", "George_Matheson")
B_PS1 = bib("詩 1:2-3", "Psalm 1:2-3")


def build():
    S = dict(
        code="C04.1", door="THEO", zh="詩歌靈修法", en="Hymn-based Devotion", type="THEO 信仰概念型", typezh="信仰概念型",
        lens="看法 02 神學 · 12 牧養", route="站內路線：聖經與神學（待編號）",
        lead="詩歌也可以是靈修的材料。這一科只講五樣：靈修、默想、禱讀、把詩當禱告、晝夜思想；再用站內兩首詩，看看一首詩怎樣陪人度過一天。",
        hook="我們唱「與主同住」的時候，是在向神禱告；維基說，這首詩是 Lyte 在 1847 年因肺結核將死時寫成的祈禱。",
        w1=("Abide with me; fast falls the eventide", "站內詩頁題為「與主同住」，曲 EVENTIDE（本站詩庫）。只引首句，不引全文。"),
        yt="Abide+with+Me+hymn+Eventide", ytname="Abide with Me",
        w3=("惟喜愛耶和華的律法，晝夜思想，這人便為有福！他要像一棵樹栽在溪水旁，按時候結果子，葉子也不枯乾。凡他所做的盡都順利。", "詩 1:2-3", B_PS1),
        w4=("Quiet time is a regular individual session of Christian spiritual activities, such as prayer, private meditation, contemplation, worship of God, study of the Bible, or reading of a daily devotional.",
            "靈修時間是一段規律的個人基督教屬靈活動，例如禱告、私人默想、默觀、敬拜神、查考聖經或閱讀每日靈修材料。", L_QT), w4name="靈修時間",
        nb=[("C04.2 屬靈傳統", "靈修的傳統", "C04-2-spiritual-traditions.html"), ("C04.3 聖詩的神學", "詩歌的神學", "C04-3-theology-of-hymnody.html"),
            ("C03.3 詩歌與教義對話", "唱出信仰", "C03-3-hymn-doctrine-dialogue.html"), ("D01.8 詩歌與禱告", "崇拜中的禱告", "D01-8-hymns-prayer.html"),
            ("E03.6 苦難與盼望", "苦難中的歌", "E03-6-suffering-hope.html"), ("C01.4 詩篇", "詩篇的默想", "C01-4-psalms.html")],
        center="你在這裡 · 一人一首詩", caption="詩歌靈修法在信仰門的靈修區：旁邊是屬靈傳統、聖詩的神學、詩歌與教義對話，也連到詩歌與禱告、苦難與盼望、詩篇。方塊都可以點。",
        intro=("<p><strong>詩歌靈修法（Hymn-based Devotion）</strong>這一科問的是：一個人怎樣用一首詩來靈修？維基說，靈修時間是一段規律的個人屬靈活動，包括禱告、默想與查經；"
               "詩 1:2 說：「晝夜思想」。本科只取五樣：<b>靈修、默想、禱讀、把詩當禱告、晝夜思想</b>。屬靈傳統見 C04.2，詩篇見 C01.4。</p>"),
        three=[("為什麼要學", "許多人一個人時也唱詩；知道怎樣用一首詩默想、禱告，詩歌就從主日走進平日。"),
               ("學完你能做什麼", "能說出靈修時間是什麼；能說出基督教默想的意思；能說出禱讀的四個步驟；能試著用一首詩做一次十分鐘的靈修。"),
               ("這科不做什麼", "不替任何傳統定靈修的標準；不評論某一種靈修方法的好壞；不取代牧者的屬靈陪伴。")],
        who=[("小白", "先讀開場詩的首句，慢慢讀三遍，想一想它在向神說什麼。"),
             ("教者", "用 4.1 的兩首詩，帶學員做一次五分鐘的默想。"),
             ("學者", "想核對，請看第 5 段與英維基各條目。")],
        f2=(("讀", "慢慢讀"), ("想", "默想一句"), ("禱", "化成禱告"), ("行", "帶進一天")),
        warn="靈修的方法各傳統不同；本頁只列維基的基本事實，不替任何傳統定論，也不取代牧者與屬靈同伴的陪伴。",
        t32="詩歌靈修五件事", r32intro="下表取自英維基；<b>只取最基本的事實</b>，不是靈修手冊。",
        tree=[("安靜", ["靈修時間", "默想"]), ("禱讀", ["讀", "想", "禱", "觀"]), ("詩例", ["與主同住", "偉大的愛"])],
        r31=[
            ["靈修時間<div class=\"en-s\">Quiet time</div>", "維基：規律的個人屬靈活動，包括禱告、默想、查經或閱讀每日靈修材料", "詩 1:2-3", "與主同住", evc(1, [L_QT, B_PS1])],
            ["基督教默想<div class=\"en-s\">Christian meditation</div>", "維基：一種禱告形式，有結構地嘗試留意並反思神的啟示", "詩 1:2-3", "—", evc(1, [L_MED, B_PS1])],
            ["禱讀<div class=\"en-s\">Lectio Divina</div>", "維基：西方基督教的傳統修道實踐，有讀、想、禱、觀四個步驟", "—", "—", evc(1, [L_LECTIO])],
            ["把詩當禱告", "維基：〈Abide with Me〉是一首禱告，求神一生與說話者同在", "—", "與主同住", evc(1, [L_ABIDE])],
            ["晝夜思想", "詩 1:2 說「晝夜思想」；連到每天默想一句詩歌，是詮釋", "詩 1:2-3", "與主同住", evc(2, [B_PS1], "詮釋")],
        ],
        r32=[
            ["靈修時間的來歷", "維基：這個詞是二十世紀的基督新教徒（多為福音派）所用；最早出現在十九世紀末", "—", "—", evc(1, [L_QT], "可核對")],
            ["靈修的三個要素", "維基：Billy Graham 建議：禱告、讀經、默想；許多人也加上寫日記", "—", "—", evc(1, [L_QT], "可核對")],
            ["默想在禱告中的位置", "維基：在東西方教會，默想是禱告三階段的中間：比口禱更多反思，比默觀更有結構", "—", "—", evc(1, [L_MED], "可核對")],
            ["禱讀的四步", "維基：讀、默想、禱告、默觀；重點不是神學分析，而是以基督為鑰匙去領受", "—", "—", evc(1, [L_LECTIO], "可核對")],
            ["〈Abide with Me〉與聖經", "維基：詩的第一句呼應路 24:29；不同教會的詩集常略去其中幾節", "—", "—", evc(1, [L_ABIDE], "可核對")],
        ],
        bound_h="界線：", bound_t="哪一種靈修方法最好，各傳統看法不同；本頁只列維基的基本事實，不替任何傳統定論，也不取代牧者與屬靈同伴的陪伴。",
        cards=[
            dict(zh="與主同住", en="Abide with Me", id="hymn_most_0095", rows=[
                ("題目", "Abide with Me（本站詩庫題中文「與主同住」）"),
                ("詞", "Henry Francis Lyte，1847 年（維基）"),
                ("曲", "EVENTIDE，William Henry Monk，1861 年（維基）"),
                ("狀態", "維基有專條，可核對")],
                ver=vf("詞與曲的來歷") + "：見 " + L_ABIDE + "。",
                note="維基說，這是一首求神一生與說話者同在的禱告，第一句呼應路 24:29；詩首次在 Lyte 的喪禮上唱出。"),
            dict(zh="偉大的愛", en="O Love That Will Not Let Me Go", id="hymn_most_0092", rows=[
                ("題目", "O Love That Will Not Let Me Go（本站詩庫題中文「偉大的愛」）"),
                ("詞", "George Matheson，蘇格蘭牧師與聖詩作者（維基）"),
                ("曲", "本站詩庫另有作曲者資料；本頁未取得可核對的專條"),
                ("狀態", "維基只有作者條目，沒有詩的專條")],
                ver=vf("作者") + "：見 " + L_MATH + "；<span class=\"ev l3\">待查證</span> 詩本身的寫作背景與曲調。",
                note="維基說，這首詩已成為基督教會流傳很廣的聖詩；本頁不引述作者的個人細節，只列可核對的事實。"),
        ],
        t41="站內兩首：一首詩怎樣陪人靈修",
        r41=[["與主同住（0095）", "一首禱告；適合傍晚或一天結束時慢慢讀", "維基：禱告求神一生同在；呼應路 24:29", evc(1, [L_ABIDE])],
             ["偉大的愛（0092）", "作者背景可核對；詩的內容與寫作背景待查", "維基：Matheson，蘇格蘭牧師", evc(3, [], "待查證")]],
        obs=[("詩可以直接成為禱告。", "維基說，〈Abide with Me〉是一首求神同在的禱告。", "l1"),
             ("靈修要有規律。", "維基說，靈修時間是一段規律的個人屬靈活動。", "l1"),
             ("慢慢想一句，勝過快快唱完。", "把詩 1:2 的「晝夜思想」連到默想一句詩，是教學上的詮釋，不是維基的記載。", "l2")],
        l1="Quiet time、Christian meditation、Lectio Divina、Abide with Me、George Matheson（英維基）；詩 1:2-3（和合本）。",
        l2="「慢慢想一句」等教學說明；詩與靈修的對應。",
        l3="〈偉大的愛〉的詩本身背景與曲調；各傳統的靈修方法；影片；教學的課時安排。",
        internal=[("C04-2-spiritual-traditions.html", "C04.2 屬靈傳統（站內）"), ("C04-3-theology-of-hymnody.html", "C04.3 聖詩的神學（站內）"),
                  ("D01-8-hymns-prayer.html", "D01.8 詩歌與禱告（站內）"), ("../prisms/prism_02_theology.html", "十五看法 · 02 神學（站內）"),
                  ("../prisms/prism_12_pastoral.html", "十五看法 · 12 牧養（站內）"), ("../yt_library.html", "聖詩影音庫（站內）")],
        wiki=[("Quiet time", "Quiet_time"), ("Christian meditation", "Christian_meditation"), ("Lectio Divina", "Lectio_Divina"),
              ("Abide with Me", "Abide_with_Me"), ("George Matheson", "George_Matheson")],
        card_name="詩歌靈修檢視卡（可列印）",
        terms=["靈修 · Devotion", "靈修時間 · Quiet time", "默想 · Meditation", "禱讀 · Lectio Divina", "默觀 · Contemplation", "禱告 · Prayer",
               "思想 · Reflect", "聖經 · Scripture", "屬靈同伴 · Spiritual companion", "規律 · Regular practice"],
        bounds=["尚未有已核實的影片；請自行搜尋判斷。",
                "各傳統的靈修方法，本站不作裁決。",
                '<span class="pending">待核</span> 〈偉大的愛〉的詩本身背景與曲調。'],
        f6=(("讀", "練習 A：讀三遍"), ("玩", "配對小遊戲"), ("說", "練習 B：討論"), ("備", "練習 C：備課")),
        ex=(("① 練習 A：讀三遍 · 5 分鐘 · 個人", "慢慢讀〈與主同住〉首句三遍，寫下你想對神說的一句話。", "我的一句話……"),
            ("② 配對小遊戲：這句話說的是什麼？", "答案取自 3.2 與維基 Quiet time、Christian meditation、Lectio Divina（第一層「可核對」）。"),
            ("③ 練習 B：小組討論 · 10 分鐘 · 小組", "一首詩怎樣陪伴你度過一天？有哪些時候，一首詩比一段經文更容易開口禱告？（討論，沒有標準答案）", "我們的討論記錄……"),
            ("④ 練習 C：備課 · 20 分鐘 · 教者", "設計一個 15 分鐘活動：用〈與主同住〉，帶學員做讀、想、禱、行四步。結尾說明：靈修方法各傳統不同，請以教會的傳統為準。"),
            '<a href="C04-2-spiritual-traditions.html">打開 C04.2 屬靈傳統 →</a>',
            [("C04-2-spiritual-traditions.html", "同區 · 下一科", "C04.2 屬靈傳統", "靈修的傳統"),
             ("C03-3-hymn-doctrine-dialogue.html", "同區 · 前科", "C03.3 詩歌與教義對話", "唱出信仰"),
             ("D01-8-hymns-prayer.html", "延伸", "D01.8 詩歌與禱告", "崇拜中的禱告")]),
        qa=[("靈修時間是誰在用的詞？", "二十世紀的基督新教徒，多為福音派。"), ("禱讀有哪四個步驟？", "讀、默想、禱告、默觀。"),
            ("〈Abide with Me〉第一句呼應哪一節經文？", "路 24:29。"), ("Billy Graham 建議靈修有哪三個要素？", "禱告、讀經、默想。")],
        pairs=[("規律的個人屬靈活動", "靈修時間"), ("有結構地反思神的啟示", "基督教默想"), ("讀、想、禱、觀", "禱讀"),
               ("求神一生同在的詩", "與主同住"), ("呼應路 24:29 的詩", "Abide with Me")],
    )
    return mk(S)
